# matsim-libs change digest: May 2026

`main` up to `419221e` · generated Dec 15, 2026

**36** merged PRs · **10** contributors · **+114,740 / −1,520** lines · **0** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none. Two changed defaults can alter simulation results: the time allocation mutator no longer caps activity end times at 24:00 ([#4908](https://github.com/matsim-org/matsim-libs/pull/4908)), and input plans whose trips lack access and egress legs are rerouted ([#4856](https://github.com/matsim-org/matsim-libs/pull/4856)).
- **Scale factors:** the tolerance of the February check between flow and storage capacity factor can now be set in the config as `relativeToleranceForSampleSizeFactors` ([#4706](https://github.com/matsim-org/matsim-libs/pull/4706)).
- **Code examples:** the code examples moved into matsim-libs as module `code-examples` ([#4876](https://github.com/matsim-org/matsim-libs/pull/4876)).
- **DSim:** `PersonStuckEvent` is also dispatched for passengers inside vehicles and for agents still under way when the simulation ends ([#4918](https://github.com/matsim-org/matsim-libs/pull/4918)).
- **Analysis:** a reworked congestion index with an excess-travel-time index ([#4094](https://github.com/matsim-org/matsim-libs/pull/4094)) and emission grid maps per pollutant ([#4967](https://github.com/matsim-org/matsim-libs/pull/4967)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#4910](https://github.com/matsim-org/matsim-libs/pull/4910) | core | Clear node singleton listeners before next iteration | Fix | Low | – | – | +239 / −61 | May 4 |
| [#4562](https://github.com/matsim-org/matsim-libs/pull/4562) | core | added comments and renamed MATSimApplication.run() | Refactoring | Low | – | API | +77 / −53 | May 5 |
| [#4856](https://github.com/matsim-org/matsim-libs/pull/4856) | core | implement access egress checks for single-leg trips in plans | Fix | Medium | – | Config, Results | +117 / −39 | May 5 |
| [#4916](https://github.com/matsim-org/matsim-libs/pull/4916) | core | Dispatch PersonStuckEvent from all the places | Fix | Low | – | Events | +287 / −66 | May 6 |
| [#4917](https://github.com/matsim-org/matsim-libs/pull/4917) | core | Revert "fix: Dispatch PersonStuckEvent from all the places (#4916)" | Revert | Low | – | Events | +66 / −287 | May 6 |
| [#4908](https://github.com/matsim-org/matsim-libs/pull/4908) | core | introduce 3rd category for betaTravel Null check; maintenance: VspConfig | Feature | Medium | – | Config, Results | +44 / −20 | May 6 |
| [#4706](https://github.com/matsim-org/matsim-libs/pull/4706) | core | adjust scale factor design to discussion | Feature | Low | – | Config | +24 / −5 | May 7 |
| [#4957](https://github.com/matsim-org/matsim-libs/pull/4957) | core | VehiclesWriter did not support VehicleType.networkMode == null, despite trying to do so | Fix | Low | – | Output | +1 / −1 | May 13 |
| [#4954](https://github.com/matsim-org/matsim-libs/pull/4954) | core | limit logging of walk legs with NetworkRoute | Fix | Low | – | – | +14 / −5 | May 18 |
| [#4966](https://github.com/matsim-org/matsim-libs/pull/4966) | core | add desired departure time to VehicleTeleportationDepartureEvent | Feature | Low | – | Events | +47 / −6 | May 20 |
| [#4975](https://github.com/matsim-org/matsim-libs/pull/4975) | core | reduce logging on DSim startup | Chore | Low | – | – | +15 / −26 | May 29 |
| [#4956](https://github.com/matsim-org/matsim-libs/pull/4956) | application | Get max distance for type from attributes for commercial analysis | Feature | Low | – | Output | +14 / −21 | May 13 |
| [#4967](https://github.com/matsim-org/matsim-libs/pull/4967) | application | create and write grid maps for each pollutant | Feature | Low | – | Output | +89 / −70 | May 20 |
| [#4094](https://github.com/matsim-org/matsim-libs/pull/4094) | application | Update the congestion index calculation | Feature | Medium | – | Output | +151 / −32 | May 26 |
| [#4976](https://github.com/matsim-org/matsim-libs/pull/4976) | application | Adjust cutting at boundary | Feature | Low | – | Output | +110 / −62 | May 29 |
| [#4951](https://github.com/matsim-org/matsim-libs/pull/4951) | atap | updated article reference | Docs | Low | – | – | +6 / −1 | May 8 |
| [#4876](https://github.com/matsim-org/matsim-libs/pull/4876) | code-examples | integrate code-examples into this repository | Refactoring | Medium | – | Build | +106,548 / −0 | May 7 |
| [#4958](https://github.com/matsim-org/matsim-libs/pull/4958) | common | hierarchical h3 zone system | Feature | Low | – | API | +502 / −0 | May 15 |
| [#4960](https://github.com/matsim-org/matsim-libs/pull/4960) | drt | permit duplicates in the ZoneSystems of DvrpModule.  Have some legacy code that I currently cannot fix without this.  Do not know the possible side effects. | Fix | Low | – | – | +9 / −1 | May 15 |
| [#4905](https://github.com/matsim-org/matsim-libs/pull/4905) | drt-extensions | implement vehicle teleportation handling for in-transit vehicles | Feature | Low | – | Results | +263 / −15 | May 1 |
| [#4912](https://github.com/matsim-org/matsim-libs/pull/4912) | drt-extensions | add trip statistics logging | Feature | Low | – | – | +35 / −1 | May 5 |
| [#4904](https://github.com/matsim-org/matsim-libs/pull/4904) | sbb-extensions | Use sim-step time for link events in SBBTransitEngine | Fix | Low | – | Events | +13 / −13 | May 4 |
| [#4918](https://github.com/matsim-org/matsim-libs/pull/4918) | sbb-extensions | dispatch stuck events from all the places2 | Fix | Low | – | Events | +741 / −521 | May 7 |
| [#4964](https://github.com/matsim-org/matsim-libs/pull/4964) | small-scale-traffic-generation | Simplify carrier solving for kwm | Refactoring | Low | – | Results | +118 / −151 | May 19 |
| [#4972](https://github.com/matsim-org/matsim-libs/pull/4972) | small-scale-traffic-generation | add calculation time to output of loop iteration results | Feature | Low | – | – | +6 / −2 | May 26 |
| [#4961](https://github.com/matsim-org/matsim-libs/pull/4961) | vsp | mv vulkaneifel prebooking code from separate repo into vsp contrib | Maintenance | Low | – | – | +5,150 / −20 | May 15 |
| [#4906](https://github.com/matsim-org/matsim-libs/pull/4906) | Build & CI | maintenance: warnings; use Counter class; deprecation | Chore | Low | – | – | +0 / −0 | May 1 |
| [#4909](https://github.com/matsim-org/matsim-libs/pull/4909) | Build & CI | allow >maintenance< as commit title | CI | Low | – | – | +12 / −0 | May 5 |
| [#4915](https://github.com/matsim-org/matsim-libs/pull/4915) | Build & CI | fix title spec | CI | Low | – | – | +13 / −12 | May 5 |
| [#4914](https://github.com/matsim-org/matsim-libs/pull/4914) | Build & CI | bump the bag-of-cats group across 1 directory with 11 updates | Build | Low | – | Build | +7 / −7 | May 6 |
| [#4950](https://github.com/matsim-org/matsim-libs/pull/4950) | Build & CI | bump the bag-of-cats group across 1 directory with 4 updates | Build | Low | – | Build | +2 / −2 | May 8 |
| [#4952](https://github.com/matsim-org/matsim-libs/pull/4952) | Build & CI | bump software.amazon.awssdk:bom in the bag-of-cats group | Build | Low | – | Build | +1 / −1 | May 11 |
| [#4953](https://github.com/matsim-org/matsim-libs/pull/4953) | Build & CI | bump the bag-of-cats group with 2 updates | Build | Low | – | Build | +2 / −2 | May 12 |
| [#4965](https://github.com/matsim-org/matsim-libs/pull/4965) | Build & CI | bump the bag-of-cats group across 1 directory with 11 updates | Build | Low | – | Build | +9 / −9 | May 21 |
| [#4971](https://github.com/matsim-org/matsim-libs/pull/4971) | Build & CI | bump the bag-of-cats group across 1 directory with 3 updates | Build | Low | – | Build | +3 / −3 | May 26 |
| [#4974](https://github.com/matsim-org/matsim-libs/pull/4974) | Build & CI | bump the bag-of-cats group across 1 directory with 5 updates | Build | Low | – | Build | +5 / −5 | May 29 |

## Notable changes

### Core: changed defaults and config

[#4908](https://github.com/matsim-org/matsim-libs/pull/4908) · [#4856](https://github.com/matsim-org/matsim-libs/pull/4856) · [#4706](https://github.com/matsim-org/matsim-libs/pull/4706) · [#4562](https://github.com/matsim-org/matsim-libs/pull/4562)

Two defaults changed this month that can shift results of existing setups.

- **[#4908](https://github.com/matsim-org/matsim-libs/pull/4908)** `timeAllocationMutator.latestActivityEndTime` defaults to infinity instead of 24:00, so mutated activity end times are no longer capped at midnight. The VSP consistency check now warns only if the value lies before the end of the QSim.
- **[#4856](https://github.com/matsim-org/matsim-libs/pull/4856)** New routing parameter `accessEgressConsistencyCheck` (`disable`, `reroute`, `abortOnInconsistency`). With the default `reroute`, trips of input plans that lack the access and egress legs required by the routing config are rerouted.
- **[#4706](https://github.com/matsim-org/matsim-libs/pull/4706)** The tolerance for the February check that flow and storage capacity factor are equal can be set in the global config group as `relativeToleranceForSampleSizeFactors`.
- **[#4562](https://github.com/matsim-org/matsim-libs/pull/4562)** `MATSimApplication.run(…)` and `runWithDefaults(…)` are deprecated in favour of `start(…)` and `startWithDefaults(…)`.

> **What to do:** To keep the old behaviour, set `latestActivityEndTime` to 24:00 explicitly and `accessEgressConsistencyCheck` to `disable`.

### Stuck events and DSim fixes

[#4916](https://github.com/matsim-org/matsim-libs/pull/4916) · [#4917](https://github.com/matsim-org/matsim-libs/pull/4917) · [#4918](https://github.com/matsim-org/matsim-libs/pull/4918) · [#4910](https://github.com/matsim-org/matsim-libs/pull/4910) · [#4904](https://github.com/matsim-org/matsim-libs/pull/4904) · [#4975](https://github.com/matsim-org/matsim-libs/pull/4975)

- **[#4918](https://github.com/matsim-org/matsim-libs/pull/4918)** In DSim and the SBB transit engine, `PersonStuckEvent` is now also dispatched for passengers inside vehicles and for agents still under way when the simulation ends. A first attempt was merged and reverted the same day ([#4916](https://github.com/matsim-org/matsim-libs/pull/4916), [#4917](https://github.com/matsim-org/matsim-libs/pull/4917)).
- Further DSim fixes: node listeners are cleared before the next iteration ([#4910](https://github.com/matsim-org/matsim-libs/pull/4910)), the SBB transit engine uses the sim-step time for link events ([#4904](https://github.com/matsim-org/matsim-libs/pull/4904)), and startup logs less ([#4975](https://github.com/matsim-org/matsim-libs/pull/4975)).

### Code examples now in matsim-libs

[#4876](https://github.com/matsim-org/matsim-libs/pull/4876)

- **[#4876](https://github.com/matsim-org/matsim-libs/pull/4876)** The MATSim code examples were moved into this repository as module `code-examples` (more than 100,000 added lines) and are now built together with core and contribs.

### Analysis and dashboards

[#4094](https://github.com/matsim-org/matsim-libs/pull/4094) · [#4967](https://github.com/matsim-org/matsim-libs/pull/4967) · [#4956](https://github.com/matsim-org/matsim-libs/pull/4956) · [#4976](https://github.com/matsim-org/matsim-libs/pull/4976)

- **[#4094](https://github.com/matsim-org/matsim-libs/pull/4094)** The congestion index calculation was updated and an excess-travel-time index was added, including the SimWrapper dashboard.
- Emission analysis writes grid maps for each pollutant ([#4967](https://github.com/matsim-org/matsim-libs/pull/4967)); commercial analysis takes the maximum distance per vehicle type from attributes ([#4956](https://github.com/matsim-org/matsim-libs/pull/4956)); long-distance freight cutting at the boundary was adjusted ([#4976](https://github.com/matsim-org/matsim-libs/pull/4976)).
