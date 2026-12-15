# matsim-changelog

An unofficial digest of the pull requests merged into
[matsim-org/matsim-libs](https://github.com/matsim-org/matsim-libs), monthly and
quarterly. For every merged PR the monthly report shows the area (core or
contrib), type, impact, whether it breaks compatibility, what it affects (API,
config, input, output, events, results) and the lines added and removed. Short
texts explain the notable changes. The quarterly report condenses three months
into highlights, a list of all breaking changes and a few further notable
changes. Each report comes as a PDF and as Markdown.

## Quarterly reports

<!-- quarters:start -->
| Quarter | Status | PRs | Breaking (flagged) | Possibly breaking | Report |
|---|---|---:|---:|---:|---|
| Q4 2026 (October – December 2026) | preliminary, as of Dec 15 | 105 | 10 (1) | 3 | [PDF](reports/2026-Q4/matsim-libs-digest-2026-Q4.pdf) · [Markdown](reports/2026-Q4/matsim-libs-digest-2026-Q4.md) |
| Q3 2026 (July – September 2026) | final | 112 | 2 (1) | 9 | [PDF](reports/2026-Q3/matsim-libs-digest-2026-Q3.pdf) · [Markdown](reports/2026-Q3/matsim-libs-digest-2026-Q3.md) |
| Q2 2026 (April – June 2026) | final | 129 | 1 (0) | 12 | [PDF](reports/2026-Q2/matsim-libs-digest-2026-Q2.pdf) · [Markdown](reports/2026-Q2/matsim-libs-digest-2026-Q2.md) |
| Q1 2026 (January – March 2026) | final | 158 | 9 (0) | 8 | [PDF](reports/2026-Q1/matsim-libs-digest-2026-Q1.pdf) · [Markdown](reports/2026-Q1/matsim-libs-digest-2026-Q1.md) |
<!-- quarters:end -->

## Monthly reports

<!-- reports:start -->
| Month | Status | PRs | Breaking (flagged) | Report |
|---|---|---:|---:|---|
| December 2026 | preliminary, as of Dec 15 | 35 | 5 (1) | [PDF](reports/2026-12/matsim-libs-digest-2026-12.pdf) · [Markdown](reports/2026-12/matsim-libs-digest-2026-12.md) |
| November 2026 | final | 46 | 3 (0) | [PDF](reports/2026-11/matsim-libs-digest-2026-11.pdf) · [Markdown](reports/2026-11/matsim-libs-digest-2026-11.md) |
| October 2026 | final | 24 | 2 (0) | [PDF](reports/2026-10/matsim-libs-digest-2026-10.pdf) · [Markdown](reports/2026-10/matsim-libs-digest-2026-10.md) |
| September 2026 | final | 26 | 0 (0) | [PDF](reports/2026-09/matsim-libs-digest-2026-09.pdf) · [Markdown](reports/2026-09/matsim-libs-digest-2026-09.md) |
| August 2026 | final | 34 | 0 (0) | [PDF](reports/2026-08/matsim-libs-digest-2026-08.pdf) · [Markdown](reports/2026-08/matsim-libs-digest-2026-08.md) |
| July 2026 | final | 52 | 2 (1) | [PDF](reports/2026-07/matsim-libs-digest-2026-07.pdf) · [Markdown](reports/2026-07/matsim-libs-digest-2026-07.md) |
| June 2026 | final | 41 | 1 (0) | [PDF](reports/2026-06/matsim-libs-digest-2026-06.pdf) · [Markdown](reports/2026-06/matsim-libs-digest-2026-06.md) |
| May 2026 | final | 36 | 0 (0) | [PDF](reports/2026-05/matsim-libs-digest-2026-05.pdf) · [Markdown](reports/2026-05/matsim-libs-digest-2026-05.md) |
| April 2026 | final | 52 | 0 (0) | [PDF](reports/2026-04/matsim-libs-digest-2026-04.pdf) · [Markdown](reports/2026-04/matsim-libs-digest-2026-04.md) |
| March 2026 | final | 71 | 4 (0) | [PDF](reports/2026-03/matsim-libs-digest-2026-03.pdf) · [Markdown](reports/2026-03/matsim-libs-digest-2026-03.md) |
| February 2026 | final | 50 | 4 (0) | [PDF](reports/2026-02/matsim-libs-digest-2026-02.pdf) · [Markdown](reports/2026-02/matsim-libs-digest-2026-02.md) |
| January 2026 | final | 37 | 1 (0) | [PDF](reports/2026-01/matsim-libs-digest-2026-01.pdf) · [Markdown](reports/2026-01/matsim-libs-digest-2026-01.md) |
<!-- reports:end -->

A report for the running month or quarter is marked *preliminary* and is
replaced by the final version after the period ends.

## Schedule

- **1st of each month:** final report for the previous month, and the
  quarterly report of its quarter (final on January 1, April 1, July 1 and
  October 1, otherwise preliminary).
- **15th of each month:** preliminary report for the running month, and the
  preliminary report of the running quarter.

The reports are currently produced by a scheduled Claude task that runs the
steps below, reviews the diffs and commits the result. The workflow
`.github/workflows/digest.yml` can do the monthly part in GitHub Actions; it is
manual for now (see the comment in the file to switch over).

## How it works

```
digest/fetch_metadata.py →  metadata/<month>.json           GitHub handles, open PRs (GitHub API)
digest/collect.py        →  reports/<month>/data.json       facts from git
assessment (Claude)      →  assessments/<month>.json        judgements and texts
digest/render.py         →  reports/<month>/*.pdf, *.md     monthly layout
assessment (Claude)      →  assessments/<YYYY>-Q<n>.json    quarterly highlights and one-liners
digest/quarter.py        →  reports/<YYYY>-Q<n>/*.pdf, *.md quarterly layout
digest/index.py          →  report tables in this README and reports/README.md
```

1. **Metadata.** The workflow `pr-metadata.yml` fetches the GitHub handles of
   the PR authors and the open PRs from the API (built-in token, public data).
2. **Collect.** matsim-libs merges PRs as squash commits, enforces Conventional
   Commits titles and flags breaking changes with `!` or `BREAKING CHANGE:`. The
   first-parent history of `main` therefore yields PR number, type, scope, merge
   time, files, lines and diff signals (public signatures, config groups,
   DTD/XSD, events).
3. **Assess.** Claude reads the data and the diffs and writes impact, breaking
   verdict and texts, following `prompts/assess.md`. Without this step a
   heuristic is used (marked with `*` in the table).
4. **Render.** ReportLab builds the PDF (A4, linked PRs, bookmarks); the
   Markdown version suits GitHub.
5. **Quarter.** `digest/quarter.py` combines the three monthly reports with a
   short quarterly assessment (highlights, one line per breaking change, a few
   further notable changes; see `prompts/assess.md`). It refuses to render if a
   breaking change lacks its line.

## Privacy

Contributors appear with their GitHub handle only. Names and e-mail addresses
from commit metadata are not used, the published data files contain no commit
messages, and the report texts do not name people. If you would rather not be
listed, please open an issue.

## Run locally

```bash
pip install -r requirements.txt
git clone --single-branch --shallow-since=2026-09-15 https://github.com/matsim-org/matsim-libs ../matsim-libs
python3 digest/collect.py --repo ../matsim-libs --month 2026-11 --metadata metadata/2026-11.json \
  --out work/2026-11.json --public-out reports/2026-11/data.json
python3 digest/render.py --data reports/2026-11/data.json --assessment assessments/2026-11.json \
  --pdf reports/2026-11/matsim-libs-digest-2026-11.pdf --md reports/2026-11/matsim-libs-digest-2026-11.md \
  --meta reports/2026-11/meta.json
python3 digest/quarter.py 2026-Q4 --check   # lists breaking changes still missing a line
python3 digest/quarter.py 2026-Q4
python3 digest/index.py
```

`digest/fetch_metadata.py` needs a `GITHUB_TOKEN`; without metadata, handles
fall back to GitHub noreply addresses.

## Fonts

Fira Sans (SIL Open Font License, `fonts/OFL-FiraSans.txt`), DejaVu Sans and
DejaVu Sans Mono (Bitstream Vera license, `fonts/LICENSE-DejaVu.txt`).
