# matsim-libs change digest: March 2026

`main` up to `adff826` · generated Dec 15, 2026

**71** merged PRs · **10** contributors · **+16,507 / −9,198** lines · **4** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none of the 71 PRs is flagged, yet four break code or outputs: PT passengers produce `PersonEntersPtVehicle`/`PersonLeavesPtVehicle` events instead of `PersonEntersVehicle`/`PersonLeavesVehicle` ([#4738](https://github.com/matsim-org/matsim-libs/pull/4738)), the lifecycle hooks of `MobsimEngine` were renamed ([#4820](https://github.com/matsim-org/matsim-libs/pull/4820), [#4825](https://github.com/matsim-org/matsim-libs/pull/4825)), and `PopulationUtils.getPersonAttribute`/`putPersonAttribute` were removed ([#4001](https://github.com/matsim-org/matsim-libs/pull/4001)).
- **Events:** the new PT boarding events carry the transit line and route. MATSim's own readers know them; external event parsers and viewers need an update ([#4738](https://github.com/matsim-org/matsim-libs/pull/4738)).
- **Routing:** mode-specific transfer penalties in SwissRailRaptor work ([#4397](https://github.com/matsim-org/matsim-libs/pull/4397)), leg and route travel times agree when access and egress are routed ([#4752](https://github.com/matsim-org/matsim-libs/pull/4752)), and freespeed-teleported modes use the routed path distance ([#4731](https://github.com/matsim-org/matsim-libs/pull/4731)).
- **Population:** `sampleDown` samples each subpopulation separately ([#4001](https://github.com/matsim-org/matsim-libs/pull/4001)).
- **Distributed simulation:** partition messaging was generalised and DRT moves towards DSim support ([#4817](https://github.com/matsim-org/matsim-libs/pull/4817), [#4819](https://github.com/matsim-org/matsim-libs/pull/4819), [#4773](https://github.com/matsim-org/matsim-libs/pull/4773)).
- **Commercial traffic:** a default SimWrapper dashboard ([#4722](https://github.com/matsim-org/matsim-libs/pull/4722)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#4397](https://github.com/matsim-org/matsim-libs/pull/4397) | core | mode-specific transfer penalties | Fix | Medium | – | Results | +155 / −18 | Mar 2 |
| [#4730](https://github.com/matsim-org/matsim-libs/pull/4730) | core | Make freespeed teleportation threadsafe | Fix | Low | – | Results | +37 / −15 | Mar 2 |
| [#4767](https://github.com/matsim-org/matsim-libs/pull/4767) | core | Track released storage capacity on Split Links | Fix | Low | – | Results | +50 / −8 | Mar 3 |
| [#4738](https://github.com/matsim-org/matsim-libs/pull/4738) | core | modular backpack routes | Feature | High | **Yes** (not flagged) | Events, API | +1,688 / −875 | Mar 4 |
| [#4771](https://github.com/matsim-org/matsim-libs/pull/4771) | core | add more information to PersonInitializedEvent | Feature | Low | – | Events | +69 / −10 | Mar 5 |
| [#4777](https://github.com/matsim-org/matsim-libs/pull/4777) | core | use correct class for logging | Fix | Low | – | – | +1 / −2 | Mar 6 |
| [#4752](https://github.com/matsim-org/matsim-libs/pull/4752) | core | ensure that travel time of leg and route is consistent in NetworkRoutingInclAccessEgressModule and NetworkRoutingModule | Fix | Medium | – | Results | +60 / −33 | Mar 8 |
| [#4782](https://github.com/matsim-org/matsim-libs/pull/4782) | core | do not loose z coord in decideOnCoordForActivity | Fix | Low | – | Output | +52 / −10 | Mar 8 |
| [#4731](https://github.com/matsim-org/matsim-libs/pull/4731) | core | Freespeed teleportation: Use path distance | Fix | Medium | – | Results, Config | +98 / −55 | Mar 10 |
| [#4788](https://github.com/matsim-org/matsim-libs/pull/4788) | core | reduce memory-consumption for post-process | Performance | Low | – | – | +14 / −10 | Mar 10 |
| [#4783](https://github.com/matsim-org/matsim-libs/pull/4783) | core | fix ConcurrentModificationException in EventsManagerImpl | Fix | Low | – | – | +2 / −2 | Mar 10 |
| [#4808](https://github.com/matsim-org/matsim-libs/pull/4808) | core | I over eagerly deprecated the enterVehicleTime attribute. This is still needed, though. | Fix | Low | – | – | +2 / −10 | Mar 17 |
| [#4813](https://github.com/matsim-org/matsim-libs/pull/4813) | core | javadoc | Docs | Low | – | – | +8 / −0 | Mar 18 |
| [#4817](https://github.com/matsim-org/matsim-libs/pull/4817) | core | Gneralize sync messages | Feature | Low | Possible | API | +1,729 / −960 | Mar 19 |
| [#4811](https://github.com/matsim-org/matsim-libs/pull/4811) | core | bump fory.version from 0.15.0 to 0.16.0 | Build | Low | – | Build | +27 / −61 | Mar 20 |
| [#4820](https://github.com/matsim-org/matsim-libs/pull/4820) | core | rename MobsimEngine.onPrepareSim -> MobsimEngine.beforeSim to be symetric with afterSim | Refactoring | Medium | **Yes** (not flagged) | API | +216 / −310 | Mar 20 |
| [#4825](https://github.com/matsim-org/matsim-libs/pull/4825) | core | Provide separate interfaces for lifecycle hooks and messaging | Refactoring | Medium | **Yes** (not flagged) | API | +2,300 / −2,346 | Mar 23 |
| [#4819](https://github.com/matsim-org/matsim-libs/pull/4819) | core | Notify components about agents arriving and leaving partitions | Feature | Low | Possible | API | +420 / −250 | Mar 23 |
| [#4001](https://github.com/matsim-org/matsim-libs/pull/4001) | core | Consider subpopulation within sampling population | Feature | Medium | **Yes** (not flagged) | API, Results | +290 / −261 | Mar 30 |
| [#4657](https://github.com/matsim-org/matsim-libs/pull/4657) | core | pointer to matsim association | Docs | Low | – | – | +1 / −0 | Mar 31 |
| [#4840](https://github.com/matsim-org/matsim-libs/pull/4840) | core | small changes that I did concurrently with fixing tests in matsim-code-examples | Feature | Low | – | – | +48 / −27 | Mar 31 |
| [#4837](https://github.com/matsim-org/matsim-libs/pull/4837) | accidents | maintenance of the Accidents Contrib | Refactoring | Medium | Possible | Input, API | +472 / −254 | Mar 31 |
| [#4727](https://github.com/matsim-org/matsim-libs/pull/4727) | application | add withinday utility method to add vehicles to QSim | Feature | Low | – | API | +755 / −62 | Mar 5 |
| [#4812](https://github.com/matsim-org/matsim-libs/pull/4812) | application | Remove static from trip analysis | Fix | Low | – | – | +12 / −11 | Mar 17 |
| [#4784](https://github.com/matsim-org/matsim-libs/pull/4784) | discrete_mode_choice | In config, read empty strings as empty lists | Fix | Low | – | Config | +306 / −14 | Mar 9 |
| [#4772](https://github.com/matsim-org/matsim-libs/pull/4772) | distributed-simulation | Disable flaky Drt test | Tests | Low | – | – | +4 / −0 | Mar 5 |
| [#4780](https://github.com/matsim-org/matsim-libs/pull/4780) | distributed-simulation | dsim module not needed anymore in RunDistributedSim | Fix | Low | – | – | +0 / −2 | Mar 8 |
| [#4789](https://github.com/matsim-org/matsim-libs/pull/4789) | distributed-simulation | remove Hazelcast CP Subsystem usage during startup | Feature | Low | – | – | +15 / −5 | Mar 10 |
| [#4773](https://github.com/matsim-org/matsim-libs/pull/4773) | drt | Towards DSim Drt compatibility | Feature | Low | – | – | +116 / −102 | Mar 5 |
| [#4831](https://github.com/matsim-org/matsim-libs/pull/4831) | ev | afterMobsim actually computes open evDrives | Fix | Low | – | Results | +331 / −214 | Mar 27 |
| [#4790](https://github.com/matsim-org/matsim-libs/pull/4790) | freight | reduce the log level of single jobs but add warning if jobs are not done | Chore | Low | – | – | +6 / −13 | Mar 10 |
| [#4796](https://github.com/matsim-org/matsim-libs/pull/4796) | osm | add more tags to OsmRailwayReader | Feature | Low | – | – | +19 / −0 | Mar 12 |
| [#4768](https://github.com/matsim-org/matsim-libs/pull/4768) | sbb-extensions | generalize mobsim dependency from QSim to Netsim to allow different Netsim implementations | Refactoring | Low | – | – | +73 / −78 | Mar 4 |
| [#4770](https://github.com/matsim-org/matsim-libs/pull/4770) | simwrapper | add description and todo comment | Docs | Low | – | – | +3 / −0 | Mar 4 |
| [#4832](https://github.com/matsim-org/matsim-libs/pull/4832) | simwrapper | Fix usage of one Analysis class in different dashboards | Fix | Low | – | Output | +413 / −104 | Mar 26 |
| [#4722](https://github.com/matsim-org/matsim-libs/pull/4722) | small-scale-traffic-generation | Add default commercial simwrapper dashboard | Feature | Medium | Possible | Output, API | +5,931 / −2,534 | Mar 10 |
| [#4745](https://github.com/matsim-org/matsim-libs/pull/4745) | vsp | more changes | Feature | Low | – | Output | +678 / −451 | Mar 31 |
| [#4757](https://github.com/matsim-org/matsim-libs/pull/4757) | Build & CI | bump software.amazon.awssdk:bom from 2.42.2 to 2.42.3 | Build | Low | – | Build | +1 / −1 | Mar 2 |
| [#4763](https://github.com/matsim-org/matsim-libs/pull/4763) | Build & CI | bump io.aeron:aeron-all from 1.50.1 to 1.50.2 | Build | Low | – | Build | +1 / −1 | Mar 2 |
| [#4764](https://github.com/matsim-org/matsim-libs/pull/4764) | Build & CI | bump net.bytebuddy:byte-buddy from 1.18.5 to 1.18.7 | Build | Low | – | Build | +1 / −1 | Mar 2 |
| [#4765](https://github.com/matsim-org/matsim-libs/pull/4765) | Build & CI | bump software.amazon.awssdk:bom from 2.42.3 to 2.42.4 | Build | Low | – | Build | +1 / −1 | Mar 3 |
| [#4755](https://github.com/matsim-org/matsim-libs/pull/4755) | Build & CI | bump actions/upload-artifact in the github-actions group | Build | Low | – | Build | +2 / −2 | Mar 3 |
| [#4759](https://github.com/matsim-org/matsim-libs/pull/4759) | Build & CI | bump com.google.protobuf:protobuf-javalite from 4.29.2 to 4.34.0 | Build | Low | – | Build | +56 / −51 | Mar 3 |
| [#4776](https://github.com/matsim-org/matsim-libs/pull/4776) | Build & CI | bump org.apache.maven.plugins:maven-shade-plugin | Build | Low | – | Build | +1 / −1 | Mar 5 |
| [#4775](https://github.com/matsim-org/matsim-libs/pull/4775) | Build & CI | bump org.apache.maven.plugins:maven-resources-plugin | Build | Low | – | Build | +1 / −1 | Mar 5 |
| [#4778](https://github.com/matsim-org/matsim-libs/pull/4778) | Build & CI | bump org.apache.httpcomponents.core5:httpcore5 | Build | Low | – | Build | +2 / −2 | Mar 6 |
| [#4786](https://github.com/matsim-org/matsim-libs/pull/4786) | Build & CI | bump commons-logging:commons-logging from 1.3.5 to 1.3.6 | Build | Low | – | Build | +1 / −1 | Mar 10 |
| [#4785](https://github.com/matsim-org/matsim-libs/pull/4785) | Build & CI | bump io.opentelemetry:opentelemetry-sdk | Build | Low | – | Build | +1 / −1 | Mar 10 |
| [#4787](https://github.com/matsim-org/matsim-libs/pull/4787) | Build & CI | bump software.amazon.awssdk:bom from 2.42.4 to 2.42.8 | Build | Low | – | Build | +1 / −1 | Mar 10 |
| [#4791](https://github.com/matsim-org/matsim-libs/pull/4791) | Build & CI | bump software.amazon.awssdk:bom from 2.42.8 to 2.42.9 | Build | Low | – | Build | +1 / −1 | Mar 11 |
| [#4794](https://github.com/matsim-org/matsim-libs/pull/4794) | Build & CI | bump org.mockito:mockito-core from 5.22.0 to 5.23.0 | Build | Low | – | Build | +1 / −1 | Mar 12 |
| [#4793](https://github.com/matsim-org/matsim-libs/pull/4793) | Build & CI | bump org.mockito:mockito-junit-jupiter | Build | Low | – | Build | +1 / −1 | Mar 12 |
| [#4799](https://github.com/matsim-org/matsim-libs/pull/4799) | Build & CI | bump io.aeron:aeron-all from 1.50.2 to 1.50.3 | Build | Low | – | Build | +1 / −1 | Mar 13 |
| [#4797](https://github.com/matsim-org/matsim-libs/pull/4797) | Build & CI | bump dorny/paths-filter in the github-actions group | Build | Low | – | Build | +1 / −1 | Mar 13 |
| [#4805](https://github.com/matsim-org/matsim-libs/pull/4805) | Build & CI | remove version from jaxb-core dependency | Fix | Low | – | – | +0 / −1 | Mar 16 |
| [#4802](https://github.com/matsim-org/matsim-libs/pull/4802) | Build & CI | bump org.glassfish.jaxb:jaxb-bom from 4.0.6 to 4.0.7 | Build | Low | – | Build | +1 / −1 | Mar 17 |
| [#4804](https://github.com/matsim-org/matsim-libs/pull/4804) | Build & CI | bump software.amazon.awssdk:bom from 2.42.9 to 2.42.13 | Build | Low | – | Build | +1 / −1 | Mar 17 |
| [#4810](https://github.com/matsim-org/matsim-libs/pull/4810) | Build & CI | bump software.amazon.awssdk:bom from 2.42.13 to 2.42.14 | Build | Low | – | Build | +1 / −1 | Mar 18 |
| [#4809](https://github.com/matsim-org/matsim-libs/pull/4809) | Build & CI | bump javafx.version from 25.0.2 to 26 | Build | Low | – | Build | +1 / −1 | Mar 18 |
| [#4814](https://github.com/matsim-org/matsim-libs/pull/4814) | Build & CI | bump grpc.version from 1.79.0 to 1.80.0 | Build | Low | – | Build | +1 / −1 | Mar 18 |
| [#4815](https://github.com/matsim-org/matsim-libs/pull/4815) | Build & CI | bump software.amazon.awssdk:bom from 2.42.14 to 2.42.15 | Build | Low | – | Build | +1 / −1 | Mar 19 |
| [#4818](https://github.com/matsim-org/matsim-libs/pull/4818) | Build & CI | bump software.amazon.awssdk:bom from 2.42.15 to 2.42.16 | Build | Low | – | Build | +1 / −1 | Mar 20 |
| [#4822](https://github.com/matsim-org/matsim-libs/pull/4822) | Build & CI | bump org.geotools:gt-bom from 34.2 to 34.3 | Build | Low | – | Build | +1 / −1 | Mar 22 |
| [#4823](https://github.com/matsim-org/matsim-libs/pull/4823) | Build & CI | bump io.aeron:aeron-all from 1.50.3 to 1.50.4 | Build | Low | – | Build | +1 / −1 | Mar 22 |
| [#4821](https://github.com/matsim-org/matsim-libs/pull/4821) | Build & CI | bump software.amazon.awssdk:bom from 2.42.16 to 2.42.17 | Build | Low | – | Build | +1 / −1 | Mar 23 |
| [#4824](https://github.com/matsim-org/matsim-libs/pull/4824) | Build & CI | Reduce dependabot frequency to once per day | Chore | Low | – | – | +12 / −1 | Mar 23 |
| [#4826](https://github.com/matsim-org/matsim-libs/pull/4826) | Build & CI | bump the all-dependencies group with 3 updates | Build | Low | – | Build | +4 / −4 | Mar 23 |
| [#4833](https://github.com/matsim-org/matsim-libs/pull/4833) | Build & CI | bump codecov/codecov-action in the github-actions group | Build | Low | – | Build | +1 / −1 | Mar 26 |
| [#4835](https://github.com/matsim-org/matsim-libs/pull/4835) | Build & CI | bump actions/upload-artifact in the github-actions group | Build | Low | – | Build | +1 / −1 | Mar 27 |
| [#4836](https://github.com/matsim-org/matsim-libs/pull/4836) | Build & CI | bump org.codehaus.plexus:plexus-utils from 4.0.2 to 4.0.3 | Build | Low | – | Build | +1 / −1 | Mar 28 |
| [#4838](https://github.com/matsim-org/matsim-libs/pull/4838) | Build & CI | bump the all-dependencies group across 1 directory with 5 updates | Build | Low | – | Build | +3 / −3 | Mar 31 |

## Notable changes

### Core events: PT boardings get their own event types

[#4738](https://github.com/matsim-org/matsim-libs/pull/4738) ⚠ · [#4771](https://github.com/matsim-org/matsim-libs/pull/4771)

The most consequential change of the month for anyone who reads event files outside MATSim.

- **[#4738](https://github.com/matsim-org/matsim-libs/pull/4738)** Passengers entering or leaving a PT vehicle now produce `PersonEntersPtVehicle` and `PersonLeavesPtVehicle` events, which also carry the transit line and route. They replace `PersonEntersVehicle` and `PersonLeavesVehicle` for PT passengers. Java handlers of the base events still receive them, and MATSim's XML and JSON readers know them, but external parsers that select events by type name miss all PT boardings. The PR also makes the building of experienced routes modular.
- **[#4771](https://github.com/matsim-org/matsim-libs/pull/4771)** `PersonInitializedEvent` carries additional attributes.

> **What to do:** Update event parsers and visualisations outside MATSim to handle `PersonEntersPtVehicle` and `PersonLeavesPtVehicle`.

### Core API: mobsim lifecycle hooks and population utilities

[#4820](https://github.com/matsim-org/matsim-libs/pull/4820) ⚠ · [#4825](https://github.com/matsim-org/matsim-libs/pull/4825) ⚠ · [#4001](https://github.com/matsim-org/matsim-libs/pull/4001) ⚠

- **[#4820](https://github.com/matsim-org/matsim-libs/pull/4820)** `MobsimEngine.onPrepareSim()` was renamed to `beforeSim()`, to match `afterSim()`.
- **[#4825](https://github.com/matsim-org/matsim-libs/pull/4825)** Three days later the hooks moved into the interfaces `BeforeMobsim` and `AfterMobsim`, now called `beforeMobsim()` and `afterMobsim()` with empty defaults; message processing got its own interface. Custom engines that override the old names no longer compile, or are silently no longer called if they lack `@Override`.
- **[#4001](https://github.com/matsim-org/matsim-libs/pull/4001)** `PopulationUtils.sampleDown(…)` samples each subpopulation separately. The long-deprecated `PopulationUtils.getPersonAttribute(…)` and `putPersonAttribute(…)` were removed.

> **What to do:** Rename the lifecycle methods of custom mobsim engines to `beforeMobsim()`/`afterMobsim()`, and read person attributes via `person.getAttributes()`.

### Routing

[#4397](https://github.com/matsim-org/matsim-libs/pull/4397) · [#4752](https://github.com/matsim-org/matsim-libs/pull/4752) · [#4731](https://github.com/matsim-org/matsim-libs/pull/4731) · [#4730](https://github.com/matsim-org/matsim-libs/pull/4730)

Four fixes that change routing results.

- **[#4397](https://github.com/matsim-org/matsim-libs/pull/4397)** SwissRailRaptor applies mode-specific transfer penalties correctly.
- **[#4752](https://github.com/matsim-org/matsim-libs/pull/4752)** With access and egress routing, the travel times of leg and route are consistent. Reference results of several tests (bicycle, EV, top-k choices) changed.
- **[#4731](https://github.com/matsim-org/matsim-libs/pull/4731)** Freespeed-teleported modes use the distance of the routed path. A `beelineDistanceFactor` has no effect for them and now triggers a warning.
- **[#4730](https://github.com/matsim-org/matsim-libs/pull/4730)** Freespeed teleportation is thread-safe.

### Distributed simulation

[#4817](https://github.com/matsim-org/matsim-libs/pull/4817) · [#4819](https://github.com/matsim-org/matsim-libs/pull/4819) · [#4773](https://github.com/matsim-org/matsim-libs/pull/4773) · [#4811](https://github.com/matsim-org/matsim-libs/pull/4811) · [#4789](https://github.com/matsim-org/matsim-libs/pull/4789)

- Messages between partitions were generalised ([#4817](https://github.com/matsim-org/matsim-libs/pull/4817)), components are notified when agents or vehicles cross partition boundaries ([#4819](https://github.com/matsim-org/matsim-libs/pull/4819)), and DRT moves towards DSim compatibility ([#4773](https://github.com/matsim-org/matsim-libs/pull/4773)). Hazelcast's CP subsystem is no longer used at startup ([#4789](https://github.com/matsim-org/matsim-libs/pull/4789)), and Fory was updated to 0.16 ([#4811](https://github.com/matsim-org/matsim-libs/pull/4811)). The internal DSim classes changed considerably.

### Commercial traffic, accidents, SimWrapper

[#4722](https://github.com/matsim-org/matsim-libs/pull/4722) · [#4837](https://github.com/matsim-org/matsim-libs/pull/4837) · [#4832](https://github.com/matsim-org/matsim-libs/pull/4832)

- **[#4722](https://github.com/matsim-org/matsim-libs/pull/4722)** A default SimWrapper dashboard for commercial traffic; some analysis classes were renamed.
- **[#4837](https://github.com/matsim-org/matsim-libs/pull/4837)** Accidents contrib: road types are looked up through enums with English names instead of integer codes, and the run fails for a link type without a mapping.
- **[#4832](https://github.com/matsim-org/matsim-libs/pull/4832)** Trip and commercial traffic dashboards no longer share their analysis arguments.

> **What to do:** Accidents users: check that every link type of the network maps to a road type.

## Dependencies: major updates

- `actions/upload-artifact` 6 → 7 ([#4755](https://github.com/matsim-org/matsim-libs/pull/4755))
- `dorny/paths-filter` 3 → 4 ([#4797](https://github.com/matsim-org/matsim-libs/pull/4797))
- `org.openjfx:javafx-graphics` 25.0.2 → 26 ([#4809](https://github.com/matsim-org/matsim-libs/pull/4809))
- `org.openjfx:javafx-base` 25.0.2 → 26 ([#4809](https://github.com/matsim-org/matsim-libs/pull/4809))
- `codecov/codecov-action` 5 → 6 ([#4833](https://github.com/matsim-org/matsim-libs/pull/4833))
- `actions/upload-artifact` 4 → 7 ([#4835](https://github.com/matsim-org/matsim-libs/pull/4835))

JavaFX moved to version 26 ([#4809](https://github.com/matsim-org/matsim-libs/pull/4809)); it is only used by the vsp contrib.
