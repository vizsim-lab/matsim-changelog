# matsim-libs change digest: Q4 2026 (October – December 2026) (preliminary)

> **Preliminary.** Quarter in progress: this report covers merges up to Dec 15, 2026, 13:37 CET. The final report follows after the quarter ends.

`main` up to `dc8fc22` · generated Dec 15, 2026

**105** merged PRs · **22** contributors · **+53,498 / −10,122** lines · **10** breaking changes (1 flagged), **3** possibly breaking

| Month | PRs | Contributors | Lines +/− | Breaking (flagged) | Possible | Monthly report |
|---|---:|---:|---:|---:|---:|---|
| October | 24 | 9 | +10,932 / −1,598 | 2 (0) | 0 | [PDF](../2026-10/matsim-libs-digest-2026-10.pdf) · [Markdown](../2026-10/matsim-libs-digest-2026-10.md) |
| November | 46 | 15 | +16,908 / −4,959 | 3 (0) | 2 | [PDF](../2026-11/matsim-libs-digest-2026-11.pdf) · [Markdown](../2026-11/matsim-libs-digest-2026-11.md) |
| December (preliminary) | 35 | 11 | +25,658 / −3,565 | 5 (1) | 1 | [PDF](../2026-12/matsim-libs-digest-2026-12.pdf) · [Markdown](../2026-12/matsim-libs-digest-2026-12.md) |

## Highlights of the quarter

