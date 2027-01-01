# matsim-libs change digest: Q4 2026 (October – December 2026)

`main` up to `50a5ecb` · generated Jan 1, 2027

**143** merged PRs · **24** contributors · **+69,056 / −11,686** lines · **9** breaking changes (1 flagged), **8** possibly breaking

| Month | PRs | Contributors | Lines +/− | Breaking (flagged) | Possible | Monthly report |
|---|---:|---:|---:|---:|---:|---|
| October | 24 | 9 | +10,932 / −1,598 | 1 (0) | 1 | [PDF](../2026-10/matsim-libs-digest-2026-10.pdf) · [Markdown](../2026-10/matsim-libs-digest-2026-10.md) |
| November | 46 | 15 | +16,908 / −4,959 | 2 (0) | 3 | [PDF](../2026-11/matsim-libs-digest-2026-11.pdf) · [Markdown](../2026-11/matsim-libs-digest-2026-11.md) |
| December | 73 | 18 | +41,216 / −5,129 | 6 (1) | 4 | [PDF](../2026-12/matsim-libs-digest-2026-12.pdf) · [Markdown](../2026-12/matsim-libs-digest-2026-12.md) |

## Highlights of the quarter

- **Breaking changes:** nine, only [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) flagged, all in contribs: EV charging ([#5336](https://github.com/matsim-org/matsim-libs/pull/5336), [#5337](https://github.com/matsim-org/matsim-libs/pull/5337), [#5339](https://github.com/matsim-org/matsim-libs/pull/5339)), freight carriers and logistics ([#5330](https://github.com/matsim-org/matsim-libs/pull/5330), [#5364](https://github.com/matsim-org/matsim-libs/pull/5364), [#5297](https://github.com/matsim-org/matsim-libs/pull/5297)), DRT ([#5323](https://github.com/matsim-org/matsim-libs/pull/5323), [#5253](https://github.com/matsim-org/matsim-libs/pull/5253)) and drt-extensions ([#5170](https://github.com/matsim-org/matsim-libs/pull/5170)). Eight more are possibly breaking, in core the signature of `TypicalDurationCalculator`, an interface added in July ([#5220](https://github.com/matsim-org/matsim-libs/pull/5220)), a stricter DSim config check ([#5249](https://github.com/matsim-org/matsim-libs/pull/5249)) and the rejection of inconsistent chained departures ([#5214](https://github.com/matsim-org/matsim-libs/pull/5214)).
- **Changed results:** SpeedyALT, the default router, returns the least-cost path with turn restrictions and can pick other, equally good routes ([#5402](https://github.com/matsim-org/matsim-libs/pull/5402)); `kinematicWaves` links refill their inflow capacity correctly ([#5310](https://github.com/matsim-org/matsim-libs/pull/5310)); within-day travel times count vehicles still on a link ([#5267](https://github.com/matsim-org/matsim-libs/pull/5267)). In DRT, slack and prebooking fixes change dispatching ([#5231](https://github.com/matsim-org/matsim-libs/pull/5231), [#5255](https://github.com/matsim-org/matsim-libs/pull/5255), [#5256](https://github.com/matsim-org/matsim-libs/pull/5256), [#5268](https://github.com/matsim-org/matsim-libs/pull/5268)), and `MultiModalDrtLegEstimator` subtracts the fare in informed mode choice ([#5225](https://github.com/matsim-org/matsim-libs/pull/5225)).
- **EV:** a large feature package in December: variable and bidirectional charging (V2G), tariffs and billing, smart charging with energy forecasts, charger waiting-time estimates and charging sessions that continue into the next iteration ([#5336](https://github.com/matsim-org/matsim-libs/pull/5336), [#5339](https://github.com/matsim-org/matsim-libs/pull/5339), [#5340](https://github.com/matsim-org/matsim-libs/pull/5340), [#5341](https://github.com/matsim-org/matsim-libs/pull/5341), [#5343](https://github.com/matsim-org/matsim-libs/pull/5343), [#5382](https://github.com/matsim-org/matsim-libs/pull/5382), [#5383](https://github.com/matsim-org/matsim-libs/pull/5383)).
- **DRT:** the busiest area: stop candidates for prebooked requests ([#5264](https://github.com/matsim-org/matsim-libs/pull/5264), [#5319](https://github.com/matsim-org/matsim-libs/pull/5319)), a minimum trip distance ([#5247](https://github.com/matsim-org/matsim-libs/pull/5247)), pickup and dropoff restrictions that can be combined ([#5261](https://github.com/matsim-org/matsim-libs/pull/5261), [#5359](https://github.com/matsim-org/matsim-libs/pull/5359)), constraint sets by zone ([#5370](https://github.com/matsim-org/matsim-libs/pull/5370)), remote operators for autonomous fleets ([#5170](https://github.com/matsim-org/matsim-libs/pull/5170)) and a new definition of `waitTime` ([#5323](https://github.com/matsim-org/matsim-libs/pull/5323)).
- **Core and public transit:** typical activity durations can come from activity or person attributes ([#5220](https://github.com/matsim-org/matsim-libs/pull/5220)); transit schedules can describe on-demand stops and departure windows ([#5331](https://github.com/matsim-org/matsim-libs/pull/5331)); SwissRailRaptor can route on timetables with delays ([#5306](https://github.com/matsim-org/matsim-libs/pull/5306)); optional PT stats mirror the DRT stats ([#5344](https://github.com/matsim-org/matsim-libs/pull/5344)).
- **Distributed simulation (DSim):** runs are reproducible ([#5217](https://github.com/matsim-org/matsim-libs/pull/5217)), stay-at-home agents and stuck agents are scored as in the QSim ([#5206](https://github.com/matsim-org/matsim-libs/pull/5206), [#5328](https://github.com/matsim-org/matsim-libs/pull/5328)), and stuck vehicles are handled like in the QSim ([#5248](https://github.com/matsim-org/matsim-libs/pull/5248)).
- **Freight, railsim and analysis:** jsprit plans each carrier vehicle on the network of its mode ([#5364](https://github.com/matsim-org/matsim-libs/pull/5364)); railsim fixes to train kinematics and reservations ([#5272](https://github.com/matsim-org/matsim-libs/pull/5272), [#5275](https://github.com/matsim-org/matsim-libs/pull/5275), [#5277](https://github.com/matsim-org/matsim-libs/pull/5277)); an impact analysis joins the default SimWrapper dashboards ([#5245](https://github.com/matsim-org/matsim-libs/pull/5245)), and accessibility can be computed per person ([#4806](https://github.com/matsim-org/matsim-libs/pull/4806)).

## Breaking changes

| PR | Month | Area | Breaking | What changes | Affects |
|---|---|---|---|---|---|
| [#5170](https://github.com/matsim-org/matsim-libs/pull/5170) | Oct | drt-extensions | **Yes** (not flagged) | drt-extensions: `ShiftDrtTaskFactory` was replaced by `DrtOperationsTaskFactory` for the remote operator extension. | API, Config, Events, Output |
| [#5253](https://github.com/matsim-org/matsim-libs/pull/5253) | Nov | drt | **Yes** (not flagged) | The deprecated `PromisedPickupTimeWindowDrtOfferAcceptor` was removed. | API |
| [#5297](https://github.com/matsim-org/matsim-libs/pull/5297) | Nov | freight | **Yes** (not flagged) | Logistics API reworked: "solution" names became LogisticChain names, `ForwardLogisticChainSchedulerImpl` was removed, many signatures changed. | API, Results |
| [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) | Dec | drt | **Yes** (flagged) | DRT `waitTime` counts from the earliest possible departure; the wait at the stop is in the new column `waitTimeAtStop` of `drt_legs.csv`. | Output, Results |
| [#5336](https://github.com/matsim-org/matsim-libs/pull/5336) | Dec | ev | **Yes** (not flagged) | Variable and bidirectional charging: `EnergyChargedEvent.energy` can be negative, and `ChargingStrategy` has new signatures. | API, Events, Input |
| [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) | Dec | ev | **Yes** (not flagged) | `ChargingSlot` is an interface instead of a record, and `WithinDayChargingStrategy` was removed. | API |
| [#5339](https://github.com/matsim-org/matsim-libs/pull/5339) | Dec | ev | **Yes** (not flagged) | Charging tariffs replace the SEVC cost models, including their config parameter sets and methods in `StrategicChargingUtils`. | Config, API, Events, Output |
| [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) | Dec | freight | **Yes** (not flagged) | Deprecated carrier API removed; time-window attributes in carrier and LSP XML and columns of demand CSVs renamed. | API, Input, Output |
| [#5364](https://github.com/matsim-org/matsim-libs/pull/5364) | Dec | freight | **Yes** (not flagged) | Freight: every carrier vehicle type needs a network mode for jsprit; `addRoadPricingForVRPToEnsureSolutionsBasedOnNetworkModes(…)` was removed, `checkBeforePlanning(…)` takes the network. | API, Input, Results |
| [#5220](https://github.com/matsim-org/matsim-libs/pull/5220) | Oct | core | Possible | `TypicalDurationCalculator.getTypicalDuration(Activity)` became `getTypicalDuration(Person, Activity, int)`; configs need no change. | API, Config |
| [#5249](https://github.com/matsim-org/matsim-libs/pull/5249) | Nov | core | Possible | DSim rejects configs whose storage capacity factor differs from the flow capacity factor. | Config |
| [#5250](https://github.com/matsim-org/matsim-libs/pull/5250) | Nov | vsp | Possible | Analysis classes such as `AgentWiseComparisonKN` moved to `org.matsim.application.analysis.population.kn`. | Output, API |
| [#5245](https://github.com/matsim-org/matsim-libs/pull/5245) | Nov | application | Possible | The impact analysis joins the default dashboards; the constructor of `ImpactAnalysisDashboard` changed. | Output, Config, API |
| [#5319](https://github.com/matsim-org/matsim-libs/pull/5319) | Dec | drt | Possible | `DrtStopCandidate(s)` became `RequestStopCandidate(s)`; prebooking requires a `DrtRequestCreator`. | API, Events |
| [#5359](https://github.com/matsim-org/matsim-libs/pull/5359) | Dec | drt | Possible | DRT pickup/dropoff restrictions (added in November): `requiredInArea` has no default anymore, and `DrtPickupDropoffRestriction` became an interface. | Config, API |
| [#5259](https://github.com/matsim-org/matsim-libs/pull/5259) | Dec | vsp | Possible | VTTS analysis (added in November): `VttsParameters.marginalUtilityOfTraveling(…)` has new parameters; values come from the run's scoring function. | Output, API |
| [#5214](https://github.com/matsim-org/matsim-libs/pull/5214) | Dec | core | Possible | SwissRailRaptor rejects transit schedules with chained departures that leave before the previous departure arrives. | Input |

## Further notable changes

| PR | Month | Area | Impact | What changes |
|---|---|---|---|---|
| [#5231](https://github.com/matsim-org/matsim-libs/pull/5231) | Oct | drt | Medium | Adaptive DRT prebooking submits its bookings; before, it never did. |
| [#5241](https://github.com/matsim-org/matsim-libs/pull/5241) | Nov | core | Medium | `NetworkCleaner` with turn restrictions no longer adds `car` to links that did not allow it. |
| [#5242](https://github.com/matsim-org/matsim-libs/pull/5242) | Nov | Build & CI | Medium | Guice is used without its bundled ASM, which fixes errors with newer class file formats. |
| [#5255](https://github.com/matsim-org/matsim-libs/pull/5255) | Nov | drt | Medium | DRT slack computation no longer rejects feasible insertions with ride-duration limits or late vehicles. |
| [#5267](https://github.com/matsim-org/matsim-libs/pull/5267) | Dec | core | Medium | `WithinDayTravelTime` counts vehicles still on a link, so blocked links no longer look free-flowing. |
| [#4806](https://github.com/matsim-org/matsim-libs/pull/4806) | Dec | accessibility | Medium | Accessibility can be computed per person instead of per measuring point. |
| [#5310](https://github.com/matsim-org/matsim-libs/pull/5310) | Dec | core | Medium | With `kinematicWaves`, the QSim refills and scales the inflow capacity correctly; every kinematicWaves run changes slightly. |
| [#5225](https://github.com/matsim-org/matsim-libs/pull/5225) | Dec | drt-extensions | Medium | Informed mode choice with `MultiModalDrtLegEstimator` subtracts the DRT fare; before, higher fares made DRT more attractive. |
| [#5344](https://github.com/matsim-org/matsim-libs/pull/5344) | Dec | core | Medium | Optional PT stats (`pt_customer_stats.csv`, `pt_vehicle_stats.csv`) as counterparts of the DRT stats; off by default since [#5404](https://github.com/matsim-org/matsim-libs/pull/5404). |
| [#5402](https://github.com/matsim-org/matsim-libs/pull/5402) | Dec | core | Medium | SpeedyALT is faster and returns the least-cost path with turn restrictions; where routes cost the same, another one can be chosen. |

## What to do

- **Oct · Core: typical activity durations per person:** Adapt custom `TypicalDurationCalculator` implementations to the new signature. Configs need no change.
- **Oct · DRT: remote operators for autonomous fleets, prebooking fixes:** Projects that extend shift-based DRT operations: replace `ShiftDrtTaskFactory` with `DrtOperationsTaskFactory`.
- **Oct · Distributed simulation (DSim):** Expect different results when comparing DSim runs from before and after these changes.
- **Nov · DRT: stop candidates, new constraints, prebooking fixes:** Replace `PromisedPickupTimeWindowDrtOfferAcceptor` if you still use it. Expect changed DRT results where ride-duration limits apply or vehicles run late.
- **Nov · Analysis and SimWrapper:** Runs with the SimWrapper default dashboards now produce an additional impact analysis dashboard. Update imports of the moved analysis classes.
- **Nov · Core and DSim:** DSim configs: set `storageCapacityFactor` equal to `flowCapacityFactor`.
- **Nov · Freight: logistics maintenance:** Code that uses the logistics API must be adapted. Logistics results can shift because of the service-time fix.
- **Nov · Railsim, OSM, EV, parking:** Regenerate bicycle networks from OSM if you rely on bike-reverse links.
- **Dec · EV contrib: bidirectional charging, tariffs, smart charging and charger forecasts:** Migrate SEVC configs from the old cost parameter sets to tariffs. Adapt custom `ChargingStrategy` implementations and code that creates `ChargingSlot`s. Prepare analyses of `EnergyChargedEvent` for negative energy values. With charger subscriptions, expect fewer users at restricted chargers ([#5357](https://github.com/matsim-org/matsim-libs/pull/5357)).
- **Dec · DRT: wait time redefined, fare sign fixed, stop candidates in the event:** Check parsers and analyses of `drt_legs.csv` for the additional column. Do not compare wait times of prebooking runs directly with older runs. Expect different DRT mode shares in informed mode choice with `MultiModalDrtLegEstimator` and fares ([#5225](https://github.com/matsim-org/matsim-libs/pull/5225)).
- **Dec · DRT: combined restrictions, constraints by zone, groundwork for flexible transit:** If you use `pickupDropoffRestriction`, set `requiredInArea` for every area. Code that created a `DrtPickupDropoffRestriction` now creates an `AreaDrtPickupDropoffRestriction`.
- **Dec · Freight: network modes in jsprit and carrier clean-up, both with unflagged breaking changes:** Give every carrier vehicle type a network mode and remove calls of `addRoadPricingForVRPToEnsureSolutionsBasedOnNetworkModes(…)`. Recompile your code against the new API. Switch scripts that read `output_carriers.xml.gz` or LSP outputs to the new attribute names. Rename the columns of demand CSV files.
- **Dec · Core: faster SpeedyALT, kinematicWaves, within-day and QSim fixes:** Expect slightly different results with SpeedyALT, above all in networks with turn restrictions, and in kinematicWaves runs, as well as different travel times and routes in within-day or DVRP scenarios with congestion.
- **Dec · Public transit: PT stats, SwissRailRaptor extensions, skims:** Check transit schedules with chained departures before updating ([#5214](https://github.com/matsim-org/matsim-libs/pull/5214)). Set `transit.writePtStats = true` to get the PT stats; with snapshots from Dec 23 to 29, set it to `false` on large scenarios.
- **Dec · Railsim: kinematics, reservations and missing events:** Railsim results and event files change (among other things, two more events per leg). Regenerate reference values and event analyses if needed.
- **Dec · Other changes:** Adapt own implementations of `VttsParameters` to the new signature ([#5259](https://github.com/matsim-org/matsim-libs/pull/5259)).

## Activity by area

| Area | PRs | Lines +/− | Breaking | Possible |
|---|---:|---:|---:|---:|
| Build & CI | 27 | +395 / −148 | – | – |
| core | 26 | +12,586 / −1,745 | – | 3 |
| drt | 21 | +10,953 / −588 | 2 | 2 |
| ev | 18 | +17,137 / −2,161 | 3 | – |
| drt-extensions | 11 | +10,073 / −337 | 1 | – |
| railsim | 8 | +1,567 / −139 | – | – |
| freight | 6 | +4,257 / −4,821 | 3 | – |
| vsp | 5 | +2,518 / −291 | – | 2 |
| common | 4 | +508 / −50 | – | – |
| application | 3 | +2,412 / −543 | – | 1 |
| 11 other areas | 14 | +6,650 / −863 | – | – |

## Dependencies: major updates

- `org.openjfx:javafx-graphics, javafx-base` 26.0.2 → 27 ([#5200](https://github.com/matsim-org/matsim-libs/pull/5200), Oct)
- `io.github.classgraph:classgraph` 4.8.198 → 6.0.3 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342), Dec)
- `org.ojalgo:ojalgo` 57.6.1 → 58.0.0 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342), Dec)
- `org.apache.poi:poi-ooxml` 5.5.1 → 6.0.1 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342), Dec)
- GitHub Actions (CI only): `actions/cache` → 6 ([#5313](https://github.com/matsim-org/matsim-libs/pull/5313), Dec)
