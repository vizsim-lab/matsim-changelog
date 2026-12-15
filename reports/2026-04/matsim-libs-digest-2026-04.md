# matsim-libs change digest: April 2026

`main` up to `b856204` · generated Dec 15, 2026

**52** merged PRs · **12** contributors · **+36,996 / −7,312** lines · **0** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none of the PRs is flagged. Code that builds on the EV contrib ([#4834](https://github.com/matsim-org/matsim-libs/pull/4834), [#4879](https://github.com/matsim-org/matsim-libs/pull/4879)), the sbb-extensions transit engine ([#4896](https://github.com/matsim-org/matsim-libs/pull/4896)), custom `Scenario` implementations ([#4830](https://github.com/matsim-org/matsim-libs/pull/4830)) or the small-scale commercial traffic API ([#4890](https://github.com/matsim-org/matsim-libs/pull/4890)) may need adjustments.
- **Routing:** a customizable, time-dependent contraction-hierarchies router is available as `routingAlgorithmType = CHRouter`; the default remains SpeedyALT ([#4859](https://github.com/matsim-org/matsim-libs/pull/4859)).
- **Config:** a new config is written in the current syntax by default; the old underscore syntax for scoring parameters is only accepted in v1 config files ([#4519](https://github.com/matsim-org/matsim-libs/pull/4519)). The run also writes the initial config to the output directory ([#4860](https://github.com/matsim-org/matsim-libs/pull/4860)).
- **New contrib:** perceived safety ([#4215](https://github.com/matsim-org/matsim-libs/pull/4215)).
- **DRT and EV:** prebooking logic can be set per DRT mode in config.xml ([#4852](https://github.com/matsim-org/matsim-libs/pull/4852)); EV and strategic charging run in the distributed simulation ([#4834](https://github.com/matsim-org/matsim-libs/pull/4834), [#4879](https://github.com/matsim-org/matsim-libs/pull/4879)).
- **Release:** the development version moved to `2027.0-SNAPSHOT` ([#4853](https://github.com/matsim-org/matsim-libs/pull/4853)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#4847](https://github.com/matsim-org/matsim-libs/pull/4847) | core | agent wise comparison | Feature | Low | – | – | +1 / −1 | Apr 1 |
| [#4830](https://github.com/matsim-org/matsim-libs/pull/4830) | core | implement pipeline and first implementation for a ScenarioChecker | Feature | Medium | Possible | API | +418 / −84 | Apr 2 |
| [#4854](https://github.com/matsim-org/matsim-libs/pull/4854) | core | Correctly register global event handlers in distributed setup | Fix | Low | – | – | +83 / −5 | Apr 10 |
| [#4860](https://github.com/matsim-org/matsim-libs/pull/4860) | core | Add initial config to output | Feature | Low | – | Output | +5 / −1 | Apr 14 |
| [#4859](https://github.com/matsim-org/matsim-libs/pull/4859) | core | Implement customizable, time dependend CH router | Feature | Medium | – | Config, Results | +13,282 / −305 | Apr 14 |
| [#4866](https://github.com/matsim-org/matsim-libs/pull/4866) | core | Scan class graph only once | Refactoring | Low | – | – | +46 / −55 | Apr 16 |
| [#4863](https://github.com/matsim-org/matsim-libs/pull/4863) | core | Comment in trip dashboard | Docs | Low | – | – | +49 / −20 | Apr 16 |
| [#4873](https://github.com/matsim-org/matsim-libs/pull/4873) | core | Bump Fory from 0.16 to 0.17. | Other | Low | – | Build | +30 / −25 | Apr 21 |
| [#4902](https://github.com/matsim-org/matsim-libs/pull/4902) | core | add VehicleTeleportationDepartureEvent | Feature | Low | – | Events | +95 / −0 | Apr 30 |
| [#4865](https://github.com/matsim-org/matsim-libs/pull/4865) | application | do not delete unselected plans | Fix | Low | – | – | +7 / −6 | Apr 16 |
| [#4874](https://github.com/matsim-org/matsim-libs/pull/4874) | application | Adjust carrier dashboard | Feature | Low | – | – | +26 / −7 | Apr 21 |
| [#4877](https://github.com/matsim-org/matsim-libs/pull/4877) | bicycle | Elevation data parser tiff crs | Feature | Low | – | Input | +84 / −78 | Apr 22 |
| [#4853](https://github.com/matsim-org/matsim-libs/pull/4853) | distributed-simulation | release 2027.0-SNAPSHOT | Chore | Low | – | Build | +63 / −71 | Apr 10 |
| [#4884](https://github.com/matsim-org/matsim-libs/pull/4884) | distributed-simulation | Disable distributed EV test on windows CI | CI | Low | – | Build | +9 / −11 | Apr 27 |
| [#4844](https://github.com/matsim-org/matsim-libs/pull/4844) | drt | Compute sharing metrics per DRT mode | Fix | Low | – | Output | +82 / −5 | Apr 7 |
| [#4852](https://github.com/matsim-org/matsim-libs/pull/4852) | drt | config-based prebooking logic per DRT mode (#4545) | Feature | Medium | – | Config | +766 / −9 | Apr 14 |
| [#4887](https://github.com/matsim-org/matsim-libs/pull/4887) | drt-extensions | fix FISS travel time calculation | Fix | Low | – | Results | +278 / −3 | Apr 24 |
| [#4885](https://github.com/matsim-org/matsim-libs/pull/4885) | drt-extensions | enable VehicleBehavior.wait for FISS | Feature | Low | – | Config | +459 / −107 | Apr 25 |
| [#4888](https://github.com/matsim-org/matsim-libs/pull/4888) | drt-extensions | enable VehiclesSource.fromVehiclesData for FISS | Feature | Low | – | Config | +765 / −518 | Apr 25 |
| [#4121](https://github.com/matsim-org/matsim-libs/pull/4121) | emissions | Add new PHEM-tests | Feature | Low | – | – | +4,383 / −6 | Apr 15 |
| [#4834](https://github.com/matsim-org/matsim-libs/pull/4834) | ev | EV contrib compatible with DSim | Feature | Medium | Possible | API | +7,614 / −2,898 | Apr 21 |
| [#4879](https://github.com/matsim-org/matsim-libs/pull/4879) | ev | StrategicCharging DSim ready | Feature | Medium | Possible | API | +1,468 / −1,002 | Apr 24 |
| [#4519](https://github.com/matsim-org/matsim-libs/pull/4519) | examples | default to current config syntax and update affected configs | Fix | Low | Possible | Config | +837 / −331 | Apr 15 |
| [#4868](https://github.com/matsim-org/matsim-libs/pull/4868) | freight | use Builder for jsprit algorythm instead of new SchrimpfFactory | Fix | Low | – | – | +12 / −13 | Apr 21 |
| [#4872](https://github.com/matsim-org/matsim-libs/pull/4872) | freight | Increase the relevanz of fixed costs for the jsprit algorythm | Fix | Medium | – | Results | +59 / −8 | Apr 21 |
| [#4878](https://github.com/matsim-org/matsim-libs/pull/4878) | freight | Updates for carrier analysis | Feature | Low | – | – | +357 / −23 | Apr 22 |
| [#4881](https://github.com/matsim-org/matsim-libs/pull/4881) | freight | Rename carrier analysis types | Refactoring | Low | Possible | API | +62 / −54 | Apr 23 |
| [#4893](https://github.com/matsim-org/matsim-libs/pull/4893) | freight | Fix jsprit times | Fix | Low | – | Results | +18 / −6 | Apr 28 |
| [#4895](https://github.com/matsim-org/matsim-libs/pull/4895) | freight | use timedependetNetwork if it is set in the config | Fix | Low | – | – | +52 / −4 | Apr 28 |
| [#4215](https://github.com/matsim-org/matsim-libs/pull/4215) | perceived-safety | add Perceived safety contrib | Feature | Medium | – | Config, Output | +1,778 / −0 | Apr 9 |
| [#4828](https://github.com/matsim-org/matsim-libs/pull/4828) | railsim | railsim reversing issues | Fix | Low | – | Results | +1,635 / −113 | Apr 2 |
| [#4896](https://github.com/matsim-org/matsim-libs/pull/4896) | sbb-extensions | DSim ready | Feature | Medium | Possible | API | +1,908 / −1,399 | Apr 29 |
| [#4899](https://github.com/matsim-org/matsim-libs/pull/4899) | shared_mobility | set initialSoc on EV-typed dummy routing vehicles | Fix | Low | – | – | +11 / −0 | Apr 29 |
| [#4848](https://github.com/matsim-org/matsim-libs/pull/4848) | simwrapper | add clarifications for traffic dashboard | Docs | Low | – | – | +7 / −5 | Apr 2 |
| [#4890](https://github.com/matsim-org/matsim-libs/pull/4890) | small-scale-traffic-generation | changes setting of vehicleTypes for kwm | Refactoring | Low | Possible | API | +126 / −46 | Apr 27 |
| [#4900](https://github.com/matsim-org/matsim-libs/pull/4900) | small-scale-traffic-generation | Fix carrier analysis and little kwm adjusments | Fix | Low | – | – | +71 / −53 | Apr 29 |
| [#4883](https://github.com/matsim-org/matsim-libs/pull/4883) | vsp | remove lazy loading to fix "Random Access not enabled" | Fix | Low | – | – | +8 / −4 | Apr 24 |
| [#4843](https://github.com/matsim-org/matsim-libs/pull/4843) | Build & CI | maintenance that came up when working on the dresden scenario | Refactoring | Low | – | – | +0 / −0 | Apr 1 |
| [#4842](https://github.com/matsim-org/matsim-libs/pull/4842) | Build & CI | javadoc | Docs | Low | – | – | +0 / −0 | Apr 1 |
| [#4846](https://github.com/matsim-org/matsim-libs/pull/4846) | Build & CI | cleanup the BicycleModule.  Should not change functionality | Refactoring | Low | – | – | +0 / −0 | Apr 1 |
| [#4845](https://github.com/matsim-org/matsim-libs/pull/4845) | Build & CI | bump the all-dependencies group across 1 directory with 3 updates | Build | Low | – | Build | +3 / −3 | Apr 5 |
| [#4850](https://github.com/matsim-org/matsim-libs/pull/4850) | Build & CI | bump the all-dependencies group across 1 directory with 2 updates | Build | Low | – | Build | +3 / −3 | Apr 12 |
| [#4858](https://github.com/matsim-org/matsim-libs/pull/4858) | Build & CI | bump the all-dependencies group with 3 updates | Build | Low | – | Build | +3 / −3 | Apr 14 |
| [#4862](https://github.com/matsim-org/matsim-libs/pull/4862) | Build & CI | bump software.amazon.awssdk:bom | Build | Low | – | Build | +1 / −1 | Apr 15 |
| [#4867](https://github.com/matsim-org/matsim-libs/pull/4867) | Build & CI | bump the all-dependencies group across 1 directory with 2 updates | Build | Low | – | Build | +2 / −2 | Apr 20 |
| [#4870](https://github.com/matsim-org/matsim-libs/pull/4870) | Build & CI | bump the all-dependencies group with 2 updates | Build | Low | – | Build | +8 / −8 | Apr 21 |
| [#4875](https://github.com/matsim-org/matsim-libs/pull/4875) | Build & CI | bump the bag-of-cats group with 5 updates | Build | Low | – | Build | +5 / −5 | Apr 22 |
| [#4882](https://github.com/matsim-org/matsim-libs/pull/4882) | Build & CI | bump the bag-of-cats group across 1 directory with 5 updates | Build | Low | – | Build | +4 / −4 | Apr 24 |
| [#4886](https://github.com/matsim-org/matsim-libs/pull/4886) | Build & CI | bump the bag-of-cats group with 2 updates | Build | Low | – | Build | +3 / −3 | Apr 25 |
| [#4889](https://github.com/matsim-org/matsim-libs/pull/4889) | Build & CI | Set some permissions and use recent node version | CI | Low | – | – | +7 / −1 | Apr 27 |
| [#4891](https://github.com/matsim-org/matsim-libs/pull/4891) | Build & CI | bump the bag-of-cats group with 2 updates | Build | Low | – | Build | +2 / −2 | Apr 28 |
| [#4897](https://github.com/matsim-org/matsim-libs/pull/4897) | Build & CI | bump software.amazon.awssdk:bom in the bag-of-cats group | Build | Low | – | Build | +1 / −1 | Apr 29 |

## Notable changes

### Routing: contraction hierarchies

[#4859](https://github.com/matsim-org/matsim-libs/pull/4859)

- **[#4859](https://github.com/matsim-org/matsim-libs/pull/4859)** A customizable contraction-hierarchies router with time-dependent queries (CATCHUp) joins the routing algorithms as `CHRouter`. It is opt-in: SpeedyALT stays the default. DRT can use it for insertion detour paths.

### Core: config handling and scenario checks

[#4519](https://github.com/matsim-org/matsim-libs/pull/4519) · [#4860](https://github.com/matsim-org/matsim-libs/pull/4860) · [#4830](https://github.com/matsim-org/matsim-libs/pull/4830)

- **[#4519](https://github.com/matsim-org/matsim-libs/pull/4519)** `insistingOnDeprecatedConfigVersion` now defaults to false. Configs created in code or read in the current format reject the old underscore syntax for scoring parameters (`activityType_0` etc.); v1 config files keep working.
- **[#4860](https://github.com/matsim-org/matsim-libs/pull/4860)** The controller writes the config as read at startup to `output_config_initial.xml`, next to the final `output_config.xml`.
- **[#4830](https://github.com/matsim-org/matsim-libs/pull/4830)** Scenario checks run as a pipeline before and after the run. `ScenarioChecker` became an interface in `org.matsim.core.scenario.checkers`, and the `Scenario` interface has new methods, so custom implementations no longer compile.

> **What to do:** If a config still uses `activityType_0`-style scoring parameters, convert it to parameter sets.

### Distributed simulation: EV and sbb-extensions

[#4834](https://github.com/matsim-org/matsim-libs/pull/4834) · [#4879](https://github.com/matsim-org/matsim-libs/pull/4879) · [#4896](https://github.com/matsim-org/matsim-libs/pull/4896) · [#4866](https://github.com/matsim-org/matsim-libs/pull/4866) · [#4873](https://github.com/matsim-org/matsim-libs/pull/4873) · [#4854](https://github.com/matsim-org/matsim-libs/pull/4854)

Large parts of the EV contrib and the SBB transit engine were restructured for DSim.

- **[#4834](https://github.com/matsim-org/matsim-libs/pull/4834)** EV charging runs in the distributed simulation. `VehicleChargingHandler` was replaced by `ChargingActivityEngine`, `ChargerReservationManager` by `DistributedChargerReservationManager`, and the electric fleet comes in a distributed and a global variant.
- **[#4879](https://github.com/matsim-org/matsim-libs/pull/4879)** Strategic charging was made ready for DSim; the distributed reservation engine is now the default.
- **[#4896](https://github.com/matsim-org/matsim-libs/pull/4896)** The sbb-extensions transit engine was rewritten for DSim; `SBBTransitQSimEngine` is gone, the engine is now `SBBTransitEngine`.
- DSim also scans the class graph only once at startup ([#4866](https://github.com/matsim-org/matsim-libs/pull/4866)), registers global event handlers correctly ([#4854](https://github.com/matsim-org/matsim-libs/pull/4854)) and uses Fory 0.17 ([#4873](https://github.com/matsim-org/matsim-libs/pull/4873)).

> **What to do:** Code that uses the removed EV or SBB engine classes must switch to their replacements.

### DRT, FISS and shared mobility

[#4852](https://github.com/matsim-org/matsim-libs/pull/4852) · [#4844](https://github.com/matsim-org/matsim-libs/pull/4844) · [#4887](https://github.com/matsim-org/matsim-libs/pull/4887) · [#4885](https://github.com/matsim-org/matsim-libs/pull/4885) · [#4888](https://github.com/matsim-org/matsim-libs/pull/4888) · [#4902](https://github.com/matsim-org/matsim-libs/pull/4902) · [#4899](https://github.com/matsim-org/matsim-libs/pull/4899)

- **[#4852](https://github.com/matsim-org/matsim-libs/pull/4852)** Prebooking logic can be defined per DRT mode in config.xml (parameter sets `logic:probability` and `logic:attributes`), without programmatic installation.
- **[#4844](https://github.com/matsim-org/matsim-libs/pull/4844)** DRT sharing metrics are computed per mode.
- FISS: travel times match the QSim and respect the vehicle's maximum speed ([#4887](https://github.com/matsim-org/matsim-libs/pull/4887)); the `wait` vehicle behavior and vehicles from vehicles data are supported ([#4885](https://github.com/matsim-org/matsim-libs/pull/4885), [#4888](https://github.com/matsim-org/matsim-libs/pull/4888)); a new `VehicleTeleportationDepartureEvent` is written for teleported vehicles ([#4902](https://github.com/matsim-org/matsim-libs/pull/4902)).

### New contrib: perceived safety

[#4215](https://github.com/matsim-org/matsim-libs/pull/4215)

- **[#4215](https://github.com/matsim-org/matsim-libs/pull/4215)** The perceived-safety contrib extends the scoring so that travel disutility also depends on the perceived safety of the links used, a network link attribute. It is configured through `PerceivedSafetyConfigGroup`.

### Freight and commercial traffic

[#4872](https://github.com/matsim-org/matsim-libs/pull/4872) · [#4893](https://github.com/matsim-org/matsim-libs/pull/4893) · [#4878](https://github.com/matsim-org/matsim-libs/pull/4878) · [#4881](https://github.com/matsim-org/matsim-libs/pull/4881) · [#4900](https://github.com/matsim-org/matsim-libs/pull/4900) · [#4874](https://github.com/matsim-org/matsim-libs/pull/4874) · [#4890](https://github.com/matsim-org/matsim-libs/pull/4890) · [#4868](https://github.com/matsim-org/matsim-libs/pull/4868) · [#4895](https://github.com/matsim-org/matsim-libs/pull/4895)

A series of PRs on the jsprit integration and the carrier analysis.

- **[#4872](https://github.com/matsim-org/matsim-libs/pull/4872)** Fixed vehicle costs weigh more in the jsprit algorithm, which changes tour solutions.
- jsprit times were fixed ([#4893](https://github.com/matsim-org/matsim-libs/pull/4893)), the jsprit algorithm is created via its builder ([#4868](https://github.com/matsim-org/matsim-libs/pull/4868)), and a time-dependent network is used when configured ([#4895](https://github.com/matsim-org/matsim-libs/pull/4895)).
- Carrier analysis gained options ([#4878](https://github.com/matsim-org/matsim-libs/pull/4878), [#4900](https://github.com/matsim-org/matsim-libs/pull/4900)), and the values of `CarrierAnalysisType` were renamed, e.g. `carriersPlans` to `carriersStats_solvedVRP` ([#4881](https://github.com/matsim-org/matsim-libs/pull/4881)); the carrier dashboard was adjusted ([#4874](https://github.com/matsim-org/matsim-libs/pull/4874)). Vehicle type selection in the small-scale commercial traffic generation was reorganised ([#4890](https://github.com/matsim-org/matsim-libs/pull/4890)).

> **What to do:** Code that selects a carrier analysis type must use the new enum names.
