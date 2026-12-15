# matsim-libs change digest: September 2026

`main` up to `3b28a70` · generated Dec 15, 2026

**26** merged PRs · **9** contributors · **+3,079 / −1,013** lines · **0** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none flagged. Users of the distributed simulation must rename `threadScheduling` to `taskScheduling` in the DSim config ([#5181](https://github.com/matsim-org/matsim-libs/pull/5181)); the small-scale commercial traffic generation exposes fewer public classes ([#5152](https://github.com/matsim-org/matsim-libs/pull/5152)).
- **Network change events:** several change events on the same link with the same start time are all kept; before, the last one replaced the others ([#5153](https://github.com/matsim-org/matsim-libs/pull/5153)).
- **Fixes with effect on results:** decongestion pricing charges tolls by link enter time ([#5176](https://github.com/matsim-org/matsim-libs/pull/5176)).
- **DRT:** min-cost-flow rebalancing is faster and can cap the relocation distance ([#5156](https://github.com/matsim-org/matsim-libs/pull/5156)).
- **Distributed simulation:** configurable idle strategy, faster modules and partitioning after the first routing ([#5150](https://github.com/matsim-org/matsim-libs/pull/5150), [#5189](https://github.com/matsim-org/matsim-libs/pull/5189), [#5167](https://github.com/matsim-org/matsim-libs/pull/5167)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#5150](https://github.com/matsim-org/matsim-libs/pull/5150) | core | Make IdleStrategy in Threadpool configurable | Feature | Low | – | Config | +152 / −73 | Sep 1 |
| [#5153](https://github.com/matsim-org/matsim-libs/pull/5153) | core | keep every change event when several share a start time | Fix | Medium | – | Results | +361 / −64 | Sep 5 |
| [#5163](https://github.com/matsim-org/matsim-libs/pull/5163) | core | support ZIP as a compression format in IOUtils | Feature | Low | – | Input | +85 / −2 | Sep 7 |
| [#5167](https://github.com/matsim-org/matsim-libs/pull/5167) | core | decouple serialization and message type registry | Refactoring | Low | – | – | +683 / −372 | Sep 11 |
| [#5169](https://github.com/matsim-org/matsim-libs/pull/5169) | core | add decideOnCoordForActivity overload without Scenario | Feature | Low | – | API | +17 / −5 | Sep 11 |
| [#5181](https://github.com/matsim-org/matsim-libs/pull/5181) | core | change `threadScheduling` to `taskScheduling` | Refactoring | Low | Possible | Config | +13 / −13 | Sep 21 |
| [#5189](https://github.com/matsim-org/matsim-libs/pull/5189) | core | Improve several modules for DSim | Performance | Medium | – | – | +1,023 / −94 | Sep 25 |
| [#5193](https://github.com/matsim-org/matsim-libs/pull/5193) | core | Standardize sample percentage labels | Fix | Low | – | Output | +45 / −43 | Sep 29 |
| [#5178](https://github.com/matsim-org/matsim-libs/pull/5178) | application | add comments and warnings to faulty noise summation methods | Docs | Low | – | – | +36 / −6 | Sep 15 |
| [#5185](https://github.com/matsim-org/matsim-libs/pull/5185) | application | fix naming for population sample size <= 0.1pct | Fix | Low | – | Output | +8 / −0 | Sep 22 |
| [#5176](https://github.com/matsim-org/matsim-libs/pull/5176) | decongestion | Correct toll calculation | Fix | Medium | – | Results | +24 / −6 | Sep 15 |
| [#5156](https://github.com/matsim-org/matsim-libs/pull/5156) | drt | performance tweaks for min cost flow rebalancing, including max distance cap for relocations | Performance | Medium | – | Config | +197 / −5 | Sep 2 |
| [#5158](https://github.com/matsim-org/matsim-libs/pull/5158) | pseudosimulation | count SpotBugs findings, not lines that contain one | Fix | Low | – | – | +4 / −2 | Sep 4 |
| [#5152](https://github.com/matsim-org/matsim-libs/pull/5152) | small-scale-traffic-generation | reduce public footprint; adjust naming of variables and methods; add comments and questions | Maintenance | Low | Possible | API | +379 / −282 | Sep 2 |
| [#5148](https://github.com/matsim-org/matsim-libs/pull/5148) | Build & CI | bump the bag-of-cats group across 1 directory with 6 updates | Build | Low | – | Build | +6 / −6 | Sep 1 |
| [#5149](https://github.com/matsim-org/matsim-libs/pull/5149) | Build & CI | bump fory.version from 1.6.1 to 1.7.0 | Build | Low | – | Build | +1 / −1 | Sep 1 |
| [#5144](https://github.com/matsim-org/matsim-libs/pull/5144) | Build & CI | bump the github-actions group across 1 directory with 2 updates | Build | Low | – | Build | +10 / −10 | Sep 1 |
| [#5155](https://github.com/matsim-org/matsim-libs/pull/5155) | Build & CI | bump the bag-of-cats group across 1 directory with 2 updates | Build | Low | – | Build | +2 / −2 | Sep 3 |
| [#5159](https://github.com/matsim-org/matsim-libs/pull/5159) | Build & CI | bump fory.version from 1.7.0 to 1.7.1 | Build | Low | – | Build | +1 / −1 | Sep 6 |
| [#5164](https://github.com/matsim-org/matsim-libs/pull/5164) | Build & CI | bump advanced-security/maven-dependency-submission-action | Build | Low | – | Build | +1 / −1 | Sep 9 |
| [#5166](https://github.com/matsim-org/matsim-libs/pull/5166) | Build & CI | bump the bag-of-cats group across 1 directory with 16 updates | Build | Low | – | Build | +19 / −13 | Sep 10 |
| [#5175](https://github.com/matsim-org/matsim-libs/pull/5175) | Build & CI | bump the bag-of-cats group across 1 directory with 3 updates | Build | Low | – | Build | +3 / −3 | Sep 15 |
| [#5174](https://github.com/matsim-org/matsim-libs/pull/5174) | Build & CI | bump github/codeql-action in the github-actions group | Build | Low | – | Build | +3 / −3 | Sep 15 |
| [#5173](https://github.com/matsim-org/matsim-libs/pull/5173) | Build & CI | bump org.apache.fory:fory-core from 1.7.1 to 1.7.2 | Build | Low | – | Build | +1 / −1 | Sep 15 |
| [#5179](https://github.com/matsim-org/matsim-libs/pull/5179) | Build & CI | bump org.apache.fory:fory-core from 1.7.2 to 1.7.3 | Build | Low | – | Build | +1 / −1 | Sep 17 |
| [#5177](https://github.com/matsim-org/matsim-libs/pull/5177) | Build & CI | bump the bag-of-cats group across 1 directory with 4 updates | Build | Low | – | Build | +4 / −4 | Sep 17 |

## Notable changes

### Core fixes with effect on results

[#5153](https://github.com/matsim-org/matsim-libs/pull/5153) · [#5176](https://github.com/matsim-org/matsim-libs/pull/5176)

- **[#5153](https://github.com/matsim-org/matsim-libs/pull/5153)** Network change events are kept even when several on the same link share a start time. Before, a second event at the same second replaced the first; the run then failed or, worse, kept invalid link values such as a lane count of zero at all times.
- **[#5176](https://github.com/matsim-org/matsim-libs/pull/5176)** Decongestion pricing charges tolls by link enter time, the same time base on which congestion is measured; before, the link leave time was used.

> **What to do:** Scenarios with several network change events per link and start time should be rerun.

### DRT rebalancing

[#5156](https://github.com/matsim-org/matsim-libs/pull/5156)

- **[#5156](https://github.com/matsim-org/matsim-libs/pull/5156)** Min-cost-flow rebalancing builds its transport problem faster. New parameter `maxRelocationDistance` limits the straight-line distance of relocations; it is unlimited by default.

### Distributed simulation

[#5150](https://github.com/matsim-org/matsim-libs/pull/5150) · [#5181](https://github.com/matsim-org/matsim-libs/pull/5181) · [#5189](https://github.com/matsim-org/matsim-libs/pull/5189) · [#5167](https://github.com/matsim-org/matsim-libs/pull/5167)

- **[#5150](https://github.com/matsim-org/matsim-libs/pull/5150)** The idle strategy of the thread pool can be configured; `BusyThreadpool` was renamed to `DSimThreadpool`.
- **[#5181](https://github.com/matsim-org/matsim-libs/pull/5181)** The DSim config parameter `threadScheduling` is now `taskScheduling` (values `eager`, `backoff`).
- **[#5189](https://github.com/matsim-org/matsim-libs/pull/5189)** Several modules were sped up for DSim, and partitioning happens in the first iteration after the population has been routed.
- **[#5167](https://github.com/matsim-org/matsim-libs/pull/5167)** The message type registry was separated from serialization.

> **What to do:** Rename `threadScheduling` to `taskScheduling` in DSim configs.

### Small-scale commercial traffic and samples

[#5152](https://github.com/matsim-org/matsim-libs/pull/5152) · [#5193](https://github.com/matsim-org/matsim-libs/pull/5193) · [#5185](https://github.com/matsim-org/matsim-libs/pull/5185)

- **[#5152](https://github.com/matsim-org/matsim-libs/pull/5152)** Maintenance: fewer public classes and methods, renamed variables and methods, more documentation.
- **[#5193](https://github.com/matsim-org/matsim-libs/pull/5193)** Sample size labels in file names are created by `PopulationUtils.getSampleLabel(…)` (for example `0.1pct` for a 0.1 percent sample) and used consistently.

## Dependencies: major updates

- `actions/setup-java` 5 → 6 ([#5144](https://github.com/matsim-org/matsim-libs/pull/5144))
- `advanced-security/maven-dependency-submission-action` 5.0.0 → 6.0.1 ([#5164](https://github.com/matsim-org/matsim-libs/pull/5164))
