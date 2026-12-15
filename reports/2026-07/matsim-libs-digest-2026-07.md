# matsim-libs change digest: July 2026

`main` up to `7ccfa67` · generated Dec 15, 2026

**52** merged PRs · **15** contributors · **+6,677 / −3,887** lines · **2** breaking changes (1 flagged)

## Highlights

- **Breaking changes:** one flagged: the OSM bicycle reader stores the `bicycle=*` access value under the link attribute `bicycle` instead of `bike` ([#5066](https://github.com/matsim-org/matsim-libs/pull/5066)). Unflagged: `LeastCostPathCalculator` has a new method `setNoPathBehavior(…)`, which custom implementations must provide ([#4894](https://github.com/matsim-org/matsim-libs/pull/4894)).
- **Scoring:** typical durations can be set per activity via the `typicalDuration` activity attribute; the default is unchanged ([#5089](https://github.com/matsim-org/matsim-libs/pull/5089)).
- **Config:** `scenario.simulationPeriodInDays` works as a config parameter; before, it caused an error in input configs ([#5068](https://github.com/matsim-org/matsim-libs/pull/5068)).
- **Performance:** faster PT skim matrices with SwissRailRaptor ([#4992](https://github.com/matsim-org/matsim-libs/pull/4992)) and a faster `MultimodalNetworkCleaner` on large networks ([#5050](https://github.com/matsim-org/matsim-libs/pull/5050)).
- **Fixes:** `PersonPrepareForSim` rerouted plans more often than necessary ([#5080](https://github.com/matsim-org/matsim-libs/pull/5080)); Hermes handles end times beyond 32 hours ([#5092](https://github.com/matsim-org/matsim-libs/pull/5092)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#4970](https://github.com/matsim-org/matsim-libs/pull/4970) | core | remove HasPersonId implementation and update attributes | Refactoring | Low | – | Events | +2 / −2 | Jul 9 |
| [#5052](https://github.com/matsim-org/matsim-libs/pull/5052) | core | small bug fixes and enhancements in PersonPrepareForSim and Network Routing Module | Fix | Low | – | – | +195 / −29 | Jul 10 |
| [#5050](https://github.com/matsim-org/matsim-libs/pull/5050) | core | speed up `MultimodalNetworkCleaner` on large networks | Performance | Low | – | – | +40 / −36 | Jul 13 |
| [#5056](https://github.com/matsim-org/matsim-libs/pull/5056) | core | add plan | Chore | Low | – | – | +2 / −4 | Jul 13 |
| [#4894](https://github.com/matsim-org/matsim-libs/pull/4894) | core | set verbosity of least-cost path calculator | Feature | Medium | **Yes** (not flagged) | API | +144 / −146 | Jul 14 |
| [#5061](https://github.com/matsim-org/matsim-libs/pull/5061) | core | add comments to SwissRailRaptorCore | Docs | Low | – | – | +20 / −0 | Jul 15 |
| [#5071](https://github.com/matsim-org/matsim-libs/pull/5071) | core | add meaningful error message if no scoring parameters are present for certain (network) modes | Fix | Low | – | – | +133 / −11 | Jul 21 |
| [#4992](https://github.com/matsim-org/matsim-libs/pull/4992) | core | improve raptor performance for pt skim matrices | Performance | Low | – | – | +252 / −28 | Jul 23 |
| [#5077](https://github.com/matsim-org/matsim-libs/pull/5077) | core | Small improvements | Feature | Low | – | – | +51 / −43 | Jul 24 |
| [#5080](https://github.com/matsim-org/matsim-libs/pull/5080) | core | PersonPrepareSim triggered reroutes too often | Fix | Low | – | Results | +91 / −25 | Jul 27 |
| [#5089](https://github.com/matsim-org/matsim-libs/pull/5089) | core | per-activity typical durations in CharyparNagelActivityScoring | Feature | Medium | – | API | +601 / −26 | Jul 30 |
| [#5092](https://github.com/matsim-org/matsim-libs/pull/5092) | core | End Times over 32hrs | Fix | Low | – | Results | +4 / −3 | Jul 31 |
| [#5047](https://github.com/matsim-org/matsim-libs/pull/5047) | application | update avg_speed calculation from km/h to m/s for clarity | Fix | Low | – | – | +2 / −2 | Jul 10 |
| [#5021](https://github.com/matsim-org/matsim-libs/pull/5021) | application | re-allow using the --max-typical-duration parameter for "prepare split-activity-types-duration" | Feature | Low | – | – | +366 / −38 | Jul 13 |
| [#4698](https://github.com/matsim-org/matsim-libs/pull/4698) | application | add StuckAgentsWriter for population analysis | Feature | Low | – | Output | +326 / −0 | Jul 14 |
| [#5065](https://github.com/matsim-org/matsim-libs/pull/5065) | application | adjust class to also read and ignore multi-trip plans and change output person id creation | Fix | Low | – | – | +74 / −13 | Jul 16 |
| [#5073](https://github.com/matsim-org/matsim-libs/pull/5073) | application | Update commercial analysis | Feature | Low | – | – | +126 / −33 | Jul 22 |
| [#4996](https://github.com/matsim-org/matsim-libs/pull/4996) | bicycle | Update BicycleParamsDefaultImpl.java -- infrastructure factor for highway cycleway | Fix | Low | – | Results | +1 / −0 | Jul 6 |
| [#5068](https://github.com/matsim-org/matsim-libs/pull/5068) | common | make simulationPeriodInDays a normal config parameter | Fix | Low | – | Config | +7 / −1,578 | Jul 17 |
| [#5036](https://github.com/matsim-org/matsim-libs/pull/5036) | distributed-simulation | bump fory.version from 1.2.0 to 1.3.0 | Build | Low | – | Build | +4 / −3 | Jul 3 |
| [#5087](https://github.com/matsim-org/matsim-libs/pull/5087) | emissions | add HbefaUtils and scenario check for emissionConcept | Feature | Low | – | – | +192 / −1 | Jul 29 |
| [#5088](https://github.com/matsim-org/matsim-libs/pull/5088) | emissions | handle null values when correcting hbefa technology | Fix | Low | – | – | +36 / −5 | Jul 29 |
| [#5090](https://github.com/matsim-org/matsim-libs/pull/5090) | freight | update Jsprit out of the box configuration | Feature | Low | – | Results | +13 / −2 | Jul 30 |
| [#5072](https://github.com/matsim-org/matsim-libs/pull/5072) | locationchoice | resurrect location choice frozen epsilons example code | Feature | Low | – | – | +173 / −28 | Jul 22 |
| [#4999](https://github.com/matsim-org/matsim-libs/pull/4999) | osm | parsing cycleway tags with side attributes in OsmBicycleReader | Feature | Low | – | Input | +23 / −3 | Jul 7 |
| [#5066](https://github.com/matsim-org/matsim-libs/pull/5066) | osm | store OSM bicycle=* access value under "bicycle" attribute key | Fix | Medium | **Yes** (flagged) | Input, Output | +2 / −2 | Jul 16 |
| [#5057](https://github.com/matsim-org/matsim-libs/pull/5057) | parking | add parking cost for dsim | Feature | Low | – | – | +2 / −1 | Jul 13 |
| [#5085](https://github.com/matsim-org/matsim-libs/pull/5085) | parking | adapt parking search time at zero parking availability and updated co… | Fix | Low | – | – | +11 / −3 | Jul 31 |
| [#5043](https://github.com/matsim-org/matsim-libs/pull/5043) | sbb-extensions | add transfer wait time skim | Feature | Low | – | – | +27 / −3 | Jul 8 |
| [#5062](https://github.com/matsim-org/matsim-libs/pull/5062) | sbb-extensions | move consistency check from mobsim start to where it belongs | Fix | Low | – | – | +75 / −20 | Jul 15 |
| [#5093](https://github.com/matsim-org/matsim-libs/pull/5093) | signals | remoce MatsimFileTypeGuesserSignalsTest.java | Tests | Low | – | – | +0 / −62 | Jul 31 |
| [#5045](https://github.com/matsim-org/matsim-libs/pull/5045) | small-scale-traffic-generation | commercial demand generation | Maintenance | Low | Possible | API | +1,983 / −1,655 | Jul 22 |
| [#5048](https://github.com/matsim-org/matsim-libs/pull/5048) | vsp | Introduce vehicle type based scoring for Commercial Agents | Feature | Low | – | – | +754 / −0 | Jul 7 |
| [#5054](https://github.com/matsim-org/matsim-libs/pull/5054) | vsp | resolve analysis input files regardless of compression (gz/lz4/zst) | Fix | Low | – | – | +31 / −28 | Jul 11 |
| [#4500](https://github.com/matsim-org/matsim-libs/pull/4500) | vsp | towards a first design idea.  at this point, it looks easier than maybe expected | Feature | Low | – | – | +186 / −0 | Jul 14 |
| [#5064](https://github.com/matsim-org/matsim-libs/pull/5064) | vsp | add script that sets unifornly distributed person specific asc as modeTasteVariations | Feature | Low | – | – | +92 / −0 | Jul 15 |
| [#5063](https://github.com/matsim-org/matsim-libs/pull/5063) | vsp | add default params for intermodal walk access/egress to pt for urban and rural regions | Feature | Low | – | – | +94 / −0 | Jul 16 |
| [#5086](https://github.com/matsim-org/matsim-libs/pull/5086) | vsp | policies | Feature | Low | – | – | +282 / −0 | Jul 31 |
| [#5040](https://github.com/matsim-org/matsim-libs/pull/5040) | Build & CI | bump the bag-of-cats group with 2 updates | Build | Low | – | Build | +3 / −3 | Jul 1 |
| [#5042](https://github.com/matsim-org/matsim-libs/pull/5042) | Build & CI | bump the bag-of-cats group across 1 directory with 5 updates | Build | Low | – | Build | +3 / −3 | Jul 3 |
| [#5049](https://github.com/matsim-org/matsim-libs/pull/5049) | Build & CI | bump the bag-of-cats group across 1 directory with 7 updates | Build | Low | – | Build | +7 / −7 | Jul 9 |
| [#5051](https://github.com/matsim-org/matsim-libs/pull/5051) | Build & CI | bump the bag-of-cats group with 2 updates | Build | Low | – | Build | +2 / −2 | Jul 10 |
| [#5055](https://github.com/matsim-org/matsim-libs/pull/5055) | Build & CI | retry transient Maven Central HTTP failures in verify-push | CI | Low | – | Build | +4 / −2 | Jul 11 |
| [#5053](https://github.com/matsim-org/matsim-libs/pull/5053) | Build & CI | bump the bag-of-cats group with 6 updates | Build | Low | – | Build | +2 / −2 | Jul 13 |
| [#5058](https://github.com/matsim-org/matsim-libs/pull/5058) | Build & CI | bump the bag-of-cats group with 7 updates | Build | Low | – | Build | +4 / −4 | Jul 14 |
| [#5030](https://github.com/matsim-org/matsim-libs/pull/5030) | Build & CI | bump the github-actions group across 1 directory with 3 updates | Build | Low | – | Build | +10 / −10 | Jul 14 |
| [#5059](https://github.com/matsim-org/matsim-libs/pull/5059) | Build & CI | bump software.amazon.awssdk:bom in the bag-of-cats group | Build | Low | – | Build | +1 / −1 | Jul 15 |
| [#5069](https://github.com/matsim-org/matsim-libs/pull/5069) | Build & CI | bump fory.version from 1.3.0 to 1.4.0 | Build | Low | – | Build | +1 / −1 | Jul 21 |
| [#5076](https://github.com/matsim-org/matsim-libs/pull/5076) | Build & CI | bump the bag-of-cats group across 1 directory with 12 updates | Build | Low | – | Build | +11 / −11 | Jul 24 |
| [#5079](https://github.com/matsim-org/matsim-libs/pull/5079) | Build & CI | I've created "CONTRIBUTING.md" because I realised | Docs | Low | – | – | +204 / −0 | Jul 27 |
| [#5078](https://github.com/matsim-org/matsim-libs/pull/5078) | Build & CI | bump software.amazon.awssdk:bom in the bag-of-cats group | Build | Low | – | Build | +1 / −1 | Jul 27 |
| [#5091](https://github.com/matsim-org/matsim-libs/pull/5091) | Build & CI | bump the bag-of-cats group across 1 directory with 11 updates | Build | Low | – | Build | +7 / −7 | Jul 31 |

## Notable changes

### Network: OSM bicycle attributes

[#5066](https://github.com/matsim-org/matsim-libs/pull/5066) ⚠ · [#4999](https://github.com/matsim-org/matsim-libs/pull/4999) · [#4996](https://github.com/matsim-org/matsim-libs/pull/4996)

- **[#5066](https://github.com/matsim-org/matsim-libs/pull/5066)** The OSM bicycle reader writes the value of the OSM tag `bicycle=*` (yes, no, designated, …) to the link attribute `bicycle`. Before, it used `bike`, the name of the transport mode. Nothing in matsim-libs reads the attribute; the `bike` mode itself is unaffected.
- **[#4999](https://github.com/matsim-org/matsim-libs/pull/4999)** Cycleway tags with side information (`cycleway:left`, `cycleway:right`, …) are parsed.
- **[#4996](https://github.com/matsim-org/matsim-libs/pull/4996)** The bicycle contrib gives links of type `cycleway` an infrastructure factor of 1.0.

> **What to do:** Scripts that read the OSM bicycle access value from the `bike` link attribute must read `bicycle`; networks created earlier keep the old key.

### Core API: routing and scoring

[#4894](https://github.com/matsim-org/matsim-libs/pull/4894) ⚠ · [#5089](https://github.com/matsim-org/matsim-libs/pull/5089) · [#5080](https://github.com/matsim-org/matsim-libs/pull/5080) · [#5071](https://github.com/matsim-org/matsim-libs/pull/5071)

- **[#4894](https://github.com/matsim-org/matsim-libs/pull/4894)** The behaviour when no path is found can be set per router (`warning`, `exception` or `none`). `LeastCostPathCalculator` got the method `setNoPathBehavior(…)` without a default, so custom implementations no longer compile until they add it.
- **[#5089](https://github.com/matsim-org/matsim-libs/pull/5089)** A `TypicalDurationCalculator` strategy lets the Charypar-Nagel activity scoring use a typical duration per activity, read from the activity attribute `typicalDuration`. It is enabled by binding; there is no config switch.
- **[#5080](https://github.com/matsim-org/matsim-libs/pull/5080)** `PersonPrepareForSim` no longer triggers unnecessary reroutes.
- **[#5071](https://github.com/matsim-org/matsim-libs/pull/5071)** Missing scoring parameters for a mode produce a clear error message.

> **What to do:** Implement `setNoPathBehavior(…)` in custom least-cost path calculators.

### Commercial traffic and freight

[#5045](https://github.com/matsim-org/matsim-libs/pull/5045) · [#5048](https://github.com/matsim-org/matsim-libs/pull/5048) · [#5073](https://github.com/matsim-org/matsim-libs/pull/5073) · [#5090](https://github.com/matsim-org/matsim-libs/pull/5090)

- **[#5045](https://github.com/matsim-org/matsim-libs/pull/5045)** Maintenance of the commercial demand generation: static state became instance fields, and several classes were renamed, for example `TrafficVolumeGeneration` to `TrafficVolumesGenerator`.
- **[#5048](https://github.com/matsim-org/matsim-libs/pull/5048)** The vsp contrib has vehicle-type based scoring for commercial agents.
- Commercial analysis filters by plan start location and shows the analysed area in the dashboard ([#5073](https://github.com/matsim-org/matsim-libs/pull/5073)); the out-of-the-box jsprit configuration was updated ([#5090](https://github.com/matsim-org/matsim-libs/pull/5090)).

## Dependencies: major updates

- `actions/checkout` 6 → 7 ([#5030](https://github.com/matsim-org/matsim-libs/pull/5030))
- `codecov/codecov-action` 6 → 7 ([#5030](https://github.com/matsim-org/matsim-libs/pull/5030))
- `burnett01/rsync-deployments` 8 → 9 ([#5030](https://github.com/matsim-org/matsim-libs/pull/5030))
