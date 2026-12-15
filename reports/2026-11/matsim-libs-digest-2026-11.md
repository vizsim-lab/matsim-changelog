# matsim-libs change digest: November 2026

`main` up to `44831b8` · generated Dec 15, 2026

**46** merged PRs · **15** contributors · **+16,908 / −4,959** lines · **3** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none of the 46 PRs is flagged as breaking, but three break existing code or configs: DSim rejects a storage capacity factor that differs from the flow capacity factor ([#5249](https://github.com/matsim-org/matsim-libs/pull/5249)), the deprecated `PromisedPickupTimeWindowDrtOfferAcceptor` is gone ([#5253](https://github.com/matsim-org/matsim-libs/pull/5253)), and the freight logistics API was reworked ([#5297](https://github.com/matsim-org/matsim-libs/pull/5297)).
- **DRT:** the busiest area with 15 PRs in drt and drt-extensions: stop candidates for prebooked requests ([#5264](https://github.com/matsim-org/matsim-libs/pull/5264), [#5237](https://github.com/matsim-org/matsim-libs/pull/5237)), a minimum trip distance ([#5247](https://github.com/matsim-org/matsim-libs/pull/5247)), pickup/dropoff area restrictions ([#5261](https://github.com/matsim-org/matsim-libs/pull/5261)), and fixes to slack computation and prebooking that change dispatching results ([#5255](https://github.com/matsim-org/matsim-libs/pull/5255), [#5256](https://github.com/matsim-org/matsim-libs/pull/5256), [#5268](https://github.com/matsim-org/matsim-libs/pull/5268)).
- **Analysis and SimWrapper:** an impact analysis joins the default SimWrapper dashboards ([#5245](https://github.com/matsim-org/matsim-libs/pull/5245)), a VTTS dashboard was added ([#5250](https://github.com/matsim-org/matsim-libs/pull/5250)), and a new command writes trips and legs CSVs from a finished run ([#5260](https://github.com/matsim-org/matsim-libs/pull/5260)).
- **Core:** `NetworkCleaner` no longer adds `car` to links when turn restrictions are present ([#5241](https://github.com/matsim-org/matsim-libs/pull/5241)), and Guice now ships without its outdated shaded ASM, which fixes errors with newer class file formats ([#5242](https://github.com/matsim-org/matsim-libs/pull/5242)).
- **Railsim, OSM and EV:** two railsim fixes and a speed-up ([#5273](https://github.com/matsim-org/matsim-libs/pull/5273), [#5276](https://github.com/matsim-org/matsim-libs/pull/5276), [#5278](https://github.com/matsim-org/matsim-libs/pull/5278)); the OSM bicycle reader now builds bike-reverse links correctly ([#5300](https://github.com/matsim-org/matsim-libs/pull/5300)); EV charging is aligned to the charge time step ([#5235](https://github.com/matsim-org/matsim-libs/pull/5235)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#5241](https://github.com/matsim-org/matsim-libs/pull/5241) | core | fix some edge cases in NetworkCleaner with turn restrictions | Fix | Medium | – | Input, Results | +132 / −1 | Nov 2 |
| [#5248](https://github.com/matsim-org/matsim-libs/pull/5248) | core | stuck vehicles and blocked buffers as in qsim | Fix | Medium | – | Results | +289 / −40 | Nov 3 |
| [#5249](https://github.com/matsim-org/matsim-libs/pull/5249) | core | reject a storage capacity factor that differs from the flow capacity factor | Fix | Medium | **Yes** (not flagged) | Config | +9 / −0 | Nov 4 |
| [#5294](https://github.com/matsim-org/matsim-libs/pull/5294) | core | log LOG_LEVEL debug hint only once | Fix | Low | – | – | +31 / −16 | Nov 20 |
| [#5305](https://github.com/matsim-org/matsim-libs/pull/5305) | core | also detect file-endings when they are in upper-case (still common in Windows) | Fix | Low | – | Input | +3 / −2 | Nov 22 |
| [#5307](https://github.com/matsim-org/matsim-libs/pull/5307) | core | createAdhocInjector with overriding modules | Feature | Low | – | API | +32 / −10 | Nov 24 |
| [#5260](https://github.com/matsim-org/matsim-libs/pull/5260) | application | command to write trips and legs CSV from the output of a finished run | Feature | Medium | – | Output | +267 / −0 | Nov 10 |
| [#5245](https://github.com/matsim-org/matsim-libs/pull/5245) | application | add impact analysis and default SimWrapper dashboard | Feature | Medium | Possible | Output, Config, API | +2,143 / −542 | Nov 27 |
| [#5292](https://github.com/matsim-org/matsim-libs/pull/5292) | common | reservation overlap with shared end time, count reservations by peak occupancy | Fix | Medium | – | Results | +255 / −35 | Nov 20 |
| [#5308](https://github.com/matsim-org/matsim-libs/pull/5308) | common | pad stored reservations by the buffer time | Fix | Low | – | Results | +23 / −3 | Nov 23 |
| [#5312](https://github.com/matsim-org/matsim-libs/pull/5312) | common | look up H3 zones of nodes and links without creating ids | Performance | Low | – | – | +57 / −2 | Nov 25 |
| [#5247](https://github.com/matsim-org/matsim-libs/pull/5247) | drt | minimum trip distance constraint | Feature | Medium | – | Config | +688 / −12 | Nov 4 |
| [#5254](https://github.com/matsim-org/matsim-libs/pull/5254) | drt | correct and complete the travel time and detour constraint documentation | Docs | Low | – | – | +45 / −20 | Nov 5 |
| [#5253](https://github.com/matsim-org/matsim-libs/pull/5253) | drt | remove deprecated PromisedPickupTimeWindowDrtOfferAcceptor | Refactoring | Low | **Yes** (not flagged) | API | +0 / −33 | Nov 5 |
| [#5233](https://github.com/matsim-org/matsim-libs/pull/5233) | drt | evaluate insertions with the request carried by their waypoints | Refactoring | Low | – | – | +203 / −37 | Nov 5 |
| [#5237](https://github.com/matsim-org/matsim-libs/pull/5237) | drt | evaluate stop candidates as request variants in the insertion search | Feature | Medium | – | Events | +835 / −32 | Nov 11 |
| [#5255](https://github.com/matsim-org/matsim-libs/pull/5255) | drt | ride duration and negative slack handling in computeSlackTimes | Fix | Medium | – | Results | +254 / −33 | Nov 11 |
| [#5261](https://github.com/matsim-org/matsim-libs/pull/5261) | drt | add optional pickupDropoffRestriction to require pickup and/or dropoff inside an area | Feature | Medium | – | Config | +609 / −9 | Nov 12 |
| [#5269](https://github.com/matsim-org/matsim-libs/pull/5269) | drt | wait until the earliest start before a pickup at the end of the current drive | Fix | Low | – | Results | +63 / −1 | Nov 14 |
| [#5268](https://github.com/matsim-org/matsim-libs/pull/5268) | drt | use a prebooked request submitted in the departure time step | Fix | Medium | – | Results | +39 / −3 | Nov 24 |
| [#5264](https://github.com/matsim-org/matsim-libs/pull/5264) | drt | choose among stop candidates for prebooked requests | Feature | Medium | – | Config | +3,334 / −56 | Nov 25 |
| [#5318](https://github.com/matsim-org/matsim-libs/pull/5318) | drt | prebooking at the departure time behaves like an immediate request | Tests | Low | – | – | +133 / −0 | Nov 27 |
| [#5279](https://github.com/matsim-org/matsim-libs/pull/5279) | drt-extensions | check shift end facilities until the vehicle's service end | Fix | Low | – | Results | +170 / −2 | Nov 17 |
| [#5291](https://github.com/matsim-org/matsim-libs/pull/5291) | drt-extensions | reuse vehicles of ending shifts for follow-up shifts | Fix | Medium | – | Results | +219 / −1 | Nov 17 |
| [#5280](https://github.com/matsim-org/matsim-libs/pull/5280) | drt-extensions | tighten facility reservations of shift vehicles | Fix | Low | – | Results | +332 / −3 | Nov 18 |
| [#5315](https://github.com/matsim-org/matsim-libs/pull/5315) | drt-extensions | bounded facility search and less frequent shift break updates | Performance | Low | – | – | +310 / −25 | Nov 26 |
| [#5256](https://github.com/matsim-org/matsim-libs/pull/5256) | dvrp | identify passenger groups on the booked leg for prebooking | Fix | Medium | – | Results | +119 / −4 | Nov 11 |
| [#5235](https://github.com/matsim-org/matsim-libs/pull/5235) | ev | alignment of simulation time step - 1 second | Fix | Low | – | Events, Results | +63 / −60 | Nov 20 |
| [#5251](https://github.com/matsim-org/matsim-libs/pull/5251) | freight | Improve Documentation | Docs | Low | – | – | +614 / −199 | Nov 4 |
| [#5252](https://github.com/matsim-org/matsim-libs/pull/5252) | freight | Some improvements of the test code | Refactoring | Low | – | – | +215 / −235 | Nov 4 |
| [#5297](https://github.com/matsim-org/matsim-libs/pull/5297) | freight | Maintenance in logistics package. | Fix | Medium | **Yes** (not flagged) | API, Results | +2,143 / −3,219 | Nov 23 |
| [#5320](https://github.com/matsim-org/matsim-libs/pull/5320) | freight | replace System.out.println logging and refactor NetworkBasedTransportCosts | Chore | Low | – | – | +170 / −120 | Nov 27 |
| [#5300](https://github.com/matsim-org/matsim-libs/pull/5300) | osm | give the bike-reverse link its own callback and geometry | Fix | Medium | – | Input | +110 / −2 | Nov 20 |
| [#5221](https://github.com/matsim-org/matsim-libs/pull/5221) | parking | add ParkingSearchParameterizationModule | Feature | Medium | – | Config | +277 / −69 | Nov 3 |
| [#5273](https://github.com/matsim-org/matsim-libs/pull/5273) | railsim | keep the tail's overshoot at link boundaries | Fix | Medium | – | Results | +200 / −34 | Nov 19 |
| [#5276](https://github.com/matsim-org/matsim-libs/pull/5276) | railsim | do not stop at the end of the reserved window | Fix | Medium | – | Results | +167 / −12 | Nov 25 |
| [#5278](https://github.com/matsim-org/matsim-libs/pull/5278) | railsim | stop the tail link search at the nearest occurrence | Performance | Low | – | – | +5 / −1 | Nov 25 |
| [#5250](https://github.com/matsim-org/matsim-libs/pull/5250) | vsp | vtts analysis | Feature | Medium | Possible | Output, API | +2,131 / −61 | Nov 7 |
| [#5302](https://github.com/matsim-org/matsim-libs/pull/5302) | vsp | fix test on windows by using separate folder for each test | Tests | Low | – | – | +2 / −1 | Nov 20 |
| [#5304](https://github.com/matsim-org/matsim-libs/pull/5304) | vsp | Test Failures on Windows. | Fix | Low | – | – | +24 / −15 | Nov 21 |
| [#5242](https://github.com/matsim-org/matsim-libs/pull/5242) | Build & CI | fix exceptions from Guice related to class file formats | Build | Medium | – | Build | +63 / −0 | Nov 2 |
| [#5246](https://github.com/matsim-org/matsim-libs/pull/5246) | Build & CI | update code examples pointer | Docs | Low | – | – | +1 / −2 | Nov 3 |
| [#5296](https://github.com/matsim-org/matsim-libs/pull/5296) | Build & CI | prime Maven cache, reuse to avoid maven Central throttling | Chore | Low | – | Build | +106 / −5 | Nov 24 |
| [#5311](https://github.com/matsim-org/matsim-libs/pull/5311) | Build & CI | prime the Maven cache on main at the start of each month | CI | Low | – | Build | +4 / −0 | Nov 24 |
| [#5314](https://github.com/matsim-org/matsim-libs/pull/5314) | Build & CI | pin emf versions to avoid flaky range resolution | Fix | Low | – | Build | +17 / −0 | Nov 25 |
| [#5303](https://github.com/matsim-org/matsim-libs/pull/5303) | Build & CI | use pull_request for PR title checks | CI | Low | – | Build | +2 / −2 | Nov 27 |

## Notable changes

### DRT: stop candidates, new constraints, prebooking fixes

[#5264](https://github.com/matsim-org/matsim-libs/pull/5264) · [#5237](https://github.com/matsim-org/matsim-libs/pull/5237) · [#5247](https://github.com/matsim-org/matsim-libs/pull/5247) · [#5261](https://github.com/matsim-org/matsim-libs/pull/5261) · [#5255](https://github.com/matsim-org/matsim-libs/pull/5255) · [#5256](https://github.com/matsim-org/matsim-libs/pull/5256) · [#5268](https://github.com/matsim-org/matsim-libs/pull/5268) · [#5269](https://github.com/matsim-org/matsim-libs/pull/5269) · [#5253](https://github.com/matsim-org/matsim-libs/pull/5253) ⚠

Most of the month's work went into DRT. Prebooked requests can now choose among several stops, and several fixes change dispatching results.

- **[#5264](https://github.com/matsim-org/matsim-libs/pull/5264)** Prebooked requests can be served at one of several candidate stops (`maxStopCandidates`, default 1 = unchanged). Access/egress facility finders return the preferred stops plus alternatives.
- **[#5237](https://github.com/matsim-org/matsim-libs/pull/5237)** The insertion search evaluates stop candidates as request variants. `PassengerRequestScheduledEvent` gains the attributes `pickupLink` and `dropoffLink`.
- **[#5247](https://github.com/matsim-org/matsim-libs/pull/5247)** New constraint `minimumTripDistance` (beeline between access and egress link, default 0 = off): routing returns no DRT route for shorter trips.
- **[#5261](https://github.com/matsim-org/matsim-libs/pull/5261)** New optional `pickupDropoffRestriction`: pickup and/or dropoff must lie inside the service area, for door-to-door and stop-based service. Rebalancing takes it into account.
- **[#5255](https://github.com/matsim-org/matsim-libs/pull/5255)** Slack computation: the ride-duration slack of a request now limits only insertions after its pickup, and the reported slack of late vehicles is capped at 0. Both previously rejected feasible insertions, so results of runs with ride-duration limits or late vehicles can change.
- Prebooking fixes: group members are identified on the booked leg ([#5256](https://github.com/matsim-org/matsim-libs/pull/5256)), a prebooked request submitted in the departure time step no longer gets a duplicate immediate request ([#5268](https://github.com/matsim-org/matsim-libs/pull/5268)), and a vehicle waits for the earliest start before a pickup at the end of its current drive ([#5269](https://github.com/matsim-org/matsim-libs/pull/5269)).
- **[#5253](https://github.com/matsim-org/matsim-libs/pull/5253)** **Breaking (not flagged):** the deprecated `PromisedPickupTimeWindowDrtOfferAcceptor` was removed.

> **What to do:** Replace `PromisedPickupTimeWindowDrtOfferAcceptor` if you still use it. Expect changed DRT results where ride-duration limits apply or vehicles run late.

### DRT shifts and operation facilities

[#5291](https://github.com/matsim-org/matsim-libs/pull/5291) · [#5279](https://github.com/matsim-org/matsim-libs/pull/5279) · [#5280](https://github.com/matsim-org/matsim-libs/pull/5280) · [#5292](https://github.com/matsim-org/matsim-libs/pull/5292) · [#5308](https://github.com/matsim-org/matsim-libs/pull/5308) · [#5315](https://github.com/matsim-org/matsim-libs/pull/5315) · [#5312](https://github.com/matsim-org/matsim-libs/pull/5312)

Fixes for shift-based DRT (drt-extensions) and the reservation logic of operation facilities in the common contrib.

- **[#5291](https://github.com/matsim-org/matsim-libs/pull/5291)** Vehicles of ending shifts can be reused for follow-up shifts. With the default look-ahead settings this never happened before.
- Shift ends check facility availability up to the vehicle's service end as an absolute time ([#5279](https://github.com/matsim-org/matsim-libs/pull/5279)), and the reservation of a vehicle waiting at a facility is shortened to its next shift start ([#5280](https://github.com/matsim-org/matsim-libs/pull/5280)).
- Reservations: an overlap with a shared end time is detected, and reservations are counted by peak occupancy ([#5292](https://github.com/matsim-org/matsim-libs/pull/5292)); the buffer time pads stored reservations, so back-to-back reservations conflict as intended ([#5308](https://github.com/matsim-org/matsim-libs/pull/5308)).
- Speed-ups: bounded facility search and less frequent shift break updates ([#5315](https://github.com/matsim-org/matsim-libs/pull/5315)), H3 zone lookups without creating ids ([#5312](https://github.com/matsim-org/matsim-libs/pull/5312)).

### Analysis and SimWrapper

[#5245](https://github.com/matsim-org/matsim-libs/pull/5245) · [#5250](https://github.com/matsim-org/matsim-libs/pull/5250) · [#5260](https://github.com/matsim-org/matsim-libs/pull/5260)

Three additions for analysing runs. One of them changes what every run with the SimWrapper default dashboards produces.

- **[#5245](https://github.com/matsim-org/matsim-libs/pull/5245)** New impact analysis with its own SimWrapper dashboard, now part of the default dashboards. New global options `defaultDelimiter` (default `;`) and `baseCasePathName` for comparing against a base case. The constructor of `ImpactAnalysisDashboard` changed.
- **[#5250](https://github.com/matsim-org/matsim-libs/pull/5250)** VTTS analysis with a SimWrapper dashboard (vsp contrib). Several existing analysis classes, e.g. `AgentWiseComparisonKN` and `AddVttsEtcToActivities`, moved to the sub-package `org.matsim.application.analysis.population.kn`.
- **[#5260](https://github.com/matsim-org/matsim-libs/pull/5260)** New command `write-trips-and-legs` writes the trips and legs CSVs from the output files of a finished run, without a config.

> **What to do:** Runs with the SimWrapper default dashboards now produce an additional impact analysis dashboard. Update imports of the moved analysis classes.

### Core and DSim

[#5241](https://github.com/matsim-org/matsim-libs/pull/5241) · [#5242](https://github.com/matsim-org/matsim-libs/pull/5242) · [#5249](https://github.com/matsim-org/matsim-libs/pull/5249) ⚠ · [#5248](https://github.com/matsim-org/matsim-libs/pull/5248) · [#5307](https://github.com/matsim-org/matsim-libs/pull/5307) · [#5305](https://github.com/matsim-org/matsim-libs/pull/5305)

- **[#5241](https://github.com/matsim-org/matsim-libs/pull/5241)** `NetworkCleaner` with turn restrictions no longer adds `car` to links that did not allow it, and it keeps `disallowedNextLinks` in cyclic graphs.
- **[#5242](https://github.com/matsim-org/matsim-libs/pull/5242)** Guice is now used in its `classes` variant, with ASM 9.10.1 provided separately, because the ASM bundled with Guice failed on newer class file formats. This changes the dependency tree of downstream projects.
- **[#5249](https://github.com/matsim-org/matsim-libs/pull/5249)** **Breaking (not flagged):** DSim rejects configs whose storage capacity factor differs from the flow capacity factor. DSim ignored the storage capacity factor so far; such configs now fail at startup.
- **[#5248](https://github.com/matsim-org/matsim-libs/pull/5248)** DSim handles stuck vehicles and blocked buffers like the QSim. A new test compares the link dynamics of both on a sampled corridor.
- Smaller: `ControllerUtils.createAdhocInjector` accepts overriding modules ([#5307](https://github.com/matsim-org/matsim-libs/pull/5307)), and file endings are also recognised in upper case ([#5305](https://github.com/matsim-org/matsim-libs/pull/5305)).

> **What to do:** DSim configs: set `storageCapacityFactor` equal to `flowCapacityFactor`.

### Freight: logistics maintenance

[#5297](https://github.com/matsim-org/matsim-libs/pull/5297) ⚠ · [#5320](https://github.com/matsim-org/matsim-libs/pull/5320) · [#5251](https://github.com/matsim-org/matsim-libs/pull/5251) · [#5252](https://github.com/matsim-org/matsim-libs/pull/5252)

A large clean-up of the logistics package, plus documentation and test work.

- **[#5297](https://github.com/matsim-org/matsim-libs/pull/5297)** Remaining "solution" names became LogisticChain names, `ForwardLogisticChainSchedulerImpl` was removed, and many signatures changed. Fixes: shipments are loaded with the pickup service time and unloaded with the delivery service time, and `LSPImpl.copyPlan` sets the LSP back-pointer and copies chain attributes.
- Logging instead of `System.out` ([#5320](https://github.com/matsim-org/matsim-libs/pull/5320)), Javadoc for the logistics package ([#5251](https://github.com/matsim-org/matsim-libs/pull/5251)) and test clean-up ([#5252](https://github.com/matsim-org/matsim-libs/pull/5252)).

> **What to do:** Code that uses the logistics API must be adapted. Logistics results can shift because of the service-time fix.

### Railsim, OSM, EV, parking

[#5273](https://github.com/matsim-org/matsim-libs/pull/5273) · [#5276](https://github.com/matsim-org/matsim-libs/pull/5276) · [#5278](https://github.com/matsim-org/matsim-libs/pull/5278) · [#5300](https://github.com/matsim-org/matsim-libs/pull/5300) · [#5235](https://github.com/matsim-org/matsim-libs/pull/5235) · [#5221](https://github.com/matsim-org/matsim-libs/pull/5221)

- Railsim: the tail keeps its overshoot at link boundaries ([#5273](https://github.com/matsim-org/matsim-libs/pull/5273)), and trains no longer brake for a phantom stop at the end of the reserved window ([#5276](https://github.com/matsim-org/matsim-libs/pull/5276)). [#5278](https://github.com/matsim-org/matsim-libs/pull/5278) stops a search that walked the whole route at every link change.
- **[#5300](https://github.com/matsim-org/matsim-libs/pull/5300)** OSM bicycle reader: for ways with `oneway:bicycle=no` or `cycleway=opposite*`, the bike-reverse link now gets its own callback and geometry instead of a copy of the forward link. Networks generated this way change.
- **[#5235](https://github.com/matsim-org/matsim-libs/pull/5235)** EV: charging is now triggered at time steps that are multiples of `chargeTimeStep`, one second later than before.
- **[#5221](https://github.com/matsim-org/matsim-libs/pull/5221)** Parking: new `ParkingSearchParameterizationModule` for parking search times, configurable per vehicle mode.

> **What to do:** Regenerate bicycle networks from OSM if you rely on bike-reverse links.
