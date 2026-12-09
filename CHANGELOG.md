# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.0.0] - 2026-10-16

The first stable release: what [docs/stability.md](docs/stability.md) calls stable (rule IDs,
exit codes, the JSON report, settings, commands, the Python API and the MCP tools) now changes
incompatibly only in a new major version. On three held-out weeks of real papers, committed
together before any was run and each run once on this code: 1.0, 0.5 and 0.9 false positives
per 100 references, 0.79 on average (21 in 2,714), against 409 real problems; the gate (each
week at most 1.5, the three at most 1.0) was met on its fourth try, after 1.08, 1.24 and 1.28.
HALLMARK `test_public`, any issue: recall 93.5% at a 1.9% false-positive rate, as in 0.8.0;
author lists that leave people out, a stress type, 9.7% to 93.5%. GPTZero's hallucinated
references are flagged 142 of 151 (139 in 0.8.0), none verified.

### Changed

- **The JSON report's `schema_version` is 1.0** (0.1 until now). No field is removed or changes
  meaning; from now on, one that does comes with a new major `schema_version`.
- **The README, in English and Chinese, is reorganised** around what a new user needs: quick
  start with the extras, a table of inputs, the verdicts, the 1.0 measurements in one table (the
  history of every week moves to `evals/README.md`), a new section on what it cannot check,
  options and settings together. The demo animation is re-recorded with 1.0.0 (it showed
  0.4.0), and the input badge names Word and Markdown.
- **A name left out from the middle of a published version's author list is a warning**
  (REF011; C5 of the plan, an info until now). On 380 development papers it adds 24 warnings:
  17 real omissions (Lu Wang from LoRA, Ronan Le Bras from PIQA and CLIPScore, seven of
  ERSEM's 18 authors, ...) and 7 entries that cite the published paper with arXiv v1's
  shorter list (Brian Ichter joined Chain-of-Thought after v1), none a false positive. Against
  a preprint's record (arXiv, DataCite, bioRxiv), whose later versions add people, and for a
  list cut short, it stays an info.
- **A work no source found, at a venue no catalogue knows, cannot be determined** rather than
  "not found" (REF003). The journal or proceedings it names is asked of OpenAlex's sources,
  dblp's venues and Crossref's containers, as for a venue of a work found only as a preprint:
  one none of them has (a society's annual meeting, a users' conference, a memo series, a blog
  named as a journal) holds works no index does. Invented works mostly name real venues, which
  the catalogues know, and are still not found; so are works at a journal no catalogue knows,
  since invented works come with invented journals (two of GPTZero's). On 500 development
  papers, with the venues named below, 13 "not found" false positives and an unclear one
  went, and none of the 39 real ones; HALLMARK `dev_public` and GPTZero (142 of 151) are
  unchanged.

### Added

- **More invented authors caught on real titles.** GPTZero's hallucinated references flagged:
  139 of 151 to 142, none verified; on 300 development papers and HALLMARK `dev_public`, no
  finding gained or lost.
  - One named person citing a title of eight words or more that names one work by other
    people: the work with wrong authors (REF010), as already for two or more people. Not for
    books, whose reviews and later editions take their title.
  - A title cut short, by the right first author, when only the preprint is indexed and the
    entry cites it as published within two years: the preprint with a cut title (REF012) and
    other co-authors (REF011).
  - A `@misc` with no venue and no link, as a plain-text reference whose venue was not read, is
    searched in dblp too (GPQA's title with invented co-authors).
  - dblp's title search reads "Q &A" as "Q&A".
- **Books a record dates otherwise are asked of Open Library.** A book whose only record by
  title and first author gives another year (APA PsycTests' record of the MacArthur-Bates CDI,
  dated by the test, 2006; its manual a 2007 book) is looked up in Open Library too: 12 classic
  books on the development papers that could not be determined are now confirmed (Gibson 1979,
  Breiman et al. 1984, Lehmann and Romano 2005, ...).
- **Books Open Library files under their main title.** When the full title finds nothing, the
  title before the colon is asked with the first author's surname (Open Library has Murphy's
  "Machine Learning: A Probabilistic Perspective" as "Machine learning"); the record must still
  fit by author and by an edition's year. 15 more books on 380 development papers are
  confirmed (Sutton and Barto 2018, van der Vaart and Wellner 1996, Rawlings et al. 2017, ...),
  no finding gained or lost. A subtitle is not checked this way.

### Fixed

- **Names as BibTeX reads them** (heldout23, the 1.0 gate's third try: 15 of its 28 false
  positives, all in one paper). A tie between a name's parts is a space (`T.~{Goodson III}`,
  `J.~{Peřina~Jr.}`), and a person braced whole with a suffix (`{J. Peřina, Jr.}`), which BibTeX
  prints as written, is that person; both were read as a group's name, so the person was "not
  on the record". With the other fixes, 25 of heldout23-25's 41 false positives are gone on a
  replay of 560 papers; no real problem lost; HALLMARK `dev_public` and GPTZero (142 of 151)
  unchanged. The false-positive museum gains 24 cases (373).
  - Titles: a chapter's number before a registry's title ("17. A Value for n-Person Games"),
    a footnote mark on its last word ("Cs3Sb1", "Downconversiona"), a translation after the
    entry's title in brackets or parentheses, an acronym before it ("ICC: Intra-Cluster ...");
    "judgement" for "judgment". Another year's edition of a series ("NTIRE 2026 ... Challenge
    Report" against the 2025 one) is another work.
  - Names: two neighbouring letters a registry swapped ("Varnavksi"), with the same given name.
  - A DOI in a link followed by the link's other parameters (Scopus's `&partnerID=...`).
