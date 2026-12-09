"""Archive a published GitHub Release as a version of one existing Zenodo record."""

import hashlib
import json
import os
import re
import time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from zipfile import ZipFile


class ZenodoRedirect(HTTPRedirectHandler):
    """The latest-version URL redirects to the canonical record."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlsplit(urljoin(req.full_url, newurl))
        if (
            req.get_method() == "GET"
            and target.scheme == "https"
            and target.netloc == "zenodo.org"
            and target.path.startswith("/api/")
        ):
            return super().redirect_request(req, fp, code, msg, headers, target.geturl())
        return None


def request(method, path, data=None):
    headers = {
        "Accept": "application/vnd.inveniordm.v1+json, application/json;q=0.5",
        "Authorization": "Bearer " + os.environ["ZENODO_TOKEN"],
        "User-Agent": "GitHub-Zenodo-Archive/1.0 (+https://github.com/"
        + os.environ["GITHUB_REPOSITORY"]
        + ")",
    }
    if isinstance(data, bytes):
        headers["Content-Type"] = "application/octet-stream"
    elif data is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(data).encode()
    req = Request("https://zenodo.org/api" + path, data=data, headers=headers, method=method)
    with build_opener(ZenodoRedirect).open(req, timeout=180) as response:
        body = response.read()
        return json.loads(body) if body else {}


def records(path):
    page = 1
    separator = "&" if "?" in path else "?"
    while True:
        result = request("GET", f"{path}{separator}size=25&page={page}")
        yield from result["hits"]["hits"]
        if not result["links"].get("next"):
            return
        page += 1


def version(tag):
    return tag.removeprefix("v")


def check_series(record, concept, repository):
    if str(record["parent"]["id"]) != concept:
        raise ValueError("Zenodo returned a different DOI series")
    source = record["custom_fields"]["code:codeRepository"]
    if source.rstrip("/").casefold() != ("https://github.com/" + repository).casefold():
        raise ValueError("Zenodo record points to a different source repository")


def upload(draft_path, name, archive, checksum):
    files_path = draft_path + "/files"
    entries = {f["key"]: f for f in request("GET", files_path)["entries"]}
    if entries.keys() - {name}:
        raise ValueError("Unexpected files in draft; review it on Zenodo")
    file_path = files_path + "/" + quote(name, safe="")
    if name not in entries:
        request("POST", files_path, [{"key": name}])
    if entries.get(name, {}).get("status") != "completed":
        request("PUT", file_path + "/content", archive)
        request("POST", file_path + "/commit")
    entry = request("GET", file_path)
    if (
        entry["status"] != "completed"
        or entry["checksum"] != checksum
        or entry["size"] != len(archive)
    ):
        raise ValueError("Zenodo file does not match the release archive")


def archive_release(event, latest, history, drafts, concept, repository, archive_path, sha):
    tag = event["tag_name"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]{0,126}", tag):
        raise ValueError("Unsupported release tag for an archive filename")
    if not re.fullmatch("[0-9a-f]{40}", sha) or event["draft"]:
        raise ValueError("A published release and full Git commit are required")
    label = version(tag)
    commit_prefix = "https://github.com/" + repository + "/commit/"
    commit_url = commit_prefix + sha

    def sources(record):
        return {
            ref["identifier"]
            for ref in record["metadata"].get("related_identifiers", [])
            if ref["identifier"].startswith(commit_prefix)
        }

    for record in [latest, *history]:
        if version(record["metadata"].get("version", "")) == label:
            if sources(record) and sources(record) != {commit_url}:
                raise ValueError("This version already exists for a different commit")
            print(f"Version {label} is already archived: {record['pids']['doi']['identifier']}")
            return

    if len(drafts) > 1:
        raise ValueError("Multiple drafts in the series; review them on Zenodo")
    if drafts:
        draft = request("GET", f"/records/{drafts[0]['id']}/draft")
        if (
            draft["metadata"].get("version") != label
            or sources(draft) != {commit_url}
            or draft["is_published"]
        ):
            raise ValueError("An unrelated Zenodo draft exists; leaving it untouched")

    # Validate the source ZIP before creating or modifying a draft.
    with ZipFile(archive_path) as zipped:
        if not zipped.namelist() or zipped.testzip() is not None:
            raise ValueError("Invalid GitHub source archive")
    data = archive_path.read_bytes()
    checksum = "md5:" + hashlib.md5(data, usedforsecurity=False).hexdigest()
    if not drafts:
        started = time.time()
        draft = request("POST", f"/records/{latest['id']}/versions")
        check_series(draft, concept, repository)
        created = datetime.fromisoformat(draft["created"].replace("Z", "+00:00")).timestamp()
        if (
            created < started - 5
            or draft["is_published"]
            or draft["metadata"].get("version")
            or draft["metadata"].get("publication_date")
            or draft["files"].get("count", 0)
        ):
            raise ValueError("Zenodo returned an existing draft; leaving it untouched")
        metadata = dict(draft["metadata"])
        metadata["version"] = label
        metadata["publication_date"] = event["published_at"][:10]
        refs = [
            r
            for r in metadata.get("related_identifiers", [])
            if not r["identifier"].startswith(commit_prefix)
        ]
        metadata["related_identifiers"] = [
            *refs,
            {
                "identifier": commit_url,
                "scheme": "url",
                "relation_type": {"id": "isderivedfrom"},
            },
        ]
        payload = {
            "metadata": metadata,
            "custom_fields": draft["custom_fields"],
            "access": {k: draft["access"][k] for k in ("record", "files")},
            "files": {"enabled": True},
        }
        draft = request("PUT", f"/records/{draft['id']}/draft", payload)

    check_series(draft, concept, repository)
    if (
        not draft["is_draft"]
        or draft["is_published"]
        or draft["metadata"].get("version") != label
        or sources(draft) != {commit_url}
    ):
        raise ValueError("Draft identity does not match the release")
    path = f"/records/{draft['id']}/draft"
    name = f"{repository.split('/')[1]}-{tag}.zip"
    upload(path, name, data, checksum)
    if not draft.get("pids", {}).get("doi", {}).get("identifier"):
        request("POST", path + "/pids/doi")
    published = request("POST", path + "/actions/publish")
    check_series(published, concept, repository)
    if not published["is_published"] or published["metadata"]["version"] != label:
        raise ValueError("Unexpected publication response; check Zenodo before retrying")
    print(f"Archived {tag}: {published['pids']['doi']['identifier']} in 10.5281/zenodo.{concept}")


def main():
    repository = os.environ["GITHUB_REPOSITORY"]
    seed, concept = os.environ["ZENODO_RECORD_ID"], os.environ["ZENODO_CONCEPT_ID"]
    if not os.environ.get("ZENODO_TOKEN"):
        raise ValueError("ZENODO_TOKEN is missing")
    latest = request("GET", f"/records/{seed}/versions/latest")
    history = list(records(f"/records/{seed}/versions"))
    owned = list(records(f"/user/records?q=parent.id%3A{concept}&allversions=true"))
    for entry in [latest, *history, *owned]:
        check_series(entry, concept, repository)
    if not history or not any(str(r["id"]) == str(latest["id"]) for r in owned):
        raise ValueError("Token does not have the expected record in its dashboard")
    drafts = [r for r in owned if r.get("is_draft") or r.get("status") in {"draft", "new_draft"}]
    print(
        f"Verified {repository}: {len(history)} published version(s), "
        f"{len(drafts)} draft(s), DOI series 10.5281/zenodo.{concept}."
    )
    if os.environ["GITHUB_EVENT_NAME"] == "workflow_dispatch":
        print("Read-only check completed.")
        return
    if os.environ["GITHUB_EVENT_NAME"] != "release":
        raise ValueError("Unexpected event")
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    if event["action"] != "published":
        raise ValueError("Unexpected release action")
    archive_release(
        event["release"],
        latest,
        history,
        drafts,
        concept,
        repository,
        Path(os.environ["RUNNER_TEMP"]) / "zenodo-source.zip",
        os.environ["GITHUB_SHA"],
    )


if __name__ == "__main__":
    try:
        main()
    except HTTPError as exc:
        raise SystemExit(
            f"Zenodo HTTP {exc.code} for {exc.filename}. "
            "Check the record before rerunning the release job."
        ) from None
