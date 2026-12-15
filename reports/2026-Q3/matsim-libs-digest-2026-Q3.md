# matsim-libs change digest: Q3 2026 (July – September 2026)

`main` up to `3b28a70` · generated Dec 15, 2026

**112** merged PRs · **26** contributors · **+39,002 / −19,623** lines · **4** breaking changes (1 flagged), **7** possibly breaking

| Month | PRs | Contributors | Lines +/− | Breaking (flagged) | Possible | Monthly report |
|---|---:|---:|---:|---:|---:|---|
| July | 52 | 15 | +6,677 / −3,887 | 2 (1) | 1 | [PDF](../2026-07/matsim-libs-digest-2026-07.pdf) · [Markdown](../2026-07/matsim-libs-digest-2026-07.md) |
| August | 34 | 9 | +29,246 / −14,723 | 2 (0) | 4 | [PDF](../2026-08/matsim-libs-digest-2026-08.pdf) · [Markdown](../2026-08/matsim-libs-digest-2026-08.md) |
| September | 26 | 9 | +3,079 / −1,013 | 0 (0) | 2 | [PDF](../2026-09/matsim-libs-digest-2026-09.pdf) · [Markdown](../2026-09/matsim-libs-digest-2026-09.md) |

## Highlights of the quarter

- **Breaking changes:** four, one of them flagged: the OSM bicycle reader stores the `bicycle=*` access value in the link attribute `bicycle` instead of `bike` ([#5066](https://github.com/matsim-org/matsim-libs/pull/5066)), custom least-cost path calculators must implement `setNoPathBehavior(…)` ([#4894](https://github.com/matsim-org/matsim-libs/pull/4894)), `counts-from-bast` writes a directory instead of a file ([#5110](https://github.com/matsim-org/matsim-libs/pull/5110)), and the small-scale commercial traffic generation dropped two command-line options ([#5103](https://github.com/matsim-org/matsim-libs/pull/5103)). Seven more are possible, mostly in the access to scoring parameters.
- **Scoring:** scoring parameter sets per subpopulation got clearer accessors and stricter VSP checks ([#5115](https://github.com/matsim-org/matsim-libs/pull/5115), [#5116](https://github.com/matsim-org/matsim-libs/pull/5116), [#5120](https://github.com/matsim-org/matsim-libs/pull/5120)), and typical durations can be set per activity ([#5089](https://github.com/matsim-org/matsim-libs/pull/5089)).
- **DRT:** service times, stop networks and service areas can depend on the time of day ([#5143](https://github.com/matsim-org/matsim-libs/pull/5143)); walk distances of all constraint sets take effect ([#5142](https://github.com/matsim-org/matsim-libs/pull/5142)); rebalancing is faster ([#5156](https://github.com/matsim-org/matsim-libs/pull/5156)).
- **Fixes with effect on results:** BASt counts were shifted by one hour ([#5109](https://github.com/matsim-org/matsim-libs/pull/5109)), network change events with the same start time on a link got lost ([#5153](https://github.com/matsim-org/matsim-libs/pull/5153)), and decongestion tolls used the link leave time ([#5176](https://github.com/matsim-org/matsim-libs/pull/5176)).
- **Tools and performance:** faster PT skims ([#4992](https://github.com/matsim-org/matsim-libs/pull/4992)) and network cleaning ([#5050](https://github.com/matsim-org/matsim-libs/pull/5050)), counts from BASt aggregated by weekday and date range ([#5110](https://github.com/matsim-org/matsim-libs/pull/5110)), and a revived pseudosimulation ([#5122](https://github.com/matsim-org/matsim-libs/pull/5122)).

## Breaking changes

| PR | Month | Area | Breaking | What changes | Affects |
|---|---|---|---|---|---|
| [#4894](https://github.com/matsim-org/matsim-libs/pull/4894) | Jul | core | **Yes** (not flagged) | `LeastCostPathCalculator` has the new method `setNoPathBehavior(…)` without a default; custom implementations must add it. | API |
| [#5066](https://github.com/matsim-org/matsim-libs/pull/5066) | Jul | osm | **Yes** (flagged) | The OSM bicycle reader writes the `bicycle=*` value to the link attribute `bicycle` instead of `bike`. | Input, Output |
| [#5110](https://github.com/matsim-org/matsim-libs/pull/5110) | Aug | application | **Yes** (not flagged) | `counts-from-bast` writes one subdirectory per aggregation; `--output` is now a directory. | Output, API |
| [#5103](https://github.com/matsim-org/matsim-libs/pull/5103) | Aug | small-scale-traffic-generation | **Yes** (not flagged) | Commercial traffic generation: builders replace constructors, and the options `--network` and `--pathOutput` were removed. | API |
| [#5045](https://github.com/matsim-org/matsim-libs/pull/5045) | Jul | small-scale-traffic-generation | Possible | Commercial demand generation: classes were renamed, e.g. `TrafficVolumeGeneration` to `TrafficVolumesGenerator`. | API |
| [#5116](https://github.com/matsim-org/matsim-libs/pull/5116) | Aug | core | Possible | The VSP check expects one scoring parameter set per subpopulation plus a default set; with checking level `abort`, other configs stop the run. | Config |
| [#5120](https://github.com/matsim-org/matsim-libs/pull/5120) | Aug | core | Possible | `ScoringConfigGroup.getMarginalUtilityOfMoney(String)` and `getMarginalUtlOfWaiting_utils_hr(String)` were removed. | API |
| [#5142](https://github.com/matsim-org/matsim-libs/pull/5142) | Aug | dvrp | Possible | `AccessEgressFacilityFinder.findFacilities(…)` receives the whole routing request; `maxWalkDistance` of non-default constraint sets now applies. | Results, API |
| [#5122](https://github.com/matsim-org/matsim-libs/pull/5122) | Aug | pseudosimulation | Possible | The pseudosimulation was split into smaller classes; its internal APIs changed. | API, Config |
| [#5152](https://github.com/matsim-org/matsim-libs/pull/5152) | Sep | small-scale-traffic-generation | Possible | Commercial traffic generation: fewer public classes and methods, renamed methods. | API |
| [#5181](https://github.com/matsim-org/matsim-libs/pull/5181) | Sep | core | Possible | The DSim config parameter `threadScheduling` is now `taskScheduling`. | Config |

## Further notable changes

| PR | Month | Area | Impact | What changes |
|---|---|---|---|---|
| [#5089](https://github.com/matsim-org/matsim-libs/pull/5089) | Jul | core | Medium | Per-activity typical durations in the Charypar-Nagel activity scoring, from the activity attribute `typicalDuration`. |
| [#5109](https://github.com/matsim-org/matsim-libs/pull/5109) | Aug | application | Medium | Counts from BASt were shifted by one hour; they now use hours 0 to 23. |
| [#5143](https://github.com/matsim-org/matsim-libs/pull/5143) | Aug | drt | Medium | Time-dependent DRT service: booking windows, each optionally with its own stop network and service area. |
| [#5156](https://github.com/matsim-org/matsim-libs/pull/5156) | Sep | drt | Medium | Faster min-cost-flow rebalancing in DRT, with an optional `maxRelocationDistance`. |
| [#5153](https://github.com/matsim-org/matsim-libs/pull/5153) | Sep | core | Medium | All network change events on a link with the same start time are kept; before, runs failed or used invalid link values. |
| [#5176](https://github.com/matsim-org/matsim-libs/pull/5176) | Sep | decongestion | Medium | Decongestion pricing charges tolls by link enter time instead of link leave time. |

## What to do

- **Jul · Network: OSM bicycle attributes:** Scripts that read the OSM bicycle access value from the `bike` link attribute must read `bicycle`; networks created earlier keep the old key.
- **Jul · Core API: routing and scoring:** Implement `setNoPathBehavior(…)` in custom least-cost path calculators.
- **Aug · Scoring parameters per subpopulation:** Replace deprecated scoring accessors. Setups that use VSP checking at level abort need one scoring parameter set per subpopulation and a default set.
- **Aug · Counts from BASt:** Recreate counts from BASt data and adjust scripts to the new output directory.
- **Aug · Commercial traffic:** Remove `--network` and `--pathOutput` from calls of the small-scale commercial traffic generation; network and output directory come from the config.
- **Sep · Core fixes with effect on results:** Scenarios with several network change events per link and start time should be rerun.
- **Sep · Distributed simulation:** Rename `threadScheduling` to `taskScheduling` in DSim configs.

## Activity by area

| Area | PRs | Lines +/− | Breaking | Possible |
|---|---:|---:|---:|---:|
| Build & CI | 38 | +362 / −140 | – | – |
| core | 29 | +6,612 / −2,778 | 1 | 3 |
| application | 11 | +12,762 / −10,912 | 1 | – |
| small-scale-traffic-generation | 6 | +3,296 / −2,201 | 1 | 2 |
| vsp | 6 | +1,439 / −28 | – | – |
| sbb-extensions | 3 | +158 / −33 | – | – |
| drt | 2 | +2,977 / −62 | – | – |
| emissions | 2 | +228 / −6 | – | – |
| freight | 2 | +30 / −7 | – | – |
| osm | 2 | +25 / −5 | 1 | – |
| 9 other areas | 11 | +11,113 / −3,451 | – | 2 |

## Dependencies: major updates

- GitHub Actions (CI only): `actions/checkout` → 7 ([#5030](https://github.com/matsim-org/matsim-libs/pull/5030), Jul), `actions/setup-java` → 6 ([#5144](https://github.com/matsim-org/matsim-libs/pull/5144), Sep), `advanced-security/maven-dependency-submission-action` → 6.0.1 ([#5164](https://github.com/matsim-org/matsim-libs/pull/5164), Sep), `burnett01/rsync-deployments` → 9 ([#5030](https://github.com/matsim-org/matsim-libs/pull/5030), Jul), `codecov/codecov-action` → 7 ([#5030](https://github.com/matsim-org/matsim-libs/pull/5030), Jul)
