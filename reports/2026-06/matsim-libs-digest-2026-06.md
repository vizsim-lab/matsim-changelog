# matsim-libs change digest: June 2026

`main` up to `dc3bb3f` · generated Dec 15, 2026

**41** merged PRs · **9** contributors · **+8,099 / −1,331** lines · **1** breaking changes (0 flagged)

## Highlights

- **Results change:** network modes other than car are routed with congested travel times again; since about 2019 they had been routed with free-speed travel times unless listed in `analyzedModes` ([#4981](https://github.com/matsim-org/matsim-libs/pull/4981)). Expect different results for scenarios with further network modes.
- **Breaking changes:** none flagged. The parking search parameterization moved from core to the parking contrib ([#4913](https://github.com/matsim-org/matsim-libs/pull/4913)); custom writer handlers have to accept a `Writer` instead of a `BufferedWriter` ([#5017](https://github.com/matsim-org/matsim-libs/pull/5017)).
- **Performance:** MATSim files are written with an unsynchronized buffered writer ([#5017](https://github.com/matsim-org/matsim-libs/pull/5017)); the CH router uses less memory for static routing and supports bounded searches ([#5001](https://github.com/matsim-org/matsim-libs/pull/5001), [#4985](https://github.com/matsim-org/matsim-libs/pull/4985)).
- **Config:** runs with a counts file no longer abort when `countsScaleFactor` is set correctly; the check from February compared it with the flow capacity factor instead of its inverse ([#5016](https://github.com/matsim-org/matsim-libs/pull/5016)).
- **Freight and commercial traffic:** VRPs can be split and solved in parts, and the usable share of a vehicle's range can be limited ([#4978](https://github.com/matsim-org/matsim-libs/pull/4978), [#4982](https://github.com/matsim-org/matsim-libs/pull/4982), [#4998](https://github.com/matsim-org/matsim-libs/pull/4998)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#4913](https://github.com/matsim-org/matsim-libs/pull/4913) | core | move parking stuff from the core to the parking contrib | Refactoring | Medium | **Yes** (not flagged) | API | +231 / −215 | Jun 2 |
| [#4981](https://github.com/matsim-org/matsim-libs/pull/4981) | core | make modes other car symmetric in replanning | Fix | High | – | Results | +156 / −28 | Jun 5 |
| [#4985](https://github.com/matsim-org/matsim-libs/pull/4985) | core | add maxCost-bounded search to Speedy and CH routers | Feature | Low | – | API | +1,431 / −15 | Jun 6 |
| [#4986](https://github.com/matsim-org/matsim-libs/pull/4986) | core | enhance CHLeastCostPathTree to handle turn restrictions | Feature | Low | – | – | +409 / −2 | Jun 7 |
| [#4987](https://github.com/matsim-org/matsim-libs/pull/4987) | core | network distance accumulation in CHLeastCostPathTree | Feature | Low | – | – | +182 / −10 | Jun 8 |
| [#4989](https://github.com/matsim-org/matsim-libs/pull/4989) | core | add isWalkOnly flag to TravelInfo and update PTSkimMatrices logic | Feature | Low | – | Output | +7 / −4 | Jun 8 |
| [#5007](https://github.com/matsim-org/matsim-libs/pull/5007) | core | remove the freespeed traveltime fallback binding | Fix | Low | Possible | Config | +16 / −1 | Jun 11 |
| [#5001](https://github.com/matsim-org/matsim-libs/pull/5001) | core | reduce memory for static CH routing | Feature | Low | – | – | +542 / −27 | Jun 15 |
| [#5014](https://github.com/matsim-org/matsim-libs/pull/5014) | core | Wrap controler creation into method so deriving classes can override it and create their own controler. | Refactoring | Low | – | API | +50 / −53 | Jun 16 |
| [#5017](https://github.com/matsim-org/matsim-libs/pull/5017) | core | unsynchronized FastBufferedWriter for MATSim file writing | Performance | Medium | Possible | API | +960 / −328 | Jun 19 |
| [#5015](https://github.com/matsim-org/matsim-libs/pull/5015) | core | bump fory.version from 0.17.0 to 1.2.0 | Build | Low | – | Build | +3 / −3 | Jun 22 |
| [#5016](https://github.com/matsim-org/matsim-libs/pull/5016) | core | validation of countsScaleFactor in globalConfigGroup | Fix | Medium | – | Config | +4 / −2 | Jun 23 |
| [#4869](https://github.com/matsim-org/matsim-libs/pull/4869) | core | add activity-facility-consistency-check | Feature | Low | – | – | +279 / −0 | Jun 23 |
| [#5033](https://github.com/matsim-org/matsim-libs/pull/5033) | core | comments and log statements | Docs | Low | – | Config | +8 / −5 | Jun 25 |
| [#5034](https://github.com/matsim-org/matsim-libs/pull/5034) | core | add setVehicles method to MutableScenario | Other | Low | – | API | +4 / −0 | Jun 25 |
| [#5037](https://github.com/matsim-org/matsim-libs/pull/5037) | core | Fix VehicleUtils.copyFromTo | Fix | Low | – | – | +48 / −2 | Jun 27 |
| [#5025](https://github.com/matsim-org/matsim-libs/pull/5025) | application | improve activity locations and cut at boundary links | Feature | Low | – | Results | +360 / −59 | Jun 18 |
| [#5008](https://github.com/matsim-org/matsim-libs/pull/5008) | aws | replace URLStreamHandlerFactory with SPI-based S3 handler | Feature | Low | – | – | +168 / −81 | Jun 12 |
| [#4990](https://github.com/matsim-org/matsim-libs/pull/4990) | bicycle | exclude pt links | Other | Low | – | Results | +69 / −62 | Jun 8 |
| [#5000](https://github.com/matsim-org/matsim-libs/pull/5000) | common | use SubpopulationDefaultNames for subpopulation attributes | Feature | Low | Possible | API | +47 / −21 | Jun 12 |
| [#5018](https://github.com/matsim-org/matsim-libs/pull/5018) | common | bring your own random in WeightedRandomSelection | Feature | Low | – | – | +4 / −0 | Jun 17 |
| [#5019](https://github.com/matsim-org/matsim-libs/pull/5019) | distributed-simulation | Avoid undefined state of shared files for SharedMemoryCommunicator | Fix | Low | – | – | +330 / −109 | Jun 17 |
| [#4995](https://github.com/matsim-org/matsim-libs/pull/4995) | drt-extensions | handle several stops on the same link in DrtAnalysisPostProcessing | Fix | Low | – | – | +4 / −1 | Jun 9 |
| [#5005](https://github.com/matsim-org/matsim-libs/pull/5005) | drt-extensions | beautify DrtDashboard | Fix | Low | – | – | +7 / −1 | Jun 11 |
| [#5009](https://github.com/matsim-org/matsim-libs/pull/5009) | drt-extensions | clarify reference/column name in od.csv (DrtAnalysisPostProcessing) | Fix | Low | Possible | Output | +2 / −2 | Jun 12 |
| [#5011](https://github.com/matsim-org/matsim-libs/pull/5011) | drt-extensions | unify name pattern for output stops file and ... | Fix | Low | Possible | Output, API | +19 / −13 | Jun 15 |
| [#5012](https://github.com/matsim-org/matsim-libs/pull/5012) | drt-extensions | improve SpatialRequestFleetFilter concurrency and reduce allocations | Fix | Low | – | – | +13 / −11 | Jun 15 |
| [#5032](https://github.com/matsim-org/matsim-libs/pull/5032) | emissions | add hbefa 4.1 scenario consistency checker | Feature | Low | – | – | +229 / −0 | Jun 30 |
| [#5023](https://github.com/matsim-org/matsim-libs/pull/5023) | ev | avoid generating events "in the future" in aftermobsim | Fix | Low | – | Events | +38 / −26 | Jun 23 |
| [#4978](https://github.com/matsim-org/matsim-libs/pull/4978) | freight | add splitter for VRPs | Feature | Low | – | – | +1,351 / −0 | Jun 2 |
| [#4998](https://github.com/matsim-org/matsim-libs/pull/4998) | freight | Add usable range for range constraint freight | Feature | Low | – | Config, Results | +238 / −25 | Jun 10 |
| [#4988](https://github.com/matsim-org/matsim-libs/pull/4988) | shared_mobility | make the shared_mobility example scripts a bit shorter (by using chained setters) so they fit on my screen :-\| | Docs | Low | – | – | +16 / −48 | Jun 7 |
| [#5022](https://github.com/matsim-org/matsim-libs/pull/5022) | simwrapper | change from CO2 to NOx | Fix | Low | – | – | +8 / −8 | Jun 18 |
| [#4982](https://github.com/matsim-org/matsim-libs/pull/4982) | small-scale-traffic-generation | Add solving kwm in parts | Feature | Low | – | Results | +690 / −82 | Jun 3 |
| [#4997](https://github.com/matsim-org/matsim-libs/pull/4997) | small-scale-traffic-generation | Adjust plan variants for kwm | Fix | Low | – | Results | +69 / −14 | Jun 10 |
| [#5024](https://github.com/matsim-org/matsim-libs/pull/5024) | small-scale-traffic-generation | Changes for kwm | Fix | Low | – | Output | +81 / −47 | Jun 18 |
| [#4983](https://github.com/matsim-org/matsim-libs/pull/4983) | Build & CI | bump the bag-of-cats group across 1 directory with 5 updates | Build | Low | – | Build | +5 / −5 | Jun 4 |
| [#5010](https://github.com/matsim-org/matsim-libs/pull/5010) | Build & CI | bump the bag-of-cats group across 1 directory with 13 updates | Build | Low | – | Build | +11 / −11 | Jun 12 |
| [#5020](https://github.com/matsim-org/matsim-libs/pull/5020) | Build & CI | bump the bag-of-cats group across 1 directory with 3 updates | Build | Low | – | Build | +3 / −3 | Jun 21 |
| [#5031](https://github.com/matsim-org/matsim-libs/pull/5031) | Build & CI | bump the bag-of-cats group across 1 directory with 8 updates | Build | Low | – | Build | +4 / −4 | Jun 25 |
| [#5038](https://github.com/matsim-org/matsim-libs/pull/5038) | Build & CI | bump the bag-of-cats group across 1 directory with 5 updates | Build | Low | – | Build | +3 / −3 | Jun 29 |

## Notable changes

### Travel times for non-car network modes

[#4981](https://github.com/matsim-org/matsim-libs/pull/4981) · [#5007](https://github.com/matsim-org/matsim-libs/pull/5007)

The most important change of the month for results.

- **[#4981](https://github.com/matsim-org/matsim-libs/pull/4981)** With the default `travelTimeCalculator.filterModes = false`, every network mode now gets a congested travel time. Before, network modes not listed in `analyzedModes` were given free-speed travel times, so for example trucks or bicycles on the network were routed without congestion. The regression tests were switched to the new results.
- **[#5007](https://github.com/matsim-org/matsim-libs/pull/5007)** The fallback that bound free-speed travel times to non-analyzed modes was removed. With `filterModes = true`, every routed network mode must be in `analyzedModes` or have its own travel time binding; otherwise the run warns and may fail later.

> **What to do:** Expect changed results for scenarios with network modes other than car, and recalibrate if necessary. With `filterModes = true`, list all network modes in `analyzedModes`.

### Scale factor check fixed

[#5016](https://github.com/matsim-org/matsim-libs/pull/5016)

- **[#5016](https://github.com/matsim-org/matsim-libs/pull/5016)** Since February, the global config check compared the flow capacity factor with `countsScaleFactor` itself. The counts scale factor is the inverse of the sample size (10 for a 10% sample), so runs with a counts file and correct settings were aborted. The check now compares with the inverse.

> **What to do:** If you had set `countsScaleFactor` equal to the flow capacity factor to get past the check, set it back to the inverse of the sample size.

### Core API: parking, writers, routers

[#4913](https://github.com/matsim-org/matsim-libs/pull/4913) ⚠ · [#5017](https://github.com/matsim-org/matsim-libs/pull/5017) · [#4985](https://github.com/matsim-org/matsim-libs/pull/4985) · [#5001](https://github.com/matsim-org/matsim-libs/pull/5001) · [#4986](https://github.com/matsim-org/matsim-libs/pull/4986) · [#4987](https://github.com/matsim-org/matsim-libs/pull/4987)

- **[#4913](https://github.com/matsim-org/matsim-libs/pull/4913)** The parking search parameterization moved from `org.matsim.core.mobsim.qsim.qnetsimengine.parking` to `org.matsim.contrib.parking.parkingsearchparameterization`. In the QSim, `ParkingSearchTimeCalculator` became `ArrivalTimeCalculator`, with `DefaultArrivalTime` and `ConstantArrivalTime` as implementations.
- **[#5017](https://github.com/matsim-org/matsim-libs/pull/5017)** MATSim files are written with an unsynchronized `FastBufferedWriter`. The writer handlers for config, network, population and counts take a `Writer` instead of a `BufferedWriter`, so custom handlers need adjusting.
- Router: `LeastCostPathCalculator` has an optional bounded variant with a maximum cost ([#4985](https://github.com/matsim-org/matsim-libs/pull/4985)). The CH router supports turn restrictions and accumulates network distance ([#4986](https://github.com/matsim-org/matsim-libs/pull/4986), [#4987](https://github.com/matsim-org/matsim-libs/pull/4987)) and needs less memory for static routing ([#5001](https://github.com/matsim-org/matsim-libs/pull/5001)).

> **What to do:** Code that uses the parking search parameterization needs the parking contrib and the new package.

### DRT analysis

[#5011](https://github.com/matsim-org/matsim-libs/pull/5011) · [#4995](https://github.com/matsim-org/matsim-libs/pull/4995) · [#5009](https://github.com/matsim-org/matsim-libs/pull/5009) · [#5005](https://github.com/matsim-org/matsim-libs/pull/5005)

- **[#5011](https://github.com/matsim-org/matsim-libs/pull/5011)** The DRT stops are written per mode to `output_drt_stops_<mode>.xml.gz` (before: `output_drt_Stops.xml.gz`), and the DRT dashboard reads them from there: its option `--stops-file` was replaced by `--with-stops`.
- **[#5009](https://github.com/matsim-org/matsim-libs/pull/5009)** The columns of the DRT `od.csv` are called `from_linkId` and `to_linkId` instead of `from_stop` and `to_stop`.
- DRT post-processing handles several stops on the same link ([#4995](https://github.com/matsim-org/matsim-libs/pull/4995)).

> **What to do:** Update scripts that read the DRT stops output file or the `od.csv` columns.

### Freight and commercial traffic

[#4978](https://github.com/matsim-org/matsim-libs/pull/4978) · [#4982](https://github.com/matsim-org/matsim-libs/pull/4982) · [#4998](https://github.com/matsim-org/matsim-libs/pull/4998) · [#4997](https://github.com/matsim-org/matsim-libs/pull/4997) · [#5024](https://github.com/matsim-org/matsim-libs/pull/5024) · [#5025](https://github.com/matsim-org/matsim-libs/pull/5025) · [#5000](https://github.com/matsim-org/matsim-libs/pull/5000)

- **[#4998](https://github.com/matsim-org/matsim-libs/pull/4998)** New carriers config parameter `distanceConstraintUsableRange` limits the share of the vehicle range that jsprit may plan with (default 100 percent).
- VRPs can be split and the commercial traffic model solved in parts ([#4978](https://github.com/matsim-org/matsim-libs/pull/4978), [#4982](https://github.com/matsim-org/matsim-libs/pull/4982)); plan variants, activity locations and the cutting at boundary links were improved ([#4997](https://github.com/matsim-org/matsim-libs/pull/4997), [#5024](https://github.com/matsim-org/matsim-libs/pull/5024), [#5025](https://github.com/matsim-org/matsim-libs/pull/5025)).
- **[#5000](https://github.com/matsim-org/matsim-libs/pull/5000)** The default subpopulation names moved to `org.matsim.contrib.common.conventions.vsp.SubpopulationDefaultNames`.

## Dependencies: major updates

- `org.geotools:gt-bom` 34.4 → 35.0 ([#5010](https://github.com/matsim-org/matsim-libs/pull/5010))
- `org.apache.fory:fory-core` 0.17.0 → 1.2.0 ([#5015](https://github.com/matsim-org/matsim-libs/pull/5015))
- `org.apache.fory:fory-format` 0.17.0 → 1.2.0 ([#5015](https://github.com/matsim-org/matsim-libs/pull/5015))

GeoTools moved to version 35 ([#5010](https://github.com/matsim-org/matsim-libs/pull/5010)); projects that use GeoTools classes directly should check its release notes. Fory, which serializes DSim messages, reached version 1.2 ([#5015](https://github.com/matsim-org/matsim-libs/pull/5015)).