- **False positives found on heldout20-22** (the 1.0 gate's second try: 37 in 2,978 references,
  1.24 per 100): 29 of them gone on a replay of 500 papers, 9 more on earlier weeks; no real
  problem lost, two more found (a title the entry abbreviates, an author who is not the
  paper's). The false-positive museum gains 37 cases (349).
  - Venues: ADS's journal macros (`\aap`, `\mnras`, ...) as the journals they stand for; the
    European Astronomical Society's abstracts, the ASP Conference Series (ADASS) and SAS's
    users' conference, which no general index holds; memoranda as reports; a blog named as a
    journal; dblp's acronym for a journal ("RLJ"); a publisher in place of a venue, or CoRR
    for an arXiv copy, compared as a venue no more; of versions titled alike, the one at the
    venue the entry names (an IEEE TIT article, not its COLT abstract).
  - Years: a year the record's own venue names ("ACL '02", "PoS(MeerKAT2016)"); an issue's year
    by the volume the entry cites, where the record has only the online date; MNRAS papers
    online from October, in next year's volumes; a preprint around the meeting the entry
    names with its year; a later version of a workshop paper, at a journal, a year or more on.
  - Titles: a registry's lost accented letter ("Srsic"), zeros for o ("Can0nical"), a track's
    label ("(Extended Abstract)"), AAS's `[FORMULA]` markup, "×" for "x", ADS's "lambda" before
    a wavelength, "towards" for "toward".
  - Names: Vancouver initials with a dot ("Cairns NJ."); the first part of a compound surname
    ("Schroeder" for Christian Schröder de Witt); a single name a registry misspelt; a
    collaboration credited before its people, where the record begins with a person.
  - Software cited as its makers ask, with a release's DOI whose record titles and credits it
    otherwise (lm-evaluation-harness), is unclear rather than retitled.
- **False positives found on heldout17-19** (the 1.0 gate's three weeks, run once on the same
  code: 34 false positives in 3,135 references, 1.08 per 100, heldout18 alone 1.9): 22 of them
  gone on a replay of 440 papers, 5 more when Semantic Scholar answers; no real problem lost,
  nothing new flagged; HALLMARK `dev_public` and GPTZero (142 of 151) unchanged. The
  false-positive museum gains the 22 (312 cases).
  - A title written as a link, `\href{URL}{Title}`, is its title: one paper's nine titles were
    searched by their URLs. Notes and `howpublished` keep the link.
  - An arXiv comment saying a paper "had erroneously been withdrawn" does not make it withdrawn.
  - A DOI percent-encoded in a link (Wiley's `...%281950%293%3A1...`) is decoded.
  - Names: "Md" for Mohammad, which registries leave out; initials run together with a
    particle ("JdeB" for Joao de Bivar); a registry's family name cut to its initial (Crossref's
    "Oludayo O" for Oludayo O. Olugbara); people written in one pair of braces ("{R. Horodecki,
    P. Horodecki, ...}"); a task force, a council or "on behalf of" a group credited beside the
    people.
  - Titles: a subscript star however written (M_star, M_*, ℳ_⋆), a registry's `\lsim` without
    its backslash ("lsimzlsim"), a symbol spelt out ("approximately equal to"), "Part I." for
    "I.".
  - The proceedings of the Annual Meeting of the Association for Natural Language Processing
    (Japan's NLP society, not ACL), which no index holds, are not called "not found".
  - Semantic Scholar refuses in bursts: after one refused request it was left out for ten
    minutes, and works only it knows were called "not found" meanwhile. It is now asked again
    after two minutes, with one more retry.
- **False positives found on heldout15** (an earlier week never used before; 39 false
  positives, 3.6 per 100 references, over the 1.5 gate): 27 of them gone on a replay, one
  turned into another (13 left, 1.2 per 100 on that now-studied week), one more on heldout14;
  no real problem lost on 320 papers; HALLMARK `dev_public` and GPTZero unchanged.
  - A DOI ending in a parenthesis it opened keeps it (ASCE's `10.1061/(ASCE)...13:1(6)`).
  - An arXiv number in the `pages` field, as NASA ADS exports it (`pages = {arXiv:2412.13807}`).
  - Isotopes written either way round ("^171Yb" and "Yb171"), chapter numbers ("Chapter 4 -
    ...") and editions (", Third Edition") in titles.
  - Years a registry records badly: an issue dated between the article's online and print
    dates, two years apart at most; the year a publisher wrote into the DOI with the month or
    issue run on (`10.6339/jds.202007_18(3).0003`). A conference's name alone still does not
    excuse a year its proceedings disagree with.
  - AAAI by its old name, the National Conference on Artificial Intelligence.
  - Authors: collaborations Crossref files as people, "on behalf of" a collaboration, names a
    registry put the other way round (Chinese names with the given name as the family name),
    and letters a registry lost (replacement characters, or a dropped accented letter).
  - A workshop paper whose venue the record names otherwise: dblp's "COLING Workshops" for a
    workshop's own proceedings, or a workshop held at a meeting the entry names ("EurIPS 2025
    Workshop: ...") whose paper later appeared elsewhere. A workshop named by nothing else is
    still reported: invented venues look like that.
  - Software, models and datasets on DataCite, cited as their makers ask rather than by a
    release's title, are unclear rather than another work.
  - Reports cited as articles that name their issuer ("Report to the ...").
  - The authors of a preprint against a journal article the entry cites with volume and pages
    are an info: the published version may list others.
- **False positives found on heldout16** (the week before, also never used; 18 false
  positives, 1.8 per 100 references, the second week in a row over the gate): 17 of them gone
  on a replay of 340 papers, 4 more on earlier weeks; no real problem lost, nothing new
  flagged; HALLMARK `dev_public` and GPTZero unchanged.
  - Grey literature: a technical report named by its number (`eprint = {JWST-STScI-008296}`)
    or institution, not only by a venue that names its issuer; meetings' abstracts (an AAS 243
    abstract) and astronomy's bulletins and circulars that only NASA ADS indexes (ESO's The
    Messenger, IAU and GCN circulars, ATels) are not called "not found".
  - Authors: one found on another version of the work a search turned up (dblp's CoRR record
    of LLaVA-OneVision, made from a version without Peiyuan Zhang, against its TMLR record); a
    record that credits only a group ("Gemini Robotics Team"); groups by their acronyms
    ("ROTAC"); a letter a registry lost in a long surname, with initials only ("Trakhenbrot");
    a romanised given name (Iurii and Yuri, Dmitriy and Dmitri); an organisation's own
    document whose title names it ("OpenAI GPT-5 System Card", cited as OpenAI's "GPT-5 System
    Card"), whose people the entry need not list.
  - Years: software cited by its project's year, the DOI standing for its latest release
    (RDKit, 2006); a paper accepted "to appear" whose record has only the issue to come (2028);
    a preprint its venue says it is, without an arXiv number ("Preprint posted online
    October", 2017; ICLR 2018).
  - KDD as "ACM SIGKDD ... Knowledge discovery in data mining"; a title the record follows with
    the acronym its words spell ("Spitzer Enhanced Imaging Products (SEIP)").
- **False positives found on two more earlier weeks** (`dev2` and `dev3`, development batches:
  26 false positives in 1,919 references): 18 of them gone on a replay of 380 papers, 2 more on
  earlier weeks; no real problem lost, 7 more references confirmed; HALLMARK `dev_public` and
  GPTZero unchanged. The false-positive museum gains 57 cases, every one fixed since heldout15.
  - Years: an article online a year before its issue, when the publisher deposited the issue's
    date as the online one (APA, ACM's TOSEM: the DOI's creation tells); a meeting's year that
    the record's venue names ("... (ICMV 2023)", its volume 2024), or the entry's when the
    proceedings are deposited as journal articles (IET); a book cited by its year with a
    reissue's DOI decades later; an SSRN paper cited by a revision's year.
  - Venues: A&A's volumes before 2000, which have no DOIs (NASA ADS only).
  - Authors: an old Crossref record naming the first author alone is an info, unless the entry
    lists someone twice; names in Latin and another script; "And" a registry cut from
    "Andres"; Nati for Nathan.
  - Titles: an article ("the") one side has; a chapter's or article's number before the title
    ("VIII.5. -", "XVI."); ADS's `\UTF{2243}` as the character it stands for; a comment on a
    work, printed under the work's DOI; the published version's title against a copy on a
    preprint server the entry cites (Cryptology ePrint) is an info.

## [0.8.0] - 2026-10-09

Books, software, models, datasets, RFCs and web links checked against their own registries;
invented venues and near-miss titles caught; project settings, a Python API, a JSON Schema and
a page for every rule. On a held-out week of real papers, run once: 0.9 false positives per 100
references (1,127 references; an earlier week, never used before, so that the release need not
wait for next week's papers). HALLMARK `test_public`, any issue: recall 90.3% to 93.5% at a
1.9% false-positive rate. GPTZero's hallucinated references are unchanged (139 of 151 flagged,
none verified).

### Added

- **A Python API:** `paper_preflight.check_paper(path)` runs the checks the CLI runs and
  returns plain, frozen dataclasses (`Report`, `Reference`, `MatchedRecord`, `Finding`), with the
  same options (online or not, the cache, the project's settings, the language) and the JSON
  report a call away (`report.to_dict()`). See docs/python-api.md.
- **A JSON Schema for the JSON report** (`docs/schema/check-report.schema.json`,
  `schema_version` 0.1): fields may be added, none removed or changed in meaning without a new
  version. The tests check every report against it. Exit code 4 (internal error) is documented.
- **Project settings** in `paper-preflight.toml` or `[tool.paper-preflight]` of `pyproject.toml`,
  found from the checked path up to the repository's root (or given with `--config`): rules
  and entries to ignore (glob patterns allowed), severities, optional sources to turn off, and
  `fail-on`. The command line wins; mistakes in the file are errors (exit code 3). The MCP
  server reads the same file.
- **Links to web pages that are gone** (REF021, an info). A reference nothing else found that
  links to a page no source indexes has the link tried: a HEAD request, confirmed by a GET whose
  body is never read when it says the page is gone. A page that answers 404 or 410 and that the
  Wayback Machine never archived is worth a look; anything else (401, 403, 429, a server error,
  a timeout) tells nothing, since many sites turn tools away. Web pages are never judged true or
  false, and no request goes to the user's own machine or network. On the development papers:
  5 such links in 280 papers, no warning or error gained or lost.
- **References too new to be indexed are searched for again.** A reference from this year or
  next that no source has yet is remembered in the local cache, and its title is searched for
  again on later runs, once a day, instead of being answered from cached searches for two
  weeks; `check --recheck` searches again at once. Indexes catch up within days: 6 to 18
  references a week of real papers were too new.
- **RFCs are verified by their number.** An RFC cited as `type={RFC}, number={8446}`, as
  "RFC 791" or by its rfc-editor.org or IETF link is checked as its DOI, which the RFC
  Editor registers with Crossref (10.17487/rfc791).
- **References to software are confirmed by GitHub, PyPI and CRAN.** A reference that links to
  a repository (github.com/langchain-ai/langmem) or a package (pypi.org/project/ldpc,
  cran.r-project.org/package=ggplot2), and that nothing else found, is verified when the
  repository or package exists and its name or description is the reference's title. Software
  is cited by its version and its owner is an account, so nothing else is compared. A link to a
  repository or package that does not exist is worth a look (REF019, an info). On the
  development papers, 47 references to software are now verified, with no finding gained or
  lost. GitHub allows 60 requests an hour without a token; `GITHUB_TOKEN` raises it to 5,000.
- **Books without a DOI are confirmed by Open Library.** Goodfellow, Bengio and Courville's Deep
  Learning (MIT Press, 2016) and Golub and Van Loan's Matrix Computations have no DOI, so no
  registry knew them. A book nothing else found is now looked up in Open Library, by its ISBN
  or its title and first author, and verified when the title, an author and the year of one of
  its editions all fit; a record that does not fit is set aside, never held against the entry.
  On the development papers, 48 of 102 books that could not be judged are now verified (Pearl
  1988, Cormen 2022, Misner, Thorne and Wheeler 1973, ...), with no finding gained or lost. One
  request a second, cached; `doctor` checks that Open Library answers.
- **Venues no catalogue has (REF020, a warning).** An entry that names a journal or a
  conference for a work found as a preprint alone, with no published version, has that venue
  looked up in OpenAlex's sources, dblp's streams and Crossref's containers. A venue none of them
  has is reported ("Symposium on Regularization Techniques" for arXiv 2602.12132, HALLMARK's
  invented venues). A venue cited the way a real one asks to be, with its edition, acronym or
  year ("First Workshop on ... (LLMSEC)"), is not looked up: real workshops are in no catalogue
  either. COLM, on OpenReview alone, is a known venue.
- **Reworded titles of arXiv papers** ("Tuning" for "Optimization", "towards" for "for") are
  reported when arXiv's own record shows every title the paper has had, also when DataCite's
  record of its DOI is the one compared.
- **An author dropped from the middle of a list** is named in the info about omitted authors
  ("it leaves out Shaoqing Ren from the middle of the list"), apart from a list cut short. It
  stays an info until a held-out week shows it never fires on a correct list.
- **`bib fix --level unsafe` cites a preprint as its published version** (REF015): the entry
  type becomes the publication's (`@misc` to `@inproceedings`), its venue, year, volume, pages
  and DOI are written from the record, a venue that only says "arXiv preprint" is removed, and
  the eprint is kept. Only when the record says what kind of publication it is. Fields added by
  `bib fix` now line up with the entry's own.
- **A page for every rule** (`docs/rules/`, in English and Chinese): what it checks, when it
  can be wrong, and what to do, including how to silence it. `explain`, the MCP server's
  `preflight_explain` and the help of SARIF reports (shown by GitHub code scanning) say the
  same, from one source.
- **A user guide** (`docs/README.md`): installing, the inputs, configuration (settings,
  silencing, options, exit codes, environment variables, the cache), where false alarms come
  from and what to do about them (in English and Chinese), and the sources, with a guide to
  adding one. The tests check that every link between the pages leads somewhere.
- **A compatibility policy** (`docs/stability.md`): from 1.0, rule IDs, exit codes, the JSON
  schema, the command line, the settings, the Python API and the MCP tools change incompatibly
  only in a major version; verdicts, wording and severities may improve in any release.
- **`NCBI_API_KEY` is used.** `doctor` listed it, but PubMed was always asked without it; with
  a key, PMIDs and PMCIDs are looked up at ten requests a second instead of three. The key is
  sent as NCBI asks, in the query, and kept out of the cache.
- **Models and datasets are confirmed by Hugging Face and OpenML.** A reference that links to
  a model or dataset on the Hugging Face Hub (huggingface.co/meta-llama/Llama-3.2-1B,
  huggingface.co/datasets/HuggingFaceTB/stack-edu) or to an OpenML dataset (openml.org/d/41169)
  and that nothing else found is verified when the repository or dataset exists and its name is
  the reference's title, as for software. A dataset OpenML does not have is REF019; the Hub
  answers alike for a repository that does not exist and a private one, so it is never
  reported. On the development papers, 29 references are now verified (23 on the Hub, 6 on
  OpenML), with no finding gained or lost; references that could not be determined fall from
  4.2% to 4.0%.

### Fixed

- **Two entries sharing a DOI are reported again** (CIT004) when they are papers in different
  proceedings: 0.7.0 took them for two chapters of one book, which may share the book's DOI,
  and the demo paper's BERT entry, with ResNet's DOI, went unreported. Chapters must now name
  the same book. A test now holds every offline row of the demo's EXPECTED.md.
- **SARIF reports linked to rule pages that did not exist** (`docs/rules/REF003.md`); they exist
  now.
- **`explain --lang zh` is Chinese throughout:** the severity and the fix were still printed in
  English ("warning", "unsafe").
- **Nobody is named as left out of an author list when the record's "author" is no person:**
  an affiliation a registry took for an author ("Ural Federal University", "Sandia National
  Laboratories"), a placeholder ("Paper Authors"), a collaboration or a single name. Nor in
  lists of more than 30, which citing authors shorten as they see fit. On the development
  papers, 19 of the 46 names the info gave were of these kinds, and none is named now.

The false positives of heldout13 (0.7 per 100 references), 7 of 7, and one each from heldout3
and heldout12:

- **An article's issue year.** Crossref dates many articles only by when they went online, a
  year before or after the issue authors cite (J. Amer. Math. Soc. 30(1), January 2017: online
  March 2016; Commun. Comput. Phys. 32(5), the 2022 volume: online January 2023). When an
  article is a year off, its full Crossref record is asked for once: the issue's own date there
  counts too.
- **Books digitised later.** A publisher's backfile record of a book, deposited years after the
  book's date, may carry a later printing's date and author order (De Gruyter's 2009 for
  Bhatia's 2007 Positive Definite Matrices; the AMS's Wiener before Paley): an earlier year and
  the same authors in another order are no longer reported, and such a record is chosen only
  when no other fits. A record made with the book is still believed (Gravity is 2014, not 2012).
  Thirteen classic books of the development papers are now verified (Kuhn 1962, Minsky and
  Papert 1969, Hampel 1986, ...).
- **Registries' notation in titles:** IEEE's `<tex-math>` tags, the solar mass written "M sub
  sun" or "M(solar)", Princeton's series numbers ("(PMS-30)").
- **A paper's code is not its published version:** DataCite's and dblp's records of software
  and data (a Zenodo deposit of the paper's code) are no longer offered as where a preprint was
  published (REF015).

### Changed

- **The GitHub Action's cache is kept up to date.** Every run starts from the latest cache of
  the same bibliography (`.bib` or `.bbl`), or else the latest of any, and saves what it
  learnt. Before, a bibliography that had not changed reused its first cache for ever: answers
  that had expired since, and references too new to be found then, were asked for again on
  every run. A cold run takes about 0.44 seconds per reference (209 references of four
  papers of heldout13, each with an empty cache).

## [0.7.0] - 2026-10-08

Manuscripts beyond LaTeX: Word, Markdown, Quarto, R Markdown and Typst, and bibliographies in
CSL-JSON, RIS and YAML. On a new held-out week of real papers, run once: 0.7 false positives
per 100 references (1,014 references). HALLMARK and GPTZero's hallucinated references are
unchanged.

### Added

- **Word manuscripts (`.docx`).** Citations inserted by a reference manager carry its record of
  each work in the document's field codes: Zotero's and Mendeley's CSL-JSON, EndNote's XML (also
  base64-encoded, as "EN.CITE.DATA"). These are read first, with every field the manager holds;
  then Word's own source manager; else the reference list as typed, after its "References"
  heading or in Word's Bibliography style, up to the first table, caption or following section.
  An entry keeps the citation key the manager holds, if any, else is numbered (`ref1`, `ref2`,
  ...). Read with the standard library only; positions are paragraph numbers.
- **Markdown, Quarto, R Markdown and Pandoc manuscripts** (`.md`, `.qmd`, `.Rmd`): the keys
  cited (`[@key]`, `@key`; Quarto's cross-references and code left out) are checked against the
  bibliography the front matter or `_quarto.yml` names, as for a LaTeX project. A Quarto book is
  read across the chapters its `_quarto.yml` lists, in parts and folders, and the files they
  include; a bookdown book across its `rmd_files`.
- **Typst manuscripts** (`.typ`): `@key` and `#cite(<key>)` against `#bibliography(...)`, with
  labels, comments and packages (`@preview/cetz:0.2.0`) left out.
- **Bibliography formats:** CSL-JSON (`.json`), RIS (`.ris`), and YAML (`.yml`, `.yaml`):
  Typst's Hayagriva and Pandoc's CSL YAML. Their keys are kept as written. The same works in any
  of them, or in a Word document's field codes, are read as from BibTeX (a test holds them to it).
- **More reference styles in plain text and typed Word lists:** MDPI and ACS (names separated by
  semicolons), GOST ("Boyd S., Vandenberghe L. Title // Journal. 2021. Vol. 115."), Vancouver
  lists that start with a particle ("de Smalen LM", "ten Brummelaar T") or a collaboration
  ("Planck Collaboration, Ade PAR, ..."), and list numbers without a space after them
  ("3.LeCun Y").
- `evals/docx_agreement.py`: each development paper's references written into Word documents,
  with field codes and as typed lists in APA, IEEE and NLM (rendered by citeproc-py), checked
  against the .bib's verdicts: the same verdict for 99.6% (field codes), 94.0% (APA), 96.9%
  (IEEE) and 96.0% (NLM) of 924 references.

### Changed

- PyYAML is now a dependency (YAML bibliographies, Quarto and bookdown projects).

### Fixed

- A link to a publisher's page for the entry's own DOI, with more path after it
  (`academic.oup.com/bib/article/doi/10.1093/bib/bbw110/2562646/A-review-...`), is no longer
  taken for a second DOI that does not exist (REF002).
- Names in a registry's record that were stored with the wrong encoding ("DuÅ¡ica VidoviÄ‡") are
  read as meant, as titles already were: no more "not on the record" for them (REF011).
- An author cited with both Spanish or Portuguese surnames, recorded with the first only
  ("Schatan Pérez, C." for Claudia Schatan), is the same person.
- Chapters of one book that each give the book's DOI are no longer reported as one work cited
  twice (CIT004); the same chapter twice still is.
- A notice in a government gazette (Federal Register, Congressional Record, Official Journal of
  the European Union) that no source indexes is not called "not found".
- Plain text: an NLM reference whose title is in capitals ("Root Mean Square Layer
  Normalization"), or starts with "The", is no longer taken for a list of names; a title in
  numbered parts ("Interstellar Dust. IV. The Silicate-Graphite-PAH Model", "Circinus - II. A thin
  dusty disc") is read whole; the year is the one before the volume ("2018;478(1):399"), never a
  number in an arXiv ID or a page; APA's description after a title ("(arXiv:2312.16903)",
  "(Version 2)", "(22nd ed.)") and its translation of a title in brackets are left out of the
  title; APA names ending in "et al." ("Hassen, A. et al.") or with a name in brackets ("Dada,
  O. (L.)"); a publisher's place written with a space before its colon ("Pittsburgh, PA :
  University of Pittsburgh Press"); a GOST title of two sentences; names and initials with a
  capital outside A–Z ("Życzkowski", "Nordlund Å", "Uysal, Ö."); "bioRxiv." and "medRxiv." end a
  title.

## [0.6.0] - 2026-10-08

Faster, fewer false alarms, and references written whole in a note. On two new held-out weeks
of real papers, each run once: 1.5 false positives per 100 references (868 references), then,
with the fixes for that week, 0.8 (786). A live run takes about half a second per reference.
HALLMARK and GPTZero's hallucinated references are unchanged.

### Changed

- About twice as fast on a cold cache: 0.43 s per reference instead of 0.89 on a 75-reference
  paper. With a contact address (`PAPER_PREFLIGHT_EMAIL`), Crossref's polite pool is used at
  the limit its answers announce (three requests a second, three at a time), and every source
  slows down at once if an answer announces a stricter limit. Semantic Scholar is asked about
  an entry as soon as dblp and Crossref have both answered for it, while the others are still
  being searched. The results are the same.
- Releases publish to the MCP Registry from the release workflow (GitHub OIDC), after PyPI;
  `scripts/bump_version.py` sets every version pin and opens the CHANGELOG section.

### Added

- A whole reference written in an entry's note, with no title or author fields
  (`@misc{ref02, note = {Boiko, D. A., ... Nature 624, 570--578 (2023). \url{...}}}`), is
  read as plain text. One paper of the eleventh batch writes all 46 references this way; 37 are
  now verified, where all 46 were undecided.
- The plain-text reader also takes links in angle brackets (as `\url` prints them), lower-case
  particles in Nature-style names ("de Sá, A. G. C."), a title of two sentences followed by a
  journal's volume, and a year in brackets after a title.

### Fixed

Twelve of the fourteen false positives on the eleventh batch of real papers (heldout10): eleven
are no longer reported, and one now names the right published version.

- ACM Digital Library links (`dl.acm.org/doi/10.5555/...`) are not read as DOIs: ACM's 10.5555
  numbers are registered with no agency. A doi field holding one is still reported (REF002).
- "&" in a venue name reads as "and": "Knowledge Discovery & Data Mining" is KDD (REF014).
- Preprint and report archives (IACR Cryptology ePrint Archive, ECCC) are not a preprint's
  published version: ITCS 2022 is named, not the ECCC report (REF015). An entry that cites such
  a copy may be a year or two from the paper (REF013).
- Registry titles: UTF-8 read as Latin-1 is repaired, and LaTeX font switches
  (`\fontshape{it}`) are dropped (REF012).
- When arXiv does not answer and DataCite stands in, people missing from DataCite's record,
  which has only the latest version, are a hint, not a warning (REF011).
- "Russ" is a short form of Ruslan (REF011).
- Braces escaped to show in a title (`{\{}GNN{\}}s`) are not searched for (REF003).
- A preprint's title that differs from an entry citing a journal's volume and pages is a hint:
  titles change on publication (REF012).

Five of the thirteen false positives on the twelfth batch (heldout11), and one more of
heldout10's:

- Registries' records with errors of their own: mEDRA's HTML entities ("D&uuml;r W.") are
  decoded; "Prof." or "Dr." deposited as a given name is no name (REF011); the AAS journals'
  `[CSC]` markup is dropped from titles (REF012); a Cambridge Books Online record, which
  carries only the date a printed book went online (Nielsen & Chuang's 2010 edition, "2012"),
  has no year to compare (REF013).
- A person named otherwise on one record of the work but as the entry has it on another (arXiv
  2010.13788's Jenny J. Kim, MNRAS's Jaeyeon Kim) is not reported; OpenAlex's record of the
  entry's DOI now counts among the work's records (REF011).
- dblp's year is corrected when its key and the DOI agree on another: it files Findings of ACL
  2024 papers under 2014 (REF015's message).
- A name whose suffix BibTeX reads as the given name (ADS's "Santos, João F. C., Jr.") is still
  reported, now saying so: write it "Last, Jr., First" (REF011).

Not fixed: registries' short author lists and misspelt names, a typo in a registry's title, a
year a registry has wrong (BLEU, 2001), real works no source indexes, a chapter compared with
its reprint, and a journal cited by its later name.

## [0.5.3] - 2026-10-08

Fewer false alarms on real papers. On a new held-out week, run once with these changes: 1.3
false positives per 100 references (1,067 references, 83 real problems). HALLMARK and GPTZero's
hallucinated references are unchanged.

### Fixed

Eleven of the thirteen false positives on the tenth batch of real papers (heldout9):

- A double surname cited by its first part is the same person: the entry's "Ramos, Sabela" is
  dblp's Sabela Ramos Garea, read as given name "Sabela Ramos" (REF011). Both surnames must have
  four letters or more ("Li, Wei" is not "Zhang, Wei Li").
- "Laboratory", "Laboratories" and "Institute" end a group's name: {The International Brain
  Laboratory}, credited among the people, is not a person missing from the record (REF011).
- "et al." run into the one name given ("Paul Ralph et al.") cuts the author list short, as
  "and others" does (REF010).
- Crossref's search results are compared with their subtitle, which Crossref keeps apart from
  the title: Field Methods' "How Many Interviews Are Enough?" is the entry's title with its
  subtitle (REF003). A record found only that way does not stop the Semantic Scholar rescue,
  so MIT Press's 2010 edition of Marr's Vision does not hide the 1982 book. On the development
  batches ten more books are verified this way.
- A workshop paper (the entry names a workshop, or writes "NeurIPSW") matches its arXiv version
  a year apart (REF013).
- A book printed in September or later counts the next year too, its copyright year: Cover &
  Thomas's second edition was printed in September 2005 and is dated 2006; Rasmussen &
  Williams's Gaussian Processes for Machine Learning, November 2005 and 2006 (REF013).
- dblp's name for a challenge's volume at a conference ("HECKTOR@MICCAI") is no other venue
  than the challenge the entry names (REF014).
- Law reviews and a journal given as "Open Review" are venues no queried source indexes, and a
  URL in the journal field ("See https://vicuna.lmsys.org") is a link (REF003).

Not fixed: an MNRAS volume printed in late November and cited by the next year (a November print
date is as often that year's issue), and a report cited as a journal article.

## [0.5.2] - 2026-10-08

Fewer false alarms, for English and for Chinese-language works cited in English. On a new
held-out week of real papers, run once with these changes: 1.3 false positives per 100
references (0.5.1's week: 2.4). HALLMARK and GPTZero's hallucinated references are unchanged.

### Fixed

Chinese-language works cited in English, as English papers by Chinese authors often do
("... (in Chinese)", the journal's English name, pinyin authors). On the Chinese-reference
experiments' development data, 63 of 235 such entries had at least one warning or error with
0.5.0; 19 have now, and the rest are real problems or doi.org's lookups (next).

- Such a reference (a language mark in brackets in the title or anywhere in a note, a language
  field saying Chinese, the English name of a Chinese-language journal, or a journal named in
  pinyin) that nobody indexes is no longer "not found" (REF003): the open indexes hold these
  works under their Chinese title, if at all. The reason given is
  `TRANSLATED_CHINESE_WORK`.
- The mark "(in Chinese)" is not part of the title compared; a title in Chinese script
  against one in Latin script is a translation, not another title (REF001, REF012); a
  translated title worded otherwise than the journal's own English title is worth a look,
  not a warning.
- Crossref's records of Chinese-language journals are read as they are: a whole name in the
  family name, only the first author, another author order (REF010, REF011).
- A Chinese title with English acronyms in it ("基于BERT的...") is Chinese; a Chinese journal's
  DOI names its year ("10.3724/SP.J.1087.2012.00322"); a DOI taken from a URL loses a trailing
  slash; doi.org's agency lookup asks for six DOIs at a time (25 often timed out).
- "The DOI does not exist" (REF002) needs the Handle API's "not found". doi.org's agency lookup
  (doiRA) also says "does not exist" when the handle server it asks does not answer (code 2), as
  ISTIC's often did in the Chinese-reference experiments for DOIs that resolved an hour later;
  such a DOI is now left undetermined. One more request per missing DOI.

Eleven of the nineteen false positives on the ninth batch of real papers (heldout8):

- A title cited without its subtitle counts when the part before the colon has five words, not
  only thirty characters ("An Image is Worth 16x16 Words"); a title cut short that search finds
  only as a longer title, by the entry's own authors, binds to it (ChestX-ray8). Such records
  are kept apart from the search candidates, so they make no entry ambiguous.
- A dataset's or system's name after a title ("... Models (SimpleQA)") is not a title
  difference when the title matches word for word without it (REF012).
- A middle name's nickname ("Robert M." publishing as "Mike") is the same person (REF011);
  APS's `\ifmmode … \else … \fi` inside a name keeps its text branch.
- A joint meeting names each of its venues ("COLING/ACL 2006" is ACL's too), and ACM's SIG
  newsletters (SIGARCH Computer Architecture News for ASPLOS) are no other venue (REF014).
- Black Hat and DEF CON talks are unindexed venues, not "not found" (REF003).
- An MNRAS article online in December with no print date or volume yet counts next year's
  volume year (REF013).
- A footnote Crossref ran into a title ("...Network**Based on ...") is removed, so Hecht-
  Nielsen's 1992 chapter is verified against its own record.

Not fixed: two other forms of a person's name ('Simon' for Yuexiang, 'Balu'), four pages of a
reference site cited with its handbook's arXiv ID, one registry's short author list and one
transliterated title ('Nystroem').

## [0.5.1] - 2026-10-07

A compliance fix (CNKI DOIs) and eight fewer false positives. On a new held-out week of real
papers, run once with these changes: 2.4 false positives per 100 references, over the 1.5
target; none comes from this release's changes, and they are the next fixes.

### Fixed

- A CNKI DOI is no longer resolved. doi.org answers content negotiation for CNKI's DOIs with a
  redirect to chndoi.org, whose robots.txt disallows every agent, and the check followed it. A
  CNKI DOI is now known to exist from doi.org's agency lookup (doiRA) and is otherwise left
  undetermined, as the reference says.

Eight of the ten false positives on the eighth batch of real papers (heldout7):

- A person missing from the matched record is reported only when every record of the work
  reached through the entry's identifiers leaves them out: registries' author lists stop short
  (ESO's DataCite records, KISTI's), and the arXiv record has the full list (REF011).
- A collaboration in the author list ("MAGPI Team") pairs with the record's longer name for it
  ("And The MAGPI Team"); "RDKit Contributors" and the like are groups, not missing people.
- Software cited by its name matches a Zenodo release titled by its repository
  ("rdkit/rdkit: 2026_09_1 (Q3 2026) Release"), which a concept DOI resolves to (REF001).
- A title cut short, by the entry's own authors, binds to the paper it shortens instead of
  another paper with the shorter title: "Connectivity of Soft Random Geometric Graphs [over
  Annuli]" is reported as a title missing words (REF012), not as wrong authors and venue.

The other two are a registry's English given name for an author and its garbled symbol
("Rnu" for R_V). On the development batches the changes also find two titles cut short; no
real problem is lost, and HALLMARK and GPTZero are unchanged.

## [0.5.0] - 2026-10-07

Catches more, abstains less, misfires less. On a new held-out week of real papers, collected
before any change in this release: 1.0 false positives per 100 references (0.4.0: 1.2). GPTZero's
151 hallucinated references: 139 flagged (0.4.0: 135), none verified. HALLMARK `test_public`:
fabrication recall 50.2% (49.0%), false-positive rate 1.9% (2.2%).

### Added

- Journal articles cited without a title ("MNRAS 249, 523", as astronomy and physics cite) are
  looked up on Crossref by journal, volume and first page. The record found is used only when
  its volume and first page are those cited and its first author is the entry's; the JSON
  report flags the reference `coordinates`. Nothing found leaves the reference undetermined,
  never "not found", and a failed lookup does not make the run incomplete. On the seventh batch
  of real papers, references that could not be determined fall from 15.4% to 6.4%.

### Fixed

Seven of the nine false positives on the seventh batch of real papers:

- Names written family name first with initials and no comma ("Rouse D. M.") pair with the
  registry's full names (REF010).
- An affiliation mark or look-alike symbol in a registry's name ("Asmussen c", "S⊘ren") is no
  longer an author difference (REF011).
- A database or data collection cited by the year it was used is no longer a year error
  (REF013); nor is an IEEE article cited by its early-access year, which its DOI names
  ("tse.2018.…", Crossref having only the 2020 issue).
- A workshop in a joint volume dblp names by acronyms ("CMRxRecon/MBAS/STACOM@MICCAI") is no
  longer another venue (REF014).
- A Substack post, and a report or thesis written under another entry type whose venue names
  the report and its institution, are web content and grey literature, not "not found"
  (REF003). A bare "Technical Report" naming no one still is.

The other two are typos in the registries' titles ("Probelm", "Biopolymer"). Tolerating them
would hide more typos in entries than registries make, so they stay.

In plain-text lists (and PDFs), a name with a lower-case part among proper names ("Yun chen
Chen", as PDFs and generated lists write them) no longer stops the authors and title from
being read. One more of GPTZero's 151 hallucinated references is flagged (136), and two more
references of the development PDFs are found.

`bib fix` no longer writes REF017's advice into a file: an invalid DOI or arXiv ID was replaced
by "(remove or correct the field)" or "(correct the arXiv ID)", even at the safe level. Such
fields are now left for a person to correct. An arXiv ID exported with its subject class
("2311.07911 [cs]", as Zotero writes it) gets the bare ID as its fix.

### Changed

- A work found under two records whose titles differ only in hyphens or spaces (a preprint's
  "Trade-off", its proceedings' "Tradeoff") is one work, not two: invented authors on a real
  title are reported (REF010) instead of abstained on as ambiguous. GPTZero's hallucinated
  references: 137 of 151 flagged.
- A title of three or four words can be "not found" (REF003) at a conference or journal dblp
  indexes in full, in a past year ("Spectral contrastive graph clustering" at ICLR 2022), when
  every source answered. Not when a found title is the entry's and more: that is a real paper
  cited by its first words. Elsewhere short titles still name topics, not papers. GPTZero: 139
  of 151; HALLMARK `test_public` fabrication recall 49.3% -> 50.2%, at the same false-positive
  rate; no change on the seven development batches of real papers.

## [0.4.1] - 2026-10-07

Smoother first runs. An overloaded arXiv API no longer leaves every run "incomplete" when DataCite
has already answered, and a sound paper's report no longer lists the same suggestion a dozen
times. Findings are unchanged: a replay of the sixth held-out batch gives identical results.

### Changed

- When the arXiv API does not answer but DataCite does (it registers every arXiv paper), the
  run is no longer incomplete (exit code 2) for those references: a new info finding, RUN002,
  says they were checked through DataCite and that withdrawals and earlier version titles were
  not. Seen live: arXiv's API is often overloaded, and every run then ended "incomplete".
- The text report summarises a suggestion that applies to three or more entries (REF015 published
  preprints, REF016 available DOIs) in one line; `--details` lists each. JSON, SARIF and the counts
  are unchanged.
- MCP: every tool parameter has a description in the tool schema (none had one), and each
  tool says when to use it instead of the others.
- README: a logo, badges and a centred header; the roadmap no longer lists an online demo as
  done (the Hugging Face Space was not set up).

## [0.4.0] - 2026-10-05

Measured in the wild, tried in the browser. On the 151 hallucinated references GPTZero found in
NeurIPS 2025 papers and ICLR 2026 submissions, 135 are flagged and none is verified. On a
seventh batch of real papers, collected after every fix in this release (753 references), 1.2
false positives per 100 references (0.3.0: 1.9 on the sixth batch). New: an online demo, the
skill in more agents, and citation support judged by your own agent.

### Added

- An MCP tool, `preflight_cited_passages`: for each sentence citing a key, the claim and the
  cited work's passages ranked for it, for the agent itself to judge whether the work supports
  the claim. It needs no model and no `support` extra. The skill tells the agent how to judge:
  confirm only with a quoted passage, never call a citation wrong.
- `support` confirms a citation set right after a name ("Adam \cite{kingma}", "ImageNet
  \cite{deng}") when the cited work's title carries that name. On the gold set this confirms 41
  of 250 real citations instead of 31; 93% of the confirmations are right, and no mis-citation
  is confirmed.
- An online demo for Hugging Face Spaces (`space/`). It takes an arXiv ID, an uploaded file
  (`.bib`, `.bbl`, `.tex`, `.txt`, `.pdf`, or a `.zip` of a LaTeX project such as Overleaf's
  source download) or pasted references, and shows the report, the suggested `.bib` fixes and
  JSON and SARIF downloads. It checks up to 300 references, deletes the files after the run and
  holds no API keys. `.github/workflows/space.yml` publishes it on every release once the
  `HF_SPACE` variable and `HF_TOKEN` secret are set.
- The skill installs into Codex, Gemini CLI, GitHub Copilot, Cursor and other agents with
  `npx skills add Fanglei-Liu/paper-preflight` or `gh skill install Fanglei-Liu/paper-preflight
  paper-preflight`; without an MCP server, it runs the CLI. Its frontmatter now names its
  licence.

### Fixed

- Registry records in odd forms no longer make a correct entry look wrong. These were false
  positives in the sixth batch of real papers:
  - DataCite creators deposited as one name ("Barry Becker, Ronny Kohavi", for UCI datasets);
    a dataset's or software's record may also list only some of its authors, and Zenodo may
    put a whole name in the family name or list contributors in its own order;
  - Zenodo titles of GitHub releases, also on concept DOIs ("explosion/spaCy: v3.7.2: Fixes
    ..."): the repository's name is the title, and a release's year is not compared;
  - software cited by its name and what it does ("spaCy: Industrial-strength Natural Language
    Processing in Python");
  - Crossref titles with entities escaped twice ("&amp;lt;");
  - a publisher's journal code given as the journal ("humr" for HUMOR);
  - a letter a registry lost in a name ("Sch" + U+FFFD + "nle").

  Semantic Scholar's venue no longer raises REF014: it files workshops under their conference
  (ROUGE's ACL 2004 workshop under ACL).
- A work cited without its subtitle is found: a search result that is the entry's title plus
  a subtitle is compared in full, however different the two titles look as strings ("Resource
  Allocation for Multi-source Multi-relay Wireless Networks", cited without ": A Multi-Armed
  Bandit Approach", was reported as not found).
- More names written another way are one person:
  - Freddy for Frederic;
  - an English name before the initials of two or more given names ("Ricky T. Q." for dblp's
    Tian Qi Chen);
  - a double surname cited by its first part ("Raymond" for Raymond-Saez);
  - a name in the other order, with initials ("Karthikeyan, P." for Crossref's "K. Palanisamy").
- The plain-text reader (pasted lists, `.txt` and PDFs) reads more references in full. It now
  handles:
  - authors whose first name starts with an accented capital ("Étienne Pardoux");
  - a title that ends in a question mark and runs into its journal;
  - venues that start with an edition or a year ("In 37th International Conference ...",
    "In 2009 IEEE/WIC/ACM ...");
  - a year after a title with no venue ("Title, 2025.");
  - an arXiv link broken by a space after the slash, LaTeX dollar signs, and a reference
    numbered twice.

  On GPTZero's 151 confirmed hallucinated references, 135 are flagged instead of 129.
- `support` no longer stops when a cited work's text is a PDF and pypdf is not installed: the
  work is read from its abstract, with a note to install the `pdf` extra.

## [0.3.0] - 2026-10-05

An experimental evidence finder for citations, and fixes for the fifth real-paper batch's
false positives. On that batch, 6 of its 19 false positives remain (0.6 per 100 references),
and all 66 real problems are still flagged. The fixes were made for this batch, so these are
development numbers; a sixth batch, collected after this release, will measure them held out.

### Added

- `paper-preflight support` (experimental): for each citation, looks for a passage of the
  cited work that says what the citing sentence claims. It reads the work's arXiv source, an
  open-access full text or PDF, or its abstract, and a local model (HHEM-2.1-open by default;
  `--model minicheck` or `factcg`) scores the passages ranked best for the claim. A citation is
  either confirmed, with the passage quoted, or not confirmed, with the reason; it is never
  called wrong. Needs the new `support` extra (PyTorch, transformers); the model's weights are
  downloaded only with `--download-model`. On an AI-labelled gold set of 298 citations
  (`evals/support_gold.toml`), 97% of its confirmations are right and it confirms 12% of real
  citations; see `evals/results/support.md`.

### Fixed

- A cited book is no longer bound to a later chapter of the same title that reprints it, a
  volume of a multi-volume book matches a record that leaves the volume out of its title
  ("The Quantum Theory of Fields. Vol. 2: ..."), and a JMLR paper may carry the year after
  dblp's volume year (JMLR cites 18(167) as 2018; dblp files volume 18 under 2017).
- Names written another way are one person: initials without dots ("Brown, JR" for John R.
  Brown, as Google Scholar exports them), a generational suffix ("Smith IV, David H",
  "David H. Smith IV" against a record's Smith with suffix IV), Danny for Daniel, and an
  organisation named "... Research" first on arXiv ("Cursor Research") is no first author.
- Titles lost the words set with `\texttt`, `\textsf`, `\textup`, `\textmd` or `\mbox`
  ("\texttt{torch.compile}: ..." was read as ": ..."); they are kept now.
- A chapter's title field that also names its book or proceedings ("Quarks and Strings on a
  Lattice, in New Phenomena in Subnuclear Physics") is not a reworded title, and TeX math left
  in dblp's titles is converted before comparing.

## [0.2.1] - 2026-10-04

Fewer false alarms: the fixes for the fourth real-paper batch's false positives. On a fifth
batch collected afterwards (1,005 references), 1.9 false positives per 100 references
(0.2.0: 2.1), short of the 1.5 aimed for; on HALLMARK's held-out split, 2.2% false flags on
valid entries (0.2.0: 2.6%).

### Fixed

- An entry citing an earlier arXiv version is checked against that version's title and
  authors: arXiv records keep every version's author list, not only its title, so a v1 with
  another first author (AstroCLIP) or two more authors is no identifier conflict or author
  mismatch. Versions are now fetched whenever an entry does not fit the latest version
  exactly, for all papers in one request per 50 versions, which also lets reworded preprint
  titles be reported. Old-style IDs (`astro-ph/0501436`) are left out, as the API fails on
  them.
- A LaTeX source that declares no bibliography (no `\bibliography`, no `\addbibresource`) but
  has exactly one `.bib` next to its main file is checked against that `.bib`; CIT005 still
  reports the missing declaration, and the report says where the references came from.
- A cited book is not bound to a journal's review of it, which carries the book's title (a
  journal article of at most four pages found by title search for a `@book` entry).
- A reworded title is not reported when the entry leaves out a short name before the colon
  ("Manifold-Constrained Hyper-Connections" for "mHC: Manifold-Constrained Hyper-Connections").
- A record with only the latest title and another author order (DataCite's arXiv DOIs) is
  "cannot determine" rather than an identifier conflict while the versions are unknown.
- Registry title artefacts are not reported as rewording: a part's number in roman numerals
  for digits ("Seyfert Nuclei. II." for "... 2:"), a footnote mark on the last word
  ("Absorption1"), a symbol dropped after a one-letter quantity ("Z$_{solar}$" for "Z"), and a
  journal's "(with Discussion)" note.
- Gary and Garrison are one given name (Garrison W. Cottrell, "Gary Cottrell" on dblp), and an
  entry cited from a web-only publication (Transformer Circuits Thread, LessWrong, the AI
  Alignment Forum, The Gradient) that no source finds is "cannot determine", not "not found".

## [0.2.0] - 2026-10-04

Check references without a .bib: a compiled `.bbl`, a plain-text list, a PDF, or an arXiv
paper by its ID. Verdicts are unchanged from 0.1.2.

### Added

- A project that ships no `.bib`, as many arXiv sources do, is read from its compiled `.bbl`
  (biblatex, natbib, IEEEtran, Springer LNCS, Elsevier, AAS and physics styles); `check
  refs.bbl` works too. On six real papers that ship both, the `.bbl` gives the `.bib`'s verdict
  for 286 of 315 references.
- `check references.txt`, or `check -` from stdin, reads a reference list as plain text:
  numbered, one per line or paragraph, or wrapped; APA, IEEE, ACM/ACL, natbib, Nature,
  Vancouver, Springer, Elsevier, SIAM, Chicago, MLA, biblatex and AAS. On Badalova & Mayr's 104
  references as printed, it reads the hand transcription's title for 103, first author for
  103, year for all and every DOI and arXiv ID (`evals/plaintext_badalova.py`).
- `check paper.pdf`, with the new `pdf` extra (pypdf), reads the reference list out of a PDF.
  On the PDFs of 20 real papers, 88% of the references checked from their `.bib` are found and
  92% of those get the same verdict (`evals/pdf_agreement.py`).
- `check arxiv:<id>` downloads an arXiv paper's source into a temporary folder, checks it and
  deletes it; a paper submitted without source is checked as its PDF.
- References read from a `.bbl`, text or a PDF are named `ref1`, `ref2`, ... at their lines and
  are never edited by `bib fix`.

## [0.1.2] - 2026-10-04

Fewer false alarms again, measured on two more weeks of papers. On 20 arXiv papers collected
after every fix in this release, false positives are 1.7 per 100 references, with 92 real
problems found (0.1.1 measured 2.3 on its own held-out batch); on the three earlier batches,
used to find false positives, 0.1 to 0.7. Next to five published tools on Badalova & Mayr's
hand-checked references, precision is 72.5% [57.2%, 83.9%]. HALLMARK precision is unchanged,
recall slightly higher. Checks show their progress, and a cold check of a paper with 50
references takes 52 s instead of 140 s.

### Fixed

- A work from before 1990 that no source knows is no longer called not found: it is
  `cannot_determine` with the new reason `OLD_WORK` (REF003; real papers of the 1950s and 60s
  in mechanics and physics are in no index).
- Another kind of publication of the same title is not taken for the cited one: a thesis is no
  journal article, a book chapter no conference paper, software no paper (REF013).
- An entry naming its venue but carrying an arXiv URL is compared with whichever version it
  fits, the preprint or the published version at that venue and year (REF011: an ICML entry
  lists the ICML author order, not arXiv's).
- A dblp record a year or two off the entry gets Crossref's record as well, which knows when a
  journal article appeared online (REF013: ACM Comput. Surv., online 2018, issue 2019).
- REF015 names the published version by the preprint's own authors, not a paper of the same
  title by the first author with others.
- A Wiley or Blackwell DOI's year counts when Crossref's backfile deposit is later (REF013:
  10.1046/j.1365-8711.2000.03658.x is MNRAS, December 2000; Crossref says 2002).
- Titles lose more registry artefacts: IEEE's "[Review Article]", a letter Crossref lost
  (U+FFFD), a record without the entry's subtitle, Zenodo's "owner/repo: v0.10" (REF012).
- The pattern of venue names that still mean a preprint had backspace characters where `\b`
  was meant; a test now fails on any control character in the source.
- Wiley's SICI DOIs keep their bracketed part
  (`10.1002/1097-0347(200103)23:3<230::AID-HED1023>3.0.CO;2-V`): cut at `<`, they were
  reported as not existing (REF002) and given a broken canonical form (REF017).
- A group of authors written another way is the group: word order, hyphens and footnote marks
  do not count (`{LLM-Core Xiaomi}` is arXiv's "Xiaomi LLM-Core Team"; `Kimi-Team`; Crossref's
  "The Tabula Sapiens Consortium*") (REF010/REF011).
- A consortium credited for the people a record lists (Cell's COMBAT Consortium), or a record
  naming only an organisation (dblp's "DeepSeek-AI"), leaves the authors uncompared instead of
  "no author in common" (REF010); a lab the entry names next to its author is no missing
  person ("Kevin Lu and Thinking Machines Lab") (REF011).
- One person's name split another way, or with a name left out, is that person: Crossref's
  given name "Do", family name "Long" for Do Xuan Long, arXiv's "De Luo" for "De Luo, Henry",
  "De La Torre" with no given name (REF011).
- Titles lose more registry artefacts: the AAS journals' old markup in Crossref titles
  (`[ITAL]`, `[CLC]`), Semantic Scholar's ". Plates." and the leading article it drops; and
  Springer's @Inbook export, which keeps the paper's title in `chapter`, is read as meant
  (REF012).
- An article online in October to December with no print date may be cited with next year's
  volume; a proceedings volume a year after the meeting matches when the entry's venue names
  the meeting's year ("Proceedings of SAT-2003") (REF013).
- A book reached through a chapter's DOI is the book the chapter is in, not another work
  (REF001); a workshop at another meeting is the work's workshop version, not a wrong venue
  (REF014).

### Added

- Two reasons for "cannot determine" instead of "not found" (REF003): `UNINDEXED_VENUE`, a
  workshop paper or a book chapter from before 2000 that no source knows, and `ANONYMOUS`, an
  anonymous submission under review ("Anonymous Authors" at OpenReview).
- A journal named in an entry is compared with the record's even when neither is recognised:
  another venue only if the names share no word or abbreviation (REF014). Crossref's ISO 4
  abbreviations and ISSNs count as names of the venue.
- A title of eight words or more, word for word one work's, binds that work even a few years
  off and by other authors, so references with invented authors, venue and year are reported
  instead of left undecided (REF010/REF011, REF013, REF014).
- Progress while references are searched: the CLI's status line counts them and estimates the
  time left; the MCP tool sends progress notifications.
- A false-positive museum: real references paper-preflight once got wrong, and real problems it
  must keep finding, replayed offline as tests (`tests/fixtures/museum/`).
- Two more batches of real papers in the evaluation (first submitted 2026-07-15..21 and
  07-22..28), each collected after the fixes before it and reported as it came out; every flag
  is reviewed by hand in `evals/real_papers_review.toml`.
- A weekly check of the demo paper against the live sources, also run on pull requests that
  change how the sources are asked (`.github/workflows/live.yml`).

### Changed

- dblp is asked ten titles to a query and fifty records to a query: a paper with 50
  references takes 52 s on a cold cache instead of 140 s.
- Crossref is asked for container abbreviations and ISSNs too; every cached Crossref answer is
  fetched once more.

## [0.1.1] - 2026-10-03

Fewer false alarms on real bibliographies. On the references of 20 arXiv papers used to find
them, false positives fell from 4.5 to 0.1 per 100 references with every real problem still
found; on 20 papers collected afterwards, 2.3 per 100. Next to five published tools on Badalova
& Mayr's hand-checked references, precision is 69.2% [53.6%, 81.4%] (the best of the five:
50.9%). HALLMARK results are unchanged.

### Fixed

- Early-access journal articles: when Crossref has no online date, the year the DOI was
  created (up to two years before the issue) counts too, so an IEEE article cited with its
  online year is no longer told to use the print year (REF013).
- A journal issue printed in December counts for the next year too (MNRAS 500(4), cover date
  January 2021, printed December 2020), so the issue's year is not reported (REF013).
- An entry that names where the work appeared (booktitle or journal) cites that version even
  when the venue is not recognised and the entry keeps its arXiv eprint: no more REF015
  telling it to cite the published version it already cites.
- An organisation leading a record's author list ("OpenAI" before Josh Achiam on the GPT-4
  report) is not taken for the first author when the entry leaves it out (REF011).
- An entry citing an earlier arXiv version (matched through that version's title) is no longer
  reported for its author order when a later version reordered the authors (REF011).
- A published version's year a year or two after the only record found, a preprint (dblp lists
  ICLR 2026 papers as 2025 CoRR preprints until it adds the conference), is no longer
  reported; with a published record of the work known, the year is checked as before.
- A given name in another language's form ("Grigoris" for Gregory, "Giorgos" for George) or a
  Polish diminutive ("Tomek" for Tomasz) is the same person, not another author (REF011).
- A name written family name first without a comma ("Zhang C.", which BibTeX reads as given
  name Zhang) or filed that way by a registry ("Shwetha S") is matched as meant, instead of
  being reported as other authors (REF010/REF011).
- An apostrophe's form does not make another person: Crossref's curly "O’Connell" is the
  entry's "O'Connell" (REF010/REF011).
- Registry names are read as written: a family name repeated in its original script
  ("Lin 林, Lihwai 俐 暉" on Crossref) or carrying a suffix ("Davidson Jr.") is the
  same person, and co-authors sharing a surname are paired by given name as a whole, so one
  Lin no longer takes the Lin another needs (REF011).
- Titles lose the markup registries and ADS exports carry: tags escaped as entities, ADS's
  `<ASTROBJ>`, a whole LaTeX document around a formula, `\raisebox`, and the TeX that arXiv
  keeps in titles; the solar symbol ⊙ reads as "sun" (REF012).
- A record with the same title and authors but another venue and year is the same authors'
  other publication ("The Solar Chemical Composition": ASP Conf. Ser. 2005 and Nuclear Physics
  A 2006), not the cited one with a wrong year (REF013).
- An entry linking to a site no source indexes (a society's own proceedings site) is no longer
  called not found when no source knows it: it is `cannot_determine` with the new reason
  `UNINDEXED_LINK` (REF003).
- The year in a dblp key counts when it is next to the recorded one: a workshop filed under the
  year its proceedings appeared (BIR 2024 in dblp as 2025, key `conf/birws/AtanassovaB24`)
  may be cited with the workshop's year (REF013).
- A team is one author named by its project: arXiv's "Gemma Team" is the entry's `{Gemma}`,
  `Gemma Team` or `Team, Gemma`, DataCite's "Euclid Collaboration" its `Collaboration, Euclid`
  (REF010/REF011).

### Added

- Two evaluations on real data: the bibliographies of 40 arXiv papers from July 2026 in two
  batches, every flag reviewed by hand (`evals/real_papers.py`), and a head-to-head with five
  published tools on Badalova & Mayr's references (`evals/run_badalova_mayr.py`). The README's
  accuracy section leads with them.
- A demo GIF of a real run in the README, made by `docs/demo/make_gif.py`.

## [0.1.0] - 2026-10-03

The first release.

### Added

- Project scaffold: packaging, CLI entry point (`--version`, `doctor`), CI, contribution docs.
- Verdict engine: one verdict per reference (verified, metadata mismatch, identifier conflict,
  not found, cannot determine) with rules REF001-REF005, REF010-REF015, REF018, REF090 and RUN001.
  Search results with another title and no author in common are other works: they no longer
  keep an entry nobody found from being reported as not found (REF003).
- `check` verifies the cited references online by default; `--offline` answers from the local
  cache only. Text output adds a verdict summary line; JSON adds `verification` and `references`.
  Exit code 2 when a source was unavailable and nothing blocking was found.
- `--refresh` (`check`, `bib fetch`, `bib fix`) asks every source again instead of using cached
  answers; within the run each answer is still asked for once. It contradicts `--offline`.
- The JSON report records what each source did (`verification.sources`: requests, cache hits,
  stale hits, negatives and unavailability by reason), so a run can be audited and compared.
- Releases are published to PyPI from GitHub Releases through trusted publishing, with PEP 740
  attestations (`release.yml`, `docs/releasing.md`); the PyPI page links back to GitHub.
- When the arXiv API refuses requests or times out, arXiv IDs are verified through DataCite
  (`10.48550/arXiv.<id>`); the run still reports arXiv as unavailable.
- Semantic Scholar as an optional rescue source, used only when `S2_API_KEY` is set: it is asked
  about references no other source found, stays below the keyed limit of 1 request/s, backs off
  exponentially on HTTP 429, and its outages never block a verdict. Its answers are cached
  locally but never exported (licence).
- PubMed (NCBI E-utilities) verifies PMIDs: its record anchors the entry, a PMID it does not
  know is REF002, and articles it marks as retracted get REF004. `doctor` checks it too.
- PMCIDs are verified too: PubMed Central gives their PMID, whose PubMed record anchors the
  entry; a PMCID it does not know is REF002.
- Evaluation harness for the HALLMARK benchmark (`evals/run_hallmark.py`): flag / clean / abstain
  outcomes, fabrication-only and any-issue modes, precision, conservative recall, false-positive
  rate and coverage, broken down by hallucination type.
- `doctor` checks each source with one uncached request and reports `ok`, `unavailable` (with the
  reason: rate limit, bot wall, timeout ...) or `skipped`; `--offline` skips the check.
- MCP server (`paper-preflight mcp`, needs the `mcp` extra): read-only `preflight_check` with
  paged findings and `preflight_explain`; paths are confined to the workspace root
  (`docs/mcp.md`).
- Claude Code plugin and marketplace (`plugins/paper-preflight`): the MCP server plus a
  `paper-preflight` skill that runs the check before a paper is called finished.
- pre-commit hooks (`docs/pre-commit.md`): `paper-preflight-offline` (seconds, cached verdicts
  only) and `paper-preflight` (full online verification).
- `paper-preflight explain [RULE]`: what a rule detects, its severity, its message and whether a
  fix is safe; without an argument it lists every rule.
- CFG001: a `% preflight: ignore[...]` comment that silenced nothing is reported (info), among
  the rules that ran on its entry; unknown rule names always are. Documented in the README.
- First full HALLMARK dev_public results (`evals/results/hallmark-dev_public.md`), with a second
  summary that leaves out labels checked by hand and found wrong (`evals/hallmark_disputed.toml`).
- `bib fetch <DOI|arXiv ID>` or `bib fetch --title ...`: a BibTeX entry built from the registry
  record (published versions of preprints keep their eprint; retracted works warn; ambiguous
  titles list candidates; `--format json` for agents).
- MCP tool `preflight_bib_lookup`: `bib fetch` for agents.
- `bib fix`: edits the .bib files from the verified records, as a diff or with `--apply`;
  `--level safe` (identifier formatting, missing DOIs) or `unsafe` (also authors, title, year,
  venue, wrong identifiers). Only the affected fields change. REF016 offers a missing DOI.
- GitHub Action (`action.yml`): runs the check, writes the job summary and a SARIF report,
  caches answers per bibliography (`docs/github-action.md`).
- Identifier lookups (doi.org, Crossref, DataCite, OpenAlex, arXiv, and dblp's published-version
  links) are cached per identifier, so adding an entry no longer makes its batch companions
  unverifiable in `--offline` runs, nor hides their published versions (REF015).
- REF014 also reports an invented venue on a paper whose venue is known: an unrecognised name
  that shares no word or abbreviation with the recorded venue (abbreviations stay unknown).
- REF012 also reports a title that is close to the record's but has other words ("towards" for
  "for", "Hidden" for "Latent") and names them; spelling, hyphenation, "&", math and
  "RETRACTED:" notices do not count, nor do preprints whose earlier titles are unknown.
- REF011 also reports an author whose surname is right but whose given name belongs to someone
  else ("Aviral Sharma" for Archit Sharma). Initials, short forms, middle names, hyphenation,
  transcriptions and common nicknames (Bill, Misha) agree.
- More venues are recognised for REF014: AISTATS, UAI, COLT, CoRL, TMLR, IJCV, WWW, WSDM, CIKM,
  ICASSP, Interspeech, MICCAI, ICRA, IROS, WACV and BMVC. URLs in a venue field are ignored.
- An unrecognised venue is also reported when it names something the recorded venue does not
  ("International Conference on Quantum Machine Learning" for ICML). Abbreviations, ordinals,
  series and publishers (PMLR, LNCS, OpenReview) never count, only booktitle and journal are
  judged, and a workshop must share no word at all with the recorded venue.
- The same recognised venue now counts as evidence when binding a search result: a four- or
  five-word title at the same venue in the same year names one work (wrong authors become
  REF010 instead of "cannot determine"), and a year more than three years off is no reprint
  when the venue is the same (REF013).
- A search result by the same people at the same venue in the same year binds when its title
  is one or two words off, even below the usual similarity threshold; REF012 names the words.

[Unreleased]: https://github.com/Fanglei-Liu/paper-preflight/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.8.0...v1.0.0
[0.8.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.5.3...v0.6.0
[0.5.3]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.5.2...v0.5.3
[0.5.2]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.5.1...v0.5.2
[0.5.1]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.2.1...v0.3.0
[0.2.1]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.1.2...v0.2.0
[0.1.2]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/Fanglei-Liu/paper-preflight/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Fanglei-Liu/paper-preflight/releases/tag/v0.1.0
