# matsim-libs change digest: February 2026

`main` up to `d6b9de6` · generated Dec 15, 2026

**50** merged PRs · **10** contributors · **+12,028 / −2,968** lines · **4** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none of the 50 PRs is flagged, yet four break existing setups: output files are compressed with zst instead of gzip by default ([#4699](https://github.com/matsim-org/matsim-libs/pull/4699)), configs abort when `storageCapacityFactor` differs from `flowCapacityFactor` ([#4680](https://github.com/matsim-org/matsim-libs/pull/4680)), the DRT parameter `lateDiversionthreshold` is renamed ([#4701](https://github.com/matsim-org/matsim-libs/pull/4701)), and `SimWrapperConfigGroup.Mode` is renamed ([#4691](https://github.com/matsim-org/matsim-libs/pull/4691)).
- **Outputs:** every run now writes `.zst` files, e.g. `output_events.xml.zst`, unless `controller.compressionType` is set back to `gzip` ([#4699](https://github.com/matsim-org/matsim-libs/pull/4699)).
- **DRT:** the parallel unplanned request inserter was rebuilt, with a benchmarking framework ([#4713](https://github.com/matsim-org/matsim-libs/pull/4713)), plus fixes to the unscheduler and the prebooking queue ([#4702](https://github.com/matsim-org/matsim-libs/pull/4702), [#4703](https://github.com/matsim-org/matsim-libs/pull/4703)).
- **Scoring:** person-specific scoring parameters in the vsp contrib used a marginal utility of travelling 3600 times too large ([#4711](https://github.com/matsim-org/matsim-libs/pull/4711)).
- **Distributed simulation:** a busy thread pool ([#4668](https://github.com/matsim-org/matsim-libs/pull/4668)), serialization with Fory instead of Fury ([#4723](https://github.com/matsim-org/matsim-libs/pull/4723)) and events with inheritance ([#4733](https://github.com/matsim-org/matsim-libs/pull/4733)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#4668](https://github.com/matsim-org/matsim-libs/pull/4668) | core | Squeeze some performance by implementing a busy threadpool | Feature | Low | – | – | +615 / −46 | Feb 3 |
| [#4680](https://github.com/matsim-org/matsim-libs/pull/4680) | core | chained setters; commenting out a non-compiling (VTTS) test; vsp-chec… | Feature | High | **Yes** (not flagged) | Config, API | +390 / −276 | Feb 5 |
| [#4684](https://github.com/matsim-org/matsim-libs/pull/4684) | core | simplify MATSimApplication class and add test for null config | Refactoring | Low | Possible | API | +9 / −46 | Feb 5 |
| [#4689](https://github.com/matsim-org/matsim-libs/pull/4689) | core | add deterministic Random instance method for process identifiers | Feature | Low | – | – | +85 / −1 | Feb 5 |
| [#4696](https://github.com/matsim-org/matsim-libs/pull/4696) | core | App(config), if failing, no longer silently moves on to App() | Fix | Low | – | – | +4 / −1 | Feb 7 |
| [#4697](https://github.com/matsim-org/matsim-libs/pull/4697) | core | core maintenance triggered by dresden maintenance | Feature | Low | – | – | +79 / −39 | Feb 7 |
| [#4699](https://github.com/matsim-org/matsim-libs/pull/4699) | core | Change default compression to zst | Refactoring | High | **Yes** (not flagged) | Output, Config | +302 / −110 | Feb 10 |
| [#4723](https://github.com/matsim-org/matsim-libs/pull/4723) | core | Upgrade Fury version to 15.0 | Chore | Low | Possible | API, Build | +609 / −594 | Feb 17 |
| [#4734](https://github.com/matsim-org/matsim-libs/pull/4734) | core | also consider routing vehicle for same link routes | Fix | Low | – | Results | +7 / −6 | Feb 19 |
| [#4733](https://github.com/matsim-org/matsim-libs/pull/4733) | core | Support inheritance for Events | Feature | Low | – | – | +142 / −50 | Feb 19 |
| [#4732](https://github.com/matsim-org/matsim-libs/pull/4732) | core | Final fallback on `non_network_walk` | Feature | Low | – | Results | +14 / −2 | Feb 26 |
| [#4754](https://github.com/matsim-org/matsim-libs/pull/4754) | core | do not loose z coordinate while copying activities | Fix | Low | – | Output | +8 / −1 | Feb 27 |
| [#4708](https://github.com/matsim-org/matsim-libs/pull/4708) | application | Fix cases with activity on boundery links | Fix | Low | – | – | +4 / −4 | Feb 11 |
| [#4690](https://github.com/matsim-org/matsim-libs/pull/4690) | bicycle | cleanup the BicycleModule.  Should not change functionality | Refactoring | Low | – | – | +30 / −42 | Feb 5 |
| [#4705](https://github.com/matsim-org/matsim-libs/pull/4705) | distributed-simulation | Fix message exchange at the end of the simulation | Fix | Low | – | Results | +63 / −13 | Feb 16 |
| [#4681](https://github.com/matsim-org/matsim-libs/pull/4681) | drt | calculate time detour using ride time in DrtAnalysisControlerListener | Fix | Low | – | Output | +3 / −1 | Feb 4 |
| [#4702](https://github.com/matsim-org/matsim-libs/pull/4702) | drt | fix complex unscheduler bug | Fix | Low | – | Results | +11 / −3 | Feb 10 |
| [#4701](https://github.com/matsim-org/matsim-libs/pull/4701) | drt | fix max ride time bug | Fix | Medium | **Yes** (not flagged) | Config, Results | +11 / −8 | Feb 10 |
| [#4703](https://github.com/matsim-org/matsim-libs/pull/4703) | drt | fix prebookin queue bug | Fix | Low | – | Results | +5 / −1 | Feb 10 |
| [#4713](https://github.com/matsim-org/matsim-libs/pull/4713) | drt | Refactor parallel unplanned request inserter | Feature | Medium | – | Results | +4,452 / −245 | Feb 18 |
| [#4747](https://github.com/matsim-org/matsim-libs/pull/4747) | drt | for stop based drt services, write stop network in transit schedule format at simulation end | Feature | Low | – | Output | +79 / −2 | Feb 25 |
| [#4707](https://github.com/matsim-org/matsim-libs/pull/4707) | osm | merge links sequentially into network in SupersonicOsmNetworkReader | Feature | Low | – | Input | +25 / −22 | Feb 16 |
| [#4748](https://github.com/matsim-org/matsim-libs/pull/4748) | simwrapper | simwrapper contrib plotly add traces and filter | Feature | Low | – | Output | +136 / −1 | Feb 25 |
| [#4717](https://github.com/matsim-org/matsim-libs/pull/4717) | small-scale-traffic-generation | Disable test, to unblock our CI build. | Tests | Low | – | – | +32 / −30 | Feb 16 |
| [#4691](https://github.com/matsim-org/matsim-libs/pull/4691) | vsp | chained setters, some other things | Feature | Medium | **Yes** (not flagged) | API | +168 / −32 | Feb 6 |
| [#4711](https://github.com/matsim-org/matsim-libs/pull/4711) | vsp | PersonScoringParametersFromPersonAttributes utils/hour to utils/second conversion added | Fix | Medium | – | Results | +58 / −236 | Feb 12 |
| [#4456](https://github.com/matsim-org/matsim-libs/pull/4456) | vsp | changes related to agent-wise comparison | Feature | Medium | Possible | API, Output | +4,647 / −1,127 | Feb 16 |
| [#4674](https://github.com/matsim-org/matsim-libs/pull/4674) | Build & CI | bump org.apache.maven.plugins:maven-compiler-plugin | Build | Low | – | Build | +1 / −1 | Feb 3 |
| [#4676](https://github.com/matsim-org/matsim-libs/pull/4676) | Build & CI | bump grpc.version from 1.78.0 to 1.79.0 | Build | Low | – | Build | +1 / −1 | Feb 4 |
| [#4679](https://github.com/matsim-org/matsim-libs/pull/4679) | Build & CI | bump commons-cli:commons-cli from 1.5.0 to 1.11.0 | Build | Low | – | Build | +1 / −1 | Feb 5 |
| [#4687](https://github.com/matsim-org/matsim-libs/pull/4687) | Build & CI | bump com.github.luben:zstd-jni from 1.5.7-6 to 1.5.7-7 | Build | Low | – | Build | +1 / −1 | Feb 6 |
| [#4693](https://github.com/matsim-org/matsim-libs/pull/4693) | Build & CI | bump io.opentelemetry:opentelemetry-sdk | Build | Low | – | Build | +1 / −1 | Feb 11 |
| [#4692](https://github.com/matsim-org/matsim-libs/pull/4692) | Build & CI | bump io.aeron:aeron-all from 1.50.0 to 1.50.1 | Build | Low | – | Build | +1 / −1 | Feb 11 |
| [#4685](https://github.com/matsim-org/matsim-libs/pull/4685) | Build & CI | bump com.google.errorprone:error_prone_annotations | Build | Low | – | Build | +2 / −2 | Feb 11 |
| [#4709](https://github.com/matsim-org/matsim-libs/pull/4709) | Build & CI | bump org.apache.httpcomponents.core5:httpcore5 | Build | Low | – | Build | +2 / −2 | Feb 16 |
| [#4720](https://github.com/matsim-org/matsim-libs/pull/4720) | Build & CI | bump junit.version from 6.0.2 to 6.0.3 | Build | Low | – | Build | +1 / −1 | Feb 16 |
| [#4719](https://github.com/matsim-org/matsim-libs/pull/4719) | Build & CI | bump net.bytebuddy:byte-buddy from 1.18.4 to 1.18.5 | Build | Low | – | Build | +1 / −1 | Feb 16 |
| [#4726](https://github.com/matsim-org/matsim-libs/pull/4726) | Build & CI | Configure logging in the weekly deploy script. | CI | Low | – | – | +12 / −1 | Feb 18 |
| [#4728](https://github.com/matsim-org/matsim-libs/pull/4728) | Build & CI | bump org.jetbrains:annotations from 26.0.2-1 to 26.1.0 | Build | Low | – | Build | +2 / −2 | Feb 19 |
| [#4718](https://github.com/matsim-org/matsim-libs/pull/4718) | Build & CI | bump actions/upload-artifact in the github-actions group | Build | Low | – | Build | +2 / −2 | Feb 20 |
| [#4740](https://github.com/matsim-org/matsim-libs/pull/4740) | Build & CI | bump org.apache.maven.plugins:maven-surefire-plugin | Build | Low | – | Build | +1 / −1 | Feb 26 |
| [#4742](https://github.com/matsim-org/matsim-libs/pull/4742) | Build & CI | bump org.apache.maven.plugins:maven-failsafe-plugin | Build | Low | – | Build | +1 / −1 | Feb 26 |
| [#4744](https://github.com/matsim-org/matsim-libs/pull/4744) | Build & CI | bump org.apache.maven.plugins:maven-surefire-report-plugin | Build | Low | – | Build | +1 / −1 | Feb 26 |
| [#4741](https://github.com/matsim-org/matsim-libs/pull/4741) | Build & CI | bump org.scala-lang:scala-library from 3.8.1 to 3.8.2 | Build | Low | – | Build | +1 / −1 | Feb 26 |
| [#4753](https://github.com/matsim-org/matsim-libs/pull/4753) | Build & CI | bump software.amazon.awssdk:bom from 2.40.0 to 2.42.2 | Build | Low | – | Build | +1 / −1 | Feb 26 |
| [#4743](https://github.com/matsim-org/matsim-libs/pull/4743) | Build & CI | bump com.fasterxml.jackson:jackson-bom | Build | Low | – | Build | +1 / −1 | Feb 26 |
| [#4758](https://github.com/matsim-org/matsim-libs/pull/4758) | Build & CI | bump com.google.errorprone:error_prone_annotations | Build | Low | – | Build | +2 / −2 | Feb 27 |
| [#4756](https://github.com/matsim-org/matsim-libs/pull/4756) | Build & CI | bump com.google.protobuf:protobuf-java | Build | Low | – | Build | +2 / −2 | Feb 27 |
| [#4761](https://github.com/matsim-org/matsim-libs/pull/4761) | Build & CI | bump org.mockito:mockito-core from 5.21.0 to 5.22.0 | Build | Low | – | Build | +1 / −1 | Feb 27 |
| [#4760](https://github.com/matsim-org/matsim-libs/pull/4760) | Build & CI | bump org.mockito:mockito-junit-jupiter | Build | Low | – | Build | +1 / −1 | Feb 27 |

## Notable changes

### Core: zst compression and a strict scale-factor check

[#4699](https://github.com/matsim-org/matsim-libs/pull/4699) ⚠ · [#4680](https://github.com/matsim-org/matsim-libs/pull/4680) ⚠ · [#4696](https://github.com/matsim-org/matsim-libs/pull/4696) · [#4697](https://github.com/matsim-org/matsim-libs/pull/4697)

Two core changes affect almost every run. Neither is flagged as breaking.

- **[#4699](https://github.com/matsim-org/matsim-libs/pull/4699)** Output files are compressed with Zstandard by default (`controller.compressionType = zst`, level 3) instead of gzip, so they end in `.zst` instead of `.gz`, e.g. `output_events.xml.zst`. Scripts and viewers that expect `.gz` files fail until they read zst or the config sets `compressionType` back to `gzip`.
- **[#4680](https://github.com/matsim-org/matsim-libs/pull/4680)** The global config check aborts the run when `storageCapacityFactor` differs from `flowCapacityFactor` and, if a counts file is set, from the counts scale factor. The latter comparison was wrong, since the counts scale factor is the inverse of the sample size; it was corrected in June ([#5016](https://github.com/matsim-org/matsim-libs/pull/5016)). The tolerance is 0 and could not be changed in the config until May ([#4706](https://github.com/matsim-org/matsim-libs/pull/4706)). Many config setters now return the config group, so calls can be chained.
- Applications fail when `App(config)` cannot be built instead of silently falling back to `App()` ([#4696](https://github.com/matsim-org/matsim-libs/pull/4696), [#4697](https://github.com/matsim-org/matsim-libs/pull/4697)).

> **What to do:** Make output readers handle `.zst`, or set `controller.compressionType` to `gzip`. Use the same value for `storageCapacityFactor` and `flowCapacityFactor`.

### DRT: parameter rename, parallel insertion, fixes

[#4701](https://github.com/matsim-org/matsim-libs/pull/4701) ⚠ · [#4713](https://github.com/matsim-org/matsim-libs/pull/4713) · [#4702](https://github.com/matsim-org/matsim-libs/pull/4702) · [#4703](https://github.com/matsim-org/matsim-libs/pull/4703) · [#4681](https://github.com/matsim-org/matsim-libs/pull/4681)

- **[#4701](https://github.com/matsim-org/matsim-libs/pull/4701)** **Breaking (not flagged):** the constraint parameter `lateDiversionthreshold` is now spelled `lateDiversionThreshold`. Configs with the old spelling, including reused output configs, no longer load. The PR also fixes the max ride time in `DefaultDrtRouteConstraintsCalculator`.
- **[#4713](https://github.com/matsim-org/matsim-libs/pull/4713)** The parallel unplanned request inserter was refactored around a partitioning strategy with conflict resolution, and a DRT benchmarking framework with scenario and fleet generators was added.
- Fixes in the unscheduler ([#4702](https://github.com/matsim-org/matsim-libs/pull/4702)) and the prebooking queue ([#4703](https://github.com/matsim-org/matsim-libs/pull/4703)); DRT analysis computes the detour time from the ride time ([#4681](https://github.com/matsim-org/matsim-libs/pull/4681)).

> **What to do:** Rename `lateDiversionthreshold` to `lateDiversionThreshold` in DRT configs.

### SimWrapper, VTTS and application API

[#4691](https://github.com/matsim-org/matsim-libs/pull/4691) ⚠ · [#4456](https://github.com/matsim-org/matsim-libs/pull/4456) · [#4684](https://github.com/matsim-org/matsim-libs/pull/4684) · [#4748](https://github.com/matsim-org/matsim-libs/pull/4748)

- **[#4691](https://github.com/matsim-org/matsim-libs/pull/4691)** **Breaking (not flagged):** `SimWrapperConfigGroup.Mode` is now `SimWrapperConfigGroup.DefaultDashboardsMode`. Config files stay the same; code that sets the default dashboards must be adapted.
- **[#4456](https://github.com/matsim-org/matsim-libs/pull/4456)** The VTTS analysis moved from `playground.vsp.analysis.modules.VTTS` to `org.matsim.application.analysis.population` in the vsp contrib, with a new post-processing runner. `ExperiencedPlansServiceFactory` was removed from core.
- **[#4684](https://github.com/matsim-org/matsim-libs/pull/4684)** `MATSimApplication` no longer implements picocli's `IDefaultValueProvider`.
- **[#4748](https://github.com/matsim-org/matsim-libs/pull/4748)** SimWrapper Plotly plots can add traces and filters.

> **What to do:** Update code that uses `SimWrapperConfigGroup.Mode` or the old VTTS package.

### Distributed simulation

[#4723](https://github.com/matsim-org/matsim-libs/pull/4723) · [#4668](https://github.com/matsim-org/matsim-libs/pull/4668) · [#4733](https://github.com/matsim-org/matsim-libs/pull/4733) · [#4705](https://github.com/matsim-org/matsim-libs/pull/4705)

- **[#4723](https://github.com/matsim-org/matsim-libs/pull/4723)** Messages are serialized with Fory instead of Fury, and the serializer classes changed accordingly.
- A busy thread pool that can pause between iterations ([#4668](https://github.com/matsim-org/matsim-libs/pull/4668)), support for event class inheritance ([#4733](https://github.com/matsim-org/matsim-libs/pull/4733)) and the message exchange at the end of the simulation ([#4705](https://github.com/matsim-org/matsim-libs/pull/4705)).

### Other changes

[#4711](https://github.com/matsim-org/matsim-libs/pull/4711) · [#4732](https://github.com/matsim-org/matsim-libs/pull/4732) · [#4747](https://github.com/matsim-org/matsim-libs/pull/4747) · [#4707](https://github.com/matsim-org/matsim-libs/pull/4707)

- **[#4711](https://github.com/matsim-org/matsim-libs/pull/4711)** vsp: `PersonScoringParametersFromPersonAttributes` passed the marginal utility of travelling per hour where a value per second was expected. Scores of runs that use it change considerably.
- **[#4732](https://github.com/matsim-org/matsim-libs/pull/4732)** Routing falls back to `non_network_walk` as a last resort.
- **[#4747](https://github.com/matsim-org/matsim-libs/pull/4747)** Stop-based DRT services write their stop network in transit schedule format.
- **[#4707](https://github.com/matsim-org/matsim-libs/pull/4707)** `SupersonicOsmNetworkReader` merges links sequentially into the network.

## Dependencies: major updates

- `actions/upload-artifact` 4 → 6 ([#4718](https://github.com/matsim-org/matsim-libs/pull/4718))
