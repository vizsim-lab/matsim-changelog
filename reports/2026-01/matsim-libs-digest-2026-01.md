# matsim-libs change digest: January 2026

`main` up to `56024ea` · generated Dec 15, 2026

**37** merged PRs · **12** contributors · **+36,268 / −7,603** lines · **1** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none of the 37 PRs is flagged, but one breaks existing code: the accessibility config now holds a list of times of day, so `getTimeOfDay()` returns a list and `computeAccessibilities(…)` takes a list of departure times ([#3626](https://github.com/matsim-org/matsim-libs/pull/3626)).
- **Accessibility:** DRT accessibility is computed stop-based, and one run can cover several times of day ([#3626](https://github.com/matsim-org/matsim-libs/pull/3626)).
- **Distributed simulation (DSim):** experienced plans are collected across partitions and scored by a new backpack-based scoring module ([#4611](https://github.com/matsim-org/matsim-libs/pull/4611)).
- **Routing:** turn-restriction routing no longer returns non-optimal routes in some cases ([#4621](https://github.com/matsim-org/matsim-libs/pull/4621)), and SpeedyALT caches its graph and gets configurable threads and landmarks ([#4658](https://github.com/matsim-org/matsim-libs/pull/4658)).
- **DRT:** runs with `ParallelUnplannedRequestInserter` and `RepeatedSelectiveInsertionSearch` are deterministic again ([#4616](https://github.com/matsim-org/matsim-libs/pull/4616)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#4610](https://github.com/matsim-org/matsim-libs/pull/4610) | core | add comments for withinday travel time | Docs | Low | – | – | +59 / −64 | Jan 7 |
| [#4621](https://github.com/matsim-org/matsim-libs/pull/4621) | core | Better handle some edge-cases with turn-restriction-routing | Fix | Medium | – | Results | +85 / −6 | Jan 13 |
| [#4631](https://github.com/matsim-org/matsim-libs/pull/4631) | core | changes related to making matsim-dresden functional for matsim advanced | Feature | Low | – | API | +92 / −32 | Jan 15 |
| [#4630](https://github.com/matsim-org/matsim-libs/pull/4630) | core | copy CRS when filtering network | Feature | Low | – | Output | +14 / −0 | Jan 15 |
| [#4633](https://github.com/matsim-org/matsim-libs/pull/4633) | core | add ScenarioUtils.cleanScenario( scenario ) | Feature | Low | – | API | +11 / −2 | Jan 15 |
| [#4611](https://github.com/matsim-org/matsim-libs/pull/4611) | core | Distributed Data Collection of Experienced Plans | Feature | Medium | Possible | API, Results | +11,084 / −6,738 | Jan 16 |
| [#4638](https://github.com/matsim-org/matsim-libs/pull/4638) | core | Simplify take while | Refactoring | Low | – | – | +10 / −28 | Jan 18 |
| [#4658](https://github.com/matsim-org/matsim-libs/pull/4658) | core | graph caching for SpeedyALT | Fix | Medium | – | Config | +97 / −64 | Jan 27 |
| [#4664](https://github.com/matsim-org/matsim-libs/pull/4664) | core | remove only occurrence of jboss logging in favor of log4j | Fix | Low | – | – | +3 / −7 | Jan 27 |
| [#4652](https://github.com/matsim-org/matsim-libs/pull/4652) | core | add s3 support for geo file reader | Feature | Low | – | Input | +1 / −1 | Jan 28 |
| [#3626](https://github.com/matsim-org/matsim-libs/pull/3626) | accessibility | DRT Accessibility | Feature | Medium | **Yes** (not flagged) | API, Config, Output | +24,029 / −492 | Jan 12 |
| [#4616](https://github.com/matsim-org/matsim-libs/pull/4616) | drt | Fix determinism results when using ParallelUnplannedRequest… | Fix | Medium | – | Results | +83 / −67 | Jan 10 |
| [#4665](https://github.com/matsim-org/matsim-libs/pull/4665) | drt | Prebooking: Allow unscheduling of planned vehicle schedules. Check for valid vehicle schedule status. | Fix | Low | – | Results | +320 / −13 | Jan 28 |
| [#4651](https://github.com/matsim-org/matsim-libs/pull/4651) | drt-extensions | allow buffer times in reservation management | Fix | Low | – | Results | +66 / −17 | Jan 22 |
| [#4628](https://github.com/matsim-org/matsim-libs/pull/4628) | dvrp | fix windows path in FreeSpeedTravelTimeMatrixTest | Fix | Low | – | – | +5 / −2 | Jan 15 |
| [#4627](https://github.com/matsim-org/matsim-libs/pull/4627) | osm | add osm tag service | Feature | Low | – | – | +4 / −0 | Jan 14 |
| [#4655](https://github.com/matsim-org/matsim-libs/pull/4655) | simwrapper | Extend carrier dashboard with some KPIs and VRP solving analysis | Feature | Low | – | Output | +235 / −29 | Jan 24 |
| [#4639](https://github.com/matsim-org/matsim-libs/pull/4639) | small-scale-traffic-generation | move the building output directory to the beginning so that files are not lost until the controller is run | Style | Low | – | Output | +28 / −16 | Jan 19 |
| [#4606](https://github.com/matsim-org/matsim-libs/pull/4606) | Build & CI | bump org.jxmapviewer:jxmapviewer2 from 2.8 to 2.8.1 | Build | Low | – | Build | +2 / −2 | Jan 3 |
| [#4608](https://github.com/matsim-org/matsim-libs/pull/4608) | Build & CI | bump junit.version from 6.0.1 to 6.0.2 | Build | Low | – | Build | +1 / −1 | Jan 7 |
| [#4613](https://github.com/matsim-org/matsim-libs/pull/4613) | Build & CI | bump com.google.errorprone:error_prone_annotations | Build | Low | – | Build | +2 / −2 | Jan 9 |
| [#4617](https://github.com/matsim-org/matsim-libs/pull/4617) | Build & CI | bump io.opentelemetry:opentelemetry-sdk | Build | Low | – | Build | +1 / −1 | Jan 12 |
| [#4618](https://github.com/matsim-org/matsim-libs/pull/4618) | Build & CI | bump com.google.protobuf:protobuf-java | Build | Low | – | Build | +2 / −2 | Jan 12 |
| [#4623](https://github.com/matsim-org/matsim-libs/pull/4623) | Build & CI | bump org.scala-lang:scala-library from 2.13.18 to 3.8.0 | Build | Low | – | Build | +1 / −1 | Jan 14 |
| [#4629](https://github.com/matsim-org/matsim-libs/pull/4629) | Build & CI | add test output to gitignore | Chore | Low | – | – | +22 / −3 | Jan 15 |
| [#4637](https://github.com/matsim-org/matsim-libs/pull/4637) | Build & CI | bump net.bytebuddy:byte-buddy from 1.18.3 to 1.18.4 | Build | Low | – | Build | +1 / −1 | Jan 17 |
| [#4644](https://github.com/matsim-org/matsim-libs/pull/4644) | Build & CI | bump org.codehaus.mojo:buildnumber-maven-plugin | Build | Low | – | Build | +1 / −1 | Jan 20 |
| [#4643](https://github.com/matsim-org/matsim-libs/pull/4643) | Build & CI | bump io.aeron:aeron-all from 1.49.3 to 1.50.0 | Build | Low | – | Build | +1 / −1 | Jan 20 |
| [#4645](https://github.com/matsim-org/matsim-libs/pull/4645) | Build & CI | remove version definition for jackson-annotations | Fix | Low | – | – | +0 / −2 | Jan 20 |
| [#4640](https://github.com/matsim-org/matsim-libs/pull/4640) | Build & CI | bump com.fasterxml.jackson:jackson-bom | Build | Low | – | Build | +1 / −1 | Jan 20 |
| [#4647](https://github.com/matsim-org/matsim-libs/pull/4647) | Build & CI | bump org.geotools:gt-bom from 34.1 to 34.2 | Build | Low | – | Build | +1 / −1 | Jan 22 |
| [#4649](https://github.com/matsim-org/matsim-libs/pull/4649) | Build & CI | bump javafx.version from 25.0.1 to 25.0.2 | Build | Low | – | Build | +1 / −1 | Jan 22 |
| [#4650](https://github.com/matsim-org/matsim-libs/pull/4650) | Build & CI | add ScenarioUtils.cleanScenario( scenario ) | Chore | Low | – | – | +0 / −0 | Jan 22 |
| [#4653](https://github.com/matsim-org/matsim-libs/pull/4653) | Build & CI | bump org.scala-lang:scala-library from 3.8.0 to 3.8.1 | Build | Low | – | Build | +1 / −1 | Jan 22 |
| [#4660](https://github.com/matsim-org/matsim-libs/pull/4660) | Build & CI | bump org.assertj:assertj-core from 3.27.6 to 3.27.7 | Build | Low | – | Build | +1 / −1 | Jan 26 |
| [#4671](https://github.com/matsim-org/matsim-libs/pull/4671) | Build & CI | bump commons-codec:commons-codec from 1.20.0 to 1.21.0 | Build | Low | – | Build | +1 / −1 | Jan 30 |
| [#4669](https://github.com/matsim-org/matsim-libs/pull/4669) | Build & CI | bump com.google.protobuf:protobuf-java | Build | Low | – | Build | +2 / −2 | Jan 30 |

## Notable changes

### Accessibility: DRT accessibility and several times of day

[#3626](https://github.com/matsim-org/matsim-libs/pull/3626) ⚠

A long-running branch for DRT accessibility was merged. It changes the public API of the accessibility contrib without being flagged as breaking.

- **[#3626](https://github.com/matsim-org/matsim-libs/pull/3626)** DRT accessibility is computed stop-based, and the parameters of the DRT estimator are based on the travelled distance instead of the direct distance. The config accepts several times of day (`setTimeOfDay(List<Double>)`), and its setters return the config group.
- **Breaking (not flagged):** `AccessibilityConfigGroup.getTimeOfDay()` now returns a list, and `computeAccessibilities(…)` takes a list of departure times instead of a single one.

> **What to do:** Adapt code that reads `getTimeOfDay()` or calls `computeAccessibilities(…)` directly.

### Distributed simulation: experienced plans and scoring

[#4611](https://github.com/matsim-org/matsim-libs/pull/4611)

- **[#4611](https://github.com/matsim-org/matsim-libs/pull/4611)** Experienced plans are collected across partitions, and `BackpackScoringModule` scores them; the order of message processing and simulation steps in `SingleExecutor` was fixed on the way. Freight's `CarrierAgentTracker` was reworked for this (e.g. `getCarriers()` removed), so code that uses it directly may need changes.

### Routing and core

[#4621](https://github.com/matsim-org/matsim-libs/pull/4621) · [#4658](https://github.com/matsim-org/matsim-libs/pull/4658) · [#4631](https://github.com/matsim-org/matsim-libs/pull/4631) · [#4633](https://github.com/matsim-org/matsim-libs/pull/4633)

- **[#4621](https://github.com/matsim-org/matsim-libs/pull/4621)** Turn restrictions: routing returned a non-optimal route in some cases, and `TurnRestrictionsNetworkCleaner` lost node attributes. Routes in networks with turn restrictions can change.
- **[#4658](https://github.com/matsim-org/matsim-libs/pull/4658)** SpeedyALT caches its routing graph, also for other router factories, and the number of threads and landmarks becomes configurable in the routing config.
- Clean-up helpers: `ScenarioUtils.cleanScenario(…)` ([#4633](https://github.com/matsim-org/matsim-libs/pull/4633)), `cleanNetwork(Scenario)` and helpers for population and facilities, plus a config writer verbosity without activity parameters ([#4631](https://github.com/matsim-org/matsim-libs/pull/4631)).

### DRT

[#4616](https://github.com/matsim-org/matsim-libs/pull/4616) · [#4665](https://github.com/matsim-org/matsim-libs/pull/4665) · [#4651](https://github.com/matsim-org/matsim-libs/pull/4651)

- **[#4616](https://github.com/matsim-org/matsim-libs/pull/4616)** Results are deterministic again when `ParallelUnplannedRequestInserter` and `RepeatedSelectiveInsertionSearch` are used.
- **[#4665](https://github.com/matsim-org/matsim-libs/pull/4665)** Prebooking: planned vehicle schedules can be unscheduled again, with a validity check.
- **[#4651](https://github.com/matsim-org/matsim-libs/pull/4651)** drt-extensions: the reservation manager supports buffer times.

## Dependencies: major updates

- `org.scala-lang:scala-library` 2.13.18 → 3.8.0 ([#4623](https://github.com/matsim-org/matsim-libs/pull/4623))

scala-library jumped from 2.13 to 3.8 ([#4623](https://github.com/matsim-org/matsim-libs/pull/4623)); it is only used by drt-extensions.
