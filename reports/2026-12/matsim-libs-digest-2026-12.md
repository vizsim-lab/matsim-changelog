# matsim-libs change digest: December 2026

`main` up to `50a5ecb` · generated Jan 1, 2027

**73** merged PRs · **18** contributors · **+41,216 / −5,129** lines · **6** breaking changes (1 flagged)

## Highlights

- **Breaking changes:** six PRs break compatibility, but only [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) is flagged. Not flagged: the freight PRs [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) and [#5364](https://github.com/matsim-org/matsim-libs/pull/5364) and the EV PRs [#5336](https://github.com/matsim-org/matsim-libs/pull/5336), [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) and [#5339](https://github.com/matsim-org/matsim-libs/pull/5339). Four more are possibly breaking: [#5319](https://github.com/matsim-org/matsim-libs/pull/5319), [#5359](https://github.com/matsim-org/matsim-libs/pull/5359) and [#5259](https://github.com/matsim-org/matsim-libs/pull/5259) change API or config added in November, and [#5214](https://github.com/matsim-org/matsim-libs/pull/5214) rejects inconsistent chained departures.
- **Core:** SpeedyALT, the default router, is faster and returns the least-cost path with turn restrictions; where several routes are equally good, it can pick another one ([#5402](https://github.com/matsim-org/matsim-libs/pull/5402)). kinematicWaves runs change slightly ([#5310](https://github.com/matsim-org/matsim-libs/pull/5310)), and within-day travel times count vehicles still on a link ([#5267](https://github.com/matsim-org/matsim-libs/pull/5267)).
- **EV:** a large feature package in 18 PRs: bidirectional charging (V2G), tariffs and billing, smart charging with energy forecasts, estimates of charger waiting times, and charging sessions that continue into the next iteration.
- **DRT:** `waitTime` is redefined, and `drt_legs.csv` gains the column `waitTimeAtStop` ([#5323](https://github.com/matsim-org/matsim-libs/pull/5323)). In informed mode choice, `MultiModalDrtLegEstimator` now subtracts the DRT fare instead of adding it ([#5225](https://github.com/matsim-org/matsim-libs/pull/5225)). Pickup/dropoff restrictions can be combined ([#5359](https://github.com/matsim-org/matsim-libs/pull/5359)), and constraint sets can depend on the zone ([#5370](https://github.com/matsim-org/matsim-libs/pull/5370)).
- **Public transit:** optional PT stats as counterparts of the DRT stats ([#5344](https://github.com/matsim-org/matsim-libs/pull/5344); off by default since [#5404](https://github.com/matsim-org/matsim-libs/pull/5404)). SwissRailRaptor can route on timetables with delays ([#5306](https://github.com/matsim-org/matsim-libs/pull/5306)) and compute trees for several departure times in one pass ([#5387](https://github.com/matsim-org/matsim-libs/pull/5387)).
- **Freight and railsim:** jsprit plans each carrier vehicle on the network of its mode ([#5364](https://github.com/matsim-org/matsim-libs/pull/5364)). Railsim trains emit leave events and change links at the right time when braking ([#5275](https://github.com/matsim-org/matsim-libs/pull/5275), [#5277](https://github.com/matsim-org/matsim-libs/pull/5277)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#5267](https://github.com/matsim-org/matsim-libs/pull/5267) | core | count trips in progress in WithinDayTravelTime | Fix | Medium | – | Results | +285 / −12 | Dec 3 |
| [#5327](https://github.com/matsim-org/matsim-libs/pull/5327) | core | add a longer comment | Comment | Low | – | – | +22 / −2 | Dec 7 |
| [#5328](https://github.com/matsim-org/matsim-libs/pull/5328) | core | score stuck agents as the QSim does, deliver the last time step's messages | Fix | Low | – | Results | +296 / −47 | Dec 9 |
| [#5331](https://github.com/matsim-org/matsim-libs/pull/5331) | core | add onDemand and latestDepartureOffset to transit route stop | Feature | Low | – | Input, API | +342 / −2 | Dec 10 |
| [#5310](https://github.com/matsim-org/matsim-libs/pull/5310) | core | refill and scale the inflow capacity of kinematicWaves (#5239) | Fix | Medium | – | Results | +406 / −34 | Dec 15 |
| [#5306](https://github.com/matsim-org/matsim-libs/pull/5306) | core | route on timetable versions with times per departure and stop | Feature | Low | – | Config, API | +1,569 / −60 | Dec 15 |
| [#5329](https://github.com/matsim-org/matsim-libs/pull/5329) | core | stop QNodeImpl loops when no in-link is left | Fix | Low | – | – | +103 / −3 | Dec 18 |
| [#5214](https://github.com/matsim-org/matsim-libs/pull/5214) | core | Reject chained departures that travel backwards in time | Fix | Low | Possible | Input | +36 / −5 | Dec 18 |
| [#5387](https://github.com/matsim-org/matsim-libs/pull/5387) | core | range tree for several departure times | Feature | Low | – | API | +1,034 / −63 | Dec 22 |
| [#5309](https://github.com/matsim-org/matsim-libs/pull/5309) | core | measure the maximum duration of an activity from its start after resetCaches | Fix | Low | – | Results | +219 / −9 | Dec 23 |
| [#5344](https://github.com/matsim-org/matsim-libs/pull/5344) | core | write PT counterparts of the DRT customer and vehicle stats | Feature | Medium | – | Output, Config | +3,541 / −33 | Dec 23 |
| [#5402](https://github.com/matsim-org/matsim-libs/pull/5402) | core | Faster and more correct routing with SpeedyALT | Performance | Medium | – | Results | +880 / −368 | Dec 29 |
| [#5401](https://github.com/matsim-org/matsim-libs/pull/5401) | core | use a separate router factory for the direct distance of the pt stats | Fix | Low | – | – | +9 / −7 | Dec 29 |
| [#5404](https://github.com/matsim-org/matsim-libs/pull/5404) | core | make the pt stats optional | Fix | Low | – | Config, Output | +33 / −6 | Dec 29 |
| [#4806](https://github.com/matsim-org/matsim-libs/pull/4806) | accessibility | Person-based accessibility | Feature | Medium | – | Config, Output | +970 / −86 | Dec 14 |
| [#5351](https://github.com/matsim-org/matsim-libs/pull/5351) | accessibility | use each person's scoring parameters in person-based accessibility | Feature | Low | – | Config, Results | +580 / −63 | Dec 15 |
| [#5338](https://github.com/matsim-org/matsim-libs/pull/5338) | atap | stability and performance improvements | Feature | Medium | – | Results, Output | +3,463 / −410 | Dec 13 |
| [#5334](https://github.com/matsim-org/matsim-libs/pull/5334) | common | support repeated configurable parameter sets | Feature | Low | – | API | +173 / −10 | Dec 11 |
| [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) | drt | wait time counts from the earliest departure, report the wait at the stop separately | Fix | Medium | **Yes** (flagged) | Output, Results | +35 / −15 | Dec 2 |
| [#5324](https://github.com/matsim-org/matsim-libs/pull/5324) | drt | slot round robin and variant refinement for repeated selective insertion | Feature | Low | – | Config | +463 / −17 | Dec 2 |
| [#5319](https://github.com/matsim-org/matsim-libs/pull/5319) | drt | report stop candidates in the DrtRequest submitted event | Feature | Medium | Possible | API, Events | +465 / −161 | Dec 3 |
| [#5060](https://github.com/matsim-org/matsim-libs/pull/5060) | drt | DRT Level of Service Output + Integration into DRT Accessibility | Feature | Medium | – | Config, Output | +1,502 / −57 | Dec 14 |
| [#5361](https://github.com/matsim-org/matsim-libs/pull/5361) | drt | expose the pickup merge condition of the insertion scheduler | Refactoring | Low | – | – | +36 / −2 | Dec 16 |
| [#5359](https://github.com/matsim-org/matsim-libs/pull/5359) | drt | combine pickup/dropoff restrictions with logical AND / OR | Feature | Low | Possible | Config, API | +889 / −78 | Dec 17 |
| [#5370](https://github.com/matsim-org/matsim-libs/pull/5370) | drt | choose optimization constraints set by zone | Feature | Low | – | Config | +596 / −5 | Dec 18 |
| [#5368](https://github.com/matsim-org/matsim-libs/pull/5368) | drt | count waiting inside a stop as slack for insertions | Feature | Low | – | Config | +575 / −14 | Dec 18 |
| [#5322](https://github.com/matsim-org/matsim-libs/pull/5322) | drt-extensions | do not move a shift break that holds requests | Fix | Low | – | Results | +52 / −0 | Dec 1 |
| [#5345](https://github.com/matsim-org/matsim-libs/pull/5345) | drt-extensions | add price-aware smart charging example | Feature | Low | – | – | +256 / −0 | Dec 14 |
| [#5360](https://github.com/matsim-org/matsim-libs/pull/5360) | drt-extensions | config and schedule model for flexible transit | Feature | Low | – | Config | +1,167 / −0 | Dec 18 |
| [#5225](https://github.com/matsim-org/matsim-libs/pull/5225) | drt-extensions | subtract fare in MultiModalDrtLegEstimator utility | Fix | Medium | – | Results | +88 / −1 | Dec 18 |
| [#5375](https://github.com/matsim-org/matsim-libs/pull/5375) | drt-extensions | close chart files after writing | Fix | Low | – | – | +17 / −17 | Dec 21 |
| [#5374](https://github.com/matsim-org/matsim-libs/pull/5374) | drt-extensions | validate the flexible transit schedule at read time | Fix | Low | – | – | +622 / −10 | Dec 21 |
| [#5335](https://github.com/matsim-org/matsim-libs/pull/5335) | ev | add time sequence utility | Feature | Low | – | – | +889 / −0 | Dec 12 |
| [#5336](https://github.com/matsim-org/matsim-libs/pull/5336) | ev | support variable and bidirectional charging power | Feature | Medium | **Yes** (not flagged) | API, Events, Input | +1,194 / −110 | Dec 12 |
| [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) | ev | add charging session contexts and provider hooks | Refactoring | Medium | **Yes** (not flagged) | API | +1,321 / −352 | Dec 12 |
| [#5339](https://github.com/matsim-org/matsim-libs/pull/5339) | ev | integrate charging tariffs and billing | Feature | Medium | **Yes** (not flagged) | Config, API, Events, Output | +3,071 / −1,355 | Dec 13 |
| [#5340](https://github.com/matsim-org/matsim-libs/pull/5340) | ev | add myopic smart charging and scheduled power policies | Feature | Medium | – | Config | +1,573 / −17 | Dec 13 |
| [#5341](https://github.com/matsim-org/matsim-libs/pull/5341) | ev | add daily smart charging and energy forecasts | Feature | Medium | – | Config, Build | +2,082 / −87 | Dec 13 |
| [#5343](https://github.com/matsim-org/matsim-libs/pull/5343) | ev | add managed V2G operators and tariffs | Feature | Medium | – | Config | +3,558 / −55 | Dec 14 |
| [#5349](https://github.com/matsim-org/matsim-libs/pull/5349) | ev | account for delayed V2G energy events in DSim | Fix | Low | – | Results | +111 / −10 | Dec 14 |
| [#5346](https://github.com/matsim-org/matsim-libs/pull/5346) | ev | complete reservation regressions and reduce stress retries | Tests | Low | – | – | +51 / −1 | Dec 14 |
| [#5350](https://github.com/matsim-org/matsim-libs/pull/5350) | ev | tariff analysis for smart and v2g charging | Feature | Low | – | Output | +790 / −7 | Dec 14 |
| [#5354](https://github.com/matsim-org/matsim-libs/pull/5354) | ev | fix sevc:tarrifs attribute and strategic charging tariff typos | Fix | Low | – | Input | +19 / −22 | Dec 15 |
| [#5355](https://github.com/matsim-org/matsim-libs/pull/5355) | ev | break Guice circular dependency when loading XML chargers with StrategicChargingModule | Fix | Low | – | – | +81 / −16 | Dec 15 |
| [#5357](https://github.com/matsim-org/matsim-libs/pull/5357) | ev | attribute based charger access | Fix | Low | – | Results | +1 / −1 | Dec 15 |
| [#5367](https://github.com/matsim-org/matsim-libs/pull/5367) | ev | Tests on Windows | Fix | Low | – | – | +61 / −12 | Dec 17 |
| [#5382](https://github.com/matsim-org/matsim-libs/pull/5382) | ev | charger estimation in sevc | Feature | Low | – | Config, Output | +1,300 / −5 | Dec 21 |
| [#5383](https://github.com/matsim-org/matsim-libs/pull/5383) | ev | plugged charger and tariff propagation between iterations in strategic charging | Feature | Low | – | Config | +933 / −11 | Dec 22 |
| [#5386](https://github.com/matsim-org/matsim-libs/pull/5386) | ev | close charger estimation CSV files | Fix | Low | – | – | +39 / −40 | Dec 22 |
| [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) | freight | Cleanup carriers | Refactoring | Medium | **Yes** (not flagged) | API, Input, Output | +359 / −497 | Dec 15 |
| [#5364](https://github.com/matsim-org/matsim-libs/pull/5364) | freight | Respect vehicle network modes in jsprit routing | Feature | Medium | **Yes** (not flagged) | API, Input, Results | +756 / −551 | Dec 18 |
| [#5272](https://github.com/matsim-org/matsim-libs/pull/5272) | railsim | release arrival reservations at a reversal and never reverse onto unheld track | Fix | Low | – | Results | +691 / −62 | Dec 3 |
| [#5274](https://github.com/matsim-org/matsim-libs/pull/5274) | railsim | clamp the approved distance of a train to zero | Fix | Low | – | Results | +112 / −1 | Dec 3 |
| [#5275](https://github.com/matsim-org/matsim-libs/pull/5275) | railsim | time the link change of a decelerating train by kinematics | Fix | Medium | – | Results, Events | +195 / −2 | Dec 3 |
| [#5277](https://github.com/matsim-org/matsim-libs/pull/5277) | railsim | emit vehicle and person leave events at the end of a leg | Fix | Medium | – | Events | +175 / −1 | Dec 3 |
| [#5369](https://github.com/matsim-org/matsim-libs/pull/5369) | railsim | keep chained departures in formation tests consistent | Tests | Low | – | – | +22 / −26 | Dec 18 |
| [#5380](https://github.com/matsim-org/matsim-libs/pull/5380) | sbb-extensions | share pt skim trees between origins with the same stops | Performance | Low | – | – | +335 / −49 | Dec 21 |
| [#5378](https://github.com/matsim-org/matsim-libs/pull/5378) | sbb-extensions | make pt skim connection shares iterate deterministically | Fix | Low | – | Output | +22 / −2 | Dec 21 |
| [#5385](https://github.com/matsim-org/matsim-libs/pull/5385) | sbb-extensions | leave self pairs out of intrazonal network and beeline skims | Fix | Low | – | Output | +131 / −4 | Dec 22 |
| [#5301](https://github.com/matsim-org/matsim-libs/pull/5301) | sumo | opt-in conversion of footway, pedestrian and track edges | Feature | Low | – | Input | +299 / −5 | Dec 18 |
| [#5259](https://github.com/matsim-org/matsim-libs/pull/5259) | vsp | ask the run's scoring function for MUSE, money and travel | Fix | Low | Possible | Output, API | +210 / −144 | Dec 18 |
| [#5342](https://github.com/matsim-org/matsim-libs/pull/5342) | Build & CI | bump the bag-of-cats group across 1 directory with 45 updates | Build | Low | – | Build | +67 / −45 | Dec 14 |
| [#5348](https://github.com/matsim-org/matsim-libs/pull/5348) | Build & CI | bump the bag-of-cats group with 3 updates | Build | Low | – | Build | +3 / −3 | Dec 15 |
| [#5313](https://github.com/matsim-org/matsim-libs/pull/5313) | Build & CI | bump the github-actions group across 1 directory with 2 updates | Build | Low | – | Build | +6 / −6 | Dec 15 |
| [#5270](https://github.com/matsim-org/matsim-libs/pull/5270) | Build & CI | bump org.apache.fory:fory-core from 1.7.7 to 1.7.8 | Build | Low | – | Build | +1 / −1 | Dec 15 |
| [#5332](https://github.com/matsim-org/matsim-libs/pull/5332) | Build & CI | deploy DTDs on push to main | CI | Low | – | Build | +6 / −4 | Dec 15 |
| [#5365](https://github.com/matsim-org/matsim-libs/pull/5365) | Build & CI | bump the bag-of-cats group across 1 directory with 5 updates | Build | Low | – | Build | +6 / −6 | Dec 17 |
| [#5372](https://github.com/matsim-org/matsim-libs/pull/5372) | Build & CI | bump the bag-of-cats group with 4 updates | Build | Low | – | Build | +5 / −5 | Dec 18 |
| [#5371](https://github.com/matsim-org/matsim-libs/pull/5371) | Build & CI | bump github/codeql-action | Build | Low | – | Build | +3 / −3 | Dec 21 |
| [#5377](https://github.com/matsim-org/matsim-libs/pull/5377) | Build & CI | replace deprecated setup-java server credential inputs | CI | Low | – | Build | +6 / −6 | Dec 21 |
| [#5384](https://github.com/matsim-org/matsim-libs/pull/5384) | Build & CI | bump the bag-of-cats group with 3 updates | Build | Low | – | Build | +3 / −3 | Dec 21 |
| [#5388](https://github.com/matsim-org/matsim-libs/pull/5388) | Build & CI | bump the bag-of-cats group with 3 updates | Build | Low | – | Build | +4 / −4 | Dec 23 |
| [#5389](https://github.com/matsim-org/matsim-libs/pull/5389) | Build & CI | bump org.apache.maven.plugins:maven-source-plugin | Build | Low | – | Build | +1 / −1 | Dec 23 |

## Notable changes

### EV contrib: bidirectional charging, tariffs, smart charging and charger forecasts

[#5336](https://github.com/matsim-org/matsim-libs/pull/5336) ⚠ · [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) ⚠ · [#5339](https://github.com/matsim-org/matsim-libs/pull/5339) ⚠ · [#5340](https://github.com/matsim-org/matsim-libs/pull/5340) · [#5341](https://github.com/matsim-org/matsim-libs/pull/5341) · [#5343](https://github.com/matsim-org/matsim-libs/pull/5343) · [#5350](https://github.com/matsim-org/matsim-libs/pull/5350) · [#5382](https://github.com/matsim-org/matsim-libs/pull/5382) · [#5383](https://github.com/matsim-org/matsim-libs/pull/5383) · [#5357](https://github.com/matsim-org/matsim-libs/pull/5357) · [#5335](https://github.com/matsim-org/matsim-libs/pull/5335) · [#5349](https://github.com/matsim-org/matsim-libs/pull/5349) · [#5346](https://github.com/matsim-org/matsim-libs/pull/5346) · [#5354](https://github.com/matsim-org/matsim-libs/pull/5354) · [#5355](https://github.com/matsim-org/matsim-libs/pull/5355) · [#5345](https://github.com/matsim-org/matsim-libs/pull/5345) · [#5367](https://github.com/matsim-org/matsim-libs/pull/5367) · [#5386](https://github.com/matsim-org/matsim-libs/pull/5386)

From Dec 12 to 22, a series of PRs extended the EV contrib. The basis is variable and bidirectional charging power: vehicles can feed energy back, limited by the new attributes `feedingPlugPower_W` (per charging point) and `maximumFeedingPower_W` (per vehicle). On top of that come charging session contexts, a tariff and billing system for strategic EV charging (SEVC), smart charging with energy forecasts, managed V2G operators, estimates of charger waiting times and charging sessions that continue into the next iteration. Three of the PRs break existing configs or extensions without being flagged.

- **[#5336](https://github.com/matsim-org/matsim-libs/pull/5336)** Variable and bidirectional charging power. `EnergyChargedEvent.energy` can now be negative (energy fed back). The `ChargingStrategy` interface has new signatures, e.g. `isChargingCompleted(now)`.
- **[#5337](https://github.com/matsim-org/matsim-libs/pull/5337)** Charging session contexts and provider hooks. `ChargingSlot` is now an interface instead of a record, and `WithinDayChargingStrategy` is gone.
- **[#5339](https://github.com/matsim-org/matsim-libs/pull/5339)** Tariffs and billing: the previous SEVC cost models (parameter sets for default, attribute-based and tariff-based costs, plus `setChargingCosts(…)` and related methods in `StrategicChargingUtils`) are replaced by tariffs: uniform for all, via tariff data per charger, or as named tariffs in the config that chargers reference via the attribute `sevc:tariffs`. New: `ChargingTariffEvent` and the attribute `power` in `EnergyChargedEvent`.
- **[#5340](https://github.com/matsim-org/matsim-libs/pull/5340)** Smart charging per person: `myopic` (cheapest intervals within the charging session), `minmax` and `replay`.
- **[#5341](https://github.com/matsim-org/matsim-libs/pull/5341)** Strategy `daily`: optimises energy purchase across all planned charging opportunities of the day, using a consumption forecast. New dependency: ojAlgo.
- **[#5343](https://github.com/matsim-org/matsim-libs/pull/5343)** Managed V2G operators with their own tariffs and shared feed-in limits.
- **[#5350](https://github.com/matsim-org/matsim-libs/pull/5350)** Tariff and V2G analyses as CSV, e.g. `sevc_charging_tariffs.csv`; time resolution via `analysisInterval` (default 900 s).
- **[#5382](https://github.com/matsim-org/matsim-libs/pull/5382)** Optional parameter set `estimation` in `strategic_charging`: it learns waiting times and the probability of leaving the queue per charger and time bin from iteration to iteration, writes `sevc_charger_estimation.csv` and offers the values to custom code through `ChargerEstimator`. Charger choice and scoring do not use it by themselves.
- **[#5383](https://github.com/matsim-org/matsim-libs/pull/5383)** Option `propagateChargingState` (default: off): vehicles that are still plugged in at the end of an iteration continue at the same charger and tariff in the next one, for runs whose iterations stand for consecutive days. QSim only; requires `ev.initialSocBehavior = UpdateAfterIteration`.
- **[#5357](https://github.com/matsim-org/matsim-libs/pull/5357)** `AttributeBasedChargerAccess` checked the union instead of the intersection of subscriptions, so everyone could use chargers that require a subscription. Now only persons with a matching subscription can.
- Smaller pieces: a time series utility ([#5335](https://github.com/matsim-org/matsim-libs/pull/5335)), delayed V2G energy events in DSim ([#5349](https://github.com/matsim-org/matsim-libs/pull/5349)), tests ([#5346](https://github.com/matsim-org/matsim-libs/pull/5346)), an eDRT example with price-aware charging ([#5345](https://github.com/matsim-org/matsim-libs/pull/5345)), typo fixes ([#5354](https://github.com/matsim-org/matsim-libs/pull/5354): the charger attribute is `sevc:tariffs` again instead of `sevc:tarrifs`), a Guice circular dependency when loading chargers from XML with `StrategicChargingModule` ([#5355](https://github.com/matsim-org/matsim-libs/pull/5355)), and output files that are now closed after writing, which fixes tests on Windows ([#5367](https://github.com/matsim-org/matsim-libs/pull/5367), [#5386](https://github.com/matsim-org/matsim-libs/pull/5386)).

> **What to do:** Migrate SEVC configs from the old cost parameter sets to tariffs. Adapt custom `ChargingStrategy` implementations and code that creates `ChargingSlot`s. Prepare analyses of `EnergyChargedEvent` for negative energy values. With charger subscriptions, expect fewer users at restricted chargers ([#5357](https://github.com/matsim-org/matsim-libs/pull/5357)).

### DRT: wait time redefined, fare sign fixed, stop candidates in the event

[#5323](https://github.com/matsim-org/matsim-libs/pull/5323) ⚠ · [#5225](https://github.com/matsim-org/matsim-libs/pull/5225) · [#5319](https://github.com/matsim-org/matsim-libs/pull/5319) · [#5324](https://github.com/matsim-org/matsim-libs/pull/5324) · [#5322](https://github.com/matsim-org/matsim-libs/pull/5322)

[#5323](https://github.com/matsim-org/matsim-libs/pull/5323) is the only change of the month that is explicitly flagged as breaking. It mainly affects analyses of prebooking scenarios.

- **[#5323](https://github.com/matsim-org/matsim-libs/pull/5323)** The `waitTime` of a DRT leg now counts from the earliest possible departure, whichever pickup stop is chosen; the lead time of a prebooking no longer counts as waiting. The actual wait at the stop is in the new last column `waitTimeAtStop` of `drt_legs.csv`. In prebooking runs, `totalTravelTime_mean`, the travel time plots and the wait estimate of `OnlineSimulationBasedDrtEstimator` change as well.
- **[#5225](https://github.com/matsim-org/matsim-libs/pull/5225)** drt-extensions: `MultiModalDrtLegEstimator` added the fare to the estimated utility instead of subtracting it, so more expensive DRT trips looked more attractive in informed mode choice. Mode choice with DRT fares changes.
- **[#5319](https://github.com/matsim-org/matsim-libs/pull/5319)** `DrtRequestSubmittedEvent` reports the stop candidates of a request (attribute `stopCandidates`, JSON with coordinates, walk time and walk distance). Types were renamed for this (`DrtStopCandidate(s)` → `RequestStopCandidate(s)`), and prebooking requires a `DrtRequestCreator`.
- **[#5324](https://github.com/matsim-org/matsim-libs/pull/5324)** New options `slotRoundRobin` and `refineVariants` for `RepeatedSelectiveInsertionSearch`, off by default.
- **[#5322](https://github.com/matsim-org/matsim-libs/pull/5322)** drt-extensions: shift breaks that already hold requests are no longer moved. Before, schedules could end up with a pickup without its dropoff, or vice versa.

> **What to do:** Check parsers and analyses of `drt_legs.csv` for the additional column. Do not compare wait times of prebooking runs directly with older runs. Expect different DRT mode shares in informed mode choice with `MultiModalDrtLegEstimator` and fares ([#5225](https://github.com/matsim-org/matsim-libs/pull/5225)).

### DRT: combined restrictions, constraints by zone, groundwork for flexible transit

[#5359](https://github.com/matsim-org/matsim-libs/pull/5359) · [#5370](https://github.com/matsim-org/matsim-libs/pull/5370) · [#5368](https://github.com/matsim-org/matsim-libs/pull/5368) · [#5360](https://github.com/matsim-org/matsim-libs/pull/5360) · [#5374](https://github.com/matsim-org/matsim-libs/pull/5374) · [#5361](https://github.com/matsim-org/matsim-libs/pull/5361) · [#5375](https://github.com/matsim-org/matsim-libs/pull/5375)

New options, all inactive unless configured. Only [#5359](https://github.com/matsim-org/matsim-libs/pull/5359) can require changes to existing configs.

- **[#5359](https://github.com/matsim-org/matsim-libs/pull/5359)** Pickup/dropoff restrictions (added in November, [#5261](https://github.com/matsim-org/matsim-libs/pull/5261)) can be combined: a `pickupDropoffRestriction` set is either an area or combines nested sets with `combination` = `and`, `or` or `not`. `requiredInArea` no longer defaults to `pickupOrDropoff` and must be set for every area. `DrtPickupDropoffRestriction` is now an interface; the area logic moved to `AreaDrtPickupDropoffRestriction`.
- **[#5370](https://github.com/matsim-org/matsim-libs/pull/5370)** Optional parameter set `spatialConstraintSetChooser` in `drtOptimizationConstraints`: the constraint set is chosen by the zone (shp or gpkg) that contains the access and/or egress stop. Outside all zones the default set applies.
- **[#5368](https://github.com/matsim-org/matsim-libs/pull/5368)** Option `stopCompression` (default: off): the time a vehicle waits within a stop, e.g. for a prebooked passenger's earliest departure, counts as slack for new insertions.
- **[#5360](https://github.com/matsim-org/matsim-libs/pull/5360)** First pieces of flexible transit in drt-extensions: an optional `flexibleTransit` parameter set turns a stop-based DRT mode into a line service that serves the mandatory stops of its schedule on time and may stop on demand in between. The schedule is checked when it is read ([#5374](https://github.com/matsim-org/matsim-libs/pull/5374)). There is no simulation behaviour yet; dispatch and scheduling follow in later PRs.
- Smaller pieces: `DefaultRequestInsertionScheduler.canMergePickup(…)` is public ([#5361](https://github.com/matsim-org/matsim-libs/pull/5361)), and DRT chart files are closed after writing ([#5375](https://github.com/matsim-org/matsim-libs/pull/5375)).

> **What to do:** If you use `pickupDropoffRestriction`, set `requiredInArea` for every area. Code that created a `DrtPickupDropoffRestriction` now creates an `AreaDrtPickupDropoffRestriction`.

### Freight: network modes in jsprit and carrier clean-up, both with unflagged breaking changes

[#5364](https://github.com/matsim-org/matsim-libs/pull/5364) ⚠ · [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) ⚠

Neither PR is flagged as breaking. [#5364](https://github.com/matsim-org/matsim-libs/pull/5364) is titled as a feature and [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) as a refactoring, but both change the API, and [#5364](https://github.com/matsim-org/matsim-libs/pull/5364) also changes tour planning.

- **[#5364](https://github.com/matsim-org/matsim-libs/pull/5364)** jsprit routes each vehicle on the network of its vehicle type's network mode; connections the vehicle cannot use get infinite costs, time and distance. Vehicle types without a network mode are rejected. `CarriersUtils.addRoadPricingForVRPToEnsureSolutionsBasedOnNetworkModes(…)`, the previous workaround with tolls, was removed.
- **Checks ([#5364](https://github.com/matsim-org/matsim-libs/pull/5364)):** `CarrierConsistencyCheckers.checkBeforePlanning(…)` takes the network as an additional argument and logs an error if depot or job links do not allow the vehicles' modes. `CarrierTimeAndSpaceTourRouter` throws an exception if a start or destination link does not allow the vehicle's mode or no route exists. The constructors of `NetworkBasedTransportCosts.MatsimVehicleWrapper` are no longer public.
- **[#5330](https://github.com/matsim-org/matsim-libs/pull/5330)** **API:** methods in `CarrierShipment` and `CarrierService` that were deprecated since late 2024 or early 2025 are removed (e.g. `getSize()`, `getFrom()`, `setPickupTimeWindow(…)`). `getServiceStaringTimeWindow()` is now `getServiceStartingTimeWindow()`.
- **Carrier and LSP XML ([#5330](https://github.com/matsim-org/matsim-libs/pull/5330)):** the time window attributes are now `latestStart` (instead of `latestEnd`) as well as `earliestStartPickup`/`latestStartPickup` and `earliestStartDelivery`/`latestStartDelivery` (instead of `startPickup`/`endPickup` etc.). Old names are still accepted when reading; only the new ones are written.
- **small-scale-traffic-generation ([#5330](https://github.com/matsim-org/matsim-libs/pull/5330)):** the CSV columns `firstJobElementStartTime`/`…EndTime` (and `secondJobElement…`) are now `…EarliestStartTime`/`…LatestStartTime`. The old names are no longer accepted.

> **What to do:** Give every carrier vehicle type a network mode and remove calls of `addRoadPricingForVRPToEnsureSolutionsBasedOnNetworkModes(…)`. Recompile your code against the new API. Switch scripts that read `output_carriers.xml.gz` or LSP outputs to the new attribute names. Rename the columns of demand CSV files.

### Core: faster SpeedyALT, kinematicWaves, within-day and QSim fixes

[#5402](https://github.com/matsim-org/matsim-libs/pull/5402) · [#5310](https://github.com/matsim-org/matsim-libs/pull/5310) · [#5267](https://github.com/matsim-org/matsim-libs/pull/5267) · [#5309](https://github.com/matsim-org/matsim-libs/pull/5309) · [#5329](https://github.com/matsim-org/matsim-libs/pull/5329) · [#5328](https://github.com/matsim-org/matsim-libs/pull/5328) · [#5327](https://github.com/matsim-org/matsim-libs/pull/5327)

No breaking changes in core, but several changes that shift results.

- **[#5402](https://github.com/matsim-org/matsim-libs/pull/5402)** SpeedyALT, the default router, is faster: it skips links that cannot improve a node, computes each estimate only once, also places landmarks along one-way roads and orders the nodes spatially. With turn restrictions it now returns the least-cost path, and a route only ends on the destination link if the turn onto it is allowed; a link that can only be entered by a forbidden turn gets no route anymore (this also applies to the CH routers). Where several routes cost the same, another one can be chosen, and repeated lookups of free-speed travel times return the same value. Reference results of many tests changed.
- **[#5310](https://github.com/matsim-org/matsim-libs/pull/5310)** With `kinematicWaves`, the QSim refilled a link's inflow capacity only while the link was active. A vehicle with a high PCU, e.g. a truck on a short link, could leave the inflow capacity negative and block the link until the stuck time. Missed refills are now caught up, and the inflow capacity starts full, as in DSim. This slightly changes every kinematicWaves run.
- **[#5267](https://github.com/matsim-org/matsim-libs/pull/5267)** `WithinDayTravelTime` treats vehicles still on a link as a lower bound of its travel time. Before, a blocked link fell back to free speed after the observation window, so within-day rerouting and the DVRP online travel time estimate (DRT, taxi) sent vehicles straight into the jam.
- **[#5309](https://github.com/matsim-org/matsim-libs/pull/5309)** Within-day: `resetCaches()` during an activity restarted its maximum duration, so after a plan change the activity ended late. The maximum duration now counts from the activity start. EV charging in a queue extends the duration explicitly; the reference outputs of the EV example are unchanged.
- **[#5329](https://github.com/matsim-org/matsim-libs/pull/5329)** QSim: rounding errors at a node could leave a residual capacity after all in-links were handled. The random node transition then looped forever, and the deterministic one failed. The loops now also stop when no in-link is left.
- **[#5328](https://github.com/matsim-org/matsim-libs/pull/5328)** Distributed simulation (code in core): stuck agents are scored as in the QSim, messages of the last time step are still delivered, and stuck events of passengers carry their own mode. Scores of DSim runs change.
- **[#5327](https://github.com/matsim-org/matsim-libs/pull/5327)** Only a comment and formatting in `QueueWithBuffer` (flow capacity easing for vehicles with a small PCU), no logic change. The title does not follow the Conventional Commits format.

> **What to do:** Expect slightly different results with SpeedyALT, above all in networks with turn restrictions, and in kinematicWaves runs, as well as different travel times and routes in within-day or DVRP scenarios with congestion.

### Public transit: PT stats, SwissRailRaptor extensions, skims

[#5344](https://github.com/matsim-org/matsim-libs/pull/5344) · [#5401](https://github.com/matsim-org/matsim-libs/pull/5401) · [#5404](https://github.com/matsim-org/matsim-libs/pull/5404) · [#5306](https://github.com/matsim-org/matsim-libs/pull/5306) · [#5387](https://github.com/matsim-org/matsim-libs/pull/5387) · [#5214](https://github.com/matsim-org/matsim-libs/pull/5214) · [#5331](https://github.com/matsim-org/matsim-libs/pull/5331) · [#5332](https://github.com/matsim-org/matsim-libs/pull/5332) · [#5385](https://github.com/matsim-org/matsim-libs/pull/5385) · [#5380](https://github.com/matsim-org/matsim-libs/pull/5380) · [#5378](https://github.com/matsim-org/matsim-libs/pull/5378)

Mostly new, optional features. [#5214](https://github.com/matsim-org/matsim-libs/pull/5214) can stop runs whose transit schedule has inconsistent chained departures.

- **[#5344](https://github.com/matsim-org/matsim-libs/pull/5344)** New PT counterparts of the DRT stats: `pt_customer_stats.csv` and `pt_vehicle_stats.csv` with one row per iteration, and the command `pt-stats`, which computes the rows from a finished run. New `transit` parameters: `writePtStats`, `ptStatsDirectDistance` (iterations in which the direct car distance of each PT trip is routed; default `lastIteration`) and `farePartners`.
- The PT stats were on by default when merged. [#5401](https://github.com/matsim-org/matsim-libs/pull/5401) made the direct-distance routing much faster (about ten times on a network with 74,000 nodes), and [#5404](https://github.com/matsim-org/matsim-libs/pull/5404) switched the stats off by default, as they still cost over 20 minutes per run on a mid-sized scenario. Snapshots built between Dec 23 and Dec 29 before [#5404](https://github.com/matsim-org/matsim-libs/pull/5404) write them in every run that simulates transit.
- **[#5306](https://github.com/matsim-org/matsim-libs/pull/5306)** SwissRailRaptor can route on timetables whose times differ from the schedule per departure and stop, e.g. because of delays: option `useTimetableUpdates` (default: off), a `RaptorTimetableProvider` that chooses the timetable per request, and `VersionedRaptorTimetable` for updated versions. The option cannot be combined with the range query, capacity constraints or chained departures. Without it, routing does not change.
- **[#5387](https://github.com/matsim-org/matsim-libs/pull/5387)** `SwissRailRaptor.calcTreeRange(…)` computes the least-cost trees of several departure times in one pass (rRAPTOR). It is much faster than one `calcTree(…)` per departure time, but in tests about 1% of the arrivals differ.
- **[#5214](https://github.com/matsim-org/matsim-libs/pull/5214)** SwissRailRaptor rejects chained departures that leave before the previous departure arrives. Before, only an assertion checked this, which is off in normal runs. A railsim test scenario was corrected for this ([#5369](https://github.com/matsim-org/matsim-libs/pull/5369)).
- **[#5331](https://github.com/matsim-org/matsim-libs/pull/5331)** `TransitRouteStop` has the optional attributes `onDemand` (on-demand stop, e.g. from GTFS `pickup_type`/`drop_off_type` 2 and 3) and `latestDepartureOffset` (latest possible departure, i.e. a departure window). `transitSchedule_v2.dtd` is extended accordingly. The attributes are only written when set, and the new interface methods are default methods. The simulation does not use them yet. Also fixed: the copy builder lost `allowBoarding`/`allowAlighting`. [#5332](https://github.com/matsim-org/matsim-libs/pull/5332) fixes the deployment of changed DTDs to the website, which failed after [#5331](https://github.com/matsim-org/matsim-libs/pull/5331).
- sbb-extensions skims: intrazonal values no longer include the pair of a point with itself. Beeline values rise by the factor n/(n-1) with n points per zone, car values change as well ([#5385](https://github.com/matsim-org/matsim-libs/pull/5385)). PT skims share routing trees between time windows and between origins with the same stops ([#5380](https://github.com/matsim-org/matsim-libs/pull/5380)), and their sums no longer depend on the iteration order of a hash map ([#5378](https://github.com/matsim-org/matsim-libs/pull/5378)).

> **What to do:** Check transit schedules with chained departures before updating ([#5214](https://github.com/matsim-org/matsim-libs/pull/5214)). Set `transit.writePtStats = true` to get the PT stats; with snapshots from Dec 23 to 29, set it to `false` on large scenarios.

### Railsim: kinematics, reservations and missing events

[#5272](https://github.com/matsim-org/matsim-libs/pull/5272) · [#5274](https://github.com/matsim-org/matsim-libs/pull/5274) · [#5275](https://github.com/matsim-org/matsim-libs/pull/5275) · [#5277](https://github.com/matsim-org/matsim-libs/pull/5277)

Four fixes from Dec 3, each with detailed regression tests.

- **[#5272](https://github.com/matsim-org/matsim-libs/pull/5272)** After a reversal, the reservations of the arrival tracks are released. Before, the approach track could stay blocked until the end of the day.
- **[#5274](https://github.com/matsim-org/matsim-libs/pull/5274)** A train's approved distance is clamped at zero. Negative values led to a target speed of NaN, and the train drove backwards.
- **[#5275](https://github.com/matsim-org/matsim-libs/pull/5275)** The link change of a decelerating train is timed by kinematics. Before, the head could jump to the next link up to several hundred metres too early.
- **[#5277](https://github.com/matsim-org/matsim-libs/pull/5277)** Each leg now ends with a `VehicleLeavesTrafficEvent` and a `PersonLeavesVehicleEvent`, in the same order as in the QSim. Viewers that remove vehicles only on this event kept finished trains at their last position.

> **What to do:** Railsim results and event files change (among other things, two more events per leg). Regenerate reference values and event analyses if needed.

### Accessibility: per person and with DRT service quality

[#4806](https://github.com/matsim-org/matsim-libs/pull/4806) · [#5351](https://github.com/matsim-org/matsim-libs/pull/5351) · [#5060](https://github.com/matsim-org/matsim-libs/pull/5060)

Three PRs; the new features are opt-in.

- **[#4806](https://github.com/matsim-org/matsim-libs/pull/4806)** With `personBased = true`, accessibility is computed per person instead of per measuring point (measuring points from the population) and written as one CSV row per person and time of day. The SimWrapper dashboards were adapted.
- **[#5351](https://github.com/matsim-org/matsim-libs/pull/5351)** Person-based accessibility uses each person's scoring parameters, for example an income-dependent marginal utility of money. New option `includeDailyMonetaryConstant` (default: off).
- **[#5060](https://github.com/matsim-org/matsim-libs/pull/5060)** New DRT parameter set `serviceQualityProbe`: at given times it measures wait time, direct and actual ride time, and detour factors between stop or link pairs, and writes `drt_service_quality_probes.csv.gz`. The values feed into DRT accessibility; with `writeDrtStopPairs`, the queried pairs are also written to `drt_stop_pairs_queried.csv`.

### Other changes

[#5338](https://github.com/matsim-org/matsim-libs/pull/5338) · [#5259](https://github.com/matsim-org/matsim-libs/pull/5259) · [#5334](https://github.com/matsim-org/matsim-libs/pull/5334) · [#5301](https://github.com/matsim-org/matsim-libs/pull/5301)

- **[#5338](https://github.com/matsim-org/matsim-libs/pull/5338)** ATAP (approximation of Nash equilibria, by VTI): stability and performance improvements and fixes in the emulation (time of the last link; `qsim.endTime = 0` counts as unlimited). New: optional logging of the emulation gap (`emulationGap.csv`). The thread count now follows `global.numberOfThreads`.
- **[#5259](https://github.com/matsim-org/matsim-libs/pull/5259)** vsp: the VTTS analysis (added in November, [#5250](https://github.com/matsim-org/matsim-libs/pull/5250)) takes the marginal utilities of money and travel time from the run's scoring function instead of the scoring parameters, and computes the marginal utility of starting early (MUSE) by replaying the whole day. Values can change, above all with custom scoring functions. `VttsParameters.marginalUtilityOfTraveling(…)` takes the plan and the trip as additional arguments.
- **[#5334](https://github.com/matsim-org/matsim-libs/pull/5334)** common: parameter sets can occur several times (`addMultiDefinition`). This is the basis for the named EV tariffs.
- **[#5301](https://github.com/matsim-org/matsim-libs/pull/5301)** sumo: the option `--keep-cyclable-minor-ways` (off by default) also converts footway, pedestrian and track edges, which are otherwise skipped as unknown types. `SumoNetworkHandler.read(…)` and its `Edge` class are public.

> **What to do:** Adapt own implementations of `VttsParameters` to the new signature ([#5259](https://github.com/matsim-org/matsim-libs/pull/5259)).

## Dependencies: major updates

- `io.github.classgraph:classgraph` 4.8.198 → 6.0.3 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342))
- `org.ojalgo:ojalgo` 57.6.1 → 58.0.0 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342))
- `org.apache.poi:poi-ooxml` 5.5.1 → 6.0.1 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342))
- `actions/cache` 4 → 6 ([#5313](https://github.com/matsim-org/matsim-libs/pull/5313))

Relevant if your own projects use these libraries directly or pin their versions. The major update of `classgraph` listed for [#5342](https://github.com/matsim-org/matsim-libs/pull/5342) was not applied: that PR keeps it on 4.8.198, because tablesaw calls the 4.x API, and excludes versions from 5.0 from automatic updates; [#5348](https://github.com/matsim-org/matsim-libs/pull/5348) then raised it to 4.8.201. ojAlgo entered the EV contrib with [#5341](https://github.com/matsim-org/matsim-libs/pull/5341) and reached 58.2.0 after four updates.

## Open pull requests with activity

- [#5395](https://github.com/matsim-org/matsim-libs/pull/5395) feat(sbb-extensions): optional range tree routing for pt skims (nkuehnel, Dec 31)
- [#4437](https://github.com/matsim-org/matsim-libs/pull/4437) feat: fill in the reason field for the abort event when caused by mobsim endtime (kainagel, Dec 31)
- [#4682](https://github.com/matsim-org/matsim-libs/pull/4682) fix(analysis): write coord of activity with facilities in PersonWriter (marecabo, Dec 31)
- [#5396](https://github.com/matsim-org/matsim-libs/pull/5396) refactor(core): move TimeDiscretizer from common to core (nkuehnel, Dec 31)
- [#5399](https://github.com/matsim-org/matsim-libs/pull/5399) perf(core): nce performance (nkuehnel, Dec 31)
- [#5405](https://github.com/matsim-org/matsim-libs/pull/5405) perf(raptor): range tree keeps labels of earlier runs on ties (nkuehnel, Dec 31)
- [#5400](https://github.com/matsim-org/matsim-libs/pull/5400) feat(road pricing): new file format `roadpricing_v2` and `TollCosts` API (mrieser, Dec 29)
- [#5394](https://github.com/matsim-org/matsim-libs/pull/5394) fix(noise): don't count parked time as travel time (JRusak, Dec 27)
- [#5393](https://github.com/matsim-org/matsim-libs/pull/5393) fix(core): set config and iteration number on modules from installOverridingQSimModule (dodoshell, Dec 26)
- [#5391](https://github.com/matsim-org/matsim-libs/pull/5391) fix(application): handle pollutants without emissions in AirPollutionAnalysis (tnoud, Dec 25)
- [#5390](https://github.com/matsim-org/matsim-libs/pull/5390) fix(emissions): EmissionsOnLinkEventHandler must not change cold emission events (tnoud, Dec 25)
- [#5316](https://github.com/matsim-org/matsim-libs/pull/5316) docs: add prerequisites and project structure to README (Hardik0810, Dec 23)
- [#5363](https://github.com/matsim-org/matsim-libs/pull/5363) perf(qsim): find the next seep vehicle without copying the vehicle queue (vizsim, Dec 16)
- [#5130](https://github.com/matsim-org/matsim-libs/pull/5130) feat(SimWrapper): Select link analysis (Brendan-Lawton, Dec 15)
- [#5325](https://github.com/matsim-org/matsim-libs/pull/5325) build[Accessibility]: accessibilityBerlinAutofrei accessibility contrib changes (Brendan-Lawton, Dec 14)
- [#4683](https://github.com/matsim-org/matsim-libs/pull/4683) fix(analysis): write coord of activity with facilities in ActivityWriter (marecabo, Dec 1)
