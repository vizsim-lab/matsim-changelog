# matsim-libs change digest: December 2026 (preliminary)

> **Preliminary.** Month in progress: covers merges up to Dec 15, 2026, 13:37 CET. The final report follows after the month ends.

`main` up to `dc8fc22` · generated Dec 15, 2026

**35** merged PRs · **11** contributors · **+25,658 / −3,565** lines · **5** breaking changes (1 flagged)

## Highlights

- **Breaking changes:** five PRs break compatibility, but only [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) is flagged. Not flagged: the freight clean-up [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) and the EV PRs [#5336](https://github.com/matsim-org/matsim-libs/pull/5336), [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) and [#5339](https://github.com/matsim-org/matsim-libs/pull/5339).
- **EV:** a large feature package in 12 PRs: bidirectional charging (V2G), tariffs and billing, smart charging with energy forecasts.
- **DRT:** `waitTime` is redefined, and `drt_legs.csv` gains the column `waitTimeAtStop` ([#5323](https://github.com/matsim-org/matsim-libs/pull/5323)). Stop candidates now appear in the `DrtRequestSubmittedEvent` ([#5319](https://github.com/matsim-org/matsim-libs/pull/5319)).
- **Core:** the QSim refills the inflow capacity of `kinematicWaves` links correctly, which slightly changes every kinematicWaves run ([#5310](https://github.com/matsim-org/matsim-libs/pull/5310)). Transit schedules can describe on-demand stops and departure windows, backwards compatible ([#5331](https://github.com/matsim-org/matsim-libs/pull/5331)).
- **Railsim:** four fixes to train kinematics and reservations. Trains now emit leave events, which matters for viewers and event analyses ([#5277](https://github.com/matsim-org/matsim-libs/pull/5277)).
- **Accessibility:** person-based accessibility with individual scoring parameters ([#4806](https://github.com/matsim-org/matsim-libs/pull/4806), [#5351](https://github.com/matsim-org/matsim-libs/pull/5351)) and DRT service quality as a new output ([#5060](https://github.com/matsim-org/matsim-libs/pull/5060)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#5267](https://github.com/matsim-org/matsim-libs/pull/5267) | core | count trips in progress in WithinDayTravelTime | Fix | Medium | – | Results | +285 / −12 | Dec 3 |
| [#5327](https://github.com/matsim-org/matsim-libs/pull/5327) | core | add a longer comment | Comment | Low | – | – | +22 / −2 | Dec 7 |
| [#5328](https://github.com/matsim-org/matsim-libs/pull/5328) | core | score stuck agents as the QSim does, deliver the last time step's messages | Fix | Medium | – | Results | +296 / −47 | Dec 9 |
| [#5331](https://github.com/matsim-org/matsim-libs/pull/5331) | core | add onDemand and latestDepartureOffset to transit route stop | Feature | Medium | – | Input, API | +342 / −2 | Dec 10 |
| [#5310](https://github.com/matsim-org/matsim-libs/pull/5310) | core | refill and scale the inflow capacity of kinematicWaves (#5239) | Fix | High | – | Results | +406 / −34 | Dec 15 |
| [#4806](https://github.com/matsim-org/matsim-libs/pull/4806) | accessibility | Person-based accessibility | Feature | Medium | – | Config, Output | +970 / −86 | Dec 14 |
| [#5351](https://github.com/matsim-org/matsim-libs/pull/5351) | accessibility | use each person's scoring parameters in person-based accessibility | Feature | Low | – | Config, Results | +580 / −63 | Dec 15 |
| [#5338](https://github.com/matsim-org/matsim-libs/pull/5338) | atap | stability and performance improvements | Feature | Medium | – | Results, Output | +3,463 / −410 | Dec 13 |
| [#5334](https://github.com/matsim-org/matsim-libs/pull/5334) | common | support repeated configurable parameter sets | Feature | Low | – | API | +173 / −10 | Dec 11 |
| [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) | drt | wait time counts from the earliest departure, report the wait at the stop separately | Fix | High | **Yes** (flagged) | Output, Results | +35 / −15 | Dec 2 |
| [#5324](https://github.com/matsim-org/matsim-libs/pull/5324) | drt | slot round robin and variant refinement for repeated selective insertion | Feature | Low | – | Config | +463 / −17 | Dec 2 |
| [#5319](https://github.com/matsim-org/matsim-libs/pull/5319) | drt | report stop candidates in the DrtRequest submitted event | Feature | Medium | Possible | API, Events | +465 / −161 | Dec 3 |
| [#5060](https://github.com/matsim-org/matsim-libs/pull/5060) | drt | DRT Level of Service Output + Integration into DRT Accessibility | Feature | Medium | – | Config, Output | +1,502 / −57 | Dec 14 |
| [#5322](https://github.com/matsim-org/matsim-libs/pull/5322) | drt-extensions | do not move a shift break that holds requests | Fix | Low | – | Results | +52 / −0 | Dec 1 |
| [#5345](https://github.com/matsim-org/matsim-libs/pull/5345) | drt-extensions | add price-aware smart charging example | Feature | Low | – | – | +256 / −0 | Dec 14 |
| [#5335](https://github.com/matsim-org/matsim-libs/pull/5335) | ev | add time sequence utility | Feature | Low | – | – | +889 / −0 | Dec 12 |
| [#5336](https://github.com/matsim-org/matsim-libs/pull/5336) | ev | support variable and bidirectional charging power | Feature | High | **Yes** (not flagged) | API, Events, Input | +1,194 / −110 | Dec 12 |
| [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) | ev | add charging session contexts and provider hooks | Refactoring | Medium | **Yes** (not flagged) | API | +1,321 / −352 | Dec 12 |
| [#5339](https://github.com/matsim-org/matsim-libs/pull/5339) | ev | integrate charging tariffs and billing | Feature | High | **Yes** (not flagged) | Config, API, Events, Output | +3,071 / −1,355 | Dec 13 |
| [#5340](https://github.com/matsim-org/matsim-libs/pull/5340) | ev | add myopic smart charging and scheduled power policies | Feature | Medium | – | Config | +1,573 / −17 | Dec 13 |
| [#5341](https://github.com/matsim-org/matsim-libs/pull/5341) | ev | add daily smart charging and energy forecasts | Feature | Medium | – | Config, Build | +2,082 / −87 | Dec 13 |
| [#5343](https://github.com/matsim-org/matsim-libs/pull/5343) | ev | add managed V2G operators and tariffs | Feature | Medium | – | Config | +3,558 / −55 | Dec 14 |
| [#5349](https://github.com/matsim-org/matsim-libs/pull/5349) | ev | account for delayed V2G energy events in DSim | Fix | Low | – | Results | +111 / −10 | Dec 14 |
| [#5346](https://github.com/matsim-org/matsim-libs/pull/5346) | ev | complete reservation regressions and reduce stress retries | Tests | Low | – | – | +51 / −1 | Dec 14 |
| [#5350](https://github.com/matsim-org/matsim-libs/pull/5350) | ev | tariff analysis for smart and v2g charging | Feature | Low | – | Output | +790 / −7 | Dec 14 |
| [#5354](https://github.com/matsim-org/matsim-libs/pull/5354) | ev | fix sevc:tarrifs attribute and strategic charging tariff typos | Fix | Low | – | Input | +19 / −22 | Dec 15 |
| [#5355](https://github.com/matsim-org/matsim-libs/pull/5355) | ev | break Guice circular dependency when loading XML chargers with StrategicChargingModule | Fix | Low | – | – | +81 / −16 | Dec 15 |
| [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) | freight | Cleanup carriers | Refactoring | High | **Yes** (not flagged) | API, Input, Output | +359 / −497 | Dec 15 |
| [#5272](https://github.com/matsim-org/matsim-libs/pull/5272) | railsim | release arrival reservations at a reversal and never reverse onto unheld track | Fix | Medium | – | Results | +691 / −62 | Dec 3 |
| [#5274](https://github.com/matsim-org/matsim-libs/pull/5274) | railsim | clamp the approved distance of a train to zero | Fix | Medium | – | Results | +112 / −1 | Dec 3 |
| [#5275](https://github.com/matsim-org/matsim-libs/pull/5275) | railsim | time the link change of a decelerating train by kinematics | Fix | Medium | – | Results, Events | +195 / −2 | Dec 3 |
| [#5277](https://github.com/matsim-org/matsim-libs/pull/5277) | railsim | emit vehicle and person leave events at the end of a leg | Fix | Medium | – | Events | +175 / −1 | Dec 3 |
| [#5342](https://github.com/matsim-org/matsim-libs/pull/5342) | Build & CI | bump the bag-of-cats group across 1 directory with 45 updates | Build | Low | – | Build | +67 / −45 | Dec 14 |
| [#5348](https://github.com/matsim-org/matsim-libs/pull/5348) | Build & CI | bump the bag-of-cats group with 3 updates | Build | Low | – | Build | +3 / −3 | Dec 15 |
| [#5313](https://github.com/matsim-org/matsim-libs/pull/5313) | Build & CI | bump the github-actions group across 1 directory with 2 updates | Build | Low | – | Build | +6 / −6 | Dec 15 |

## Notable changes

### EV contrib: bidirectional charging, tariffs and smart charging

[#5336](https://github.com/matsim-org/matsim-libs/pull/5336) ⚠ · [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) ⚠ · [#5339](https://github.com/matsim-org/matsim-libs/pull/5339) ⚠ · [#5340](https://github.com/matsim-org/matsim-libs/pull/5340) · [#5341](https://github.com/matsim-org/matsim-libs/pull/5341) · [#5343](https://github.com/matsim-org/matsim-libs/pull/5343) · [#5350](https://github.com/matsim-org/matsim-libs/pull/5350) · [#5335](https://github.com/matsim-org/matsim-libs/pull/5335) · [#5349](https://github.com/matsim-org/matsim-libs/pull/5349) · [#5346](https://github.com/matsim-org/matsim-libs/pull/5346) · [#5354](https://github.com/matsim-org/matsim-libs/pull/5354) · [#5355](https://github.com/matsim-org/matsim-libs/pull/5355) · [#5345](https://github.com/matsim-org/matsim-libs/pull/5345)

From Dec 12 to 15, a series of PRs extended the EV contrib. The basis is variable and bidirectional charging power: vehicles can feed energy back, limited by the new attributes `feedingPlugPower_W` (per charging point) and `maximumFeedingPower_W` (per vehicle). On top of that come charging session contexts, a tariff and billing system for strategic EV charging (SEVC), smart charging with energy forecasts, and managed V2G operators. Three of the PRs break existing configs or extensions without being flagged.

- **[#5336](https://github.com/matsim-org/matsim-libs/pull/5336)** Variable and bidirectional charging power. `EnergyChargedEvent.energy` can now be negative (energy fed back). The `ChargingStrategy` interface has new signatures, e.g. `isChargingCompleted(now)`.
- **[#5337](https://github.com/matsim-org/matsim-libs/pull/5337)** Charging session contexts and provider hooks. `ChargingSlot` is now an interface instead of a record, and `WithinDayChargingStrategy` is gone.
- **[#5339](https://github.com/matsim-org/matsim-libs/pull/5339)** Tariffs and billing: the previous SEVC cost models (parameter sets for default, attribute-based and tariff-based costs, plus `setChargingCosts(…)` and related methods in `StrategicChargingUtils`) are replaced by tariffs: uniform for all, via tariff data per charger, or as named tariffs in the config that chargers reference via the attribute `sevc:tariffs`. New: `ChargingTariffEvent` and the attribute `power` in `EnergyChargedEvent`.
- **[#5340](https://github.com/matsim-org/matsim-libs/pull/5340)** Smart charging per person: `myopic` (cheapest intervals within the charging session), `minmax` and `replay`.
- **[#5341](https://github.com/matsim-org/matsim-libs/pull/5341)** Strategy `daily`: optimises energy purchase across all planned charging opportunities of the day, using a consumption forecast. New dependency: ojAlgo.
- **[#5343](https://github.com/matsim-org/matsim-libs/pull/5343)** Managed V2G operators with their own tariffs and shared feed-in limits.
- **[#5350](https://github.com/matsim-org/matsim-libs/pull/5350)** Tariff and V2G analyses as CSV, e.g. `sevc_charging_tariffs.csv`; time resolution via `analysisInterval` (default 900 s).
- Smaller pieces: a time series utility ([#5335](https://github.com/matsim-org/matsim-libs/pull/5335)), delayed V2G energy events in DSim ([#5349](https://github.com/matsim-org/matsim-libs/pull/5349)), tests ([#5346](https://github.com/matsim-org/matsim-libs/pull/5346)), an eDRT example with price-aware charging ([#5345](https://github.com/matsim-org/matsim-libs/pull/5345)), typo fixes ([#5354](https://github.com/matsim-org/matsim-libs/pull/5354): the charger attribute is `sevc:tariffs` again instead of `sevc:tarrifs`) and a Guice circular dependency when loading chargers from XML with `StrategicChargingModule` ([#5355](https://github.com/matsim-org/matsim-libs/pull/5355)).

> **What to do:** Migrate SEVC configs from the old cost parameter sets to tariffs. Adapt custom `ChargingStrategy` implementations and code that creates `ChargingSlot`s. Prepare analyses of `EnergyChargedEvent` for negative energy values.

### DRT: wait time redefined, stop candidates in the event

[#5323](https://github.com/matsim-org/matsim-libs/pull/5323) ⚠ · [#5319](https://github.com/matsim-org/matsim-libs/pull/5319) · [#5324](https://github.com/matsim-org/matsim-libs/pull/5324) · [#5322](https://github.com/matsim-org/matsim-libs/pull/5322)

This is the only change in the period that is explicitly flagged as breaking. It mainly affects analyses of prebooking scenarios.

- **[#5323](https://github.com/matsim-org/matsim-libs/pull/5323)** The `waitTime` of a DRT leg now counts from the earliest possible departure, whichever pickup stop is chosen; the lead time of a prebooking no longer counts as waiting. The actual wait at the stop is in the new last column `waitTimeAtStop` of `drt_legs.csv`. In prebooking runs, `totalTravelTime_mean`, the travel time plots and the wait estimate of `OnlineSimulationBasedDrtEstimator` change as well.
- **[#5319](https://github.com/matsim-org/matsim-libs/pull/5319)** `DrtRequestSubmittedEvent` reports the stop candidates of a request (attribute `stopCandidates`, JSON with coordinates, walk time and walk distance). Types were renamed for this (`DrtStopCandidate(s)` → `RequestStopCandidate(s)`), and prebooking requires a `DrtRequestCreator`.
- **[#5324](https://github.com/matsim-org/matsim-libs/pull/5324)** New options `slotRoundRobin` and `refineVariants` for `RepeatedSelectiveInsertionSearch`, off by default.
- **[#5322](https://github.com/matsim-org/matsim-libs/pull/5322)** drt-extensions: shift breaks that already hold requests are no longer moved. Before, schedules could end up with a pickup without its dropoff, or vice versa.

> **What to do:** Check parsers and analyses of `drt_legs.csv` for the additional column. Do not compare wait times of prebooking runs directly with older runs.

### Freight: clean-up with unflagged breaking changes

[#5330](https://github.com/matsim-org/matsim-libs/pull/5330) ⚠

[#5330](https://github.com/matsim-org/matsim-libs/pull/5330) is titled as a refactoring, but it changes the API as well as input and output formats.

- **API:** methods in `CarrierShipment` and `CarrierService` that were deprecated since late 2024 or early 2025 are removed (e.g. `getSize()`, `getFrom()`, `setPickupTimeWindow(…)`). `getServiceStaringTimeWindow()` is now `getServiceStartingTimeWindow()`.
- **Carrier and LSP XML:** the time window attributes are now `latestStart` (instead of `latestEnd`) as well as `earliestStartPickup`/`latestStartPickup` and `earliestStartDelivery`/`latestStartDelivery` (instead of `startPickup`/`endPickup` etc.). Old names are still accepted when reading; only the new ones are written.
- **small-scale-traffic-generation:** the CSV columns `firstJobElementStartTime`/`…EndTime` (and `secondJobElement…`) are now `…EarliestStartTime`/`…LatestStartTime`. The old names are no longer accepted.

> **What to do:** Recompile your code against the new API. Switch scripts that read `output_carriers.xml.gz` or LSP outputs to the new attribute names. Rename the columns of demand CSV files.

### Core: kinematicWaves, transit schedule, within-day travel times, DSim scoring

[#5310](https://github.com/matsim-org/matsim-libs/pull/5310) · [#5331](https://github.com/matsim-org/matsim-libs/pull/5331) · [#5267](https://github.com/matsim-org/matsim-libs/pull/5267) · [#5328](https://github.com/matsim-org/matsim-libs/pull/5328) · [#5327](https://github.com/matsim-org/matsim-libs/pull/5327)

No breaking changes in core, but three changes that can shift results.

- **[#5310](https://github.com/matsim-org/matsim-libs/pull/5310)** With `kinematicWaves`, the QSim refilled a link's inflow capacity only while the link was active. A vehicle with a high PCU, e.g. a truck on a short link, could leave the inflow capacity negative and block the link until the stuck time. Missed refills are now caught up, and the inflow capacity starts full, as in DSim. This slightly changes every kinematicWaves run.
- **[#5331](https://github.com/matsim-org/matsim-libs/pull/5331)** `TransitRouteStop` has the optional attributes `onDemand` (on-demand stop, e.g. from GTFS `pickup_type`/`drop_off_type` 2 and 3) and `latestDepartureOffset` (latest possible departure, i.e. a departure window). `transitSchedule_v2.dtd` is extended accordingly. The attributes are only written when set, and the new interface methods are default methods. The simulation does not use them yet. Also fixed: the copy builder lost `allowBoarding`/`allowAlighting`.
- **[#5267](https://github.com/matsim-org/matsim-libs/pull/5267)** `WithinDayTravelTime` treats vehicles still on a link as a lower bound of its travel time. Before, a blocked link fell back to free speed after the observation window, so within-day rerouting and the DVRP online travel time estimate (DRT, taxi) sent vehicles straight into the jam.
- **[#5328](https://github.com/matsim-org/matsim-libs/pull/5328)** Distributed simulation (code in core): stuck agents are scored as in the QSim, messages of the last time step are still delivered, and stuck events of passengers carry their own mode. Scores of DSim runs change.
- **[#5327](https://github.com/matsim-org/matsim-libs/pull/5327)** Only a comment and formatting in `QueueWithBuffer` (flow capacity easing for vehicles with a small PCU), no logic change. The title does not follow the Conventional Commits format.

> **What to do:** Expect slightly different results in kinematicWaves runs, and different travel times and routes in within-day or DVRP scenarios with congestion.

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

[#5338](https://github.com/matsim-org/matsim-libs/pull/5338) · [#5334](https://github.com/matsim-org/matsim-libs/pull/5334)

- **[#5338](https://github.com/matsim-org/matsim-libs/pull/5338)** ATAP (approximation of Nash equilibria, by VTI): stability and performance improvements and fixes in the emulation (time of the last link; `qsim.endTime = 0` counts as unlimited). New: optional logging of the emulation gap (`emulationGap.csv`). The thread count now follows `global.numberOfThreads`.
- **[#5334](https://github.com/matsim-org/matsim-libs/pull/5334)** common: parameter sets can occur several times (`addMultiDefinition`). This is the basis for the named EV tariffs.

## Dependencies: major updates

- `io.github.classgraph:classgraph` 4.8.198 → 6.0.3 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342))
- `org.ojalgo:ojalgo` 57.6.1 → 58.0.0 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342))
- `org.apache.poi:poi-ooxml` 5.5.1 → 6.0.1 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342))
- `actions/cache` 4 → 6 ([#5313](https://github.com/matsim-org/matsim-libs/pull/5313))

Relevant if your own projects use these libraries directly or pin their versions. ojAlgo entered the EV contrib with [#5341](https://github.com/matsim-org/matsim-libs/pull/5341) and was raised to 58.0.0 one day later.

## Open pull requests with activity

- [#5306](https://github.com/matsim-org/matsim-libs/pull/5306) feat(raptor): route on timetable versions with times per departure and stop (paulheinr, Dec 15)
- [#5325](https://github.com/matsim-org/matsim-libs/pull/5325) build[Accessibility]: accessibilityBerlinAutofrei accessibility contrib changes (Brendan-Lawton, Dec 14)
- [#5344](https://github.com/matsim-org/matsim-libs/pull/5344) feat(analysis): write PT counterparts of the DRT customer and vehicle stats (mfrawley-moia, Dec 14)
- [#5332](https://github.com/matsim-org/matsim-libs/pull/5332) ci: deploy DTDs on push to main (nkuehnel, Dec 13)
- [#5130](https://github.com/matsim-org/matsim-libs/pull/5130) feat(SimWrapper): Select link analysis (Brendan-Lawton, Dec 11)
- [#4265](https://github.com/matsim-org/matsim-libs/pull/4265) feat: scenario comparison dashboard (Brendan-Lawton, Dec 11)
- [#5329](https://github.com/matsim-org/matsim-libs/pull/5329) fix(QSim): stop QNodeImpl loops when no in-link is left (MikeEgorshev, Dec 9)
- [#5259](https://github.com/matsim-org/matsim-libs/pull/5259) fix(vtts): ask the run's scoring function for MUSE, money and travel (michaz, Dec 7)
- [#4683](https://github.com/matsim-org/matsim-libs/pull/4683) fix(analysis): write coord of activity with facilities in ActivityWriter (marecabo, Dec 1)
