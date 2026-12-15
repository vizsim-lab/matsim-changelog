# matsim-changelog

An unofficial monthly digest of the pull requests merged into
[matsim-org/matsim-libs](https://github.com/matsim-org/matsim-libs). For every
merged PR it shows the area (core or contrib), type, impact, whether it breaks
compatibility, what it affects (API, config, input, output, events, results) and
the lines added and removed. Short texts explain the notable changes. Each
report comes as a PDF and as Markdown.

## Reports

<!-- reports:start -->
| Month | Status | PRs | Breaking (flagged) | Report |
|---|---|---:|---:|---|
| December 2026 | preliminary, as of Dec 15 | 35 | 5 (1) | [PDF](reports/2026-12/matsim-libs-digest-2026-12.pdf) · [Markdown](reports/2026-12/matsim-libs-digest-2026-12.md) |
| November 2026 | final | 46 | 3 (0) | [PDF](reports/2026-11/matsim-libs-digest-2026-11.pdf) · [Markdown](reports/2026-11/matsim-libs-digest-2026-11.md) |
| October 2026 | final | 24 | 2 (0) | [PDF](reports/2026-10/matsim-libs-digest-2026-10.pdf) · [Markdown](reports/2026-10/matsim-libs-digest-2026-10.md) |
<!-- reports:end -->

A report for the running month is marked *preliminary* and is replaced by the
final version after the month ends.

## Schedule

- **1st of each month:** final report for the previous month.
- **15th of each month:** preliminary report for the running month.

The reports are currently produced by a scheduled Claude task that runs the
steps below, reviews the diffs and commits the result. The workflow
`.github/workflows/digest.yml` can do the same in GitHub Actions; it is manual
for now (see the comment in the file to switch over).

## How it works

```
digest/fetch_metadata.py →  metadata/<month>.json         GitHub handles, open PRs (GitHub API)
digest/collect.py        →  reports/<month>/data.json     facts from git
assessment (Claude)      →  assessments/<month>.json      judgements and texts
digest/render.py         →  reports/<month>/*.pdf, *.md   layout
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
python3 digest/index.py
```

`digest/fetch_metadata.py` needs a `GITHUB_TOKEN`; without metadata, handles
fall back to GitHub noreply addresses.

## Fonts

Fira Sans (SIL Open Font License, `fonts/OFL-FiraSans.txt`), DejaVu Sans and
DejaVu Sans Mono (Bitstream Vera license, `fonts/LICENSE-DejaVu.txt`).