- **Breaking changes:** ten so far, only [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) flagged. Most affect contrib APIs: EV charging ([#5336](https://github.com/matsim-org/matsim-libs/pull/5336), [#5337](https://github.com/matsim-org/matsim-libs/pull/5337), [#5339](https://github.com/matsim-org/matsim-libs/pull/5339)), freight carriers and logistics ([#5330](https://github.com/matsim-org/matsim-libs/pull/5330), [#5297](https://github.com/matsim-org/matsim-libs/pull/5297)), DRT ([#5253](https://github.com/matsim-org/matsim-libs/pull/5253)) and drt-extensions ([#5170](https://github.com/matsim-org/matsim-libs/pull/5170)); in core, the `TypicalDurationCalculator` signature changed ([#5220](https://github.com/matsim-org/matsim-libs/pull/5220)) and DSim rejects storage capacity factors that differ from the flow capacity factor ([#5249](https://github.com/matsim-org/matsim-libs/pull/5249)).
- **EV:** a large feature package in December: variable and bidirectional charging (V2G), tariffs and billing, and smart charging with energy forecasts ([#5336](https://github.com/matsim-org/matsim-libs/pull/5336), [#5339](https://github.com/matsim-org/matsim-libs/pull/5339), [#5340](https://github.com/matsim-org/matsim-libs/pull/5340), [#5341](https://github.com/matsim-org/matsim-libs/pull/5341), [#5343](https://github.com/matsim-org/matsim-libs/pull/5343)).
- **DRT:** the busiest area: stop candidates for prebooked requests ([#5264](https://github.com/matsim-org/matsim-libs/pull/5264), [#5319](https://github.com/matsim-org/matsim-libs/pull/5319)), a minimum trip distance ([#5247](https://github.com/matsim-org/matsim-libs/pull/5247)), pickup and dropoff restrictions ([#5261](https://github.com/matsim-org/matsim-libs/pull/5261)), remote operators for autonomous fleets ([#5170](https://github.com/matsim-org/matsim-libs/pull/5170)) and a new definition of `waitTime` ([#5323](https://github.com/matsim-org/matsim-libs/pull/5323)). Fixes to slack computation and prebooking change dispatching results ([#5231](https://github.com/matsim-org/matsim-libs/pull/5231), [#5255](https://github.com/matsim-org/matsim-libs/pull/5255), [#5256](https://github.com/matsim-org/matsim-libs/pull/5256), [#5268](https://github.com/matsim-org/matsim-libs/pull/5268)).
- **Core:** typical activity durations can come from activity or person attributes ([#5220](https://github.com/matsim-org/matsim-libs/pull/5220)); the QSim refills the inflow capacity of `kinematicWaves` links correctly ([#5310](https://github.com/matsim-org/matsim-libs/pull/5310)); transit schedules can describe on-demand stops and departure windows ([#5331](https://github.com/matsim-org/matsim-libs/pull/5331)).
- **Distributed simulation (DSim):** runs are reproducible ([#5217](https://github.com/matsim-org/matsim-libs/pull/5217)), stay-at-home agents and stuck agents are scored as in the QSim ([#5206](https://github.com/matsim-org/matsim-libs/pull/5206), [#5328](https://github.com/matsim-org/matsim-libs/pull/5328)), and stuck vehicles are handled like in the QSim ([#5248](https://github.com/matsim-org/matsim-libs/pull/5248)).
- **Railsim and analysis:** several railsim fixes to train kinematics and reservations ([#5272](https://github.com/matsim-org/matsim-libs/pull/5272), [#5275](https://github.com/matsim-org/matsim-libs/pull/5275), [#5277](https://github.com/matsim-org/matsim-libs/pull/5277)); an impact analysis joins the default SimWrapper dashboards ([#5245](https://github.com/matsim-org/matsim-libs/pull/5245)), and accessibility can be computed per person ([#4806](https://github.com/matsim-org/matsim-libs/pull/4806)).

## Breaking changes

| PR | Month | Area | Breaking | What changes | Affects |
|---|---|---|---|---|---|
| [#5170](https://github.com/matsim-org/matsim-libs/pull/5170) | Oct | drt-extensions | **Yes** (not flagged) | drt-extensions: `ShiftDrtTaskFactory` was replaced by `DrtOperationsTaskFactory` for the remote operator extension. | API, Config, Events, Output |
| [#5220](https://github.com/matsim-org/matsim-libs/pull/5220) | Oct | core | **Yes** (not flagged) | `TypicalDurationCalculator.getTypicalDuration(Activity)` became `getTypicalDuration(Person, Activity, int)`; configs need no change. | API, Config |
| [#5249](https://github.com/matsim-org/matsim-libs/pull/5249) | Nov | core | **Yes** (not flagged) | DSim rejects configs whose storage capacity factor differs from the flow capacity factor. | Config |
| [#5253](https://github.com/matsim-org/matsim-libs/pull/5253) | Nov | drt | **Yes** (not flagged) | The deprecated `PromisedPickupTimeWindowDrtOfferAcceptor` was removed. | API |
| [#5297](https://github.com/matsim-org/matsim-libs/pull/5297) | Nov | freight | **Yes** (not flagged) | Logistics API reworked: "solution" names became LogisticChain names, `ForwardLogisticChainSchedulerImpl` was removed, many signatures changed. | API, Results |
| [#5323](https://github.com/matsim-org/matsim-libs/pull/5323) | Dec | drt | **Yes** (flagged) | DRT `waitTime` counts from the earliest possible departure; the wait at the stop is in the new column `waitTimeAtStop` of `drt_legs.csv`. | Output, Results |
| [#5336](https://github.com/matsim-org/matsim-libs/pull/5336) | Dec | ev | **Yes** (not flagged) | Variable and bidirectional charging: `EnergyChargedEvent.energy` can be negative, and `ChargingStrategy` has new signatures. | API, Events, Input |
| [#5337](https://github.com/matsim-org/matsim-libs/pull/5337) | Dec | ev | **Yes** (not flagged) | `ChargingSlot` is an interface instead of a record, and `WithinDayChargingStrategy` was removed. | API |
| [#5339](https://github.com/matsim-org/matsim-libs/pull/5339) | Dec | ev | **Yes** (not flagged) | Charging tariffs replace the SEVC cost models, including their config parameter sets and methods in `StrategicChargingUtils`. | Config, API, Events, Output |
| [#5330](https://github.com/matsim-org/matsim-libs/pull/5330) | Dec | freight | **Yes** (not flagged) | Deprecated carrier API removed; time-window attributes in carrier and LSP XML and columns of demand CSVs renamed. | API, Input, Output |
| [#5250](https://github.com/matsim-org/matsim-libs/pull/5250) | Nov | vsp | Possible | Analysis classes such as `AgentWiseComparisonKN` moved to `org.matsim.application.analysis.population.kn`. | Output, API |
| [#5245](https://github.com/matsim-org/matsim-libs/pull/5245) | Nov | application | Possible | The impact analysis joins the default dashboards; the constructor of `ImpactAnalysisDashboard` changed. | Output, Config, API |
| [#5319](https://github.com/matsim-org/matsim-libs/pull/5319) | Dec | drt | Possible | `DrtStopCandidate(s)` became `RequestStopCandidate(s)`; prebooking requires a `DrtRequestCreator`. | API, Events |

## Further notable changes

| PR | Month | Area | Impact | What changes |
|---|---|---|---|---|
| [#5310](https://github.com/matsim-org/matsim-libs/pull/5310) | Dec | core | High | With `kinematicWaves`, the QSim refills and scales the inflow capacity correctly; every kinematicWaves run changes slightly. |
| [#5217](https://github.com/matsim-org/matsim-libs/pull/5217) | Oct | core | Medium | DSim runs are reproducible: several sources of run-to-run differences were removed. |
| [#5231](https://github.com/matsim-org/matsim-libs/pull/5231) | Oct | drt | Medium | Adaptive DRT prebooking submits its bookings; before, it never did. |
| [#5241](https://github.com/matsim-org/matsim-libs/pull/5241) | Nov | core | Medium | `NetworkCleaner` with turn restrictions no longer adds `car` to links that did not allow it. |
| [#5242](https://github.com/matsim-org/matsim-libs/pull/5242) | Nov | Build & CI | Medium | Guice is used without its bundled ASM, which fixes errors with newer class file formats. |
| [#5255](https://github.com/matsim-org/matsim-libs/pull/5255) | Nov | drt | Medium | DRT slack computation no longer rejects feasible insertions with ride-duration limits or late vehicles. |
| [#5267](https://github.com/matsim-org/matsim-libs/pull/5267) | Dec | core | Medium | `WithinDayTravelTime` counts vehicles still on a link, so blocked links no longer look free-flowing. |
| [#5331](https://github.com/matsim-org/matsim-libs/pull/5331) | Dec | core | Medium | Transit route stops can be on-demand and have a departure window (`onDemand`, `latestDepartureOffset`). |
| [#5060](https://github.com/matsim-org/matsim-libs/pull/5060) | Dec | drt | Medium | New DRT service quality probes measure wait and ride times between stop pairs. |
| [#4806](https://github.com/matsim-org/matsim-libs/pull/4806) | Dec | accessibility | Medium | Accessibility can be computed per person instead of per measuring point. |

## What to do

- **Oct · Core: typical activity durations per person:** Adapt custom `TypicalDurationCalculator` implementations to the new signature. Configs need no change.
- **Oct · DRT: remote operators for autonomous fleets, prebooking fixes:** Projects that extend shift-based DRT operations: replace `ShiftDrtTaskFactory` with `DrtOperationsTaskFactory`.
- **Oct · Distributed simulation (DSim):** Expect different results when comparing DSim runs from before and after these changes.
- **Nov · DRT: stop candidates, new constraints, prebooking fixes:** Replace `PromisedPickupTimeWindowDrtOfferAcceptor` if you still use it. Expect changed DRT results where ride-duration limits apply or vehicles run late.
- **Nov · Analysis and SimWrapper:** Runs with the SimWrapper default dashboards now produce an additional impact analysis dashboard. Update imports of the moved analysis classes.
- **Nov · Core and DSim:** DSim configs: set `storageCapacityFactor` equal to `flowCapacityFactor`.
- **Nov · Freight: logistics maintenance:** Code that uses the logistics API must be adapted. Logistics results can shift because of the service-time fix.
- **Nov · Railsim, OSM, EV, parking:** Regenerate bicycle networks from OSM if you rely on bike-reverse links.
- **Dec · EV contrib: bidirectional charging, tariffs and smart charging:** Migrate SEVC configs from the old cost parameter sets to tariffs. Adapt custom `ChargingStrategy` implementations and code that creates `ChargingSlot`s. Prepare analyses of `EnergyChargedEvent` for negative energy values.
- **Dec · DRT: wait time redefined, stop candidates in the event:** Check parsers and analyses of `drt_legs.csv` for the additional column. Do not compare wait times of prebooking runs directly with older runs.
- **Dec · Freight: clean-up with unflagged breaking changes:** Recompile your code against the new API. Switch scripts that read `output_carriers.xml.gz` or LSP outputs to the new attribute names. Rename the columns of demand CSV files.
- **Dec · Core: kinematicWaves, transit schedule, within-day travel times, DSim scoring:** Expect slightly different results in kinematicWaves runs, and different travel times and routes in within-day or DVRP scenarios with congestion.
- **Dec · Railsim: kinematics, reservations and missing events:** Railsim results and event files change (among other things, two more events per leg). Regenerate reference values and event analyses if needed.

## Activity by area

| Area | PRs | Lines +/− | Breaking | Possible |
|---|---:|---:|---:|---:|
| Build & CI | 18 | +360 / −115 | – | – |
| core | 17 | +5,162 / −1,191 | 2 | – |
| drt | 17 | +8,857 / −489 | 2 | 1 |
| ev | 13 | +14,803 / −2,092 | 3 | – |
| drt-extensions | 7 | +8,179 / −309 | 1 | – |
| railsim | 7 | +1,545 / −113 | – | – |
| freight | 5 | +3,501 / −4,270 | 2 | – |
| common | 4 | +508 / −50 | – | – |
| vsp | 4 | +2,308 / −147 | – | 1 |
| application | 3 | +2,412 / −543 | – | 1 |
| 9 other areas | 10 | +5,863 / −803 | – | – |

## Dependencies: major updates

- `org.openjfx:javafx-graphics, javafx-base` 26.0.2 → 27 ([#5200](https://github.com/matsim-org/matsim-libs/pull/5200), Oct)
- `io.github.classgraph:classgraph` 4.8.198 → 6.0.3 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342), Dec)
- `org.ojalgo:ojalgo` 57.6.1 → 58.0.0 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342), Dec)
- `org.apache.poi:poi-ooxml` 5.5.1 → 6.0.1 ([#5342](https://github.com/matsim-org/matsim-libs/pull/5342), Dec)
- GitHub Actions (CI only): `actions/cache` → 6 ([#5313](https://github.com/matsim-org/matsim-libs/pull/5313), Dec)
