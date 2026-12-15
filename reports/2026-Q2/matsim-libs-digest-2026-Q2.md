# matsim-libs change digest: Q2 2026 (April – June 2026)

`main` up to `dc3bb3f` · generated Dec 15, 2026

**129** merged PRs · **18** contributors · **+159,835 / −10,163** lines · **1** breaking changes (0 flagged), **12** possibly breaking

| Month | PRs | Contributors | Lines +/− | Breaking (flagged) | Possible | Monthly report |
|---|---:|---:|---:|---:|---:|---|
| April | 52 | 12 | +36,996 / −7,312 | 0 (0) | 7 | [PDF](../2026-04/matsim-libs-digest-2026-04.pdf) · [Markdown](../2026-04/matsim-libs-digest-2026-04.md) |
| May | 36 | 10 | +114,740 / −1,520 | 0 (0) | 0 | [PDF](../2026-05/matsim-libs-digest-2026-05.pdf) · [Markdown](../2026-05/matsim-libs-digest-2026-05.md) |
| June | 41 | 9 | +8,099 / −1,331 | 1 (0) | 5 | [PDF](../2026-06/matsim-libs-digest-2026-06.pdf) · [Markdown](../2026-06/matsim-libs-digest-2026-06.md) |

## Highlights of the quarter

