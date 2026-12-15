# matsim-libs change digest: Q1 2026 (January – March 2026)

`main` up to `adff826` · generated Dec 15, 2026

**158** merged PRs · **15** contributors · **+64,803 / −19,769** lines · **9** breaking changes (0 flagged), **8** possibly breaking

| Month | PRs | Contributors | Lines +/− | Breaking (flagged) | Possible | Monthly report |
|---|---:|---:|---:|---:|---:|---|
| January | 37 | 12 | +36,268 / −7,603 | 1 (0) | 1 | [PDF](../2026-01/matsim-libs-digest-2026-01.pdf) · [Markdown](../2026-01/matsim-libs-digest-2026-01.md) |
| February | 50 | 10 | +12,028 / −2,968 | 4 (0) | 3 | [PDF](../2026-02/matsim-libs-digest-2026-02.pdf) · [Markdown](../2026-02/matsim-libs-digest-2026-02.md) |
| March | 71 | 10 | +16,507 / −9,198 | 4 (0) | 4 | [PDF](../2026-03/matsim-libs-digest-2026-03.pdf) · [Markdown](../2026-03/matsim-libs-digest-2026-03.md) |

## Highlights of the quarter

- **Breaking changes:** nine PRs break code, configs or outputs, and none of them is flagged in its title. Two February changes affect almost every setup: output files are written as `.zst` instead of `.gz` ([#4699](https://github.com/matsim-org/matsim-libs/pull/4699)), and the run aborts if storage and flow capacity factor differ ([#4680](https://github.com/matsim-org/matsim-libs/pull/4680)).
- **Events:** PT passengers produce the new events `PersonEntersPtVehicle` and `PersonLeavesPtVehicle`, which carry line and route; event parsers outside MATSim must handle them ([#4738](https://github.com/matsim-org/matsim-libs/pull/4738)).
- **Core API:** the lifecycle hooks of `MobsimEngine` were renamed twice within three days ([#4820](https://github.com/matsim-org/matsim-libs/pull/4820), [#4825](https://github.com/matsim-org/matsim-libs/pull/4825)), and the long-deprecated person attribute helpers of `PopulationUtils` are gone ([#4001](https://github.com/matsim-org/matsim-libs/pull/4001)).
- **Routing:** SpeedyALT caches its graph ([#4658](https://github.com/matsim-org/matsim-libs/pull/4658)). Fixes for turn restrictions ([#4621](https://github.com/matsim-org/matsim-libs/pull/4621)), SwissRailRaptor transfer penalties ([#4397](https://github.com/matsim-org/matsim-libs/pull/4397)), access/egress travel times ([#4752](https://github.com/matsim-org/matsim-libs/pull/4752)) and freespeed teleportation ([#4731](https://github.com/matsim-org/matsim-libs/pull/4731)) can change routes.
- **DRT:** results with the parallel request inserter are deterministic again ([#4616](https://github.com/matsim-org/matsim-libs/pull/4616)), the inserter was rebuilt with a benchmarking framework ([#4713](https://github.com/matsim-org/matsim-libs/pull/4713)), and `lateDiversionthreshold` is now spelled `lateDiversionThreshold` ([#4701](https://github.com/matsim-org/matsim-libs/pull/4701)).
- **Distributed simulation (DSim):** experienced plans are collected across partitions ([#4611](https://github.com/matsim-org/matsim-libs/pull/4611)), messages are serialized with Fory ([#4723](https://github.com/matsim-org/matsim-libs/pull/4723)), and partition messaging was generalised ([#4817](https://github.com/matsim-org/matsim-libs/pull/4817), [#4819](https://github.com/matsim-org/matsim-libs/pull/4819)).

## Breaking changes

| PR | Month | Area | Breaking | What changes | Affects |
|---|---|---|---|---|---|
| [#3626](https://github.com/matsim-org/matsim-libs/pull/3626) | Jan | accessibility | **Yes** (not flagged) | The accessibility config holds a list of times of day: `getTimeOfDay()` returns a list, and `computeAccessibilities(…)` takes a list of departure times. | API, Config, Output |
| [#4680](https://github.com/matsim-org/matsim-libs/pull/4680) | Feb | core | **Yes** (not flagged) | The run aborts if `storageCapacityFactor` differs from `flowCapacityFactor`. The tolerance became configurable in May ([#4706](https://github.com/matsim-org/matsim-libs/pull/4706)); the comparison with the counts scale factor was wrong until June ([#5016](https://github.com/matsim-org/matsim-libs/pull/5016)). | Config, API |
| [#4691](https://github.com/matsim-org/matsim-libs/pull/4691) | Feb | vsp | **Yes** (not flagged) | `SimWrapperConfigGroup.Mode` is now `DefaultDashboardsMode`; config files stay the same. | API |
| [#4699](https://github.com/matsim-org/matsim-libs/pull/4699) | Feb | core | **Yes** (not flagged) | Output files are compressed with Zstandard and end in `.zst`. `controller.compressionType = gzip` restores `.gz` files. | Output, Config |
| [#4701](https://github.com/matsim-org/matsim-libs/pull/4701) | Feb | drt | **Yes** (not flagged) | The DRT parameter `lateDiversionthreshold` is spelled `lateDiversionThreshold`; configs with the old name no longer load. | Config, Results |
| [#4738](https://github.com/matsim-org/matsim-libs/pull/4738) | Mar | core | **Yes** (not flagged) | PT passengers produce `PersonEntersPtVehicle`/`PersonLeavesPtVehicle` instead of `PersonEntersVehicle`/`PersonLeavesVehicle`; parsers that select events by type name miss PT boardings. | Events, API |
| [#4820](https://github.com/matsim-org/matsim-libs/pull/4820) | Mar | core | **Yes** (not flagged) | `MobsimEngine.onPrepareSim()` was renamed to `beforeSim()`, and three days later again ([#4825](https://github.com/matsim-org/matsim-libs/pull/4825)). | API |
| [#4825](https://github.com/matsim-org/matsim-libs/pull/4825) | Mar | core | **Yes** (not flagged) | Mobsim lifecycle hooks are `beforeMobsim()`/`afterMobsim()` in the new interfaces `BeforeMobsim`/`AfterMobsim`; custom engines must rename their overrides. | API |
| [#4001](https://github.com/matsim-org/matsim-libs/pull/4001) | Mar | core | **Yes** (not flagged) | `PopulationUtils.getPersonAttribute(…)` and `putPersonAttribute(…)` were removed; `sampleDown(…)` samples each subpopulation separately. | API, Results |
| [#4611](https://github.com/matsim-org/matsim-libs/pull/4611) | Jan | core | Possible | Freight's `CarrierAgentTracker` was reworked for distributed scoring, e.g. `getCarriers()` was removed. | API, Results |
| [#4684](https://github.com/matsim-org/matsim-libs/pull/4684) | Feb | core | Possible | `MATSimApplication` no longer implements picocli's `IDefaultValueProvider`. | API |
| [#4456](https://github.com/matsim-org/matsim-libs/pull/4456) | Feb | vsp | Possible | The VTTS analysis moved to `org.matsim.application.analysis.population` in the vsp contrib; `ExperiencedPlansServiceFactory` was removed from core. | API, Output |
| [#4723](https://github.com/matsim-org/matsim-libs/pull/4723) | Feb | core | Possible | DSim messages are serialized with Fory instead of Fury; the serializer classes changed. | API, Build |
| [#4722](https://github.com/matsim-org/matsim-libs/pull/4722) | Mar | small-scale-traffic-generation | Possible | Default SimWrapper dashboard for commercial traffic; some analysis classes were renamed. | Output, API |
| [#4817](https://github.com/matsim-org/matsim-libs/pull/4817) | Mar | core | Possible | DSim: synchronisation messages between partitions were generalised, and some internal message classes were removed. | API |
| [#4819](https://github.com/matsim-org/matsim-libs/pull/4819) | Mar | core | Possible | DSim: components are notified when agents or vehicles cross partition boundaries; internal interfaces changed. | API |
| [#4837](https://github.com/matsim-org/matsim-libs/pull/4837) | Mar | accidents | Possible | The accidents contrib maps road types via enums with English names; a run fails for link types without a mapping. | Input, API |

## Further notable changes

| PR | Month | Area | Impact | What changes |
|---|---|---|---|---|
| [#4616](https://github.com/matsim-org/matsim-libs/pull/4616) | Jan | drt | Medium | DRT runs with the parallel unplanned request inserter are deterministic again. |
| [#4621](https://github.com/matsim-org/matsim-libs/pull/4621) | Jan | core | Medium | Turn-restriction routing no longer returns non-optimal routes in some cases, so routes can change. |
| [#4658](https://github.com/matsim-org/matsim-libs/pull/4658) | Jan | core | Medium | SpeedyALT caches its routing graph; threads and landmarks can be set in the routing config. |
| [#4711](https://github.com/matsim-org/matsim-libs/pull/4711) | Feb | vsp | Medium | vsp: person-specific scoring parameters used a marginal utility of travelling 3600 times too large; scores change considerably. |
| [#4713](https://github.com/matsim-org/matsim-libs/pull/4713) | Feb | drt | Medium | The parallel unplanned request inserter was rebuilt around partitioning with conflict resolution, plus a DRT benchmarking framework. |
| [#4397](https://github.com/matsim-org/matsim-libs/pull/4397) | Mar | core | Medium | SwissRailRaptor applies mode-specific transfer penalties correctly. |
| [#4752](https://github.com/matsim-org/matsim-libs/pull/4752) | Mar | core | Medium | With access and egress routing, leg and route travel times agree; reference results of several tests changed. |
| [#4731](https://github.com/matsim-org/matsim-libs/pull/4731) | Mar | core | Medium | Freespeed-teleported modes use the routed path distance; `beelineDistanceFactor` no longer affects them. |

## What to do

- **Jan · Accessibility: DRT accessibility and several times of day:** Adapt code that reads `getTimeOfDay()` or calls `computeAccessibilities(…)` directly.
- **Feb · Core: zst compression and a strict scale-factor check:** Make output readers handle `.zst`, or set `controller.compressionType` to `gzip`. Use the same value for `storageCapacityFactor` and `flowCapacityFactor`.
- **Feb · DRT: parameter rename, parallel insertion, fixes:** Rename `lateDiversionthreshold` to `lateDiversionThreshold` in DRT configs.
- **Feb · SimWrapper, VTTS and application API:** Update code that uses `SimWrapperConfigGroup.Mode` or the old VTTS package.
- **Mar · Core events: PT boardings get their own event types:** Update event parsers and visualisations outside MATSim to handle `PersonEntersPtVehicle` and `PersonLeavesPtVehicle`.
- **Mar · Core API: mobsim lifecycle hooks and population utilities:** Rename the lifecycle methods of custom mobsim engines to `beforeMobsim()`/`afterMobsim()`, and read person attributes via `person.getAttributes()`.
- **Mar · Commercial traffic, accidents, SimWrapper:** Accidents users: check that every link type of the network maps to a road type.

## Activity by area

| Area | PRs | Lines +/− | Breaking | Possible |
|---|---:|---:|---:|---:|
| Build & CI | 76 | +188 / −145 | – | – |
| core | 43 | +20,987 / −13,377 | 6 | 5 |
| drt | 9 | +5,080 / −442 | 1 | – |
| distributed-simulation | 4 | +82 / −20 | – | – |
| simwrapper | 4 | +787 / −134 | – | – |
| vsp | 4 | +5,551 / −1,846 | 1 | 1 |
| application | 3 | +771 / −77 | – | – |
| osm | 3 | +48 / −22 | – | – |
| small-scale-traffic-generation | 3 | +5,991 / −2,580 | – | 1 |
| accessibility | 1 | +24,029 / −492 | 1 | – |
| 8 other areas | 8 | +1,289 / −634 | – | 1 |

## Dependencies: major updates

- `org.scala-lang:scala-library` 2.13.18 → 3.8.0 ([#4623](https://github.com/matsim-org/matsim-libs/pull/4623), Jan)
- `org.openjfx:javafx-graphics, javafx-base` 25.0.2 → 26 ([#4809](https://github.com/matsim-org/matsim-libs/pull/4809), Mar)
- GitHub Actions (CI only): `actions/upload-artifact` → 7 ([#4835](https://github.com/matsim-org/matsim-libs/pull/4835), Mar), `codecov/codecov-action` → 6 ([#4833](https://github.com/matsim-org/matsim-libs/pull/4833), Mar), `dorny/paths-filter` → 4 ([#4797](https://github.com/matsim-org/matsim-libs/pull/4797), Mar)
