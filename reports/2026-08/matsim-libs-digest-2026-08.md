# matsim-libs change digest: August 2026

`main` up to `72888a8` · generated Dec 15, 2026

**34** merged PRs · **9** contributors · **+29,246 / −14,723** lines · **2** breaking changes (0 flagged)

## Highlights

- **Breaking changes:** none flagged, but two break scripts: `counts-from-bast` writes one subdirectory per aggregation, so `--output` is now a directory ([#5110](https://github.com/matsim-org/matsim-libs/pull/5110)), and the small-scale commercial traffic generation no longer accepts `--network` and `--pathOutput` ([#5103](https://github.com/matsim-org/matsim-libs/pull/5103)). Code that uses the reworked scoring accessors may need changes ([#5120](https://github.com/matsim-org/matsim-libs/pull/5120)).
- **Scoring config:** the access to scoring parameters per subpopulation was reworked in three PRs. Old accessors are deprecated, a few subpopulation-specific ones removed, and the VSP consistency check expects one scoring parameter set per subpopulation plus a default set ([#5115](https://github.com/matsim-org/matsim-libs/pull/5115), [#5116](https://github.com/matsim-org/matsim-libs/pull/5116), [#5120](https://github.com/matsim-org/matsim-libs/pull/5120)).
- **DRT:** service times, stop networks and service areas can depend on the time of day ([#5143](https://github.com/matsim-org/matsim-libs/pull/5143)); `maxWalkDistance` of non-default constraint sets now takes effect ([#5142](https://github.com/matsim-org/matsim-libs/pull/5142)).
- **Counts from BASt:** the hours were shifted by one, so observed profiles were an hour late ([#5109](https://github.com/matsim-org/matsim-libs/pull/5109)). The command now aggregates by weekday and date range and writes one subdirectory per aggregation ([#5110](https://github.com/matsim-org/matsim-libs/pull/5110)); a new command merges counts files ([#5111](https://github.com/matsim-org/matsim-libs/pull/5111)).
- **Pseudosimulation:** the contrib was revived, refactored, tested and accelerated ([#5122](https://github.com/matsim-org/matsim-libs/pull/5122)).

## All merged pull requests

| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |
|---|---|---|---|---|---|---|---:|---|
| [#5097](https://github.com/matsim-org/matsim-libs/pull/5097) | core | remove xsd validation, as not needed in this Guesser | Chore | Low | – | – | +38 / −6 | Aug 3 |
| [#5098](https://github.com/matsim-org/matsim-libs/pull/5098) | core | Expose config override handling and move application tests | Feature | Low | – | API | +243 / −121 | Aug 3 |
| [#5101](https://github.com/matsim-org/matsim-libs/pull/5101) | core | support Zstd and LZ4 in the GUI's (un)compression tools | Feature | Low | – | – | +33 / −70 | Aug 3 |
| [#5102](https://github.com/matsim-org/matsim-libs/pull/5102) | core | Improve GeoFileWriter | Feature | Low | – | Output | +67 / −29 | Aug 4 |
| [#5107](https://github.com/matsim-org/matsim-libs/pull/5107) | core | Fix String-casting of a long value. | Fix | Low | – | – | +117 / −101 | Aug 11 |
| [#5115](https://github.com/matsim-org/matsim-libs/pull/5115) | core | Clarify scoring parameter access for subpopulations | Refactoring | Low | – | API, Config | +966 / −503 | Aug 11 |
| [#5116](https://github.com/matsim-org/matsim-libs/pull/5116) | core | Make scoring consistency checks subpopulation-aware and force VSP to scoring by subpopulations | Feature | Medium | Possible | Config | +308 / −193 | Aug 11 |
| [#5120](https://github.com/matsim-org/matsim-libs/pull/5120) | core | Clarify default scoring parameter handling | Refactoring | Medium | Possible | API | +922 / −728 | Aug 12 |
| [#5134](https://github.com/matsim-org/matsim-libs/pull/5134) | core | Update error message for overwriteFiles settings to current config parameters | Fix | Low | – | – | +4 / −8 | Aug 20 |
| [#5109](https://github.com/matsim-org/matsim-libs/pull/5109) | application | write counts-from-bast hours 0 based | Fix | Medium | – | Output | +8 / −1 | Aug 7 |
| [#5110](https://github.com/matsim-org/matsim-libs/pull/5110) | application | aggregate counts-from-bast by weekday and date range, add geometries | Feature | Medium | **Yes** (not flagged) | Output, API | +11,374 / −10,816 | Aug 7 |
| [#5111](https://github.com/matsim-org/matsim-libs/pull/5111) | application | add merge-counts command | Feature | Low | – | Output | +437 / −0 | Aug 7 |
| [#5119](https://github.com/matsim-org/matsim-libs/pull/5119) | application | add coordinate and original ID to bast-counts | Feature | Low | – | Output | +5 / −3 | Aug 12 |
| [#5143](https://github.com/matsim-org/matsim-libs/pull/5143) | drt | time-dependent service regimes (service times, stop networks, service areas) | Feature | Medium | – | Config | +2,780 / −57 | Aug 28 |
| [#5142](https://github.com/matsim-org/matsim-libs/pull/5142) | dvrp | apply maxWalkDistance of the chosen constraints set | Fix | Medium | Possible | Results, API | +382 / −35 | Aug 26 |
| [#5118](https://github.com/matsim-org/matsim-libs/pull/5118) | freight | Clean up freight and SimWrapper | Fix | Low | – | – | +17 / −5 | Aug 11 |
| [#5122](https://github.com/matsim-org/matsim-libs/pull/5122) | pseudosimulation | Rehabilitate, test, refactor, and accelerate pseudosimulation | Refactoring | Medium | Possible | API, Config | +10,505 / −1,733 | Aug 31 |
| [#5123](https://github.com/matsim-org/matsim-libs/pull/5123) | sbb-extensions | pt skim normalization and documentation | Fix | Low | – | Output | +56 / −10 | Aug 13 |
| [#5103](https://github.com/matsim-org/matsim-libs/pull/5103) | small-scale-traffic-generation | Updates for small scale commercial traffic | Refactoring | Medium | **Yes** (not flagged) | API | +852 / −248 | Aug 10 |
| [#5124](https://github.com/matsim-org/matsim-libs/pull/5124) | small-scale-traffic-generation | set method to public | Chore | Low | – | – | +1 / −1 | Aug 13 |
| [#5125](https://github.com/matsim-org/matsim-libs/pull/5125) | small-scale-traffic-generation | update loop to include fallback slack | Fix | Low | – | – | +80 / −14 | Aug 14 |
| [#5139](https://github.com/matsim-org/matsim-libs/pull/5139) | small-scale-traffic-generation | fix subpopulation detection by adding service subpopulation | Fix | Low | – | – | +1 / −1 | Aug 25 |
| [#5094](https://github.com/matsim-org/matsim-libs/pull/5094) | Build & CI | bump github/codeql-action in the github-actions group | Build | Low | – | Build | +3 / −3 | Aug 3 |
| [#5095](https://github.com/matsim-org/matsim-libs/pull/5095) | Build & CI | bump org.apache.httpcomponents.client5:httpclient5 | Build | Low | – | Build | +2 / −2 | Aug 3 |
| [#5096](https://github.com/matsim-org/matsim-libs/pull/5096) | Build & CI | bump fory.version from 1.4.0 to 1.5.0 | Build | Low | – | Build | +1 / −1 | Aug 3 |
| [#5100](https://github.com/matsim-org/matsim-libs/pull/5100) | Build & CI | bump software.amazon.awssdk:bom in the bag-of-cats group | Build | Low | – | Build | +1 / −1 | Aug 4 |
| [#5099](https://github.com/matsim-org/matsim-libs/pull/5099) | Build & CI | bump github/codeql-action in the github-actions group | Build | Low | – | Build | +3 / −3 | Aug 6 |
| [#5104](https://github.com/matsim-org/matsim-libs/pull/5104) | Build & CI | bump software.amazon.awssdk:bom in the bag-of-cats group | Build | Low | – | Build | +1 / −1 | Aug 6 |
| [#5113](https://github.com/matsim-org/matsim-libs/pull/5113) | Build & CI | bump fory.version from 1.5.0 to 1.6.0 | Build | Low | – | Build | +1 / −1 | Aug 8 |
| [#5112](https://github.com/matsim-org/matsim-libs/pull/5112) | Build & CI | bump the bag-of-cats group with 2 updates | Build | Low | – | Build | +2 / −2 | Aug 8 |
| [#5108](https://github.com/matsim-org/matsim-libs/pull/5108) | Build & CI | bump github/codeql-action | Build | Low | – | Build | +3 / −3 | Aug 8 |
| [#5117](https://github.com/matsim-org/matsim-libs/pull/5117) | Build & CI | bump the bag-of-cats group across 1 directory with 10 updates | Build | Low | – | Build | +8 / −8 | Aug 11 |
| [#5127](https://github.com/matsim-org/matsim-libs/pull/5127) | Build & CI | bump fory.version from 1.6.0 to 1.6.1 | Build | Low | – | Build | +1 / −1 | Aug 18 |
| [#5138](https://github.com/matsim-org/matsim-libs/pull/5138) | Build & CI | bump the bag-of-cats group across 1 directory with 14 updates | Build | Low | – | Build | +24 / −14 | Aug 25 |

## Notable changes

### Scoring parameters per subpopulation

[#5115](https://github.com/matsim-org/matsim-libs/pull/5115) · [#5116](https://github.com/matsim-org/matsim-libs/pull/5116) · [#5120](https://github.com/matsim-org/matsim-libs/pull/5120)

One topic in three PRs, all about how scoring parameter sets for subpopulations are created and read.

- **[#5115](https://github.com/matsim-org/matsim-libs/pull/5115)** New accessors make clear when default values apply, for example `getModeParams()` instead of `getModes()` and `getAllScoringParameterSetsPerSubpopulation()` instead of `getScoringParametersPerSubpopulation()`. The old methods remain, deprecated.
- **[#5116](https://github.com/matsim-org/matsim-libs/pull/5116)** Scoring consistency checks look at each subpopulation. The VSP check reports a problem if there is only one scoring parameter set, or none per subpopulation; with `vspDefaultsCheckingLevel = abort` such configs stop the run.
- **[#5120](https://github.com/matsim-org/matsim-libs/pull/5120)** The subpopulation-specific shortcuts `getMarginalUtilityOfMoney(String)` and `getMarginalUtlOfWaiting_utils_hr(String)` were removed; the values are read from the parameter set of the subpopulation.

> **What to do:** Replace deprecated scoring accessors. Setups that use VSP checking at level abort need one scoring parameter set per subpopulation and a default set.

### DRT: time-dependent service and walk distances

[#5143](https://github.com/matsim-org/matsim-libs/pull/5143) · [#5142](https://github.com/matsim-org/matsim-libs/pull/5142)

- **[#5143](https://github.com/matsim-org/matsim-libs/pull/5143)** New repeatable parameter set `serviceConfiguration` (in `serviceConfigurations`) defines time windows in which the service can be booked, optionally with its own stop network and service area. Outside all windows the DRT route is empty and the trip falls back to walking.
- **[#5142](https://github.com/matsim-org/matsim-libs/pull/5142)** `maxWalkDistance` of the constraint set chosen for a trip is applied; before, only the default set counted. `AccessEgressFacilityFinder.findFacilities(…)` receives the whole routing request.

### Counts from BASt

[#5109](https://github.com/matsim-org/matsim-libs/pull/5109) · [#5110](https://github.com/matsim-org/matsim-libs/pull/5110) ⚠ · [#5111](https://github.com/matsim-org/matsim-libs/pull/5111) · [#5119](https://github.com/matsim-org/matsim-libs/pull/5119)

- **[#5109](https://github.com/matsim-org/matsim-libs/pull/5109)** BASt numbers hours 1 to 24; the command now stores them as hours 0 to 23. Before, the profiles were shifted by one hour, which also affected count comparisons.
- **[#5110](https://github.com/matsim-org/matsim-libs/pull/5110)** The command aggregates by weekday and date range, can use link geometries to match stations, and `--output` is now a directory with one subdirectory per aggregation.
- A new `merge-counts` command combines several counts files ([#5111](https://github.com/matsim-org/matsim-libs/pull/5111)); the BASt counts carry coordinates and original station IDs ([#5119](https://github.com/matsim-org/matsim-libs/pull/5119)).

> **What to do:** Recreate counts from BASt data and adjust scripts to the new output directory.

### Pseudosimulation

[#5122](https://github.com/matsim-org/matsim-libs/pull/5122)

- **[#5122](https://github.com/matsim-org/matsim-libs/pull/5122)** The pseudosimulation contrib was rehabilitated: a test suite and quality checks were added, the master/slave code was split into smaller classes and the simulation was accelerated.

### Commercial traffic

[#5103](https://github.com/matsim-org/matsim-libs/pull/5103) ⚠

- **[#5103](https://github.com/matsim-org/matsim-libs/pull/5103)** The small-scale commercial traffic generation uses builders instead of several constructors and simplifies its command-line handling: the options `--network` and `--pathOutput` are gone, and the output directory comes from the config.

> **What to do:** Remove `--network` and `--pathOutput` from calls of the small-scale commercial traffic generation; network and output directory come from the config.