- **Results change:** since June, network modes other than car are routed with congested travel times again ([#4981](https://github.com/matsim-org/matsim-libs/pull/4981)). Two May defaults also shift results: the time mutator no longer caps activity end times at 24:00 ([#4908](https://github.com/matsim-org/matsim-libs/pull/4908)), and input trips without the required access and egress legs are rerouted ([#4856](https://github.com/matsim-org/matsim-libs/pull/4856)).
- **Breaking changes:** one confirmed, the parking search parameterization moving from core to the parking contrib ([#4913](https://github.com/matsim-org/matsim-libs/pull/4913)), and twelve possible ones, mostly APIs restructured for the distributed simulation ([#4834](https://github.com/matsim-org/matsim-libs/pull/4834), [#4879](https://github.com/matsim-org/matsim-libs/pull/4879), [#4896](https://github.com/matsim-org/matsim-libs/pull/4896)) and renamed DRT outputs ([#5009](https://github.com/matsim-org/matsim-libs/pull/5009), [#5011](https://github.com/matsim-org/matsim-libs/pull/5011)). None is flagged.
- **Config checks:** the scale-factor check from February got a configurable tolerance ([#4706](https://github.com/matsim-org/matsim-libs/pull/4706)) and stopped aborting runs that use counts with a correct `countsScaleFactor` ([#5016](https://github.com/matsim-org/matsim-libs/pull/5016)). Current-format configs reject the old underscore syntax for scoring parameters ([#4519](https://github.com/matsim-org/matsim-libs/pull/4519)).
- **Routing:** a customizable, time-dependent contraction-hierarchies router arrived as opt-in `CHRouter` ([#4859](https://github.com/matsim-org/matsim-libs/pull/4859)) and was extended in June with bounded search, turn restrictions and lower memory use ([#4985](https://github.com/matsim-org/matsim-libs/pull/4985), [#4986](https://github.com/matsim-org/matsim-libs/pull/4986), [#5001](https://github.com/matsim-org/matsim-libs/pull/5001)).
- **Distributed simulation (DSim):** EV charging, strategic charging and the SBB transit engine run in DSim ([#4834](https://github.com/matsim-org/matsim-libs/pull/4834), [#4879](https://github.com/matsim-org/matsim-libs/pull/4879), [#4896](https://github.com/matsim-org/matsim-libs/pull/4896)).
- **Repository:** the development version is `2027.0-SNAPSHOT` ([#4853](https://github.com/matsim-org/matsim-libs/pull/4853)), and the code examples are now a module of matsim-libs ([#4876](https://github.com/matsim-org/matsim-libs/pull/4876)).
- **New features:** the perceived-safety contrib ([#4215](https://github.com/matsim-org/matsim-libs/pull/4215)), DRT prebooking logic per mode in config.xml ([#4852](https://github.com/matsim-org/matsim-libs/pull/4852)), and freight VRPs that can be split and solved in parts ([#4978](https://github.com/matsim-org/matsim-libs/pull/4978), [#4982](https://github.com/matsim-org/matsim-libs/pull/4982)).

## Breaking changes

| PR | Month | Area | Breaking | What changes | Affects |
|---|---|---|---|---|---|
| [#4913](https://github.com/matsim-org/matsim-libs/pull/4913) | Jun | core | **Yes** (not flagged) | The parking search parameterization moved from core to the parking contrib; in the QSim, `ParkingSearchTimeCalculator` became `ArrivalTimeCalculator`. | API |
| [#4830](https://github.com/matsim-org/matsim-libs/pull/4830) | Apr | core | Possible | Scenario checks run as a pipeline: the `Scenario` interface has new methods, and `ScenarioChecker` is an interface in `org.matsim.core.scenario.checkers`. | API |
| [#4519](https://github.com/matsim-org/matsim-libs/pull/4519) | Apr | examples | Possible | Configs created in code or read in the current format reject the underscore syntax for scoring parameters (`activityType_0` etc.). | Config |
| [#4834](https://github.com/matsim-org/matsim-libs/pull/4834) | Apr | ev | Possible | EV contrib restructured for DSim: `VehicleChargingHandler` and `ChargerReservationManager` were replaced, and the fleet comes in a distributed and a global variant. | API |
| [#4881](https://github.com/matsim-org/matsim-libs/pull/4881) | Apr | freight | Possible | The values of `CarrierAnalysisType` were renamed, e.g. `carriersPlans` to `carriersStats_solvedVRP`. | API |
| [#4879](https://github.com/matsim-org/matsim-libs/pull/4879) | Apr | ev | Possible | Strategic charging reworked for DSim: the distributed reservation engine is the default, and `StrategicChargingReservationEngine` is no longer a `MobsimEngine`. | API |
| [#4890](https://github.com/matsim-org/matsim-libs/pull/4890) | Apr | small-scale-traffic-generation | Possible | Commercial traffic generation: `VehicleSelection` became `OdMatrixEntryInformationProvider`. | API |
| [#4896](https://github.com/matsim-org/matsim-libs/pull/4896) | Apr | sbb-extensions | Possible | `SBBTransitQSimEngine` was replaced by the DSim-ready `SBBTransitEngine`. | API |
| [#5007](https://github.com/matsim-org/matsim-libs/pull/5007) | Jun | core | Possible | No free-speed fallback travel time for non-analyzed modes: with `filterModes = true`, every routed network mode must be in `analyzedModes`. | Config |
| [#5000](https://github.com/matsim-org/matsim-libs/pull/5000) | Jun | common | Possible | `SubpopulationDefaultNames` moved to `org.matsim.contrib.common.conventions.vsp`. | API |
| [#5009](https://github.com/matsim-org/matsim-libs/pull/5009) | Jun | drt-extensions | Possible | The columns of the DRT `od.csv` are `from_linkId`/`to_linkId` instead of `from_stop`/`to_stop`. | Output |
| [#5011](https://github.com/matsim-org/matsim-libs/pull/5011) | Jun | drt-extensions | Possible | DRT stops are written to `output_drt_stops_<mode>.xml.gz`; the dashboard option `--stops-file` became `--with-stops`. | Output, API |
| [#5017](https://github.com/matsim-org/matsim-libs/pull/5017) | Jun | core | Possible | The writer handlers for config, network, population and counts take a `Writer` instead of a `BufferedWriter`. | API |

## Further notable changes

| PR | Month | Area | Impact | What changes |
|---|---|---|---|---|
| [#4981](https://github.com/matsim-org/matsim-libs/pull/4981) | Jun | core | High | With the default `filterModes = false`, all network modes get congested travel times; before, modes not in `analyzedModes` were routed at free speed. |
| [#4215](https://github.com/matsim-org/matsim-libs/pull/4215) | Apr | perceived-safety | Medium | New perceived-safety contrib: the perceived safety of links enters the scoring. |
| [#4852](https://github.com/matsim-org/matsim-libs/pull/4852) | Apr | drt | Medium | DRT prebooking logic can be defined per mode in config.xml. |
| [#4859](https://github.com/matsim-org/matsim-libs/pull/4859) | Apr | core | Medium | New opt-in router `CHRouter`: contraction hierarchies with time-dependent queries, also usable for DRT detour paths. |
| [#4872](https://github.com/matsim-org/matsim-libs/pull/4872) | Apr | freight | Medium | Fixed vehicle costs weigh more in jsprit, which changes carrier tours. |
| [#4856](https://github.com/matsim-org/matsim-libs/pull/4856) | May | core | Medium | New `routing.accessEgressConsistencyCheck`; by default, input trips without the required access and egress legs are rerouted. |
| [#4908](https://github.com/matsim-org/matsim-libs/pull/4908) | May | core | Medium | `timeAllocationMutator.latestActivityEndTime` defaults to infinity instead of 24:00. |
| [#4876](https://github.com/matsim-org/matsim-libs/pull/4876) | May | code-examples | Medium | The MATSim code examples are a module of matsim-libs (`code-examples`) and are built with it. |
| [#4094](https://github.com/matsim-org/matsim-libs/pull/4094) | May | application | Medium | Reworked congestion index with an excess-travel-time index and dashboard. |
| [#5016](https://github.com/matsim-org/matsim-libs/pull/5016) | Jun | core | Medium | The scale-factor check compares the flow capacity factor with the inverse of `countsScaleFactor`, so runs with counts no longer abort wrongly. |

## What to do

- **Apr · Core: config handling and scenario checks:** If a config still uses `activityType_0`-style scoring parameters, convert it to parameter sets.
- **Apr · Distributed simulation: EV and sbb-extensions:** Code that uses the removed EV or SBB engine classes must switch to their replacements.
- **Apr · Freight and commercial traffic:** Code that selects a carrier analysis type must use the new enum names.
- **May · Core: changed defaults and config:** To keep the old behaviour, set `latestActivityEndTime` to 24:00 explicitly and `accessEgressConsistencyCheck` to `disable`.
- **Jun · Travel times for non-car network modes:** Expect changed results for scenarios with network modes other than car, and recalibrate if necessary. With `filterModes = true`, list all network modes in `analyzedModes`.
- **Jun · Scale factor check fixed:** If you had set `countsScaleFactor` equal to the flow capacity factor to get past the check, set it back to the inverse of the sample size.
- **Jun · Core API: parking, writers, routers:** Code that uses the parking search parameterization needs the parking contrib and the new package.
- **Jun · DRT analysis:** Update scripts that read the DRT stops output file or the `od.csv` columns.

## Activity by area

| Area | PRs | Lines +/− | Breaking | Possible |
|---|---:|---:|---:|---:|
| core | 36 | +19,270 / −1,760 | 1 | 3 |
| Build & CI | 30 | +122 / −103 | – | – |
| drt-extensions | 10 | +1,845 / −672 | – | 2 |
| freight | 8 | +2,149 / −133 | – | 1 |
| application | 7 | +757 / −257 | – | – |
| small-scale-traffic-generation | 7 | +1,161 / −395 | – | 1 |
| common | 3 | +553 / −21 | – | 1 |
| distributed-simulation | 3 | +402 / −191 | – | – |
| drt | 3 | +857 / −15 | – | – |
| ev | 3 | +9,120 / −3,926 | – | 2 |
| 12 other areas | 19 | +123,599 / −2,690 | – | 2 |

## Dependencies: major updates

- `org.geotools:gt-bom` 34.4 → 35.0 ([#5010](https://github.com/matsim-org/matsim-libs/pull/5010), Jun)
- `org.apache.fory:fory-core, fory-format` 0.17.0 → 1.2.0 ([#5015](https://github.com/matsim-org/matsim-libs/pull/5015), Jun)
