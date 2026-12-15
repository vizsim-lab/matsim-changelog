# matsim-libs change digest: October 2026

`main` up to `e474b6f` · generated Dec 15, 2026

**24** merged PRs · **9** contributors · **+10,932 / −1,598** lines · **1** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none of the 24 PRs is flagged as breaking, yet one breaks existing code: the shift task factory in drt-extensions ([#5170](https://github.com/matsim-org/matsim-libs/pull/5170)). Custom implementations of `TypicalDurationCalculator`, an interface added in July, need the new signature ([#5220](https://github.com/matsim-org/matsim-libs/pull/5220)).
- **Core:** the default scoring can take typical activity durations from activity or person attributes (`scoring.typicalDurationSource`, [#5220](https://github.com/matsim-org/matsim-libs/pull/5220)).
- **DRT:** remote operators can supervise autonomous fleets in shift-based DRT ([#5170](https://github.com/matsim-org/matsim-libs/pull/5170)), and adaptive prebooking finally submits its bookings ([#5231](https://github.com/matsim-org/matsim-libs/pull/5231)).
- **Distributed simulation (DSim):** several sources of run-to-run differences removed ([#5217](https://github.com/matsim-org/matsim-libs/pull/5217)), stay-at-home agents are scored ([#5206](https://github.com/matsim-org/matsim-libs/pull/5206)), and capacity-constrained PT routing works with DSim ([#5209](https://github.com/matsim-org/matsim-libs/pull/5209)).
- **Fixes elsewhere:** `SubtourModeConstraint` in discrete mode choice for plans with several tours ([#5226](https://github.com/matsim-org/matsim-libs/pull/5226)) and a startup crash when the output path contains `.xml` ([#5222](https://github.com/matsim-org/matsim-libs/pull/5222)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#5201](https://github.com/matsim-org/matsim-libs/pull/5201) | core | compare ids if timeResult is equal, not if it differs | Fix | Low | – | Results | +1 / −1 | Oct 5 |
| [#5206](https://github.com/matsim-org/matsim-libs/pull/5206) | core | Score agents that do not produce events | Fix | Low | – | Results | +376 / −68 | Oct 8 |
| [#5209](https://github.com/matsim-org/matsim-libs/pull/5209) | core | useCapacityConstraints for raptor router available in DSim | Feature | Low | – | – | +1,271 / −810 | Oct 13 |
| [#5220](https://github.com/matsim-org/matsim-libs/pull/5220) | core | configurable typical duration source, incl. per-person typical durations | Feature | Medium | Possible | API, Config | +1,286 / −134 | Oct 19 |
| [#5217](https://github.com/matsim-org/matsim-libs/pull/5217) | core | make the distributed mobsim reproducible | Fix | Low | – | Results, Events | +368 / −10 | Oct 22 |
| [#5222](https://github.com/matsim-org/matsim-libs/pull/5222) | core | do not rewrite ".xml" in the output path when writing output_config_initial.xml | Fix | Low | – | Output | +13 / −2 | Oct 22 |
| [#5240](https://github.com/matsim-org/matsim-libs/pull/5240) | application | use output_vehicles file for PublicTransitAnalysis | Fix | Low | – | Output | +2 / −1 | Oct 30 |
| [#5226](https://github.com/matsim-org/matsim-libs/pull/5226) | discrete_mode_choice | use tour-local index for modes in SubtourModeConstraint | Fix | Medium | – | Results | +114 / −1 | Oct 30 |
| [#5228](https://github.com/matsim-org/matsim-libs/pull/5228) | drt | set pickup duration in AcceptedDrtRequest.createFromOriginalRequest | Fix | Low | – | Results | +68 / −1 | Oct 26 |
| [#5231](https://github.com/matsim-org/matsim-libs/pull/5231) | drt | adaptive prebooking logic never submitted bookings | Fix | Medium | – | Results | +121 / −2 | Oct 27 |
| [#5170](https://github.com/matsim-org/matsim-libs/pull/5170) | drt-extensions | Remote operator extension | Feature | Medium | **Yes** (not flagged) | API, Config, Events, Output | +6,840 / −278 | Oct 9 |
| [#5210](https://github.com/matsim-org/matsim-libs/pull/5210) | emissions | set automagic repair method(s) to deprecated | Deprecation | Low | – | API | +8 / −0 | Oct 12 |
| [#5202](https://github.com/matsim-org/matsim-libs/pull/5202) | pseudosimulation | Fix Windows line endings in pseudosimulation test | Tests | Low | – | – | +6 / −2 | Oct 5 |
| [#5208](https://github.com/matsim-org/matsim-libs/pull/5208) | small-scale-traffic-generation | Small changes small scale commercial traffic gen | Refactoring | Low | – | – | +216 / −166 | Oct 12 |
| [#5141](https://github.com/matsim-org/matsim-libs/pull/5141) | vsp | Use vehicle time costs for commercial activity scoring | Feature | Medium | – | Results | +151 / −70 | Oct 7 |
| [#5200](https://github.com/matsim-org/matsim-libs/pull/5200) | Build & CI | bump the bag-of-cats group across 1 directory with 24 updates | Build | Low | – | Build | +25 / −25 | Oct 2 |
| [#5183](https://github.com/matsim-org/matsim-libs/pull/5183) | Build & CI | bump github/codeql-action | Build | Low | – | Build | +3 / −3 | Oct 2 |
| [#5195](https://github.com/matsim-org/matsim-libs/pull/5195) | Build & CI | bump org.apache.fory:fory-core from 1.7.3 to 1.7.6 | Build | Low | – | Build | +1 / −1 | Oct 5 |
| [#5203](https://github.com/matsim-org/matsim-libs/pull/5203) | Build & CI | Enhance CONTRIBUTING.md with testing and commit guidelines | Docs | Low | – | – | +39 / −0 | Oct 5 |
| [#5215](https://github.com/matsim-org/matsim-libs/pull/5215) | Build & CI | bump the bag-of-cats group across 1 directory with 16 updates | Build | Low | – | Build | +13 / −13 | Oct 16 |
| [#5212](https://github.com/matsim-org/matsim-libs/pull/5212) | Build & CI | bump github/codeql-action | Build | Low | – | Build | +3 / −3 | Oct 16 |
| [#5211](https://github.com/matsim-org/matsim-libs/pull/5211) | Build & CI | bump org.apache.fory:fory-core from 1.7.6 to 1.7.7 | Build | Low | – | Build | +1 / −1 | Oct 16 |
| [#5218](https://github.com/matsim-org/matsim-libs/pull/5218) | Build & CI | bump github/codeql-action | Build | Low | – | Build | +3 / −3 | Oct 19 |
| [#5229](https://github.com/matsim-org/matsim-libs/pull/5229) | Build & CI | bump github/codeql-action | Build | Low | – | Build | +3 / −3 | Oct 30 |

## Notable changes

### Core: typical activity durations per person

[#5220](https://github.com/matsim-org/matsim-libs/pull/5220)

Core scoring now offers a choice of where typical activity durations come from. The PR is not flagged as breaking, but it changes a public interface.

- **[#5220](https://github.com/matsim-org/matsim-libs/pull/5220)** New option `scoring.typicalDurationSource`: `activityParams` (default, unchanged behaviour), `activityAttribute`, or `personAttribute` (person attribute `typicalDurations`, one entry per main activity in plan order). `VTTSHandler` resolves typical durations the same way, and the `encode-typical-duration` command moves from matsim-berlin to contribs/application.
- **Possibly breaking:** `TypicalDurationCalculator.getTypicalDuration(Activity)` is now `getTypicalDuration(Person, Activity, int mainActivityIndex)`. Custom implementations of the interface, which was added in July ([#5089](https://github.com/matsim-org/matsim-libs/pull/5089)), no longer compile.

> **What to do:** Adapt custom `TypicalDurationCalculator` implementations to the new signature. Configs need no change.

### DRT: remote operators for autonomous fleets, prebooking fixes

[#5170](https://github.com/matsim-org/matsim-libs/pull/5170) ⚠ · [#5231](https://github.com/matsim-org/matsim-libs/pull/5231) · [#5228](https://github.com/matsim-org/matsim-libs/pull/5228)

Remote operations were added to the shift extension of DRT. Two fixes concern prebooking and preplanned optimisers.

- **[#5170](https://github.com/matsim-org/matsim-libs/pull/5170)** Remote operators supervise an autonomous DRT fleet at a ratio of 1:N, opt-in via `RemoteGuidanceParams`. Operator shifts limit how many vehicles are in service, vehicles stop at incidents and queue for guidance, and per-iteration CSV and PNG output plus an incident hotspot GeoPackage report incidents, operator utilisation and active vehicles. New events: `IncidentStartedEvent`, `IncidentAssignedToOperatorEvent`, `IncidentResolvedEvent`.
- **Breaking (not flagged):** the `ShiftDrtTaskFactory` interface is folded into `DrtOperationsTaskFactory` (implementation: `DrtOperationsTaskFactoryImpl`), and `OperationalStop` is split into a marker interface plus `FacilityStop`. Code that implements or binds these types must be adapted.
- **[#5231](https://github.com/matsim-org/matsim-libs/pull/5231)** `AdaptivePrebookingLogic` never submitted a booking: it only scheduled a submission if it came after the departure, which never happens. Fixed, together with the departure estimate and slacks longer than the remaining activity.
- **[#5228](https://github.com/matsim-org/matsim-libs/pull/5228)** `AcceptedDrtRequest.createFromOriginalRequest` left the pickup duration at 0 (since [#4505](https://github.com/matsim-org/matsim-libs/pull/4505)). It is used by the preplanned DRT optimiser and the DRT experiments in the vsp contrib.

> **What to do:** Projects that extend shift-based DRT operations: replace `ShiftDrtTaskFactory` with `DrtOperationsTaskFactory`.

### Distributed simulation (DSim)

[#5217](https://github.com/matsim-org/matsim-libs/pull/5217) · [#5206](https://github.com/matsim-org/matsim-libs/pull/5206) · [#5201](https://github.com/matsim-org/matsim-libs/pull/5201) · [#5209](https://github.com/matsim-org/matsim-libs/pull/5209)

DSim, the distributed mobility simulation in core, received four changes that alter the results of DSim runs.

- **[#5217](https://github.com/matsim-org/matsim-libs/pull/5217)** Removes several sources of run-to-run differences: the intersection update order no longer depends on identity hash codes, scores are assigned in person order, and cross-partition messages are processed in a fixed order. One known residual remains in replanning, a routed travel time that differs by about a millisecond.
- **[#5206](https://github.com/matsim-org/matsim-libs/pull/5206)** Agents that produce no events, for example agents who stay at home all day, now receive a score.
- **[#5201](https://github.com/matsim-org/matsim-libs/pull/5201)** A comparison in `DistributedPtEngine` fell back to the ids whenever the times differed, instead of only when they were equal.
- **[#5209](https://github.com/matsim-org/matsim-libs/pull/5209)** The occupancy-aware routing of SwissRailRaptor (`useCapacityConstraints`) now works with DSim.

> **What to do:** Expect different results when comparing DSim runs from before and after these changes.

### Other changes

[#5226](https://github.com/matsim-org/matsim-libs/pull/5226) · [#5141](https://github.com/matsim-org/matsim-libs/pull/5141) · [#5222](https://github.com/matsim-org/matsim-libs/pull/5222) · [#5240](https://github.com/matsim-org/matsim-libs/pull/5240) · [#5210](https://github.com/matsim-org/matsim-libs/pull/5210)

- **[#5226](https://github.com/matsim-org/matsim-libs/pull/5226)** Discrete mode choice: `SubtourModeConstraint` indexed a tour's modes with the plan-wide trip index, so plans with more than one tour threw an `IndexOutOfBoundsException` or were compared against the wrong mode.
- **[#5141](https://github.com/matsim-org/matsim-libs/pull/5141)** vsp: commercial activity scoring uses vehicle time costs as a person-specific marginal utility of time. The existing constructors of `ActivityScoringForCommercialActivities` remain.
- **[#5222](https://github.com/matsim-org/matsim-libs/pull/5222)** Runs aborted at startup if the output directory or run id contained `.xml`, because the path of `output_config_initial.xml` was derived by a plain string replacement.
- **[#5240](https://github.com/matsim-org/matsim-libs/pull/5240)** `PublicTransitAnalysis` reads the vehicles from the run's `output_vehicles` file.
- **[#5210](https://github.com/matsim-org/matsim-libs/pull/5210)** emissions: the automatic repair methods in `HbefaUtils` are deprecated. Vehicle types should be corrected upstream instead.

## Dependencies: major updates

- `org.openjfx:javafx-graphics` 26.0.2 → 27 ([#5200](https://github.com/matsim-org/matsim-libs/pull/5200))
- `org.openjfx:javafx-base` 26.0.2 → 27 ([#5200](https://github.com/matsim-org/matsim-libs/pull/5200))

The JavaFX update to version 27 only concerns the vsp contrib.
