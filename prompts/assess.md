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
- `matsim-libs/`: a clone with the history of the month. Tools:
  - `python3 digest/triage.py work/<MONTH>.json --details` lists all PRs, one
    line each, with production-code lines, diff signals and a heuristic verdict;
    `*` marks the PRs whose diff you must read. Major dependency updates are
    printed for every PR.
  - `python3 digest/pr.py <number> --stat` (or `--diff --main-only`,
    `--path '*Config*'`, `--file <path>`) shows a PR with its description and
    its diff against the first parent. Always look PRs up this way: a few PRs
    are real merge commits whose subject does not end in `(#<number>)`.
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
3. Rate breaking and impact with the scale below. It is the same for every
   month; the examples come from 2026.
4. `affects`: a subset of `API`, `Config`, `Input`, `Output`, `Events`,
   `Results`, `Build`.
5. Group related PRs into topics (e.g. a series in one contrib, several fixes in
   one module). Every PR with impact `high`/`medium` or breaking other than `no`
   belongs to a topic; unimportant PRs do not need one.

## Rating scale

**Breaking**

- `yes`: flagged by the author (`!` or `BREAKING CHANGE:`; keep every flagged
  one), or something that worked before stops working for everyone who uses the
  changed element as intended: public API that user code calls, implements or
  extends is removed or renamed (also long-deprecated API); a config parameter
  or parameter set is removed or renamed; command-line options of a command are
  removed or change meaning; output files, columns, events or attributes are
  renamed, removed or change meaning.
  Examples: #4699 (outputs `.zst` instead of `.gz`), #4701 (DRT parameter
  renamed), #4820 (`MobsimEngine` hook renamed), #4894 (new abstract method in
  `LeastCostPathCalculator`), #5103 (command options removed), #5110 (`--output`
  becomes a directory), #5253 (deprecated class removed).
- `possible`: the change only bites in special setups, or touches parts that
  user code rarely references directly: internals that modules install
  (engines, handlers), API added within the last few months, the distributed
  simulation (DSim), playground packages, legacy syntax deprecated long ago.
  Examples: #4834 (EV handler replaced), #5220 (`TypicalDurationCalculator`,
  added three months earlier), #5181 and #5249 (DSim config), #4519 (old
  underscore syntax for scoring parameters), #5007 (fallback binding removed).
- `no`: everything else. New optional parameters, attributes or columns
  appended at the end are not breaking. Changed defaults are not breaking;
  they raise the impact and get `Results`.

**Impact**: who has to read about the change.

- `high`: most users or most runs. A core default or core behaviour changes the
  outputs or results of typical runs, runs that worked before now abort, or
  widely used core API, config or output formats break. Rare: a few per
  quarter at most.
  Examples: #4699 (zst outputs), #4680 (scale-factor check aborts runs), #4738
  (new PT boarding events), #4981 (congested travel times for all network
  modes).
- `medium`: users of one feature or contrib. They have to change code, config
  or scripts, or they get noticeably different results in normal use of the
  feature (not only in edge cases); or a substantial new feature (new contrib,
  new mode of operation, new analysis with its own output); or a performance
  change they will notice.
  Examples: #4701, #4820, #4752 (consistent access/egress travel times), #4908
  (time mutation no longer capped at 24:00), #4859 (opt-in CH router), #5143
  (time-dependent DRT service), #5153 (lost network change events), #5310
  (kinematicWaves inflow, not the default dynamics), #5336 (EV API).
- `low`: everything else: internal refactoring and maintenance; fixes of
  crashes, edge cases or rarely used options; small new options; changes inside
  DSim unless DSim users have to act; deprecations without removal; removal of
  long-deprecated API; analysis and dashboard tweaks; tests, docs, build, CI and
  dependency updates (unless a major update affects downstream builds).
  Examples: #4887 (FISS travel time fix), #5115 (accessors deprecated), #5217
  (DSim reproducibility), #5247 (new optional DRT constraint), #5272 (railsim
  fix after reversals), #5253.

Rate each PR on its own, then compare with neighbouring months: a month with
many `medium` ratings should have many substantial changes, not a lower bar.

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
