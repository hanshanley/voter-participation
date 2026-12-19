# Complete analysis downloads

## Switching vs stay-home: all 50 states and DC

[National county model, current version](../data/switching-analysis/20261217-national-05/) (population dated to
each election day; registered party in NC, LA, MD and CO; 2026 exit-poll checks in 45 states; earlier versions
[04](../data/switching-analysis/20261217-national-04/), [03](../data/switching-analysis/20261217-national-03/),
[02](../data/switching-analysis/20261217-national-02/) and [01](../data/switching-analysis/20261217-national-01/)):
turnout and two-party vote choice for 40 groups (race x age x college degree) in 3,098 county units, fitted to 2022
and 2026 county results and anchored to CPS 2022 and CES 2022. Who voted explains about 28% (26-33%) of the
+15.0-point swing, and 28-33% across three ways of dating the population; vote choice within groups about 72%.
Differential turnout helped Democrats in every state, most in Louisiana, Alabama and Mississippi. Includes state,
group and county tables, validation against official NC and LA counts, a 2024 pseudo-test, a county map and the
complete ZIP (pinned inputs, code, tests, offline `reproduce.py`) as a GitHub release asset.

## Switching vs stay-home: North Carolina hierarchical model

[NC model](../data/switching-analysis/20261217-nc-model-01/): precinct Senate results
modeled on who voted by registered party x race x age in 2022 and 2026, validated
on held-out counties. Turnout mix explains +9.3 points (8.6-9.9) of the +22.7-point
swing; within-group vote choice +13.4. Includes 36 group vote shares, 1,033 precinct
splits, four sensitivity variants and a CES 2022 check. Complete ZIP (pinned inputs,
CES weighted cells, code, tests, offline `reproduce.py`) is a GitHub release asset.

## Switching vs stay-home: turnout by registered party in five states

[Five-state analysis](../data/switching-analysis/20261217-states-01/): official
2022 and 2026 counts of who voted by registered party in Colorado, Kentucky,
Louisiana, Maryland and North Carolina, the only states publishing both years.
Registered Democrats gained turnout ground on Republicans in all five. Turnout
composition explains about 23-47% of the Democratic swing in CO, MD and NC and
about none in KY and LA. Complete ZIP (pinned inputs, CES weighted cells, code,
tests, offline `reproduce.py`) is in the folder.

## Switching vs stay-home: North Carolina pilot analysis

