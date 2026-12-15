# Task: assess and summarise the merged pull requests of one month

You write the judgements and texts for the monthly change digest of
matsim-org/matsim-libs. The facts are already collected; you add judgement and text.

## Inputs

- `work/<MONTH>.json`, written by `digest/collect.py` (the published
  `reports/<MONTH>/data.json` is the same without commit bodies). Per PR: number,
  title (Conventional Commits), commit message (= PR description or the squashed
  commits), author, merge time, changed files with area, kind and lines,
  `signals` (hints at API, config, format and event changes), `breaking_marker`
  (title with `!` or a `BREAKING CHANGE:` footer), Dependabot updates.
- `matsim-libs/`: a clone with the history of the month. Read diffs with
  `git -C matsim-libs show --stat <sha>` and `git -C matsim-libs show <sha> -- <path>`.
- `assessments/<MONTH>.json` may already exist from a preliminary run in the
  middle of the month. Then update it: keep the judgements of unchanged PRs,
  add the new PRs, and revise highlights and topics.

## Procedure

1. Read the data file completely.
2. For every PR that changes production code (`by_kind.main` or `resources`),
   check in the diff whether users will notice something:
   - removed or renamed public classes, methods, interfaces; changed interface
     signatures; a record turned into an interface, and the like
   - config: removed or renamed parameters or parameter sets in `*ConfigGroup`,
     `*Params` or `*Parameters`; changed defaults
   - input formats: DTD/XSD, readers and parsers, CSV column names, attribute names
   - outputs: writers, new or renamed columns, new files
   - events: new event types, new or removed attributes, changed meaning
     (e.g. negative values, additional events)
   - behaviour: changed results (scores, travel times, KPIs)
3. Breaking:
   - `yes`: flagged as breaking, OR shown by the diff: existing code, configs or
     input files stop working, or output formats change incompatibly. Keep
     every flagged breaking change.
   - `possible`: API changes in very new or rarely used parts.
   - `no`: everything else. New optional parameters or attributes are not breaking.
4. Impact: `high` (many users need to act, or results of widely used components
   change), `medium` (new features or changed results in one contrib), `low`
   (internal changes, tests, small fixes, build).
5. `affects`: a subset of `API`, `Config`, `Input`, `Output`, `Events`,
   `Results`, `Build`.
6. Group related PRs into topics (e.g. a series in one contrib, several fixes in
   one module). Every PR with impact `high`/`medium` or breaking other than `no`
   belongs to a topic; unimportant PRs do not need one.

## Writing rules

- English, factual, short sentences. Class, file and parameter names in
  backticks. Refer to PRs as `#1234` (they become links); use `**bold**` sparingly.
- Do not name people in the texts, neither real names nor handles. The table
  already shows the GitHub handle of each PR's author.
- Only statements that the diff or the commit text supports. Do not invent, do
  not present guesses as facts. When in doubt, leave it out.
- Name unflagged breaking changes clearly and say concretely what changes.
- Add an `action` ("What to do") only when users actually need to do or watch
  something.
- `tldr`: at most 6 points, most important first. If there are breaking
  changes, the first point summarises them.

## Output

Write exactly one file, `assessments/<MONTH>.json`, following the schema of
`assessments/2026-12.json`:

```json
{
  "language": "en",
  "assessed_by": "Claude (<model>), based on diffs and commit/PR texts",
  "tldr": ["…"],
  "prs": {"5323": {"impact": "high", "breaking": "yes", "affects": ["Output", "Results"]}},
  "topics": [
    {"title": "…", "prs": [5323, 5319], "summary": "… or null",
     "items": [{"pr": 5323, "text": "…"}, {"pr": null, "text": "… (#5319)"}], "action": "… or null"}
  ],
  "dependencies_note": "… or null"
}
```

`prs` needs an entry for **every** PR in the data file. Optional per PR:
`"type_label"` for titles that do not follow Conventional Commits. Finally,
check that the file is valid JSON (`python3 -m json.tool <file>`).

## Quarterly report

The quarterly report (`digest/quarter.py <YYYY>-Q<n>`) summarises the three
monthly reports of a quarter. Its judgements (impact, breaking, affects, area)
come from the monthly assessments; do not change them for the quarter. Write
`assessments/<YYYY>-Q<n>.json`:

```json
{
  "language": "en",
  "assessed_by": "Claude (<model>), based on diffs and commit/PR texts",
  "highlights": ["**Breaking changes:** …", "…"],
  "breaking": {"5323": "One line: what changes and for whom."},
  "notable": {"5310": "One line."}
}
```

- `highlights`: 5 to 7 points across the whole quarter, most important first.
  The first point summarises the breaking changes; another one names changes
  that alter simulation results, if there are any. Group by theme, not by month.
- `breaking`: one line for **every** PR of the quarter whose monthly verdict is
  `yes` or `possible`, at most about 25 words: what changes and who is
  affected. `python3 digest/quarter.py <YYYY>-Q<n> --check` lists missing lines.
- `notable`: 6 to 10 further PRs without breaking effect that a MATSim user
  should know about (changed results, new features, important fixes), one line
  each.
- The writing rules above apply. Base every line on the monthly texts or the
  diff; when a later PR corrected an earlier change, say so (e.g. "fixed in
  June, #5016").

While a month of the quarter is still preliminary, the quarterly report is
preliminary too; update its assessment together with the monthly one.
