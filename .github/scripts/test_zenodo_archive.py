"""Exercise repeat delivery, draft isolation and file integrity without network access."""

# The release workflow runs these tests with Python's standard library.
# ruff: noqa: PT027

import io
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import zenodo_archive as archive


class ReleaseArchiveTests(unittest.TestCase):
    def setUp(self):
        self.repo = "example/project"
        self.event = {"tag_name": "v2", "published_at": "2026-12-09T09:00:00Z", "draft": False}
        self.sha = "a" * 40
        self.latest = {
            "id": "10",
            "parent": {"id": "9"},
            "metadata": {"version": "1"},
            "custom_fields": {"code:codeRepository": "https://github.com/example/project"},
            "pids": {"doi": {"identifier": "10.5281/zenodo.10"}},
        }
        self.draft = {
            **self.latest,
            "id": "11",
            "is_draft": True,
            "is_published": False,
            "pids": {},
            "metadata": {"title": "Project", "creators": [{"person_or_org": {"name": "Liu"}}]},
            "access": {"record": "public", "files": "public"},
            "files": {"count": 0},
            "created": datetime.now(UTC).isoformat(),
        }
        zipped = io.BytesIO()
        with ZipFile(zipped, "w") as stream:
            stream.writestr("project/file.txt", "source")
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "source.zip"
        self.path.write_bytes(zipped.getvalue())

    def run_release(self, history=(), drafts=()):
        archive.archive_release(
            self.event, self.latest, history, drafts, "9", self.repo, self.path, self.sha
        )

    def test_resume_and_skip_after_publish(self):
        calls = []
        files = {}
        published = {}

        def server(method, path, data=None):
            calls.append((method, path))
            draft = "/records/11/draft"
            file = draft + "/files/project-v2.zip"
            if (method, path) == ("POST", "/records/10/versions"):
                return self.draft
            if (method, path) == ("PUT", draft):
                self.draft.update(data)
                return self.draft
            if (method, path) == ("GET", draft):
                return self.draft
            if path == draft + "/files":
                if method == "POST":
                    files.update(key="project-v2.zip", status="pending")
                return {"entries": [files] if files else []}
            if path == file + "/content":
                assert data == self.path.read_bytes()
                return {}
            if path == file + "/commit":
                import hashlib

                files.update(
                    status="completed",
                    size=self.path.stat().st_size,
                    checksum="md5:"
                    + hashlib.md5(self.path.read_bytes(), usedforsecurity=False).hexdigest(),
                )
                return files
            if (method, path) == ("GET", file):
                return files
            if (method, path) == ("POST", draft + "/pids/doi"):
                self.draft["pids"] = {"doi": {"identifier": "10.5281/zenodo.11"}}
                return self.draft
            if (method, path) == ("POST", draft + "/actions/publish"):
                if not published:
                    published["attempt"] = True
                    raise TimeoutError("simulated interruption before publication")
                published.update(self.draft, is_published=True, is_draft=False)
                return published
            self.fail((method, path))

        with patch.object(archive, "request", side_effect=server):
            with self.assertRaises(TimeoutError):
                self.run_release()
            self.run_release(drafts=[self.draft])
            self.run_release(history=[published])
        assert calls.count(("POST", "/records/10/versions")) == 1
        assert calls.count(("PUT", "/records/11/draft/files/project-v2.zip/content")) == 1
        assert published["metadata"]["creators"] == [{"person_or_org": {"name": "Liu"}}]

    def test_unrelated_open_draft_is_untouched(self):
        with patch.object(archive, "request", return_value=self.draft) as request:
            with self.assertRaisesRegex(ValueError, "unrelated"):
                self.run_release(drafts=[self.draft])
            request.assert_called_once_with("GET", "/records/11/draft")

    def test_existing_version_with_v_prefix(self):
        with patch.object(archive, "request") as request:
            self.run_release(history=[{**self.latest, "metadata": {"version": "v2"}}])
            request.assert_not_called()

    def test_bad_checksum_blocks_publish(self):
        entry = {"key": "archive.zip", "status": "completed", "checksum": "md5:wrong", "size": 7}
        with (
            patch.object(archive, "request", side_effect=[{"entries": [entry]}, entry]),
            self.assertRaisesRegex(ValueError, "does not match"),
        ):
            archive.upload("/records/11/draft", "archive.zip", b"archive", "md5:expected")

    def test_reject_wrong_series(self):
        with self.assertRaisesRegex(ValueError, "different DOI series"):
            archive.check_series(self.latest, "999", self.repo)