[NC pilot analysis, current version](../data/switching-analysis/20261217-02/) adds a CES 2022
validated-voter counterfactual (turnout composition: +4.9 points by party and age,
+7.2 by party) to the [first version](../data/switching-analysis/20261217-01/): observed turnout by
registered party for 2022, 2024 and 2026, a composition counterfactual for the
2022-to-2026 Senate swing, and a precinct ecological-inference backtest that
failed against Pew's verified panel (published as not reliable). The complete
ZIP is a [release asset](https://github.com/hanshanley/voter-participation/releases/tag/switching-analysis-20261217-02)
with pinned inputs, code, tests and an offline `reproduce.py`.

## Switching vs stay-home data, first batch

[North Carolina pilot and Pew benchmarks](../data/switching-data/20261217-01/):
public aggregate NC precinct results, credited-voter and registration statistics
for 2022, 2024 and 2026, 2022/2024 boundaries, and Pew's 2022 validated-voter
figures. The 89,054,058-byte complete ZIP (SHA256
`873112abdc0f7fc3f50e81bbe78e59e3492ff5b32475934c80b12367a9ace2b5`) is a
[release asset](https://github.com/hanshanley/voter-participation/releases/tag/switching-data-20261217-01)
with all 20 originals, code, tests and an offline `reproduce.py`. These are data,
not switching estimates.

## 2026 corrected group participation (current)

[Complete corrected release](../data/participation2026-corrected/20261216-01/)
supersedes the December 10 point estimates without replacing them. Rates are now
calibrated to UF 2026 ballots and divided by UF's own 2026 eligible population
for each state (249,372,732 people), not the smaller 2024 CPS civilian-citizen
frame (236,138,219). Country rates fall about 2.5-3 points, e.g. ages 18-24
from 27.8% to 25.4%. Each row also has an evidence tier: state values with
fewer than 30 cases, and CES religion nonresponse, are withheld rather than
reported, while their modeled values stay in the full query. The 28,895,078-byte
complete ZIP (SHA256 `58dfdcf8fc91d0b7a77db023812104514c9d1bd838aa62f8db3c2b44a3d87758`)
contains pinned inputs, code, tests and all results; `python3.12 reproduce.py`
rebuilds everything offline and proves the old frame still reproduces the
previous release exactly.

## 2026 population references and survival diagnostics

[Complete reference-comparison release](https://github.com/hanshanley/voter-participation/releases/tag/participation2026-population-20261210).
The61-member26,157,086-byte complete ZIP has SHA256
`e807ccc499367311df2def4c0293c5b80618bfe820e83a1ee861d52b594f7fa7`.
It includes the whole2026primary predecessor, all2,184new alternatives,
3,672historical predictions/36scores/153state decisions/52scope decisions,
all2,496coarse age-reference cells, all505native life-table rows and full
five CDC PDF/XLSXpairs. Every one of thesix CSVsets is also separately
downloadable as lossless gzip, not metadata. The older2019period experiment
retains its complete implementation/input deltas/results. Extract and open
index.html; `python reproduce.py` under CPython3.12verifies7focused tests,
all7primary and7older sensitivity outputs, native XLSXcells and the reader
byte-for-byte, with zero external operations. Original points/live defaults
are preserved; these are conditional population-reference scenarios.

## 2026 primary country/state demographic participation estimates

[Complete release and offline reader](https://github.com/hanshanley/voter-participation/releases/tag/participation2026-primary-20261210).
The19-member15,693,233-byte complete ZIP has SHA256
`97dd629ec17850bf9e3837dd2a5b4bcf5eca89a88abd15758d17c3963f6c6e7e`.
It includes all1,768explicit2026model rows,225current-source religion comparisons,
20NCstate record fractions,52complete scope decisions, all73native source tables,
the full49,798-row NC source query and the ENTIRE accepted pooling predecessor.
Allfour new CSVs are additionally available as complete lossless gzip downloads.
Extract and open index.html; CPython3.12 `python reproduce.py` recalculates allfive
outputs and the reader with no external operations, preserving legacy reader bytes.
These are conditional participation estimates, not party choice or measured group
turnout. No live website default or old download is replaced.

## November 18: Virginia automatic models and Oregon evidence verified live

Thirteen House states now update all nine variants: 117 frames, up from 12/108; 20 formerly qualified states remain frozen. Oregon's six contests/20 candidates refresh automatically but retain their explicit write-in/model hold. Virginia supplies 11 reconciled contests/47 candidates. Actual hosted revision delivery, 22+171 public/offline outputs, unchanged no-op and 288 production model values pass. Participation coverage does not increase; 259 district comparisons and Senate reader/export agreement 28/28 remain. [Complete numerical handoff, sources, downloads and commands](../data/participation-access/20261118-or-va-automatic-models-01/REPORT.md). Two additional CO comparisons remain prepared, not deployed. Earlier coverage snapshots below are historical.

## November 18: RI and PA automatic models verified live

Twelve House states now update 108 existing variant frames automatically; 21 formerly qualified states remain frozen. All 171 public outputs reproduce offline; actual unchanged run 44389935936 preserves the data/runtime and starts zero site builds. PA adds 36,310 candidate votes, not participation observations. 259 district comparisons and Senate reader/export agreement 28/28 remain live; the two additional CO comparisons require undeployed reader support. [Complete numerical handoff, downloads, commands and remaining dependencies](../data/participation-access/20261118-ri-pa-automatic-models-01/REPORT.md). Earlier coverage snapshots below remain historical.

## November 18 complete immutable downloads

- [Complete analytical packet](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-0ae8bf1bb1400699808f9eab3f16fda40f9c9dfe7903ad18850f7a4cdbeb7cd0/complete-analysis.zip): 305,697,376 bytes; SHA256 `7f9f3e49b7a190a8d9a65bc76194847dc12dca133c4f55bb48ab395f5d818046`; all 171 numerical outputs.
- [Complete selected source](https://raw.githubusercontent.com/hanshanley/voter-participation/9590fde995d1a8e6b7a75f97b8d08490492ec6c6/snapshots/2d0961ef07b6235ac89c89b2424a23bd62da3e76dcce3e226e545d5fcdd01bdb/complete-results.zip): 61,323,541 bytes; SHA256 `fe7ff4a7446549355bd975de313c1fafc26e4558ed06cf635797016a26bb0f1c`; 22 offline outputs.
- [Complete Census display geography](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-district-geography-20261118-02/complete-analysis.zip): 84,131,767 bytes; SHA256 `7cd27f414ec1ec4f701dca83d8f06fd124e49e1ebd02a124728d6d2da08399cb`; 100 whole original archives, 876 records, all 435 voting districts plus three unassigned areas, code, tests, queries and four reproduced outputs.

The analytical packet includes the complete selected source, actual preceding rolling seed, retained scientific predecessors, permitted fitted/synthetic aggregates, complete candidate/category/boundary decisions and every numerical output. Private respondents are not redistributed or refitted. These are full query-set downloads, not metadata substitutes.

[Complete handoff, figures and exact replay commands](../data/participation-access/20261118-complete-automatic-products-02/REPORT.md); [all output hashes and current coverage](../data/participation-access/20261118-complete-automatic-products-02/coverage-and-downloads.json). Earlier downloads remain valid historical versions, not the current snapshot.

## Current automatic partial Senate scenarios: Alabama and New Mexico

The existing hourly pipeline now reconditions two reviewed D/R-only partial Senate scenarios, each across nine assumptions. New Mexico is newly supported using retained FEC identity evidence; Alabama's numerical model is unchanged. This is not a new source acquisition, empirical Senate respondent fit, strict legacy-model refresh or participation observation. Historical Other remains observed; current unreported Other remains unknown.

New Mexico's reported margin change is 20.24898688 pp. Its conditional contributions are switching 4.07369090, modeled nonparticipation 11.18928937, entry 4.60949800 and Other-choice 0.37650861 pp. These are transported synthetic-prior scenarios, not measured behavior or causal explanations. Nine-assumption ranges are not confidence intervals. The model retains its actual native source clock `2026-11-11T16:39:16.795+00:00`. Controlled D+7 and D-13 revisions propagate through all nine scenarios; failed or incompatible revisions preserve last-good results and their own clocks. An actual hosted unchanged no-op is accepted.

Current returns remain 435 refreshed House/zero retained and 35 refreshed Senate; seven automatic House states/63 variant frames, 26 formerly qualified frozen House states; 259 qualified districts, 32 House states and 28 Senate comparisons. The deployed Senate reader still supports 25; tested source supports 28. Maine county and optional Senate reader patches are published and tested, not deployed. No Pages build was requested. Participation remains 36,561 source observations (36,372 reported), 4,857 compatible rate frames in 23 jurisdictions/eight statewide frames, and 671 supported modeled demographic cells out of 1,530 queries. These are source appearances/frames, not unique people or complete local coverage. No participation observations are added by this Senate batch.

[Complete current analytical packet](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-1364db054b24734bc2b8406eca039e8e3c002914a4ff3834eb76a7fc2a3e53de/complete-analysis.zip), 304,421,522 bytes; SHA256 `163d9d99190b9bb72629e83c6bea182d31ae480fce7d536c7a557ad2fd300fd6`. All 161 outputs reproduce offline and match actual public bodies; all 88 count/native bodies and 23 House outputs remain exact. The archive contains complete selected sources, the complete original science, both review versions and fixtures, FEC evidence, actual preceding rolling seed, 26 decisions, 18 scenario fits, all numerical queries, code and tests. No metadata-only replacement.

[Numerical evidence](../data/participation-access/20261117-senate-partial-02/observations.json), [acceptance](../data/participation-access/20261117-senate-partial-02/acceptance.json) and [coverage/downloads](../data/participation-access/20261117-senate-partial-02/coverage-and-downloads.json). Remaining holds require the specific evidence listed there; documenting them does not resolve them or complete the overall project. Earlier dated sections below are historical.

## Current separately versioned Senate partial scenario

The existing hourly source-to-analysis pipeline now supports one reviewed Alabama Senate D/R-only partial scenario across nine assumptions. This is a new conditional numerical product from retained evidence, not a fresh source acquisition, empirical Senate respondent model, strict legacy-model refresh or participation observation. Current unreported Other/write-ins remain unknown; historical Other remains observed. President/House synthetic associations are disclosed transported priors, not Senate fitting. No measured staying-home, first-time-voter, causal or local allocation is claimed.

Alabama's reported margin change is 10.96843457 pp. The four contributions and all nine assumption fits are in the complete downloads. Actual model source clock: `2026-11-10T21:59:55.308+00:00`. A failed or incompatible revision retains this model's own clock and last-good result. Controlled upward/downward revisions and an actual hosted unchanged no-op are accepted.

Returns remain 435 refreshed House/zero retained and 35 refreshed Senate; seven automatic House states/63 variant frames; 26 formerly qualified House states remain frozen. Qualified comparisons remain 259 districts, 32 House states and 28 Senate contests. The live Senate reader still shows 25; the tested source patch supports 28. The new optional panel, Senate fix and Maine partial-county fix are published but undeployed. No Pages deployment was requested. Participation coverage does not increase in this batch: 36,561 source observations (36,372 reported), 4,857 compatible rate frames across 23 jurisdictions including eight statewide frames, and 671 supported modeled demographic cells out of 1,530 queries. These are source frames, not unique people or complete local coverage.

[Complete current analytical packet](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-e7a8cddafaa79c3194f75aa3065f0b316f58aca8d2d2fd2737a98a3794f37eb0/complete-analysis.zip): 303,169,696 bytes; SHA256 `b31b2cd5205d1e090a63fe45f6869ad8224bb3f1a330aa23ca9169a520a3b3b7`. All 161 outputs reproduce offline and match actual public bodies; all 88 count/native files and 23 House outputs remain byte-identical. The packet contains the complete selected source, complete original scientific archive, actual preceding rolling seed, all 26 decisions, nine scenarios, cells, code and tests.

Full [numerical evidence](../data/participation-access/20261117-senate-partial-01/observations.json), [acceptance](../data/participation-access/20261117-senate-partial-01/acceptance.json) and [coverage/downloads](../data/participation-access/20261117-senate-partial-01/coverage-and-downloads.json). The overall project remains open; earlier dated sections below are historical.

## Current complete immutable packages

- [Complete source/query package](https://raw.githubusercontent.com/hanshanley/voter-participation/254c986e1e8035dbb879209946aa035d89cf53ad/snapshots/9aab983ff3fcf686677dba0bc02a327931830eb8a864d44eda5f9d3c38d5febd/complete-results.zip): 61,229,122 bytes; SHA256 `be0122b63c73e81ada6660b4bdba89ac923cfc6a0dff3924088f465a033214df`; 22 offline outputs.
- [Complete analytical package](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-6a4c35f8998b6a4ad7e168c22334e33e2419e7947aa6765fb560cf42a4a7c46e/complete-analysis.zip): 287,879,349 bytes; SHA256 `ba89eca711d227701fd076efb4a3b6e72d0eb55125c5dfaca81127129799a4b0`; 153 offline outputs.

The analytical package contains the entire selected source package, actual preceding rolling seed, historical inputs, reviewed identities/categories/geography, code/tests and every numerical query. Earlier complete downloads below are preserved.

## November 16 reviewed automatic analytical handoff

Actual hosted source **43920096796**, data-only consumer **43933156698**, and identical-input no-op **43933995521** are accepted. **435 House / 35 Senate** races refresh through the existing hourly bulk system. Recorded qualification is **32 House states / 28 Senate contests**, versus 32/24; the unchanged deployed reader badges 25 Senate comparisons and retains explicit reader-limit explanations for FL/OH/GA. All 28 are qualified in full CSV/query exports.

**AR/TN/VT automatically recondition all nine accepted model variants** when compatible counts change; the delivered release numerically changes AR/TN. The final replay/display repair preserves all 450 already-published state/variant numerical results. A diagnosed missing per-family endpoint receipt is also repaired: the unchanged strict live loader now accepts the fresh conditional models instead of falling back to embedded older estimates. Unchanged rolling runs preserve the actual last numerical endpoint's receipt. A subsequent physical screenshot review exposed equal array-valued clocks being rejected by the sensitivity reader. The compact exports now use matching literal clock strings; all full scientific results and original clocks are unchanged. Fresh nine-variant ranges are verified in the unchanged live reader, not merely present in a manifest. The other 30 formerly qualified states remain explicitly dated frozen results, alongside all 17 original scientific holds. Every old candidate record remains. All 435 district comparisons remain raw/boundary-held; Senate models lack a reviewed seat/stage/source-to-prior bridge. Candidate totals supply no new turnout denominator. No respondent refit, Pages deployment or assistant continuation is used.

For example, the original ridge Tennessee model now uses D **896,349** / R **1,095,895**, rather than 903,874 / 1,088,370. Its same-office D-minus-R margin change moves **22.417948 to 21.662519 pp**; modeled switching moves **8.908411 to 8.620090 pp**, and modeled net participation **12.351412 to 11.923061 pp**. These are conditional model components, not observed individual behavior. Full-precision before/after counts and points for all nine variants are included in the coverage/download record.

[Full coverage and 15 complete exports](../data/participation-access/20261116-congressional-analytical-handoff-01/coverage-and-downloads.json), [hosted/offline acceptance](../data/participation-access/20261116-congressional-analytical-handoff-01/acceptance.json), and [production verification](../data/participation-access/20261116-congressional-analytical-handoff-01/production-acceptance.json).

[Complete immutable runtime](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/complete-analysis.zip)

- [congressional/analytical-review.json.gz](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/analytical-review.json.gz) (279,617 bytes).
- [congressional/conditional-results.json.gz](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/conditional-results.json.gz) (11,755,276 bytes).
- [congressional/congress-analytical-decisions.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-analytical-decisions.csv) (225,014 bytes).
- [congressional/congress-candidate-crosswalk.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-candidate-crosswalk.csv) (570,413 bytes).
- [congressional/congress-candidates.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-candidates.csv) (462,725 bytes).
- [congressional/congress-comparisons.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-comparisons.csv) (1,039,224 bytes).
- [congressional/congress-coverage.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-coverage.csv) (80,804 bytes).
- [congressional/congress-house-states.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-house-states.csv) (80,709 bytes).
- [congressional/congress-race-analytical-decisions.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-race-analytical-decisions.csv) (63,224 bytes).
- [congressional/congress-races.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-races.csv) (257,006 bytes).
- [congressional/congress-scientific-eligibility.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/congress-scientific-eligibility.csv) (129,857 bytes).
- [congressional/queries.json.gz](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/queries.json.gz) (12,391,719 bytes).
- [congressional/results.json.gz](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/results.json.gz) (336,122 bytes).
- [congressional/senate-historical-candidates.csv](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/senate-historical-candidates.csv) (86,787 bytes).
- [congressional/senate-historical-queries.json.gz](https://raw.githubusercontent.com/hanshanley/margin_of_error/e78306df8f133d84a116cca99b6c103850a2b353/automatic/versions/f54bc0588c86a6786ca2ee8efc4279d514a4738789617289418ea5918e8bb29a/congressional/senate-historical-queries.json.gz) (81,343 bytes).

The existing query link includes all nine complete conditional results, the full crosswalk/policy, all race/state decisions and official seat references.

[Overview](../README.md) | [Methods](../METHODOLOGY.md) |
[Reproduce](REPRODUCING.md) | [Source ledger](../SOURCES.md)

Choose a package by the question it answers. **Each ZIP contains the complete
permitted sufficient inputs, code, tests, queries and results**, not a metadata-only
inventory. Coverage and exclusions remain in its full queries. Separate packages
are not automatically compatible populations.

## Automatic House and Senate results

The [existing explorer](https://www.themarginoferror.com/voter-participation/)'s
Swings view includes the closed **Current nationwide
House and Senate returns** disclosure. Both actual hosted collections discovered
and freshly refreshed **435 House and 35 Senate contests**, with zero retained
or unavailable races. Senate has 33 regular contests and two separate special
contests. Candidate selections are not ballots, participants or demographic
turnout denominators.

The pinned delivery below was checked **November 16, 2026 at
14:13:57.249501 UTC**. This is collection time: every contest's native count
clock, freshness and literal parties are retained separately in the full tables.
Hourly live links advance automatically; these immutable links do not.

- [Complete reproducible runtime](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/complete-analysis.zip):
  **213,908,118 bytes**, SHA256
  `d9fb234a9f526213d6719059f1539547b63b8784177434f1c4daed1abc8acff1`.
  Includes the entire source package, actual preceding rolling seed, previous
  election inputs, code, tests and **139 complete outputs**.
- [Complete source-query package](https://raw.githubusercontent.com/hanshanley/voter-participation/95162cc9a557385b92d782a6481dcb1c74081fee/snapshots/f74a9ee0c9dee132159137d29dcacdc2d86a09e2b8974f22f12b087f07a59a96/complete-results.zip):
  **58,388,206 bytes**, SHA256
  `32acf26d3cc904e6133dc67ffd070bb7bb07dc8ce752dbe613937e86ca99426d`.
  Includes **18 complete reproducible source outputs**, not just receipts.

| Complete CSV/query | Bytes |
| --- | ---: |
| [Every race, total and source date](https://raw.githubusercontent.com/hanshanley/margin_of_error/dd121c9b61de6476bafc7f228b4e63d4bd0a81e5/automatic/versions/196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/congressional/congress-races.csv) | 257,017 |
| [Every candidate, literal party and count](https://raw.githubusercontent.com/hanshanley/margin_of_error/dd121c9b61de6476bafc7f228b4e63d4bd0a81e5/automatic/versions/196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/congressional/congress-candidates.csv) | 462,725 |
| [Every coverage and freshness decision](https://raw.githubusercontent.com/hanshanley/margin_of_error/dd121c9b61de6476bafc7f228b4e63d4bd0a81e5/automatic/versions/196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/congressional/congress-coverage.csv) | 80,804 |
| [All raw and qualified comparisons](https://raw.githubusercontent.com/hanshanley/margin_of_error/dd121c9b61de6476bafc7f228b4e63d4bd0a81e5/automatic/versions/196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/congressional/congress-comparisons.csv) | 963,252 |
| [All statewide House comparisons](https://raw.githubusercontent.com/hanshanley/margin_of_error/dd121c9b61de6476bafc7f228b4e63d4bd0a81e5/automatic/versions/196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/congressional/congress-house-states.csv) | 80,710 |
| [Complete current and previous queries, JSON gzip](https://raw.githubusercontent.com/hanshanley/margin_of_error/dd121c9b61de6476bafc7f228b4e63d4bd0a81e5/automatic/versions/196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/congressional/queries.json.gz) | 206,916 |
| [Complete normalized results, JSON gzip](https://raw.githubusercontent.com/hanshanley/margin_of_error/dd121c9b61de6476bafc7f228b4e63d4bd0a81e5/automatic/versions/196439d64a8f5698573457948a2c8650497a83a6d50c0b380949ae31957caae5/congressional/results.json.gz) | 186,064 |

There are **32 qualified statewide House comparisons** and **24 qualified
same-seat Senate comparisons**. Eighteen House state and eleven Senate holds
retain their exact candidate-coverage, stage, same-seat baseline or RCV reasons.
All 435 district raw source-ID comparisons remain inspectable but
boundary-held; matching district numbers are not a cross-year boundary review.
Unopposed races, independents, aggregate Other and unknown counts are not
silently converted into ordinary two-party contests.

The second live batch changed 27 candidate counts in 14 House races and six
further race clocks, and reached the actual production consumer. A separate
identical-input hosted runtime rerun was a genuine unchanged no-op. Controlled
House decreases and Senate increases also propagated through all seven exports
and the actual consumer validator; those controlled tests are not live returns.
[Coverage, every comparison decision and file hashes](../data/participation-access/20261116-congressional-automatic-01/coverage-and-downloads.json),
[hosted/offline acceptance](../data/participation-access/20261116-congressional-automatic-01/acceptance.json)
and [production acceptance](../data/participation-access/20261116-congressional-automatic-01/production-acceptance.json)
distinguish these proofs.

Existing participation numerics, fitted explanations, the scientific 33/17
House eligibility mask and 34 registration scenarios are preserved. Updating
behavioral mechanisms requires a reviewed candidate/provider/source-frame
bridge to those scientific inputs, not merely new candidate counts.
No statewide estimate is allocated to districts or precincts.

Without JavaScript, the page retains its specifically dated
[first accepted congressional archive](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-a0e36c10c6600463bb6a76c47c081f000bc4e82167752f2e68bfb09e13743247/complete-analysis.zip)
(November 16, 2026, 13:57 UTC); it does not pretend that saved release is the
latest live table. All older complete downloads below remain available.
[Offline reproduction commands](REPRODUCING.md#automatic-house-and-senate-results).

## Integrated supported analytical release

The automatic runtime's complete archive now includes a `release/` directory:
administrative observations and compatible rates; unchanged complete historical
survey queries and separate early source-point populations; separately labeled
2026 modeled demographic participation; raw and qualified House state comparisons;
435 raw district source-ID comparisons; conditional model mechanisms and
demographic contributions; and every eligibility, source-disposition and
source-to-analysis update decision. CSV bodies are gzip-compressed; the
`coverage-and-eligibility.json` query supplies their exact pins and coverage.
The existing 35 Senate and 28 governor source snapshots are included separately
with their counts, literal source qualifications, clocks and complete model
queries. Their 54 available endpoint-constrained scenarios retain their original
frozen inputs and assumptions; this export is not a fresh retrieval or a new
comparison qualification.

Modeled switching, exit, entry/return, Other and unresolved terms reconcile on
the stated D-minus-R margin scale. Residuals are explicit. Numerator/denominator
accounting is an alternative partition, not extra additive mechanisms.
Separate demographic dimensions are not additive to one another.
Held prior-only model scenarios are not explanations of observed electoral change.
District IDs alone do not qualify cross-year boundaries or RCV rounds.
Native source clocks remain distinct from collection time; statewide survey
estimates are never allocated to local geography.

Versioned decisions in `data/results-intake/reviewed-eligibility.json` review
all 17 House holds and all 51 registration dispositions. The evidence resolves
none of those specific holds: 33 comparisons and 34 registration scenarios
across 31 states remain supported under their existing assumptions, not because
the old totals were treated as targets. Old seeds and downloads are preserved.

### Accepted pinned release and complete downloads

The preserved pre-congressional release uses runtime `9c7117fb` / source
`30bb6e95`. The
[complete numerical archive](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/complete-analysis.zip)
is **211,490,506 bytes**, SHA256
`a28afede6d91c1f3502bfe22e4f7e7ae582a657ac8139fe5db641ee40a45c767`.
It includes the complete
[source-query archive](https://raw.githubusercontent.com/hanshanley/voter-participation/de231e7f0615296d898e069aa0f3708d329d256f/snapshots/30bb6e9509fedd1c6daf76402812e7bca735b6c5762de168d68a0289f43fd864/complete-results.zip)
(57,917,508 bytes), permitted inputs, all code/tests and every complete
query/result. All **132 runtime outputs** and **14 source outputs** reproduce
offline without network access; their public bodies were verified.
The [coverage/download descriptor](../data/participation-access/20261116-supported-analytical-release-01/coverage-and-downloads.json)
contains exact per-file hashes, native dates/qualification conventions and
coverage. It supplements these full datasets; it does not replace them.

| Complete CSV/query | Compressed bytes |
| --- | ---: |
| [Administrative participation and compatible fractions](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/participation-administrative.csv.gz) | 1,438,439 |
| [Historical survey rates](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/participation-historical-survey.csv.gz) | 106,483 |
| [2022/2024 state-demographic participation](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/participation-historical-state-demographics.csv.gz) | 396,112 |
| [2026 modeled demographic participation](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/participation-modeled-demographics-2026.csv.gz) | 97,304 |
| [Raw and qualified House state electoral comparisons](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/electoral-recorded-and-qualified.csv.gz) | 7,906 |
| [435 raw district source-ID comparisons](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/electoral-recorded-districts.csv.gz) | 43,966 |
| [Conditional state explanations and residuals](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/modeled-explanations.csv.gz) | 119,600 |
| [Conditional demographic explanations](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/modeled-demographic-explanations.csv.gz) | 1,973,765 |
| [All House eligibility decisions](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/house-eligibility-decisions.csv.gz) | 5,970 |
| [All registration-control decisions](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/registration-control-decisions.csv.gz) | 5,057 |
| [House/control update decisions](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/house-and-control-update-decisions.csv.gz) | 3,028 |
| [All 19 scoped source dispositions](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/scoped-source-dispositions.csv.gz) | 3,849 |
| [Source-to-analysis effects and exact prerequisites](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/source-to-analysis-effects.csv.gz) | 98,820 |
| [Frozen Senate/governor counts and mechanisms](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/existing-senate-governor-counts-and-mechanisms.csv.gz) | 20,251 |
| [Frozen Senate/governor complete queries](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/existing-senate-governor-complete-queries.json.gz) | 62,786 |
| [1996 complete source-point queries](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/historical-1996-complete-points.json.gz) | 237,645 |
| [1998 complete source-point queries](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/historical-1998-complete-points.json.gz) | 91,850 |
| [2002 complete source-point queries](https://raw.githubusercontent.com/hanshanley/margin_of_error/52b29715f3d9dcedb0630cf0a296d4e462538af3/automatic/versions/9c7117fb5fca4854ea05a1adb432c0beac04d8dc4772f6ba03721f5f17634288/release/historical-2002-complete-points.json.gz) | 74,458 |

Coverage is 36,561 administrative source observations with 4,857 compatible
fractions in 23 jurisdictions, including eight statewide fractions; 50 raw
House state comparisons with 33 qualified/17 held; and 297 qualified
explanations across nine existing model variants. There are 671 supported
2026 demographic participation cells out of 1,530 queries, not observed
turnout; 13,156 historical survey cells and 1,734 state-demographic queries
remain complete. Repeated frames, modes, model variants and demographic
dimensions are not independent/additive populations. Raw district source IDs
do not establish compatible boundaries. All dates remain source-specific,
including explicitly missing clocks; model build time is not a count clock.
The [release acceptance](../data/participation-access/20261116-supported-analytical-release-01/acceptance.json)
records the original failed Git publication, same-archive publication-only
recovery and successful hosted unchanged retry. Desktop/mobile verification
checked every CSV/query URL with actual browser CORS and full-body hashes.

## Historical precinct qualification

The complete immutable archive is **898,920,880 bytes**, SHA256 `c8fa6b5a915175f1d6f0b37df4b25e9627bb504788ed44ae8a1604a9cd268bfb`. All eight full assets were compared while draft and again anonymously after immutable publication.

- [REPRODUCE.txt](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/REPRODUCE.txt) - 722 bytes; SHA256 `7dec766ad295e6779de04a3ec6fe3f1b579cda48866f8de857e4681633192b99`.
- [all-255-state-year-decisions.csv](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/all-255-state-year-decisions.csv) - 349,876 bytes; SHA256 `93caf00b286b529b54cf2384810286e208cdc90b43d11492d598f4b6744fe338`.
- [complete-analysis.zip](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/complete-analysis.zip) - 898,920,880 bytes; SHA256 `c8fa6b5a915175f1d6f0b37df4b25e9627bb504788ed44ae8a1604a9cd268bfb`.
- [held-participation-pairs.jsonl.gz](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/held-participation-pairs.jsonl.gz) - 156,860 bytes; SHA256 `0638efa1e9a413ee1c8ae5c080413adfadf7405b28e62d9ecda4a0326d749fd1`.
- [qualified-participation-observations.jsonl.gz](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/qualified-participation-observations.jsonl.gz) - 248,205 bytes; SHA256 `31ae6c95fac386086ae8b6351bb27cdf06a9b096d7808dd5b9fc1aa4468bd23c`.
- [state-year-product-qualifications.csv](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/state-year-product-qualifications.csv) - 747,296 bytes; SHA256 `715cee330a92e6ecad43a81c44d69b87c1dffba1990cca835a7fd75d6e5d3b44`.
- [state-year-qualifications.csv](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/state-year-qualifications.csv) - 53,367 bytes; SHA256 `c8122d2c8d37549f79aa00e6cb96b7dd322652b0c0374287805ac500c7832de7`.
- [summary.json](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-qualification-20261115-01/summary.json) - 2,612 bytes; SHA256 `4fdc12d39d2279c342a7f97abeca692bd5c15c8cf057f8c4d7f0ccc7eaad9c71`.

Extract the complete ZIP into a fresh directory, then run:

```sh
python3 -I -S code/reproduce.py --output reproduced
```

The standard-library replay verifies packaged pins and reproduces all 48 complete
outputs offline, including 255 scope decisions and 2,286 qualified fractions.
Its four process-local offline denial probes and zero requests were checked.
It does not repeat private survey fitting or excluded publisher-document extraction.
The complete 874,127,644-byte earlier source authority and six complete component
packets are embedded, not replaced with metadata. All previous downloads below
remain available.

## Current-source qualification

The [complete source ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/079b2c577d53a221470621d4f4c5abd2dd9ffd6b/snapshots/4175130dbcd604b34b4208e216bad8d57d2aa6391db7334f8aa927fb218db392/complete-results.zip) contains every permitted
source fact/query, all 51 decisions, code, tests and fixtures:
**55,507,757 bytes**, SHA256 `1813657ecec0be138e3e1bb7e57dc66d7a64b58cf25bc10e7cb11a8071a63a1f`.

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-a41c10240bd7ce4c561a80993f3b85d71688adb20cb8d969c0a1db4f6da6b22b/complete-analysis.zip) contains the entire source
packet, real rolling seed, complete before/after datasets, numerical engine and
all nine model cases: **201,789,492 bytes**,
SHA256 `05cf9548676c271cfced1842eb4daac5845a30ba67ccc5a3235bc5d56bebc390`.

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Extract each into a separate fresh directory. Both literal commands pass offline
with zero requests and 14/113 complete outputs. They reproduce numerical facts,
not private survey fitting or excluded publisher-document extraction.
All earlier full downloads remain below.
[Verified scope](../data/participation-access/20261115-current-source-qualification-01/acceptance.json).

## NC-UT automatic intake

The [complete source ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/9ddeed61b98ba95e07e62556c3b7e5f279e46414/snapshots/97ce3ef072fc4f14c2c24f1291cb10d030b5d698121cacab0de3762396c918e1/complete-results.zip) is **55,509,808 bytes**,
SHA256 `442423c4239e2a290d95b490648e3045115bf6879d1eb7dc9d6a0ca991601eda`. It includes all permitted source facts,
all 51 decisions, complete native numerical queries, inputs, code, tests and fixtures.
Extract into a fresh directory:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-a73df8b1d1a6907affb8694b3057b500747b9ac621ed7cdc0f1f6f69251a037c/complete-analysis.zip) is **201,786,279 bytes**,
SHA256 `0dc504da087b8f39439e4af99086166243e7235df7666b4590ebbc98101e2300`. It includes the full source packet, actual rolling
seed, complete before/after count/native datasets, reviewed engine, nine model
cases and every numerical query. Extract separately:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands pass offline: **14/113 outputs**, zero requests.
These reproduce numerical facts, not private survey fits or excluded publisher
document extraction. Source-stop outcomes are not fresh observations.
All earlier full downloads remain below.
[Actual scope and acceptance](../data/participation-access/20261115-nc-ut-automatic-intake-01/acceptance.json).

## ID-RI automatic intake

The [complete source ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/8489951fd41b465c8573d09d715c2980a3f7dc3c/snapshots/ea7c3461f283ac33df9cd82e8a4101798bf0fb1e60cfde14d0c97f4a931a9df8/complete-results.zip) is **55,150,195 bytes**,
SHA256 `0ac4fdecd00bb9b6a3f8d7163a35acedd7f70b1514d6e273dc3510ab310eabd5`. It includes all permitted source facts,
all 51 decisions, complete native numerical queries, accepted inputs, code, tests
and fixtures. Extract into a fresh directory:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-67db0820594123253c30e5659511170b69f72ea48894bdbf83110cdb29f3881d/complete-analysis.zip) is **201,416,872 bytes**,
SHA256 `f89138546c3f8d600487a4a51353114fff973f1eea7e091cd2e6563f2726f23c`. It includes the full source packet, actual rolling
seed, complete before/after count/native datasets, reviewed engine, nine model
cases and every numerical query. Extract separately:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands pass offline: **14/113 outputs**, zero requests.
These reproduce numerical facts, not private survey fits or excluded publisher
document extraction. Source-stop outcomes are not fresh observations.
All earlier full downloads remain below.
[Actual scope and acceptance](../data/participation-access/20261115-id-ri-automatic-intake-01/acceptance.json).

## DE-DC-SC automatic intake

The [complete source ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/cde3ee0192e423694151aad44e4e7ad8383b69bc/snapshots/50cd3b48f99f8d5a944b9da1cae357dee480cac2496e62d634e5c7bdeccc70a4/complete-results.zip) is **54,873,583 bytes**,
SHA256 `e9d9a0316555590fc4a489cfeef73acc70a8c97174dd6ce2bc849e8302b07753`. It includes all permitted source facts,
all 51 decisions, full native queries, accepted inputs, code, tests and fixtures.
Extract into a fresh directory:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-7416e6a395cd0d494b69720db4819a852f12b9c16599fb6eb4c67c06f19bd326/complete-analysis.zip) is **201,139,121 bytes**,
SHA256 `0aca9f4e4f65fbfe8e4a96c6c8cf78ae3ca15ba900ff27abb1f4bc5ee7fd6da6`. It nests the entire source packet and actual rolling
seed, complete before/after count/native datasets, reviewed engine, nine model
cases and every numerical query. Extract separately:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both documented commands pass offline: **14/113 outputs**, zero requests.
These reproduce numerical facts, not private survey fitting or excluded
publisher-document extraction. DE/DC are source-stopped, not fresh observations.
All earlier full downloads remain below.
[Actual scope and acceptance](../data/participation-access/20261115-de-dc-sc-automatic-intake-01/acceptance.json).

## VA-ND-LA automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/f1f70064863c3237925d86eb27ac9df687ee860b/snapshots/9f6ca43a85017117ff30a2e7ef4f24944eafa96d34012daddc139df78404b04f/complete-results.zip) is **54,838,784 bytes**,
SHA256 `58a9e7053045b63e367422e858d99dbd000949059b0f3ae3f10eff11ba444880`. It contains complete permitted
source facts, all 51 decisions, full native queries, accepted baselines,
adapter code, portable tests and fixtures. Extract into a fresh directory:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-a8ec84612cef720f20474241fe070385493b5964d096df799168645587616ac1/complete-analysis.zip) is **199,424,263 bytes**,
SHA256 `8b001813b557863e7b39dade8dd95b613ee4faa45457cfbd876174c240ce610c`. It nests the entire source packet, actual prior
rolling seed, complete before/after count/native datasets, reviewed engine,
all nine model cases and every numerical query. Extract separately:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands pass offline: **14/113 outputs**, zero requests.
These reproduce full numerical facts, not private survey fitting or excluded
publisher-document extraction. No prior complete download is removed.
[Actual scope and acceptance](../data/participation-access/20261115-va-la-nd-automatic-intake-01/acceptance.json).

## Oregon-counties automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/0cdf4e4d8e72c8b3646440b90ce25dd5317724c0/snapshots/ee5f0b3ac368b9575437725337f3b9cf93d2e3d0268d1902483c2e324fbb0ed8/complete-results.zip) is **37,951,276 bytes**,
SHA256 `48ab898024b7f20e6e53d6d56ebbd26e931aeca420d974eb3e9b84925ceb117c`. It includes all 51 decisions,
complete native county records and numerical queries, all 14 outputs, accepted
baselines, adapter code, portable tests and the complete 36-county factual fixture.
Extract into a fresh directory:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-01378416bdf74bb26c0697e78f079ebaaa64254255c49d0faa5e327004c71d5f/complete-analysis.zip) is **183,477,381 bytes**,
SHA256 `6ebdc7c7f3736f9279ccbf356ac4abd5cbe6e928aa0336095ceae00addf268ef`. It nests the entire source packet and actual prior
rolling seed, complete before/after count/native datasets, unchanged reviewed
engine, all nine model cases and every numerical query. Extract separately:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands were verified with zero requests: 14/113 outputs.
These reproduce full numerical facts, not excluded publisher HTML extraction or
private survey fitting. The source's active-registration fraction is not a new
analytical turnout rate; saved mail/early appearances are not added to the
county counted-ballot frame. Every older complete download below remains.
[Actual scope and acceptance](../data/participation-access/20261115-oregon-county-automatic-intake-01/acceptance.json).


## Native-JSON automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/151ae3fa6621cfc2dba291d3947ce1999f4e28e7/snapshots/edcbc7d3503cd15e028489e2d827d6a9749e0ae125ceedcce784c2a9956000ae/complete-results.zip) is **37,882,298 bytes**,
SHA256 `88dd5f7487e04e42d8903b99244a29c1ef16db8ef4091ec92559fcc4e5e85dd0`. It includes all 51 decisions,
complete permitted facts and original numerical queries, all 14 outputs,
accepted baselines, adapter code, portable tests and fixtures. Extract fresh:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-ed6113f1e451c78c8eb4138c0f9dc2ca387d716bdddabd83883a5e3edf41bd30/complete-analysis.zip) is **183,405,979 bytes**,
SHA256 `fc2afcafaa03d4d57b804e9f2d7718506b59913867ec1d6a16c77e842289c090`. It nests the entire source packet and actual prior
rolling seed, complete before/after count/native datasets, current engine code,
all nine model cases and every numerical query. Extract into another fresh directory:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands were verified with zero requests: 14/113 outputs.
These reproduce full numerical facts, not excluded publisher-document extraction
or private survey fitting. The reporting reader exposes this current full
runtime ZIP and the complete current native table alongside both original
saved-source downloads. Saved AK/HI source rows are not fresh automated intake.
Every older complete download below remains available.
[Actual scope and acceptance](../data/participation-access/20261115-native-json-automatic-intake-01/acceptance.json).


## Cass-Dunn automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/d6d05ffffdad82aedfd314a54ac3a1c09b2fc029/snapshots/322f3d426ff4b1ea07de3d77e0d7ab2b6361006bf210b1336a4af48c563f0ddb/complete-results.zip) is **39,642,433 bytes**,
SHA256 `69b520a396a5cb00a59d08e70562a1a72db1a4f0ed203fba063d7f541e151d5e`. It includes all 51 decisions,
complete permitted facts, original numerical queries, all 14 outputs, accepted
baselines, adapter code, portable tests and fixtures. Extract fresh:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-1b0bdc1ffd4c1e5397dfdd323a35e950f6476897362112198aa3c971e2a002d4/complete-analysis.zip) is **187,808,340 bytes**,
SHA256 `51e6b88ec5fa6513d0659f085672338c3f4c08bf8e43755231a991812d6d4045`. It nests the entire source packet and actual prior
rolling seed, complete before/after count/native datasets, current engine code,
all nine model cases and every numerical query. Extract into another fresh directory:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands were verified with zero requests: 14/113 outputs.
These reproduce full numerical facts, not excluded publisher-document extraction
or private survey fitting. The runtime packet supplies the corrected download
metadata; the nested source packet retains its original source-code version.
Every older complete download below remains available.
[Actual scope and acceptance](../data/participation-access/20261115-cass-dunn-automatic-intake-01/acceptance.json).


## County-unit automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/79a759a6fed119c90ab3a6d64b353c2f572a5156/snapshots/b580e16273b111ef5cc10448291a8ae822861ffa6591b8fc32edb15542d5c585/complete-results.zip) is **39,624,969 bytes**,
SHA256 `536e0285494a89886dc6888b09134ad60ad910866d4bf33a5e415bd85687de91`. It includes all 51 decisions,
complete permitted facts and original numerical queries, all 14 outputs,
accepted baselines, adapters, portable tests and fixtures. Extract fresh:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-d051a6cb66f7d9abad7413db0e84f85e3bd46b9cb20690704da429c2cfee0375/complete-analysis.zip) is **187,786,719 bytes**,
SHA256 `8c5823aa84f6ef596f03f28323cb386aaef34031facecedaaee0ee86d0d08bab`. It nests the entire source packet and actual prior
rolling seed, complete before/after count/native datasets, code, tests,
all nine model cases and every numerical query. Extract into another fresh directory:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands were verified with Python 3.9+ and the existing requests
dependency: 14/113 outputs, zero requests. They replay complete numerical facts,
not excluded publisher document extraction or private survey fitting.
Native PDF collection uses the separately pinned reviewed extraction engine.
All previous complete downloads below remain available.
[Actual scope and acceptance](../data/participation-access/20261114-county-unit-automatic-intake-01/acceptance.json) preserve source,
rate, clock, reporting, model and geographic qualifications.


## Statistical-family automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/100d876bc75002cc6e029b0b88aa39267803a916/snapshots/8dd63219e8f92ac2d5239aecfa21f90b6e1b636c36674aec5458bf503aff08e5/complete-results.zip) is **38,423,708 bytes**,
SHA256 `38e97dcd2b7bb3879c98e7f8e41735f79482f595581537fb27ea77b818f87545`. It includes all 51 decisions,
complete permitted facts and original numerical queries, all 14 outputs,
accepted baselines, every adapter/configuration, portable tests and fixtures.
Extract into a fresh directory and run:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-8e86de8e9495173f7a8c359a4bcd87aebadba12f94ed2adacbdc2c6909c42dcc/complete-analysis.zip) is **185,715,333 bytes**,
SHA256 `1fbc5e3d69fbcdef28007a5f68bce9353b9dd9fcbdc5c986c794790299bf001d`. It nests the entire source packet and actual prior
rolling seed, complete before/after count/native datasets, code, tests, all nine
model cases and every numerical query. Extract into another fresh directory:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands were verified with Python 3.9+ and the existing requests
dependency: 14/113 outputs, zero requests. They replay complete numerical facts,
not excluded publisher document extraction or private survey fitting.
All previous complete downloads below remain available.
[Actual scope and acceptance](../data/participation-access/20261114-statistical-families-automatic-intake-01/acceptance.json) preserve source,
rate, clock, reporting, model and geographic qualifications.


## Statistical PDF automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/3620220eedf942614950a6a02ded6ac1395434f4/snapshots/fbec91011ed1fbbdcf6983594a9ba99d28f938b6fcf7aa6d9609846145beb01e/complete-results.zip) is **31,089,457 bytes**,
SHA256 `743d1000f232e8917c61971ad744a7cc4eef13e014f4d3d430780d3c08d4762b`. It includes all 51 jurisdiction
decisions, complete permitted factual tables and all 14 outputs, full accepted
baselines, parser/layout dependencies, code, tests and checksums. Extract into
a fresh directory, then run:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-f548be7f5f9190c81fb91c4e7d4c2c1c545a42cf703a938e89d81d7e2cd907af/complete-analysis.zip) is **176,024,564 bytes**,
SHA256 `cbc11c398cf4cb74284f34ed728b9589c892c43f317621a29a84fd434da64153`. Its full server-immutable archive nests the entire
source packet and actual preceding rolling seed, complete before/after count
and native datasets, all nine model cases and every numerical query. Extract
into another fresh directory, then run:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands were verified with Python 3.9+ and the existing requests
dependency: 14/113 outputs, zero requests. Replay uses complete numerical facts;
it does not re-extract excluded publisher PDF/HTML templates, refit private
surveys or expose respondents/histories. Both full original Vermont numerical
queries remain retained; only extraction-local glyph ordinals differ between
environments, not decoded cells, physical coordinates or source values.
All previous complete downloads below are retained.
[Actual scope and acceptance](../data/participation-access/20261114-statistical-pdf-automatic-intake-01/acceptance.json) preserve source,
rate, reporting, model and geographic qualifications.


## Statistical HTML automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/a704389f4759c24f71a84af9ec24e78ed5042c64/snapshots/02364bb6e0f8137870c5f8d7800fe7f8c3f790ea33ed531522ccdbe86ec293ce/complete-results.zip) is **30,056,306 bytes**,
SHA256 `e8d746b08970dccee6b3222b6a3850348b511bd95d21e9ae0ff514894ba1a8cb`. It contains all 51 jurisdiction
decisions, complete permitted facts and all 14 outputs, full accepted baselines,
code, tests and checksums. Extract into a fresh directory, then run:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-508a79e072aeb8e1dddf2b20c6a61b4f0f4f51f5d363b911c368e80da98f94b5/complete-analysis.zip) is **174,653,421 bytes**,
SHA256 `580c815c302ff6ae2bb253ef864dbe3b233c0a59cbafbaadee3092744d10c6d9`. Its server-immutable full archive nests the entire
source packet and actual preceding rolling seed, complete before/after count
and native datasets, all nine model cases and every numerical query. Extract
into another fresh directory, then run:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both literal commands were verified with Python 3.9+ and the existing requests
dependency: 14/113 outputs, zero requests. Replay does not re-extract excluded
publisher HTML/templates, refit private surveys or expose respondents/histories.
All previous complete downloads below are retained.
[Actual scope and acceptance](../data/participation-access/20261114-statistical-html-automatic-intake-01/acceptance.json) preserve source,
rate, reporting, model and geographic qualifications.


## Current webforms-source automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/02e314a2fbdd5f8cb187c5970e54c712060e45ae/snapshots/8b3f43499cef833222611b83901fbbbf668f2d4a72a30e151a2ea7ed5297efe2/complete-results.zip) is **29,995,981 bytes**,
SHA256 `da8379c0c9683e8e3667b6246c38c1daa1e33a5fe57932270f55f00bccc59d6a`. It includes all51 jurisdiction decisions, complete
selected permitted facts and14 outputs, accepted baselines, code, tests and
checksums. Actual anonymous fresh-extraction replay:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-3f7b9c5f3817f9c8a4242e9c78bfa5aa606e67b07ef33a27952af78e6eacdf20/complete-analysis.zip) is
**174,463,206 bytes**, SHA256 `5212851d66c9b09a8f1c53a23efadc186802dc787e13e8240a8195e488f47c26`.
The server-immutable archive nests the ENTIRE source packet and actual preceding
rolling seed, complete before/after count/native datasets, allnine model cases
and every numerical query. Actual anonymous fresh-extraction replay:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both use Python3.9+ and the existing requests dependency, reproducing14/113
outputs with zero requests. Complete permitted numerical facts are included;
publisher presentation templates and private respondents/histories/identifiers/
fine cells are excluded. Replay does not re-extract excluded HTML, perform OCR
or refit surveys. Every older full source/runtime download below is retained.

The NE/SD increment refreshes1,415/669 appearances, preserves159 existing county
parents and holds two ambiguous SD units. Native state/unit discrepancies and
missing source clocks remain explicit, with no new rate or boundary approval.
[Actual complete acceptance](../data/participation-access/20261114-native-webforms-automatic-intake-01/acceptance.json) and
[all51 decisions](../data/participation-access/20261114-native-webforms-automatic-intake-01/observations.json) retain the wider gaps.


## Current summary-source automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/2b809f5ddfd0abbf37dd0a4cad8a70de2e9652c5/snapshots/82353e90a0e33d2b2c6187dbbf021b8c16a4a0c8b1afebe5bf3798213b596efd/complete-results.zip) is
**28,187,959 bytes**, SHA256
`56baab4affaaa0ddac22a4d1d6610abb7d11ba8ad5ddbcd3121b187514263aa8`.
Its96 members include every selected permitted input, all51 jurisdiction
decisions, all14 complete outputs, accepted baselines, code, tests and checksums.
The actual anonymous download freshly reproduces all outputs:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-eb367240162013974d8c649947f651ae60db1341a0883dad4c2264d80bbd13df/complete-analysis.zip) is
**171,939,522 bytes**, SHA256
`be91136a795cccb186af97df3fe6a5e73e6a7d6a843cdf2753b9e92260eb5d92`.
The server-immutable full archive nests that ENTIRE source packet and the
preceding verified rolling seed, complete before/after count/native datasets,
allnine model cases and every numerical query. Its actual public fresh-extraction
replay reproduces all113 outputs with zero network requests:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both use Python3.9+ and the existing requests dependency. These are complete
permitted numerical packages, not metadata downloads. Publisher presentation
templates, private respondents/histories/identifiers and fine cells are excluded;
offline replay does not re-extract excluded originals, perform OCR or refit
surveys. Optional private-original tests do not imply those originals are public.

The new source scope is four Hawaii election administrations (Maui includes
Kalawao) and King County only in Washington. Current status/printed percentages
are source facts, not certification, qualified analytical rates or unique people.
All178 stops and other coverage holds survive.
[Complete acceptance](../data/participation-access/20261114-native-summary-automatic-intake-01/acceptance.json) and
[all51 decisions](../data/participation-access/20261114-native-summary-automatic-intake-01/observations.json) record the actual hosted and
live-browser outcomes. Every earlier full source/runtime link below is retained.


## Expanded cross-state automatic intake

The [complete source-results ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/e9e2544b81f1a67d743a1d1c56881b0d91081fb8/snapshots/f79a8fc1daefd010c3f03a3ef4d7fd7684225aa2d0aa30c568d41cb73b904875/complete-results.zip)
is **28,174,618 bytes**, SHA256
`6b6933dc5d577b22751a6c404e6f88315daaa5608aeea01c57623d2d410bf8ab`.
Its96 members retain all14 complete queries, selected input facts, all51
jurisdiction decisions, full accepted baselines, code, tests and checksums.
Actual anonymous download and fresh extraction reproduce every output:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

The [complete automatic runtime ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-ad3a4827f6e45be7714ef0ef2935888cb1b77d1f336f5c0623b97817478a50df/complete-analysis.zip)
is **171,891,898 bytes**, SHA256
`481c3e76ce6384b135903af5daae16c9e6187be0d879e48eddbb0b1acbaa0504`.
This server-immutable full archive nests that entire source ZIP and the verified
preceding rolling seed, complete before/after count/native datasets, allnine
model cases and every numerical query. Its actual public fresh-extraction replay
reproduces all113 outputs with zero network requests:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

Both use Python3.9+ and the existing `requests` dependency. These are full
permitted numerical downloads, never metadata-only replacements. Publisher
templates, private respondents/histories/identifiers and fine cells are excluded;
replay does not re-extract excluded originals, perform OCR or refit surveys.
The source package's portable workbook tests pass without private originals.

Actual hosted refresh appearances are AL1,233/CA58/MI770/MN4,279/MT2/NM2,237/
NV2/TX4, not unique people or disjoint geographies. Colorado's stopped source
is retained, not newly acquired. The active runtime and repaired native maps
passed no-override desktop/mobile checks, and all178 source stops survive.
[Complete acceptance](../data/participation-access/20261114-cross-state-automatic-intake-01/acceptance.json)
and [all51 source decisions](../data/participation-access/20261114-cross-state-automatic-intake-01/observations.json)
retain the remaining coverage and scientific holds. Every older complete
download below remains intact.

## Maine House round source context

The [complete selected-facts numerical SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-maine-house-round-context-20261114-01/complete-analysis.zip)
is **19,942 bytes**, SHA256
`f6c8e0ebb8553e840ecc016b0dcad6d8108749a60a8052684cbb4a51a97ee6bc`.
The server-immutable archive contains14 members: sufficient selected source
facts/access receipts, the reviewed compiler and ten tests, all four complete
query outputs, checksums and literal reproduction instructions. It preserves
three snapshots,12 category decisions, three major-party diagnostics and all
three pairwise contrasts. It is not a metadata-only download.

The actual anonymous-download archive and independent exact-packet review
reproduce all outputs:

```sh
python3 -Werror code/reproduce.py --package . --output reproduced
```

The replay computes from pinned selected facts; it does not reacquire or replay
extraction of the source article. Its eight selected process-local API guards
are not a universal OS/network-isolation claim. Full publisher HTML and private
person/history records are not included. Final Other/blank accounting is unknown;
the403 tabulation CSV remains stopped. No comparable swing, individual transfer,
statewide endpoint, model, geography or website update is implied.
[Complete source decisions](../data/participation-house-round-context/20261114-01/observations.json)
and [publication/complete-output pins](../data/participation-house-round-context/20261114-01/publication.json)
record the scope. All older complete downloads remain intact.

## Automatic live counts and compatible estimates

The [complete automatic scientific ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-a76640d9c4d3d0da65da00e49277f4963a9b6ef4472fad63b7a0c1b52d4b2e4d/complete-analysis.zip)
is **164,140,608 bytes**, SHA256
`5ff83057be43c7f2298e48b73ed4790cbda5a598e0e6513a0c01b2d1580bc4c9`.
It is a server-immutable full archive, not a metadata download. It includes the
complete source-results package, before/after count and native bodies, safe
aggregate seeds, all nine complete model cases, 51 registration decisions,
34 scenarios, every output query and the sufficient offline reproduction code.
No private respondent/history files are added.

Actual anonymous download and fresh extraction reproduce all **113 outputs**
(53 count, 35 native and 25 model/query files) with zero network requests:

```sh
python3 code/reproduce.py --replay-package . --output reproduced
```

The [current automatic pointer](https://raw.githubusercontent.com/hanshanley/margin_of_error/participation-data/automatic/latest.json)
pins later complete archives and one shared immutable count/native/model commit.
The hourly GitHub consumer, actual no-op and live desktop/mobile propagation
passed [delivery acceptance](../data/participation-access/20261114-automatic-runtime-01/acceptance.json).
Updates reuse accepted fits and probabilities; incompatible frames, missing
geography and durable source stops remain explicit. This is not a claim that
all states' county/precinct returns are complete or certified.
Every older complete scientific download below remains available.

## Nationwide swing-comparison audit

The correction changes display eligibility, not numerical results. All existing
complete scientific ZIPs and 50-state JSON/CSV exports below remain unchanged.
Raw arithmetic is not automatically a comparable preference swing.
[Full acceptance and audit scope](../data/participation-access/20261114-nationwide-swing-correction-01/acceptance.json),
[complete 50-state queries](../data/participation-access/20261114-nationwide-swing-correction-01/per-state-findings.json),
[complete 435-district queries](../data/participation-access/20261114-nationwide-swing-correction-01/district-findings.json),
[all nine family/profile checks](../data/participation-access/20261114-nationwide-swing-correction-01/family-association-cases.json)
and [source/input pins](../data/participation-access/20261114-nationwide-swing-correction-01/INPUT-PINS.json)
are available as full JSON, not replacements for the original numerical packages.

## Automatic current results

The [current `results-data` pointer](https://raw.githubusercontent.com/hanshanley/voter-participation/results-data/latest.json)
pins every full query and its immutable source commit. The first verified
GitHub-run [complete numerical ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/760eae86a900003930151f5bd158d5b24db3212f/snapshots/99d3a448a80d581653766a079a95b32221289248e5f9152929c8e4cbd8e5eda4/complete-results.zip)
is **15,989,742 bytes**, SHA256
`95a514a8b18cb1cc5ab7ae59bff014365d33d99eb58d575bd1e8751e069b8927`.
It includes11 complete queries, all51 accepted jurisdiction shards, selected
facts, House controls/qualification flags, code, tests and checksums. Its actual
anonymous download and extracted literal command reproduce every query:

```sh
python3 code/reproduce.py replay --package . --output reproduced
```

Requires Python3.9+ and the existing `requests` dependency. These are source
snapshots, not all-final counts or new switching estimates. Live-source failures
retain original count dates; all435 House snapshots are currently retained,
not fresh House retrievals. [Hourly workflow, manual refresh and scope](RESULTS_INTAKE.md).
Existing complete scientific downloads below remain unchanged.

## Tennessee and Montana partial native participation

The current coherent all51 projection is the
[complete combined Tennessee/Montana numerical SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-tennessee-williamson-mt-rebase-20261114-02/complete-analysis.zip):
**11,959,280 bytes**, SHA256
`5612c21350ffae6f3bfe967bd6d16b86bf54d43ff4998fd2dff665eee9e96ed6`;
immutable release445327488. Extract into a fresh directory, then run:

```sh
python3 -Werror code/reproduce.py --package . --output reproduced --seed 137
```

The native detail links deliberately retain their own frozen source SDKs:

- [Complete original Tennessee Williamson facts, queries and projection](https://github.com/hanshanley/margin_of_error/releases/download/participation-tennessee-williamson-unofficial-20261114-01/complete-analysis.zip):
  **11,903,212 bytes**, SHA256
  `09f2e6e4955ca00a58a3de1f46df8ea1ba2daa214b5f92dc53b2a986448dfa04`;
  immutable release445325984.
- [Complete repaired Montana Gallatin/Yellowstone facts, queries and projection](https://github.com/hanshanley/margin_of_error/releases/download/participation-montana-gallatin-yellowstone-native-20261114-01/complete-analysis.zip):
  **11,893,406 bytes**, SHA256
  `99d7aab341c35cd93dd7c7944aad6315a5fd3db3795b89d8865740476f377574`;
  immutable release445326040.

For either individual source SDK, the literal extracted command is:

```sh
python3 -Werror code/reproduce.py --package . --output reproduced --seed 17
```

CPython >=3.9 standard library is sufficient. Independent reviews, fresh
offline replays and actual full public-download extractions pass17 combined,
15 Tennessee and24 Montana tests; each reproduces54 complete count files.
The individual archives retain their creation-time lineage; the combined ZIP
is the coherent current successor, not a rewrite of either original SDK.
Every archive includes complete permitted facts, queries, qualifications,
compiler/test/replay code and outputs, not metadata-only. Publisher originals,
media/templates, people/individual histories and private estimators are excluded.
Replay starts from selected facts, not re-extraction of excluded originals.
Selected Python API guards are not an OS sandbox or universal interception.
Self-pins remain external; frozen planned flags are not silently rewritten.

The `official` view adds Williamson105,105 ballots with193,367 contextual
registrations and57 native reporting rows, Gallatin58,188/99,944 and
Yellowstone63,982 with unknown denominator/basis/fraction. These are partial,
unofficial county sources:94 Tennessee and54 Montana county totals remain
unknown. Tennessee's separate58 reporting counter, seven-ballot/11-registration
differences and unit5-3's printed55.98 versus arithmetic55.97 remain unrepaired;
the conflicting analytic fraction is withheld. All native zeros and separate
source clocks/unknown timezones remain.

Actual desktop/phone production verifies all302 prior provider values, six
native-county and114 reporting-row values, source/status/unknown/hold semantics,
no invented map joins and eight full ZIP downloads. All51 interfaces/306 mode
bindings/current snapshot/Ohio context and436 earlier download pins remain.
Website95e33a39/catalog518ec401 activates count894d9a68; no statewide total,
new FIPS/geometry, local allocation or model/House/weight/refit update follows.

## Kansas Greeley official source turnout

[Complete permitted Greeley facts, numerical queries, all51 projections, collector guards, compiler and tests](https://github.com/hanshanley/margin_of_error/releases/download/participation-kansas-greeley-official-20261114-01/complete-analysis.zip):
**11,854,547 bytes/134 members**, SHA256
`85b1a93788c7aa0acade58348322641a71216b34264ae5f8e5b0011d4982013a`;
immutable release445279373.

Extract the full ZIP into a fresh directory. CPython >=3.9 standard library
is sufficient; from the extraction run:

```sh
python3 code/reproduce.py --package . --output reproduced --seed 53
```

Independent source/data and collector-repair reviews, two fresh worker
executions, an independent fresh extraction and actual public-download
reproduction pass14 tests and54 byte-exact count outputs. Five tests cover
collector stop guards, including blocking before transport and allowed offline
fixtures. Python-process network/external-command guards are not an OS sandbox.
The numerical projection is unchanged by the collector/provenance repair.
The original held SDK and receipts remain, not overwritten.

The package contains the complete permitted sufficient factual inputs,
numerical queries, qualifications, all51 outputs, own code and tests. It does
not re-extract excluded publisher XLSX/HTML originals. No publisher media,
templates, nested archives, private respondents/histories, predictions or
estimators are included. Self-pins are external; frozen creation-time planned
flags remain unchanged, with actual immutable/draft/anonymous verification
external. ZIP member inventories are not separate HTTP assets.

The native source reports460 turnout (451 voted plus nine counted provisionals),
853 registered voters and printed53.93%. It is one of105 counties, not a
statewide total;104 native official county totals remain unknown. Registered
voters are not an eligible-population estimate and the source count is not
generically ballots or independently verified unique people. Native count
clock/timezone are absent; HTTP Last-Modified is provenance only.

Only the `official` view selects the new unmatched row; all105 earlier
available/early/mail county frames and maps remain exact. No new FIPS,
geometry, precinct or local demographic allocation is qualified. Actual
desktop/phone production verifies the source units/status, old frames,
map exclusions and full downloads, alongside all51 interfaces/306 bindings.
Website9ecc191 and catalogd735fba activate count version92092b99.
All earlier full downloads, Ohio's separate context, other50 state/DC shards,
current data, Kentucky references and113 models remain. No transition-model
refit follows from this partial county report.

Mississippi's separate private absentee projection remains source-authority
HOLD; no public SDK or activation is claimed for it. Its numerical replay
does not substitute for the missing official declaration-to-PDF evidence.

## Ohio separate current-registry history context

[Complete neutral Butler aggregate facts, all numerical queries, all51 projections, compiler and tests](https://github.com/hanshanley/margin_of_error/releases/download/participation-ohio-registry-context-20261114-02/complete-analysis.zip):
**16,209,212 bytes/132 members**, SHA256
`9c79a7ea43f0501b2c17d3e909165b55954bf3c7523309d3048a229ced238cc3`;
immutable release445249918.

Extract the full ZIP into a fresh directory. CPython >=3.9 standard library
is sufficient; from the extraction run:

```sh
python3 code/reproduce.py --package . --output reproduced
```

Independent source/typed/SDK review, two fresh executions and actual
public-download reproduction pass9 tests, five process-local API guards and
54 exact count files. The archive contains131 manifested members plus its
manifest, complete sufficient aggregate inputs, source qualifications, queries
and own replay code. It does not re-extract the privately retained person-record
CSV. No private records, identifiers, contacts, birth dates, individual
histories, rare diagnostic cells, publisher originals/media/templates,
predictions or estimators are distributed. Process-local guards are not an
OS sandbox. ZIP member inventories are not separate HTTP assets; frozen
creation-time planned flags remain unchanged, with actual immutable and
anonymous full-body verification external.

The observation is148,569 current-registration records with an exact
11/03/2026 date-coded history token within249,106 current records. It is not
counted ballots, unique participants, a qualified general-election/all-method
population, turnout or observed staying home. The source file update is
November7,2026 4:02 AM, timezone unknown, not an election-result clock.
Opaque method/party codes and removed/cancelled-record treatment stay unknown.

Only a separate `views.available.administrative_contexts` channel selects it.
All24 original Ohio partitions,88 available county rows, separate early/mail
rows and empty official/UF frames remain exact. The context never enters
geographic joins or turnout denominators. Websitefd14b2a and catalog7e0f44a
activate count versionafe46ca7 after actual native artifact and no-override
production acceptance. Checks include all51 interfaces/306 bindings,176
original county values, desktop/phone source units and map/mode exclusions,
plus two real full SDK downloads. Cached old consumer versions were rejected.

The original ballot-worded package remains held. Earlier neutral SDK02 remains
an immutable scientific archive, but its geographic-slot candidate was never
activated; use SDK03 for the accepted separate-channel projection. All earlier
complete downloads, Oklahoma/Texas counts, other50 state/DC shards, current
snapshot, Kentucky reference and113 model releases remain. This addition
does not close the Ohio full-election gap or update transition estimates.

## Oklahoma early ballots and Texas counted-ballot additions

[Complete Oklahoma source facts, all390 query cells, all51 projections, compiler and tests](https://github.com/hanshanley/margin_of_error/releases/download/participation-oklahoma-inperson-counts-20261114-01/complete-analysis.zip):
**11,849,082 bytes/132 members**, SHA256
`054538556972873d6b1a46905294b0db43a10e447cae4fdf12aba5598523e390`;
immutable release445204294.

[Complete Uvalde/Caldwell facts, all42 query rows, authority receipts, repaired Oklahoma baseline and tests](https://github.com/hanshanley/margin_of_error/releases/download/participation-texas-uvalde-caldwell-native-20261114-01/complete-analysis.zip):
**11,859,689 bytes/136 members**, SHA256
`fccfbf2e4bc4a0881fa79917f4986150ff6eed9cc4cc40c4fc6fbd73fb3a3afe`;
immutable release445206337.

Extract either complete ZIP into its own fresh directory. From that extraction,
CPython >=3.9 and its standard library are sufficient:

```sh
python3 -Werror code/reproduce.py --package . --output reproduced
```

Each package reproduces54 count files byte-exact. Oklahoma passes8 tests and
four selected process-local API guards; Texas passes9 tests and six guards.
Both have two fresh extracted executions, independent source/data/typed/SDK
review and actual public-download reproduction. No OS sandbox is claimed.
The ZIPs contain complete sufficient factual projections and queries, not
re-extraction of excluded publisher PDF/HTML originals. No publisher media,
templates, nested archives, private cases, predictions or estimators are
distributed. ZIP member locations describe inventory, not extra HTTP assets.
Frozen creation-time publication flags remain planned; actual immutable and
anonymous full-body verification receipts are external.

Oklahoma's186,488 in-person-early ballots reconcile across77 counties and an
unselected state parent. The October31,2026 report is not full-election turnout.
Registration affiliation is not candidate choice;14 omitted arithmetic-derived
zeros remain distinct from four printed zeros. All155 older Oklahoma records,
including separate mail observations, remain.

Uvalde8,545 and Caldwell14,932 are preliminary counted ballots. Texas native
coverage is13/254 counties, with241 unknown. Received/counted/rejected/pending
stages, registration context, differences1/8 and Uvalde's92 versus94 provisional
measures remain separate. Signer dates are not count-update clocks. No new rate,
geometry, unique-person, local demographic allocation or transition model follows.

The final combined count version459c853f was activated at cataloge3a42628, preserving
all other catalog entries/current data/Kentucky bindings. Actual desktop/mobile
production checks308 Oklahoma county-mode values,52 Texas native county-mode
values, separate source modes and real full downloads. All51 interfaces and306
bindings pass, with eight state references/6,450 retained early rows unchanged.
All earlier full downloads and113 models remain available. The later separate
Ohio context preserves this complete Oklahoma/Texas count delta.

## North Carolina and Oregon native successors

[Complete permitted native aggregates, all51 count shards, numerical queries, code and tests](https://github.com/hanshanley/margin_of_error/releases/download/participation-nc-or-native-counts-20261114-01/complete-analysis.zip):
**15,734,471 bytes/164 members**, SHA256
`f08cd25269fe2bd2fe5a053d34c372758d3f82a408b3bb3156d98aa9eecf6182`;
immutable release445143216.

[Complete model34/model35 aggregate inputs, weights, conditional results and all queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-nc-or-native-controls-r35-20261114-01/complete-analysis.zip):
**20,986,248 bytes/233 members**, SHA256
`8d083f12ae2ed57326412bb81634260fa00cd118e97e6b1e55f09226c7b98b0c`;
immutable release445143258.

For either full extraction, keep its ZIP one directory above it and use
CPython >=3.9 standard library only, with a fresh work directory:

```sh
(cd code && python3 -S -m unittest discover -s tests -p 'test_*.py')
python3 -S code/materialize_and_reproduce.py --archive ../complete-analysis.zip \
  --sdk-root . --work-dir ../nc-or-public-replay
```

The count SDK reproduces54 files byte-exact and passes115 tests. The model
SDK reproduces all25 revision34 and25 revision35 numerical/qualification
outputs and passes19 tests. Each has two fresh executions and actual public
download reproduction. Selected Python API guards are probed, not an OS sandbox.
Permitted native NC aggregate originals are included; publisher HTML/PDF/
application templates, private cases, individual predictions and estimators are
excluded. The model starts from the complete accepted factual aggregate
projection, not re-extraction of excluded publisher originals or a new refit.

The accepted NC reference changes by -518 ballots with registration unchanged.
OR changes by -26,981 ballots/-22 active registrations. Unchanged probabilities
mechanically rescale OR conditional units, not observed voters or staying home.
The website retains its later New Mexico revision34 through a strict NC/OR-only
overlay; its prior complete release remains available. Subsequent catalog
3e0e37b8635747f2c8dfe953478f52ce0924b084 activates the count successor after
the successful native artifact and exact served-source checks. Actual
all51/306-frame and desktop/mobile/no-JavaScript/failure acceptance pass.

## Jefferson Kentucky partial LOJIC reference

[Complete permitted original geometry, accepted counts, all reference queries/holds, code and replay](https://github.com/hanshanley/margin_of_error/releases/download/participation-ky-jefferson-precinct-reference-20261114-01/complete-analysis.zip):
**41,769,394 bytes/75 members**, SHA256
`b76a5bab5d337c85052721bd17d5b4e81fc6cec265c447ff149236c489945eb7`;
immutable release445140564 with full authenticated/anonymous verification.

Keep the ZIP one directory above a fresh extraction. Requirements are
CPython3.9-3.12, NumPy2.0.2, Shapely2.0.7/GEOS3.11.4 and Node.js >=20;
see the included dependency file. From the extraction:

```sh
python3 code/reproduce_public.py --archive ../complete-analysis.zip \
  --sdk-root . --work-dir ../jefferson-reference-public-replay
```

This reproduces all7 factual and36 native outputs byte-for-byte, runs8 Python
and10 Node tests, and checks selected process-local API guards. No OS sandbox is
claimed. The full accepted native baseline, all647 count observations including
646 reporting units, exact KY count shard/index/descriptor, complete original
native-coordinate/WGS84 geometry and independent identity/count queries are
included. It does not claim to recompile the other50 count shards or rebuild
the whole website. Unchanged native bodies are shared rather than duplicated.

There are529 literal joins and117 held/unmapped labels, never normalized
suffixes or repaired geometry. All19 native zeros remain;18 map. Geometry
retrieved November14,2026 is not dated by the separate map printed November7
and is not certified November3 legal geography. Bare geometry rights do not
extend this package to publisher PDF/HTML/rendered maps/application templates.
No rates, electorate, unique-person count or local model allocation is added.
Full source dispositions remain downloadable. Subsequent joint activation
passes actual no-override desktop/phone production:1058 count/shade/ARIA
checks, all646 source controls,117 holds, modes, physical keyboard selection
and both complete public ZIP downloads. Native artifact14106597734 is
997,366,767 payload bytes/999,966,720 tar bytes; all436 old download pins remain.

## Jefferson Kentucky native ballots and reporting labels

[Complete permitted numerical facts, all51 baseline jurisdictions, queries, code, tests and replay](https://github.com/hanshanley/margin_of_error/releases/download/participation-ky-jefferson-native-20261114-01/complete-analysis.zip):
**13,649,216 bytes/150 members**, SHA256
`9f7a061ea0a401b662b5cc8508eb82a5a3568e4b85a1be87157b0106240a8cfc`.
Immutable445091351 has authenticated and anonymous full-body verification.

Keep the downloaded ZIP one directory above a fresh extraction. From inside
that extraction, with CPython >=3.9 and pytest8.x already installed:

```sh
python3 code/run_public_acceptance.py --archive ../complete-analysis.zip \
  --sdk-root . --work-dir ../jefferson-public-acceptance
```

Use a fresh work directory. All150 archive members are verified; the actual
archive pin is materialized into the registry outside the ZIP. The unchanged
compiler reproduces54 counts bodies byte-for-byte, including all51 jurisdictions.
Each of two extracted executions and the actual public-download replay passes
21 Jefferson/parser/typed tests plus seven shared intake tests. Four probes
cover selected Python network/DNS/child-process APIs, not an OS sandbox.

The package includes all7,758 statistical cells,647 SOVC participation rows,
5,365 page-inventory rows and652 reconciliation checks. Native19 zero TOTAL
units and60 suffixed labels remain. County parent268,257 and646 reporting
labels are alternative views. No rate, eligible-population denominator, new
geometry, unique-person or individual switching/stay-home claim is introduced.
SDK publication alone did not activate the live dataset. Subsequent atomic
catalogbf3599bf activates only counts49aca906 after independent review and the
whole existing-page preview. Actual no-override production verifies every646
unit at1440/390 and both full ZIP downloads; no new website build is needed.

Publisher PDFs/HTML/page images/templates are excluded. Public reproduction
starts from complete reviewed facts, not fresh extraction of excluded originals;
the original extraction code and synthetic parser tests are provided transparently.
Original extraction additionally used pypdf6.16.0, which is not required by the
fact-only replay. Native geometry and accepted model products are unchanged,
not recomputed by this counts-only SDK.
[Source definitions and clocks](../SOURCES.md#2026-jefferson-kentucky-native-participation-statistics).

## Exploratory AP/CHEP predictor-block comparison

[Complete numerical facts, every evaluation/query, code, tests and timing erratum](https://github.com/hanshanley/margin_of_error/releases/download/participation-norc-source-predictor-blocks-20261114-01/complete-analysis.zip):
**55,826 bytes/27 members**, SHA256
`9532f991077027fbcca7396c17ac03cb129e8d93ce1988c7ad98d00207f36b37`.
Immutable445071249 has authenticated and anonymous full-body verification.
All12 evaluations, calibration queries,102 jurisdiction-study decisions
covering all51 jurisdictions, exact code/tests, observed fitting dependencies
and the explicit erratum are included.
There are no private respondents, predictions, fine cells or estimators.

From an extracted SDK, choose a fresh output directory:

```sh
PYTHONHASHSEED=101 python3 -S -W error src/offline_replay.py \
  --facts facts/coarse-facts.json --output /fresh/output
python3 -S -W error -m unittest tests.test_repaired_public -v
```

Two fresh extracted replays reproduce all six core outputs exactly. The actual
anonymous public download was also extracted/replayed and passed six standard-
library tests plus15 tests with the documented optional fitting dependencies.
Selected socket/DNS/subprocess APIs are patched/probed, not OS-sandboxed.
The public replay regenerates aggregate numerical queries, **not private fits**.
The exact optional `PYTHONHASHSEED=17` source-refit command requires users' own
qualified originals and the documented dependency versions.

The original impossible freeze timestamp is preserved as forensic evidence;
the erratum withdraws its prefit-freeze claim. This is exploratory/post hoc,
not new blind validation. Common48-state AP transfer and pooled50-state CHEP
observations do not qualify state-population or individual-history inference.
No live model or state estimate is promoted.
[Full interpretation](NORC_HOUSE_TRANSITIONS.md#source-predictor-blocks-exploratory-apchep-comparison).

## Louisiana native early/absentee group compositions

[Complete permitted facts, queries, code, tests and reproduction](https://github.com/hanshanley/margin_of_error/releases/download/participation-louisiana-native-groups-runtime-20261114-01/complete-analysis.zip):
**5,650,023 bytes/39 members**, SHA256
`627d791dc160c5609f92baac5491a74fd807e7114c7c29477e5d2d113168ae04`.
Immutable445047387/asset746448557 has full authenticated and anonymous body
verification. This package includes all1,040 native cells,65 profiles,455
compositions,448 parish/group bindings,128 diagnostics,51 source-scope
decisions, full64-parish context geometry and every complete query/output.
It excludes the original publisher PDF/application and private respondents.

From the extracted SDK, using Python3.9+ standard library only:

```sh
python3 -Werror reproduce.py --package . --output ../fresh-replay
```

Use a fresh output directory. The command recomputes the typed projection,
verifies/copies accepted full-query inputs honestly, runs all six packaged
behavior tests in process, probes four network/DNS/child denials and compares
all15 output files. Two fresh replays and a genuine extracted-download command
produce the same16-file tree. No source reacquisition or re-OCR is claimed.

The matching public research test uses the extracted SDK root as its input:

```sh
LOUISIANA_NATIVE_SDK_PACKAGE=/path/to/extracted-sdk \
  python3 -Werror tests/test_louisiana_native_groups.py -v
```

That explicit-input run passes six cases; without the SDK input it reports a
clear skip rather than pretending to test the numerical projection.
Native VOTES536,190 describe the early/absentee report only. Shares use own
VOTES; the278 state sex residual,37 parish residuals and21 literal zeros remain.
Native ABS is not relabeled mail returned. Separate race/sex/method margins
are not joint groups, population turnout or individual switching evidence.
Parish context is not2026 precinct geography; upstream lineage and the printed
clock's timezone remain unknown.
[Full scope](../SOURCES.md#2026-louisiana-native-earlyabsentee-group-map-and-data).

The live existing-site reader passes all1,792 desktop/mobile count/share/
color/accessibility-label checks and hashes the complete SDK at both widths,
without source/data/DOM/style overrides. Separate fault tests remain explicitly
labeled injections. Native artifact14101237393 is997,358,400 payload/
999,956,480 tar bytes below1e9; all115 archived/linked scientific bodies
remain verified.
[Actual acceptance](../data/participation-access/20261114-louisiana-native-groups-01/website-acceptance.json).

## Historical native integer-format successor

[Complete standalone analysis and reproduction](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-native-integer-review-20261114-01/complete-analysis.zip):
**554,009,197 bytes/38 members**, SHA256
`2d5961cef2a4e4c44d479eb686aea9e941f93dbd41f6220edec47484637d1b05`.
It includes all three complete factual input components, exact producing code/
tests, all20 outputs, all102 jurisdiction/year decisions and every one of the
179 before/after cells with full native fields and original qualifications.

From the extracted download run `sh -eu REPRODUCE.txt` using Python3.9+.
No third-party packages are needed. Both fresh isolated executions and a real
extracted-SDK execution run ten tests, probe six network/DNS/child denials and
reproduce all20 output files exactly.

Version `a8e917a7` repairs the mechanical classification of163 PA and16 UT
comma-grouped integer literals. All original source flags/literals/native fields
remain; only these179 count qualifications change. The16 other state shards,
all121,661 identities/39 snapshots,12,837 zeros,115 unknowns and305 genuine
fractional holds are preserved. No new rates, denominator/geography approvals,
individual participation/transition claims or current2026 model changes follow.
The original `88d51667` package below remains available with its original484
holds, rather than being silently replaced.
[Detailed scope](../SOURCES.md#historical-native-integer-format-reconciliation).

Immutable445021938/asset746326173 has full authenticated and anonymous body
verification. Catalog6f5c68a9 activates the verified20-file version; only the
PA/UT state bodies change. Actual no-override1440/390 tests render all179
affected counts and original fields at each width and hash both complete
downloads. Ten canonical tests pass. The unchanged website's32 current bodies
and native manifest match accepted artifact14098410480, whose actual payload/
tar remain997,339,994/999,936,000 bytes below1e9; no new build is claimed.
[Full actual acceptance](../data/participation-access/20261114-historical-native-integer-01/website-acceptance.json).

## Historical native source cells and Marion Iowa

Original accepted historical delivery retained by the source-format successor;
Marion and all current2026 counts remain unchanged.

Both complete packages have authenticated-draft and anonymous-public full-body
verification and immutable release assets. They contain numerical inputs and
every output, not merely metadata.

| Complete download | Contents |
|---|---|
| [Historical2018/2020 native administrative cells](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-native-counts-20261114-01/complete-analysis.zip) |553,681,587 bytes; three entire factual input components,121,661 separate source cells,39 snapshots, all102 jurisdiction/year decisions, exact code/tests and reproduction |
| [Marion Iowa fact-only General Election SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-ia-marion-native-20261114-01/complete-analysis.zip) |41,721,387 bytes/186 members; complete51-jurisdiction sufficient baselines, all144 statistical-header facts/queries, code, ten runnable tests, outputs and offline reproduction |

Historical SHA256:
`e052b3e1069c99ca8df04e7d0d20c49b86f404adfa9582b86b299b0da0307ca1`.
Iowa SHA256:
`13ff277c51c546901fc34af5e19e47b9fd10b01848e3b410a6767f461adf0869`.

From the extracted historical download run `sh -eu REPRODUCE.txt`.
It selects `python3`, activates and probes the network/DNS/child startup guard,
runs all eight tests and regenerates all20 files. Two genuinely fresh
extractions with different hash seeds match every byte. Iowa's included
`REPRODUCE.txt` states Python/pytest requirements and its exact `python3`
acceptance command; three public SDK tests plus seven named focused tests
pass, with59 byte-exact outputs across both fresh replays and a genuine
clean-extraction documented-command execution.

Historical data version `88d51667` is a new independent entry, not a replacement
for demographic histories or current modeled outcomes. Source variants,
categories and voting modes are never summed; registration is not an approved
turnout denominator, and boundaries/cross-year identities remain unreviewed.
The121,661 cells include12,837 native reported zeros,115 unknowns and484
withheld/noninteger cells. Coverage is18 jurisdictions with observations and
explicit decisions for all51 across two elections, not universal precinct
turnout. Original native fields and literal counts/statuses remain available.

Counts `900c675c` add Marion16,373 unofficial General Election Total Ballots,
Iowa2/99 county coverage; registration25,041 is contextual and19/19 reporting
is not certification. All prior399 Iowa observations/source modes, other50
state shards, current model snapshot and native `b591e846` stay exact.
The full source PDF is excluded; public reproduction honestly starts from
all reviewed permitted header facts rather than re-OCRing an absent template.
No private respondents, individual histories or publisher application templates
are added. Catalog `ac0293a6` preserves every unrelated entry.
[Detailed scope](../SOURCES.md#historical-native-administrative-cells-2018-and-2020).

Actual no-override desktop/mobile acceptance verifies both full download bodies,
all121,661 historical cells, all51 current readers and all four applicable
Iowa county modes. Source switching, filters,100-row paging and original-field
expansion are exercised; unknowns, withheld cells and zeros remain distinct.
The actual native artifact has997,339,994 payload/999,936,000 tar bytes below1e9;
all32 served bodies,436 old download pins and113 original publication entries
remain, with115 archived/linked bodies hashed. Separate, explicitly injected
503/checksum tests preserve the verified full-package link and retry the real
body without inferred values.
[Full actual acceptance](../data/participation-access/20261114-historical-native-and-ia-01/website-acceptance.json).

## Current regional native counts and map bindings

Earlier accepted regional delivery retained by the successor above; its full
packages and all earlier download identities remain available.

Immutable release **444945203**, `participation-native-regional-merge-20261113-03`,
contains exactly two new assets. Both have full authenticated-draft and
anonymous-public body verification; all93 assets in five earlier dependency
releases retain their original identities, sizes and digests.

| Complete download | Contents |
|---|---|
| [Full sufficient-fact analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-regional-merge-20261113-03/native-regional-merge-20261113-03-complete-sufficient-facts.zip) |161,578,808 bytes/223 members; complete permitted source facts, all51 baseline jurisdictions and decisions, all regional queries, code, tests, outputs and nested SDKs |
| [Shared-routine standalone SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-regional-merge-20261113-03/complete-analysis.zip) |87,841,022 bytes; exact95 selected inputs, complete queries/withholdings, constrained compiler and offline reproduction |

Full sufficient-fact SHA256:
`0b287d7e18c635c0b9b28b59695ba7db161d516e4e68010d75353b89061a4217`.
Standalone SDK SHA256:
`fe0fce9731e120fcb33dd4ca685ec8c6cdebe7ead84740cbf5d180ce7bfc2076`.
The corrected31,514,328-byte SC/AL baseline package is nested intact.
Two isolated replays with hash seeds29/83 reproduce all92 outputs and the
whole SDK byte-for-byte; fresh extracted-SDK execution uses its own reproduction
command with network/DNS/child guards blocked and probed. Public reproduction
starts from complete permitted sufficient facts; excluded publisher HTML/PDF
templates and private respondents/individual histories are not redistributed.

Runtime counts `b21e7c22` and native `b591e846` activate together in catalog
`b2d439b7360ad3e301d885779559776281ae6b12`. Seven state successors preserve
the other44 state shards, all51 jurisdiction decisions, earlier historical
downloads and all source holds. The full-package coverage link is now live
in website `a3af4c49`: all four county/precinct links at1440/390 are visible,
historical scope clears the current link, and both actual full ZIP bodies
match the bytes and SHA256 above. The first missing-global-link failure is
retained; no source/DOM/style override is used to pass the final checks.

Actual final acceptance also verifies all51/306 reader frames per width,
220 county/mode selections,430 source-detail selections and every count/
registration/rate tuple on the2,177 NM map shapes, plus both real415/672
polygon selections. Artifact14095221200 is997,322,442 payload/999,915,520 tar
bytes below1e9, with31 exact served bodies. All436 earlier download pins and
113 original publication entries remain;115 actual asset bodies are hashed
across35 native members and80 immutable/commit-pinned linked assets.
The canonical source fixes pass11 regressions without resetting canonical
HEADs/indexes or replacing unrelated older renderer code.
[Full actual acceptance](../data/participation-access/20261114-native-regional-03/website-acceptance.json).

Texas11/254 counties and243 unknowns, Michigan's80 QVF activity selections,
Nebraska's nonadditive state/reporting frames, and New Mexico's1,208 bound/
969 unknown existing map shapes remain explicitly qualified. CA/NE model
controls are not promoted; separately delivered NM revision34 preserves
the existing fitted means and weights. There is no new behavioral fit or
observed individual switching/staying-home inference from this count release.
[Detailed source scope](../SOURCES.md#2026-regional-native-counts-and-new-mexico-map-bindings).

## Current South Carolina and Alabama native counts

Historical acceptance receipt, retained by the regional successor above.

The current corrected release is immutable444853341,
`participation-native-declarations-20261113-02`. All49 assets have full
authenticated-draft and anonymous-public byte verification. The earlier-01
release is retained; its UF county selections were superseded, not its source
numbers silently repaired.

| Complete download | Contents |
|---|---|
| [Complete analysis and offline replay](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-declarations-20261113-02/complete-analysis.zip) |31,514,328 bytes/157 members; complete permitted inputs, all51 baselines, code, tests, every query and all source SDKs |
| [Alabama county source SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-declarations-20261113-02/complete-source-packet-al-native-counties.zip) |4,561,646 bytes/23 members; standalone complete county-query reproduction |
| [Alabama reporting-column SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-declarations-20261113-02/complete-source-packet-al-native-units.zip) |5,129,729 bytes/23 members; all1,195 source reporting rows, zeros and withheld geography/rates |
| [South Carolina state-only SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-declarations-20261113-02/complete-source-packet-sc-native-state.zip) |44,298 bytes/21 members; native state total, components and retained qualifications |
| [Every asset checksum](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-declarations-20261113-02/complete-asset-manifest.json) | Full inventory, including201,186 native Alabama source-cell queries and complete selected county/unit/state JSON queries |

Archive SHA256
`a65c30689a71ac06a7353f2638eea7566d0bd78fb6f5ee9407fe6d0cb79d03a4`.
Two97-test/57-output isolated network/DNS/child-blocked replays match every
output and all three SDK bytes; each SDK separately reproduces its full query.
The actual canonical code also passes the full reproduction.
Original publisher HTML/BIFF/PDF templates and private person records are not
redistributed. The public replay starts from complete permitted selected
facts, not a claim to re-decode excluded templates.

SC2,054,835 is native reported participation, with no supplied exact active
register or count-update clock. AL38 county values are complete source-column
sums;29 older counties remain, no common new state total or new unit polygons.
The binding correction makes all four modes select the same38 successor
sources without changing any source number, weight or modeled mean.
[Full scope and live evidence](../SOURCES.md#2026-south-carolina-and-alabama-native-source-counts).

## Current House model sensitivity and disclosure replay

This package projects the **three existing public aggregate profile products**
into exact same-state/group ranges across nine family/profile combinations.
It preserves all50 states,33 qualified/17 held comparisons,1,600 group decisions
and every withholding. It does not refit private respondents, change weights
or source counts, or identify individual histories.

| Complete download | Contents |
|---|---|
| [Complete numerical projection and replay](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-model-disclosures-20261113-01/complete-analysis.zip) | 7,039,622 bytes/13 members; all three original public profile bodies, producer/packager/tests, four complete outputs, README and checksums |
| [Every numerical/held variant decision](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-model-disclosures-20261113-01/complete-nine-variant-query.csv) | 17,693,301 bytes;118,800 state/group/metric/variant witnesses, including null held decisions |
| [Exact complete sensitivity projection](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-model-disclosures-20261113-01/sensitivity.json) |942,084 bytes; all source pins, exact extrema, supported/held decisions and unit definitions |
| [Compressed viewer counterpart](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-model-disclosures-20261113-01/sensitivity.json.gz) |159,948 bytes; same JSON, independently verified before and after decoding |
| [Full input/output manifest](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-model-disclosures-20261113-01/manifest.json) | All three immutable source URL/body pins and every exact output checksum |

Archive SHA256
`cea37bea5fe1218bf05e4e682b211fa1c60c651ec8b33e238d1ccdf6ea658e1b`;
CSV SHA256
`efb1fc4a1a47522a8d19ebe632000a7b04c853f10b6359a6f4bdcfeaaf058a4d`.
All eight assets in immutable444685503 are authenticated/draft then anonymous/
public full-body verified. Two7-test/four-output isolated network/DNS/child-
blocked replays and14,850 client scope checks pass.

Contribution metrics use statewide **D-R margin percentage points**, not
group vote shares. Halve those contributions for Democratic two-party-share
points; do not halve retention, whose exported values are fractions of prior
model-assigned D/R mass. Ranges are model sensitivity, not confidence intervals,
identified flows or all survey/transport/frame/endpoint uncertainty.
The interface rounds bounds outward and adds an explicitly disclosed0.01pp
net-participation display allowance for summed rounded entry/exit terms;
the exact CSV/JSON bounds and all old model points are unchanged.
Public fitted-aggregate projection replay is not private source-model fitting.

Live websitef84b0f3 passes43 driver tests and72 real model/profile/group/unit
cases at both widths, both full ZIP hashes, held selections and single-fetch
caches. Optional503 failures are separately tested and do not remove points.
Actual artifact14075411840 has997,353,884 payload/999,956,480 tar bytes below1e9;
all32 live bodies match. All saved numeric values,436 earlier download pins,
113 archived models, current native counts and other site sections remain.
See [source definitions](../SOURCES.md#current-house-model-disclosures-and-variant-sensitivity)
and [actual production acceptance](../data/participation-access/20261113-house-model-disclosures-01/website-acceptance.json).

## Current Texas native county counts

Eight direct counted-ballot additions plus preserved Harris supply9/254
counties;245 remain unknown, not zero. Registration is unqualified context,
not a turnout denominator. Native discrepancies, preliminary status,
separate pending ballots and unknown count-update clocks remain explicit.
No new statewide House endpoint, model, weights or precinct geometry follows.

| Complete download | Contents |
|---|---|
| [Complete numerical analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-texas-county-reconciliations-20261113-01/complete-analysis.zip) | 81,155,865 bytes/210 members; both full accepted baselines, all51 jurisdictions, sufficient source facts, shared code/tests and90 output files |
| [Complete source SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-texas-county-reconciliations-20261113-01/complete-count-source-packet.zip) | 7,916,024 bytes/22 members; isolated standard-library replay of all eight new observations and their source qualifications |
| [All selected canonical queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-texas-county-reconciliations-20261113-01/complete-selected-source-query.json) | Every new count, native provenance, unrepaired conflict and withholding decision |
| [Every selected native measure query](https://github.com/hanshanley/margin_of_error/releases/download/participation-texas-county-reconciliations-20261113-01/complete_queries) | All175 native factual measure queries, not only selected headline counts |
| [Complete reviewed registry](https://github.com/hanshanley/margin_of_error/releases/download/participation-texas-county-reconciliations-20261113-01/complete-source-registry.json) |224 factual bindings, exact preimages and eight source-defined count/reference additions |
| [Independent agent source review](https://github.com/hanshanley/margin_of_error/releases/download/participation-texas-county-reconciliations-20261113-01/independent-agent-source-review.json) | All eight actual originals compared with selected facts; not human certification |

Analysis SHA256
`664c92912e9ff89cb2605107e1afd3e31b00d72abd6de426e33b25e19054f827`;
SDK SHA256
`0919f5ad2dd304613af8b37d89c666a0139f6b79d740d63174c28046ea598f62`.
All20 assets in immutable444663136 are authenticated/draft then anonymous/
public full-body verified. Two83-test/90-output blocked replays, actual
canonical code,56 focused tests and standalone SDK pass.

These are complete selected count/control **factual-input and query replays**,
not every form field, original publisher PDF template, automated
re-transcription of visual facts, or a private respondent-model refit.
Cameron's registration equality and230-voter stock excess are source-native,
not100% turnout. Hemphill native3/computed0 and Moore11/computed minus11 are
unrepaired. Attestation/posting dates are not count-as-of clocks. All earlier
full numerical packages remain available. Actual production passes1,088
selections/all51+306 frames/six modes/both widths and both full ZIP hashes;
the unchanged website preserves436 prior download pins and113 archived models.
See [source qualifications](../SOURCES.md#2026-texas-eight-native-county-reconciliations)
and [actual production acceptance](../data/participation-access/20261113-texas-county-reconciliations-01/website-acceptance.json).

## Current Missouri native county counts

Boone67,527 and Cole29,108 are direct native Ballots Cast, not candidate
sums, unique-person histories or a statewide total. All29 Cole non-Total
rows are complete source statistical observations, not qualified precinct
polygons. Registration stocks and native percentages remain source context;
all new analytical rates/denominators stay null. Cole's ABSENTEE register
repeats the full55,406 stock and is never added to locality registrations.

| Complete download | Contents |
|---|---|
| [Complete native analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-native-counts-20261113-01/complete-analysis.zip) | 11,985,834 bytes/142 members; full51-jurisdiction baseline, permitted factual inputs, code/tests and57 outputs |
| [Complete source SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-native-counts-20261113-01/complete-count-source-packet.zip) | 93,880 bytes/19 members; isolated standard-library replay of every31 selected canonical observations |
| [All selected canonical queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-native-counts-20261113-01/complete-selected-source-query.json) | Both county parents and every29 Cole reporting row, source clocks, raw register/fraction context and holds |
| [Every selected PDF factual measure](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-native-counts-20261113-01/complete-pdf-measure-queries.csv) | Complete Cole30-row statistical table and all Boone6-page sufficient factual lines/statistical cells |
| [Cole complete reviewed statistics](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-native-counts-20261113-01/cole-reviewed-statistics.csv) | Every label/count/register/native-percentage cell, explicitly from direct visual review rather than OCR |
| [Full reviewed registry](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-native-counts-20261113-01/complete-source-registry.json) | Exact preimages,558 direct factual bindings and complete mode/partition additions |
| [Independent Boone verification](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-native-counts-20261113-01/independent-boone-verification.json) | Full50-header/520-label/8-typed-cell independent decoding controls |
| [Complete contextual successor](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-context-successor-20261113-01/complete-context-successor.zip) | 25,589,619 bytes/39 members; all836 joins/1,331 records,20 original geometries, full native analysis, prior King analysis and reproduction |
| [Every contextual numerical join](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-context-successor-20261113-01/county-participation-joins.csv) | Adds only Boone/Cole; all834 earlier joins remain unchanged |
| [Complete contextual source records](https://github.com/hanshanley/margin_of_error/releases/download/participation-missouri-context-successor-20261113-01/complete-source-records.json.gz) | All1,331 selected records; all1,329 prior records retained |

Analysis SHA256
`7dd3b1a37ebbe8a7c590d89a569200090ee501d8993d3cbf074bb31e86a6e286`;
SDK SHA256
`bcf247d1bddc54f257753228211bd8a28d022c4897c66103537f81f6567f2e8d`;
context SHA256
`80a262cb117e80b74197f5fdb921bf41f32eadafcb8ec16147ec2dbad0156293`.
All21/six assets in immutable444603376/444601898 are authenticated/draft
and anonymous/public full-body verified. Two82-test/57-output count replays,
actual canonical replay, isolated SDK and two39-member contextual replays pass.

These are complete sufficient **factual-input and downstream-query replays**.
The original PDF templates and Cole's23 contest-abstract pages are not included
or claimed as publicly re-extracted inputs. Cole's selected turnout table has
explicit visual-transcription provenance; a second critic agent independently
compares30 rows/240 fields with zero mismatches, without claiming blinded human
certification. Model fitting from private respondents is a separate
reproducibility boundary; no fitting or weight change occurs here.
All prior full numerical downloads remain available.
Website8264955 is verified against the actual successful Pages43486985052
artifact14069140286:997,326,856 payload/999,925,760 tar bytes below1e9,
all31 served HTML/script bodies exact. Production86 cases/58 reporting-row
selections/all51+306 reader frames and both complete ZIP hashes pass at both
widths;436 earlier download pins and113 archived models remain unchanged.
See [source qualifications](../SOURCES.md#2026-missouri-boone-and-cole-native-statistics)
and [actual production acceptance](../data/participation-access/20261113-missouri-native-counts-01/website-acceptance.json).

## Current King County native Ballots Cast

The county's935,956 printed Total Ballots Cast replaces601,199, not a count of
new voters. All17 source headers repeat the same parent; they are checked,
never added. Registered voters1,460,414 and native64.09% remain separate from
any population-turnout estimate. The minus-one contest control and186-versus185
counter comparison remain unrepaired; analysis fraction is withheld. The PDF
clock is November12,2026,15:10:05, unknown timezone; CSV clock is absent.

| Complete download | Contents |
|---|---|
| [Complete native count analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-native-count-refresh-20261113-01/complete-analysis.zip) | 12,328,955 bytes/148 members; full51-jurisdiction baseline, complete factual inputs, code/tests and57 outputs |
| [Complete selected-source SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-native-count-refresh-20261113-01/complete-count-source-packet.zip) | 270,472 bytes/27 members; offline reproduction of all39 selected canonical observations |
| [All selected canonical queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-native-count-refresh-20261113-01/complete-selected-source-query.json) | King successor plus all38 preserved county observations and full native provenance |
| [Complete PDF factual queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-native-count-refresh-20261113-01/complete-pdf-measure-queries.csv) | All914 measure queries; repeated parents and every factual numeric token retained |
| [Complete native CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-native-count-refresh-20261113-01/webresults.csv) | All115 contests,286 choice rows and1,430 count cells, without candidate-sum turnout |
| [Complete source concordance](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-native-count-refresh-20261113-01/complete-source-concordance.json) | Full common-field comparisons and retained counter/accounting discrepancies |
| [Complete registry and controls](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-native-count-refresh-20261113-01/complete-source-registry.json) | All factual bindings, exact preimages, unchanged inventory and source access dispositions |
| [Complete contextual successor](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-context-successor-20261113-01/complete-context-successor.zip) | 14,514,584 bytes/36 members; all834 joins,1,329 full records,20 unchanged geometry collections, identity inputs, complete native analysis and reproduction |
| [Every contextual numerical join](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-context-successor-20261113-01/county-participation-joins.csv) | All834 selected source observations; only King's count record changes, its rate stays null |
| [Full contextual source records](https://github.com/hanshanley/margin_of_error/releases/download/participation-king-context-successor-20261113-01/complete-source-records.json.gz) | All1,329 complete selected records;1,328 remain unchanged |

Analysis SHA256
`262561d937db56ea60c0042e216954eb3fdad8bf42be46e902f5433b83f217c0`;
SDK SHA256
`7ba41f43df7040d17d9b112a3277e17130f1f8ca5b8f47be3e455243eb3714f3`;
context archive SHA256
`5891a233f0787cf882a1bc73ec5ae5e8f0e698cf7f2f77613a3593aed53f518c`.
Releases444549012/444563227 are immutable; all27/six assets are
authenticated/draft then anonymously/public full-body verified. The public
PDF inputs are complete sufficient factual tables/queries, not the excluded
publisher template. The contextual package's member inventory and checksums
define that same scope; its nested native analysis does not contain that PDF.

Two82-test/57-output count replays and two36-member contextual replays reproduce
all selected numerical outputs with network access blocked. The separate
standard-library SDK and source-concordance replay also pass. No earlier
complete numerical package is removed or replaced by these delivery records.
Website67455da and actual Pages artifact14065126605 are verified live:
312 final map values,39 Washington observations/38 rates, King selection
and complete contextual-download hashes pass at both widths. The older392
county selections and51-jurisdiction/306-frame checks retain unchanged count
data and reader-code coverage. Native payload997,324,587/tar999,925,760 are
both below1e9; all31 served HTML/script bodies match. All436 earlier complete
download pins and113 archived models remain unchanged.
See [source qualifications](../SOURCES.md#2026-king-county-native-ballots-cast-successor)
and [production acceptance](../data/participation-access/20261113-king-native-count-refresh-01/website-acceptance.json).

## Current Wayne County native statistical counts

All770 source reporting units are retained, including three zeros and61 labels
without a literal Precinct designation. The main724,872 and separately declared
supplement22,132 form a **derived747,004 administrative composite**, not a
separately printed county parent or qualified unique-person count. Their two
different decoded Excel clocks remain separate, with unknown timezones.
Registrations and native fractions are context only; analysis rates stay held.

| Complete download | Contents |
|---|---|
| [Complete count and contextual-binding analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/complete-analysis.zip) | 100,678,076 bytes/211 members; full51-jurisdiction count baseline, complete native-binding baseline, sufficient factual inputs, code/tests and90 complete runtime/query outputs |
| [Complete selected source SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/complete-count-source-packet.zip) | 16,151,078 bytes/27 members; standard-library offline reproduction of every selected canonical observation |
| [All771 selected canonical observations](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/complete-selected-source-query.json) | All770 literal units, full native vectors/provenance and the separately labeled derived composite |
| [Every native statistical unit and parent](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/complete-statistical-units.json) | Full registration/count/mode/fraction vectors, physical rows and agreeing duplicate parents |
| [Complete native worksheet queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/queries.json) | All physical statistical worksheet rows; missing supplemental modes are not fabricated zeros |
| [Complete main factual worksheets](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/wayne-main.json.gz) | Every sufficient factual cell, exact cache lexeme, number format and source provenance |
| [Complete supplemental factual worksheets](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/wayne-three-localities.json.gz) | The separately declared Belleville/Sumpter/Van Buren report, without copying the main clock or registration frame |
| [Full reviewed registry and bindings](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/complete-source-registry.json) | Exact old preimages, complete new observation pins and four explicit county-mode contextual additions |
| [Offline reproduction proofs](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/offline-replays.json) | Both80-test/90-output byte-exact runs, actual canonical replay and isolated source SDK |
| [Independent statistical verification](https://github.com/hanshanley/margin_of_error/releases/download/participation-wayne-native-counts-20261113-01/independent-statistical-verification.json) | 53,218 original statistical/group/query checks, reused rather than rerun or weakened |

Analysis SHA256
`05fe0e927249eb7cadd37b7028af5549111b21de31621f04d2526a95840b4ebf`;
source SDK SHA256
`68cc5d039c63dd9df14af98db34198a45a1405526c186f8dc45d60fa77839798`.
All20 assets of release444407182 are authenticated/draft then anonymously/public
full-body verified, and the release is immutable. The packet preserves all217
factual worksheets; public replay does not claim extraction of excluded original
publisher templates.

Counts e4bd2004 and native bindings3bcc590d activate together at catalog783199c,
after87 immutable runtime body checks, with zero re-parses or activation builds.
The full83-feature Michigan county reference gains only four explicit mode
bindings; every old reference binding and geometry file remains exact. No
precinct geometry, new statewide count, rate, NORC refit or behavioral estimate
is introduced. See [source qualifications](../SOURCES.md#2026-wayne-county-native-statistical-counts)
and [production acceptance](../data/participation-access/20261113-wayne-statistical-counts-01/website-acceptance.json).
All earlier complete numerical downloads remain available.

## Recorded House swings and unchanged complete queries

The initial map now shows recorded vote-share changes for all50 states,
including Texas+11.97610548 Democratic share points. Hatching flags the17
candidate-coverage/election-scope holds, independently of the33 qualified
behavioral reconstructions. These are held snapshots, not fresh or certified
2026 returns, measured switching or demographic turnout.

The existing complete downloads remain unchanged:
[recorded-count CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-recorded-counts.csv),
[recorded-count JSON](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-recorded-counts.json)
and [complete scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-analysis.zip).
No metadata-only replacement or new numerical model version was introduced.
The [source ledger](../SOURCES.md#recorded-house-swings-default-display-correction)
records the actual native-artifact, production and canonical acceptance.

## Current New Jersey administrative subtotal refresh

Fifteen county observations advance within the existing derived EV + Election
Day + tallied-mail measure; provisionals are excluded. All21 county decisions,
32 native dated contexts and15,766 factual cells remain in the full inputs.
Atlantic's decrease, Union's distinct congressional/municipal scopes, Salem's
same-clock conflict and Cape May's separately accepted native summary remain
explicit. No statewide sum, new rate, unique people or staying-home history is
inferred; model33 and all House/weight outputs are unchanged.

| Complete download | Contents |
|---|---|
| [Complete all-state count analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-analysis.zip) | 15,239,791bytes/141members; full51-jurisdiction baseline, sufficient factual inputs, code/tests and57complete runtime/query outputs |
| [Complete selected source SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-count-source-packet.zip) | 1,961,659bytes/23members; isolated standard-library replay of every selected canonical observation and native component binding |
| [Complete selected-source query](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-selected-source-query.json) | All18 canonical observations in the replacement family, including unchanged observations |
| [All21 county decisions](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/all-21-county-decisions.csv) | Before/after counts, signed changes, native clocks, parent scopes and explicit holds |
| [Every successor/context comparison](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-successor-review.json) | All32 native contexts, full parent vectors and alternative totals; no missing-as-zero |
| [All native factual grids](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-factual-grids.json.gz) | Every complete native measure cell and its reading/provenance metadata |
| [All native controls and queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-native-controls.json) | Every native administrative/accounting query, discrepancy and excluded comparison |
| [Entire accepted native analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-native-analysis.zip) | The complete unchanged21-county source compilation, not a metadata-only predecessor |
| [Complete registry and bindings](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/complete-source-registry.json) | All285 direct native count, component and literal provenance assertions |
| [Offline reproduction proofs](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-derived-county-refresh-20261113-01/offline-replays.json) | Two fresh69test/57output runs, actual canonical replay and isolated source SDK |

Analysis SHA256`f470eeb3229d1779e519147ceaeb0911c7d2df86f3c0261b71cc41ae71be335c`;
source SDK SHA256`04fa0558974404fa49e3de47a6286741b5570072643fb185c0535709484aca56`.
All16 assets of release444238558 are fully authenticated/draft and anonymously/
public verified; the release is actually immutable. Public replay validates
complete permitted factual inputs, not excluded publisher PDF/image extraction.
Source046897e and actual canonical75 affected tests pass.

Counts64e9f92 is active at catalog25abfa3 with54 immutable bodies verified and
no source reparse or website build. Actual production passes306 bindings/51
selectors,14 statewide references, NC100/WY432 selections at both widths,
all252 NJ county/mode/viewport selections,120 changed-source cases and both
full ZIP hashes. The21 public contextual bindings remain; both images reviewed.
Unqueried production HTML/all22scripts equal unchanged website5168917, preserving
its accepted native artifact,436 old pins and113 archived models. See
[acceptance](../data/participation-access/20261113-nj-derived-successors-01/website-acceptance.json).
Every earlier complete download below remains available.

## Current Oregon state reference and model revision 33

Native Oregon **2,019,444 Ballots Counted / 3,109,145 Active Registered
Voters**, printed64.95%, retains clock11/13/2026 | 1:45 AM PT.
All51 jurisdiction shards and earlier source-mode/House numerical outputs
remain exact; only the selected state reference and existing Oregon
registered-source partition advance.

| Complete download | Contents |
|---|---|
| [Complete all-state count packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-or-state-reference-refresh-20261113-01/complete-analysis.zip) | 11,407,111bytes/139members; full accepted baseline, all permitted selected facts, recipes, code/tests and57complete runtime/query outputs |
| [Complete selected factual source SDK](https://github.com/hanshanley/margin_of_error/releases/download/participation-or-state-reference-refresh-20261113-01/complete-count-source-packet.zip) | 41,585bytes/21members; isolated standard-library selected-input replay, not excluded publisher HTML re-extraction |
| [Complete selected state-reference query](https://github.com/hanshanley/margin_of_error/releases/download/participation-or-state-reference-refresh-20261113-01/complete-selected-state-reference-query.json) | Every canonical selected count/registration/clock field and factual binding |
| [Complete scientific model33](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-33/complete-analysis.zip) | 283,098,707bytes/47members; entire model32 and new count packets, code/tests, all48outputs and whole-ZIP exact replay |
| [All51state/DC queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-33/complete-state-control-query.csv) | Updated Oregon reference/registered partition; other50rows exact |
| [All52native controls](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-33/complete-native-control-dispositions.csv) | Complete source, clock, denominator and qualification decisions |
| [All34conditional scenarios](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-33/complete-conditional-registered-scenarios.csv) | Unrounded means, registrations, unchanged weights and false qualification flags; no new scenario |
| [Every before/after state-reference query](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-33/complete-state-reference-change-query.json) | All state/control/scenario change and preservation decisions, with complete selected source facts |
| [All7,575native source-mode group observations](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-33/complete-native-participation-group-controls.csv) | Prior complete NC group observations retained byte-for-byte, not new Oregon group turnout |
| [Complete current native source queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-33/complete-current-native-source-queries.json.gz) | Every previously accepted API/joint group-count cell, including zeros and exact provenance |

Data ZIP SHA256`212ad518ce61bcdc5c32e89769d3187456aa0c2f1ec3b66e9e7929e6d116386b`;
model ZIP SHA256`c3f315eae798b4bdc693afdf1024b710e1bdc3c5ebe9940e17c0b9d315452f05`.
All14/31 release assets are fully verified authenticated/draft and
anonymously/public; releases444190384/444188768 are actually immutable.
Two fresh63test/57output data replays and two5test/48output model replays
pass with external operations blocked/probed; both full model ZIPs are exact.
Actual canonical replays and80 affected source tests in both trees pass.

The same1,655-case Oregon Civic probability yields conditional participant/
complement units2,083,361.267128987.../1,025,783.732871013..., not observed
voters, staying home, independently validated error, or a native-outcome fit.
The separate monthly-registration scenario and held envelope warning remain.
Counts76878ba is active at catalog1f4e6b1. Website5168917 is verified live
and canonically persistent: native Pages43425281622, both exact source guards,
artifact14037436051 at997,241,489payload/999,833,600tar bytes, both below1e9.
All436old pins/113archived models/unrounded33values remain exact.
Unqueried production HTML/all22scripts match; all306bindings/51selectors/
14state-reference cases,100NCcounty/432WYunit selections at both widths,
four-mode Civic/native values and full CSV/group-query hashes pass.
Four production images reviewed. Source70tests/Astro and canonical four-test/
full-release projection regeneration/Astro pass without overwriting independent
package scripts, the older explorer or protected HEAD/index pairs.
See the [acceptance record](../data/participation-access/20261113-or-state-reference-01/website-acceptance.json).
Every older complete release below remains available.

## Current coherent North Carolina counts and native-source revision 32

Preserved accepted predecessor; revision33 above advances Oregon only.

The verified NCSBE state and100county counters now reconcile to **4,243,180**,
with7,885,046 registrations unchanged. The accepted runtime increase is20,078;
the separately dated selected model-reference increase is19,825. All other
50jurisdiction shards,403other NC observations,provider early/mail/demographic
frames and native bindings remain exact. Each source clock is retained.

| Complete download | Contents |
|---|---|
| [Complete coherent data packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-nc-native-count-groups-refresh-20261113-01/complete-analysis.zip) | 19,604,553bytes/141members; full accepted baseline, all permitted originals/facts, reviewed recipe, code/tests and57complete runtime/query outputs |
| [Complete scientific model32](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-32/complete-analysis.zip) | 270,632,645bytes/42members; entire model31 and new data packets, all22outputs, code/tests and whole-ZIP exact replay |
| [All51state/DC queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-32/complete-state-control-query.csv) | Updated NC reference/bookkeeping, with every prior source-weighted mean retained |
| [All52native controls](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-32/complete-native-control-dispositions.csv) | Complete native clock/frame/count/qualification and historical-context decisions |
| [All34conditional scenarios](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-32/complete-conditional-registered-scenarios.csv) | All unrounded means, registrations, weights and qualification flags; no new model or scenario |
| [All7,575native source-mode group observations](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-32/complete-native-participation-group-controls.csv) | Full state/county projections of native aggregate cast counts; not full-election group turnout or individual histories |
| [Complete current native source queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-32/complete-current-native-source-queries.json.gz) | Every native API and327,240joint group-count cell, including zeros and exact field/record provenance |

These are mode-specific administrative observations, not requests or compatible
group-registration denominators. Cutoffs need not align with the all-mode
counter; do not add overlapping feeds. Source gender/registration-party labels
are not silently converted to survey gender or candidate choice.
All34modeled means/Rframes/weights and nine House family/profile outputs remain
unchanged. NC conditional source units4,427,914.405402/3,457,131.594598 are not
administratively observed people or confirmed staying home. The dated old
November6 native snapshot remains historical, not a second current counter.

Every20/24release asset is full-body verified authenticated/draft then
anonymously/public, with actual public immutable releases444146422/444146420.
Data ZIP SHA256`044d0938b21ca738f2fb3996abf8e76518c772b3a8ac4c11c72a65339e59fe40`;
model ZIP SHA256`0a9f9f687fb287c95bae4a89978d94c6a6da36e15afb8aa04841ca558fbac490`.
Both fresh data replays pass48tests/all57outputs; both model replays pass6tests/
all22outputs and whole-ZIP exact reproduction with external operations blocked.
Canonical114affected tests and full replays pass; the isolated source SDK also
reproduces all original queries. Cached routine execution preserves bytes/mtimes.

Counts967054a is active at catalog60bf14d after54immutable body checks, with
all other entries unchanged. Website3cfd938 adds both full group/query links;
70affected tests/Astro and canonical four-test/full-release regeneration/Astro
pass. Native Pages43417847986/guard43417847633 and artifact14033436506 verify
997,241,488payload/999,833,600tar bytes, both below1e9,22unchanged JS bodies,
436old pins and113archived models. Actual unqueried HTML/source bytes match.
Production passes306bindings/51selectors, all100NCcounty/432WYunit choices at
both widths, and four-mode exact Civic/native values plus full CSV/group-query
hashes. Desktop/mobile screenshots reviewed. QA-onlya2fb768 fixes the checker's
generic source-anchor selector without changing application bytes or rebuilding.
See the [acceptance record](../data/participation-access/20261113-nc-native-successor-01/website-acceptance.json).
Every older complete release below remains available.

## Current coherent native counts and ballot-control revision 31

Preserved predecessor; revision32 above is the current NC/count/model successor.

WY native ballots reconcile to191,713 across23counties/432reporting units,
replacing191,688 (+25 across six counties/20units). No registered denominator,
turnout rate, precinct geometry or individual staying-home history is invented.
All34conditional-scenario CSV bytes and accepted survey priors/weights remain.

| Complete download | Contents |
|---|---|
| [Complete coherent data packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-count-reporting-refresh-20261113-01/complete-analysis.zip) | 73,306,625bytes/207members; both full baselines, all permitted inputs, complete recipes, maintained code/tests and90runtime/query outputs |
| [All432current reporting rows](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-count-reporting-refresh-20261113-01/complete-source-reporting-rows.json.gz) | Every native count, registration field, candidate-accounting record, source identity and hold; not geographic allocations |
| [Full native source queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-count-reporting-refresh-20261113-01/complete-native-source-queries.json) | Separate guarded statewide/county/unit ballot controls and complete candidate/overvote/undervote accounting |
| [Complete scientific model31](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-31/complete-analysis.zip) | 251,010,401bytes/32members; full prior30 and new data packets, all17outputs, code/tests and whole-ZIP exact replay |
| [All51state/DC queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-31/complete-state-control-query.csv) | One ballot-only WY reference updated; all other source-weighted means retained |
| [All52native controls](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-31/complete-native-control-dispositions.csv) | Complete source, clock, denominator and qualification decisions |
| [All34conditional scenarios](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-31/complete-conditional-registered-scenarios.csv) | Byte-identical to30; no WY registered scenario or refit |
| [Every before/after control query](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-31/complete-ballot-control-change-query.json) | All52controls and explicit changed/unchanged decisions |

Model31 valid-choice context184,254 includes1,031source-unassigned write-ins
and excludes1,231overvotes/6,228undervotes. Its change from the older183,200
named-candidate context is not participation, vote-share swing or switching.
Both releases are public and immutable; every17/19asset is full-body verified
authenticated/draft then anonymously/public. Two fresh data replays pass33tests
and reproduce all90outputs; two model replays pass7tests/all17outputs and the
whole ZIP exactly. Actual canonical89tests and both complete replays pass.
Original workbook-template redistribution holds remain; complete permitted
factual inputs are supplied, not metadata-only replacements. Older archives stay.

Cataloge7413a1 atomically activates both datasets after87full-body checks.
Website30371c8 current-display integration passes native Pages43405520853/
guard43405520921. Actual artifact14026913742 has997,240,701payload/
999,833,600tar bytes, both below1e9, with436older download pins and113archived
models retained. Production passes all306count bindings/51state selectors,
all432WYunit selections at both widths, and four-mode exact Civic/native
values, CSV hashes and complete ZIP links. Canonical full release regeneration,
focused tests and Astro pass; protected local files/package stay unchanged.
See the [acceptance record](../data/participation-access/20261113-wy-native-successor-01/website-acceptance.json).

## Current native-source context: revision 30

Preserved predecessor; the current complete packet is revision31 above.

All51state rows and34conditional scenario CSV bytes match29, including its
Vermont update. This revision replaces only one obsolete partial Minnesota
source context with complete4,105unit/87county reporting and2,852,618 native
Total Number Voted. Separate7AM3,927,697/Election Day147,357 registration
components do not replace the independently dated November2 stock3,927,036.
All60component conflicts,six excesses,32zeros and null precinct rates remain;
no physical-ballot, unique-person, population or staying-home promotion.

| Complete download | Contents |
|---|---|
| [Complete scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-30/complete-analysis.zip) | 179,023,914bytes/29members; entire prior29 and accepted native source packets, code/tests, all14outputs and exact offline replay |
| [All51state/DC queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-30/complete-state-control-query.csv) | Complete prior selected-frame queries retained byte-identically |
| [All52current native controls](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-30/complete-native-control-dispositions.csv) | One non-selected context updated; all other source/clock/measure/hold decisions retained |
| [All34conditional scenarios](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-30/complete-conditional-registered-scenarios.csv) | Every source mean/weight/qualification retained byte-identically; no new model |
| [Complete native context queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-30/complete-native-context-query.json.gz) | Every4,105 raw source record, count/component/excess/zero decision, all87 parent sums and separate registration fields |
| [All52before/after context queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-30/complete-native-context-change-query.json) | Changed and unchanged controls, not only a selected-row summary |

All16release443999393 assets are full-byte verified authenticated/draft then
anonymously/public. Two fresh extractions pass7tests and whole-ZIP exact offline
replay with network/DNS/children blocked/probed; every14numerical output was
additionally compared individually in both extractions. Independent raw-record
checks and actual canonical34tests/7test/full14output/wholeZIP replay pass.
Earlier complete versions and complete Maryland/VT queries remain.
Website539cc68 current-download activation is verified by native
Pages43395764741/sourceguard43395764723 and actual artifact14023137622:
997,240,655 payload/999,833,600 tar bytes,22unchanged JS bodies,436old download
pins and113old model records retained. Production passes desktop/mobile,
no-JavaScript/blocked-JSON and full CSV hash/current ZIP-link checks, with
screenshots reviewed. The release is public and immutable. See the
[acceptance record](../data/participation-access/20261113-native-context-successor-01/website-acceptance.json).

## Current registered-source-frame model: revision 29

The existing Vermont registered-frame scenario now uses506,830 native
registrations instead of506,512, with its754-case Civic prior and weights
unchanged. Modeled voter/nonvoter source units are327,473.897238/179,356.102762.
These are conditional source units, not observed voters or staying home.
Native311,510 Votes Cast remains context, not a physical-ballot fitting target.
All other50state/51control/33scenario rows remain unchanged.

| Complete download | Contents |
|---|---|
| [Complete scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-29/complete-analysis.zip) | 107,093,238bytes/25members; entire native28 baseline, complete accepted native source packet, code/tests, all11 outputs and exact offline replay |
| [All51state/DC queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-29/complete-state-control-query.csv) | Every state and D.C., source clocks/frames, native counts and holds; no missing-to-zero conversion |
| [All52native controls](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-29/complete-native-control-dispositions.csv) | Full native source scope and dispositions, including separate county/partial/registration-only measures |
| [All34existing conditional scenarios](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-29/complete-conditional-registered-scenarios.csv) | Full unrounded means, accepted Civic weights, conditional assumptions and unqualified population/behavior flags |
| [Complete native group/control queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-29/complete-native-group-control-query.json) | All283parts/247towns/14county controls/state,90 count comparisons and624 printed-percentage checks |
| [Every control before/after query](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-29/complete-registered-control-change-query.json) | All52 controls, not just changed VT; unchanged and replaced records remain explicit |

Both fresh full extractions pass6 packaged tests and reproduce every numerical
output and the full ZIP byte-identically offline, with network/DNS/children
blocked/probed and zero attempts. All13 release443966016 assets are full-byte
verified authenticated/draft then anonymously/public. Independent Fraction
checks and37 targeted tests pass. Maryland's full stock/card/accounting queries
remain in the packet and standalone assets. Earlier complete versions remain.
The existing Civic research details now display all34 scenarios/31jurisdictions
and all51 state/DC frame decisions at website54ce62c. Actual native deployment
43392149287/sourceguard43392149124 and artifact14022130292 pass:
997,240,655 payload/999,833,600 tar bytes,22 unchanged public JS bodies,
436 old download pins and113 old model records retained. Every unrounded new
model value matches the artifact; actual production passes desktop/mobile,
no-JavaScript and blocked-JSON checks plus full numerical CSV hash checks.
Canonical science, display regeneration, focused tests and Astro pass without
overwriting independent package scripts or moving protected HEADs/indexes.
See the [website acceptance record](../data/participation-access/20261113-registered-control-successor-01/website-acceptance.json).

## Newer county House source: complete reconciliation downloads

This is a full secondary-source diagnostic, **not an updated model endpoint or
turnout dataset**. It compares all3,143 factual source units at both recent
snapshots with all3,127 older exact reference counties, preserving3,155 union
queries across50 states plusD.C. and all3,084 sourceh24/h26 pairs.
The exact reference remains49 states: all16 Maine county allocations stay held.

| Complete download | Contents |
|---|---|
| [Complete scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-county-return-concordance-20261113-02/complete-analysis.zip) | 2,066,895bytes/24members; both complete selected factual snapshots, all12,405 reference candidate rows, district controls/audits, recipes/receipts, code/tests and all six numerical outputs |
| [Complete county query JSON](https://github.com/hanshanley/margin_of_error/releases/download/participation-county-return-concordance-20261113-02/county-concordance.json.gz) | Every3,155 unit, native old/newh24/h26 fields, exact reference row, changed fields, rounding intervals and holds |
| [Complete county query CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-county-return-concordance-20261113-02/county-concordance.csv.gz) | Same full query set; structured fields remain JSON and explicit nulls differ from native zeros |
| [All51jurisdiction queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-county-return-concordance-20261113-02/state-queries.json) | Complete per-state record/status/change counts; no sums of reconstructed party votes |
| [All source-change queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-county-return-concordance-20261113-02/source-changes.json.gz) | All3,143 native unit dispositions,175 changed contest totals/20 states and12 reporting-only changes |
| [All exact candidate-vector checks](https://github.com/hanshanley/margin_of_error/releases/download/participation-county-return-concordance-20261113-02/reference-candidate-checks.json.gz) | All3,127 exact D/R/O reference vectors checked against the complete12,405 native candidate rows |

Both fresh full-archive extractions pass16 packaged tests and reproduce every
complete numerical output offline with network/DNS/children blocked/probed,
zero attempts. All nine release443915242 assets are authenticated/draft then
anonymously/public full-byte verified. Processing source03fb69f passes26 focused
repository tests. No publisher prose/application code, private voters or survey
respondents are included. Earlier complete downloads remain available.
Historical bounds include reviewed upstream two-decimal rounding before the
one-decimal publication stage; all2,777 intervals and6,172 current-share checks
pass independent exact-decimal verification. The previous release443910979 is
explicitly superseded for narrower historical intervals, with all assets retained.

There are1,180 contest-total disagreements and two same-total party-share
disagreements against the older exact reference. Washington TN has opposite
party-margin signs, Howard IA needs native reconciliation, and Alexander IL's
secondary1,601 does not repair its older exact zero. Original IL-12 route87123
returned403 and is stopped. AK/CT geography and ME-02 holds are retained.
Rounded percentages never become exact candidate counts; `sp24` is not
House-to-House swing. Existing official HI/WY precedence, nine family/profile
endpoints, NORC fits/weights,33conditional/17held masks and website/count
versions remain unchanged. See [the full source ledger](../SOURCES.md#2026-newer-county-house-source-concordance).

## Vermont native turnout refresh: complete downloads

The full native report now supplies all247 existing municipalities, preserving
all other jurisdictions, separate VT provider early/mail frames and geographic
binding qualifiers. Its283 reporting parts reconcile to14 county controls and
the state:311,510 votes cast,506,830 registered and193,189 included absentee
votes. All90 count comparisons and624 printed percentages match. Six previous
registration-rate holds are explicitly reviewed against the new same-report
frame, not silently discarded or extended to eligible-population turnout.

| Complete download | Contents |
|---|---|
| [Complete all-jurisdiction scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/complete-analysis.zip) | 12,541,210bytes; all51 sufficient baseline/runtime files, all247 native municipal observations, complete nested source analysis, code/tests and offline replay |
| [Complete native-source analysis](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/complete-source-analysis.zip) | 370,732bytes/25members; full factual grids, all cell/group/control queries, source recipes, prior municipal observations and exact code/tests |
| [Complete native factual grids](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/complete-factual-grids.json.gz) | All14 grids/13 pages; values, blank statuses, raw labels, percentages and source geometry |
| [Complete numerical JSON](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/complete-queries.json.gz) | All2,252 selected cells and their full frame/status/provenance |
| [Complete numerical CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/complete-queries.csv.gz) | Same full cell queries; value_json preserves null versus zero and native literals |
| [Complete group/control queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/complete-controls.json) | All283 reporting parts,247 town aggregates,14 county controls, state totals,90 count comparisons and624 printed-percentage checks |
| [All247 reviewed municipal observations](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/reviewed-source-observations.json) | Complete canonical inputs with native source fields, prior qualifications and explicit new registration-frame review |
| [Complete refresh registry](https://github.com/hanshanley/margin_of_error/releases/download/participation-vt-native-turnout-refresh-20261113-01/reviewed-refresh-registry.json) | All3,187 reviewed factual assertions, complete source inventory and pinned sufficient inputs |

Both fresh complete-archive extractions pass37 tests and reproduce all57 batch
outputs and three full native numerical outputs under blocked/probed network,
DNS and children. All11 immutable release443852099 assets are authenticated/
draft and anonymously/public full-byte verified. Catalog9ba97246/counts784e30c6
is active. The coupled website082575f passes native Pages43373889995:
actual997,195,451 payload/999,792,640 tar bytes,436 old download pins and
113 archived models preserved. Actual production checks all306 bindings,
all51 selectors, all247 VT map values/fractions, all six modes and desktop/
phone. Canonical shared code passes37 tests and reproduces57 batch/three
native output files; canonical frontend disclosure changes are surgically
merged without replacing unrelated local loader/geometry work. Neither
source-defined participation nor
registration stocks establish individual staying-home or switching histories.
No new geographic, eligible-population or unique-voter qualification, survey
refit or study-weight change is claimed. All earlier full downloads remain.

## Current native county-count refresh: complete downloads

The same Cape May ballot-count snapshot is now42,442, with the same76,899
native registered-voter denominator and printed55.19%. All50otherstate shards,
allotherNJrecords/provider early-mail frames and existing approved context
bindings are retained. The full128-member packet contains the sufficient
all51baseline and full updated count runtime, not only the changed observation.
Two fresh extractions each pass17tests and reproduce all57full outputfiles
offline; canonical code passes the same tests/reproduction. All eight immutable
release443823002assets are authenticated/draft thenanonymous/public verified.

| Complete download | Contents |
|---|---|
| [Complete scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-count-refresh-20261113-01/complete-analysis.zip) | 12,344,673bytes; complete all-jurisdiction sufficient baseline/runtime, source inputs/reference, code/tests and numerical queries |
| [All selected native-source observations](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-count-refresh-20261113-01/complete-selected-observations.json.gz) | Full19-row accepted NJsource scope; one verified same-measure count successor |
| [Complete registered source packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-count-refresh-20261113-01/reviewed-source-observations.json) | Reusable complete canonical input, preserving all native fields and qualifications |
| [All51jurisdiction dispositions](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-count-refresh-20261113-01/all-51-jurisdictions.json) | Every retained jurisdiction and exact registered scope; not nationwide new-native acquisition |
| [Full reviewed registry](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-count-refresh-20261113-01/registry.json) | Eleven source-fact/count/clock/provenance assertions and unchanged approved county-reference binding |

This count refresh is live at catalogfb3af059/counts64c872ab. Actual production
checks all306state/mode bindings/all51selectors and desktop/phone Cape May
details. The reported registration frame is not eligible-population turnout,
final counting, unique people or individual staying-home evidence. Native
bindings, website source/static payload, House endpoints and study weights are
unchanged. All earlier complete downloads remain available.

## New Jersey complete native tables: integration pending

All21declared county PDFs/58pages are represented by86reviewed numerical
grids,1,472records and15,766measure cells. Complete JSON/CSV exports preserve
values, blank/zero status, source/schema/clock distinctions and cell geometry.
The29-member scientific packet contains all sufficient factual inputs,
processing code/tests and complete numerical queries/control results.
Both fresh extractions pass23tests and reproduce all three full outputs
offline. Immutable release443806852: all eight full assets verified
authenticated while draft and anonymously after publication.

| Complete download | Contents |
|---|---|
| [Complete scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-measures-20261113-01/complete-analysis.zip) | 1,268,193bytes; complete sufficient grids, all numerical queries, source recipes, code/tests and verification |
| [Complete factual grids](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-measures-20261113-01/complete-factual-grids.json.gz) | Every selected administrative/contest/statistical cell; reviewed Sussex image transcription explicitly separate |
| [Complete numerical JSON](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-measures-20261113-01/complete-queries.json.gz) | All15,766measure cells and their full status/frame/provenance |
| [Complete numerical CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-measures-20261113-01/complete-queries.csv.gz) | Same complete cell queries; value_json preserves null versus zero and literal statistical pairs/rates |
| [Complete native-control queries/results](https://github.com/hanshanley/margin_of_error/releases/download/participation-nj-native-measures-20261113-01/complete-controls.json) | All32county observations,1,428checks,19cross-level differences and140unqualified comparisons |

These are source-compilation outputs; the separate Cape May count refresh
above is activated, while broader administrative/model integration remains open.
Keep conflicting Salem snapshots, older Morris definitions, overlapping units,
native negative entries and distinct mail/provisional/machine measures.
Cape May's55.19%is a printed registration-frame percentage, not an eligible-
population turnout rate; reporting remains incomplete/unofficial.
Original document templates, respondent data and staff contacts are not
redistributed. Public offline replay begins from the complete factual grids.
All previous complete downloads remain preserved.

## Official HI/WY update: complete verified downloads

The current research source
`25dcb6be51253a8a3140b55cf222627b03fee2d7` contains complete updated viewers
for all50states, reconditioning only HI/WY across three profiles and families.
Other48whole-state/assumption/seed queries, learned priors, weights and all
33conditional/17held masks remain unchanged. WY's1,031unassigned write-ins
are explicitly included in Other/unassigned with party left blank; overvotes
and undervotes are separate. HI's seven-ballot accounting gap is not repaired.

The complete82,439,184-byte packet contains the entire50,449,445-byte
predecessor, all selected HI/WY factual records/cells, every new numerical query,
exact replay code/tests and sufficient fixtures. Both fresh offline extractions
pass37Python/18client tests and reproduce all82outputs plus both full50state
recorded-count exports;465,552model checks and2,200exported-value checks pass.
Whole workbook templates remain local; replay starts from complete factual grids.
Immutable release443764898: all11full assets verified authenticated while draft
and anonymously after publication. Actual local and production desktop/phone
acceptance passes. Website73d15a1/nativePages43356596811/artifact14007030928
verifies997,194,869payload/999,792,640tar bytes, below1e9, preserving436old
download pins/113archived models. Canonical code reproduces all82full outputs
and both complete numerical exports. Older complete public packages remain
preserved. The broader source/model work and final audit/beautification remain
open; see [remaining tasks](../REMAINING.md).

| Complete download | Contents |
|---|---|
| [Complete scientific packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-analysis.zip) | 82,439,184bytes: entire preceding scientific packet, complete factual grids, all nine result/query sets, code/tests and sufficient inputs |
| [Complete native factual tables](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-native-factual-tables.zip) | Every HI summary/precinct record and every WY cell/cache/formula/format across52sheets, selected full numerical queries, recipes and verification; no workbook templates |
| [Complete selected native queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-native-queries.json.gz) | Every selected unit, candidate, mode, ballot and county/state-control query, with all source-row references |
| [Complete recorded-count CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-recorded-counts.csv) | All50states, both endpoints, D/R/Other-unassigned counts, both change units and explicit model qualifications |
| [Complete recorded-count JSON](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-recorded-counts.json) | Same complete numerical decisions plus explicit official-source revisions and scope |
| [All450state/profile/family comparisons](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-official-refresh-20261113-01/complete-profile-family-state-comparisons.csv) | Full numerical comparison queries; all state/group/flow/assumption/seed arrays remain in the complete scientific ZIP |

## Recorded House counts and behavioral eligibility

The [recorded-count guide](HOUSE_RECORDED_COUNTS.md) separates known source
totals from whether a state can support the model's behavioral reconstruction.
Texas's held counts imply **+11.9761 Democratic two-party-share points**, or
**+23.9522 D-minus-R margin points**. Recorded totals remain inspectable even
when the behavioral comparison is held. The original33conditional/17held masks,
source fits and full simulation querysets are unchanged.

| Complete download | Contents |
|---|---|
| [Complete correction packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-recorded-counts-20261113-01/complete-analysis.zip) | 53,684,336 bytes: every recorded-count/share/change/eligibility query, exact code,37tests/sufficient fixtures and the ENTIRE50,449,445-byte preceding scientific packet |
| [Complete recorded-count CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-recorded-counts-20261113-01/complete-recorded-counts.csv) | All50states, both endpoints, D/R/Other counts, both change units and explicit model qualifications |
| [Complete recorded-count JSON](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-recorded-counts-20261113-01/complete-recorded-counts.json) | Same complete numerical decisions with nulls/booleans and provenance retained |

Immutable science **443665464**: all seven assets full-byte verified authenticated
while draft and anonymously after publication. Two fresh network/DNS/child-
command-blocked extractions each pass37tests and reproduce both complete
numerical outputs.550independent count/share/eligibility checks pass. The entire
preceding packet is retained without claiming a wholesale model rerun.
Unadjusted raw changes from unopposed contests or different coalition labels
are not voter-preference swings. This still uses the explicitly heldNovember7
snapshot; the fresh official HI/WY and NORC-version work remains separate.
No new weights, source fits, vote counts, turnout rates or local allocation.

## Reusable participation update workflow

The [routine command and source-review guide](PARTICIPATION_BATCH.md) cover
shared intake, approved discovery, caching, constrained compilation and resumable
atomic publication. This real demonstration reuses **4,963 accepted AR/AZ/WY
reporting rows**, preserving 113 county parents, 83 unknowns, 22 zeros and all
54 runtime files across 51 jurisdictions. The other48 jurisdictions remain
the accepted baseline, not newly ingested native products.

| Complete download | Contents |
|---|---|
| [Complete workflow packet](https://github.com/hanshanley/margin_of_error/releases/download/participation-routine-batch-20261112-01/complete-analysis.zip) | 15,280,995 bytes: complete sufficient baseline, all permitted supplied snapshots and source packets, every count-runtime/source/jurisdiction query, registry, exact processing code and14workflow tests |
| [Every selected observation](https://github.com/hanshanley/margin_of_error/releases/download/participation-routine-batch-20261112-01/complete-selected-observations.json.gz) | All4,963 full canonical observations and native source fields, not just row counts or metadata |
| [All51jurisdiction dispositions](https://github.com/hanshanley/margin_of_error/releases/download/participation-routine-batch-20261112-01/all-51-jurisdictions.json) | Every retained jurisdiction and explicit registered-source scope; no completeness promotion |
| [Complete source dispositions](https://github.com/hanshanley/margin_of_error/releases/download/participation-routine-batch-20261112-01/complete-source-dispositions.json) | Every registered source's verified observations/unknowns/zeros |
| [Scientific acceptance](https://github.com/hanshanley/margin_of_error/releases/download/participation-routine-batch-20261112-01/scientific-acceptance.json) | Real CLI no-op,60affected tests,two fresh offline14-test/56-output reproductions and precise remaining limitations |

Immutable release **443580352**: all six assets full-byte verified authenticated
before publication and anonymously afterward. Actual cached rerun: zero
requests/parses/compilations/publication attempts, with network/DNS/children
blocked and probed and entire working-directory bytes/mtimes unchanged.
No new native acquisition, nationwide native-adapter rollout, turnout rate,
boundary, model, data activation or website build. New native-binding products
and broader completeness remain separate. Records:
`data/participation-access/20261112-routine-batch-01/`.

## Historical precinct returns: all-state source coverage

The [historical guide](HISTORICAL_PRECINCTS.md) and
[255 state-year decisions](../data/historical-precinct-coverage/20261112-03/queries/all-255-state-year-decisions.csv)
cover **all 50 states plus D.C. in each of 2016, 2018, 2020, 2022 and 2024**.
This means acquired source/query presence, not fully qualified precinct turnout
or geographic completeness. Candidate votes are not ballots.

| Complete download | Contents |
|---|---|
| [All selected years and sources](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-precincts-20261112-01/complete-analysis.zip) | 874,127,644 bytes / 81 members: six ENTIRE component packets, every selected held2022House/2024federal numerical query, all255decisions/frozen inputs/code/tests/proofs. Complete selected queries, not sampled rows or metadata substitutes |
| [OpenElections supplements](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-precincts-20261112-01/openelections-supplements-complete.zip) | All414originalCSVs/1,157,188rows/code/provenance; county partitions, towns and wards keep their native scopes |
| [Official NC2018](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-precincts-20261112-01/north-carolina-2018-complete.zip) | Original ZIP, all183,723rows/16columns/modes, explicit recipe and exact reproducible code |
| [MGGG MD/VA complements](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-precincts-20261112-01/mggg-md-va-complements-complete.zip) | All four native products, complete parsed/raw DBF attributes and VA2020CSV, code/recipes and original ODbL/DBCL notices. MD election-day and publisher-allocated variants remain separate, never added |
| [Official AL/KS/PA factual queries](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-precincts-20261112-01/official-state-complete-factual-queries.zip) | Every selected native-cell query/disposition and all15Kansas grids, code and provenance. Whole workbook/document templates remain local; re-extraction requires the listed separately retained originals |
| [Complete coverage CSV](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-precincts-20261112-01/all-255-state-year-decisions.csv) | All255decisions, full source evidence/scopes, ballot-field counts and explicit false completeness/geometry/turnout qualification flags |

Immutable release **443532631**: all eight full assets verified authenticated
before publication and anonymously afterward. All final ZIP/member checksums,
six nested packets and46archived tests pass. A fresh blocked-network/DNS/
child-command replay reproduces all14coverage/NC2018/MD2018/VA2018/VA2020
outputs; earlier precisely scoped native-field/replay/delta proofs remain.
This is not wholesale multiyear re-extraction. Whole heldMEDSL2022/2024 native
archive rights/version linkage remains unresolved; complete selected numerical
queries are included. No new map, turnout rate, boundary match or live model.
Full records: `data/participation-access/20261112-historical-precincts-01/`.

## Current geographic observations

| Analysis | What it provides | Complete ZIP |
|---|---|---|
| Held AR/AZ/WY reporting rows · county navigation verified live | Connects 4,963 existing source rows to 113 county selectors, preserving 83 unknowns, 22 zeros, all source values, old records, native tables/bindings, other states and early/mail modes. Full sufficient input runtimes, every match query, 57 outputs, code/tests and two offline replays; 38,063,832 bytes / 160 members, all eleven assets verified. Actual desktop/phone 244 county / 276 unit selections and six map clicks. No new rates or precinct polygons; House-comparison correctness is separately corrected below | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-held-reporting-navigation-20261112-01/complete-analysis.zip) |
| Harris County TX counted ballots · verified live | One previously held county observation: 1,392,280 counted ballots, separate 1,393,495 roster voters, all 13 factual rows and native -4,085 discrepancy. Preliminary November 4 report, no new rate or precinct polygons; unchanged 254-county reference, all 508 early/mail county observations and other states preserved. All sufficient full baseline inputs, queries, code/tests and 87 outputs; 68,729,952 bytes / 192 members, two guarded offline replays, 457 frontend checks and all ten full assets verified. Actual desktop/phone map/details/download and Wisconsin/113-model regressions pass. TX1/254, not statewide completion | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-harris-county-counts-20261112-01/complete-analysis.zip) |
| Jefferson County WI ballots and native reporting rows · verified live | One additional county observation (38,414 Ballots Cast / 52,428 Registered Voters), all 32 literal ward-group rows including an observed 0/0 row, full original report, complete sufficient baseline runtimes, every new query/output, code/tests and offline replay. 65,478,892 bytes / 196 members; 684 frontend checks, two fresh 90-output reproductions, all ten full assets verified. Actual desktop/phone eight county clicks and128 ward selections; selector/download metadata corrected after browser QA. Other states/Rock/early-mail/old models preserved; no new precinct polygons, unit rates or statewide completion (WI2/72). Earlier immutable packets retained | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-wisconsin-jefferson-counts-20261112-03/complete-analysis.zip) |

## NORC demographic House transitions

**Current return comparisons use the all-district audit below: 33 conditional
states / 17 held.** Earlier 48/47-state return-control snapshots and their
current-profile estimates are immutable, superseded archives, not current
qualified targets. Their source-fit/historical tests remain preserved, with
negative results and all complete downloads intact.

| Analysis | What it provides | Complete ZIP |
|---|---|---|
| All-district House comparability correction · verified live | All 435 district/candidate queries, pinned native Clerk PDF/facts, 1,400 current candidate rows, frozen controls, all nine sufficient public priors/predecessor results and every corrected state/group/flow/assumption/seed query across three families and three profiles. No source refits or repaired counts; incompatible coverage/count/stage comparisons do not condition election explanations. 450 corrected profile/family/state decisions and 900 mechanism spreads; source-only held scenarios explicitly separate. Complete 50,449,445-byte / 133-member ZIP, all nineteen assets verified. 465,552 independent / 166,188 actual reader checks, six source / 34 frontend tests; two full 79-output offline replays reused only after all 122 processing members remain byte-identical through viewer-only changes, not a claimed wholesale final-ZIP rerun. Actual production 23,562 exact values / 100 state selections on desktop/phone; pointer/keyboard, held cases, source/scale faults, current CSV and cache pass. Native artifact 996,886,705 payload / 999,475,200 tar; all 436 old pins preserved. Massachusetts 2/9-to-5/9 Republican coverage is not a statewide preference swing; matching district IDs alone do not certify boundaries | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-comparability-20261112-01/complete-analysis.zip) |
| Joint administrative participation and House choices · research-only | Thirty new conditional heads / 60 accepted paired heads reused; same five folds, two feature levels and three weight frames. Full 270-category joint and fixed-pair-margin comparison, 540 score queries / 216 pooled scores / 60 predictive queries / 54 estimates / 270 source-simulation rows (600,000 draws) / 18,144 fold stresses. Entry proper scores improve, known-history drop-off worsens, aggregate entry calibration worsens despite proper-score gains; all negative results retained. Only qualified pooled prior-nonvoter reference (403 positive-weight cases); six-cell prior-major reference held whole at every-cell-30. Complete permitted sufficient inputs/code/tests and entire accepted 63,651,646-byte predecessor; 63,962,523 bytes / 29 members. Nine tests / 3,650 independent checks / two fresh nine-output stdlib replays; all 21 full assets verified. Retrospective source diagnostics, not prospective/population/2026 validation or NORC nonvote calibration; no new live map/default/local allocation | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-four-axis-20261112-01/complete-analysis.zip) |
| Fixed-marginal historical House calibration and six current association stresses · verified live | 180 new nested inner fits / 60 accepted outer heads reused; all 270 curves, 30 decisions, 60 outer rows, proper scores and stresses. Per-case full year margins fixed, no outer-label leakage. Historical history log loss 1.313660 to 1.263987; no population/2026 validation. Both whole scientific predecessors, all six current profile-family state/group/assumption/seed runs, 450 comparisons, transformed synthetic priors/feasibility decisions, exact code/tests and every permitted input/query. Neither current profile improves any family's 48-state preconditioning MAE; default stays. 63,651,646 bytes / 124 members; 15 tests, 4,797 nested plus 462,020 accounting/margin checks, two fresh blocked-network stdlib replays matching 60 outputs from 12 independently checked projection inputs. All 22 full assets verified. Website94db6c0 / Pages43233632514: 90,576 new profile values, 45,288 original family values, 3,060 baseline values, 102 pointer selections, 50 summaries, 48 responsive/tab cases, no-JS/fault/cache/late guards; all436old download pins unchanged. Actual payload996851521/tar999444480. No people, per-case predictions, fine cells or local allocation | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-fixed-copula-20261112-01/complete-analysis.zip) |
| Held-out cross-election dependence and identical-margin flows · research-only | Five fixed structural hypotheses / 180 unique cached component fits; same five prior-only folds and three native weight frames. Independent versus paired administrative/House responses, with/without 2020 demographic/geographic predictors; unknowns and contradictions retained. All 75 fold/model/frame sufficient rows, 100 scores, 40 synthetic cells / 10 margin-matching stages, 15 decisions and 5,040 exact fold-stress rows. Same selected-source margins still yield 11.295% independent versus 4.621% paired switching, against 4.599% reported; added demographic/geographic features do not improve overall proper scores versus simpler paired-history. No 2026 calibration or model/UI replacement. Entire predecessor, both policies/numerical-fix history, exact code/tests and seven full outputs; 13 tests / 27,479 independent checks / two fresh offline replays; all 19 full assets verified. 163,404 bytes / 29 members; no persons or per-case predictions/fine cells | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-paired-oof-20261112-01/complete-analysis.zip) |
| Conditional historical House source concordance · research-only | New 2022-to-2024 same-office CES joints with separate administrative histories and reported choices; conditional shared-item coding, not panel-native numeric labels. All 319 public query decisions / two available pooled tables / 317 whole-table holds, eight coarse sufficient cells, five complete outputs, exact code/tests/coding records. CES selected 2,368 cases / 4.5990% weighted D/R switching versus differently selected AP2024 poll-close 79,516 cases / 3.3725%; unmatched source difference, not population/model error or validated staying home/entry. No respondents/private fine cells, state calibration, CIs or model/UI change. 35,562 bytes / 19 members; 14 tests / 14,138 independent SQL/exact-fraction checks / two fresh stdlib-only offline replays; all 15 full release assets verified | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-panel-validation-20261112-01/complete-analysis.zip) |
| Three fixed NORC House model families · verified live | Genuine ridge/boosting/extra-tree source fits; same predictors, weights, holdouts, 48 endpoints, disclosure masks and seed/assumption grids. Ridge retained by source-only preregistered selection; lower return error never overrides historical failure. All150 state/family decisions,300 mechanism spreads,nine validations, three families' full demographic/flow/438-assumption/250-state-seed/1,500-partition-seed outputs, all three synthetic priors, exact fitting/replay code/tests and entire accepted48-state predecessor. 35,332,487bytes/53members; two fresh standard-library offline reproductions match31outputs without private refits or baseline resimulation. Eight tests/52,258checks per new family/3,788cross-family checks. Margin and Democratic two-party-share units remain distinct; retained percentages never halve; no raw respondents, independent behavioral identification or local allocation | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-model-families-20261112-01/complete-analysis.zip) |
| Pennsylvania native House control scope · verified live | 50 states/48 comparisons/two held source scenarios. Complete accepted 1,400-row/435-district native export/audit, all 17 PA districts/34 reported candidates/18 unchanged county-validation exceptions and native clocks. No new counts, alias joins, county sums or zero-fill; omitted write-ins remain separate. Entire accepted predecessor, all eight outputs/438 assumptions/250 state seeds/1,500 partition seeds/1,600 group decisions, sufficient code/tests and every query. Only PA recalculated; other49 numerical rows/full cases reused. Five new tests/1,427 SQL/native checks/52,258 numerical checks/two fresh offline PA-only reproductions. Website8f1f4e6/Pages43152046888 verifies3060values/102clicks/PA scope captions/noJS/faults/all436oldpins/48layouts; eight production images inspected. Conditional reported-candidate reconstruction, not ballots, verified absence or population validation | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-pa-house-native-controls-20261112-01/complete-analysis.zip) |
| Official House endpoint successor · verified live | 50 states/47 qualified comparisons/three held scenarios, full House Clerk 2024 PDF/all 435 districts/native line facts/exclusions and all 50 old/new decisions. Entire accepted NORC predecessor, unchanged fitted priors and Nov 7 current controls, all eight outputs, 432 assumptions/250 state seeds/1,500 demographic seeds, source/tests and every query. Only 33 changed states recomputed; other 17 numerics/full simulations reused. 16 tests, 8,082 independent native checks, 52,216 numerical checks and two fresh offline exact reproductions. Website9bf7f3c/Pages43141953120 verifies3060exactvalues/102actualclicks/all50summaries/6dimensions22options/noJS/faults, all436old download pins and48layouts. Conditional explanations, not identified histories; no private respondents or local allocations | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-clerk-norc-endpoints-20261112-01/complete-analysis.zip) |
| Original NORC-informed demographic House transitions · archived verified predecessor | Learned joint demographic/prior-choice associations; 50 states/35 endpoint reconstructions/15 source-only scenarios, all 1,600 group decisions, 360 assumptions, 250 state seeds/1,500 partition seeds and every flow/query. All permitted fitted synthetic inputs, eight complete outputs, source/tests/checks and entire return-source predecessor. 51,712 independent checks/two fresh offline reproductions. Accepted website aef5122/Pages43130276092 verified all eight House views, six demographic dimensions, 3,060 exact values/102 actual pointer selections, no-JS/fault handling and 436 unchanged old downloads. Private training requires original local files; no respondents/private fine cells exported. Prediction errors remain separate, not behavioral residuals; return conditioning is not independent validation, N/U stay distinct, frame/affinity sensitivity not a CI, no state-to-precinct allocation | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-norc-house-demographic-20261111-01/complete-analysis.zip) |

## Resident context, not voter characteristics

| Analysis | What it provides | Complete ZIP |
|---|---|---|
| Current county/local resident context with matched-family extension · verified live | All 3,144 native counties and 8,303 local profiles / 185 holds; 1,456 new ID/VA/ND/DC profiles with complete point/weight/profile queries, both entire scientific predecessor packets, original inputs, code/tests and exact incremental reproduction; no resident-voter conversion | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-resident-matched-context-20261111-03/complete-resident-dataset.zip) |
| Earlier county/local resident context · retained immutable predecessor | All 3,144 native counties and 6,847 conditional local references / one held reference; both entire predecessor packets, five full ACS originals, all counted block pages, factual BG index, every point/weight/profile, native intake, runtime/compiler/code/tests/checksums. No voter composition, median averaging or inferred MOEs | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-resident-local-context-20261110-02/complete-resident-dataset.zip) |
| Earlier county-only resident context | Complete native county ACS observations and all original inputs/references/code; preserved immutable predecessor | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-resident-counties-20261110-01/complete-analysis.zip) |

## Participation rates and survey frames

The [complete Alaska Senate native-scope experiment](https://github.com/hanshanley/margin_of_error/releases/download/participation-ak-senate-native-controls-20261112-01/complete-analysis.zip)
preserves both differing parents, 288 native rows, all 234 control decisions,
24 candidate/scope checks, six exact-fraction margin diagnostics, all 14,742
earlier crosschecks/215 differences, the whole accepted identifier packet,
original factual AK JSON, policy/code/tests and two fresh offline reproductions.
The 0.036966-point parent sensitivity and four additional internal accounting
checks do not qualify counties, turnout, matched rounds or a new live model.

| Analysis | What it provides | Complete ZIP |
|---|---|---|
| Aggregate-compatible gross-flow bounds · interpretation verified live | All 113 decisions/89 comparable cases/24 unavailable, 356 explicitly conditioned frames, 1,912 sharp bounds/224 holds, 3,824 extremal tables and every endpoint/dual certificate. All 89 central frames permit zero switching. Entire accepted predecessor, sufficient inputs/code/tests, six complete outputs and two fresh offline reproductions; no new fit. Frame assumed, unknown governor Other opaque, separate extrema not additive or jointly attainable, not CIs or net-margin effects. Existing detail/table verified live by Pages43117213469, full1530-value/226-summary browser and no-JS checks;436 old full downloads unchanged | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-flow-identification-20261111-01/complete-analysis.zip) |
| 2026 both-endpoint return-constrained scenarios · atlas-wide correction verified live | All 113 state/office decisions, 89 comparable frames/24 unavailable, 801 fitted cases, 12,816 synthetic cells and 678 native endpoint decisions; both entire accepted source science ZIPs, full return comparisons, new code/tests, all six complete queries/results and two fresh offline reproductions. Nonnegative cells fit both actual D/R endpoints; four Shapley mechanisms include denominator effects with no ad-hoc residual. Fitting is not independent behavioral validation; common-frame size/transition structure are assumed, governor Other remains natively unknown and model-assumed, sensitivity is not a CI or identification interval. Existing single map and both 113-row tables verified on production: 1,530 state/view values, 226 summaries, selection/missing cases, exact original model preservation and 436 unchanged full downloads. Actual Pages run 43106318180/artifact 13893564445; complete operational records under data/return-constrained/20261111-01 | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-return-constrained-20261111-01/complete-analysis.zip) |
| 1996 native state participation and response frames · voting points verified live | All 1,923 rows/19,539 literal cells from the three original race/age, sex/age and citizen-gender tables; all 4,576 metric decisions, 2,600 repeated-total checks, 309 cross-frame count references, 206 explicit no/unknown allocation scenarios, 624 presidential-to-midterm group decisions, 104 same-year controls and 728 same-type presidential overall decisions. Complete originals, entire accepted 1998 science/earlier originals, code/tests and every query/result; eight tests/76,557 independent checks/two byte-identical fresh offline reproductions. Existing closed history exposes 520 adult/103 citizen voting points with separate nonresponse; production 3,016 combinations and all no-JS/fault/late cases pass, old histories/maps/436download pins preserved. Adult/citizen denominators, 96 suppressed and20 rounded-zero-base holds,318 absent citizen decisions and rounding residuals preserved; no sample N/SE/CI, chart splice, cohort, confirmed staying home, local allocation or NORC refit | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-1996-state-points-20261112-01/complete-analysis.zip) |
| 1998 native state demographic points and midterm snapshots · voting points verified live | All 468 source rows/4,680 literal cells, 1,404 metric decisions, 711 source-adult registration/voting points and 349 separate citizenship shares; 1,059 printed source SEs, all suppression/dot symbols/true zeros/two defects retained. The existing closed history section exposes 355 voting points with printed SEs, not margins or citizen-chart connections; full comparisons remain in the download. All 936 2002 group decisions/675 compatible native-label snapshots/104 N-H-API versus all-API holds, 104 source reconciliations and 208 later-overall decisions/204 comparisons. Complete original TXT, whole accepted 2002 archive/full originals/older science, sufficient inputs/code/tests/every query and two fresh offline reproductions; no new CI, citizen turnout, harmonized cohort, model refit or local allocation | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-1998-state-points-20261111-01/complete-analysis.zip) |
| 2026 MEVP direct state participant history and experiences · research-only | All 11 actual state/group profiles across AZ/CA/FL/MI/TX, five national references, 255 state/DC-by-five-group decisions/244 missing, 51 source-column decisions and 663 newly checked facts; all permitted sufficient inputs, whole accepted predecessor archive, methods/access/policy, code/tests and complete queries/results. Reported early voters plus certain Election Day intenders, not population turnout; native first-November-general bins/rounding and multiresponse experiences retained, no first-ever/retention/absence/CI/local allocation or model calibration. Six denied new routes stay stopped; distinct already-held national state columns supply these values | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-mevp-state-profiles-20261111-01/complete-analysis.zip) |
| 2002 CPS reported points and midterm snapshots · source points verified live | All 832 source rows/8,320 metric cells; 693 selected rows/642 distinct geography-frame-category cells, including 540 non-total group rows; all 832 source reconciliations and 104 later-midterm decisions/100 arithmetic comparisons, all XLS/PDF originals, accepted factual/method inputs, whole historical-frame predecessor, code/tests and two fresh offline reproductions. The existing closed history view exposes separate 2002 all-adult/citizen-overall points without invented margins or chart splicing; complete snapshot comparisons remain in the download. Exact old race labels, suppression/defects/PA conflicts and unqualified precision mapping retained; no cohort, significance, 2026 or local claim | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-2002-reported-points-20261111-01/complete-analysis.zip) |
| Demographic/geographic adaptive persistence · complete negative result, no UI promotion | All 215 state/region outer folds, 550 predictions and every inner fit/tuning inventory; all 78 feature and 51 benchmark decisions, 215 outer-fit and complete error/coverage queries, the entire accepted predecessor packet, full Census region PDF, maintained source/tests and exact new-experiment offline reproduction. Sparse age/rurality features do not improve the global baseline; no observed-history or local-transition claim | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-adaptive-persistence-20261111-01/complete-analysis.zip) |
| 2026 conditional demographic transition simulation · verified single-map views | All 50 source states / 300 final and 1,443 grid couplings / 1,500 state and 20,130 nonadditive group seed cases; all 1,530 demographic decisions / 671 disclosed groups, 113 unfitted returns / 89 exact reconciliations, 2,754 historical holds/decisions; both whole predecessor packets, all permitted inputs/code/tests/results and full offline reproduction. Synthetic source-frame scenarios, not identified histories or measured staying home | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-transition-simulation-20261111-01/complete-analysis.zip) |
| 2026 reported swing correction · selectable map views | 89 qualified same-office comparisons, all 113 unchanged models/1,017 scenarios, both full predecessor packets, full FEC workbook/Gazetteer, complete inputs/queries/code/tests/hashes; separate other/unallocated remainder and baseline alignment | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-observed-swing-20261110-02/complete-analysis.zip) |
| 2026 NORC / returns margin bridge · linked swing maps | 113 conditional office/state estimates and 1,017 declared strength scenarios, all sufficient whole-state moments and return/poll facts, full accounting/code/tests; not causal persuasion or measured staying home | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-return-attribution-20261110-01/complete-analysis.zip) |
| 2026 statewide demographic models | 671 source-weighted model shares, all 1,530 state/group query decisions, explicit sparse/disclosure holds and D.C. absence | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-civic-state-demographics-20261108-01/complete-analysis.zip) |
| 2026 reported already-voted responses | 124 supported overall/age response profiles across 49 source states; all 306 decisions/612 stage cells, opaque future/unknown remainder and 182 holds; not verified turnout | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-civic-reported-stage-20261109-01/complete-analysis.zip) |
| 2026 model by recalled response block | 77 supported current-state/retrospective-contest classifications, all102decisions; opaque other/unresolved responses are not prior nonvoters or population transitions | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-civic-history-classifications-20261109-01/complete-analysis.zip) |
| Every-state demographic participation | Complete 2022/2024 state age, sex, education and exclusive race/Hispanic-origin rates, all outcome classes and small-sample diagnostics | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-state-demographics-20261108-01/complete-analysis.zip) |
| Every-state registration-supported groups | 2022/2024 voting within documented CPS registration-supported frames; all 1,734 group decisions, registration unknowns and full voting-response denominators | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-registered-groups-20261109-01/complete-analysis.zip) |
| Four-election CPS participation frames | All-state 2018/2020/2022/2024 citizen and registration-supported snapshots; 3,468 queries and 1,734 same-type comparison decisions with source breaks and missing endpoints explicit | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-four-year-frames-20261109-01/complete-analysis.zip) |
| Historical demographic CPS frames | Native group counts, percentages, nonresponse scenarios and same-type histories | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-group-frames-20261108-01/complete-analysis.zip) |
| Historical state CPS frames | State voting/registration pairs and separate AP frame diagnostics | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-cps-state-frames-20261108-01/complete-analysis.zip) |
| Historical AP participation | Selected 2018/2020/2022/2024 broad source-weighted shares and every selection decision | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-ap-history-20261108-01/complete-analysis.zip) |
| Historical AP state-group models | 1,603 supported state/year/group cells with separate poll-close/final views; all 12,138 query decisions, native-category and source/disclosure holds | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-ap-state-demographics-20261109-01/complete-analysis.zip) |
| Same-type AP source-model contrasts | 505 state/group/pair arithmetic contrasts for 2018–2022 midterms and 2020–2024 presidential elections; all 6,426 decisions, not observed turnout changes | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-ap-state-contrasts-20261109-01/complete-analysis.zip) |
| Civic 2026 estimates | Reviewed broad source-weighted participation and transition outputs | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-civic-estimates-20261108-01/complete-analysis.zip) |

## Partial reported counts, not group turnout

| Analysis | What it provides | Complete ZIP |
|---|---|---|
| Louisiana source-native early race/sex/method compositions · research-only | All 64 parishes plus separate state parent/1,040 count cells; 455 own-VOTES composition rows, 260 margin accounts, 130 opaque-subset decisions, 16 parent checks and 51 state/DC coverage decisions. Full official PDF/text/two-engine factual evidence, policy/provenance/access holds, code/tests/results/every query and two fresh offline reproductions. Native early/absentee VOTES 536,190, not full-election ballots or unique people; 278-unit sex residual/21 zeros retained, no group registration/turnout, N/CI, FIPS/map approval, racial aliases, unions or choice inference | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-louisiana-early-groups-20261111-01/complete-analysis.zip) |
| Utah four missing county count successors · verified live | Explicit Piute/Kane/Millard/Cache native ballot totals; all 29 selected county observations, 151 archived records, 174 mode rows and 29 reference decisions; entire accepted predecessor, sufficient new factual cells, code/tests, both runtimes and two fresh offline reproductions. Existing 19 counts/18 rates and early/mail frames preserved; six counts remain unknown/withheld, same 2024 contextual shapes, no new rates or statewide total | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-utah-count-successors-20261111-01/complete-analysis.zip) |
| New Jersey complete contextual county bindings · verified live | All 21 selected county source identities in four modes, retaining 19 accepted hashes and qualifying Essex/Hudson on unchanged 2024 reference bytes; all three whole predecessor packets, full native/reference inputs, generic compiler/contracts/code/tests, all queries and both runtime datasets. No changed counts/rates, repaired shapes, precinct allocations or certified election-boundary claims | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-new-jersey-county-bindings-20261111-01/complete-analysis.zip) |
| New Jersey two held county count gaps, complete 21-county query | Essex/Hudson November 10 EV+ED+mail-tallied subtotals; complete 46-row native factual query, all 21 selected county observations, both entire prior scientific archives, generic append-only compiler/contracts/code/tests/runtime and fresh offline reproduction. Blanks, mixed source clocks, processing conflict and excluded provisionals retained; no new rates, unique-voter claims or geometry approval | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-new-jersey-county-gap-20261111-01/complete-analysis.zip) |
| Canonical native count/reference bindings and coverage, verified live | All 14,470 queries, 11 mapped layers, 134 county/local and eight municipal bindings, five full reporting tables, sufficient held inputs/full unchanged references/original oracle/contract/code/tests and exact offline reproduction; no new source or geography approval | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-native-bindings-20261111-02/complete-analysis.zip) |
| Canonical 2026 state/provider and county/local count migration, verified live | Every sufficient accepted aggregate input and all 24,827 full source appearances, 306 exact original-reader view comparisons, original shared contract, code/tests and offline reproduction. Retains zeros, unknowns, withheld counts and all prior source science; no new qualification or individual histories | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-count-migration-20261110-01/complete-analysis.zip) |
| Minnesota complete native statistics, verified live | All eight sufficient inputs, including the entire prior 80-member archive; 87 counties, 4,105 reported units, 32 observed zeros, 73 qualified source-register fractions and unchanged reference reviews. Full code/tests/exact offline reproduction; no repairs or precinct rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-minnesota-complete-native-statistics-20261110-03/complete-analysis.zip) |
| Nevada distinct county participation snapshots | All18 sufficient inputs/two full PDFs23pages/all147 Clark numerical tables/full held Washoe facts; all17 county decisions with4 observations/13 unknowns,19 native counting groups and136 reference pairs, complete code/tests/exact offline reproduction; no state sum, rates or new precincts | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-nevada-native-counties-20261110-01/complete-analysis.zip) |
| Local source-mode frame review | All58 sufficient inputs/49 full local exports/shared native inputs/all464 reviewed observations/original selectors; all204 before-after decisions,23 changed/181 preserved and full observation queries/code/tests; no count changes or inferred normalized modes | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-native-mode-frames-20261110-01/complete-analysis.zip) |
| Alabama native county Ballots Cast | All11 sufficient inputs/full original workbook/67 county and state factual fields/full2026 county reference; all67 count and2,211 pair queries, literal clocks/printed percentages, code and exact offline reproduction; no analysis rates or new precinct coverage | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-alabama-native-county-counts-20261110-02/complete-analysis.zip) |
| Minnesota native follow-up | All34 sufficient inputs/full current+previous statistics/three full native GIS pages; all87 county and4105 unit/reference decisions,26 unknowns,87 comparisons and13,619 bbox-pair decisions; literal clocks/conflicts/registration frames, full code and exact offline reproduction; no precinct rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-minnesota-native-county-followup-20261110-02/complete-analysis.zip) |
| Four-city native ward references | All160 sufficient inputs/17 full PDFs219pages, all242 source fields/37 rows/37 reference joins,15 Dover pair decisions and all earlier queries/code; source clocks, conflicts, native overlaps and five-generation offline reproduction retained, no repairs or rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-new-hampshire-native-ward-reference-20261110-04/complete-analysis.zip) |
| Massachusetts direct city precinct references | All84 sufficient inputs/four full PDFs648pages/full cityZIP, all307 count/reference joins and99,980 pair decisions; four former holds use original city polygons, exact WKT/clocks/duplicate IDs retained, no clipping or analysis rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-massachusetts-city-precinct-reference-20261110-02/complete-analysis.zip) |
| Massachusetts native local counts | Four full PDFs / 648 pages, 67 sufficient inputs, all 307 reporting rows / 303 reference joins, 351 municipal decisions and 99,484 pair decisions; count disagreements, zero registers, split-parent/invalid-shape holds and exact offline code retained, no analysis rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-massachusetts-native-local-counts-20261110-01/complete-analysis.zip) |
| Three-city native ward counts | 17 full PDFs / 219 pages, 140 sufficient inputs, all 242 prior fields / 37 rows, 31 reference decisions, 36 Nashua pair decisions and six Dover holds; source amendments and separate federal-only counts preserved, no analysis rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-new-hampshire-native-ward-reference-20261110-03/complete-analysis.zip) |
| Manchester / Concord native ward counts | All17 full PDFs /219 pages,124 sufficient pins, all242 prior fields/37 rows,22 reference decisions,45 Concord pair decisions and15 held wards; declared native datum, unrepaired overlaps and no analysis rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-new-hampshire-native-ward-reference-20261110-02/complete-analysis.zip) |
| Manchester native ward counts | All16 full PDFs /218 pages, 93 input pins, all242 prior city fields/37 ward rows, 12 native ward-count joins and six unrepaired overlap decisions; current municipal context, not certified2026 legal precincts; no rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-manchester-native-ward-reference-20261110-01/complete-analysis.zip) |
| New Hampshire four-city source counts | All 15 native PDFs / 217 pages, 242 source fields, 259 reference decisions, four city snapshots and 37 table-only wards; older municipality context, source discrepancies and register definitions retained, no analysis rates | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-new-hampshire-native-cities-20261110-02/complete-analysis.zip) |
| Illinois source-region county context | All 216 source queries / 204 context decisions / two frames; 102 county-named records and six unallocated city records per mode, not whole-county counts or qualified authority territories | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-illinois-county-context-20261110-01/complete-analysis.zip) |
| Alaska partial native geographic ballots | All 402 shape decisions and 523 count queries; 81 valid unrepaired app-reference shapes, 321 topology holds; pooled/overseas units unallocated and all rates withheld | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-alaska-native-display-20261110-01/complete-analysis.zip) |
| Maine partial locality activity | All 1,168 source-region / 1,056 contextual-reference queries and two frames; 480 mapped, 104 source and 48 reference holds per mode; no county/precinct allocation or historical-count transfer | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-maine-locality-activity-20261110-01/complete-analysis.zip) |
| Connecticut native town counts | All 169 native town VV observations plus separate Total, eight native column comparisons, both source versions and full held 2024 contextual shapes; no rates or county/precinct allocation | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-connecticut-native-towns-20261110-01/complete-analysis.zip) |
| County early/returned activity | All 102 state/mode decisions and 6,371 regional queries; 63 complete county frames in 39 states, originals/references/code; separate source activity, not full-election turnout | [Download](https://github.com/hanshanley/margin_of_error/releases/download/voter-provider-county-frames-20261109-01/complete-analysis.zip) |
| 2026 provider demographic frames | All 408 state/mode/dimension decisions, 135 native group counts, own-frame compositions and explicit parent mismatches; no population turnout denominator | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-provider-demographic-frames-20261109-01/complete-analysis.zip) |

## Administrative controls and conditional counts

| Analysis | What it provides | Complete ZIP |
|---|---|---|
| 2026 same-age registration-frame source units | All 255 state/age decisions, one unvalidated SC 65+ group-specific model/stock scenario, native boundary and missingness holds; not observed group turnout | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-age-register-frames-20261109-01/complete-analysis.zip) |
| California dated registration evidence | Complete county/age/preregistration accounting, dated reference and all prior state estimates preserved; not group turnout | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-california-register-frame-20261108-01/complete-analysis.zip) |
| Current state controls | All state/D.C. decisions, updated existing VT registration frame, separate Maryland dated registers/unofficial card references, 34 unvalidated conditional scenarios and complete earlier baselines; not 34 states or group turnout | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261113-29/complete-analysis.zip) |
| Mississippi multiyear frames | October2022/2024/2026 registration stocks, two unvalidated historical CPS marginal-ratio scenarios, all source decisions and held CPS/Civic comparisons | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-mississippi-register-history-20261109-01/complete-analysis.zip) |
| Historical administrative controls | Source-specific 2018-2026 comparisons, holds and registration-frame scenarios | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-controls-20261108-02/complete-analysis.zip) |
| Historical EAC state controls | Complete state/year grid, selected native references and separate Alaska scenarios | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-eac-state-controls-20261108-01/complete-analysis.zip) |
| Wyoming statistics | Native 1978-2026 primary/general statistics and same-type comparisons | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-wyoming-statistics-20261108-01/complete-analysis.zip) |
| Wyoming registration snapshots | Dated registers, accounting checks and separate conditional source frames | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-wyoming-registration-20261108-01/complete-analysis.zip) |

## Contest and geography context, not turnout

| Analysis | What it provides | Complete ZIP |
|---|---|---|
| County resident context, all states and D.C. | All 3,144 native county profiles, all five full ACS originals, complete Gazetteer, 51 unchanged references, native/runtime queries, maintained code/tests and exact offline reproduction; resident context, not voter composition or turnout | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-resident-counties-20261110-01/complete-analysis.zip) |
| Exact House comparison | County/county-district candidate counts, source screens and complete exclusions | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-house-exact-panel-20261108-01/complete-analysis.zip) |
| Senate identifiers | Native candidate-unit records with separately qualified reference identifiers | [Download](https://github.com/hanshanley/margin_of_error/releases/download/participation-senate-identifiers-20261108-01/complete-analysis.zip) |

The explorer's historical observations, original-source archives and other
complete datasets remain in its [complete-data section](https://www.themarginoferror.com/voter-participation/#downloads).
Privately supplied AP/Civic respondent files and private fine cells are not
redistributed. Their public packages use reviewed aggregate inputs.

## Versions and provenance

Current links above select reviewed versions, not replacements of older releases.
The earlier state-control [version 01](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-01)
and [version 02](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-02),
state-control [version 03](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-03)
and [version 04](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-04),
the New Mexico [version 05](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-05),
the Delaware [version 06](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-06),
the Arkansas [version 07](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-07),
the Washington [version 08](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-08),
the Arizona [version 09](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-09),
the Virginia [version 10](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-10),
the Alaska [version 11](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-11),
the South Dakota [version 12](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-12),
the Utah [version 13](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-13),
the Connecticut [version 14](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-14),
the New Jersey [version 15](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-15),
the Oklahoma/Pennsylvania [version 16](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-16),
the Kansas [version 17](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-17),
the West Virginia [version 18](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-18),
the South Carolina [version 19](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-19),
the Nebraska [version 20](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-20),
the Oregon [version 21](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-21),
the Idaho [version 22](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-22),
the Minnesota registered-only [version 23](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-23)
([complete ZIP](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261108-23/complete-analysis.zip)),
the Alabama monthly active/combined [version 24](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-24)
([complete ZIP](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261108-24/complete-analysis.zip)),
the separate D.C. native references [version 25](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-25)
([complete ZIP](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261108-25/complete-analysis.zip)),
the Indiana primary-context [version 26](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-26)
([complete ZIP](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261108-26/complete-analysis.zip)),
the Mississippi October active-register [version 27](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-27)
([complete ZIP](https://github.com/hanshanley/margin_of_error/releases/download/participation-state-controls-20261108-27/complete-analysis.zip)),
and historical-control [version 01](https://github.com/hanshanley/margin_of_error/releases/tag/participation-historical-controls-20261108-01),
remain available.

Use the [source ledger](../SOURCES.md) for hashes, native clocks, full-asset
verification records and source-specific restrictions. The
[detailed package notes](PACKAGE_NOTES.md) preserve the previous README's
download links, commands and dated acceptance records.
