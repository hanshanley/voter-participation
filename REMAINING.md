# Remaining work: participation and election-transition estimates

## December 17: data plan for switching versus stay-home estimates

Switching and stay-home estimates are not yet reliable at any level: aggregate
totals allow zero switching in all 89 comparable cases, the dominant mechanism
survives sensitivity cases in only 17 of 50 states, and there is no national
decomposition. The [data plan](docs/SWITCHING_DATA_PLAN.md) sets out the
evidence needed: certified precinct ballots, matched boundaries, precinct
turnout-history counts, validated benchmarks and complete contest accounting.
It also lists the decisions needed before any voter-file route is used.
The [first data batch](data/switching-data/20261217-01/) adds the North
Carolina pilot and Pew's 2022 benchmarks; NC 2026 boundaries, retention counts
and 2026 validated studies remain blocked. The [NC pilot analysis](data/switching-analysis/20261217-02/)
finds turnout composition explains about 15-25% of the 2022-to-2026 Senate
swing, with the rest within-group vote choice; precinct ecological inference
failed its backtest and is not used for estimates. The [five-state analysis](data/switching-analysis/20261217-states-01/)
extends the turnout-by-party method to CO, KY, LA and MD; other states do not
publish turnout by registered party for both years. The [NC model](data/switching-analysis/20261217-nc-model-01/)
fits a validated hierarchical ecological model by party x race x age: turnout mix
explains +9.3 points (8.6-9.9) of the swing, about 40%, with precinct-level splits.
Next: the same model for states with precinct turnout by group in both years.
The [national model](data/switching-analysis/20261217-national-05/) covers all 50 states and DC at county
level, with population dated to each election day, registered party added in NC, LA, MD and CO and exit-poll checks in
45 states: who voted explains about 28% (26-33%) of the +15.0-point swing (28-33% across population treatments). West Virginia's 2026 county House results were recovered from the state's versioned results
export; North Dakota remains a cross-office comparison because its 2022 House race had no Democrat. Remaining:
replace the 2026 survey proxy with CES 2026 and CPS 2026 when released; party turnout in other states needs the
blocked portals (AZ, FL, IA, MA, NV, NY), Oregon's 2026 report, or decision D1.

## December 16: 2026 group denominator and evidence tiers corrected

The [corrected 2026 release](data/participation2026-corrected/20261216-01/)
fixes a numerator/denominator mismatch: rates calibrated to UF 2026 ballots
had been divided by a 2024 CPS civilian-citizen population, inflating rates
everywhere except Arkansas. They now use UF's own 2026 eligible population. 502 state rows with
fewer than 30 cases and 51 religion-nonresponse rows are withheld, not reported.
Still needed: observed 2026 group eligibility shares, more state survey cases
for small groups, and confirmatory validation, since all historical targets
were already seen. The core estimate tests are not yet part of CI.

## December 11: collector size failure recovered; scientific gaps stay separate

The [collector state recovery](data/participation-access/20261211-collector-state-recovery-01/)
is verified from the original saved capture through hosted activation, complete
public downloads, 320-output offline replay and actual all-state phone/desktop
readers. Exact duplicate factual payloads are losslessly indexed, not discarded;
the 400 MB decoded-state guard remains unchanged. No source was recollected for
the recovery and no website build or model refit was needed. This operational
repair does not supply missing demographic populations or qualify new local
geography. Those source/measurement limitations remain below.

## December 11: all-state source expansion delivered, not universal measured turnout

The [complete additional source packet](data/state-demographic-sources/20261211-01/)
retains all 50 states, D.C. and every existing conditional 2026 group estimate.
It adds Louisiana precinct-by-race registered-stock fractions, SC absentee-race
activity and Arkansas age/sex early counts across 2022/2024/2026, with complete
GitHub inputs, queries, code, tests and a byte-exact offline replay. These are
source-specific additions, not measured group turnout for every state.

Still needed: compatible full-election group participation and matched group
registration/eligible-population denominators beyond supported native frames;
current education/income/religion measurements; and qualified election-effective
local geography before mapping new precinct results. SC returned ballots cannot
be promoted to accepted votes. Arkansas's incomplete group coverage, differing
stocks and absent historical group stocks remain explicit. LA native race is not
a CPS race/Hispanic crosswalk or legal VEP population. No state model is spread
over precinct polygons. The all-state ledger records scoped next-evidence needs
without treating inspected-source gaps as global absence. Older full GitHub
downloads, source stops, estimates and live defaults remain intact.

## December 11: national precinct probe completed; group accuracy is not universal

The [all-state precinct validation](data/precinct-demographic-validation/20261211-01/)
checks every jurisdiction and all currently matched precinct/context sources,
not an NC-only national substitute. Live controls and supported demographic
values pass on phone and desktop; full inventories, native source differences,
498,940 predictions and every negative comparison remain downloadable.

Still needed: compatible 2026 local participation counts, group-specific
registration/eligible-population denominators and election-effective geography
outside supported frames. Direct precinct group truth in this comparison is
supplied by NC only. Its history-credit/registered-stock fractions do not validate
national VEP group turnout or individual nonvoting. Matching aggregate totals
does not identify demographic rates: proportional allocation beats the historical
ecological race alternative here, and unregularized ecological fits are unstable.
Do not silently promote a new default or call those errors population validation.

Resident religion is not supplied by Census, allocated candidate votes are not
independent precinct participation truth, and matching a reference hash does not
certify legal election boundaries. Every state remains in the source-decision
query with its actual supported footprint and next evidence requirement. The
prior country/state conditional estimates, old downloads and source-access stops
remain protected; none is mechanically allocated to unsupported precincts.

## December 11: update transport repaired; scientific coverage limits remain separate

The shared release-read repair is published and its actual hosted publisher
succeeded. It preserves all-state counts, native layers, model values and
source holds; no new model fit or frontend rebuild is needed for this repair.
[Complete coverage queries, full downloads and acceptance](data/participation-access/20261211-all-state-update-repair-01/README.txt)
distinguish all 50 states plus D.C. from the separate 50-state voting-House model.

Every country/state/DC research scope has the same 34 conditional demographic
groups. This does not supply newly observed 2026 group turnout, complete local
coverage, independent religious-population denominators or design intervals.
The latest research reader remains separately downloadable rather than silently
replacing the live Groups default. The population, missingness, geographic and
source-access limitations below remain genuine; the transport fix does not
remove them or retry stopped source products.

## 2026 population iteration: expose denominator sensitivity, retain weak-identification limits

The [current population-reference comparison](data/participation2026-population/20261210-01/)
now supplies all-state/group alternatives using actual2026UFstate VEPtotals,
plus explicit cohort/survival age diagnostics. These do not identify group
eligibility, state/citizen-specific survival, migration or naturalization.
Historical age composition improves with period survival, but conditional
turnout does not consistently improve, so accepted points remain retained.
Both positive/negative state results and the corrected source-date sensitivity
are complete downloads, not an outcome-selected replacement.

The Census download-host access hold still prevents fresh2026basic/ASEC inputs;
no permitted alternative to that blocked product was used. This is an access
constraint, not global source absence. Independent matched2026group populations,
survey design/missingness and validated current outcomes remain genuine needs,
especially for religion/income. Native national/state eligibility-component
aggregation differences remain source-specific and unallocated. No new local
polygons or individual histories are inferred; the live website is unchanged.

## Primary target: 2026, not the historical test election

The [2026-focused research product](data/participation2026-primary/20261210-01/)
now names the target in its reader and every modeled export. All 1,768 estimates
remain conditional. Current2026religion composition and NC native registered-
source fractions are displayed as distinct evidence tiers, not interchangeable
population turnout. Current-source alternatives can differ substantially from
historical-pattern points: the US50Muslim example is 20.3% versus 76.7% under
the same assumed population. This is sensitivity, not a validated correction.

Matched 2026 group-population denominators, design variance and validated current
outcomes remain genuine needs. No native state religion table is supplied here
for IN/MO/ND/UT/WA or D.C.; national shares are not assigned to those states.
Sixteen current-source/population combinations imply rates above100% and remain
explicitly infeasible. Historical2024tests do not establish2026population truth.
The live website and older complete releases are preserved unchanged.

## December 10: every qualified state/group now has an explicit modeled calculation

The [full-coverage pooled research successor](data/all-state-group-pooling/20261210-01/)
provides34source-defined groups for all50states/DC and the country, including
explicitly borrowed references at75state sample zeros. This addresses modeled
coverage and stabilizes historical conditional allocation; it does not create
observed faith populations or qualify every state's population accuracy.
Expanded missingness/reference/population stress and full positive/negative
state comparisons remain accessible in the complete download/offline reader.

Independent current group population frames, design variance, missingness and
current validated demographic outcomes remain genuine scientific prerequisites.
Income/religion retain national priors rather than force a more complex model.
Some state/group errors worsen despite lower averages, and all2024results were
already inspected. No new local polygon allocation, personal sensitive label,
confidence interval or silent live-reader replacement is justified by this work.
The bounded all-state/group improvement is now delivered in the [complete release](https://github.com/hanshanley/voter-participation/releases/tag/all-state-group-pooling-20261210).
Extract its ZIP and open index.html for the offline country/state reader; all
numerical queries, negative comparisons and literal replay remain included.

## December 10: repair audit distinguishes improvement from population validation

The [independent repair audit](data/demographic-repair-audit/20261210-01/)
finds no new arithmetic/native-code defect on the frozen inputs. CPS income
correspondence and conditional allocation improve, but population identification,
nonuniform missingness, current denominators and survey/design uncertainty are
not resolved. All 255 state-income cells permit 0-100% rates under their fixed
aggregate constraints; smaller setting spreads cannot supply confidence intervals.

Corrected in a new complete evidence ledger: sample-zero reference-partition
flags and actual prior-year support, affecting disclosure for 321 state/country
rows without changing any numerical point. Thirty state religion partitions are
incomplete as population references. Seven country-group holds and 105 partial
state sums remain intact; no missing geography becomes zero or a national rate.

Keep historical source descriptions and explicitly conditional research. Withhold
measured2026/significance/population claims; obtain compatible current group
frames and real design information before qualification. Native CPS income editing
is associated with outcome nonresponse, so dropping edited/carried respondents
is not an unbiased fix. New 11-query complete audit and source-specific metadata
do not promote the repair onto the unchanged live website or close independent
population/geographic evidence gaps. No blocked source is retried.
The audit itself is now delivered in a [complete reproducible release](https://github.com/hanshanley/voter-participation/releases/tag/demographic-repair-audit-20261210).
Its corrections are explicit evidence qualifications, not a retuned population
model or a claim that the remaining scientific gaps have been fixed.

## December 10: statistical repairs implemented; population qualification remains open

The [new repaired research product](data/demographic-participation-repair/20261210-01/)
replaces hypothetical income composition with CPS-native family-income/turnout
pairs, selects stronger pooling using 2018->2022 only, and upgrades religion to
CES common-content recorded-voting/post-wave classifications. A genuinely new
2024 CPS income target improves on the common-support weak-pooling comparator;
this is conditional allocation evidence, not a 2026 forecast validation. Every
method and complete query remains downloadable; old science/live data are intact.

Still unresolved: contemporary group population frames, missing-history and
survey nonresponse error, income imputation, fine religious citizen denominators,
and actual design variance. New Pew public all-state/DC broad adult affiliation
tables help assess composition but cannot silently supply those denominators.
CPS replicate-weight sources are stopped; no alternative-client/mirror bypass
or invented intervals is justified. The limited new 15-setting assumption stress
does not replace the old broader grid or eliminate the wide exact feasible limits.
The live website remains the prior separately labeled conditional product, not
this research successor. No new local polygon allocation or measured 2026 group
turnout is qualified, and independent population-validation prerequisites stay open.
The bounded repair/source-discovery release is delivered: [complete download](https://github.com/hanshanley/voter-participation/releases/tag/demographic-participation-repair-20261210).
Its eight-output literal offline replay and complete anonymous public-byte checks
pass; that delivery does not close the population-qualification gaps above.

## December 10: statistical audit keeps the nationwide layer scenario-only

The [numerical statistical audit](data/nationwide-demographic-statistical-audit/20261210-01/)
does not qualify current state religion or income point estimates as reliable
population turnout measurements. Broader model coverage is not broader current
observational evidence. Stronger calibration baselines, outcome-selected support
screens, source sparsity, missingness and weight changes materially weaken the
validation story; exact state-total matching cannot identify the subgroup rates.

Before statistical promotion: expose both prior-year and reference-year support
and borrowing; report validation coverage and several common, outcome-independent
screens; compare richer models with national-pattern baselines; learn pooling
only inside historical training episodes and evaluate an untouched election.
Propagate population/composition, nonresponse and survey-design uncertainty where
actual inputs support it; otherwise retain partial-identification and assumption
stress separately. Independently qualify current group population denominators
and participation evidence. Do not select a replacement from the audit scores or
2026 partisan returns, fabricate design confidence intervals, or label missing
history confirmed nonvoting. Existing historical descriptions remain separate.

The audit itself is complete and reproducible; those scientific qualification
prerequisites remain open. No live model/default, prior dataset, geography or
private disclosure mask changed during this audit.

## December 9: nationwide access no longer stops at the NC pilot

The [new complete country/state product](data/nationwide-demographic-participation/20261209-01/)
supplies uniform conditional 2026 scenarios across six source-defined demographic
dimensions and every state/DC, alongside presidential and midterm source history.
Its complete scope/year grid preserves unsupported historical combinations and
empty reference categories; no source absence becomes zero population. The full
54-member packet reproduces all ten numerical/display outputs offline. Country/
state integration is live and production-verified at website `e75bd1d51ba1850acd0ea06c6dfffd25bccaafd6`,
including complete phone/desktop numerical checks, historical deep links,
no-JavaScript source access and controlled source-outage handling. This delivery
step is complete, not a population or individual-behavior qualification.

This closes neither nationwide measured demographic turnout nor independent
state religion/income population qualification. The new current-religion check
exposes substantial disagreement between assumptions; source-weighting,
nonresponse, frame correspondence and prior transport remain unresolved. The
2022-to-2024 checks condition on known source totals and do not validate actual
2026 individual behavior. No design confidence intervals are fabricated.

Qualified local observations and geographies still determine county/precinct
coverage. A complete statewide scenario is not permission to allocate it locally,
infer individual religion or reconstruct private withheld cells. Preserve both
accepted earlier research packets, old source masks, historical datasets,
switching models and complete downloads while completing consumer verification.

## December 9 follow-up: new direct evidence recovered; current population gaps remain

The [additional-evidence reader and complete queries](data/demographic-participation-evidence/20261209-02/)
now include matched 2026 NC administrative group counts and registration stocks across
100 counties and their native precinct labels. This closes a real input/integration gap;
it is not a nationwide registered-demographic file or a newly approved precinct map.
Native source dates, age-label ambiguity, the older ballot-counter difference and the
separate absentee/history difference remain explicit. No history absence is called staying home.

Direct CES state/religion cells and current SSRS religious-composition questions improve
the research evidence. They do not resolve state population weighting, current religious
population counts, matching/turnout classification, religion-question nonresponse or
survey design uncertainty. The national scenario uses current voter composition rather
than only historical voting priors, but its source/population transport remains unvalidated.
All small-group infeasible cases stay visible. A qualified current state religion rate
still requires the corresponding evidence, not a geographic assignment of religious identity.

The complete 52-scope ledger preserves every state/DC and US50 decision. Administrative
sources not selected in this follow-up are not declared nonexistent. Source-specific
PRRI/Census 403 stops and Pew's account prerequisite are recorded without bypasses or
global unavailability claims. Existing live data, workflows, models, prior pilot and
downloads are unchanged; further geographic/population qualification remains substantive.

## December 9: demographic pilot built; national-first inference remains research-only

The [national/state research pilot](data/demographic-participation-pilot/20261209-01/)
provides a working offline reader, historical CPS/CES source descriptions and transparent
2026 conditional scenarios. Its complete inputs, scenario grid, source decisions, ecological
backtests and extracted replay are available. Current production estimates and maps are unchanged.

National priors plus observed aggregate totals are a more defensible starting point than an
unregularized ecological regression. The NC 2024 and locked 2022 midterm source-frame tests
do not establish nationwide or current group accuracy, and the 2024 method development was
exploratory. The Census-to-precinct path still requires compatible boundaries, demographic and
outcome universes, correct treatment of central ballot units and independent current validation;
this pilot is not such a geographic join. Registered-source fractions, civilian adult-citizen
survey rates and legal-VEP turnout remain distinct.

Religion is directly measured in the CES national source and is also documented in the supplied
Civic codebook, but current weighting/field-period/turnout and state reference qualifications
are not thereby resolved. The pilot assigns no personal religious identity from geography.
State religion scenarios remain explicit holds, and all 2026 centers remain hypothetical,
not newly validated population rates. Original historical CPS input qualifications, including
its nonqualification as a 2026 measurement, are retained. No private respondent/fine-joint
export or previously withdrawn production forecast is introduced by this research packet.

## December 9: newer inputs included; genuine source conflicts remain explicit

The [complete current update audit](data/participation-access/20261209-voting-refresh-01/)
verifies all 50 states' House/turnout model inputs and admits the official Alabama ballot
control that image-only link discovery missed. The live administrative statewide observation
now reports 1,694,318 ballots, with its own registration denominator and preserved election-night
predecessor. The UF benchmark remains a separately labeled estimate, not the same source.

Remaining source issues are substantive, not hidden zeros: the Alabama precinct archive is
300 ballots above the official control in Tallapoosa; three Arizona congressional inventories
and three Massachusetts source-clock revisions retain their explicitly dated last-good counts.
Unsupported or access-stopped archive sources are not represented as newly verified. New House
returns and state ballot controls do not independently validate demographic turnout or identify
who switched or stayed home. Existing reference, stage, source and demographic support gates
are preserved; no new local geographic allocation or private respondent export is introduced.

## November 27: all-state conditional House comparisons

A [separate six-category model](data/statewide-house-transitions/20261127-01/) now provides
switching and no-counted-ballot estimates for every state from whole-state House and turnout
benchmarks. Complete state queries, all sensitivity decisions, matrices, public inputs and
replay code are included. Mathematical/source-constraint checks are not independent validation
of latent histories. Linked participation/choice evidence, source transport, changing candidate
menus and population overlap remain substantive uncertainties; no precinct allocation or
observed first-ever-voting claim is introduced. The all-50-state reader and automatic activation
are now [verified live](data/participation-access/20261128-all-state-house-model-01/acceptance.json),
including actual phone/desktop, exact native artifact, complete downloads and failure checks.

The existing hourly updater is activated for this product: hosted run 46089846614 supplies
the complete all-state model, and unchanged run 46091355864 preserves the active runtime
without another site build. The publicly downloaded complete packet replays all 320 numerical
outputs exactly offline. Remaining uncertainty is substantive: source associations and population
overlap are assumptions, and returned totals cannot identify which individuals switched or did
not cast a counted ballot. These checks do not close independent behavioral-validation or
demographic/local participation-data gaps.

## November 27: outcome validation limits the estimates' interpretation

The [all-state outcome check](data/estimate-validation/20261127-01/) finds material source-model
baseline and change errors: 2.68 Democratic-share points mean absolute difference across
33 comparable House states. Those source-frame changes are not recorded election swings,
and matching conditioned totals is not behavioral validation. The 864 released demographic
fractions below are correctly computed source classifications, **not validated 2026 population
turnout rates**. Matched completed-turnout numerators, population denominators, survey timing
and calibration evidence remain necessary. No scaling to current outcomes is claimed as a fix.

## November 27: broad-group model coverage expanded

The [rounded-rate product](data/civic-group-rates/20261127-01/) now supports **864 of 1,530 queries**,
recovering **193 broad groups** that the earlier exact-count/weight format withheld. The complete
query, source-reduction code and independently verified replay are published; the source itself
has not changed. **666 decisions remain unavailable** because of absent source coverage,
small-category/support rules or withheld demographic definitions. These are survey-model
likely-voter shares, not new administrative participation observations. Matching demographic
participation numerators and population denominators, actual completed-turnout validation and
qualified source timing remain unresolved. Earlier dated coverage counts below are historical.

## November 18: Virginia automatic models and Oregon evidence verified live

Thirteen House states now update all nine variants: 117 frames, up from 12/108; 20 formerly qualified states remain frozen. Oregon's six contests/20 candidates refresh automatically but retain their explicit write-in/model hold. Virginia supplies 11 reconciled contests/47 candidates. Actual hosted revision delivery, 22+171 public/offline outputs, unchanged no-op and 288 production model values pass. Participation coverage does not increase; 259 district comparisons and Senate reader/export agreement 28/28 remain. [Complete numerical handoff, sources, downloads and commands](data/participation-access/20261118-or-va-automatic-models-01/REPORT.md). Two additional CO comparisons remain prepared, not deployed. Earlier coverage snapshots below are historical.

## November 18: RI and PA automatic models verified live

Twelve House states now update 108 existing variant frames automatically; 21 formerly qualified states remain frozen. All 171 public outputs reproduce offline; actual unchanged run 44389935936 preserves the data/runtime and starts zero site builds. PA adds 36,310 candidate votes, not participation observations. 259 district comparisons and Senate reader/export agreement 28/28 remain live; the two additional CO comparisons require undeployed reader support. [Complete numerical handoff, downloads, commands and remaining dependencies](data/participation-access/20261118-ri-pa-automatic-models-01/REPORT.md). Earlier coverage snapshots below remain historical.

## November 18, 2026: district map verified live

The user authorized publication; actual Pages `44321582964` at consumer
`b8d7993f2ee4fbd1fe44537d78f5d07698f801d0` is successful. All 435 districts, 259 qualified comparisons
and 176 hatched holds are live and desktop/mobile verified. Maine16/Senate28
remain verified. All437 complete-download pins and protected local work
are preserved; no acquisition, refit or scientific qualification was added.
[Production evidence](data/participation-access/20261118-district-map-live-01/production-acceptance.json) and
[updated full handoff](data/participation-access/20261118-complete-automatic-products-02/REPORT.md). Earlier deployment-blocked entries below
are historical; the separate scientific evidence holds remain.

## November 18: accepted automatic products and actual map delivery

**435 House and 35 Senate returns refresh, with zero retained races. Eleven House states update 99 variant frames automatically (reported baseline: 4/36); 22 formerly qualified states remain frozen (was 29). Current qualified comparisons: 259 districts, 32 House states and 28 Senate contests.**

**Actual production now passes 28 Senate reader comparisons = 28 exports, and all 16 Maine counties' retained round-one D/R partial counts on desktop/mobile.** Those readers arrived via an independently existing scheduled deployment, not an assistant deployment request. Maine is not final RCV, turnout or a qualified cross-election swing. The new all-435-district map is source-published, built, visually/browser tested and **not live** under the explicit no-Pages-deployment instruction; 259 qualified values and 176 hatched holds are preserved. Dated TIGER display outlines do not certify legal boundaries or remove split-block/effective-plan holds.

Participation has 36,562 source appearances (36,373 reported), including one newly integrated retained official Wyoming statewide observation: 191,713 ballots, no new rate/denominator. Compatible rate coverage remains 4,857 frames in 23 jurisdictions, including eight statewide frames. CA's retained official integration advances 12,898,770 to 13,386,237; a fresh NE capture advances 767,046 to 775,942. These are not unique-person counts or complete nationwide local/group turnout.

RI has one complete transported-prior Senate scenario/nine fits; AL and NM have two partial scenarios/18 fits. Zero empirical Senate respondent models were added. All 171 current numerical outputs reproduce offline and match public bodies; an actual unchanged hosted run preserves the data/manifest and starts zero site builds.

[Complete project handoff and commands](data/participation-access/20261118-complete-automatic-products-02/REPORT.md), [current coverage and full downloads](data/participation-access/20261118-complete-automatic-products-02/coverage-and-downloads.json), [all 50 state guards](data/participation-access/20261118-complete-automatic-products-02/state-guard-matrix.json), [district decisions](data/participation-access/20261118-complete-automatic-products-02/house-district-decisions.csv), [source distinctions](data/participation-access/20261118-complete-automatic-products-02/observations.json), [acceptance and live/prepared evidence](data/participation-access/20261118-complete-automatic-products-02/acceptance.json).

The overall scientific project remains open. Missing identity/category universes, effective-boundary historical returns, matched participation denominators and actual Senate respondent evidence are not resolved by documentation. **Every earlier section below is preserved historical provenance; its 'current', 7-state, 25-reader or Maine-undeployed wording does not supersede this section.** All old complete URLs remain.

## Current automatic partial Senate scenarios: Alabama and New Mexico

The existing hourly pipeline now reconditions two reviewed D/R-only partial Senate scenarios, each across nine assumptions. New Mexico is newly supported using retained FEC identity evidence; Alabama's numerical model is unchanged. This is not a new source acquisition, empirical Senate respondent fit, strict legacy-model refresh or participation observation. Historical Other remains observed; current unreported Other remains unknown.

New Mexico's reported margin change is 20.24898688 pp. Its conditional contributions are switching 4.07369090, modeled nonparticipation 11.18928937, entry 4.60949800 and Other-choice 0.37650861 pp. These are transported synthetic-prior scenarios, not measured behavior or causal explanations. Nine-assumption ranges are not confidence intervals. The model retains its actual native source clock `2026-11-11T16:39:16.795+00:00`. Controlled D+7 and D-13 revisions propagate through all nine scenarios; failed or incompatible revisions preserve last-good results and their own clocks. An actual hosted unchanged no-op is accepted.

Current returns remain 435 refreshed House/zero retained and 35 refreshed Senate; seven automatic House states/63 variant frames, 26 formerly qualified frozen House states; 259 qualified districts, 32 House states and 28 Senate comparisons. The deployed Senate reader still supports 25; tested source supports 28. Maine county and optional Senate reader patches are published and tested, not deployed. No Pages build was requested. Participation remains 36,561 source observations (36,372 reported), 4,857 compatible rate frames in 23 jurisdictions/eight statewide frames, and 671 supported modeled demographic cells out of 1,530 queries. These are source appearances/frames, not unique people or complete local coverage. No participation observations are added by this Senate batch.

[Complete current analytical packet](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-1364db054b24734bc2b8406eca039e8e3c002914a4ff3834eb76a7fc2a3e53de/complete-analysis.zip), 304,421,522 bytes; SHA256 `163d9d99190b9bb72629e83c6bea182d31ae480fce7d536c7a557ad2fd300fd6`. All 161 outputs reproduce offline and match actual public bodies; all 88 count/native bodies and 23 House outputs remain exact. The archive contains complete selected sources, the complete original science, both review versions and fixtures, FEC evidence, actual preceding rolling seed, 26 decisions, 18 scenario fits, all numerical queries, code and tests. No metadata-only replacement.

[Numerical evidence](data/participation-access/20261117-senate-partial-02/observations.json), [acceptance](data/participation-access/20261117-senate-partial-02/acceptance.json) and [coverage/downloads](data/participation-access/20261117-senate-partial-02/coverage-and-downloads.json). Remaining holds require the specific evidence listed there; documenting them does not resolve them or complete the overall project. Earlier dated sections below are historical.

## Current separately versioned Senate partial scenario

The existing hourly source-to-analysis pipeline now supports one reviewed Alabama Senate D/R-only partial scenario across nine assumptions. This is a new conditional numerical product from retained evidence, not a fresh source acquisition, empirical Senate respondent model, strict legacy-model refresh or participation observation. Current unreported Other/write-ins remain unknown; historical Other remains observed. President/House synthetic associations are disclosed transported priors, not Senate fitting. No measured staying-home, first-time-voter, causal or local allocation is claimed.

Alabama's reported margin change is 10.96843457 pp. The four contributions and all nine assumption fits are in the complete downloads. Actual model source clock: `2026-11-10T21:59:55.308+00:00`. A failed or incompatible revision retains this model's own clock and last-good result. Controlled upward/downward revisions and an actual hosted unchanged no-op are accepted.

Returns remain 435 refreshed House/zero retained and 35 refreshed Senate; seven automatic House states/63 variant frames; 26 formerly qualified House states remain frozen. Qualified comparisons remain 259 districts, 32 House states and 28 Senate contests. The live Senate reader still shows 25; the tested source patch supports 28. The new optional panel, Senate fix and Maine partial-county fix are published but undeployed. No Pages deployment was requested. Participation coverage does not increase in this batch: 36,561 source observations (36,372 reported), 4,857 compatible rate frames across 23 jurisdictions including eight statewide frames, and 671 supported modeled demographic cells out of 1,530 queries. These are source frames, not unique people or complete local coverage.

[Complete current analytical packet](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-e7a8cddafaa79c3194f75aa3065f0b316f58aca8d2d2fd2737a98a3794f37eb0/complete-analysis.zip): 303,169,696 bytes; SHA256 `b31b2cd5205d1e090a63fe45f6869ad8224bb3f1a330aa23ca9169a520a3b3b7`. All 161 outputs reproduce offline and match actual public bodies; all 88 count/native files and 23 House outputs remain byte-identical. The packet contains the complete selected source, complete original scientific archive, actual preceding rolling seed, all 26 decisions, nine scenarios, cells, code and tests.

Full [numerical evidence](data/participation-access/20261117-senate-partial-01/observations.json), [acceptance](data/participation-access/20261117-senate-partial-01/acceptance.json) and [coverage/downloads](data/participation-access/20261117-senate-partial-01/coverage-and-downloads.json). The overall project remains open; earlier dated sections below are historical.

## November 17 accepted automatic products and complete downloads

**435 House and 35 Senate returns refresh; no House race is retained.** Qualified current comparisons are **259 districts, 32 House states and 28 Senate contests**. The one district increase from the reported 258 baseline is FL-05 recovering source freshness, not a new boundary qualification.

**Seven House states automatically recondition all nine existing variants:** AR/DE/MN/NM/SD/TN/VT, **63 state/variant frames**, versus the reported 4/36 baseline. **26 formerly qualified states remain frozen**, versus 29; each retains its own counts, dates and exact overlapping guards. No respondent refit or universal behavioral identification is claimed.

California's existing statewide voterTurnout observation advances from 12,898,770 to 13,386,237 using retained official evidence; its older display had 8,928,966. All 58 county observations remain separate. A fresh selected Nebraska administrative capture advances its existing statewide count from 767,046 to 775,942 (+8,896); native registration context is 1,265,162 and printed 61.33%, with no supplied native count clock. These changes add **zero participation observation IDs or new rate/geography approvals**.

The inherited hourly UF v0.3 adapter covers 51 jurisdictions plus a separate U.S. row: 45 estimates, six source-reported counts without independent certification, and one unrecognized source status. These are not 52 certified administrative observations; source-defined denominators, documentation inconsistencies and revisions remain separate.

The new hourly official-candidate adapter separately retains all three Nebraska House districts and 12 literal candidate/party rows. Complete CSV/JSON exports show discrepancies against the national provider without adding the providers or treating absent write-ins as zero. It supplies no participation numerator or conditional-model approval.

Actual selected source **44176337651**, analytical runtime **44180129899** and unchanged no-op **44181283213** are accepted. **22 complete source outputs and 153 complete analytical outputs reproduce offline**, with every public output verified. Controlled +7/-13 revisions propagate through JSON/CSV; unchanged reruns and an outage preserve last-good values and provenance. Controlled revisions are not observed election results.

**Live versus prepared:** the deployed Senate reader still displays 25 of the 28 exported comparisons. The tested 28-comparison reader and Maine partial county-count reader are source-published but **undeployed**. No Pages deployment, redesign or assistant continuation was requested. Legacy frozen scientific comparisons are distinct from current qualified returns.

**Senate models are not absent:** 26 legacy conditional fits are retained with an explicit recalled-president/House synthetic-prior transport assumption. They are not fresh Senate respondent fits. Their frozen prior and current same-seat/stage/provider endpoints need a reviewed, separately versioned bridge before automatic conditioning; a genuinely empirical Senate extension additionally needs matching questions, weights and historical evidence.

[Complete coverage, every state guard and current download pins](data/participation-access/20261117-complete-automatic-products-01/coverage-and-downloads.json), [observations and source distinctions](data/participation-access/20261117-complete-automatic-products-01/observations.json), and [hosted/offline/correction acceptance](data/participation-access/20261117-complete-automatic-products-01/acceptance.json).

The overall project remains open. Missing alias declarations, complete Other/write-in/fusion universes and reviewed provider precedence block further compatible models. Changed/split districts need actual historical reconstruction. Senate conditional estimates need their own reviewed respondent/weight/seat-stage bridge. Source stops remain enforced; unavailable evidence is not replaced with candidate-vote turnout, registration-only numerators or state-to-local allocation. Earlier dated sections below are historical.

## November 17 official identity successor and remaining analytical bottlenecks

Minnesota hosted runtime 44152594587 is accepted: six automatically updating
House states, 54 variant frames, 27 formerly qualified frozen states and all
152 literal offline outputs. Its actual output rolling seed, not its bootstrap
or input seed, is the next analytical predecessor.

South Dakota's remaining Nikki/Nicole identity hold is now supported by one
new official general-election report and the complete existing FEC bridge.
The versioned official at-large source family is implemented and all nine
numerical variants change without respondent refitting. Its complete private
152-output replay and reader tests pass. The successor supports seven states,
63 frames and 26 formerly qualified frozen states; publication and actual hosted
acceptance remain delivery steps, not assumed live functionality.

[All 50 state decisions and exact missing evidence](data/participation-access/20261117-sd-official-name-01/state-guard-matrix.json)
retain overlapping candidate identity, named-minor/write-in/fusion inventory,
source-universe, stage and scientific guards. A local identity report does not
supply statewide results, a complete ballot inventory or turnout observations.
Future compatible counts can update automatically; new identities or incompatible
frames preserve last-good models and visible hold reasons.

The next independent substantive products remain complete official source-frame
reconciliation for the other frozen states, actual administrative participation
and historical comparisons, supported Senate-specific respondent bridges and
changed/split-district historical reconstruction. Candidate votes are not ballots;
registration stocks are not participation numerators. No new participation
observation or new boundary qualification is claimed in this identity increment.

All 435 House and 35 Senate returns refresh. Qualified comparisons remain
259 districts, 32 House states and 28 Senate contests. The prepared reader
accepts all 28; the production reader still displays 25. The Senate reader and
Maine county-count fixes need separately authorized deployment. No Pages
deployment, assistant continuation, redesign or new respondent fit is authorized.
The broader project remains open; completed earlier campaigns stay closed.

## November 17 substantive analytical delivery

Minnesota's complete retained official candidate inventory now resolves its
generic write-in category hold. All nine variants and the complete 152-output
offline package pass, including upward/downward/zero revisions, outage retention
and an unchanged byte-identical repeat. This is tested preparation, not yet
accepted hosted delivery. The actual accepted hosted baseline is five automatic
states/45 frames; the successor supports six/54, leaving 27 formerly qualified
states frozen. No respondent refit or participation observation is claimed.

[All 50 state decisions, overlapping guards and missing evidence](data/participation-access/20261117-minnesota-official-categories-01/state-guard-matrix.json)
are generated from the actual evaluated successor, not manually inferred from
source availability. Complete candidate/write-in/fusion inventories, explicit
candidate identity declarations and protected official-source compatibility
remain separate requirements. Genuine omitted mass must not be erased.

Returns refresh all 435 House and 35 Senate races. Qualified comparisons remain
259 districts, 32 House states and 28 Senate contests; FL-05's restored freshness
explains the one-district increase. Changed/split district electorates still need
compatible historical reconstruction. Senate conditional estimates still require
Senate-specific respondent questions, weights, historical inputs and a validated
seat/stage bridge, not relabeled House models.

Next delivery is the hosted data-only Minnesota successor and identical-input
no-op, followed by the remaining actionable source/category, participation and
consumer batches. Production's 25-versus-28 Senate reader discrepancy and Maine
county-count patch remain deployment-dependent: no Pages deployment is authorized.
The broader project remains open; earlier completed increments below stay closed.

## November 16 Maine county navigation: delivered; results hold retained

Maine's county deep link now works at website `32c9c5d`: **16 selectable,
neutral county outlines** with explicit **2024 reference context** and an
immediate results-unavailable explanation. Desktop/mobile checks, the build
and 77 contracts pass; all 437 prior complete-download pins are preserved.
[Acceptance](data/participation-access/20261116-maine-county-navigation-01/acceptance.json).

This closes the navigation defect, not the underlying county-results hold.
Displaying 2026 county returns requires corrected source candidate vectors
that reconcile to their district totals in a compatible election/RCV round.
No residual is allocated to counties, no unknown value becomes zero, and no
county turnout rate or model estimate is inferred. Existing Maine locality
early/returned activity is a separate unchanged product. The repair and its
actual Pages deployment are complete; do not restart them or the accepted
congressional collection, models or replay campaigns.

## November 16 reviewed automatic analytical handoff

Actual hosted source **43920096796**, data-only consumer **43933156698**, and identical-input no-op **43933995521** are accepted. **435 House / 35 Senate** races refresh through the existing hourly bulk system. Recorded qualification is **32 House states / 28 Senate contests**, versus 32/24; the unchanged deployed reader badges 25 Senate comparisons and retains explicit reader-limit explanations for FL/OH/GA. All 28 are qualified in full CSV/query exports.

**AR/TN/VT automatically recondition all nine accepted model variants** when compatible counts change; the delivered release numerically changes AR/TN. The final replay/display repair preserves all 450 already-published state/variant numerical results. A diagnosed missing per-family endpoint receipt is also repaired: the unchanged strict live loader now accepts the fresh conditional models instead of falling back to embedded older estimates. Unchanged rolling runs preserve the actual last numerical endpoint's receipt. A subsequent physical screenshot review exposed equal array-valued clocks being rejected by the sensitivity reader. The compact exports now use matching literal clock strings; all full scientific results and original clocks are unchanged. Fresh nine-variant ranges are verified in the unchanged live reader, not merely present in a manifest. The other 30 formerly qualified states remain explicitly dated frozen results, alongside all 17 original scientific holds. Every old candidate record remains. All 435 district comparisons remain raw/boundary-held; Senate models lack a reviewed seat/stage/source-to-prior bridge. Candidate totals supply no new turnout denominator. No respondent refit, Pages deployment or assistant continuation is used.

For example, the original ridge Tennessee model now uses D **896,349** / R **1,095,895**, rather than 903,874 / 1,088,370. Its same-office D-minus-R margin change moves **22.417948 to 21.662519 pp**; modeled switching moves **8.908411 to 8.620090 pp**, and modeled net participation **12.351412 to 11.923061 pp**. These are conditional model components, not observed individual behavior. Full-precision before/after counts and points for all nine variants are included in the coverage/download record.

[Full coverage and 15 complete exports](data/participation-access/20261116-congressional-analytical-handoff-01/coverage-and-downloads.json), [hosted/offline acceptance](data/participation-access/20261116-congressional-analytical-handoff-01/acceptance.json), and [production verification](data/participation-access/20261116-congressional-analytical-handoff-01/production-acceptance.json).

Updated: 2026-11-16 UTC. Source catalog: [SOURCES.md](SOURCES.md).

## Automatic national congressional delivery

This section describes the earlier intake-only release, not an open replacement
for the completed analytical handoff above. Its original records and complete
downloads remain pinned.

Nationwide House and Senate collection and downstream delivery are implemented
in the existing hourly workflows, not a race-by-race assistant campaign.
Both real hosted bulk captures refreshed 435 House and 35 Senate contests
(33 regular plus two special), zero retained/held in either chamber. The
explorer exposes every current race/candidate count, literal party, clock and
freshness decision, with all seven full CSV/query products and complete archives.
[Coverage/downloads](data/participation-access/20261116-congressional-automatic-01/coverage-and-downloads.json),
[hosted/offline validation](data/participation-access/20261116-congressional-automatic-01/acceptance.json)
and [production checks](data/participation-access/20261116-congressional-automatic-01/production-acceptance.json)
record the finite delivery and subsequent genuine bulk revisions.

The earlier results channel had 32 qualified statewide House comparisons and
24 qualified Senate comparisons, with 18 House state holds and 11 Senate holds.
The reviewed successor supports 32/28; its 25 deployed-reader Senate badges and
FL/OH/GA reader limits are explicit above. All 435 district comparisons remain
raw, not boundary-qualified. Same-seat regular/special and general/runoff/RCV
identities are never merged. Nonvoting House contests, when advertised, remain
separate from the 435 voting districts.

Candidate votes do not supply a new participation rate, participant count or
group denominator. The reviewed candidate/provider/source-frame bridge is now
delivered: compatible hourly revisions automatically recondition AR/TN/VT
across all nine accepted variants. The other 30 formerly qualified states stay
dated frozen, alongside all 17 original scientific holds; Senate model frames
still lack their reviewed compatible seat/stage/provider-to-prior inputs.
The frozen 33/17 mask, 34 registration scenarios, existing fits and immutable
downloads remain unchanged. No new respondent fit or model-family experiment
is needed to display fresh recorded results.

Civic provider access is still stopped; independent NPR/AP bulk retrieval
succeeded in actual hosted jobs. A future outage is handled per feed/race with
last-good retention and explicit clocks, not a promise of universal access.
The seven unsupported local participation products below are separate and do
not block national congressional discovery, collection or display. No optional
county campaign or assistant continuation is part of this delivery.

## Preserved finite supported analytical release

The requested supported release is complete, not another county milestone.
The existing explorer integrates participation, raw/qualified electoral swings
and assumption-qualified explanations with complete CSV/query downloads and
native source dates. [Coverage and downloads](data/participation-access/20261116-supported-analytical-release-01/coverage-and-downloads.json),
[validation](data/participation-access/20261116-supported-analytical-release-01/acceptance.json)
and [production acceptance](data/participation-access/20261116-supported-analytical-release-01/production-acceptance.json)
pin runtime `9c7117fb` / source `30bb6e95`.

Actual coverage is **4,857 compatible administrative rate frames in 23
jurisdictions**, including eight statewide frames; **33 qualified House
state comparisons** out of 50 recorded comparisons; and **297 qualified
House explanations across nine existing model variants**. The 671 supported
2026 demographic participation cells are separately labeled source-model
estimates, not observed turnout. Counts, rates, geographic coverage and source
refresh appearances are different quantities.

Both reproducible parser defects in the pinned 19-item ingestion queue are
repaired and accepted. Two coupled hosted integration defects are also fixed.
There is **no remaining reproducible implementation defect in this scoped
queue**. The complete [19-item disposition ledger](data/results-intake/source-product-dispositions.json)
distinguishes seven unsupported products, nine external evidence holds and one
native reconciliation conflict. It includes actual dispatch/attempted URLs.
Unsupported products are IN Fulton/Wayne, NH Concord/Nashua, NV Washoe, the
TN precinct report and WI Oconto. Evidence holds are Williamson TN and TX
Wise/Archer/Caldwell/Moore/Cameron/Nolan/Uvalde/Bexar. Mohave's conflicting
native parent and precinct controls require source clarification, not a sum
substitution. Confidence thresholds and original evidence are preserved.

The [versioned eligibility review](data/results-intake/reviewed-eligibility.json)
rechecked all 17 House holds and 51 registration decisions. None currently
resolves its specific evidence requirement. The House holds remain AK, AL,
CA, FL, IL, KY, LA, MA, ME, MS, NC, NJ, NV, OK, TX, WA and WI; Maine's
unmatched RCV round remains distinct from candidate-coverage/count holds.
The other states' candidate-count, unopposed/changed-coverage or multiple-nominee
reasons remain explicit rather than being hidden by a sign rule.
Twenty jurisdictions have no registration scenario; their individual
date/status/population/denominator or sample reasons are retained in the
complete decisions. The supported 34 scenarios span 31 states; no new
probability, qualified control or scientific successor seed is inferred from
a county count.

Missing group denominators, linked choice/participation histories, compatible
district boundaries and RCV rounds remain scientific/source limits. No state
survey is allocated down to local geography; no modeled mechanism is
represented as observed staying home, first-ever voting or newly acquired
eligibility. All omitted frames have machine-readable reasons. Existing 63
other-office source snapshots and 54 conditional models retain their frozen
inputs and are not new comparable-election qualifications.

The assistant continuation **131 ends after final remote acceptance**.
It is not the automatic intake engine. The hourly GitHub source collector
and data-only runtime consumer remain active, using tags for data and only
`main` as a code branch. Old seeds and every immutable download remain.
No optional county campaign, model-family experiment, website redesign or
Pages deployment is part of this release. Unavailable nationwide evidence
does not keep it open indefinitely. The older sections below describe
historical increments and broader evidence backlogs; they do not reopen this
finished release or authorize restarting accepted campaigns.

## Cole automatic intake delivered; continue genuine cross-state gaps

Cole's corrected grid adapter is live: research `f1ae694d`, actual collector
**43779440390** / source `2de89a69`, actual numerical runtime **43781869985** /
`10a60b6a`, using existing website `ca09ebe6`. All 30 pre-existing reviewed rows
refresh automatically, including the separate ABSENTEE row, without inventing
precinct geography. The county count is 29,108; native registration 55,406 and
52.54% remain unqualified source context. The original November 9 clock and
unknown timezone remain; retrieval time is not a new count clock.

The [complete source-query ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/7e2074c3412b68785964315fa9f1932fa832ca35/snapshots/2de89a69a31bc24c6d0732ef618488e8b0157e83198b80532faeadf56fbbb98b/complete-results.zip)
and [complete numerical-query ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-10a60b6a260eeed749ab1ebd97d4a14ca8e560489e1a57235acec21f3fa8ccc3/complete-analysis.zip)
pass 14 and 113 complete offline outputs with no network requests. Actual hosted
587 tests, 11 optional skips and 17 subtests pass; portable Cole tests pass.
All 19 numerical-engine bodies remain unchanged. Actual desktop/mobile checks
pass all six Missouri reader frames, the county and 29 reporting-row details,
withheld rates and full downloads; both images were physically reviewed.
Yellowstone's temporary failure retains 63,982 and its original clock.
No new refit, geographic qualification, website edit or Pages build.
[Acceptance](data/participation-access/20261115-mo-cole-automatic-01/acceptance.json).

There are 18,317 reported refresh appearances across 30 states, not people or
complete county/precinct coverage. The retained Yellowstone record is not a
fresh reported appearance. All 186 prior stops and 51 decisions remain.
Do not repeat accepted Cole, Kansas, Boone, Broome, historical or map-correction
campaigns. The finite all-state false-swing/map-reconciliation fix is delivered;
its broader source, joint-frame, population and boundary limitations are not.

Next, review actionable registered-source/schema failures as shared families,
using retained originals and reviewed templates before new retrieval. Prefer
shared fixes over serial optional county acquisitions or more model variants.
Keep genuine access/authority/identification/boundary holds explicit and do not
close broader prerequisites artificially. Complete substantive actionable
integration, then the requested full audit/fixes, then understated usability
polish. The nationwide parent remains open.

## Single-main cleanup complete; nationwide source integration remains open

Both repositories now have exactly one branch, **main**: research 42 to one,
website 119 to one. All 159 extra branches were removed after all original heads
were preserved in one archive tag per repository. Automatic data now uses the
same-name `results-data`, `participation-data` and legacy
`participation-local-data` tags, not branches.

Research `a132ac4b` and website `ca09ebe6` are public and canonically persistent.
All 67 relevant publisher/collector/runtime tests pass. Two actual live data-tag
writes passed forward-only exact-head publication without changing any data
tree, mutable pointer body, immutable snapshot or complete-download URL.
**Both scheduled data writers are restored and verified active.**
The publication guard prevents future data updates from recreating branches.
No scientific refit or repeated Pages build was needed.
[Acceptance](data/participation-access/20261115-single-main-branch-01/acceptance.json).

Continue the substantive source/frame/boundary gaps, using retained originals
first. Cole's statistical-grid adapter is now delivered as recorded above.
Do not repeat accepted Kansas, Boone, Broome or historical campaigns.
The full project audit and then understated usability polish remain pending.

## Verified Greeley delivery

Kansas's bounded Greeley adapter is delivered: research `a7ff57fa`, actual
collector **43762978023**, numerical runtime **43765536710** / `b598df77`,
reader `8a403f81` and Pages **43767355142** all pass. Full source and numerical
packages reproduce 14 and 113 outputs offline. Actual desktop/mobile checks
cover all 306 frames, nine model controls and the Greeley card; actual native
artifact size caps and all 437 prior download pins pass. Missing native status
now stays unknown. The native count is 460 source-reported voters with the
existing same-report registered denominator 853, not ballots, unique people or
eligible-population turnout. One Kansas county is covered; 104 remain unknown.

The [complete source-query ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/901bd5dee0d15ba4b4e7d1cab42e41257a5b4f1b/snapshots/caefd008479c40846943d3b5754195f9b7143e3957d6b9917f6a9ded86bdcc7c/complete-results.zip)
and [complete numerical-query ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-b598df776c8d6eff91d10c34208e673b4a063cfa5e836adca451cb2c07c4e2c0/complete-analysis.zip)
remain public. Fresh 18,288 refresh appearances across 30 states do not establish
complete county/precinct coverage. All 186 source stops remain.
[Acceptance](data/participation-access/20261115-ks-greeley-automatic-01/acceptance.json).

The subsequent single-main cleanup above is complete and both GitHub writers
are active. The session TOP plan and SQL track the remaining nationwide work.
Nationwide intake, then the full audit, then usability polish remain open.

## Verified Boone intake and last-good website propagation

Boone County's native **67,527 ballots** now pass the default automatic collector.
The reviewed source explicitly binds the native **Ballots Cast - Total** row and
its wrapped mode headers; component totals are checked, not candidate votes.
Native registration **130,157**, printed **51.88%**, report status and
**11/09/2026 1:36 PM** with unknown timezone remain source context.
They do not approve an analytical turnout denominator, rate, precinct join or
local estimate.

The shared projection now preserves last-good revised counts, true zeros and
unknowns after a failed capture when the original observation receipt and pinned
scientific frame agree. Older retained facts cannot overwrite an advanced
baseline; failures remain visible rather than being relabeled fresh.

Actual collector **43757306774** at research `775acae4` and data-only website
runtime **43758889101** / `70a6d9f8` at website `7ae3e65c` are accepted.
The [complete source-query ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/5830f3b29ecd45a861a801775d03112e8a78d83d/snapshots/2e656a4981082b8fea48c7693d1bfbca7f76d285497b1bf832cc32cb42ad8650/complete-results.zip)
reproduces all **14 outputs**, and the [complete numerical analysis ZIP](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-70a6d9f86358b92cb1c33176adf4be97a1076f61390f6b38c01e247a46ea909d/complete-analysis.zip)
reproduces all **113 outputs**, offline with zero network requests.
All 113 public runtime bodies and all 19 packaged engine bodies match their
reviewed sources. Only the directly dependent retention engine file changed.

This capture records **18,287 refresh appearances across 29 states**, not people
or complete county/precinct coverage. All 51 decisions and 186 prior URL stops
remain. Desktop/mobile production checks pass all 306 count frames per width,
the complete current snapshot, nine model controls and existing qualification
holds. All 437 older download pins remain; native payload and tar remain below
the size cap. No model refit, new geographic qualification or Pages build.
Nationwide gaps, the full audit and later usability polish remain open.
[Acceptance](data/participation-access/20261115-mo-boone-automatic-01/acceptance.json).

## Verified unattended Broome report intake

The maintained GitHub collector now automatically captures Broome County's 2026 governor-context ballot report and retains its complete **144 native rows**. Hosted run **43751551942** succeeded at the published adapter revision; this is actual hosted collection, not a local fixture or a promise to retrieve reports manually.

These are **contest-scoped counts, not whole-election turnout**. Different contest controls in the retained source review remain unexplained. No Broome count is promoted to canonical participation, a turnout denominator, a rate, a precinct map or an estimate. True zeros and the source's above-registration fraction remain literal. The municipality report's missing count clock stays missing; the separate summary clock is not borrowed.

The full immutable [current-source query-set ZIP](https://raw.githubusercontent.com/hanshanley/voter-participation/62d3ee2fc1c3fc7b51c899734be4e04d471c6077/snapshots/83900ad4981605f8967a26fe4ab51d7fbaa273579fb52d9acb31f8d51a83c159/complete-results.zip) contains the complete selected facts and queries, code, tests and documented offline replay. Its anonymous public bytes were verified; fresh extracted execution reproduced all **14 outputs**, with zero network requests. All 51 coverage decisions and previous source stops remain. This run records **18,286 native refresh appearances across 28 states**, not unique people or complete local coverage; the Broome rows are excluded from that participation-refresh count.

The existing hourly intake and compatible website/model consumer remain the automatic update path. The numerical engine is unchanged; this source-only delivery starts no website build and claims no new numerical runtime. Nationwide source, population-frame and boundary gaps remain open; the full audit and then usability polish are still pending. [Hosted acceptance](data/participation-access/20261115-broome-scoped-intake-01/hosted-acceptance.json).

## New York automatic-intake access check

Two genuinely independent county routes were checked on November 15, 2026: Allegany's Board of Elections page and Albany's official results archive. Both returned HTTP 403 before an authority page or numerical report could be retained. Neither route is retried through another client, cache, mirror or linked child product. Search snippets and candidate votes are not substituted for participation.

The shared unattended collector now retains these stops, preserving all prior stops, last-good numerical observations, clocks and complete downloads. This adds no counts, estimates, coverage or new numerical download. The hourly collection and compatible website/model update workflows remain enabled; these two route holds do not establish that all New York products are unavailable. [Access record](data/participation-access/20261115-ny-independent-access-02/observations.json).

## Verified historical precinct qualification

**Historical qualification is now integrated, not just inventoried.**
The complete 2016, 2018, 2020, 2022 and 2024 source packet retains all
255 jurisdiction/year decisions and streams 22,830,843 numerical rows across
758 query products. Candidate votes are never substituted for ballot counts.
The 97 geometry-context-only products remain held.

A separate optional download supplies **2,286 Alabama native-unit ballot /
registration fractions**: 1,082 for 2018 and 1,204 for 2020. Another 2,065
pairs remain held: 2,063 zero denominators, one unknown/withheld pair and one
numerator above its matching registration stock. These are source-frame
fractions, not population or demographic turnout, certified precinct boundaries,
cross-year person histories, first-ever voting, switching or staying home.
County, office, election stage, mode and literal native-unit identity are checked;
alternative snapshots and overlapping modes are never added.

All **121,661 older source cells in 18 state shards remain byte-identical**.
The existing 2018/2020 table retains 12,837 zeros, 115 unknown counts and
305 withheld nonintegral counts; raw analytical rates and denominators stay null.
The five-year qualification decisions are available in the complete supplement,
not silently promoted into unsupported table years or new precinct maps.

The immutable complete download includes every permitted numerical input,
all queries and holds, source authority, maintained code, tests and a literal
offline command. A fresh extraction reproduced all 48 outputs byte-for-byte
with zero network requests. Actual desktop/mobile production checks pass
complete sidecar contents, all old source cells, source switching, paging,
zero/unknown/withheld states and native fields. Both actual images were viewed.
This is not a completed full audit or usability-polish claim.

The unattended current-results/count/model pipeline remains unchanged.
Genuine nationwide source, population-frame, identification and boundary gaps
remain open; finish substantive work, then the full audit, then understated polish.
[Acceptance](data/participation-access/20261115-historical-qualification-01/acceptance.json), [all 255 decisions](data/participation-access/20261115-historical-qualification-01/observations.json), [live verification](data/participation-access/20261115-historical-qualification-01/production.json) and [complete downloads](docs/DATA.md#historical-precinct-qualification).

## Verified current-source qualification

**The unattended pipeline now checks mixed-source estimate eligibility for
all 50 states plus D.C.** The added ledger records source population, registration
frame, election stage and endpoint compatibility before numerical updates.
It preserves the existing 33 directional House comparisons, 17 held comparisons
and 34 registered-frame scenarios. Source availability alone does not approve
new probabilities, survey fits, demographic turnout or local allocation.

Actual scheduled collector 43726706434 supplied source `4175130d`
at its truthful older producer `e2efb0bd`. Separately reviewed
estimate engine `85f55ce0` and website workflow
`66f245c9` produced runtime `a41c1024`
in hosted job 43740356899. This reuses automatic collection,
not manual election-result retrieval or a new website build.

The refresh contains **18,285 record appearances across 28 states**, not people
or complete county/precinct coverage. Montana has one fresh appearance instead
of two; all last-good Yellowstone records, including 63,982 native ballots and
their original clocks, remain unchanged. All 51 decisions and 184 URL stops persist.

The complete source/runtime downloads reproduce **14/113 outputs offline**;
all 113 anonymous runtime bodies and the real preceding rolling seed match.
Actual desktop/mobile checks pass every 306 reader frames, the full current
snapshot, nine model controls, 34 scenarios and 51 decisions. Both actual
screenshots were viewed. Frozen study probabilities, weights, fits, existing
qualification masks and every other model-query body remain unchanged.

**This is not nationwide precinct completion.** Historical integration and
genuine access, source-frame, identification and boundary holds remain open.
Finish substantive prerequisites, then the full audit, then usability polish.
[Acceptance](data/participation-access/20261115-current-source-qualification-01/acceptance.json),
[all decisions](data/participation-access/20261115-current-source-qualification-01/observations.json) and
[both complete downloads](docs/DATA.md#current-source-qualification).

## Verified NC/UT automatic intake

**Utah now passes actual unattended hosted capture and data-only website delivery for four reviewed county totals**: Cache, Kane, Millard and Piute. The other
25 counties keep their independently qualified last-good observations and holds;
this is not statewide, precinct-complete or newly certified participation.
Each PDF retains its own printed clock with unknown timezone. API/upload clocks
are separate. Cache/Millard use agreeing embedded-text readers; Kane/Piute use
RapidOCR at two resolutions, the same engine rather than independent algorithms.
No registration denominator, turnout rate, boundary or model is newly approved.

**North Carolina's existing 100-county automatic intake is hardened, not new
coverage. Its required API remains source-stopped: zero fresh updates.**
The full prior body, selected queries, update vector and all 100 last-good county
counts/clocks remain intact. Coherent first-failure recovery and unselected
state-parent rollback guards pass. A shared archived export ID cannot route
Nebraska as North Carolina. The old duplicate NC dispatch is removed.

Source/engine `e2efb0bd` / collector 43725870163,
workflow `ce36ca7e` and runtime `a73df8b1`
/ job 43728465099 are verified. Advancing the engine pin records
the collection-dispatch change; numerical projector algorithms are unchanged.
The hourly GitHub pipeline updates qualified counts and compatible estimates
without assistant retrieval or a Pages rebuild. It does not refit unchanged
survey models or allocate demographic estimates to counties or precincts.

Actual granular refresh is **18,286 record appearances across 28 states**,
not people or complete local coverage. The refresh-appearance changes from the preceding accepted collection are MT +1, UT +4; these are not additional people. All **51 decisions and 184
URL stops** persist. Unchanged canonical code suite: **465 passed /
9 optional skips**. Both full downloads reproduce
**14 source / 113 runtime outputs offline**; all 113 anonymous runtime bodies and
the actual preceding rolling seed match. Actual desktop/mobile checks cover all
306 reader frames, the full current snapshot, every NC/UT county detail, unknowns
versus zero, 14 existing native-map cases and all nine model controls.
Representative actual images were viewed.

**Nationwide intake is not finished.** Genuine source-access, extraction,
historical, model and boundary gaps remain open before the full audit THEN polish.
[Acceptance](data/participation-access/20261115-nc-ut-automatic-intake-01/acceptance.json),
[all decisions and holds](data/participation-access/20261115-nc-ut-automatic-intake-01/observations.json) and
[both complete query-set downloads](docs/DATA.md#nc-ut-automatic-intake).

## Verified ID/RI automatic intake

**Rhode Island now passes actual unattended hosted capture and data-only website delivery for all 40 reviewed source slots**: 39 municipalities plus the separate Federal reporting
unit. Federal is not allocated to towns or precincts. The native statewide zero
is an unqualified backend placeholder, not observed statewide turnout; no
locality sum is promoted to a new statewide count or analytical rate.

**Idaho remains source-stopped: zero fresh updates.** Its complete last-good
count shard, 44 county parents, 986 separate reporting units, native geometry,
qualification masks and original clocks remain exact. County and unit frames
are not additive populations. The retained authority identifies the November 3,
2026 **general election**, not a primary. Twin Falls' registration discrepancy
stays held; the workbook's own clock stays unknown, not borrowed from its parent.

Both adapters guard every locality against rollback from the last successful
capture while using frozen registration templates. Complete prior pin/query/
update validation, partial rollback, malformed source, true zero and repeat
cases pass. Controlled revised inputs are tests, not new publisher observations.
The hourly GitHub pipeline updates qualified counts and compatible estimates
without assistant retrieval or a Pages rebuild. It approves no new rate, map,
demographic turnout, allocation or survey fit; the 33-directional/17-held
comparison policy is unchanged.

Producer `ee9b9cca` / collector 43715085278,
unchanged engine `2e0e2507` / workflow `6cd0fdc4`
and runtime `67db0820` / job 43716771839 are verified.
Actual granular refresh is **18,281 record appearances across 27 states**,
not people or complete local coverage. A temporary Yellowstone County source
failure is not counted as fresh; its last-good observations and clocks stay exact.
All **51 decisions and 184 URL stops**
persist. Canonical tests: **453 passed / 9 optional skips**.
Both full downloads reproduce **14 source / 113 runtime outputs offline**;
all 113 anonymous runtime bodies and the actual preceding rolling seed match.
Production checks cover all 306 frames, the full current snapshot, every ID/RI
parent/unit detail, 14 existing native-map cases and all nine model controls
at desktop/mobile widths. Representative actual images were viewed.

**Nationwide intake is not finished.** Stopped feeds and remaining genuine
source, historical, model and boundary gaps remain open before the full audit
THEN polish. [Acceptance](data/participation-access/20261115-id-ri-automatic-intake-01/acceptance.json),
[all decisions and holds](data/participation-access/20261115-id-ri-automatic-intake-01/observations.json) and
[both complete query-set downloads](docs/DATA.md#id-ri-automatic-intake).

## Current SC refresh and DE/DC access holds

South Carolina's native statewide **2,054,835** participation snapshot now
passes unattended hosted capture and data-only website delivery. Its complete
mode query, printed-percentage anomaly, unknown exact registration stock and
missing count clock remain explicit; publication/certification is not a count clock.

Delaware and D.C. adapters pass full retained-original and revised-input tests,
but their actual hosted routes are **source-stopped: zero fresh updates**.
Their last-good count shards and Delaware's visible statewide mirror remain exact;
D.C. and North Dakota's existing native map bodies also remain exact. Do not retry
or bypass stopped routes. A runtime repair now propagates future same-identity,
exact-prior-view statewide updates to the visible counter, including true zero.
Its controlled revised/zero tests are not new publisher observations.

Source `fc7581a7` / collector 43709515573,
engine `2e0e2507` / workflow `6cd0fdc4` and
runtime `7416e6a3` / job 43710775489 are verified.
The hourly GitHub pipeline, not assistant retrieval, updates qualified counts and
compatible estimates. This delivery starts **no Pages build** and makes no new
fit, demographic-turnout, geographic-allocation or map-approval claim.
Actual granular refresh remains **18,242 record appearances across 26 states**,
not people or complete local coverage; SC's state-only feed is separate.
All **51 decisions and 184 URL stops** persist.

Canonical tests pass **438 / nine optional skips**. Full downloads reproduce
**14 source / 113 runtime outputs offline**; all 113 anonymous runtime bodies and
the actual preceding rolling seed match. Actual desktop/mobile checks cover all
306 reader frames, the entire current snapshot, DE/DC/SC counters, 14 existing
native-map cases and all nine model controls. Representative images were viewed.
The 33-directional/17-held comparison policy is unchanged.

**Nationwide intake is not finished.** DE/DC, ND, FL/NH and remaining genuine
source/history/model/boundary gaps remain open before the full audit THEN polish.
[Acceptance](data/participation-access/20261115-de-dc-sc-automatic-intake-01/acceptance.json),
[all decisions and source holds](data/participation-access/20261115-de-dc-sc-automatic-intake-01/observations.json) and
[both complete query-set downloads](docs/DATA.md#de-dc-sc-automatic-intake).

## Current VA/ND/LA automatic intake

Virginia's 133 reviewed locality parents and Louisiana's newly onboarded
3,783 observations now pass actual hosted collection, complete offline replay
and production acceptance. North Dakota's implemented adapter is source-stopped:
its required full-data feed was denied and was not retried. Its 53 county parents,
358 source-unit rows, native map, counts and original clocks remain last-verified,
not fresh. The entire North Dakota count and native bodies remain byte-identical.
Source `38bda148`, collector 43704470689, engine
`38bda148`, runtime `a8ec8461`
(job 43705844196) and workflow `a8d7b4b7` are pinned.
The hourly source/consumer workflows update qualified counts and compatible
estimates without assistant retrieval or a Pages rebuild for each report.

The actual collector refreshes **18,242 record appearances
across 26 states**, not unique people, disjoint populations or
nationwide local completeness. Louisiana preserves all 258 older observations
and their modes; new rows enter only the official view: 64 parish parents,
3,718 precinct rows and one unselected state control. Its literal **# VOTING**
is source-defined participation, not candidate votes or independently qualified
physical ballots/unique people. Missing clocks/counters remain missing.
Virginia uses locality `ballotsCast`, not precinct `voterTurnout`.
North Dakota keeps native ballot buckets separate from House candidate votes.
No new rate, map, geographic join, survey fit or 33-directional/17-held
comparison qualification is inferred.

Canonical validation passes **397 tests**, with nine optional skips. The complete
source/runtime downloads reproduce all **14/113 outputs** offline, with zero
requests; all 113 anonymous runtime bodies and the actual preceding rolling seed
match. Desktop/mobile production checks cover all 306 count frames per width,
every selected LA/VA/ND parent/unit detail, preserved native maps and all nine
model controls. Eight representative images are physically reviewed and hash-bound.
All 51 decisions and 182 durable URL stops persist.

**Nationwide county/precinct intake is not finished.** Remaining source,
historical, model, boundary and held-extraction gaps stay open before the full
audit THEN beautification. Source failures retain last-good values and clocks.
North Dakota's automatic-refresh child remains blocked, not completed.
[Acceptance](data/participation-access/20261115-va-la-nd-automatic-intake-01/acceptance.json),
[all 51 decisions and source holds](data/participation-access/20261115-va-la-nd-automatic-intake-01/observations.json),
[both complete query-set downloads](docs/DATA.md#va-nd-la-automatic-intake), and
[earlier access-policy receipt](data/participation-access/20261115-louisiana-access-stop-01/observations.json).

## Current Oregon county automatic intake

Oregon's **36 reviewed county observations** now refresh unattended from the
official page's declared turnout API. Collector 43691974826 at producer
`99504042` and runtime `01378416`
(job 43693287439) are accepted. The numerical engine `25239bca` is unchanged.
The two-file reader repair at `9b8d5979` (actual Pages job
43695104630) fixes a current-ZIP link that was stale when native
dataset contents were reused across a count-only update. No numerical engine
pin or source-model refit changed. This corrective reader build is not a build
per numerical activation; all 437 prior complete-download pins remain intact.

The actual collector refreshes **14,326 record appearances across 24 states**,
not unique people, disjoint populations or nationwide local completeness.
Oregon's complete native county query reports
**1,992,463 ballots counted** and
**3,109,123 active registrations**, matching its
independently parsed statewide header. **27 county count values** changed from
the previous saved frame; unchanged values remain present, not discarded.
`IsReported=false` and ancillary zeros do not erase positive native counts or
establish completion. Native county IDs are not FIPS. County clocks retain their
literal timestamps without an invented timezone; statewide `PT` remains separate.
Saved mail/early frames and older state observations are not added or silently
relabeled. All county analytical rates and geographic joins remain held.

Maintained 366 and canonical 372 tests pass. The actual complete source packet
passes 130 portable tests with nine optional original-file skips and reproduces
all 14 numerical outputs offline. The complete runtime packet reproduces all
113 outputs offline; all 113 anonymous public bodies, exact nested source and
actual preceding rolling seed match. Actual no-override desktop/mobile checks
cover every Oregon county detail/current full download, all 306 count frames,
all seven reporting tables (6,660 rows), the preserved native maps and all nine
model controls. Eight representative production screenshots are physically
reviewed and hash-bound. All 51 decisions and the numerical packet's 179 URL
stops persist. A later observed Florida HTTP 403 is separately persisted as the
**180th current URL stop**, without rewriting either numerical ZIP or treating
the retained November 6 Florida evidence as fresh data.

**Nationwide county/precinct intake is not finished.** Arkansas and Mohave holds,
Manchester ward OCR ambiguities, remaining source, multiyear, model and boundary
gaps remain open, before full audit THEN beautification. Separate private Florida
work is not included or claimed live in this acceptance.
[Acceptance](data/participation-access/20261115-oregon-county-automatic-intake-01/acceptance.json),
[all 51 decisions and source holds](data/participation-access/20261115-oregon-county-automatic-intake-01/observations.json), and
[both complete query-set downloads](docs/DATA.md#oregon-counties-automatic-intake).


## Current native JSON automatic intake

Native-source JSON intake and the reporting-table reader are verified through
collector **43682681316**, producer/engine `25239bca`,
runtime `ed6113f1` (job 43684173907) and
frontend `a4ff8b0a` (actual Pages job 43688125297).
The collector refreshes **14,290 record appearances across 23 states**,
not unique people, disjoint populations or nationwide local completeness.
This increment refreshed **1,738 Arizona reporting units across 14 county APIs**
and **432 Wyoming units**; one additional Montana record refreshed compared
with the prior run. Arkansas remains source-stopped; Mohave's 25 Arizona
units remain on a source-schema/semantic hold. Both retain accepted counts and
their original clocks. All 51 jurisdiction decisions and 179 URL stops persist.

The actual browser's AR/AZ/WY reporting-table rejection is repaired with strict
source, identity, complete-vector, count, clock and held-rate checks. All seven
reporting tables (6,660 rows) now load. Alaska's 523 and Hawaii's 496 rows are
separately keyed, immutable **saved** exports, not new automated collectors.
Unknowns remain distinct from zeros; pooled, overseas and mode-specific units
are not residential precinct allocations. No new turnout rate, boundary join,
source-model refit or certification is inferred.

Maintained 360 and canonical 366 tests pass. The actual complete source packet
passes 124 portable tests with nine optional original-file skips and reproduces
all 14 numerical outputs offline. The complete runtime packet reproduces all
113 outputs offline; all 113 public bodies, nested source and actual preceding
rolling seed match. Actual no-override desktop/mobile checks cover all 306 count
frames, all seven tables, current plus original downloads, the preserved
KY/IN/MA/NM/MN maps and all nine model controls. Reviewed production images are
hash-bound. The actual Pages payload (994,246,111 bytes) and tar
(996,843,520 bytes) both remain below 1 GB; all 437 prior complete
downloads and all unrelated/scope bodies are preserved. Numerical updates
activate counts/native data/compatible estimates atomically without rebuilding
Pages; the one-time build here repairs the reader.

**Nationwide county/precinct intake is not finished.** Historical, source,
model and boundary gaps remain open, before full audit THEN beautification.
[Acceptance](data/participation-access/20261115-native-json-automatic-intake-01/acceptance.json),
[all 51 decisions and source holds](data/participation-access/20261115-native-json-automatic-intake-01/observations.json), and
[both complete query-set downloads](docs/DATA.md#native-json-automatic-intake).


## Current Cass/Dunn automatic intake

Cass County, Indiana and Dunn County, Wisconsin are verified through
collector 43676304421 at producer `2fa2b159`,
engine `ec838082`, consumer `7b2cdcf4` and
runtime `1b0bdc1f` (job 43677587999).
Two existing county observations now support unattended revised-report extraction;
the accepted counts remain 9,699 and 19,896, not newly discovered participants.
The actual collector refreshes **12,119 record appearances across 21 states**,
not unique people, disjoint populations or nationwide local completeness.

Cass retains its literal turnout-display numerator, separate registration
reference, partial reporting, simultaneous unofficial/official text and unknown
timezone. It is not promoted to cast ballots or a new analytical turnout rate.
Dunn's accepted original and count identify the unofficial report; the prior
stored URLs incorrectly named the separate official report. A pinned reviewed
bridge corrects only those URLs, while the projector supplies the automatic
download marker. Its missing count clock, held rates and geographic hold remain.
The official report is a control, never a candidate-vote replacement.

Maintained 326 and canonical 332 tests pass. The actual complete source packet
passes 49 portable tests with nine optional original-file skips and reproduces
all 14 numerical outputs offline. The complete runtime packet reproduces all
113 outputs offline; all 113 public bodies, nested source packet and actual
preceding rolling seed match. Actual desktop/mobile checks cover both county
details and current full-download links, all 306 reader frames, the preserved
KY/IN/MA/NM/MN maps and all nine model controls. Reviewed screenshots are
hash-bound. All 51 decisions and 178 source stops persist. No private survey
refit, new rate, geometry change or static Pages build occurred.

Broader source, historical, model and boundary gaps remain open, before full
audit THEN beautification. The private next JSON-family patch is not included
or claimed live by this acceptance.

[Complete acceptance](data/participation-access/20261115-cass-dunn-automatic-intake-01/acceptance.json) and
[all jurisdiction and native-source queries](data/participation-access/20261115-cass-dunn-automatic-intake-01/observations.json);
[both complete downloads](docs/DATA.md#cass-dunn-automatic-intake).


## Current county/unit automatic intake

Oklahoma's in-person-early PDF and Jefferson County, Kentucky's precinct
statistics are verified through producer `8e72a462`,
collector 43670260974 and runtime `d051a6cb`
(job 43672808862). These two products refresh **723 existing
records**: all 77 Oklahoma counties and 646 literal Jefferson units. Their
current counts agree with the previously accepted counts; this connects
unattended revised-report extraction rather than inventing new participation.
The full collector refreshes **12,118 record appearances across 21 states**,
not unique people, disjoint populations or nationwide local completeness.

Oklahoma remains early-only: its 186,488 printed state parent is a control,
not a new all-method observation. Fourteen absent affiliation cells stay
unknown; printed zeros remain zero, and affiliation is not candidate choice.
Jefferson preserves all 60 suffix labels and 19 zero totals, all repeated
page contexts and the native clock. Its separate county parent is unchanged;
Mail is not returned envelopes and 646/646 is not certification.

The first hosted run, 43669246178, withheld Jefferson correctly: an unbounded
dependency installed pypdf 7.1.0, whose extracted header differs. Cache-only
Linux diagnosis 43669998932 reproduced the failure with zero source requests.
The collector and PDF extras now pin reviewed `pypdf==6.16.0`; election,
column, inventory, clock and numerical guards were not relaxed. Original
failed-family evidence remains. Maintained 272 and
canonical 278 source tests pass.

Production testing of the first runtime `956242c7` exposed stale separate-
reference metadata: an old count-shard pin and a missing source-hash field.
The browser correctly withheld that layer. Engine `d01dccf4`
revalidates every full observation and held identity before rebinding;
it also repairs that active input when no count changes arrive. Its
281 maintained and 287
canonical tests pass. The unchanged browser validator and all 14 geometry
bodies remain intact; original failed-runtime evidence is retained.

A separate asynchronous-loader regression found that current-download link
decoration changed the full records used for strict reference comparison.
Frontend `54956bb7` validates the original checksum-verified
full count shard instead. The strict reference validator and download
decoration remain unchanged. All 38 focused tests, the complete count
contract command, exact build, whole-runtime loader and ten built-page
map cases pass. Actual Pages 43673824614 and its source guard
pass: 994,240,640 payload and 996,843,520 tar bytes,
both strictly below one billion; all 437 prior full-download pins and
actual served bodies match. Independent older canonical website sources
are preserved beside the exact published source snapshot.

Complete source/runtime packets reproduce 14/113 outputs offline with zero
requests; all 113 public runtime bodies match. Actual desktop/mobile checks
cover all 723 new records, all 306 reader frames, Jefferson's 529 reference
joins and 117 holds, preserved IN/MA/NM/MN maps and all nine model controls.
Screenshots are physically reviewed and hash-bound. All 51 decisions and
prior stops persist; no geometry, rate or private survey fit changes.
Numerical activations still require zero static builds. A pin-only consumer
selects the repaired engine; a separate tested frontend code deployment
corrects canonical-reference loading without changing count-download links.

There are still 20 reported but unadapted source captures across
8 states. Manchester handwriting remains
numerically held after both RapidOCR and native macOS Vision proved unreliable;
an unchanged-hash count lookup is not revised-count automation. Broader
source, historical, model and boundary gaps remain open, before full audit
THEN beautification.

[Complete acceptance](data/participation-access/20261114-county-unit-automatic-intake-01/acceptance.json),
[all jurisdiction decisions](data/participation-access/20261114-county-unit-automatic-intake-01/observations.json) and
[both complete downloads](docs/DATA.md#county-unit-automatic-intake)
retain the evidence and limitations.


## Current statistical-family automatic intake

Indiana statistical JSON, Boston's statement and all 15 registered
New Jersey periodic reports are verified through producer `595cb89c`,
collector 43665245545, publication recovery 43666625907,
consumer `4662aee3` and runtime
`8e86de8e` (job 43667024340).
These 18 products refresh **396 existing appearances**. The full collector now
refreshes **11,395 appearances across 19 states**, not unique people, disjoint
populations or nationwide county/precinct completeness.

All 103 Monroe units remain, including the changed split counts 69 and zero.
Porter is 59,951; Middlesex is 248,685. Boston preserves 275 units and all
44 statistical contexts; its selected Times Cast measure is not its conflicting
summary Voters Cast total. New Jersey retains provisional-excluded subtotals,
literal parent roles and source discrepancies. Sussex's two-resolution OCR
agreement is a same-engine check, not independent validation. Unknown clocks,
raw registers and held analytical rates stay qualified.

The original collection completed, but its 127.9 MB state file exceeded the
Git blob limit. A checksum-bound lossless 13.1 MB representation fixes storage;
the original complete packet and all queries were recovered without collecting
again. The original failed run remains failed. Sussex's renderer metadata,
confidence scores and three derived OCR token centers differ across platforms;
all 348 decoded numerical positions, native text, clocks and physical column
bands match. Both complete rendered image pins and OCR model pins match;
the selected numeric confidence threshold remains 0.98.

Exact native source identities and full prior vectors refresh existing Indiana
and Boston map dependencies despite older map/table IDs. No geometry, original
measure mode or rate qualification is promoted. The maintained
243-test and canonical 249-test suites pass.
Complete source/runtime packets freshly reproduce 14/113 outputs offline with
zero requests; all 113 public runtime bodies match. Actual desktop/mobile checks
cover all 396 new appearances, all 306 reader frames, the IN/MA/NM/MN native maps
and all nine model controls. Reviewed screenshots are hash-bound. All 51 source
decisions and prior access stops survive. No private survey refit, new geographic
join or static Pages rebuild occurred.

[Complete acceptance](data/participation-access/20261114-statistical-families-automatic-intake-01/acceptance.json),
[all jurisdiction decisions](data/participation-access/20261114-statistical-families-automatic-intake-01/observations.json) and
[both complete downloads](docs/DATA.md#statistical-family-automatic-intake)
retain the scope. Broader source, historical, model and boundary gaps remain
open; the full audit THEN beautification still follow their genuine prerequisites.


## Current statistical PDF automatic intake

Reviewed statistical PDF intake is verified through producer `214ae009`,
actual collector 43659940796, website workflow `3a28d572` and
runtime `f548be7f` (job 43660460633).
The run refreshed **10,999 record appearances across 17 states**, not unique
people or disjoint geographies. Five newly connected products refresh
**289 appearances across four states**: Vermont 247 municipalities,
Somerville one city plus 32 source units, Dover one city plus six wards,
and the separate Wood and Kanawha county parents.

Native counts, registrations, labels, source pages, physical coordinates,
clocks and controls equal the independently reviewed retained originals.
Vermont's sole cross-environment query difference is extraction-local
block/line/span/character glyph ordinals; both complete query bodies remain.
Native part totals, parent controls and printed percentages are not added
together or promoted to new analytical rates. Missing city clocks remain
unknown; Dover's native 2026 header governs despite its 2025-named file.
Somerville's above-registration contradictions and all reporting holds remain.

The maintained 187-test and canonical 193-test suites pass, with 23 packaged
PDF behavior cases. Complete public source/runtime downloads freshly reproduce
14/113 outputs offline with zero requests; all 113 public runtime bodies match.
Actual desktop/mobile production checks every PDF appearance, all 306 reader
frames, every Wisconsin ward, all nine model controls and both NM/MN native
maps; actual images were inspected. All 51 decisions and 178 durable stops
survive. No survey fits, weights, boundaries or comparison masks changed.
This workflow-only consumer pin required no new static Pages build.

[Complete acceptance](data/participation-access/20261114-statistical-pdf-automatic-intake-01/acceptance.json),
[all jurisdiction decisions](data/participation-access/20261114-statistical-pdf-automatic-intake-01/observations.json) and
[both complete downloads](docs/DATA.md#statistical-pdf-automatic-intake)
retain the scope. Nationwide county/precinct completeness is still open;
the full audit THEN beautification remain pending genuine prerequisites.


## Current statistical HTML automatic intake

Shared statistical HTML intake is verified through producer `a5f9ab2b`,
actual collector 43653231307, website workflow `e254d8f4` and
runtime `508a79e0` (job 43653666760).
The run refreshed 10,710 record appearances across
14 states, not unique people or disjoint geographies.

Clark County retains both accepted appearances of its native turnout parent;
Jefferson County supplies one parent and all 32 literal ward groups, including
the true zero/zero row; Monongalia County retains its separate complete/partial
reporting counters. The Wisconsin 32/32 counter is not all-machine completeness,
and literal Official Results does not cancel the native unfinished-canvass
caveat. Missing/held analytical rates remain held. Registration revisions
refresh existing display mirrors and withhold incompatible rates.

All 40 selected statistical rows and 173 complete factual tables are retained.
The maintained 164-test and canonical 170-test
suites pass, plus 11 packaged behavior tests. Fresh anonymous source/runtime
downloads reproduce all 14/113 outputs offline with zero requests. Actual
desktop/mobile production passes all 306 reader frames, every Wisconsin ward,
all nine model controls and both NM/MN native maps; images were inspected.
All 51 decisions and prior durable access stops survive. No fits, weights,
boundaries or comparison masks changed; the workflow-only engine pin needs no
new static Pages build.

[Complete acceptance](data/participation-access/20261114-statistical-html-automatic-intake-01/acceptance.json),
[all jurisdiction decisions](data/participation-access/20261114-statistical-html-automatic-intake-01/observations.json) and
[both complete downloads](docs/DATA.md#statistical-html-automatic-intake)
record the scope. Nationwide county/precinct completeness is still open;
the full audit THEN beautification remain pending genuine prerequisites.


## Current Nebraska and South Dakota automatic intake

Shared producer `f19ea9c9` passed actual collector43650846819;
the existing website consumer `48539315` activated runtime
`3f7b9c5f` in job43651334289. No website-source
change or Pages rebuild was needed: all12 runtime engine bodies were unchanged.
The hosted run refreshed10,674 record appearances across12 states,
including1,415 Nebraska and669 South Dakota appearances. These are not new
people or disjoint geographies; all51 jurisdiction decisions remain explicit.

Nebraska's TURN and PREC products retain separate144/1,271 accepted unit rows.
Both native tables contain1,415 physical rows
versus1,322 printed reporting units; the
514,523 unit-count sum is not substituted for the
775,942 state
parent. South Dakota retains671 physical rows, but two same-county
Sacred Heart Church Hall labels remain ambiguous and unrefreshed. Existing
93 Nebraska and66 South Dakota county parents are unchanged, never fabricated
from unit sums. Native missing clocks stay unknown; prior accepted clocks are
retained separately for rollback rejection, including repeat captures.

The complete source14-output and runtime113-output public downloads replay
offline with zero requests. Actual desktop/mobile checks pass all306 reader
frames, every2,086 NE/SD source-row selection per viewport (including both held
rows), both NM/MN native maps and allnine model controls. The maintained153-test
and canonical159-test suites pass with11/9 optional private-original skips.
An independent reader checked all3,501 retained physical rows. No new rates,
survey fits, weights, boundaries or33-directional/17-held comparisons were
promoted. Earlier Hawaii/King metadata and historical-context repairs survive.

[Complete state/source decisions](data/participation-access/20261114-native-webforms-automatic-intake-01/observations.json),
[actual acceptance](data/participation-access/20261114-native-webforms-automatic-intake-01/acceptance.json) and
[both complete downloads](docs/DATA.md#current-webforms-source-automatic-intake)
record the scope. Broader nationwide county/precinct, historical, model and
boundary gaps remain open; the full audit THEN beautification remain pending.


## Current summary-source automatic delivery

Producer `bebd78db` and collector43649316665 feed consumer `48539315` and
runtime `eb367240` through actual job43649696737. All five reviewed
summaries refreshed: four Hawaii election administrations and King County,
Washington. The hosted run refreshed8,590 record appearances across ten states;
these include parents and units, not new people or disjoint geographies.
All51 jurisdiction decisions and178 durable access stops remain explicit.

Counts, native layers and compatible model descriptors activate atomically from
the preceding verified rolling seed. Both full public packages reproduce their
14source/113runtime outputs offline with zero requests. Actual desktop/mobile
checks pass all306 reader frames, ten-state county selections, NM2,177/MN4,105
native-map attributes and allnine model controls. No survey fits, weights,
geographic joins or33-directional/17-held comparison qualifications changed.
Unchanged/incompatible inputs are not presented as newly fitted estimates.

Production inspection found and corrected stale report metadata, not count
arithmetic: current native status and printed fractions now replace old display
fields, and retained earlier quality text is explicitly historical. The
intermediate numerically correct runs are not falsely recorded as visually
accepted. FINAL is a literal report label, not certification or completed
counting. Analytical rates remain held.

Hawaii means four election administrations; Maui includes Kalawao without
allocating its count. The Washington increment means King County only, not a
complete statewide collector. All older full downloads remain available.
[Complete state/source decisions](data/participation-access/20261114-native-summary-automatic-intake-01/observations.json),
[actual delivery acceptance](data/participation-access/20261114-native-summary-automatic-intake-01/acceptance.json) and
[both complete downloads](docs/DATA.md#current-summary-source-automatic-intake)
record the scope. Nationwide county/precinct, historical, model and boundary
gaps remain open; the requested full audit THEN beautification remain pending.


## Expanded automatic intake and native-map delivery verified

The expanded producer `ed0f48d`, website reader `05974f91` and atomic runtime
`ad3a4827` passed actual hosted collection/publication and no-override production
checks. Collector43641019948 refreshed **8,585 record appearances across eight
states**, including770 Wayne reporting units and four Texas reconciliation
parents. These are source refreshes, not8,585 new people or disjoint precincts.
The [complete state/source outcomes](data/participation-access/20261114-cross-state-automatic-intake-01/observations.json)
retain all51 jurisdiction decisions and178 durable access stops.

The source packet reproduces all14 complete outputs; the full171,891,898-byte
runtime archive reproduces all113 outputs offline. Consumer43641766958 retained
the preceding verified rolling seed and activated count/native/model descriptors
together, without a numerical-update Pages build or a source-model refit.
Both hourly GitHub workflows remain active independently of this assistant.
Unchanged/incompatible model inputs do not become new estimates.

A genuine native-reader namespace/fallback error is fixed: independently keyed
native projections no longer require a false same-ID match to canonical tables.
Actual desktop/mobile checks pass all306 complete reader frames, the refreshed
eight-state county selections, all2,177 NM and4,105 MN native-map values, allnine
model controls and existing registered scenarios. NM969 unknown map counts and
six held rates remain held; MN32 native zeros remain zero, with no precinct rate.
Actual Pages43641653596/artifact14132732841 passes994,240,543 payload and
996,843,520 tar bytes, both below the unchanged limit, with all437 download pins
and38 served bodies verified.

**Nationwide county/precinct completeness remains open.** Primary products are
registered in29 states, including unadapted factual captures, not29 complete
collectors. Colorado's64-county workbook parser passed retained-original tests,
but its stopped hosted URL was not retrieved. Texas's retained-source five-parent
parser acceptance is distinct from this run's four reachable reports. Remaining
source/layout/boundary/history/model gaps require substantive work; no missing
count becomes zero and no state estimate is allocated to precincts.
[Full acceptance](data/participation-access/20261114-cross-state-automatic-intake-01/acceptance.json)
and [both complete downloads](docs/DATA.md#expanded-cross-state-automatic-intake)
govern this increment. Older entries below are retained delivery history.
Full audit THEN beautification remain pending behind the genuine gaps.

## Automatic source-to-website delivery verified

The following is the initial delivery record; the expanded scope above is current.

The unattended pipeline is enabled on GitHub, independently of the assistant:
research **Update election results** collects registered sources hourly at
minute23 UTC; website **Publish automatic participation runtime** checks and
publishes at minute31. Both workflows are active on their actual default `main`
branches. A numerical update does not require another Pages build.

Producer `4d73fd2` and live reader `4b08650` passed actual hosted collection,
atomic count/native/model publication, complete public offline replay and
no-override desktop/mobile production acceptance. The first collector projected
5,512 record appearances, not 5,512 unique geographies. The immutable
164,140,608-byte scientific ZIP reproduces all 113 outputs with networking
blocked. A second hosted run proved a no-op without another publication or build.
All nine model controls, 34 registered scenarios, 51 registration decisions,
100 state diagnostics, 306 map values and both 67-county Alabama maps passed
live checks. All 104 merged reader/download tests and 53 canonical producer
tests pass. Actual native artifact14125581845 passes both unchanged size limits
and preserves all 436 earlier download pins plus the full scope-ledger download.

[Complete delivery acceptance](data/participation-access/20261114-automatic-runtime-01/acceptance.json)
and [complete numerical download](docs/DATA.md#automatic-live-counts-and-compatible-estimates)
are retained. Failures keep last verified counts, estimates and source clocks;
unchanged inputs do not refit accepted models. This is automatic delivery for
registered, qualified sources, not universal county/precinct completeness.
All 144 durable stops, unfamiliar-product review holds, unsupported geography
and model-identification limitations remain. Continue those substantive gaps;
the requested final full audit THEN beautification remain separate queued work.

## Maine House round-context integration complete; endpoint hold remains

The separately permitted November12 CD2 announcement and two earlier held
snapshots now have a durable source-context compiler, tests and all four full
numerical query outputs. The already-published immutable release445345570
contains the complete selected-facts SDK, not a metadata-only inventory.
Its actual anonymous-download replay and independent exact-packet review passed;
the compiler's ten focused tests and recursive payload guards remain intact.

The three snapshots produce12 category decisions, three major-party diagnostics
and three pairwise contrasts. Final-minus-initial D share among reported D/R is
about **-0.00303 percentage points**, not the **+0.873** obtained by subtracting
printed percentages with unqualified denominators. Neither number is promoted
to a comparable election swing or an individual-transfer estimate.

Final Other/blank/exhausted accounting remains unknown, not zero. The declared
CSV403 and earlier route stops remain stopped. No full-state/common-round
qualification, model endpoint, county allocation, fit, probability, weight,
automatic count/native dataset or website display changed.
[Full context and source decisions](data/participation-house-round-context/20261114-01/observations.json)
and [complete download/reproduction](docs/DATA.md#maine-house-round-source-context)
govern this bounded integration. The earlier common-round acquisition hold
remains; other substantive gaps, then full audit and beautification, stay open.

## Nationwide misleading-swing correction verified live

The shared correction is live at website `93a80186`: all 50 states use the same
comparability rule, with 33 directional comparisons and 17 neutral, hatched holds.
Massachusetts is not displayed as a Republican preference swing. Positive
incompatible comparisons, including Texas, receive the same hold. Raw totals and
arithmetic remain available in closed diagnostics, the 50-row no-JavaScript table
and complete existing downloads; genuine qualified negatives are never sign-filtered.

The independent source audit passed 6,016 checks across 50 states, 435 districts,
1,401 candidates and all nine profile/family cases, with no additional high-confidence
source or numerical error found. This is scoped computational source review, not
human/blind validation or certification of election completeness. The actual
desktop/mobile production checks pass all 100 state selections, 306 map values,
204 preserved modeled-comparison values, failure clearing/recovery and no-JS.
The actual native artifact fits both unchanged size limits and retains 436 old
download pins. All source counts, fits, probabilities and weights are unchanged.

[Full per-state/district findings and live acceptance](data/participation-access/20261114-nationwide-swing-correction-01/acceptance.json)
are persisted. The automatic delivery gates are now verified in the newer
section above. This does not close the broader source, historical or scientific
identification gaps. Final full audit THEN beautification remain queued after
the remaining substantive work.

## Initial current-results intake acceptance; retained delivery history

The latest human request for available results and a GitHub automatic intake
tool is delivered. **Update election results** replaces the legacy research
collector schedule: hourly at minute23 through January31,2027 UTC, plus manual
dispatch. Actual run43606543817 at source`d62ee2fb` passed collection, tests,
two-phase publication and full artifact upload. It is separate from the single
45-minute assistant continuation and does not trigger a website build.

The `results-data` branch now supplies all51 jurisdiction decisions, retained
435-district/1,401-candidate House facts and complete existing local observations,
with fresh source channels kept separate. The actual run reached20 official
directories and Oregon's statewide feed. Oregon remains1,992,463 counted ballots
and3,109,123 active registrations; its newer source clock is not new voters.
The House declaration, provider capability feeds and AL/NC/ND live statistical
routes are access-stopped; their last valid data are retained with original
clocks, not advertised as newly retrieved. All143 durable route stops persist.

[Complete results and instructions](docs/RESULTS_INTAKE.md) include11 full queries,
the entire accepted all-state baseline, facts, code, tests and checksums. Every
public body and the actual downloaded ZIP passed verification; its literal
extracted command reproduces11 outputs offline. Shared compatibility:112 tests
passed/two optional-fixture skips; actual GitHub tests35 passed/two skips.

Newly declared unfamiliar state PDFs/spreadsheets still need source-specific
scope/parser review. Automatic intake does not qualify every state as final,
reconcile all precinct boundaries, refit behavioral models, or finish the
requested final audit/beautification. Continue those substantive gaps, including
the separate Maine source integration, without reopening this delivered tool.

## Tennessee/Montana partial native delivery complete; statewide gaps remain

The coherent successor is live at website95e33a39, catalog518ec401 and count
version894d9a68. Tennessee adds Williamson's105,105 Ballots Cast - Total and
57 literal, table-only reporting rows; Montana adds Gallatin58,188 and
Yellowstone63,982. These are one of95 Tennessee counties and two of56
Montana counties, not whole-state coverage. The remaining94/54 native county
totals stay unknown. Source reports are unofficial, and the `official` view
does not imply certification.

Preserve Tennessee's separate57-block/58-counter mismatch, seven-ballot and
11-registration differences, unit5-3's held printed fraction, and Yellowstone's
unknown denominator/basis/fraction. No missing value, map join or statewide
total is invented. All original provider/early/mail frames, other49 state/DC
shards, current snapshot, Kentucky references and separate Ohio context remain.
All113 models, House endpoints, probabilities, fits and weights are unchanged;
partial county reports are not statewide transition-model controls.

All three full immutable SDKs are public and have actual anonymous-download
extracted replays: releases445325984/445326040/445327488,15/24/17 tests,
54 exact outputs each. Actual no-override desktop/phone checks pass302 retained
provider values, six native-county values,114 reporting-row values and eight
full ZIP downloads. All51 interfaces/306 bindings/eight state references/
6,450 early rows and the separate Ohio regression pass. Actual native artifact
14116712517 fits both unchanged size limits and preserves436 old download pins.
The nullable-basis renderer crash is fixed; full source/publication records and
versioned canonical sources preserve independent legacy files and HEAD/indexes.
See [complete downloads](docs/DATA.md#tennessee-and-montana-partial-native-participation).

Maine's new November12 CD2 announcement supplies final major-party counts, but
not complete final Other/blank/accounting or a qualified statewide common-round
vector. Its declared CSV returned403 and remains stopped. A bounded complete
source-context packet has passed independent source/code/package review,
fresh replays and actual public-download reproduction. Its durable compiler,
complete queries and source integration are now complete as recorded above;
this is not a model update. The original source-qualification gaps remain.

Continue genuine all-state/model gaps, then the requested full audit followed
by understated beautification. Do not equate this bounded delivery with project
completion or artificially close prerequisites to unlock the final review.

## Kansas partial official source delivered; nationwide gaps remain

The qualified Greeley observation is live in the `official` view at website
`9ecc191e792fae20c65fee45de052eb657e10171`, catalog
`d735fba69caf4e54e1e718e5e3b5a8451c4ef5e7`, count version
`92092b9931902e5af08a3b78e177cd6c98035d26c99fa83c0ea577d1377aee95`.
The source reports 460 turnout (451 voted plus nine counted provisionals),
853 registered voters and printed 53.93%. These are source-defined measures,
not generic ballots, independently verified unique people or eligible-population
turnout. Native count clock/timezone and 104 other official county totals are
unknown. All 105 existing available/early/mail county frames and contextual
maps remain exact; the new unmatched native row is not placed on those maps.

The complete immutable SDK, release445279373, has independent source/typed/
repair review, two fresh worker replays, an independent fresh replay and actual
public-download reproduction: 14 tests and 54 exact count files. The collector
repair is fail-closed before transport and preserves truthful stop-forming
history; no stopped product was reacquired for the repair. The original held
SDK and failed evidence remain. See
[complete downloads](docs/DATA.md#kansas-greeley-official-source-turnout).

Actual production verifies all51 interfaces/306 bindings/eight state
references/6,450 early rows, 210 retained Kansas provider values, source units,
literal official status, mode/map exclusions and complete desktop/phone SDK
downloads. The renderer no longer invents unofficial status or precinct
reporting metadata for this report. Actual artifact14113644559 is997,372,160
payload bytes/999,966,720 raw tar bytes; all436 old download pins remain.
Exact sources and the compatible checker are persisted without replacing
independent legacy sources or changing canonical HEADs/indexes.

This closes only one partial-county delivery, not Kansas's other104 native
county totals or the nationwide project. All113 model versions, House endpoints,
swing units, fitted probabilities and survey weights remain unchanged. A
single county report without a compatible joint population frame does not
justify a statewide demographic transition refit or local allocation.

## Mississippi authority hold: do not activate the private projection

The retained absentee PDF and complete private numerical queries pass scientific/
typed and technical replay review, but no retained genuine official declaration
maps the exact PDF. Source authority/publication remain HOLD. The private
collector repair passes11 offline tests and makes newly discovered shared stops
fail-closed, with zero new requests; it does not supply missing authority.
Original candidates/SDK/receipts/failures remain and no replacement SDK,
activation or Kansas composition occurred. Continue genuine independent primary
products where available, not stopped routes or derived declaration assertions.
This is not proof every Mississippi product is unavailable.

Continue the substantive nationwide source/model gaps, including the native
full-election gaps below. The full audit THEN understated beautification remain
pending; do not close prerequisites just to unlock them.

## Ohio neutral context delivered; full-election qualification remains open

The separate Butler registry context is live at website
`fd14b2a4783abc32a1208a2e12a637a14a3d7aaf`, catalog
`7e0f44afe854512937553fe9047be1af0da50533`, count version
`afe46ca7eb431e602a5504870250931c91fd69675192d503779f81022f6f9c4a`.
It reports148,569 current-registration records with an exact11/03/2026 history
token within249,106 records, not ballots, unique participants, general-election
classification or staying home. The source clock is a November7 file update
at4:02 AM with unknown timezone, not an election-result clock. Individual
records and histories remain private. Complete immutable SDK03/release445249918
has independent review, two fresh replays and actual public reproduction:
9 tests, five process-local guards and54 byte-exact outputs. See
[complete downloads](docs/DATA.md#ohio-separate-current-registry-history-context).

The new optional administrative-context channel preserves all24 old Ohio
partitions,88 available county rows, separate88 early/mail rows and empty
official/UF frames. It never enters county maps or turnout denominators.
Actual no-override desktop/phone acceptance covers176 original county values,
the separate source card/table, mode/map exclusions and full SDK downloads.
All51 interfaces/306 bindings/eight state references/6,450 early rows pass;
the actual consumer version, not an HTTP preflight, establishes acceptance.
The native artifact is997,371,977 payload bytes/999,966,720 raw tar bytes;
all436 old download pins remain. Source copies and compatible reader/checker
are persisted without replacing the older independent local renderer/tests.

This closes only the bounded neutral-context delivery. The original
ballot-worded candidate and the prior geographically substituted candidate
were not activated. Directive evidence still lacks retained directive bytes;
the separate claimed Ballots Cast context still lacks a retained primary
artifact. Date tokens and current status stocks cannot close the Ohio native
full-election gap or identify missing participation, switching or entry.
No model, probability, weight, House endpoint or swing unit changes.

The earlier disk pause is superseded: verified APFS copy-on-write recloning
reclaimed2,921,870,150 duplicate bytes from57 identical copied data files,
with independent inodes, byte/metadata/mtime checks and no original, failed
evidence or SDK deletion. Continue bounded work while monitoring shared-host
headroom; do not make broad copies or relax artifact/production gates.

The later Kansas partial official observation above preserves this entire
Ohio delivery. Mississippi's bounded source-authority hold does not supply
an accepted replacement. All broader source/model gaps remain.

## New York follow-up: queried routes remain stopped

The bounded New York follow-up preserved five actual403 stops: Monroe's
elections home/results pages and the Saratoga, Seneca and Schenectady election
pages. No numerical source original was qualified, no new observation or SDK
was created, and all51 accepted jurisdiction projections remain. These stops
do not establish that every independent New York primary product is unavailable.
Do not retry them through another client, cache, mirror or guessed download.

No New York numerical observation or SDK was promoted by this bounded follow-up.
The live Oklahoma/Texas observations below remain exact in the new context
successor. Continue genuinely independent primary products, not stopped routes.

## Oklahoma early ballots and two Texas counted-ballot additions

The qualified combined count successor was activated at catalog
`e3a42628eedd41f5ff66b4afae3b68479bf7f29f`, count version
`459c853f0d8216494a8f9e67f8bcf5cdc8923d9b5f4454a2d7b464a8208aa060`;
the later separate Ohio context retains its complete count delta.
Its single activation preserves both state integrations, all other49 state/DC
shards, Kentucky's exact reference preimage, the full current snapshot and all
other catalog entries. Both complete immutable SDKs have independent source,
typed-data and package review, two fresh replays and actual public-download
reproduction. See [complete downloads](docs/DATA.md#oklahoma-early-ballots-and-texas-counted-ballot-additions).

Oklahoma now has77 source-native in-person-early county observations summing
to186,488, plus an unselected state reconciliation parent. Its October31
printed report is not full-election turnout. All155 older Oklahoma records,
including the distinct mail observations, remain. Administrative affiliation
is not candidate choice;14 arithmetic-derived zero cells remain distinguished
from four printed zeros. The stopped results portal remains stopped, so the
full-election state/county/precinct gap is not closed.

Uvalde8,545 and Caldwell14,932 are preliminary counted ballots. Texas native
county coverage is13/254;241 remain unknown, not zero. All42 source facts,
received/counted/rejected/pending stages, registration context, discrepancies
and null count clocks remain. Attestation dates are not update clocks. Both
official indexes are pinned to their exact declared PDFs. All1,029 prior Texas
records, all233 repaired Oklahoma records and separate early/mail modes survive.
No new geometry, rate, unique-person count or local demographic allocation is
qualified.

Actual no-override production passes all51 interfaces/306 count bindings, the
unchanged eight reporting references/6,450 early rows,308 Oklahoma county-mode
values and52 Texas native county-mode values at desktop/phone widths, with real
full SDK downloads. The county detail's required display fields were repaired
before publication; earlier private candidates remain preserved, not deployed.
Website0c6f2be also distinguishes a missing statewide total from separate local
reports without inventing a statewide sum. Actual native artifact14108859409
is997,366,958 payload bytes/999,966,720 raw tar bytes;436 old download pins remain.

These are administrative source additions, not new matched population frames.
House endpoints, swing units, all113 existing models, fitted probabilities,
survey weights and conditional nonparticipation/switching estimates do not
change. Continue the nationwide source, joint-frame and estimation gaps;
the full audit THEN beautification remain pending.

## Live NC/OR successors and Jefferson reference: retain model-frame gaps

Three complete immutable SDKs are now public: NC/OR count445143216,
NC/OR conditional-control model445143258, and Jefferson partial reference445140564.
Each has full authenticated/anonymous byte verification, two fresh extracted
replays, actual public-download reproduction and independent review. Counts
retain all51 jurisdictions; model probabilities/weights/fits and House endpoints
are unchanged. The NC selected reference is now4,242,662 (-518); OR is
1,992,463 ballots/3,109,123 active registrations. Only OR conditional source
units mechanically rescale, not observed nonparticipation or switching.

Jefferson has529 literal reference joins and117 explicitly held labels, with
all646 counts/19 true zeros preserved. No suffix normalization, geometry
repair, legal-boundary certification, rates or local demographic allocation.
The separate reference contract checks the exact KY shard and retains original
source observations. Private existing-page desktop/phone checks cover all529
map values/shades/accessible labels, all646 source labels,18 mapped zeros,
mode holds, actual full downloads and six explicit failure/retry/race cases.

Website source2d2d2c504cac896722145796bb335942acc7a640 is published. Its final
combined regressions, Astro checks and full local build pass. Real ZIP/member
checks also pass desktop/mobile/no-JavaScript/failed-JSON cases. Both actual
count/model receipts are required; fragments are inventory only. The strict
NC/OR overlay preserves later NM34 and every other49 state/DC decisions and32
scenarios, plus all113 older model/download routes.

Joint stage1eaa322db6141a30f04380c6403a27364c14be9b has90 anonymously
verified files. Catalog3e0e37b8635747f2c8dfe953478f52ce0924b084 atomically
activates counts7afe2ba0/native7e017f32, preserving all other catalog entries.
Actual successful native artifact14106597734 has997,366,767-byte payload and
999,966,720-byte tar, both below1e9; served page/scripts and436 old download
pins match. The exact ordinary final download rewrite, not ad-hoc HTML
normalization, reconciles the tested local page with the native artifact.

Actual no-override production passes all51 jurisdiction interfaces/306 count
bindings, eight state reporting references/all6,450 retained early rows, NC100
county controls, WY432 units at both widths, and the full current snapshot.
Jefferson production passes1058 map/count/shade/ARIA checks, all646 source
controls/117 holds/18 mapped zeros, modes, keyboard and both full downloads.
Civic desktop/mobile/no-JavaScript/failed-JSON checks pass all source/scenario
rows and actual full ZIP/member verification. The checker-only follow-up
ef92704 preserves runtime source2d2d2c5; it replaces a stale seven-report
assertion with exact frozen-snapshot cardinalities and distinguishes original
source from complete-package links.

Do not refit unchanged studies, roll back later NM34, reinterpret registration
revisions as actual staying home, or allocate state models to new reference
polygons. Continue the remaining all-state/source/model work and local frame/
geography/joint-support gaps. Full audit then beautification remain pending.

## Jefferson Kentucky live: retain the local population/model-frame gap

Independent source, typed-data/runtime and SDK reviews pass for the new native
county parent268,257 plus646 literal reporting units. All60 suffix labels,
19 zero TOTAL units, unknown printed-clock zones, missing county blank measure
and unofficial/nonfinal qualifications remain. No new rate, registration
denominator, unique-person count, geometry or behavioral estimate is inferred.

Immutable445091351 contains the complete13,649,216-byte/150-member fact-only SDK.
Two fresh extracted replays and an actual anonymous public-download execution
each pass28 tests/four selected Python API probes with54 counts outputs exact.
Critique repaired misleading legacy display metadata and added isolated
qualification/mirror mutation tests before packaging. The original source
statistics did not change.

The existing whole-page preview and actual no-override production each pass
1,292 native unit/value checks at1440/390 and both full SDK downloads. Every
literal reporting label is accessible; the table transparently shows its first150
rows and the complete download retains all. Early/mail controls preserve their
separate provider71861/7304 observations, not the native all-method268257.
Source3fe2cad is published and canonically persisted;10 canonical extractor
tests pass. Atomic catalogbf3599bf activates only counts49aca906; all other
catalog entries and the actual33 served site bodies/436 old download pins are
unchanged. The concurrent189-file automatic snapshoted6130a was preserved.
No new website artifact or build was required.

These are source-defined ballot/reporting observations, not permission to
allocate state demographic estimates locally. Compatible local populations,
election-date geometry and joint information remain unresolved. All broader
all-state/source/model work and the later full audit/beautification remain open.
[Complete package](docs/DATA.md#jefferson-kentucky-native-ballots-and-reporting-labels).

## Source-predictor comparison complete; no unsupported model promotion

The explicit AP/NORC predictor-block follow-up now has12 complete numerical
evaluations:10 estimator fits and two marginal baselines. Training-only
vocabularies/weight normalization, source routing, unknowns, native frames
and negative results are retained. Historical transfer is common48-state AP;
CHEP's50 states are pooled source observations, not qualified state inference.

Age/education improves both exploratory scores relative to prior choice alone,
but AP's improvement is small and has no uncertainty analysis or independent
new historical episode. AP/CHEP specifications differ. Added state harms AP
transfer; sex/RUCC has a mixed log-loss/Brier result. This does not establish
superiority over the accepted richer model or identify stay-home/switching.

Critique caught an impossible freeze timestamp and overbroad qualification/
fit-count language. These were corrected through an explicit pinned erratum,
not hidden retimestamping or refitting. The prefit-freeze claim is withdrawn;
classification is exploratory/post hoc. All scores remain unchanged.

Complete immutable445071249/55,826 bytes/27 members includes all numerical
queries, code, tests and erratum. Two extracted replays and a real public
download replay reproduce six core outputs;15 dependency and six standard-
library tests pass. Public replay is aggregate verification, not private
microdata fitting. Accepted fits, live estimates, source counts, weights and
defaults remain unchanged, and no website build was needed.

Continue the substantive new2026 source integration and compatible-frame/
local-model gaps. Jefferson County Kentucky's newly declared native ballot/
precinct reports now have qualified facts, a complete SDK and verified live
integration, not justification to allocate state demographic estimates locally.
Full audit and then beautification remain pending genuine remaining work.
[Methods](docs/NORC_HOUSE_TRANSITIONS.md#source-predictor-blocks-exploratory-apchep-comparison)
and [complete download](docs/DATA.md#exploratory-apchep-predictor-block-comparison).

## Louisiana native early-group delivery: retain the model-frame gap

The new source-bound Louisiana reader preserves all1,040 native report cells,
64 parish profiles plus the separate state parent,455 compositions and448
parish/group bindings. Native early/absentee VOTES536,190 are not full-election
ballots or eligible-population turnout. ABS87,602 remains native ABS, not mail
returned. Sex residuals278/37 and21 literal zeros remain; unrelated marginals
do not become joint demographic groups or individual transitions.

The complete fact-only5,650,023-byte/39-member SDK is immutable445047387,
SHA256 `627d791d`, with full authenticated and anonymous body verification,
six portable behavior tests, four denial probes and15 byte-exact reproduced
outputs. Catalog9e6d7625 activates only independent dataset5e58886f; existing
counts900c, nativeb591, historya8, models, weights and House33/17 gates remain.
Research7bffd4d and website0ef8ef35 preserve the accepted source values.

The real built page passes1,792 count/share/color/accessibility-label checks
at1440/390, physical parish selection, Enter/Space activation, lazy/scoped
loading and six separate failure/retry/delayed-response cases. Canonical
29 reader tests and six research tests pass. The older canonical renderer
receives surgical hooks, not a wholesale replacement. Actual no-override
production acceptance now passes the same1,792 checks and both full SDK hashes,
with six separate live failure/retry/race cases. Native artifact14101237393
has997,358,400 payload/999,956,480 tar bytes below1e9;33 served bodies,
436 download pins,113 original entries and all115 actual scientific asset
bodies verify. No private fixture is being substituted for that live proof.
[Actual acceptance](data/participation-access/20261114-louisiana-native-groups-01/website-acceptance.json).

These observations improve the available2026 administrative demographic
evidence but do not qualify a population turnout denominator, precinct map,
new modeled mean or a causal stay-home/switching/entry estimate. Continue the
all-state compatible-frame, local-model and source-conflict work; full audit
and then beautification remain pending.
[Source scope](SOURCES.md#2026-louisiana-native-earlyabsentee-group-map-and-data)
and [complete reproduction](docs/DATA.md#louisiana-native-earlyabsentee-group-compositions).

## Exact historical integer-format holds reconciled

The native source-format successor qualifies179 previously held administrative
cells: Pennsylvania163 and Utah16. A digits-only upstream classifier had labeled
proper comma-grouped integers as noninteger. Source29ec905 corrects only that
generated flag and exact integer format, independently checks the native
measure/value, and retains the original flag/literal/native fields. Unknowns,
suppression, malformed grouping and actual fractions are not turned into counts.

History `a8e917a7` retains all121,661 cell identities/39 snapshots/102 decisions,
12,837 zeros and115 unknowns. The305 genuine fractional holds and all16 other
state shards remain exact. The complete554,009,197-byte successor includes
all three inputs, code, ten tests, every query/output and the179-cell comparison;
two fresh replays and a genuinely extracted download reproduce all20 files.
This is not179 people, new turnout rates or qualified historical boundaries.
Current2026 counts900c/nativeb591 and every model/weight/House gate stay unchanged.

The full successor is immutable445021938 and active in catalog6f5c68a9.
All20 immutable paths verify anonymously; only the PA/UT state bodies change.
Actual no-override desktop/mobile checks cover all358 affected row renderings
and both complete554,009,197-byte ZIP hashes. Ten canonical tests pass; current
site bodies/manifest remain exact to the already accepted native artifact,
without another build, source acquisition or model refit.
[Actual source-format acceptance](data/participation-access/20261114-historical-native-integer-01/website-acceptance.json).

Continue the substantive all-state joint-source, population/frame and supported
local-model gaps below; do not refit unchanged NORC observations for activity.
The previous bounded delivery remains accepted and reproducible.
[Complete source-format successor](docs/DATA.md#historical-native-integer-format-successor).

## Historical source cells and Marion counts: retain the model-frame gaps

Earlier accepted delivery retained by the exact source-format successor above.

The historical projection now exposes121,661 source-separated administrative
cells in39 snapshots across18 jurisdictions for2018/2020, with all102 state/
year decisions, genuine zeros and explicit unknown/withheld cells. It is not
another candidate-return inventory: only directly labeled Ballots Cast and
registration stocks enter the typed reader. It is also not a qualified
historical precinct map, turnout denominator or geographic identity join.

Marion County Iowa adds one native, unofficial November3 General Election
Total Ballots observation16,373, with25,041 contextual registered voters.
Iowa all-method county coverage is2/99, not nationwide county completeness.
All399 prior Iowa observations/source modes, other50 state shards, native
`b591e846` and the current modeled snapshot are unchanged.

Research source `8d4e6ea`, website source `ea329b33` and active catalog
`ac0293a6` carry independent history `88d51667` and counts `900c675c`.
The complete historical553,681,587-byte package and repaired Iowa41,721,387-byte
fact-only SDK are immutable445000489/445000488 with authenticated and anonymous
full-body verification. Both include complete numerical sufficient inputs,
code, tests, queries, decisions and genuine extracted-download reproduction.
The source and package critics caught real state-navigation and SDK-test
problems; those were fixed, not waived. Earlier failed/private packets remain
history, not published substitutes.

Actual website acceptance now passes at1440/390 without source/data/DOM/style
overrides: all121,661 historical cells, all51 current readers, Iowa's four
applicable modes and both complete package hashes at each width. Separate
503/checksum fault/retry cases pass without fabricated values. Actual native
artifact14098410480 is997,339,994 payload/999,936,000 tar bytes below1e9;
all32 live bodies,436 old download pins and113 original publication entries
are preserved, with115 actual asset bodies hashed. Canonical23 reader tests
and surgical older-renderer persistence pass without changing protected
HEADs/indexes or unrelated code. The complete acceptance record is
[retained here](data/participation-access/20261114-historical-native-and-ia-01/website-acceptance.json).

Continue the substantive all-state source/model work. These additions do not
justify a NORC refit, new fitted means, extrapolated local demographic turnout
or identified individual switching/nonparticipation/entry. The existing33/17
House gates, Texas+11.97610548 Democratic-share-point result and CA/NE frame
holds remain. Reuse the113,020-case original and accepted fits unless verified
inputs/code change; the last successful November13 source CSV/codebook are
byte-identical to those originals. A November14 web-tool403 on the download
declaration is recorded separately, not misrepresented as a new measured
native-origin denial or a claim that the dataset is absent.

Audit636 and then beautification637 remain pending the genuine remaining
integration; do not close source holds to make the checklist appear finished.
[Source scope](SOURCES.md#historical-native-administrative-cells-2018-and-2020)
and [complete downloads](docs/DATA.md#historical-native-source-cells-and-marion-iowa).

## Regional counts and complete downloads are live; continue genuine gaps

Earlier accepted regional delivery retained by the historical/Marion successor
above; do not repeat its acquisition, source fit or publication.

The reviewed seven-state successor is now atomically active:
catalog `b2d439b7360ad3e301d885779559776281ae6b12`,
counts `b21e7c22`, native `b591e846`. All87 immutable file checks pass;
the other44 state shards and all other catalog entries remain exact.
Texas now has11/254 direct counted-ballot counties, not the older9/254.
New Mexico's existing2,177 shapes have1,208 bound counts,969 unknowns and
six held rates; no new geometry or fabricated local demographic estimates.
The80 selected Michigan QVF observations are source-defined activity, not
tabulator ballots or deduplicated people. NE's reporting subtotal is not closure.

Immutable444945203 provides the full161,578,808-byte sufficient-fact package
and87,841,022-byte standalone SDK. Both92-output blocked replays and genuine
extracted-SDK execution pass; all51 jurisdiction decisions and earlier source
packages remain included. Scientific source8c422c9 and its73 maintained plus
73 actual canonical tests are persistent. Do not rerun this accepted scientific
campaign or refit the unchanged NORC observations for activity.

The real coverage-panel download defect is fixed, not waived. Website
`a3af4c49` passes both source guards and actual Pages43547527463; artifact
14095221200 has997,322,442 payload/999,915,520 tar bytes below1e9. All31 live
bodies,436 old download pins and113 original publication entries are preserved;
all115 actual published asset bodies are hashed (35 native+80 linked).
Actual final tests at1440/390 pass all51/306 reader frames per width,220
county/mode selections,430 MO/WI/NE source details, every2,177 NM map tuple,
both real415/672 polygon clicks, visible county/precinct package links,
historical-link clearing and both complete161,578,808-byte ZIP hashes.
No data/DOM/style overrides or browser errors; all browsers close.
The source fix is separately critic-approved;16 reader tests, Astro check,
the frozen-input build's six independent contracts and actual canonical11
regressions pass. Canonical coverage files equal the published source;
the deliberately older renderer retains only the four-line legacy-link
addition, preserving unrelated code and protected HEADs/indexes.
Keep the first failed proof as history; do not repeat this accepted release,
scientific replay, data activation or site-build campaign.

New Mexico native-reference revision34 is already live and persistent;
older wording below that called it delivery-pending is superseded. The narrow
qualified numerator/clock/diagnostic update changes no prior, fitted mean,
probability or weight. CA and NE control changes remain held without a proven
frame bridge. NE's140 registration difference is not new voters or a warrant
to transport a stock. No new individual switching/stay-home identification
follows from additional administrative count snapshots.

Continue genuine all-state compatible joint-source, population/frame and local
coverage gaps after this delivery. Keep all source-access stops and complete
query downloads. Do not manufacture county/precinct estimates or close blocked
source holds to unlock the requested full audit636 and then beautification637.
See [current scope](SOURCES.md#2026-regional-native-counts-and-new-mexico-map-bindings)
and [complete packages](docs/DATA.md#current-regional-native-counts-and-map-bindings).

## Current SC/AL counts are live; continue the regional integration

Historical acceptance receipt, retained by the regional successor above.

South Carolina's native2,054,835 Total Voter Turnout is now a separate state-only
observation. Exact active-registration stock and count-update clock remain
unknown; no local observations or demographic turnout are inferred.
Alabama adds38 complete source-column county sums and1,195 unmapped reporting
rows, retaining29 older county observations and four genuine zero rows.
Native percentages/source anomalies remain unrepaired; no new common Alabama
state total, analytical denominator/rate, House endpoint, source fit or weight.

Production QA found and fixed stale county aliases in both UF views:
Baldwin now86,472 in every mode instead of86,040 in those older exports.
Generic reviewed alias binding retains all originals, pins complete occurrences
and refuses conflicting records, duplicate selections and rate promotion.
Source0fd3fee, immutable444853341/-02 and live counts917e37ec/catalogaf7a497e
are persistent. Both full97-test/57-output blocked replays, three SDKs and
actual canonical reproduction pass. Real desktop/mobile all67x4 county
selections/source identities/inventories/zeros/full ZIP hashes pass; all51
jurisdictions, nativeb2, model33, means, weights and33/17 House gates survive.
See [source scope](SOURCES.md#2026-south-carolina-and-alabama-native-source-counts)
and [complete downloads](docs/DATA.md#current-south-carolina-and-alabama-native-counts).

Do not repeat accepted SC/AL acquisition, decoding or releases. The regional
successor above preserves these observations and corrected selections.
Complete jurisdiction decisions are not complete nationwide precinct turnout.

## Current House-model disclosures are live; source gaps remain

The four independent-critic disclosure fixes659 are integrated without
refitting or changing source counts, weights, current points or33/17 gates.
Selected state/group points now show nine-family/profile ranges; exact
endpoint versions are not native update clocks; conditioned totals are not
prediction accuracy; prior D/R versus no-House-choice categories are explicitly
modeled, not observed absent/new/returning people. Retention uses its own
prior model-assigned D/R denominator and missing retention is not0%.

Scientific sourceae9c997/immutable444685503 contain a7,039,622-byte/13-member
complete public-aggregate projection replay and17,693,301-byte CSV with all
118,800 state/group/metric/variant decisions. All three original public profile
bodies and exact withholding decisions are included. No private source-model
fit is claimed reproduced. Two7-test/four-output isolated blocked replays,
14,850 actual client scope checks and55,710 display checks pass.
The explicit outward/0.01pp net-sum display-rounding allowance changes neither
raw exported bounds nor old points. Ranges are not confidence intervals or
all uncertainty; source-frame/affinity assumptions remain separately disclosed.

Websitef84b0f3 is live after guards43502379124/43502827953 and actual
Pages43502828046. Native artifact14075411840 has997,353,884 payload/
999,956,480 tar bytes, both below1e9. All32 served bodies and every old saved
numeric cell match;436 prior download pins,113 archived models and independent
Which Candidate/Interactive Analysis HTML remain. Live72 exact point/range
cases across both widths, both full ZIP hashes and single-request caches pass.
Separate503 optional-source failure/retry cases preserve points. All43 driver
tests also pass in the actual canonical checkout; only the owned test-script
key is added to its older manifest. No HEAD/index or unrelated script is reset.
See [source qualifications](SOURCES.md#current-house-model-disclosures-and-variant-sensitivity)
and [acceptance](data/participation-access/20261113-house-model-disclosures-01/website-acceptance.json).

The entire catalog047df0ce remains unchanged, including Texas9/254 counts,
Missouri/King context, native observations, House endpoints and model33.
Do not repeat this disclosure/model-replay campaign. Continue genuine
all-state native and compatible joint-source gap resolution and qualified
numerical updates; unchanged NORC files do not justify another fit.
Full audit636 then beautification637 remain behind genuine unfinished
implementation; sole45-minute continuation124 stays active. Older campaign
IDs below are historical receipts.

## Texas integration is live; nationwide work remains open

The user-requested Texas implementation and independent source critique are
integrated: eight native counted-ballot additions bring coverage to9/254
counties, with245 explicit gaps. All five already-acquired but previously
unselected products are now processed. Harris1,392,280 counted versus1,393,495
roster/native minus4,085 and all254 early/mail rows remain unchanged.
Attestation/posting dates are not count-update clocks. Hemphill/Moore arithmetic
conflicts and Cameron's native registration anomaly are retained unrepaired;
no analytical rates, statewide total or individual histories are inferred.

Scientific source7484828 is published/canonical. The shared routine activates
counts01c3cd0a/nativeb2a69fc5 in catalog047df0ce, retaining every other dataset
entry and Missouri/King context. Immutable444663136 provides20 complete assets:
81,155,865-byte/210-member numerical analysis and7,916,024-byte/22-member SDK.
All assets pass full authenticated and anonymous byte checks. Parent56
focused tests, two83-test/90-output isolated blocked replays including actual
canonical code, and standalone SDK pass. Actual production passes1,088 cases,
all51+306 reader frames, six modes/both widths,9 counts/245 unknown county
features and visible complete-download/full-body hashes at both widths.
Website8264955 and its31 served bodies are unchanged; no site rebuild is
needed. See [complete source qualifications](SOURCES.md#2026-texas-eight-native-county-reconciliations)
and [acceptance](data/participation-access/20261113-texas-county-reconciliations-01/website-acceptance.json).

Texas remains partial; the statewide recorded+11.976 Democratic-share versus
+23.952 D-R-margin distinction and33 qualified/17 held behavioral comparisons
are unchanged. Continue genuine all-state source/model reconciliation, not
another Texas replay. The four current-model disclosure fixes659 are now live
as described above. Full audit636 then
beautification637 stay behind unfinished implementation. Sole45-minute
continuation124 remains active; older campaign IDs below are historical.

## Missouri native county additions and independent critique

The shared routine adds Boone67,527 and Cole29,108 native Ballots Cast, plus
all29 Cole statistical reporting rows. Boone's six-page factual source and
Cole's complete30-row scanned turnout table are qualified separately;
no candidate sums or statewide totals are substituted. Their distinct
November9 clocks have no supplied timezones. Raw registered stocks130,157/
55,406 and printed51.88%/52.54% remain context; analytical rates and
denominators remain null. Cole ABSENTEE repeats the whole55,406 register
stock and must not be added into110,812. All29 rows stay table-only, not
qualified precincts.

Two82-test/57-output blocked replays, actual canonical replay and isolated
31-observation SDK pass. Immutable444603376 supplies21 fully verified native
assets, including the11,985,834-byte/142-member complete analysis.
Counts55a8f41b/catalog46bd3ae3 are activated after54 immutable-body checks
with zero cached-activation requests/parses/compilations/builds.
All old Christian/other50 jurisdiction records, statewide snapshot,
native3bcc/model33/House/weights and earlier downloads remain unchanged.
The Missouri statewide/ENR and Johnson native403 routes remain stopped.

The8a1da7f review adds only two county identities on unchanged Census county
context; all834 prior joins,1,329 records and20 geometry collections remain.
Immutable444601898 supplies six full assets and a25,589,619-byte/39-member
contextual package; two full-member offline replays pass. Website8264955
passes17 tests in both maintained/canonical trees and actual production86
cases/58 reporting-row selections/all51+306 reader frames/full native and
context download hashes at both widths. Actual Pages43486985052/main guard
43486984973 succeed; native artifact14069140286 is997,326,856 payload/
999,925,760 tar bytes, both below1e9. All31 live HTML/script bodies equal
the artifact;436 earlier full-download pins,113 archived models and independent
Which Candidate/Interactive Analysis HTML remain unchanged. Both final
production images are reviewed. The actual proofs/public records are linked
in the [acceptance](data/participation-access/20261113-missouri-native-counts-01/website-acceptance.json).
Missouri remains **3/115 source counties**, with112 unknown, not zero.
This does not qualify a statewide demographic/behavioral model update.

The user-requested independent critic finds no blocking arithmetic defect in
the current learned House estimates. Its earlier entropy-model/nullspace
criticism applies to archived scenarios, not the current nine learned
family/profile variants. Its second-agent Cole image transcription matches
all30 rows/240 comparisons; this is not blinded human certification.
Four nonblocking disclosure improvements remain as659: surface model-family/
profile sensitivity beside points, clarify conditioned totals versus predictive
diagnostics, persist endpoint version/completeness, and use explicit modeled
source-category labels. Keep the requested provisional estimates; do not
replace them with bounds only or invent a design confidence interval.

Texas implementation658 is now integrated as described above; do not treat
its earlier isolated candidates as current work. Full audit636 then
beautification637 remain behind genuine unfinished implementation.

## King County native count successor and contextual join

The native county observation is now935,956 printed Total Ballots Cast, replacing
601,199. All17 identical PDF headers retain1,460,414 registered voters and64.09%.
The334,757 increase is a dated snapshot change, not new people or staying home.
PDF clock November12,2026,15:10:05 has no supplied timezone; CSV clock is absent.
The full115-contest/286-choice/1,430-cell CSV and914 PDF measure queries retain
the native minus-one contest accounting residual and186-versus185 counter
comparison unrepaired. Analysis rate and denominator qualification stay held.

Source e69a266 is published/canonical,85 affected tests pass, and the complete
82-test/57-output replays, actual canonical replay, isolated SDK and standalone
concordance pass. All27 full assets of immutable444549012 are verified.
Catalog0c6c232 activates counts06711a2f with54 verified runtime bodies and zero
activation requests, parses or site builds. Other117 WA records,50 other shards,
provider/early/mail frames, native3bcc, model33, House outputs and weights remain.

The actual browser exposed a tightly coupled old contextual-review checksum:
King's updated count appeared in the sidebar but was not attached to its polygon.
The explicit successor review b1f5149 changes only that source record, retaining
833 other joins and all20 geometry collections without weakening either checksum
guard. Immutable444563227 provides six full assets, including a14,514,584-byte
complete numerical/context/native-analysis archive; two36-member offline replays
pass. Website67455da pins the successor;17 tests pass in both maintained and canonical
trees, with Astro checks and the complete build/preparers passing. Actual
production verifies312 map values across four modes and both widths, King
polygon selection,39 county counts/38 rates and the full-context download hash.
Both final production images are reviewed. Pages43479566667 and main source
guard43479566728 succeed; actual native artifact14065126605 has997,324,587
payload/999,925,760 tar bytes, both below1e9. All31 live HTML/script bodies
equal the artifact; independent Which Candidate/Interactive Analysis HTML,
436 old download pins,113 archived models and prior drivers remain unchanged.

The [public acceptance](data/participation-access/20261113-king-native-count-refresh-01/website-acceptance.json)
and [observations](data/participation-access/20261113-king-native-count-refresh-01/observations.json)
record the full delivery. Canonical synchronization preserves both protected
HEAD/index pairs, unrelated research files and the deliberately older explorer;
107 missing published test inputs are restored without overwriting existing
files. This completes bounded655, not the nationwide project.

No new precinct data, statewide WA estimate, qualified rate, model fit or weight
is introduced. The two denied King routes stay stopped. Independent website
5d6785 and research9bf56a2 publications are preserved, not reset. This does not
close the broader all-state/model work or unlock audit636/beautification637.

## Wayne County native statistical counts integrated

The completed integration adds770 native reporting units and a separately
labeled747,004 administrative composite:724,872 main-report Voters Cast plus
22,132 in the disjoint Belleville/Sumpter/Van Buren supplement. It is not a
printed native county parent, a unique-person count or observed staying home.
All217 factual worksheets, both distinct November6 decoded Excel clocks,
three zeros and61 non-Precinct labels remain in complete queries. Registration
discrepancies and the supplement's zero/N/A remain unrepaired; analysis rates
are withheld.

Catalog783199c atomically activates counts e4bd2004 and native bindings3bcc590d,
with87 immutable runtime bodies verified and no source reparse or activation
build. Only four county-mode contextual bindings are appended; all old geometry
and binding bodies,232 previous Michigan observations, other50 jurisdiction
shards, statewide/provider observations and all model/House outputs remain.
Michigan now has three selected county observations out of83 reference counties,
plus833 source reporting rows. This is not a new precinct map or complete
statewide Michigan participation estimate.

Shared source2324a9e is published and canonically persistent;83 affected tests
and both80-test/90-output offline replays, actual canonical replay and isolated
SDK pass. Immutable release444407182 provides20 fully verified assets, including
the100,678,076-byte complete analysis, all771 selected canonical observations
and all native statistical queries. Website ecd2f02 fixes only the tightly
coupled hard-coded two-county coverage message. Its actual Pages artifact and
live application bytes pass, with payload997,287,791/tar999,884,800 below1e9.
The linked [acceptance](data/participation-access/20261113-wayne-statistical-counts-01/website-acceptance.json)
retains the no-override production browser results and full-download checks.
The independently older canonical explorer and both protected HEAD/index pairs
are preserved; missing published test dependencies are restored without
overwriting that explorer.

This closes bounded653 only. Model33, all nine House family/profile outputs,
NORC weights, the33/17 behavioral policy and all earlier numerical downloads
remain unchanged. Continue genuine remaining implementation before full
audit636 and then restrained beautification637.

## Recorded House swings: default map corrected and verified live

The November13 screenshot exposed a display-policy problem: the initial
like-for-like comparison filter hid Texas's known counts. The default now
shows recorded House changes for all50 states, including Texas
**+11.97610548 Democratic two-party-share points** (+23.95221096 D-R margin
points). Hatching distinguishes the17 candidate-coverage/election-scope
holds; it does not erase their raw values or qualify them as preference
swings. Switching and participation explanations retain the33/17 policy.

Website9c06c56 is verified against the actual native Pages artifact and
production desktop/phone browsers. Recorded swings load without the NORC
model download; both model-failure/recovery cases and50 no-JavaScript rows
pass. All old links,436 full-download pins,113 archived models, accepted
fits/weights and current numerical queries remain unchanged. The39 affected
tests and Astro checks also pass in the guarded canonical checkout.

This finishes the bounded screenshot correction, not the remaining project.
Wayne's native compilation, independent statistical checks and reviewed
new-source/count integration are now completed in the bounded entry above.
Full audit, then beautification, remain behind the actual remaining work.

## New Jersey: 15 administrative subtotal successors verified live

The existing shared routine now updates **15 county observations** from the
already compiled native reports, retaining all21 county decisions and32 dated
contexts. These remain **early-voting + Election Day + tallied-mail subtotals,
provisional excluded**, not native all-mode totals, unique voters or observed
staying home. Atlantic decreases36 to94,256; Morris increases442 to199,582.
Union's accepted congressional parent becomes179,217; its different municipal
parent178,802 is not substituted or added. The12,574 sum of changed observations
is not a statewide participation total or new-voter count.

Salem's three same-clock conflicting reports remain held; its older dated
observation is preserved. Cape May's42,442 native all-mode summary, Bergen,
Hunterdon, Essex and Hudson remain unchanged. Other92 NJ records, all50 other
state/DC shards, the statewide snapshot, provider modes, native991 bindings,
model33, NORC weights and all nine House family/profile outputs remain exact.
No new registration denominator, rate, geography or local demographic model
is introduced.

Shared source046897e is published and guardedly persistent;75 affected tests
pass in both maintained and canonical trees. The distinct component-sum binding
checks one native parent, distinct columns, physical encoded headers or explicit
pinned visual review, every count mirror and unchanged measure semantics.
Both fresh69test/57output offline replays, actual canonical replay and isolated
source SDK pass. All16 full assets in immutable release444238558 are verified
authenticated/draft then anonymously/public. The complete15,239,791-byte/
141-member packet includes every sufficient input, full numerical query and
code/test/result, plus the entire accepted native analysis; public replay does
not claim extraction of excluded publisher templates.

Catalog25abfa3 activates counts64e9f92 after54 immutable body checks, with zero
source requests, re-parses or website builds. Actual production passes306
bindings/51 selectors,14 statewide reference cases,100 NC county and432 WY
unit selections at both widths, plus252 NJ county selections/six modes and120
changed-source checks. Both full download hashes pass; desktop/mobile images
reviewed. Unqueried production HTML and all22 scripts remain byte-identical to
accepted website5168917. Full downloads and acceptance records are linked in
[the data guide](docs/DATA.md#current-new-jersey-administrative-subtotal-refresh).
This finishes bounded652, not the broader all-state/combined-source work.
Audit636 and then beautification637 remain queued after the real prerequisites.

## Oregon state reference and model revision 33

The genuine Oregon successor is now scientifically compiled, published and
active in the data catalog: **2,019,444 Ballots Counted / 3,109,145 Active
Registered Voters**, native64.95%, clock11/13/2026 | 1:45 AM PT.
The runtime increase468,367/+56 and separately dated model-reference
increase127,839/+61 are distinct from the raw-crawl increase7,894/0.
Hidden backend counts do not establish completeness or replace the active
registration stock. No new participant or staying-home history is observed.

The distinct shared state-only operation preserves all51 jurisdiction shards,
other statewide/provider/mode observations and native bindings. It does not
weaken county-coherence or fixed-registration guards. Catalog1f4e6b1 activates
counts76878ba after54 immutable body checks, without a build or source reparse.
Model33 changes only the existing Oregon primary reference/registered partition,
retaining its1,655-case Civic weights/probability and every other state's
numbers. Conditional source units2,083,361.267128987.../1,025,783.732871013...
are not observed people or validated staying home. The separate monthly
registration and held envelope contexts, all34 existing scenarios, all17
earlier complete outputs and nine House family/profile outputs remain.

Shared source29f7362 and ten owned canonical files are persistent;80 affected
tests pass in both trees. Immutable data444190384/model444188768 supply all
14/31 full assets, authenticated/draft then anonymously/public verified.
Both fresh63test/57output data replays, both5test/48output/whole-ZIP model
replays, actual canonical replays and isolated source SDK replay pass.
Public sufficient-input replay does not claim excluded publisher HTML
re-extraction. Complete numerical downloads, not metadata-only replacements,
remain in [the data guide](docs/DATA.md#current-oregon-state-reference-and-model-revision-33).

Website5168917 is verified live and canonically persistent after70 required
tests/Astro and actual canonical four-test/full-release projection regeneration/
Astro. Native Pages43425281622 and both exact source guards pass; actual
artifact14037436051 has997,241,489payload/999,833,600tar bytes, both below1e9.
All436old pins/113archived models/unrounded33values remain. Unqueried live
HTML and all22scripts match. Production passes all306bindings/51selectors,
14state-reference cases,100NCcounty/432WYunit selections at both widths,
and four-mode79Civic/112flow/2margin/34scenario/51decision checks with full
CSV/group-query hashes. Four actual production images reviewed. Four owned
website paths are guardedly persisted, preserving independent package scripts,
the older explorer and both protected HEAD/index pairs.
See the [acceptance record](data/participation-access/20261113-or-state-reference-01/website-acceptance.json).
The167-original comparison's genuine NC/OR successors are now integrated;
ND's different HTML had identical facts. Do not repeat that completed crawl,
repackage accepted releases or refit unchanged NORC inputs.
Broader624/626/631/632/633 remain open. Complete genuine remaining implementation
before the requested full audit636 and then restrained beautification637.

## Coherent North Carolina counts and native-source revision 32

Preserved accepted predecessor; revision33 above advances Oregon only.

The shared routine now uses the verified newer NCSBE snapshot for both the
state reference and all 100 existing county observations: **4,243,180 ballots**,
with **7,885,046 registrations** unchanged. The runtime increase is 20,078
against its actual accepted 4,223,102 baseline; the selected model reference
increases 19,825 against its separately dated 4,223,355 baseline. Neither is
the 58-ballot change between the two latest raw crawls. Each county retains its
own literal source clock; the statewide label is November 12, 2026, 6:33 p.m.,
without a supplied timezone. Retrieval time is separate.

Only the NC shard, current snapshot and index change. All other 50 state/DC
shards, 403 other NC observations, six other statewide reporting rows,
6,450 early-activity rows, 135 provider demographic rows and the native-binding
dataset remain exact. Existing county identities, registration fields, mode
distinctions and geography/rate holds are preserved.

The full native state/county aggregate files supply 327,240 joint count cells;
all county aggregates reproduce their state counterparts, including zeros.
Revision 32 supplies all **7,575 source-mode group projections** and every
original-source query as complete downloads. These are partial administrative
cast-count groups, not requests, individual histories, full-election demographic
turnout or group-registration denominators. Source gender and registration-party
fields are not silently mapped to survey gender or candidate choice. Different
mode feeds/cutoffs are not added or assumed aligned with the all-mode counter.

Model 32 updates only the existing NC reference/bookkeeping and the dated older
snapshot's historical disposition. All 34 registered frames, means, weights and
qualification flags remain exact; so do the nine House family/profile outputs.
NC conditional source units remain 4,427,914.405402 / 3,457,131.594598.
The nominal count-minus-model comparison is not validated error or observed
staying home. No NORC refit, new scenario or local demographic allocation occurs.

Shared source58ed929 is published and guardedly persisted canonically;
114 affected tests pass in both trees. Complete immutable releases444146422
(data:19,604,553bytes/141members/20assets) and444146420
(model32:270,632,645bytes/42members/24assets) have every asset full-body verified
authenticated/draft then anonymously/public. Both fresh data replays pass
48tests/all57outputs; both model replays pass6tests/all22outputs and whole-ZIP
exact reproduction. Actual canonical replays pass. The complete source SDK also
replays all native originals/queries in an isolated standard-library process.
The cached routine preserves all work bytes/mtimes without parsing or requests.
See [complete downloads](docs/DATA.md#current-coherent-north-carolina-counts-and-native-source-revision-32).

Catalog60bf14d atomically activates counts967054a after54 immutable body checks;
all other entries, including native991c5863, remain unchanged. Website3cfd938
adds the small model32 projection and direct full group/query downloads.
All70 affected website tests and Astro pass. Six owned website paths are
canonically persisted; its four projection tests, full-release regeneration and
Astro pass without changing independent package scripts or the older explorer.
Native Pages43417847986/guard43417847633 pass for3cfd938.
Actual artifact14033436506 contains997,241,488payload/999,833,600tar bytes,
both below1e9, with22unchanged JS bodies,436old pins and113archived models.
Actual unqueried production HTML matches that artifact byte-for-byte; all22
served scripts match source. Production passes306bindings/51selectors and all
100NCcounty/432WYunit selections at both widths, plus four-mode79Civic/
112flow/2margin/34scenario/51decision checks and full CSV/group-query hashes.
Desktop/mobile screenshots reviewed. The initial local count-checker failure
was a wrong source-link label assumption; QA-onlya2fb768 corrects its selector
without changing application bytes or requesting another build.
See the [acceptance record](data/participation-access/20261113-nc-native-successor-01/website-acceptance.json).

The bounded cached nationwide comparison also checked167existing originals:
163are byte-identical; ND's changed HTML retains identical native facts.
OR's genuinely newer counted-ballot/active-registration reference has now
advanced through the separate operation described above. Its runtime and
model baselines remain distinct; separate envelope observations and existing
fixed-registration guards are preserved.

Broader624/626/631/632/633 remain open. After the remaining implementation,
perform the requested full audit636, fix substantive defects, then understated
beautification637. Preserve actual source-access stops and complete downloads;
do not close prerequisites merely to unlock those final phases.

## Coherent native refresh and ballot-control revision 31

Preserved predecessor; revision32 above is the current NC/count/model successor.

The verified WY discrepancy below is now scientifically resolved through the
shared maintained routine9c787a5:191,713 native ballots across23counties and
432reporting units, versus191,688 previously. Only six county and20unit counts
change (+25); all455provenance records are current. Countscddb52cc and
native991c5863 activate together at cataloge7413a1, after87immutable bodies
were anonymously verified. All other catalog entries,51jurisdiction decisions,
provider early/mail frames, registration fields and rate/geography holds remain.

Model31 changes only the existing WY ballot-only reference and separately
scoped valid-choice context. No registration denominator/scenario is fabricated.
All34scenario CSV bytes, other50state/51control rows,781-case Civic prior,
fits/weights/qualifications and House outputs remain unchanged. The valid-choice
context184,254 includes1,031unassigned write-ins, excludes1,231over/6,228under,
and is not new voters, swing or switching.

Both complete immutable data/model releases444062632/444062631 are verified:
73,306,625bytes/207members and251,010,401bytes/32members, all17/19assets full-body
checked authenticated/draft then anonymously/public. Both fresh data extractions
pass33tests/all90outputs; both model extractions pass7tests/all17outputs and
whole-ZIP exact reproduction. Actual canonical89tests and both full replays pass.
The cached compilation preserves every work byte/mtime; activation reparses no
sources and launches no website build. Complete downloads remain numerical.

Website30371c8 displays the verified model31 projection and explicitly labels
unknown source clocks rather than printing null or using retrieval time.
Native Pages43405520853/guard43405520921 pass. Actual artifact14026913742 is
997,240,701payload/999,833,600tar bytes, both below1e9;436older download pins,
113archived models and all22JSfiles remain (one intentional clock-label patch).
Actual production passes all306bindings/51selectors and every432WYunit
selection at both widths, plus four-mode79Civic/112flow/2margin/34scenario/
51decision checks, exact CSV hashes and current complete ZIP links.
Four new desktop/mobile screenshots reviewed. Canonical code/display,
full offline replays, exact display regeneration and Astro pass.
The independent canonical package and deliberately older/unrelated local
explorer remain protected; the tiny maintained reader patch is preserved in
the [access record](data/participation-access/20261113-wy-native-successor-01/website-reader-change.patch)
rather than replacing that unrelated local script. This bounded increment is
verified; it does not finish nationwide coverage or the broader model work.

Broader624/626/631/632/633 remain open: nationwide within-state precinct/office/
mode qualification, broader reviewed native-product registration and genuinely
compatible poll/Census/registration/mail model reconciliation. Primary403stops
remain real; do not bypass or relabel them resolved. Do not reacquire accepted
sources or refit unchanged NORC merely for activity. Full audit636 followed by
understated beautification637 remains pending after implementation.

## Complete native context revision 30: verified live and persistent

The existing Minnesota model context was stale:2,490/4,105 reporting units and
1,224,405 native reported counts. The already-accepted November10 source
explicitly reports all4,105 units/87 counties and derives2,852,618 Total Number
Voted. Generic source7963b13 rereads every original record through reviewed
column roles and compares all unit/parent count and component queries.
It replaces one non-selected context, not a model or selected registration frame.

All51state rows and34conditional scenario CSV bytes remain identical to29.
The separate November2 Registered-only stock3,927,036 and all modeled means,
weights/priors/qualification flags are unchanged. Native7AM3,927,697 and
Election Day147,357 registration fields remain separate; their sum is only
source-component context, not a population/turnout denominator. All60component
conflicts,six electorate excesses,32zeros and null precinct rates survive.
The legacy context ID is retained for provenance; current scope and measure
explicitly say complete native reporting units, not generic physical ballots.
No new source acquisition, geometry, scenario or outcome fitting.

Full179,023,914-byte/29-member packet contains the entire107MBprior29 and
71MBaccepted native packet, all14numerical outputs, code/tests and replay.
All16release443999393 assets are authenticated/draft then anonymously/public
verified. Independent checks cover every4,105 raw records/87 parent totals.
Both fresh extractions pass7tests and reproduce the whole ZIP offline under
blocked/probed network/DNS/children; all14outputs additionally compared
individually in both extractions. Actual canonical34tests and7test/14output/
whole-ZIP reproduction pass. Complete downloads are in
[DATA.md](docs/DATA.md#current-native-source-context-revision-30).

Website539cc68 advances only current archive/CSV metadata; all displayed
state/scenario values remain exact. Required69tests/source Astro pass.
Three owned canonical website paths, display regeneration,3tests and Astro
pass with the independent package/older29data preserved. Native
Pages43395764741/sourceguard43395764723 pass for539cc68. Actual artifact14023137622
has997,240,655 payload/999,833,600 tar bytes, both strictly below1e9, with all22
public JS bodies,436old download pins and113archived models preserved.
Production desktop/mobile/no-JavaScript/blocked-JSON checks pass every old
Civic and current34scenario/51decision value plus full CSV hashes/current
ZIP link. Desktop/mobile screenshots reviewed. Complete release443999393 is
public and immutable. Acceptance records are in
`data/participation-access/20261113-native-context-successor-01/`.
Full audit and beautification remain pending behind broader implementation.
The subsequent revision31 above resolves this then-verified native-count gap:
the older WY23county counts summed191,688, while
the already-held official summary and all432 native unit queries sum191,713.
Exact county-name identities agree; six counties change by+25 in total.
Reconcile source measure/scope and update only through shared native facts/
count compilation, retaining source clocks, mode/registration and geography
holds. Do not reacquire or refit the accepted HI/WY House products.

## Existing registered-frame model: revision 29 verified live and persistent

The full current control28 queries confirmed a real stale VT input, not a
duplicate source:506,512 registrations/311,009 native Votes Cast, dated November4.
The already-accepted November9 report supplies506,830/311,510 across the same
247 municipalities. Generic sourcef6abaa4 derives both values from the reviewed
native group facts and replays all90 count/624 printed-percentage checks.

Exactly one state row, one existing control and one existing scenario change.
All50other state rows,51other controls,33other scenarios and Maryland's complete
stock/card/accounting queries are preserved. No new model variant or scenario.
The754-case Civic source prior, weights and64.612177108391...% propensity remain
unchanged. Conditional modeled voter/nonvoter source units change from
327,268.430515/179,243.569485 to327,473.897238/179,356.102762.
These are not administratively observed people or confirmed staying home.
Native Votes Cast is context, not a physical-ballot or outcome-fitting target.
The nominal count/model difference is not a validated model error.

All37 focused tests pass. Independent Fraction checks and both fresh complete
archive extractions pass:6 packaged tests, all11 numerical outputs and the entire
ZIP reproduce byte-identically with network/DNS/children blocked/probed.
All13 release443966016 assets are authenticated/draft then anonymously/public
full-byte verified. Full107,093,238-byte/25-member ZIP includes the complete
prior28 baseline and full accepted native source packet, not only changed rows.
See [complete downloads](docs/DATA.md#current-registered-source-frame-model-revision-29)
and `data/participation-access/20261113-registered-control-successor-01/`.

The existing Civic research section now displays all34 existing registered-frame
scenarios in31 jurisdictions and all51 source-frame decisions. Website54ce62c
passes native Pages43392149287/sourceguard43392149124. Actual artifact14022130292
contains997,240,655 payload/999,833,600 tar bytes, both strictly below1e9;
all22 public JS bodies,436 old download pins and113 archived models survive.
All unrounded new model values match the actual artifact. Actual production
desktop/mobile/no-JavaScript/blocked-JSON checks pass every old Civic table and
the new34scenario/51decision rows; full CSV download hashes match.
Desktop/mobile screenshots were reviewed. Required69 tests and Astro pass.
Canonical science passes37 tests and a whole-ZIP/full11-output replay.
Five owned website files are guardedly persisted; the independently edited
canonical package is byte-identical. Its three new display tests, complete-release
display regeneration and Astro check pass. Both HEADs/indexes and unrelated
files are preserved. See the accompanying `website-acceptance.json`.
This is not a new top-level mode or model family.
The nine House family/profile outputs,33conditional/17held policy, fits/weights,
current count/catalog/native-binding versions and all earlier downloads remain.
Full audit and beautification remain pending behind the broader implementation.
The following revision30 above reconciles the already-held complete Minnesota
context without mixing its7AM/Election Day fields with the separate November2
registered stock, allocating state survey estimates locally or lifting holds.

## Native county conflicts: actual access stops, not repaired vote counts

The independent Washington TN election-office original returned403 and is
stopped. Howard IA's own county index returned200 and explicitly declared its
results viewer. That exact vendor URL returned200, but only a PDF.js template,
not election results. The actual redirected viewer's `file` parameter declares
the native document endpoint; that endpoint returned403 and is now stopped.
No guessed paths, browser/cookie/referer workaround, alternate client or cached
search-result counts were used. The existing supplied state-Gov and Civic87123
stops remain; none of these outcomes repairs the TN/IA/IL numerical conflicts.

The common collector now optionally exposes a private `response_trace` for
reviewed native viewers, retaining actual final URLs on200/304 without changing
standard public receipts or cache schemas. Stopped/security-challenge attempts
clear stale traces; redirect-host restrictions are unchanged. All39 directly
affected tests pass, including Python3.9 conditional-response handling.
Access records are under
`data/participation-access/20261113-county-primary-access-01/`.

No new candidate, participation or model values qualify. The complete numerical
release443915242 remains available unchanged; this access record is not a
metadata-only replacement. Continue with genuinely permitted independent
evidence and compatible already-held administrative/model constraints. Before
refitting or duplicating a control, check the full existing control/scenario
queries: the newer VT registration frame may update an existing conditional
scenario, but native Votes Cast must not become physical ballots or observed
individual staying home. Full audit and beautification remain pending.

## Newer county House snapshot: complete reconciliation, no unqualified model promotion

The November13 secondary snapshot26eb70e is now compared in full with both the
held November12 snapshot8049f27 and the older accepted exact county reference.
All3,155 distinct source/reference units and51 jurisdiction queries are retained,
including all3,143 source records,3,127 exact reference counties,28 source-only
and12 reference-only units. Reference coverage is49 states; Maine's16 counties
remain held. Source record presence is not nationwide comparable result coverage.

There are175 changed selected-contest totals across20 states versus November12,
plus12 reporting-field-only changes. Against the older exact county reference:
1,904 arithmetic-compatible rows,1,180 differing contest totals,48 geographic
holds,16 missing reference units,one reference zero,two same-total rounded-share
disagreements andfour missing secondary results. All12,405 native candidate
rows reproduce all3,127 reference D/R/O vectors. None of these contest totals
becomes ballots cast, demographic participation or observed staying home.

Follow up the genuine conflicts, not just the source inventory: Alexander IL
has secondary1,601 versus old exact zero; declared native IL-12 route87123 now
has an actual403 STOP. Howard IA differs in party shares despite equal3,702.
Washington TN has equal40,682 but opposite D-R margin signs across sources;
the existing export preserves literal native candidate names/parties/votes,
not positional assignments. Do not silently swap parties or manufacture exact
votes from the newer rounded shares. Resolve through permitted primary evidence.
AK's statewide hub/backfills, CT planning-region copies and ME-02's prior vector
hold remain. `sp24` is presidential-baseline change, not House-to-House swing.

Shared recipe-driven source03fb69f passes26 focused tests. Historical bounds
conservatively include two-decimal rounding before one-decimal publication;
all2,777 resulting historical intervals and6,172 current share comparisons
pass an independent exact-decimal check. Both fresh complete
archive extractions pass16 packaged tests and reproduce all six full numerical
outputs with network/DNS/children blocked/probed, zero attempts. Independent
decimal checks agree for every rounded-share comparison. The complete2,066,895-
byte/24-member ZIP and all nine release443915242 assets are authenticated/draft
and anonymously/public full-byte verified. Full downloads and records are under
[DATA.md](docs/DATA.md#newer-county-house-source-complete-reconciliation-downloads)
and `data/participation-access/20261113-county-concordance-02/`.

The earlier release443910979 is explicitly superseded for its narrower
historical rounding intervals; its assets remain byte-identical provenance.
No current count/share comparison, source classification or model endpoint
changes in the corrected release.

No new exact candidate endpoints qualify from this secondary product alone.
All nine existing family/profile endpoints, learned NORC fits/weights,33
conditional/17 behavioral holds, official HI/WY precedence and current count/
native/website versions remain unchanged. Continue native conflict resolution
and combined-source implementation. Full audit and beautification remain pending.

## Vermont native turnout: full count refresh and coupled display verified live

The declared November 9 native voter-turnout report now supplies all 247
existing municipal observations through the shared routine. Its 283 printed
legislative reporting parts reconcile to 14 county controls and the state:
311,510 Total Votes Cast (Includes Absentee), 506,830 Registered Voters and
193,189 included Absentee Votes Cast. All 90 cross-level count comparisons and
624 printed percentages match. All 247 town identities match after whitespace
normalization; no aliases, precinct allocation or new geographic joins.

Ten participation counts and 40 registration counts change. Six older
contest/scope rate holds are explicitly reviewed against the new same-report
turnout/registration frame; all 247 native registration-frame fractions are
supported. This does not qualify eligible-population turnout, unique people,
physical ballots, demographic participation or individual staying-home histories.
Source report date is November 9, 2026; no time, timezone or certification
status is inferred. Other 50 jurisdiction shards, both VT early/mail provider
frames and all existing municipal binding qualifiers are unchanged.

Research source25f7c37 adds reviewed native-part sums, exact header-equivalence
assertions and generic full-query/group/control replay. All 37 affected tests
pass. Both fresh complete-archive extractions reproduce all 57 batch outputs
and three full native numerical outputs under blocked/probed network, DNS and
children, with no unexpected attempts. The complete 12,541,210-byte packet
includes all51 baseline/runtime files and the nested complete native-source
analysis, not merely metadata. All11 assets in immutable release443852099/tag
`participation-vt-native-turnout-refresh-20261113-01` are fully verified
authenticated/draft and anonymously/public.

Atomic catalog9ba97246 activates counts784e30c6 from staged1c7a033c.
Production all306 bindings/all51 selectors pass. A real municipal-map drill
found stale hard-coded241/six-withheld copy, despite correctly updated geometry
counts. Website082575f derives the disclosures from actual count rows, separates
current-count and old boundary downloads, and fixes the PDF-as-CSV source label.
Its124 targeted tests and Astro check pass. Native Pages43373889995/source
guard43373890018 succeed. Actual artifact14013818063 has997,195,451 payload
bytes and999,792,640 tar bytes, both below1e9; all22 frozen source scripts,
436 previous download pins and113 archived models are preserved.

Actual production verifies all306 bindings/all51 selectors and all247 mapped
counts, denominators and fractions on desktop/phone. All six VT modes and
11 changed/prior-held town details pass without valid-data overrides. Canonical
shared code passes37 tests and reproduces all57 batch files/three full native
outputs offline. The canonical frontend retains its pre-existing local loader
and geometry gates: only the coupled disclosure/link changes are surgically
merged, and the published checker is restored as a missing file. This is not a
wholesale replacement of unrelated canonical frontend work. Canonical HEADs,
indexes and protected unrelated files remain unchanged.

Acceptance records are under
`data/participation-access/20261113-vt-native-turnout-01/`.

House endpoints, survey fits/weights and behavioral masks are unchanged.
Broader all-state/combined-source implementation and final audit/beautification
remain open; do not redo accepted NJ work or treat this as nationwide new data.

## Registration refresh correction: AL/OR are already integrated, not new evidence

The supplied directory's AL2026 workbook and ORNovember2026 PDF are exact
byte matches to already-integrated source releases24 and21. Their hashes are
already enforced by `alabama_monthly_register.py` and
`oregon_monthly_register.py`. Do not add duplicate control/scenario records,
refit unchanged Civic inputs or call these new2026 observations.
Existing full original/query/model packages remain the downloads; the no-op
record links them under
`data/participation-access/20261113-registration-source-noop-01/`.

The ALworkbook ends with October:3,390,357 active,462,824 inactive,
3,853,181 combined. The existing active/combined modeled units remain separate,
unvalidated registration-transport scenarios, not observed participation.
OR's3,112,307 monthly stock and its preparation date likewise are not a new
election-time cutoff, ballot total or staying-home observation. All existing
51state control rows and prior conditional scenarios remain unchanged.

Maintained shared readers now support direct XLSX as well as ZIP workbooks,
preserve and independently check raw caches/formulas/attributes/decoded values,
and support reviewed wide PDF queries with traced source-label carry and signed
stock-percent checks. All52 affected tests pass; accepted NJ/VT full numerical
outputs remain byte-identical. These are workflow/validation improvements,
not new source data, fits or a new website-data version.

**Before following another declared URL, search the full ledger and accepted
source fingerprints. Absence from the newest intake cache is not proof of an
unused source.** Continue genuinely new native returns/administrative constraints
and combined-source reconciliation; final audit/beautification remain pending.

## Native Cape May count refresh: now live through the shared routine

The same native Cape May `Ballots Cast - Total` observation is now42,442,
replacing its older41,278snapshot. Registered voters remain76,899; the
same-report fraction is55.191875056892805%, with55.19%printed. This is
unofficial/incomplete registration-frame participation, not eligible-population
turnout, unique people, partisan swing or observed staying-home history.

The shared routine processes the full19-row accepted NJ source scope and
changes exactly one observation. All50other state shards, allotherNJrecords/
provider early-mail frames and all126existingNJcounty-context qualifiers
remain unchanged. Source899505c adds reviewed cross-input factual assertions
and forwards the existing approved reference without weakening join checks.
Seventeen tests pass; two fresh extractions reproduce all57full outputfiles
offline. The actual canonical code also passes17tests and reproduces them.

Immutable release443823002/tag `participation-nj-native-count-refresh-20261113-01`
contains the full12,344,673-byte packet, not only the changed row. All eight
assets are full-byte verified authenticated/draft then anonymous/public.
Data catalogfb3af059 activates counts64c872ab; nativebindingsb82a5795 and
website/main73d15a1 remain unchanged. Actual production verifies all306
state/mode count bindings, all51state selectors, and six NJmodes on desktop/
phone without valid-data overrides. No new websitebuild or static payload.

Do not redo this accepted single-observation integration. Continue the
remaining all-state source/administrative-constraint and combined-source model
work. The other NJnative measure frames/source conflicts are not automatically
eligible new totals. Survey fits/weights, House endpoints and geographic joins
were not changed. Final audit and beautification remain pending.

## New Jersey source compilation: complete tables, further integration required

The21latest-declared county PDFs now have complete permitted numerical grids
and downloads:58pages,86grids,1,472records and15,766measure cells. Shared
PDF/compiler/query/control/replay code is published as research3901e61.
Immutable release443806852/tag `participation-nj-native-measures-20261113-01`
contains eight full-byte-verified authenticated/anonymous assets, including
the complete1,268,193-byte scientific ZIP and full JSON/CSV numerical exports.
Both fresh archive extractions pass23affected tests and reproduce all three
full numerical outputs with network/DNS/child commands blocked and probed.

The second reader verifies15,410encoded numerical cells. Sussex's348image
cells are explicitly reviewed transcription, not fabricated encoded text;
239localOCR numeric tokens agree and its municipal controls match.
Keep19cross-level source-control differences,140unqualified comparisons,
seven native negative entries, all actual clocks/schemas and Salem's
same-clock mail-count conflicts. Repeated Bergen county rows were
equality-checked, not summed. Morris parent/subdistrict units overlap.

**Further work is real integration, not another inventory.** The same-measure
Cape May refresh is integrated above; review the other NJsource measures and
remaining administrative/model bindings against the full facts. Do not silently
replace a differently defined measure or qualify an eligible-population rate.
Reporting remains incomplete/unofficial. Cape May's
House41,957choices+68overvotes+417undervotes
reconcile to42,442ballots; these are not observed staying-home counts.
Preserve all51jurisdiction dispositions and the genuine OK403STOP.
No current website/model data or study weights were changed by the
source-compilation release itself; the separate count refresh is described
above. The combined-source estimates, broader reusable native
binding/routine work and final audit/beautification remain open.

## Final phase requested: full audit, then beautification

After the remaining implementation work, perform a full project audit and then
a comprehensive beautification/usability round. This is queued work, **not a
replacement for the unfinished 2026 estimates and source integration**.

The audit follows completion of the current official-source refresh, estimate
update, map reconciliation, geographic gaps, historical completeness work and
broader reusable native-product integration. Do not close those tasks
artificially to start polishing sooner. Genuine source limitations remain
explicit holds, not fabricated coverage or observations.

Audit source/version/clock/measure/denominator/geography qualification across
all51jurisdictions and supported years; survey weights/populations and model
assumptions, accounting, uncertainty and historical validation; null/zero/hold
handling; numerical agreement between models, maps, tables and exports;
complete permitted downloads and privacy; caching/error recovery,
accessibility/performance and actual desktop/mobile production. Fix verified
defects rather than ending with an audit report.

The original-PDF-as-CSV source label is corrected in website082575f during the
coupled Vermont integration, alongside stale municipal rate-count disclosures.
Native deployment/production acceptance is recorded above; this is not the full
audit or beautification round. Existing county/locality navigation terminology
and intended drill-down routing still belong in that broader audit.

Then polish typography, spacing, hierarchy, map/chart scales and legends,
units/labels, tables and download-link organization, responsive layout,
keyboard/focus/contrast and loading/error states. Keep the presentation
understated and preserve numerical meaning, qualifications, disclosure,
old routes and complete downloads. Revalidate numerical integrity and required
tests after styling; verify the exact native artifact remains below1e9bytes
for both payload and tar and check actual no-override desktop/mobile production.

Tracked as `participation-final-audit-20261113` and
`participation-final-beautification-20261113`, with explicit prerequisites.
The existing single45-minute continuation reads this queue; no second schedule
is needed or installed.

## Current priority: reconcile 2026 counts and the combined-source model

The user explicitly prioritizes updating the 2026 estimates and correcting the
disputed House map. The recorded-count/behavioral-eligibility separation is
verified live in website source0a164b6 with all37tests, two full offline
numerical replays,550independent checks and actual production desktop/phone
verification of25,398mapvalues/100state selections, Texas+11.98, holds,
pointer/keyboard, source/scale faults, cache and downloads.
NativePages43336523492/sourceguard43336523474/artifact13998151323 has actual
997,189,386payload/999,782,400tar bytes, both below1e9; all436old download pins
and113original models remain. The broader continuation must combine official returns from the
supplied all-state website directory, weighted NORC, historical and current
exit/current-voter polling, Census/ACS local context, registration/history data
and mail/absentee/early-ballot dispositions. Do not return to historical
inventories or new model variants while these current-source checks are pending.

Use the sources for their actual roles: candidate returns constrain contest
totals; qualified native ballot measures constrain participation; NORC supplies
study-frame demographic/choice/participation associations; comparable voter-poll
joint tables supply diagnostic or validation evidence; Census/ACS supplies
resident/citizen context and compatible frames, not voter characteristics.
Registration stocks and returned mail ballots are not automatically eligible
population or accepted/tabulated votes. Preserve applications, issued, returned,
accepted, rejected, outstanding and counted ballots as separate measures.

Actually estimate switching, retention, entry/return and modeled nonparticipation
with explicit source populations, joint-information requirements, historical
holdouts, simple baselines, sensitivity and uncertainty. Current-voter-only polls
cannot identify people who stayed home. Unknown matches and registration
deletions do not establish nonvoting, death or migration. Do not spread state
estimates over counties or precincts; local models require compatible inputs,
geography and validation. Shared SSRS partner products are not independent studies.

**Actual source progress:** refreshed every one of the 51 directory dispositions,
with 18 successfully acquired native indexes and explicit access holds retained.
Fresh official Hawaii summary/precinct TSVs and Wyoming official summary/ballot
PDFs plus its three-workbook precinct archive are held locally. Wyoming's native
House summary has Gray99,906 / Kinney61,689 and its separate ballot summary has
191,713 ballots across23counties. The complete held HI/WY products are now
compiled and independently verified: all202HI summary/25,766precinct rows,
all52WY sheets/539,246cells,192printed controls and every required native
parent/mode check. HI's seven-ballot accounting difference remains explicit.
WY's1,031unassigned write-ins now enter Other/unassigned with party left blank;
overvotes/undervotes remain separate. Current candidate inventory is1,401.

Research source `25dcb6be51253a8a3140b55cf222627b03fee2d7` publishes the
new full viewer datasets. All nine profile/family reconstructions update only
HI/WY; every other48whole-state row and complete seed/assumption query is reused,
with33conditional/17held unchanged and no survey refit or weight change.
All37Python tests and465,552independent checks pass. Two final archive
extractions each pass37Python/18client tests and reproduce all82outputs plus
both full50state recorded-count exports;2,200independent exported-value checks
pass. The complete82,439,184-byte packet preserves the entire50,449,445-byte
predecessor and complete factual grids, not metadata-only downloads.

**The bounded HI/WY delivery is now verified live and persistent:** immutable release443764898/tag
`participation-house-official-refresh-20261113-01` is now public; all11full
assets are authenticated-draft and anonymous-public byte verified. Source
loading/full frontend contracts pass38tests; current typecheck/coherent Astro
build and strict local Pages sizing pass. Actual no-valid-data-override local
desktop/phone25398mapvalues/100state selections, native HI/WY totals, holds,
source/scale failures, keyboard/cache/download/no-overflow checks pass.
Research canonical37tests and32full published bodies pass; only5absent
previously published test/import dependencies were restored, with protected
HEADs/indexes/unrelated hashes unchanged.

Website source73d15a100a481df7f17e829648358b0c0812dc42 is accepted in
production; source guard43356596795 and nativePages43356596811 pass.
The actual downloaded artifact14007030928 has997,194,869payload and
999,792,640tar bytes, both below1e9; all436old download pins/113archived
models and the actual new compiled renderer/current receipts are verified.
Actual no-valid-data-override production desktop/phone25398mapvalues/100state
selections, fresh HI/WY counts, all profiles, pointer/Enter/Space, holds,
source/scale failure recovery, cache, complete links and no overflow pass.
Guarded10-file website sync preserves canonical HEAD/index and unrelated work.
Canonical38frontend tests pass through the exact underlying Node command,
leaving the user's older package manifest unchanged. The actual canonical
scientific CLI reproduces all82outputs offline; both canonical complete
JSON/CSV exports equal the immutable public assets.
Only207,360tar bytes remain: new large data belong in external pinned assets,
not the static Pages payload.

Do not repeat this accepted native extraction, model/release/build/browser
campaign or private fitting, and do not revert to the named-only predecessor.
The rest of the all-state source, poll/history/Census/registration/mail and
native-binding work remains open; this is not nationwide fresh native coverage.
Next follow the remaining supplied official declarations through the shared
stop-aware workflow, preserving all51dispositions and updating only genuinely
qualified changed cases. Held OKgeneral declares its Nov3results portal;
NJ's held index lists candidate filings and primary/special results, not yet
regular November returns. Candidate email lists are unnecessary and are not
source returns. Do not substitute these other stages for the general election.

**Texas map diagnosis:** the held counts already imply **+11.9761 Democratic
two-party-share points**, equivalent to **+23.9522 D-minus-R margin points**.
Texas is gray because of the behavioral comparison hold, not a Republican swing.
The new separate recorded-count view, selected-state figures and all50state table
make those numbers inspectable without overriding the behavioral hold.
Default map units are Democratic two-party-share points, with margin units still
available. Do not force signs or promote unopposed-candidate/coalition artifacts
into preference swings. The complete53,684,336-byte correction packet is public
in immutable443665464; all seven full assets verified. Source fits, weights and
the entire preceding scientific packet remain unchanged.

**NORC version check:** both the supplied project page and download declaration
returned native HTTP200 on November12 at23:16UTC. The latter explicitly says
data will change as they are weighted to final vote counts. Compare the declared
CSV/codebook version with held originals before any refit. The actual native
November13CSV and codebook downloads are now verified byte-identical to those
supplied originals; no respondent reprocessing or refit is warranted from these
unchanged inputs. Do not confuse a reachable page or unchanged file with a new
weight release. Determine whether
weights use current outcomes before claiming independent preconditioning
validation; data reweighted to returns cannot independently validate those same
returns. Reuse accepted fits when sufficient inputs are unchanged.
The supplied SSRS methods URL returned native307, not403. Do not invent access
holds from an empty web-renderer result. Existing genuine access stops remain.

The updated continuation includes the exact supplied NORC/SSRS links and these
requirements. Current request tasks631/632/633 remain open for the broader
native-count/exit-poll/model reconciliation; the narrower live interface delivery
is complete. Neither its completion nor the schedule change completes the project.

## Historical source delivery verified; completeness qualification remains

Bulk collection now supplies selected sources and compiled queries in
**all 51 jurisdictions in every requested year: 2016 / 2018 / 2020 / 2022 /
2024**, including DC.
This is not complete precinct coverage. The complete 255-decision ledger and
[historical usage guide](docs/HISTORICAL_PRECINCTS.md) distinguish source presence,
compiled queries, native ballot fields and existing presidential geometry.

Acquired/compiled: 4,060,918 MEDSL2016 federal rows; 499 OpenElections CSVs /
13,003,540 rows; 23 official AL/KS/PA products / 1,161,107 native cells-or-rows
with all Kansas supplemental grids; official NC2018 / 183,723 rows;
independent MGGG MD2018 two distinct 1,809-row variants, VA2018 2,439 compiled
attributes and VA2020 152,025 native candidate/reporting-unit rows.
Reused all 51 held MEDSL2022/2024 jurisdiction files and earlier NYT layers.
No accepted model fit, source-acquisition campaign or website build repeated;
the fresh archived-code verification replays only the listed outputs.
All46 archived tests pass with network/DNS/child commands blocked; all final
packet/member checksums and six nested packets pass. A fresh archived-code replay
matches every coverage/NC2018/MD2018/VA2018/VA2020 output byte-for-byte.
Earlier full native-field checks and precisely scoped offline proofs are retained.

No state-year remains without a selected source/query in this collection.
**Within-state completeness, voting-mode coverage and geographic qualification
remain open.** Both requested
Maryland historical index routes and Virginia's declared bulk directory returned
native HTTP403 and are stopped; no cached-web numbers or alternate-client
workaround. The MGGG complements are independently produced datasets, not blocked
originals recovered through another route. Preserve MD election-day-only versus
publisher-allocated non-election-day variants and ODbL/DBCL notices. ME towns,
WI wards, 13 NJ2020 county files and Kansas unmerged sheets require explicit
scope qualification, not statewide-complete labels.

The [874,127,644-byte complete download](https://github.com/hanshanley/margin_of_error/releases/download/participation-historical-precincts-20261112-01/complete-analysis.zip)
is published in immutable release443532631; all eight full assets were verified
authenticated before publication and anonymously afterward. The maintained
source is650151b; full scientific/publication records are under
`data/participation-access/20261112-historical-precincts-01/`.
Existing whole
2022/2024 native-archive rights/version linkage remains separate from use of
factual numerical queries; missing repository LICENSE is not a blanket ban on
election facts. Next qualify complete county/contest/mode inventories against
native parent totals and resolve genuine within-state gaps before new historical
precinct panels. New election-year geometry and turnout denominators remain open.

Two real intake defects were fixed: concurrent identical-object cache writes
now publish atomically; a denied Markdown table row no longer incorrectly blocks
every other source in that table. The latter allowed acquisition of NC2018.
Genuine access stops remain enforced.

## Reusable routine verified; native-product scope remains open

The [maintained routine command](docs/PARTICIPATION_BATCH.md), reviewed discovery,
shared-adapter reuse, original/content-hash cache, constrained count compiler,
complete-query packaging and resumable atomic publisher are now published at
`2082405294cccfeec3bb5325973afd33b70fbbc7`. No per-state importer wrapper.
All 60 affected tests pass, including the publisher's interruption, concurrent
catalog and immutable-byte tests. Two fresh offline extractions each pass the
14 archived workflow tests and reproduce all 56 complete runtime/query outputs.

The real demonstration checks all **4,963 already-connected AR/AZ/WY rows /
113 county parents / 83 unknown counts / 22 observed zeros**, preserving all
native observation fields, views, 54 runtime files and all 51 jurisdiction
shards exactly. Its publisher result is unchanged at catalog351130a.
An actual second CLI invocation has zero requests, parses, compilations and
publication attempts; every work-directory byte and modification time remains
unchanged with network, DNS and child commands blocked and probed.

Immutable release **443580352**, tag `participation-routine-batch-20261112-01`,
provides the complete **15,280,995-byte** packet, all selected observations and
source/jurisdiction queries. All six assets were full-byte verified authenticated
while draft and anonymously after publication. Records:
`data/participation-access/20261112-routine-batch-01/`.

This is three previously reviewed canonical reporting snapshots with all 51
baseline jurisdictions retained, **not newly acquired nationwide native
products**. Direct adapter/discovery changes have fixture tests, not newly
qualified all-state native rollout. Newly compiled native-binding products and
broader within-state/office/mode completeness remain open. Changed inventory,
geography, measure or mode needs separate review. No new turnout rate, precinct
boundary, model, data activation or website build.

Next continue the historical completeness work above and reviewed native-product
integration through this shared command. Do not rerun accepted source acquisition,
model fitting, publication or website campaigns merely to demonstrate activity.

## House-result comparison correction verified live

The misleading Massachusetts **-22.91-point** preference-swing presentation
is removed. The unchanged raw source calculation compares 2024 D/R counts
2,386,143 / 304,460 with held 2026 counts 1,722,855 / 507,904. However, the
House Clerk's 2024 page 35 lists named Republican candidates in only **2/9**
districts; the held 2026 source has them in **5/9**. This is not a like-for-like
statewide preference shift. The two common D/R source district IDs yield
**+5.65 points Democratic**, but that subset is not a statewide estimate and
district-ID matching alone does not establish unchanged geographic boundaries.

All **435 districts / 1,400 current candidate rows / 50 states** are audited.
Sixteen candidate-coverage/count/stage policy holds plus Maine's independent
ranked-choice-round hold leave **33 conditional comparisons / 17 held states**
across all three families and three association profiles. Only affected
conditional scenarios were recalculated; source fits, native counts and other
states' numerical cases are unchanged. Held source-only scenarios remain in
the complete download, not substituted as election explanations. The current
maps, state details, saved tables and 450-row CSV all use the corrected masks;
old targets are explicitly superseded.

Science **443411454**, tag `participation-house-comparability-20261112-01`:
complete **50,449,445 bytes / 133 members**, all nineteen assets verified;
465,552 independent checks, 166,188 actual reader/scale checks, six source and
34 frontend tests. Two full 79-output blocked-network replays are reused after
all 122 processing members remain byte-identical through final viewer-only
changes; the final archive was **not** resimulated wholesale. Final archived
tests/readers were rerun. No source fits or native totals were altered.

Website `3cee7a1` / native Pages `43290808730` / artifact `13977511623`:
actual **996,886,705 payload / 999,475,200 tar bytes**, both below 1e9.
All 436 old download pins and 113 archived models survive. Actual desktop/phone
production passes 23,562 exact map values, 100 state selections, Massachusetts
pointer/keyboard selection, source/scale fault recovery, current CSV links,
single-download cache and no-overflow checks. Fill-only hit testing prevents
adjacent border strokes stealing clicks; demographic scales include reported
totals even where the selected source group is withheld. Four production
images were reviewed. Records: `data/participation-access/20261112-house-comparability-01/`.

The held states and geographic gaps are still unresolved source limitations,
not zero effects or a completed nationwide project. Do not restart accepted
fits, model variants, acquisitions or deployment campaigns merely for activity.

## Current geographic integration

Further model variants are paused while geographic omissions are addressed.
Context shapes in all 51 jurisdictions are **not** complete participation data.
Candidate votes, processing/return activity and modeled state effects must not
be substituted for missing ballot observations or precinct boundaries.

**4,963 already-held reporting rows are now connected to 113 county selectors:**
Arkansas 2,768 / 75 counties; Arizona 1,763 / 15; Wyoming 432 / 23.
The rows existed in native tables but were missing from county-navigation frames
and had incompatible parent/selector metadata. All **83 unknown counts** and
**22 actual zeros** remain distinct. No counts, rates or precinct polygons were
invented; all old records, other 48 state shards, early/mail modes and native
tables/bindings are unchanged. This improves access, not source acquisition.

Science **443300298**, tag `participation-held-reporting-navigation-20261112-01`:
complete **38,063,832 bytes / 160 members**, all eleven assets verified;
85,128 reader checks and two fresh 57-output blocked-network replays pass.
Actual desktop/phone production verifies 244 county and 276 unit selections,
24 contexts and six real county-map clicks, without data overrides.
Website `109754a` / Pages `43271725430` / artifact `13967849374` passes actual
**996,866,407 payload / 999,454,720 tar bytes**, with all 436 old download pins.
Catalog `351130a` activates only the compatible count entry; native bindings
remain unchanged. Five live scripts, Wisconsin's 32 ward rows and 113 old model
objects are preserved. **Preservation is not validation of the House inputs.**
Records: `data/participation-access/20261112-reporting-navigation-01/`.

Harris County, Texas is now connected using its already-held preliminary
reconciliation, without repeating acquisition/OCR: **1,392,280 counted ballots**,
not the separate **1,393,495 roster voters**. All 13 factual rows and the native
**-4,085 C-F-I discrepancy** remain. The November 4, 2026 source has no report
time/timezone; 2,761,770 registrations have unqualified status/cutoff, so no new
rate is supplied. No precinct polygons or demographic allocations are invented.
Texas full-election county coverage in these views is now **1/254**. Best
available prioritizes this native snapshot; both separate early/mail modes keep
all 254 counties each, and every old Texas record/other state's data is unchanged.

Actual desktop/phone production passes eight Harris county pointer selections,
four full-election contexts, both early/mail views, source/download/disagreement
details and 253 missing-not-zero counties. Wisconsin's 32 ward rows, zero and
noncontiguous labels and all 113 original model objects survive. Website source
`94db6c0` is unchanged, with zero builds. Catalog `8808a7c` activates matching
counts/bindings in one commit after 86 full immutable files are verified.
Science **443243371**, tag `participation-harris-county-counts-20261112-01`:
complete **68,729,952-byte / 192-member** download, all ten full assets verified,
457 frontend checks and two fresh 87-output blocked-network offline replays.
Records: `data/participation-access/20261112-harris-tx-01/`.

Jefferson County, Wisconsin is now connected to the existing county map and
county reporting-row selector: **38,414 native Ballots Cast / 52,428 Registered
Voters**, all **32 literal ward-group rows**, including one observed 0/0 row.
The source clock is **11-06-2026 01:13 pm**, timezone undeclared. Official header,
unofficial-until-canvass and single-machine disclaimers remain together.
County registration fractions are conditional same-report snapshots; unit rates
and precinct polygons remain withheld. Wisconsin coverage is now **2/72 counties**,
not statewide completion. The previous Rock record and all other states survive.

Actual production verifies eight county pointer selections and 128 reporting-row
selections across desktop/phone, full native fields, complete-download links,
all 113 old model objects and unchanged website source `94db6c0`. Its original data catalog
`2176b9a` activated counts and bindings together, with 86 full immutable files
verified and no website build. Browser QA caught missing selector aliases;
the corrected third version retains the first two immutable publications.
Science **443214044**, tag `participation-wisconsin-jefferson-counts-20261112-03`:
65,478,892 bytes / 196 members, all ten full assets anonymously verified;
684 frontend checks and two fresh 90-output offline replays pass.

Partial native county observations remain IA **1/99**, KY **1/120**, MI **2/83**,
MO **1/115**, NV **4/17**, PA **43/67**, TX **1/254**, UT **23/29**, WI **2/72**.
This list does not imply other states have universal precinct or historical
coverage. NJ's 21/21 selected observations are not certified full-election totals.
New Brown/Milwaukee/Dane source URLs returned 403 and remain stopped, not
recovered from cached search results. Pursue other distinct permitted primary
products and already-held qualified observations; do not restart completed fits
or source campaigns. The broader geographic task and sole 45-minute continuation
remain open. Full records: `data/participation-access/20261112-jefferson-wi-01/`.

A fresh Utah declared index adds no qualified missing-county observation:
regenerated report UUIDs, as-of timestamps and backend zeros do not close its
six gaps. Existing denied Cache workbook products stay stopped. Butler Ohio's
rendered external control is not a new county observation because the original
PartyTurnout report returned HTTP403. Reuse other genuinely qualified held
observations or distinct permitted primary products; do not loop on these holds.

## Completed joint administrative-participation / House-choice source test

The previously missing **four-axis dependence** is now actually fitted and
evaluated, not another run of the separate-pair experiment. Thirty new
conditional House heads reuse 60 accepted paired administrative/House heads.
Each held-out forecast enumerates all nine hypothetical administrative pairs;
actual future test histories never enter forecast features. Independent pairs,
raw conditional joint and fixed-pair-margin projection are compared on the
same five folds, two predictor levels and three native weight frames.
Both original per-case pair margins remain fixed in the projected comparison.

The results are mixed, not a blanket nonparticipation fix. Primary history-only
full-joint log loss improves **2.371022 to 2.280635** and Brier
**0.676764 to 0.666091**. Prior-nonvoter future-15 log loss improves
1.551515 to 1.483908; its known-P/N binary diagnostic improves .490998 to
.460688. However the prior-major-voter known-history drop-off diagnostic
**worsens** .069624 to .070773, in 120/126 fold compositions. Its full-15
log loss also worsens, while Brier improves. Added age/education/survey-state
predictors still do not beat simpler history. These are source holdouts,
not independent population or 2026 validation.

Primary positive-post24-weight evaluations contain 4,015 cases overall,
2,760 prior positive-history/major-House cases and 403 prior explicit
administrative nonvoters. All 6,175 raw panel cases remain retained; zero/
missing-weight cases are not silently given weights. The prior-nonvoter
coarse reference qualifies with 230 positive / 128 explicit nonvote / 45
unknown future histories. Source-weighted positive share is 71.144209%.
Projected history predicts 72.336692%, versus original 70.843548%:
aggregate calibration worsens despite better proper scores. The six-cell
prior-major reference is held **whole** under the frozen 30-per-cell rule.
No native rare, fine or state table is published.

Immutable science **443141393**, tag
`participation-house-four-axis-20261112-01`: **63,962,523 bytes / 29 members**,
including the entire accepted 63,651,646-byte predecessor, all 540 fold-cohort
score queries, 216 pooled scores, 60 predictive queries, 54 coarse estimates,
270 predictive-simulation rows (600,000 synthetic draws), 18,144 fold-stress
rows, exact code/tests and complete permitted inputs. All 21 full assets
anonymously verified. Nine focused tests / 3,650 independent cache, isolation,
math.fsum and dual-certificate checks pass; two fresh blocked-network stdlib
replays match all nine outputs. Extracted stdlib tests pass six cases, with
only three optional numerical tests skipped. No old fits, baseline simulations,
acquisitions, website builds or successful campaigns repeated.

Conditioning on 2022 categories is retrospective: availability of the later
matched administrative record before 2024 is not established. Source weights,
retained-2020-adult recruitment, conditional House-code transport, unknowns
and conflicting reports remain. Administrative nonvote is **not** 2026 NORC
voting likelihood. This research-only download does not change the live
map/default, identify first-ever voting, repair the 49 state-population
benchmark gaps or allocate state results locally. Do not rerun this completed
experiment; pursue remaining transfer/participation evidence from held inputs.
See `data/house-four-axis/20261112-01/`. Sole 45-minute continuation stays open.

## Completed fixed-marginal calibration and live association comparisons

The dependence experiment below is complete, including its proposed next step.
**Do not restart those fits, calibration or simulations.** The new nested test
reuses 60 accepted outer marginal heads unchanged and fits 180 genuinely new
inner heads. Every inner training/calibration set excludes its outer holdout;
overlapping outer-OOF predictions are not used to tune dependence.
The full 6x5 House-response margins stay fixed for every case. Only the D-D/R-R
kernel is biased; Other, nonvote and unknown remain distinct.

Primary history-only held-out log loss improves **1.313660 to 1.263987**;
Brier improves **0.483039 to 0.477228**. The tested demographic/geographic
version improves 1.348023 to 1.300594 and 0.492568 to 0.485929, but still does
not beat the simpler calibrated-history version. The declared historical
source gate passes; the five history selections are 8, 4, 8, 8, 8.
This is retained-panel response evidence, not population or 2026 validation.

Six complete current runs now apply attenuated/stronger association stresses
to all three accepted families, preserving state and demographic-group
year-specific source margins and partition coherence. Source-only feasibility
backoff precedes current-return comparisons. **Neither profile improved
48-state before-conditioning margin MAE for any family.** Ridge errors are
6.127 original, 6.276 attenuated and 6.179 stronger points. Original defaults,
48 comparisons, AK/ME holds and direct recalled-2022 scenarios stay unchanged.
These are postaggregation stresses, not validated per-case parameter transfer
or measured staying home/first-ever voting.

Immutable science **443019940**, tag
`participation-house-fixed-copula-20261112-01`, contains the complete
**63,651,646-byte / 124-member** packet: both whole accepted predecessors,
270 curves / 30 decisions / 60 outer rows, all source scores/stresses,
six full state/group/assumption/seed runs, 450 comparisons, transformed priors,
feasibility decisions, code/tests and independent proofs. All 22 full assets
are anonymously verified. Fifteen scientific tests, 4,797 independent nested
checks and 462,020 current-profile accounting/margin checks pass.
Two fresh blocked-network/command standard-library replays match all 60
outputs from 12 independently checked published projection inputs.
No accepted fits or baseline simulations were repeated. The original failed
public replay attempt is retained; the repair only removes an unintended
NumPy dependency from the public replay, not from projection recomputation.

Source implementation `dd28869d0985080f6ec2b31f90d6682f47033e90`;
immutable viewer pins remain `3c99ff2712e266f16860551ab65957c647956753`.
The existing single-map integration is **verified live**, website
`94db6c0c098842b01cf0a33a090bf62c30cf818c`, Pages **43233632514**,
artifact **13951483145**. Actual payload **996,851,521** and tar
**999,444,480** bytes both pass the strict decimal-billion limit.
All 69 unqueried production assets and 436 old complete download pins match.
Production checks cover 90,576 new profile values, 45,288 original family
values, 3,060 baseline values, all 50 summaries, 102 pointer selections,
48 responsive/tab cases, no-JS/fault/retry/cache/late-response behavior.
Phone/desktop production screenshots were inspected; borders and selections
work. The broader project, independent
state-population benchmark gaps and sole 45-minute continuation remain open.
See `data/house-fixed-copula/20261112-01/`.

## Completed held-out dependence and identical-margin flow test

The new test actually fits and evaluates five structural hypotheses, not more
seeds: pooled 2020-president-stratum pairs; independent versus paired ridge,
with and without 2020 age/education/survey-state predictors. Five common
prior-only folds and three native weight frames produce 75 held-out query rows.
Separate full administrative 3x3 and House-response 6x5 pairs retain unknowns
and contradictions. No 2022/2024 outcomes enter predictors; no 2026 returns
train or select a model. Primary weights remain 2024 postwave; earlier 2022
weights are explicitly nonrecommended-frame sensitivity tests.

**Equal margins still conceal wrong flows.** In the already published selected
CES cohort, margin-matched independent-demographic predicts 11.294996% switching,
paired-demographic 4.620939%, versus 4.599023% reported under the conditional
code bridge. The simpler paired-history model predicts 4.549400%. Pairing also
improves held-out proper scores versus independence at the same feature level.
Adding demographic/geographic predictors worsens overall proper scores versus
the simpler paired-history model. Do not select the richer model merely because
its aggregate switch rate is closer. These are source-cohort results, not
validated 2026 transitions or a replication of the richer 2026 predictor set.

Immutable science **442867090** has all 19 full assets verified, including the
163,404-byte / 29-member ZIP, entire 35,562-byte predecessor, both policies,
all permitted sufficient inputs/code/tests, seven full outputs, 100 scores,
40 synthetic cells / 10 matching stages, 15 decisions and 5,040 fold-composition
stress rows. The 126 compositions represent 3,125 ordered draws, NOT CIs.
Some compositions reverse the full-House score advantage; those remain in
the complete results, not hidden behind the favorable pooled comparison.
Thirteen tests / 27,479 independent source, cached-prediction, math.fsum and
IPF checks / two fresh blocked-network standard-library replays pass.

All 180 component fits were completed once. A score-only weighted-reduction
correction retained all 72 early successful probability caches unchanged;
108 remaining fits completed. The original source/design/failed attempt and
AST-bound cache-adoption proof remain. Native persons, per-case predictions,
coefficients and fine cells stay private. No old acquisition, accepted model
refit, baseline simulation or website build repeated.

The live map/models/48 comparisons/AK-ME holds and actual prediction errors are
unchanged in this earlier experiment. Its proposed **fixed-marginal persistence
copula** is now completed in the newer section above. Do not substitute the
pooled historical odds ratio for a validated 2026 parameter, demand universal
administrative gold before conditional simulation, or repeat this completed
experiment/source-inventory queue. The broader project and sole 45-minute
continuation remain open. See `data/house-paired-oof/20261112-01/`.

## Completed historical House source-concordance increment

New same-office 2022-to-2024 House joints now use the held 6,175-case CES
retained panel, keeping reported choices and administrative P/N/U as separate
axes, every raw case, three weight frames and all current-record-state scopes.
Conditional shared-item choice-code transport is explicit; missing parties/
histories and contradictions are not repaired. Primary weight `commonpostweight_24`
does not undo 2020-adult recruitment, retention or omitted newly eligible adults.

The prespecified safe pooled CES table has 2,368 selected both-positive-history/
both-major-choice cases: 4.5990% weighted switching, with only 33 D-to-R and 37 R-to-D
respondents. AP2024's differently selected pooled poll-close source frame has
79,516 cases / 3.3725%. Their -1.2266 pp difference is **not** recall bias, population
truth, a 2026 model correction or independent validation of staying home/entry.
No source/weight/frame matching or native candidate-label qualification was
invented. No source acquired, old campaign/refit/simulation/build repeated.

Immutable science 442761753 contains complete permitted sufficient inputs,
all 319 public query decisions / two available tables / 317 whole-table holds,
eight coarse cells, five full outputs and exact code/tests/coding records.
The 35,562-byte / 19-member ZIP and all 15 assets are full-byte publicly verified;
14 tests / 14,138 independent SQL/exact-fraction checks / two fresh blocked-network
offline reproductions pass. Native cases/private fine cells remain local.
See `data/house-panel-validation/20261112-01/` and `docs/DATA.md`.

The live three-family map, 48 state comparisons, AK/ME holds and prediction errors
are unchanged. This bounded source-concordance calculation does **not** close
the 49 independent state-population benchmark gaps or finish the project.
Next House modeling evidence must test transition assumptions out of sample
under stated coding/retention/weight sensitivities, rather than retune against
current partisan returns or treat held fine cells as public state truth.
Preserve the sole 45-minute continuation (#120) and all immutable predecessors.

## Completed direct-priority increment: House families and usable comparison maps

The project is **not all fixed**. Three genuinely different families have now
been fitted/evaluated: accepted multinomial ridge, histogram boosting and extra
trees. Repeated seeds are not different model types. Ridge remains preferred
under the source-only rule frozen before the two new fits; boosting's lower
current-return error cannot override its worse historical transfer.
Margin MAEs across the same48 states are 6.126998 / 5.743115 / 6.063574pp.
Share-change MAEs are half. Exact endpoint reconciliation is not independent
behavioral validation; these errors and family disagreement remain visible.

Complete science includes all150 state/family decisions,300 mechanism spreads,
nine source validations and all three families' full demographic/assumption/
seed/flow queries, with the entire accepted predecessor and code. Eight tests,
two fresh offline31-output reproductions and independent checks pass. No private
respondents/fine cells/prediction caches exported; no successful fits or baseline
simulations repeated.

**Verified live:** website c2d1c19/Pages43184405254/artifact13927688816.
The existing single map now has three model families, both change units,
shared family colour bounds and selected-state/group comparative details.
Actual phone/desktop45,288 family/unit/group values,3,060 baseline values,
102 real pointer selections/all50 summaries/six dimensions22 groups, noJS/
failure/checksum/retry/late-office isolation,1,020 legacy values/126 summaries
and48 layouts pass. All69 exact unqueried assets and436 previous download
pins remain. Actual996829655payload/999424000tar bytes both fit the strict
cap; four actual captures were inspected. Full science442665630/all13assets
and complete code/results/production records are published. Do not repeat
these fits, simulations, packages, builds or browser campaigns for activity.
Historical transfer now participates in selection and is not an independent
post-selection test.

Genuine broader limits remain: AK nonpartisan/ME RCV holds, substantial
before-conditioning error, no identified first-ever/eligibility/death/migration
flows, no independent individual-transition validation, and no allocation of
state models onto unsupported counties/precincts. The next modeling evidence
priority is stronger outcome-independent, same-office participation/choice
validation, not claiming another seed or exact endpoint fit solves these
limitations. New models require source-only validation and retained negative
results. Preserve sole45-minute120 and the broader evidence project.

## Previously completed increment: Alaska Senate native accounting

The held civicAPI response contains two different native parents: **214,246**
top-level candidate selections and **213,733** in its nested State region.
Thirty Borough units plus explicit Overseas match all four top candidates;
40 House Districts plus Overseas match the nested region instead. Both remain.
Their D-R margin difference is approximately **0.036966 points**, not an
explanation of the larger House model shifts.

All 234 candidate controls retain every original field. Four AK controls now
have a separate noncounty internal-accounting check alongside 229 unchanged
controls. This is **233 internally reconciled controls**, not county coverage,
independent validation, matched timing, final RCV or turnout. The source remains
partial (73.9%, native round1, Nov8 global clock, null registration), and all
four nested-parent disagreements stay explicit. Maine's 882 write-in gap,
all 215 old cross-source differences and the one additional difference remain.
The six formerly missing FIPS joins were already done and were not repeated.

Science **442603249** publishes every sufficient input, original AK JSON, whole
accepted identifier packet/all34,492rows, all14,742 old crosschecks, source/tests
and seven complete outputs. Five tests/4,253 independent SQL/raw checks and two
fresh offline reproductions pass all bytes; all14assets anonymously verified.
The rejected first parent assumption is preserved in the experiment history,
not repaired into acceptance. See `data/ak-senate-native-controls/20261112-01/`.
No new acquisition, old reduction, refit, changed live count or website build.
The accepted48-state House model, Alaska/Maine House holds and website7088482
remain unchanged. Do not repeat this completed scope experiment. Broader
source disagreements and the sole45-minute continuation remain open.

## Completed: 1996 participation history

The three new native Census tables are now fully computed, reproduced,
published and **verified live**, not merely inventoried. All 1,923 rows/19,539 cells,
4,576 metric decisions, native suppression/rounded zeros and all complete
same-year/same-type/cross-election-type queries remain in immutable science
442536397. Eight tests/76,557 independent checks and two fresh blocked-network
reproductions pass every output byte; no prior acquisition/reduction or NORC fit
was repeated.

Website 7088482/Pages 43164165115 exposes 520 adult and 103 citizen voting points
through the existing closed history view, with 52 geographies/29 groups and
election-type selection. Adult/citizen denominators, explicit voting
nonresponse and unsupported citizen cells stay separate; no early point is
spliced into the later citizen/MOE chart. Desktop/phone 3,016 new combinations
and no-JS/failure/corruption/late-response cases pass. Both old 1998/2002 complete
production suites, 3,060 House-map values/102 pointer selections, PA scope captions,
legacy office maps and 48 layouts pass. All 436 old download pins remain intact.
Actual artifact 13919427673 is 996,810,595 payload/999,403,520 tar bytes, both <1e9.

The existing 48-state House model remains numerically unchanged. Alaska's
nonpartisan comparison and Maine's unresolved count-stage comparison remain
held, not silently zero-filled. On November 12 the three exact official Maine
index/2024/CD2-announcement routes returned 403; they remain stopped with unknown
body byte counts/hashes, without alternate-client/cache/mirror retries.
See `data/participation-cps-1996-state-points/20261112-01/` and the source ledger.
Do not repeat this completed scientific reader, publication or UI campaign.
The broader evidence project and the sole 45-minute continuation remain open.

## What is already held

| Input | Actual state |
|---|---|
| MEDSL 2022 national originals | All 51 jurisdiction ZIPs acquired and checked; 12,310,863 native rows. Precinct gaps and reconciliation holds remain, not blanket nationwide completeness. |
| MEDSL 2024 national originals | All 51 ZIPs and three aggregate CSVs acquired and checked; 18,383,653 native rows. Same source/geography caveats apply. |
| NYT 2024 precinct layer | Existing saved presidential results/geometry for 49 states plus D.C.; Alaska and within-state omissions explicit. Not a demographic voter file. |
| NYT 2020 precinct layer | Existing original layer for 46 states plus D.C.; not a cross-year boundary panel. |
| Historical county returns | Large existing candidate compilation plus official controls and reviewed historical House subset. Discrepancies remain explicit. |
| AP/NORC survey files | Supplied 2018/2020/2022/2024 archives, codebooks and questionnaires privately inventoried and qualified. Duplicate 2022 copies are one sample. |
| Civic 2026 survey | Actual supplied 113,020-row, 50-state file and codebooks held and privately checked. No D.C.; core model/intention/recall definitions identified. |
| Combined county JSON | Pinned complete 3,143-entry snapshot held: 3,111 `h26` records, 3,083 paired `h24/h26`, 2,443 `s26` records. Alaska/Connecticut records require explicit exclusions or repair. |
| Governor comparison CSV | Complete Karl Rohe source held: 2,014 records; native state/geography/count review still required before joining. |
| Pushbuild 2026 national snapshot | Complete 40-state CSV snapshot acquired: 127,870 source rows; all 42 Git blobs and ZIP integrity checked. Native results and candidate-list placeholders are distinguished. |
| Both exact Senate feeds | All 35 civicAPI and all 35 CNN files acquired successfully, plus the full Transparency Cascade CSV. Initial candidate-count checks below are computed, not merely planned. |
| Civic numerical estimates | Computed for all 50 states plus a separately labeled pooled-source scope: 1,954 participation rows, 97,700 complete joint cells, 3,908 signed decompositions, and 30,782 separate likelihood cells. Independent native verification passed 246,204 checks. These remain private exploratory/source-weighted estimates, not administratively validated turnout. |
| New descriptive House comparison | Complete 3,143-row query saved; 3,083 positive-vote pairs, 2,776 comparisons after known-source screens. Native exact Pushbuild House subset: 8,509 candidate rows in 35 states; 702 candidate county sums match their source state control. Rounded-share comparisons and exact candidate counts remain separate. |
| Exact historical/current House join | Computed from actual county-district-candidate inputs: 3,152 county records, 2,639 positive-count pairs, 2,228 passing known-source screens in 38 states, and 5,192 county-district records. Independent native verification passed 124,804 checks. The complete 1,466,353-byte, 18-member ZIP and all seven supplements are published immutably; nine tests and two network-blocked, byte-identical reproductions passed. |
| Existing current counts | National preliminary state turnout estimates, a 49-state exact county House snapshot, and selected primary state/local participation observations already exist. Reuse them. |
| Existing live maps/safeguards | Reported state-outline/map fixes and unsupported-population-estimate safeguards are already live. Do not reopen completed map work as a substitute for research. |
| Wyoming official statistics, 1978-2026 | New distinct August 2026 primary/general table acquired and qualified: 50 native rows, 50 selected-control comparisons and 48 same-type changes, with a complete immutable 13-member package and all five full assets. Seven tests, 1,220 independent checks and two byte-identical offline reproductions passed. Day-before registration excludes Election Day registrants; 2026 general cells remain blank and the 2024 primary percentage disagreement remains. No election-time R, demographic estimates or new website view inferred. |
| Held EAC historical state controls | Complete immutable release `438401507`: 561 state/year rows, all 15 native/held observations, nine qualified source-defined participation references, six separate Alaska AP/register scenarios, all 602 survey decisions and ten adjacent snapshot comparisons. Eleven exact original registration joins, ten tests, 11,326 independent checks and two byte-identical blocked-network reproductions pass. All nine full assets verified anonymously; the complete 192,220,123-byte ZIP includes every sufficient original/input/query/code/test. All proxy, scope and missingness holds remain. |

Originals, qualified aggregate queries, source receipts and exact pinned commits
are recorded by source family in `SOURCES.md`. Source possession does not mean
every comparison or redistribution is approved.

## Execution queue

**CURRENT USER PRIORITY: NORC-informed demographic House explanation.**
The PA native-control scope successor is scientifically complete, release
**442474232**, source **35f6344abf50b4723170bf86221999ea37f726b9**.
It gives **48 recorded-endpoint reconstructions/two source scenarios** without
new counts or NORC refitting. All 17 PA districts/34 reported native candidates
were already present; 18 blank UNION county-validation rows were incorrectly
treated as absent native controls. Those exceptions and known omitted
county-source write-ins remain separate, not normalized, pooled or zero-filled.
Only PA recalculated; all 49 other numerical rows/full simulations reused.
Five new behavior tests, 1,427 independent SQL/native checks, 52,258 numerical
checks and two fresh blocked-network/command PA-only reproductions pass.
All 18 full assets anonymously verified; complete24,711,519-byte/34-member ZIP
includes the entire predecessor, complete accepted native export/audit,
all queries/results/code/tests. 48-state MAE6.12699827 is a changed comparison
set, not source-fit improvement. Native clocks and Nov7 counts are unchanged.

**Delivered and verified live: website8f1f4e6**, Pages43152046888, actual
artifact13914043283. Native996798434payload/999393280tar bytes pass both strict1e9
caps;68 exact unqueried assets/436 unchanged full-download pins pass.
Production3060values/102actualclicks/all50summaries/6dimensions22options/noJS/faults
and both PA native-scope captions pass. Preserved Senate/governor1020values/
126summaries and48responsive/tab layouts pass; all eight production images
inspected. Reader25tests/Astro0errors0warnings/build4tests pass. Records/media
under data/pa-house-native-controls/20261112-01. Do not repeat this accepted
science/deployment merely for activity. Two House source holds and the broader
evidence project remain open; sole45minute120 stays active.

**Previous 47-comparison increment, preserved unchanged:**
The official House endpoint successor is scientifically complete, release
**442419209**, source **7d691c95593714ef4e3b251b0d16c63f72a9f6e9**.
It gives **47 recorded-endpoint reconstructions/three source scenarios**,
corrects 21 previously anchored 2024 baselines and adds 12 state comparisons
without refitting NORC or changing the frozen November 7 current controls.
Only 33 changed-state cases are recalculated; 17 states' numerics and full
simulation inventories are reused. All 17 full assets are anonymously verified;
the complete 21,876,268-byte/32-member ZIP includes the official 608,100-byte
House Clerk PDF, all native facts/exclusions, all 50 decisions, entire accepted
predecessor, source/tests and every query. Sixteen tests, 8,082 independent native
checks, 52,216 independent numerical checks and two fresh offline reproductions
pass. The 47-state preconditioning margin MAE is 6.21027852 points; it remains
model error, not another behavioral component.

**Successor delivered and verified live: website 9bf7f3c**, Pages43141953120,
actual artifact13910840679. Native996797587payload/999393280tar bytes pass both
strict1e9 caps;68 exact unqueried production assets/436 unchanged full-download
pins pass. Production3060map/group values/102actualpointer clicks/all50summaries/
sixdimensions22options/noJS/fault/checksum/retry/latest-office isolation pass.
Preserved Senate/governor1020values/126summaries and48responsive/tab layouts pass.
All six production images inspected; full records/media are in
data/house-clerk-norc-endpoints/20261112-01. Reader25tests/Astro/build4tests pass.
Do not refit, reacquire, reproduce, rebuild or re-audit this accepted increment
merely for activity. The three concrete evidence holds below remain open.

**Original accepted increment, preserved rather than recomputed:**
The actual learned model and complete science are now published, not replaced by
another bounds/arithmetic-only product. Science **442345226** contains 50 states,
35 recorded-endpoint reconstructions/15 source scenarios, 1,600 demographic
decisions, 360 assumption cases and every flow/seed query. Nine tests, 51,712
independent checks and two fresh offline exact reproductions pass all eight
outputs. All 16 full assets anonymously verified. See
[full model methods](docs/NORC_HOUSE_TRANSITIONS.md).

The source model is trained without current partisan return targets; reconstruction
uses the recorded endpoints separately. Respondent prediction improves with
demographics, historical transfer improves only modestly, the bridge Brier score
slightly worsens and before-conditioning 35-state margin MAE is 5.99 points.
Do not hide those errors, assign them to another mechanism or describe endpoint
matching as validation. Private respondents/fine cells stay local.

**Original verified deployment: website aef5122**, Pages43130276092/artifact13904749933.
One map has all eight House views, six demographic dimensions/22 options,
retained-choice flows, separate model errors and stronger selected outlines.
Actual payload996845969/tar999434240 are both below strict1e9;68 exact unqueried
assets and436 old complete-download pins pass. Production3060new map/group
values/102actualpointer clicks/all50summaries/noJS/fault/retry/latest-office
isolation and48layouts pass; all six production images inspected.
Original113models/113archived decisions and Senate/governor behavior remain.
Science, code, complete downloads and live model are done for this increment.
Do not refit, reacquire, reproduce, rebuild or re-audit them merely for activity.

**Remaining evidence, not a coding hold:** two observed House comparisons
remain unavailable: AK, ME.
Their full source scenarios and reasons are retained, never observed zeros.
AK's leading current non-Republican nominee is explicitly Nonpartisan, not a
Democrat; ME has unresolved cross-year ranked-choice round compatibility.
PA's erroneous missing-native-control hold is corrected by source-role
qualification; no candidate count was repaired. Earlier twelve holds were
resolved by complete native candidate endpoints, not partial county sums.
Prefer already-held qualified state/district endpoints or genuinely new permitted
corrections; do not infer them from partial county sums or borrow another office.
Stronger independent linked-choice/participation validation and source-justified
separation of first-general, returning and newly eligible entry remain open.
Broader historical/local evidence gaps and sole45minute120 remain open.

**New core interpretation check: aggregate-compatible flow bounds, science complete.**
All 89 comparable central frames permit zero D/R switching, so return reconciliation
does not identify the fitted behavioral split. Complete release **442279581** has
all 113 decisions/24 holds, 1,912 sharp bounds, 224 metric holds, 3,824 full extremal
tables and every dual certificate, independently checked against 806,912 cuts. Eight tests, 930,069 independent
exact checks and two fresh six-output offline reproductions pass. Entire accepted
predecessor and all sufficient code/inputs/results are in the 15,444,633-byte ZIP;
all 13 full assets anonymously verified. No new fitting or old reductions.
D/R-only governor outside mass stays opaque; absent Other is not no contest vote.
Bounds are conditional on accounting frame, not CIs, actual people or additive
net-margin contributions. See SOURCES.md and data/flow-identification/20261111-01.

**Website156bfa8 is now verified live**, Pages43117213469/artifact13898329284:
actual996785099payload/999372800tar bytes, both below strict1e9;67 exact
unqueried production assets and436 unchanged complete-download pins. Live browser
43117281181 checks1530state/view values,226state/office summaries, all113saved
bounds/holds and real no-JS table; pointer/persistent selection,missing cases,
no overflow/errors/valid-data overrides pass. Exact existing-artifact checker
43118691759 passes. Original113model objects/113fitted decisions, counts, geometry
and other catalog datasets are unchanged. Twenty reader tests/Astro checks and
the complete CI build pass. No new panel, model fit or site rebuild for verification.

The science and live interpretation increment is complete. Earlier local record
writes failed ENOSPC, explaining the older canonical107c5c7 baseline; that was
an operational tracking hold, not missing scientific work. Current published
acceptance records and TOPplan govern the guarded UNINDEXED synchronization.
Do NOT repeat accepted fits, reductions, publication, build or validation.
Protected local heads/indexes/unrelated files remain exact. Remote main preserves
concurrent snapshot16343fcc. Sole45minute120 and the broader project remain open.

**User priority: the all-state swing model, not more peripheral source packages.**
The November 11 screenshot exposed an atlas-wide mismatch between survey-recall
contrasts and observed same-office returns. A 22.41-point Other/unallocated
bucket was not a useful behavioral explanation. Do not treat arithmetic
reconciliation of that old bridge as validation; do not fix only Texas.

The replacement **both-endpoint return-constrained model** is computed for all
**113 state/office decisions / 89 comparable frames / 24 unavailable / 801
sensitivity cases / 12,816 synthetic cells**. Scientific source **07fee19**,
immutable release **442171871**, tag
`participation-return-constrained-20261111-01`; all 13 full assets anonymously
verified. The **14,943,668-byte / 17-member** ZIP includes both entire older
scientific archives, full comparisons, code/tests and all six new query outputs.
Five tests, **119,478 independent checks** through all 24 mechanism orderings,
and two fresh offline byte-identical reproductions pass. Do not repeat this
accepted computation or prior successful survey reductions.

**These are fitted scenarios, not measured causes.** Both recorded D/R endpoints
constrain nonnegative transition cells; four Shapley mechanisms include denominator
effects without an unmodeled balancing term. The prior is not the observed
previous-office baseline. Common-frame size and transitions are assumed;
nine persistence/frame-size cases are not confidence or identification intervals.
Missing Other in governor frames stays unknown natively and prior-assumed in
the scenario, not an observed zero. No-ballot history, actual unique stayers,
eligibility/deaths/migration and local allocation remain unqualified.

Website **442287d is now live-verified** through successful Pages run
**43106318180**, artifact **13893564445**, accepted November 11 at 21:57 UTC.
The actual CI artifact has **996,768,461 payload / 999,362,560 tar bytes**,
both below the strict 1,000,000,000-byte limit. All **67 checked production
assets** match the actual artifact at their unqueried URLs; all **436 existing
complete-download pins** remain unchanged. The exact credential guard passed
in the successful build, not a skipped or assumed standalone workflow result.
Real production desktop/phone checks pass all **1,530 state/view values /
226 state/office summaries**, pointer selection, selection persistence,
unavailable cases and no overflow or valid-data overrides. Both responsive
screenshots were inspected. The complete embedded payload preserves all
**113 original model objects** and all **113 new decisions**, with both
113-row server-rendered tables intact. Eighteen reader tests, Astro checks
and the full build had already passed; no accepted numerical science was rerun.

The original startup failures remain historical evidence, not a current
publication blocker. Isolated one-step standard/max-queue controls both
succeeded (**43105585347 / 43105585333**); one fresh dispatch then deployed the
unchanged production revision and workflow. No diagnostic workflow was merged
into main, and no YAML change was needed. Full operational records:
`data/return-constrained/20261111-01/actions-startup-diagnostic.json`,
`website-acceptance.json` and `production-acceptance.json` in that directory.
The prior pending/recovery/blocker records are retained as history.
**The conditional model/display correction is complete, not the broader project
or identification of actual staying home.** Source counts, boundaries and other
catalog datasets are unchanged. Do not repeat this deployment or accepted fits.

Prioritize honest model validation and useful visible analysis over more
repackaging/acquisition. Matching fitted endpoints is not evidence that the
switching/nonparticipation split is true. Do not resume the paused Louisiana
spatial ledger/publication task ahead of this correction: its separate science
release **442128655** already exists and is verified; do not reacquire or redo it.
The single 45-minute continuation 120 remains; broad data/administrative
transition gaps remain open.

**Louisiana source-native early group compositions are complete, research-only.**
Scientific source **9ba392d**, immutable science **442055936**, tag
`participation-louisiana-early-groups-20261111-01`, publish the full official
two-page report: **64 parishes plus separate state parent / 1,040 cells**.
Native **VOTES 536,190 = INPER 448,588 + ABS 87,602**; these are source-defined
early/absentee-report votes, not full-election ballots or unique people.
Race **328,590 WHITE / 184,348 BLACK / 23,252 OTHER** and sex
**224,376 MALE / 311,536 FEMALE** stay literal. Preserve the **278-unit
arithmetic sex residual**, all 37 parish sex residuals and 21 actual zeros.
No renormalization or invented sex/nonvoter category.

All **455 own-frame race/sex/method compositions / 260 margin accounts /
130 opaque-subset decisions / 16 same-report parent controls / 51 state/DC
source-coverage decisions** are complete. All sixteen parish-column sums
equal printed state parents; parent and children are not additional votes or
independent samples. Fifty states not supplied by this state source stay null.
No registered denominator, group turnout, full-election ballot total, unique
person, N/CI, joint/intersection/union, observed staying home or racial
harmonization is inferred. ABS is not normalized into mail-returned; parish
codes are not FIPS. Party fields remain accounting, not voting behavior.

All **16 full release assets** are anonymously byte/hash verified. The complete
**262,124-byte / 27-member** ZIP includes the full **157,893-byte original PDF**,
cached text, all sufficient facts/two-engine evidence/policy/provenance/holds,
code/tests and full **910,047-byte result/every query**. Seven tests,
**8,072 independent checks** and two fresh warning-fatal network/external-
command-blocked reproductions pass every output byte. The native C reader
failed; the installed pure-Python pypdf independent reader verified all
1,040 cells without source alteration. No successful older acquisition or
reduction repeated.
Records: `data/participation-louisiana-early-groups/20261111-01/`.

Print **November 10, 2026, 3:10:06 AM** has unknown timezone; PDF creation
offset stays separate. Filter **January 1, 1900-November 9, 2026** is not an
observed voting period. No finality/certification claim. Website **84ce048**,
catalog **a1e3cb15** and models remain unchanged; zero new builds/data
activation. Method/frame/reference qualification remains before any new map.
The distinct Michigan historical PDF's new403/537byte hold stays stopped
without alternate-client/cache/mirror or old index/dashboard retries.
Do not repeat this completed scientific increment; broader source, demographic,
population-frame and precinct gaps remain open.

**1998 voting points are integrated into the existing historical view, verified live.**
Website **84ce048**, sole Pages **43063989329**, main guard **43063989413** and
artifact **13874379278** pass actual **996,331,113 payload / 998,922,240 tar
bytes**, 66 exact unqueried assets and all 436 unchanged full-download pins.
The same default-closed **Source studies & supporting analyses → Historical
participation and demographic comparisons** section exposes **355 available
1998 voting points**, using its existing state/group controls and a pinned
lazy source. No new homepage panel, tab or data-catalog activation.

The 1998 source-adult row and its printed SE stay separate from the citizen
chart and 2002 precision scalars. Four older labels explicitly span 1998/2002;
the distinct 1998 non-Hispanic API choice never aliases broader 2002 API or
modern race-alone categories. Old programmatic 2002 aliases remain available.
No margin, source repair or chart connection is invented. All original
**642 selected 2002 points**, **13,156** citizen-history query cells, native
margins, gaps, 2004 baseline, source tables and full downloads are preserved.

Six new/five old reader tests, 23 existing guards, type-check/full build and
actual local/live suites pass. Every desktop/phone run checks **1,508 new
selections** and **3,016 old 2002 selections** across **52 geographies /
29 options**, plus all **13,156** original cells/**6,788 points/1,441 gap-safe
segments**. JS/no-JS, source failure/corruption, delayed-response/latest-selection
isolation and no-overflow pass without valid-data overrides or browser errors.
All **113** original model objects/saved rows and four checksum-checked catalog
readers remain intact; catalog **a1e3cb15** is unchanged. Production screenshots
were reviewed. Science **441905879** is reused unchanged; no old acquisition,
reduction or scientific package publication repeated.
Records: `data/participation-access/20261111-cps-1998-history-ui-01/`.
Do not rebuild or repeat acceptance for this completed increment. Broader
native/precinct coverage, demographic transport and source-category gaps remain open.

**1998 native state demographic points and midterm comparisons are complete.**
Scientific source **f6c4291**, immutable science **441905879**, tag
`participation-cps-1998-state-points-20261111-01`, publish all **468 rows /
4,680 literal metric cells** across **50 states, D.C. and US**, nine native
groups and **1,404 metric decisions**. **711 registration/voting percentages**
and **349 separate citizenship shares** are selected, with **1,059 directly
printed SEs**, not new confidence intervals. All source-adult 18+ denominators,
343 `(B)` measures, 32 literal dot counts, 14 actual zeros, ten zero SEs and
both native `900.` percentage / `0.8.` SE defects remain unrepaired.
Citizenship share is not turnout; rounded thousands are not N or exact persons.

All **936** 1998-to-2002 group/metric decisions retain **675 compatible native-label
snapshots**, **104 non-Hispanic-API/all-API holds**, 147 native 1998 metric holds
and ten accepted 2002 holds. All **104** original/retrospective decisions retain
**102 matching state percentages**; all **208** later same-VAP overall decisions
retain **204 descriptive 2018/2022 differences** and four absent US endpoints.
These are not harmonized definitions, cohorts, observed staying home or
significant changes. No modern race alias, derived citizen turnout, invented
interval, sample size, source repair, local allocation or model refit.

All **13 full assets** are anonymously byte/hash verified. The complete
**1,408,974-byte / 19-member** ZIP includes the entire native TXT, sufficient
policy/provenance, whole **1,241,697-byte** accepted 2002 archive/full originals/
older science, code/tests and full **2,820,598-byte** result/every query.
Seven tests, **37,044 independent checks** and two fresh warning-fatal
network/external-command-blocked reproductions match every full output byte.
The denied Census HTML route stays stopped; a distinct native directory
explicitly declared the successful original, not an alternate-client recovery.
Records: `data/participation-cps-1998-state-points/20261111-01/`.
Website **c1357ec**, catalog **a1e3cb15** and accepted models are unchanged;
zero new builds. Do not repeat this completed bounded increment.

The SSRS race semantic task remains **blocked**, not silently matched: inspected
primary descriptions do not establish question/options, Hispanic priority,
multiracial/nonresponse coding or CES compatibility. No old private reduction
or new race residual was published. CNN/NBC web robots denials remain stopped.
Resume this task only with genuine questionnaire/coding/precision/disclosure
evidence. Broader demographic transport and native/precinct coverage remain open.

**Direct MEVP state participant-history profiles are complete, research-only.**
Scientific source **006563f** and immutable science **441835842**, tag
`participation-mevp-state-profiles-20261111-01`, publish **11 direct state/group
profiles across AZ/CA/FL/MI/TX**, five national references, all 51 source-column
decisions and **663** newly selected numerical facts. The complete
**255 state/DC-by-five-group query** explicitly retains **244 missing cells**;
35 multistate/partisan context columns are not population profiles.
Actual state columns in the already-held November 7 national crosstabs supplied
the evidence, never national allocations. All six newly denied state-PDF and
separate-release routes remain stopped: no retry, alternate client/cache/mirror,
blocked-original recovery or repeated accepted acquisition/reduction.

All **12 full release assets** are anonymously byte/hash verified. The complete
**53,385-byte / 22-member** ZIP includes all permitted sufficient numerical
inputs, methods/policy/access decisions, the whole accepted predecessor archive,
code/tests and every full query/result. Seven tests, **1,962 independent checks**
and two fresh warning-fatal network/external-command-blocked reproductions
match all result/query bytes. Copyrighted originals/prose/HTML are not mirrored.
Records: `data/participation-mevp-state-profiles/20261111-01/`.

This source mixes reported early voters and certain Election Day intenders;
first-November-general history is not first-ever voting, measured retention or
observed 2026 turnout. Native group labels, raw N, 99/101 totals and signed
residuals remain; Q2 experiences stay multiresponse, not an inferred union.
Eligibility, deaths, migration, absence, individual retention and design
intervals remain null. No local allocation, new race harmonization, model
calibration or UI activation is qualified. Website **c1357ec**, catalog
**a1e3cb15** and accepted simulations stay unchanged; no new website build.
Do not repeat this bounded completed publication. Broader demographic transport,
population participation and precinct/source-coverage gaps remain open.

**2002 source points are integrated into the existing historical view, verified live.**
Website **c1357ec**, sole Pages **43030652407**, main guard **43030652544** and
artifact **13861735166** pass actual **996,321,829 payload / 998,912,000 tar
bytes**, 65 exact unqueried assets and all 436 unchanged full-download pins.
The existing default-closed **Source studies & supporting analyses → Historical
participation and demographic comparisons** section now exposes the approved
2002 points through its geography/group controls. No new panel/tab or data
catalog entry is added; the source fetch is lazy and checksum-pinned.

All-adult groups and separate citizen-overall points remain distinct. Five
old racial categories have explicit 2002 labels, never race-alone aliases.
Source holds remain unavailable, not zero; no margin, source repair or chart
connection to the later citizen series is invented. All original 13,156 query
cells and their native margins/lines/source tables/downloads remain intact.
Five reader tests, six guard tests, type-check/full build and actual local/live
browser suites pass: 2,912 new selection cells across all 52 geographies/28
options on desktop and phone, all 13,156 old cells/6,788 plotted points/1,441
gap-safe segments per screen, JS/no-JS, failure/corruption and late responses.
All 113 model objects/saved rows and four existing catalog readers are preserved.
No valid data was overridden. Scientific package441661238 is reused unchanged;
no old source acquisition/reduction/publication was repeated.
Records: `data/participation-access/20261111-cps-2002-history-ui-01/`.
Do not rebuild or repeat accepted QA for this completed increment. Broader
native/precinct coverage, category harmonization and precision gaps remain open.

**2002 CPS reported-point selection is complete and publicly reproduced.**
Scientific source **fe8933c** and immutable science **441661238**, tag
`participation-cps-2002-reported-points-20261111-01`, publish **693 selected
native rows / 642 distinct geography-frame-category cells**, including
**540 non-total group rows**, plus all **832 native rows / 8,320 metric cells**.
All 12 full assets are anonymously byte/hash verified; the **1,241,697-byte /
25-member** ZIP includes all three XLS originals, both full official PDFs,
complete accepted factual/method inputs, the whole historical-frame predecessor,
maintained code/tests and the full **1,963,519-byte** result and every query.
Ten focused tests, **24,438 independent checks**, and two fresh warning-fatal
network/external-command-blocked reproductions pass every result/query byte.
No accepted original parsing, acquisition or old reduction was repeated.

All **139 held rows** remain withheld: 131 missing/suppressed, five other
inconsistent rows and three conflicting Pennsylvania totals. One Pennsylvania
total also has a defect, so the complete native flag inventory remains six.
Native confidence scalars stay uninterpreted;
only the directly printed national citizen interval is retained. The selection
is explicitly point-only, not a precision qualification: workbook-wide mapping
remains unqualified, and the weighted 75,000-person caution is not sample size.
Group rates are **all-adult 18+**, not citizen turnout; only separate overall
Table 4c is citizen-based. Exact historical race labels are not harmonized.
No intervals, source repairs, 2026 effects or precinct/group allocations are
invented. Repeated totals/overlapping categories are not independent/additive.

All 832 source-reconciliation decisions retain the **150** matching overall
rate comparisons. All **104** midterm citizen-overall snapshot decisions retain
**100** supported 2002-to-2018/2022 arithmetic differences, two Pennsylvania
holds and two unmatched national endpoints. These are source snapshots, not
cohort transitions, significance findings or population validation.
Records: `data/participation-cps-2002/20261111-01/`.
No live view/data activation or website build was introduced. Do not rerun
this accepted selection/publication; broader historical harmonization,
precision, demographic transport and native/precinct coverage remain open.

**Four Utah missing-count successors are complete and verified live.**
Piute **737**, Kane **3,395**, Millard **4,149**, and Cache **42,549** are explicit
native ballot totals from already-held November 10 reports, not candidate votes.
Scientific source **ffab1d9**, immutable science **441593451**, and final data
catalog **a1e3cb15** publish the bounded increment. All **12 full assets** are
anonymously byte/hash verified; the **232,295,601-byte / 266-member** packet
includes the entire accepted predecessor, full new inputs/code/tests/query/runtime.
Two fresh blocked-network/Node-command reproductions pass **22 tests / 929
independent checks** with every runtime/query byte identical; **487** workbook
cells were independently compared. No accepted source/reduction was repeated.

Utah now has **23/29 known selected county counts**, not 29 observed or final
totals. The six remaining unresolved counties are **Daggett, Garfield, Iron,
Morgan, San Juan and Wasatch**. All 147 old source observations, previous 19
counts/18 rates, early/mail frames and unchanged 2024 contextual geometry are
retained; no new rates, statewide total or precinct allocations are inferred.
Native **67d36be3** activated before counts **d6308370**. Actual desktop/phone
checks passed all four modes, 29 count/rate attributes and **80 real pointer
cases**, including the six holds, with no overflow/browser errors. All 113
original model objects/saved rows and other catalog entries are preserved.
Website **78df729** is unchanged; zero new website builds.
Records: `data/participation-count-successors/20261111-ut-01/`.
Do not rerun this accepted increment. The denied Cache workbook route remains
stopped; its distinct cached summary PDF supplied its explicit ballot total.

**Demographic/geographic persistence test complete: retain the live baseline.**
The five-candidate cached-input experiment is public in immutable science
**441510341**, tag `participation-adaptive-persistence-20261111-01`, with all
**12 complete assets** anonymously byte/hash verified. Research source
**d50f987** includes all maintained code/tests and the full official region
reference. The **12,593,287-byte / 24-member** packet includes the whole
accepted predecessor, the full **29,924,107-byte** new result, every inner fit,
all 215 outer folds / 550 predictions, feature/benchmark holds and queries.
Nine tests, **311,478 independent checks / 13,943 fits**, and two fresh
blocked-network/external-command reproductions pass every output byte.
No accepted original coupling, seed reduction or completed validation is rerun.

The primary nonvoter+age+rurality candidate ties global table-weighted
state-held-out MAE at **1.386175 pp** and worsens region-held-out MAE to
**1.403362 pp**. State-balanced MAE is **1.383259 / 1.407497 pp**, versus
global **1.383259 pp** under either block scheme. Only **14/39** benchmark
states jointly disclose both contrasts; missing features remain missing,
with training-global fallback and no group imputation. This is a sparse
negative transport test, not proof of no demographic effects or validation
of precinct-level transitions. No automatic live-model/UI promotion occurs.
Do not refit or repackage this completed experiment merely for activity.
Records: `data/participation-model-validation/20261111-adaptive-persistence/`.

**The requested all-map/tab audit is also complete and verified live.**
Website **78df729**, Pages **42991100245**, guard **42991100138**, artifact
**13841664234** pass actual **996,310,441 payload / 998,901,760 tar bytes**,
all 62 exact unqueried assets and all 436 unchanged full-download pins.
The responsive More options overflow/offscreen bug was fixed on phones/tablets.
All four tabs, all 51 jurisdiction pointer selections, 49 county footprints,
native bindings, available historical/current layers, selections, zoom/pan,
source holds and late-response/error isolation passed; final production
layout/geography/tab/pointer tests used no CSS or valid-data fixtures.
All counts, model fields and geometry remain unchanged. Do not reopen this
accepted UI/build work as a substitute for unresolved research.

The broader historical/native/precinct coverage gaps remain separate below.
County-count filling cannot by itself identify individual party transitions;
it is not a gate for the delivered conditional simulation. Utah's four supported
cached successors are now integrated above; six other counts remain unresolved.
Keep the denied Cache workbook route stopped. Do not reacquire accepted sources
or reinterpret source activity, missing values or resident profiles as observed
group turnout.

**New Jersey's selected county references now cover all 21 source observations.**
Generic source **18b3319** retains the 19 accepted exact-record-hash identities
and qualifies Essex/Hudson on the same full, unchanged 2024 county features.
Only explicit join/view-reference metadata changes; all counts, denominators,
null rates, source clocks/conflicts and all early/mail frames are unchanged.
No new geometry, certified election/precinct boundary or turnout rate is inferred.

Science **441296396** has six full assets anonymously verified. Its complete
**163,001,209-byte / 116-member** packet preserves all three whole count/native/
context predecessor archives, full reference facts, code/tests, all county/mode
queries and both runtime datasets. Fourteen tests, 402 independent checks and
two fresh blocked-network/subprocess reproductions pass every output byte.
Native **6b57129d**, staged **704df678** / catalog **8468f323**, activates before
count **2de669a7**, staged **d744c159** / final catalog **1a440f55**:
31 + 54 immutable files verified, resident/scenario datasets unchanged and
zero builds for data activation. Do not reacquire reports, rerun accepted
count reductions/topology work or republish these accepted datasets.
The map is **verified live**, including 16 real SVG click/tooltip cases across
all four modes and both screen sizes. A generic caption's hardcoded 2026
reference date was corrected to the actual qualified vintage in website
**121fd8c**. Pages **42971691616** / guard **42971691564** / artifact
**13834575140** pass **996,310,342 payload / 998,891,520 tar bytes**, 62 exact
unqueried assets and all 436 old complete-download pins. Thirteen focused site
tests/type-check/full build/local checks pass; production preserves both
2024/2026 reference captions, all 107 NJ source records and all 113 original
model fields/saved rows. Final phone/desktop images inspected. No further
NJ county-source/reference gap remains in this selected frame; broader state,
historical and precinct gaps below remain real, not filled by this increment.
Records: `data/participation-access/20261111-nj-county-bindings-02/`.

**New Jersey's two source-count gaps are filled; broader coverage is not finished.**
The declared November 10 Essex/Hudson native reports support EV+ED+mail-tallied
subtotals **225,368 / 213,051**, bringing selected NJ county observations from
**19/21 to 21/21**. No complete-election ballot total, unique-person count,
registration rate, statewide sum or new geography is qualified. Essex's
11,740/1,990 processing disagreement and Hudson's separately counted 1,200
provisionals remain literal and excluded from the selected subtotal.

Science **441254758** has all eight full assets anonymously verified. Its
**12,360,680-byte / 79-member** package preserves both whole predecessor
archives, all new facts/code/tests/results and complete queries. Eleven tests,
193 independent checks and two fresh blocked-network/subprocess reproductions
pass every runtime/query byte. Count version **1b1bff95**, staged **f0479fec** /
corrected catalog **411c1e20**, is public through the existing common publisher:
54 immutable files verified, all three other datasets unchanged, zero builds.
All 105 old NJ records, 50 other state shards and current snapshot are preserved.
The early/mail provider frames remain distinct and unchanged. Preserve source
clocks/unknowns and do not rerun this successful acquisition or scientific work.
The omitted immutable-download qualifier was corrected after the first actual
production gate rejected it; no runtime bytes or science assets changed.
All four production catalog readers, 107 NJ records/six mode frames and
16 desktop/phone cases pass. This earlier count-only stage deliberately left
the two map bindings held. The separately qualified reference extension above
now resolves those holds; do not restart their source acquisition or count reduction.
Records: `data/participation-access/20261111-nj-county-gap-01/`.

**Completed and verified live: conditional transition scenarios in the existing map.**
The conditional transition model is public in immutable science **441189732**,
tag `participation-transition-simulation-20261111-01`, from research source
**ddfabf7**. All seven full assets are anonymously byte/hash verified. The
**9,977,891-byte / 20-member** complete ZIP includes every permitted sufficient
input, all code/tests and every query/seed/scenario/result; its separate full
result is **44,360,809 bytes**, not metadata. Twelve focused tests, **2,557,140**
independent scalar checks (including entropy optimality) and two fresh
warning-fatal blocked-network/external-command reproductions pass.

All 50 source states, 300 final / 1,443 grid couplings, 1,500 state and 20,130
separate demographic seed cases, 1,530 demographic decisions / 671 disclosed
groups, 113 unfitted return checks, 89 exact same-office reconciliations and
2,754 historical qualification decisions are included. Current-voter gross
switching calibrates persistence without fitting partisan returns; state-held-out
MAE 1.39 pp versus fixed-factor-16 MAE 1.40 pp is not evidence of materially better
population prediction. Cross-office transport, demographic party associations,
historical joint truth and population/design uncertainty remain unqualified.
Held groups stay null; no state effects are allocated to counties/precincts.

The existing single map now includes keep/switch/modeled-nonparticipation options
and source-group filters at website **38a6e71**. Actual Pages **42954156305** /
guard **42954156464** / artifact **13825843761** pass **996,310,309 payload /
998,891,520 tar bytes**, 62 exact unqueried assets and all 436 old complete
downloads. All 128 actual-public scenario cases, 176 native / 308 count /
78 resident / 59 geography / 24 original map / 32 layout cases and every field
of all 113 original models pass. Production phone/desktop images were inspected.
No new tab, sidebar, local allocation or observed-staying-home claim was added.

The separate dataset **6d90035**, staged **ba863590** / catalog **7c9d73a6**,
has all three immutable files verified, all prior entries unchanged and zero
builds for data activation. The unchanged production loader read the actual
50-state / 1,530-decision data before code activation. The **1,900,104-byte** viewer
is external, not added to the Pages tar. Do not republish or rerun this accepted
science/data/build/production work. The bounded simulation stage and its
approved integration are delivered; broader source/access/coverage gaps below
remain separate, not retrospectively filled by simulation.
Final records: `data/participation-access/20261111-transition-simulation-ui-02/`.

**Completed and verified live: common native count/reference reader and coverage.**
Website **e588860**, Pages **42939815222**, main guard **42939815230** and
artifact **13820547304** pass **996,277,012 payload / 998,860,800 tar bytes**,
61 exact unqueried production assets and all 436 existing complete downloads.
All **176** actual-public native cases pass: 11 mapped layers, five full
reporting tables, 134 county/local and eight municipal bindings, both screen
widths, corruption rejection, cache recovery and late-response isolation.
The 306 count bindings / all 51 selectors, 66 resident, 59 geography, 24 map,
32 layout cases and every field of all 113 reviewed models also pass.
The last model assertion initially selected the older expected dataset;
only that assertion resumed against the reviewed `20261110-02` data. No
deployment, data publication or completed browser checks were repeated.

Immutable science **441129848**, tag `participation-native-bindings-20261111-02`,
contains all **14,470** canonical reference/count and reporting-table queries,
every sufficient held input, unchanged references, original qualification
oracle, original contract and offline reproduction: **115,221,556 bytes /
191 members**. Two fresh network-blocked reproductions pass all 30 runtime
files and the original Python contract. Native version **e909**, staged
**ec906850** / catalog **414734fe**, has all 31 immutable files and catalog
verified. Prior datasets and protected HEADs/indexes/main/Pages IDs were
unchanged during activation: **zero builds for data publication**.
No native counts, reference coordinates, rate decisions or source scopes
were repaired or newly approved. Historical, candidate and survey readers
remain separate. Full records: `data/participation-access/20261111-native-bindings-02/`.

The active count-runtime migration and default-closed, full-width coverage
disclosure are complete, not whole-project completion. Coverage follows the
selected year/mode/geography, distinguishes table-only sources and missing /
awaiting / rejected frames, and fixes the Minnesota county badge to 87.

**Completed and verified live: resident context for the remaining mapped reference families.**
The first **448 Idaho / 710 Virginia** profiles pass **922,198** independent
native-point and Fraction checks across **245,370** complete block decisions.
The held source audits also distinguish **159 North Dakota / 139 D.C.**
full, unrepaired units from **179 / five** clipped or repair-affected reference
holds. Those 298 profiles are computed and independently checked separately.
All **1,456** new profiles pass **1,242,200** independent checks over **335,948**
complete points. Science **441153023** has all three full assets anonymously
verified, including the **604,211,777-byte / 85-member** complete bundle with
both whole predecessor packets. Two new-science reproductions, two incremental
runtime reproductions and full-bundle mode pass. All 3,144 county records,
6,847 previous profiles and 47 unaffected state-shard bytes are unchanged;
their successful spatial reductions are not repeated.

Resident **23a -> 556**, staged **2ee541ca** / catalog **25808ff0**, is genuinely
public with all 53 files/catalog checked and **zero website builds**. The
unchanged actual production e588860 reader already loaded its new version
and retained county/Minnesota context, without fixtures. The full dataset has
**8,303 profiles / 185 reference holds**. New matched-selection/hash plumbing
and readable hold reasons are on **6ee8416**; actual-public local acceptance
passes 78 cases and both inspected screen widths. Actual code **6ee8416** /
Pages **42944752314** / guard **42944752242** / artifact **13823195376** are
**verified live**: **996,278,378 payload / 998,860,800 tar bytes**, all 61 exact
unqueried assets and 436 old downloads. All 78 real-public resident cases,
176 native / 308 count / 59 geography / 24 map / 32 layout cases and every
field of all 113 models pass. Production phone/desktop images were inspected.
Final records: `data/participation-access/20261111-matched-resident-03/`.
Do not rebuild or republish this accepted science/data/code.

The current approved-reference resident integration, common count intake,
coverage and swing-accounting prerequisites are complete. All 8,488 currently
mapped reference decisions are accounted for as 8,303 conditional profiles
and 185 explicit holds; this is not universal historical or statewide precinct
coverage. Preserve those holds and unavailable proxy metrics. The requested
demographic/geographic transition model is now published as conditional science;
its tested one-map integration is the active next step above. `pre1870_pop` is
an architecture reference, not modern election input. Broader blocked/unsupported source gaps remain
explicit; simulation must not disguise them as measured participation or
identified individual histories.

**Previously completed: common state/provider and county/local count reader.**
Source **c4ccdf4** replaces the active current snapshot/local-count fetches and
build-time state-importer chain with the common immutable catalog and frozen
accepted snapshots. The complete **24,827-source-appearance** dataset preserves
616 zeros, 111 unknown counts and six explicit withheld counts. All 306 original
state/view bindings match every field; the original Python contract and two
fresh full-input offline reproductions pass all 53 runtime files.

Science release **441081257** has all four complete assets anonymously verified;
its **8,621,160-byte / 126-member** packet includes every sufficient accepted
aggregate input, full queries, maintained code/tests and offline reproduction,
not only metadata. The shared publisher activated **b695**, staged **c3715dfe** /
catalog **b3df476d**, with 54 immutable files and catalog verified and **zero
website builds**. Source/canonical HEADs/indexes and main/Pages IDs were unchanged.
The existing resident **23a** dataset remains. Local actual-public acceptance
passes all 306 bindings, all 51 county-selector inventories, both viewports,
59 native drilldowns, 24 map cases and 66 resident cases, with no fixture.

Native Pages **42930954947** / main guard **42930955056** and artifact
**13816392978** pass deployment, **996,279,079 payload / 998,860,800 tar bytes**
and all 59 exact unqueried production assets / 436 old routes. This increment is
**verified live**: 306 real-public bindings, all 51 selector inventories, two
viewport cases, 66 resident / 59 native / 24 map / 32 layout cases and every
field of all 113 models pass. Production desktop/phone images were inspected.
A transient public-shard fetch was handled by resuming only unfinished browser
checks with bounded transport-only retries; the accepted build/data were not
repeated or replaced. Final records: `data/participation-access/20261110-count-catalog-01/`.
The original records preserve this increment's then-unfinished native migration.
That dependent native migration and coverage are now completed above; separately
qualified demographic/data gaps remain. This is not whole-project completion.

**Current override: one selectable map, corrected swing accounting and resident context.**
The original two maps showed modeled contributions to a recalled-presidential
survey-frame contrast, not the actual previous same-office swing. Correction
source **ffc72e9** and website **975fbf8** retain all 113 models and add
**89 qualified reported comparisons** (35 House, 26 Senate, 28 governor frames).
The latest user explicitly requires **one map with selectable views**, not two
or four separate panels. Website source **21d3d60** provides reported total,
modeled switching, modeled nonparticipation and other/unallocated views while
preserving the office, state and shared signed scale. An above-map equation
reconciles them. Texas House is
**+25.16 pp**, not its **+3.60 pp** switching component. Missing or incompatible
comparisons remain unavailable, not zero.

Immutable correction release **440892459** is public and all three complete
assets are anonymously byte/hash verified. Its **4,307,149-byte / 16-member**
packet contains both entire predecessor packets, full FEC workbook, full Census
Gazetteer original, inputs, queries, code, tests and checksums. Exact offline
reproduction, 21 focused numerical/JS tests, Astro check/build, six office/viewport
map cases and 32 layout cases pass. Original Pages **42898891761** built a
valid **996,245,789-payload / 998,830,080-tar-byte** artifact **13802017519**,
with 56 exact assets / 436 old routes and source guard **42898892133** passing,
but both deployment attempts timed out after their built-in retries.
Do not repeat another unchanged-tree build/retry. A cross-run recovery request
was rejected; its helper was removed without changing the validated site tree.

The resident reader is now implemented in the same code rollout: common
immutable/hash-checked catalog and state shards, direct native-2024 Census
county context, exact loaded-reference hashes for conditional precinct context,
income/race/age/education and no voter/population substitution. It is
default-closed **below the map**, not another long sidebar. Six focused tests,
66 unpublished-local-data fixture cases, 55 integrated real-public-county cases,
late-response/corrupt-shard isolation, desktop/phone visuals and year-change
checks pass. These local fixture results do not publish precinct estimates.
The actual reader was first verified against public county-only **496a**, then
**23a** was activated and verified live without a new website build.

The superseded multi-map code build **42914262055** was intentionally cancelled
while building at the user's one-map request. Its reader work is preserved.
Latest **21d3d60** passes 13 focused tests, Astro check/build, **24**
office/view/viewport combinations, 32 layouts, native drilldown smoke and all
436 unchanged full downloads. Actual Pages **42916341779 attempt 1** /
main guard **42916341788** / artifact **13810247294** are **verified live**:
**996,264,664 payload / 998,850,560 tar bytes**, 58 exact unqueried production
assets, all 113 records, 24 one-map cases, 55 real-public county cases,
59 geography/native cases and 32 layouts pass. Desktop/phone production
screenshots were inspected. That acceptance worker completed successfully;
do not repeat its accepted build or validation.

Immutable resident science **441018651** has all **11** full assets anonymously
verified, including the **322,942,792-byte** complete bundle. The shared
publisher then promoted **496a -> 23a**, staged commit **373c3de2** / catalog
**bb4dafa0**. All 53 immutable files and catalog passed; website main, source
HEAD/index and Pages run IDs were unchanged: **zero builds**. The first
post-promotion browser received an old cached catalog; after natural propagation,
all **66 actual production cases** passed with **no fixture**. All 3,144 native
county profiles and 6,847 qualified local reference profiles are available;
one invalid Michigan reference and all unsupported contexts stay explicit.
The production desktop/phone demographic screenshots were inspected.

The canonical intake **backend component** is complete at **3814854**: all 35
tests/both source checks, full public native intake packet and exact 4,192-row
pilot/incremental no-op are recorded. The active count-reader migration and coverage dashboard were subsequently
completed at **e588860**, as recorded above. Continue the separately qualified
geographic/data gaps. Do not restart
completed acquisitions, spatial reductions, packages or accepted UI checks.
The user's demographic/geographic
keep/switch/nonparticipation simulation, using `pre1870_pop` as a methods
reference, is explicitly deferred until the existing agreed work is complete.

**Latest direct priorities: modeled 2026 effects and resident demographic context.**
The linked switching/nonparticipation maps and removal of the redundant Precincts
top tab are **verified live at ecd0aca**. Pages **42884589720 attempt 1** /
guard **42884589710** / artifact **13794714671** passes **996,077,623 payload /
998,656,000 tar bytes**, 56 exact production files, 59 geography/drilldown cases,
32 layouts, six linked-map cases and exact equality of all 113 records.
All **436** old download routes remain. Desktop and phone screenshots were
inspected. The earlier 3389 deployment attempts failed; a separately authorized
UK publication picked up the unchanged participation code. Its actual artifact
and production were verified without queuing a competing build. These two UI
tasks are closed; do not repeat their build or acceptance.

Earlier UI corrections remain preserved from **b30339e**: a primary
2026-swings tab, organized supporting studies, exact county-footprint
borders and functional sourced-precinct search/filtering. Pages
42867075038 attempt 1 / artifact 13787703374 passes 996,064,265 payload /
998,645,760 tar bytes, 59 border/precinct cases, 40 responsive layouts,
six office interactions, all 113 embedded records and 436 old routes.
These corrections are closed; do not repeat them instead of finishing the
resident context and canonical intake.

The first NORC/returns bridge computes 113 conditional office/state estimates:
50 House aggregates, 35 Senate races and 28 governor source frames, with
55 office-specific switching tables and 1,017 declared strength scenarios.
Five focused tests, 10,565 independent rational-arithmetic checks and two exact
network-blocked reproductions pass. The complete 749,940-byte / 14-member
packet and all six full assets are published in immutable release **440640408**.
The coloured chart is **verified live** at website **b3929d2**:
Pages **42859217257 attempt 1**, artifact **13784767830**,
996,055,796 payload / 998,635,520 tar bytes; all 113 embedded records,
three office interactions, 32 layout cases and 436 old routes pass.
Keep the 2024 presidential-recall baseline,
cross-office assumptions, unknowns, denominator and unallocated frame gap
explicit; these are not causal or administrative staying-home estimates.

The shared margin fix and compact sidebar are verified live. Website
`e7ddf5f` / Pages **42850112990 attempt 2** / artifact **13781711302**
passes **995,790,625 payload / 998,369,280 tar bytes**, 54 exact production
files and all 436 old complete-download routes. All 102 live state/viewport
cases pass, including all 50 loaded count selectors; all 51 jurisdictions
avoid duplicate long button lists. Real map clicks, selected-place details
and 32 margin/tab checks pass. The retry retained the same original artifact.
Do not rebuild or repeat accepted sidebar verification merely for activity.

Add income, race/ethnicity, age and education as **resident context**, not
voter characteristics or group turnout. Start from official 2020–2024 ACS
five-year public summary files and approved geography. Preserve native MOEs,
source years and missingness; precinct estimates need qualified crosswalks,
not state allocations or averages of median incomes.
The earlier county-only context was **published independently**; its later
website reader and same-dataset update are accepted above. Immutable release
**440794066** has all nine anonymously verified assets.
Its **159,566,534-byte / 142-member** complete packet contains all five full ACS
originals (462,776,851 bytes), the complete Gazetteer original, all 51 unchanged
approved county references, native/runtime queries and maintained code/tests.
All **2,247,960 independent checks**, 32 packaged tests and two fresh
network/DNS-blocked reproductions pass; all 52 runtime files reproduce exactly.
There are **3,144 counties / 51 jurisdictions**, 3,143 observed income medians
and one unavailable median (35011).

The shared publisher actually activated dataset version **496a4245fae2** on
the separate `participation-data` ref, catalog commit **f120331a**.
All 53 immutable files and the catalog were checked anonymously; website main,
the source worktree HEAD/index and the Pages run list were unchanged.
That milestone proved the first data-only publication. The later generic
reader, actual subsequent update and coverage are now completed above.

Conditional context now covers 6,847 valid held references across MN, NM,
MI, IN, AK, NH and MA; one invalid Michigan reference remains held. A shared-edge
test exposed projected-chord tie misclassification in the unpublished pilot.
The corrected common rule uses unchanged native geographic edges and retains
all per-block decisions; all 33 backend tests pass at source **d9f1c09**.
Independent scalar native-coordinate membership and exact-Fraction verification
passes **3,884,575 checks**, every **933,012** block decision, all 6,847 valid
reference profiles and the one Michigan hold. Prior outputs are preserved,
no originals or geometries reacquired, no source geometry repaired.
Their later complete packages, blocked-network reproduction, publication and
actual website activation are accepted above; do not repeat that seven-family
work for the new matched-reference extension.
The native small-area index now retains **239,742 block groups** across all
51 jurisdictions, with exactly matching identities in all five ACS tables.
Eight focused tests pass. A separate complete public Census 2020 block
query holds **8,132,968 blocks**, population 331,449,281 and 140,498,736
housing units, with all native count controls and observed zeros retained.
These are population/housing proxy inputs, not voter characteristics; housing
units are not occupied households. The accepted seven-family verification/publication and demographic reader are
complete; the new matched-reference extension remains separate.

**Continuing architecture priority: replace active one-off intake.**
Use one validated source contract, direct adapters, hash-based incremental
processing, approved reference reuse, full reproducible downloads and data-only
publication with truthful coverage. Do not start another bespoke state importer
or claim the replacement is live before the active runtime is switched and tested.

**Latest accepted live: Minnesota complete native statistics.**
Source `592c7df` / immutable **440502731** reports every native row:
87 counties / 4,105 precinct statistics, including all 26 formerly unknown
rows in Fillmore, Hubbard and Wright. Native page clock November 10,
8:08 AM; timezone unknown. Keep 32 reported zeros, all 60 component
conflicts and six precinct electorate excesses. Existing rules qualify
73 county source-register fractions; 14 county and all precinct rates stay
withheld. The derived native Total Number Voted sum 2,852,618 now equals
the separately labelled Estimated Voters display, never used to fill counts.
The **71,548,414-byte / 57-member** complete packet includes all eight
sufficient inputs and the **entire prior 80-member original archive**,
all new fields/comparisons, unchanged references, code/tests and reproduction.
All 13 full assets plus the exact browser-safe reference were anonymously
verified before main. All local checks and 91,191 independent checks/two
exact offline reproductions pass. All 4,105 coordinate hashes match the
prior reference; reuse 13,619 pair reviews, not another geometry campaign.
Actual Pages **42839445026 attempt 1** / main guard **42839445105** passed:
artifact **13774599591**, **995,766,815 payload / 998,348,800 tar bytes**.
All 52 exact unqueried production files, 436 old complete-download routes and
eleven browser suites pass, including all newly reported units, all204 modes
and all51 geography. The bounded deployment retry reused the same artifact.
Do not repeat successful acquisition, preparation, packet, replay, build or
local/native/production acceptance.

**Earlier accepted live: Nevada distinct native county snapshots.**
Source `3e20b0d` / immutable **440439566** adds Clark 745,317, Churchill 9,685
and White Pine 3,077 native participation counts, while retaining Washoe
191,830 and its earlier clock unchanged. Four separate unofficial snapshots,
not a state sum; 13 county counts/registers remain unknown and all rates null.
All 18 sufficient inputs, two full PDFs / 23 pages, all 147 Clark numerical
tables, full held Washoe facts/queries, all 17 references / 136 pairs, code
and exact offline reproduction are in the **1,539,042-byte / 53-member** ZIP.
All 12 full assets were anonymously verified before main. Six Python /
205 Node checks, Astro/build, actual desktop/mobile Nevada interactions,
all204 controls, all51 navigation and preserved AL67 pass; 351 independent
checks and two exact blocked-network reproductions pass.
Actual Pages **42830450810 attempt 2** / main guard **42830450991** passed:
artifact **13771252796**, **995,761,527 payload / 998,338,560 tar bytes**.
All 51 exact unqueried production paths, 436 old full routes and eleven
production suites pass: Nevada17 desktop/mobile/all204 controls/AL67/
MN84/4105/MA307/NH37/IL102/AK81/ME480/HI4/all51. Valid source requests
were not overridden. First-attempt deployment and built-in retry timed out
while syncing files; failed-job-only attempt 2 reused the same artifact
and passed, without rebuilding, reuploading or creating another artifact.
Do not repeat the successful acquisition, freeze, preparation, packet,
replays, build or actual local/native/production acceptance.

**Minnesota's genuinely new evidence is live in the accepted source above.**
The newly acquired native November 10, 8:08 AM snapshot explicitly reports
all 4,105 rows / 87 counties, including all 26 former holds; timezone unknown.
Full originals and all native comparison/qualification queries are retained.
The derived complete Total Number Voted sum is 2,852,618; 73 county source
registration fractions qualify under existing rules. All 60 component
conflicts, six precinct electorate excesses and 32 reported zeros survive.
The separate Estimated Voters display now equals that sum but is never
used to fill the counts. Complete-count source `592c7df` is verified live;
the earlier 84-complete / three-partial snapshot remains archived. Reuse unchanged full
native coordinates and 13,619 pair reviews; no new geometry campaign.

**Earlier accepted live: all-state source-mode separation.**
Source `fbbaef9` / immutable **440383617** includes the full **4,001,794-byte /
86-member** packet, all 58 sufficient inputs and complete 204-decision review.
All eight full assets were anonymously verified before main. Full merged
inputs identify **23 unsupported selections across 16 jurisdictions**, not
just the preliminary 19 across 13. All 102 Available/official and 67 qualified
mode decisions remain unchanged; no source counts, registrations or clocks
are modified. All 225 Node checks/Astro/build/actual all204 desktop-mobile
controls/all51 geography/preserved AL67 and 1,242 independent checks/two exact
blocked-network reproductions pass. Actual Pages **42822734036 attempt 1** /
main guard **42822734054** succeeded; artifact **13767698882** passes
**995,749,311 payload / 998,328,320 tar bytes**, all 50 exact unqueried production
paths and ten suites: all204 controls desktop/mobile, AL67, MN84/4105,
preserved MA307/NH37/IL102/AK81/ME480/HI4/all51 geography. No valid source
request was overridden. First deployment succeeded; its bounded same-artifact
retry was skipped. All 436 old full routes remain unchanged. Do not repeat
the successful freeze, preparation, packet, replay, build or acceptance.

**Actual remaining coverage, not raw-flag inference:** the last accepted
production all51 audit has nonempty county/locality context in every
jurisdiction. Alaska's county layer explicitly shows contest counts, not
participation; its native precinct counts are a separate layer. Native county
observations remain partial in Iowa (1/99), Kentucky (1/120), Michigan (2/83),
Missouri (1/115), Nevada (4/17), Pennsylvania (43/67),
Utah (23/29) and Wisconsin (2/72). Shape counts are not observed-count coverage,
and provider early/returned activity is not complete-election participation.
New Jersey now has 21/21 selected county observations after the qualified
November 10 Essex/Hudson extension above, not 21 certified full-election totals.
Continue these real source/within-state gaps and qualified precinct joins
using held originals first, without another blank-map or inventory-only loop.

**Earlier accepted live: Alabama native county Ballots Cast.** Source
`2a33e0e` / immutable **440343462** connects the held 67 native county counts
to full 2026 county references. All nine full assets and the runtime reference
were anonymously verified before main. Complete **2,475,620-byte / 43-member**
packet retains all 11 sufficient inputs and full workbook; 222 affected Node
checks, eight Python checks, Astro/build, actual desktop/mobile/all51/preserved
MN84 tests and 65,062 independent checks/two exact blocked-network reproductions
pass. Actual Pages **42817335682 attempt 1** / main guard **42817335689**
succeeded; artifact **13765632795** passes **995,748,414 payload /
998,328,320 tar bytes**, all 50 exact unqueried production paths and nine
production suites (AL67 desktop/mobile, MN84/4105, preserved MA307/NH37/
IL102/AK81/ME480/HI4/all51). Valid source requests were not overridden.
First deployment succeeded; its bounded same-artifact retry was skipped.
Keep native fields, old county IDs and withheld rates; never fill unsupported
early/returned modes with all-method counts. Do not repeat the successful
acquisition, preparation, packet, build or acceptance.
The source-mode review is separately published above. Its complete merged
inputs include reviewed D.C./PA/SD rows, unlike the preliminary export-only
audit. Do not repeat its successful freeze, preparation, packet, local build
or numerical verification. Actual native and production acceptance are verified.
Continue remaining observed county/precinct gaps from actual accepted view
evidence; do not infer a blank map just from a raw `maps_approved` field when
an independently reviewed contextual layer may already be displayed.

**Earlier accepted live: Minnesota native county and precinct follow-up.** Source
`7ff1c82` / immutable **440301764** preserves all 34 sufficient inputs in a
50,849,478-byte / 80-member full packet, with all 17 full assets and the external
native map anonymously verified before main. All local checks and 82,069
independent checks/two exact blocked-network reproductions pass. Actual Pages
**42811573387 attempt 1** / main guard **42811573411** succeeded; artifact
**13762990964** passes **995,727,090 payload / 998,307,840 tar bytes**, all 49
exact unqueried production paths and eight production browser suites
(MN84 desktop/mobile, preserved MA307/NH37/IL102/AK81/ME480/HI4/all51).
All 436 old full-download routes are intact. No production reference override;
first deployment succeeded and the bounded same-artifact retry was skipped.
Do not repeat acquisition, preparation, packet, build or accepted checks.
Supported scope: 84 complete counties, three partial counties, 4,079 reported
counts and 26 unknowns across 4,105 full native reference joins. Keep native
clocks/conflicts/denominators and Estimated Voters separate; no precinct rate.
The Alabama follow-up is separately live-verified above; do not repeat
its completed acquisition, preparation, packet, local build or offline checks.
Other whole-county and native precinct gaps remain open; source possession
is not nationwide completion.

**Earlier accepted live: all37 native ward references in four NH cities.** Source `128c867`
preserves every earlier count/feature and adds six direct state-published2022
ward references, without repairs, allocations or rates. Full17 PDFs/219 pages,
all160 sufficient inputs and every earlier184 archive member remain in the
98,854,240-byte /233-member complete packet. All213 tests/Astro/build, actual
NH desktop/mobile all-six-ward clicks/Methods/tabs/zoom/source guards/retry,
preservedMA307 andall51 navigation pass. Independent3,031checks/two exact
network-blocked five-generation reproductions pass, including16Python/16Node
tests each. Immutable **440231597** / all14 full assets were anonymously
verified before main. Actual Pages **42801350131 attempt1** / guard
**42801349742** succeeded; artifact **13756916795** passes **995,709,635 payload /
998,287,360 tar bytes**. All47 exact unqueried production files and NH37
desktop/mobile, preservedMA307, Illinois102, Alaska81, Maine480, Hawaii4 and
all51 browser suites pass; all436 full-download routes remain unchanged.
Deployment succeeded first try; its bounded same-artifact retry was skipped.
**Do not rerun successful acquisition, preparation, packet, build or acceptance.**
The already-held Minnesota follow-up is now separately live-verified above.
Nationwide precinct completeness remains open.

**Earlier accepted live: 307 direct Massachusetts reporting references.**
`f0156f8` retains every native count and uses all 32 original city-declared
Somerville polygons to close four former holds without clipping. Exact native
WKT, duplicate IDs and source metadata2023/2020 Census basis remain explicit,
not rounded EPSG2249 or certified2026 geometry. Boston275 and the reused
350 valid municipal shapes/Wayland hold are unchanged. The full
22,398,610-byte /146-member ZIP contains all84 sufficient inputs, four full
PDFs/648 pages, full cityZIP, all99,980 pairs and exact offline code.
Immutable **440187428** / all16 full assets were anonymously verified before
main. All211 affected tests/Astro/build/actual MA desktop-mobile four-join
clicks/navigation/Methods/zoom/source guards/retry/all51/NH31 and3,194
independent checks/two exact offline reproductions pass.
Actual Pages **42794958168 attempt 2** / main guard **42794958425** succeeded.
Artifact **13751979967** passes both caps: **995,458,357 payload /
998,031,360 tar bytes**. All45 exact unqueried production files and MA307
desktop/mobile, NH31, Illinois102, Alaska81, Maine480, Hawaii4 and all51 browser
suites pass. First file-sync timeout retained; failed-job-only recovery reused
the same verified artifact with no rebuild or redownload. **Do not repeat the
successful acquisition, package, build, release or production acceptance.**
The six separately qualified direct Dover references are now accepted above.
Nationwide precinct coverage
remains open; do not treat this two-city increment as statewide completion.

**Earlier accepted live: Massachusetts native local counts and references.**
`5432c4a` adds Boston/Somerville native counts, all 307 reporting rows and 303
unchanged reference joins. Four split-parent count joins stay table-only;
350 of 351 original municipal shapes are valid, with Wayland held unrepaired.
Distinct count fields, zero registers, source disagreements and status labels
remain literal; no unique-person count, county allocation or rate is inferred.
The complete 21,432,354-byte / 100-member ZIP contains four full PDFs / 648
pages, all 67 sufficient inputs and 99,484 pair decisions. Immutable
**440115869** / all 14 full assets were anonymously verified before main.
All 205 tests/build/local desktop/mobile/all51/preserved-NH31 checks and two
exact blocked-network reproductions pass. Actual Pages **42784448706 attempt 2**
/ main guard **42784448671** succeeded. Artifact **13748107256** passes both
caps: **995,165,787 payload / 997,734,400 tar bytes**. All 43 exact unqueried
production files and MA desktop/mobile, NH31, Illinois102, Alaska81, Maine480,
Hawaii4 and all51 browser suites pass. The first file-sync timeout is retained;
failed-job-only recovery reused the same verified artifact, with no rebuild or
redownload. **Do not repeat the successful package, build, release or acceptance.**
The four split-parent joins are resolved in the separate accepted source above.
Nationwide precinct coverage remains open,
and little Pages payload headroom remains.

**Earlier accepted live: four city sources and 31 mapped wards.** `a7cd4a5`
adds nine adopted Nashua ward references to Manchester's 12 and Concord's 10.
All earlier counts, source disagreements, separate federal-only counts and
436 complete-download routes are unchanged. Release **440041905** includes
the full 97,907,540-byte archive, 17 PDFs / 219 pages, 140 sufficient inputs
and every mapped/held decision; all 13 assets were verified before main.
Local tests/build/browser checks and two independent offline reproductions pass.
Pages **42773036449 attempt 1** / main guard **42773036375** succeeded.
Actual artifact **13742538594** passes **989,504,509 payload / 992,071,680 tar
bytes**; all 38 exact unqueried production files and NH31 desktop/mobile,
Illinois102, Alaska81, Maine480, Hawaii4 and all51 browser checks pass.
**Do not repeat the successful package, build, release or acceptance.**
Six Dover wards remain table-only; do not use keys, parcel allocation or
unsupported boundaries. Native precinct coverage nationwide remains open.
Massachusetts's independently city-published sources are now qualified in the
separate publication above. Its denied state statistics hub and absent provider
product remain stopped.

**Earlier accepted snapshot: four city sources and 22 wards:**
`d7e6664` adds ten direct Concord ward joins summing to printed19,234 while
preserving all242 source fields /37 ward rows /12 Manchester features.
The complete **97,239,222-byte /160-member** package has all17 PDFs /219 pages,
124 sufficient pins, all22 reference decisions,45 Concord pair decisions and
15 remaining ward holds. Immutable **440018547** / all12 full assets were
anonymously verified before main; source guard42769025074 passes.
All200 focused checks/Astro/build/local desktop/mobile/both-city selection/
zoom/resize/Methods/source guards/retry/all51 and934 independent checks/two
exact blocked-network three-generation reproductions pass. Current municipal
context, not certified2026 legal precincts; source counts/overlaps unchanged,
no rates or geographic allocation. Fresh Pages **42769170439 attempt1** /
main guard **42769170432** succeeded. Actual artifact **13740844615**
passes **989,278,818 payload /991,846,400 tar bytes** and all36 selected/exact
unqueried production files. Actual NH four-city/22-ward desktop/mobile,
both-city tab selection/zoom/resize/Methods/source guards/retry,
Illinois102/Alaska81/Maine480/Hawaii4/all51 production browsers pass.
All436 old complete routes remain. **Do not repeat this successful package,
source, build, release or production acceptance.**
That snapshot's nine Nashua holds are resolved in the separate 31-ward source
above; keep its original failed backend record and immutable release unchanged.

**Earlier accepted live: four New Hampshire cities and12 Manchester wards:**
`5fd7549` retains all four city sources and adds 12 native Manchester ward
totals on current official municipal context (2022 GIS / lines effective
December 21, 2021), not certified 2026 legal precincts. Other 25 ward rows
remain in tables; the default state view is still four-city context.
The complete **94,979,235-byte / 122-member** ZIP retains all16 PDFs /218 pages,
93 input pins, all242 prior fields/37 rows and every native count/reference/
overlap/hold decision. Immutable **439988155**, all11 assets anonymously
verified before main, is published. All198 tests, post-viewport-fix143UI/
Astro/build, actual desktop/mobile counts/zoom/resize/tab selection/Methods/
source guards/retry and finalall51 pass. Independent4,506checks / two exact
network-blocked reproductions verify all3,789 vertices and unchanged prior
queries. Fresh Pages **42763626040 attempt1** / main guard **42763626097**
succeeded. Actual artifact **13738453245** passes **989,164,442 payload /
991,733,760 tar bytes**, all34 selected and exact unqueried production files.
Actual NH four-city/12-ward desktop/mobile counts/zoom/resize/tab selection/
Methods/source guards/retry, Illinois102/Alaska81/Maine480/Hawaii4/all51
production browsers pass. All436 old complete routes remain unchanged.
**Do not repeat this successful package/build/release/acceptance.**
The earlier four-city-only failed run below remains historical; its website
outcome is now satisfied by this distinct combined publication, not an old retry.
Continue the 25 remaining already-held ward rows through separately qualified
current references; never substitute unqualified boundaries or infer rates.
Nationwide native precinct coverage remains open.

**Historical four-city-only deployment failure:** source `9b922c4`
adds already-acquired Nashua/Dover to the accepted Manchester/Concord view:
four cities, 37 table-only wards, 242 source fields and 255 unknown contextual
areas. The complete **93,099,445-byte / 91-member** package retains every
earlier value/original and all15 PDFs /217 pages, plus all28 accounting /
18 printed-basis /259 reference decisions. Immutable release `439947616`,
all ten assets anonymously verified before main, is published.
All192 tests/Astro/build/local desktop/mobile/source conflicts/native-date/
register definitions/mode exclusions/Methods/retry/all51, 1,006 independent
checks and two exact network-blocked reproductions pass. All four selected
context shapes are valid unrepaired/interior-disjoint. Main guard
`42756293648` passes. Actual artifact `13735453505` passes
**989,109,680 payload / 991,672,320 tar bytes** and 32 selected-file checks.
Pages `42756293558` failed three deployment-only attempts at its actual
ten-minute timeout, retaining the same successful build/artifact/native ZIP.
At that failure, exact unqueried public script/NH data still matched the
accepted two-city `452e4c9` version. **That run has no production acceptance;**
the later combined publication above is now live under its distinct source/run.
Retries are stopped; preserve the artifact/proofs. Do not repeat successful
sources, freezes, packages, builds or local tests for activity.

**Earlier accepted live: New Hampshire** source `452e4c9`
connects Manchester's 12 ward packets and Concord's native city report:
two city snapshots and 22 table-only wards on full 259-area 2024 municipality
context; 257 unknown areas remain unknown. Manchester's derived 38,562 sum
retains the 85-ballot Ward 7 discrepancy and separate federal-only 76.
Concord's native 19,234, school splits, opening/EDR/closing registers and source
percentages stay separate; all analysis rates remain null.
Complete 81,359,216-byte / 62-member package includes all 13 full PDFs,
107 source / 259 reference / 12 accounting / 11 printed-basis queries,
code/tests/results. All 188 tests, Astro/build, 778 independent checks,
two exact blocked-network reproductions, desktop/mobile counts/retry/Methods/
unsupported-mode exclusions and all51 navigation pass.
Immutable release `439928692`, all ten full assets anonymously verified
before main, is published. Pages `42752839549` attempt1 / main guard
`42752839324` succeeded; actual artifact `13734333285` passes
**989,103,993 payload / 991,662,080 tar bytes**. All **32 exact unqueried
production files**, NH desktop/mobile counts/22 wards/source conflicts/
unknown-area clearing/unsupported modes/Methods/false-reference retry,
Illinois102/Alaska81/Maine480/Hawaii4/all51 pass. All 436 old complete routes
remain. Do not repeat this successful acquisition, freeze, package, build,
publication or acceptance. Nationwide native precinct coverage remains open.

**Previous accepted increment:** Illinois `09eff27` adds
explicitly contextual activity for all 102 county-named source records per
mode, without whole-county or source-authority-territory claims. All six
city-named records remain separate and visible, never assigned or added into
counties. Native early/returned parents reconcile independently; no rates or
native election-ID qualification are inferred.
Complete immutable release `439900272` is 1,102,066 bytes / 19 members, with
all216source/all204reference/twoframe decisions, both originals, full unchanged
reference/code/tests/results. All eight assets were anonymously verified
before main. 2,814 independent checks/two exact EPERM-blocked reproductions,
182 affected tests/Astro/build/local desktop/mobile/both-mode102/sixcities/
Official exclusion/scope guards/Methods/retry/all51 pass. The retry fix restores
source selectors as well as geometry after a malformed frame.
Pages `42747433131` attempt1 / guard `42747433393` succeeded; actual native
artifact `13731489436` passes **989,037,557 payload / 991,600,640 tar bytes**.
All 30 exact unqueried production files, desktop/mobile/both-mode102 and six
city records, whole-county rejection/retry/selectors/Official exclusion/
Methods, Alaska81/Maine480/Hawaii4/all51 navigation pass. All 436 old complete
routes remain. Do not repeat this successful package/build/release/acceptance.

**Previous accepted increment:** Alaska `3bba8bb` connects 81 native
geographic House-unit counts / 38,672 `b` ballots to valid unrepaired official
26GENR app-reference shapes. All 402 shape decisions and 523 count records
remain; 321 topology holds, 120 pooled district units and one federal-overseas
unit are never repaired or allocated. This reference is not certified legal
geography and no full-election precinct turnout rate is inferred.
The complete 1,385,095-byte / 32-member supplement passes 10,055 independent
checks, two exact network-blocked reproductions, 176 affected JS/four Python
tests, Astro/build, desktop/mobile81 and all51 navigation. All 436 older
complete-download mappings remain exact. Immutable release439872282/all eight
assets were anonymously verified before main. Pages `42742241487` attempt2 and
guard `42742241464` succeeded. Actual artifact `13729439177` passes
**989,017,669 payload / 991,580,160 tar bytes**, 29 exact unqueried production
files, Alaska81 desktop/mobile/all values/source clocks/failure-retry,
Maine480/Hawaii4/all51 navigation. Deployment1 timed out in `syncing_files`;
only its failed deployment was retried, with the original artifact retained.
Do not repeat the successful build, archive, downloads or acceptance.

**Illinois source-scope qualification:** The held feed has 108 source regions per separate
early/returned mode: 102 county-named candidates and six city-named regions.
All source-category parents reconcile; cities are not automatically county
counts or assigned to a single county. Qualify an explicitly contextual
source-region display without whole-county claims, or independent source
hierarchy; keep every city record and all holds. The two official
ElectionAuthorities.aspx / ElectionAuthoritiesPrint.aspx routes returned403
on November10 and are stopped, with no alternate client/cache/mirror.
MA/NH provider responses are absent in this held snapshot; Alaska's provider
responses are state-only. Do not invent regional values from them.
County contest-only fallbacks remain where no qualified participation scope
exists; Illinois has explicitly limited source-region activity, Alaska has
the partial native precinct map, and New Hampshire's two-city integration
remains partial rather than statewide coverage.
Nationwide native precinct coverage remains open.

**Source work already completed for the current extension:** Nashua: 29 pages /
8,349,293 bytes, all nine wards' 36 native fields directly reviewed; retain
three source-accounting disagreements, literal red amendments and separate
federal-only counts. Dover: one page / 125,447 bytes, all 99 fields independently
parsed and visually checked; native 15,941 ballots / 22,456 source registrations,
including 1,484 Election Day registrations, with explicit percentage basis.
Its filename says2025 but the actual report identifies November3,2026.
The canonical official `www` page and declared file succeeded with normal TLS;
the failed bare-host certificate observation is retained, not overridden.
Registration-affiliation stocks are not ballot choice or group turnout.
The separate complete four-city package and local tested integration are
already finished as above; its three deployment failures are explicitly
recorded, not treated as live acceptance. Never alter/rebuild the frozen
releases or reacquire those successful PDFs.
Rochester's independently published official city news is reachable,
but its linked full-results page returned403 and stays stopped.
Worcester remains contest-only, not inferred ballots. Existing state-route
holds stay stopped; private discovery HTML/session state is excluded from
public packages. Nationwide native precinct coverage is open.

**Next active implementation: Manchester native ward reference.** An independent
worktree based on `9b922c4` avoids modifying the four-city acceptance snapshot.
The city-declared service's actual REST Ward layer is3, not WMS ordinal0;
complete native count/IDs and all12 aggregate polygons are held. No personal
official fields or old population attribute was requested. Current clerk
declaration and complete citywide map identify lines effective December21,2021;
the native GIS layer is `Wards_2022`. All3,789 vertices match the server's
geographic output; all12 single-ring polygons are valid without repair.
Six native boundary overlaps, at most16.6606 projected square metres
(2.65335e-6 of the smaller source ward area), remain explicit and unrepaired.
All12 literal ward count joins total38,562, retaining Ward7's85 discrepancy
and separate federal-only76; no denominator is inferred.
Ninety-three sufficient inputs are frozen once; four focused Python tests
pass. The 47,443-byte ward display gzip and additive source registry are
prepared locally, **not committed, UI-tested, packaged or live**. Finish
strict ward-reference guards/labels, browser acceptance, complete originals/
code/queries/results and authorized publication. Label current municipal
ward context, not newly certified2026 legal precincts; other25 source wards
remain table-only. Do not loop failed old deployments.

**Previous accepted increment:** Maine partial locality activity under `f6a9e98`.
Both modes retain all 584 source regions: 480 mapped and 104 native / 48
reference areas held per mode, on the full 528-area 2024 contextual reference.
Complete immutable release `439851515` includes every source/reference/frame
decision, originals, identity inputs and offline code/results. All eight assets,
174 tests, 11,438 independent checks and two blocked exact replays pass.
Pages `42738234318`, guard `42738234642`, artifact `13727918651` pass:
**988,975,450 payload / 991,528,960 tar bytes**. All 27 checked production files,
both-mode desktop/mobile/all values and holds/stale-detail/retry, CT169,
providerall61/HI4/WV priority/all51 pass. All 436 old complete routes remain.
Do not repeat this completed review/build/package/release/acceptance.

**Previous native increment:** Connecticut town reports under `4d26889` (numerical
source `5e8e75b`) expose all 169 native VV counts / 1,150,127, with the separate
Total excluded from the map sum. Immutable release `439819338`, all seven
assets, 169 tests, 1,460 independent checks and two exact offline replays pass.
Pages `42735904153`, guard `42735903986`, artifact `13727556269` pass:
**988,726,858 payload / 991,283,200 tar bytes**. All 25 checked production files,
CT169 desktop/mobile/raw cells/retry, all61 provider frames, HI4/WV priority
and all51 navigation pass. All 436 old complete-download routes survive.
Town boundaries remain explicitly contextual 2024, not certified 2026 precincts.

**Previous accepted batch:** provider `5fc4f81` connects held activity in
38 states: 61 provider frames / 4,621 source-county counts, with two stronger
native West Virginia modes retaining priority. Complete immutable release
`439800051` includes all 102 frame decisions, 6,371 regional queries, 79 raw
originals and 63 qualified frames in 39 states; seven assets were anonymously
verified before main. ZIP: 52,460,406 bytes / 144 members. 71,197 independent
checks, two exact network-blocked reproductions, 165 tests and Astro/build pass.
Pages `42727767147`, guard `42727766817`, artifact `13723313458` pass:
**988,580,213 payload / 991,129,600 tar bytes**. All 23 checked production files,
all 61 desktop/mobile frames, native HI4/WV priority, source retry and all51
geographic interactions pass. All 436 old complete-download routes remain.
Do not repeat this completed collection review/package/release/build/acceptance.

**Previous accepted native increment:** Hawaii source `56c6252` connects the four native
election administrations, with Maui including Kalawao, not five invented
Census-county totals. Complete release `439767310` has sufficient original
reports, all nine geographic decisions, 496 unchanged unit records, full
original/grouped reference inputs and offline code/results. All six full assets,
160 tests, two exact blocked-network reproductions and actual desktop/mobile/
source-retry/all-51 interactions pass. Pages `42721367937`, guard `42721367517`,
artifact `13721431268`: **988,250,714 payload / 990,781,440 tar bytes**.
All 18 checked production files and all 436 earlier complete routes pass.
Do not repeat this completed acquisition/review/package/deployment/acceptance.

**Accepted native source:** Connecticut `5e8e75b` and complete immutable
release `439819338` connect 169 native town VV counts / **1,150,127**, with the
separate Total never added again. All eight native columns balance; 13 blank
PR counters, EV/mode/printed cells and source statuses survive. Native election
108 identifies November 3, 2026; both 52337/52338 payloads remain unchanged.
Full held **2024 contextual municipality** shapes are not certified 2026
boundaries, nine county totals or 776 precinct observations. All analysis rates,
denominators and generic cast/unique claims remain withheld; other mode fields
are not assigned inferred definitions. Complete 175,231-byte / 23-member ZIP,
all seven anonymous assets, 1,460 independent checks, two blocked exact replays,
169 tests/Astro/build/local desktop/mobile+all51 pass.
Original Pages `42731735479` built successfully, then both its first deployment
and one deployment-only retry timed out during `syncing_files`. The original
artifact `13725048820` remains; neither failed watcher downloaded it.
`deploy-pages@v5` explicitly clamps 1,800,000 to 600,000 milliseconds; do not
repeat the mistaken longer-window assumption. Workflow-only successor `4d26889`
corrects that value without changing numerical inputs, CT code or its release.
The fresh `ct-native-supported-timeout-production-acceptance-01` completed
successfully and was read. Exact native artifact/caps/production acceptance is
recorded above; do not duplicate its successful build, download or checks.

**Accepted source:** Maine `f6a9e98` is live; immutable release
`439851515` has all eight complete assets anonymously verified before activation.
The 665,845-byte / 19-member ZIP preserves every source/reference/frame decision,
all sufficient held originals and exact offline code/results. 11,438 checks,
two network-blocked reproductions, 174 tests/Astro/build/local desktop/mobile
both modes/stale-detail clearing/retry/CT169/all51 pass. ONE
`maine-production-acceptance-01` completed successfully and was read. Exact
native artifact/caps/production acceptance is recorded above; do not duplicate
the successful artifact download or browser checks.

Maine's two 584-region provider frames each have
480 one-to-one matches to full held 2024 municipality shapes: 441 already-
qualified historical identity links and 39 unambiguous Twp/Plt aliases. No
historical voting counts/rates are transferred. Lincoln/Rangeley/Unity/
Washington town identities are explicit; their ambiguous Plt/Twp counterparts
stay held. Each mode retains **104 native regions / 48 reference areas held**.
Native source-category parent totals reconcile. The immutable input builder
has run once; complete 1,168 native / 1,056 reference / two mode decisions and
four focused tests pass. Adapter/renderer/strict-reference edits now
pass 25 focused tests and Astro with zero errors/warnings; a dedicated browser
check and complete-package script now pass locally and offline; the source
and complete release are published. Actual production acceptance has passed;
continue the remaining county/precinct gaps. This separately labeled partial local
activity layer may use only proved matches, retaining all original records and
holds; do not aggregate into counties or invent full coverage/native election
IDs. No new geometry acquisition is needed for those held inputs.

Preserve native dates, category `votes` and collector-versus-native election
context. Activity is not full-election turnout, certified ballots or unique
people. Do not add early/mail modes, replace native positive/zero/partial
snapshots, allocate state totals or promote held jurisdictions. Explicit
Official never substitutes provider data. Actual production default county audit finds
only **AK/IL/MA/NH contest fallbacks**; Maine now has partial locality activity,
not inferred county totals;
eleven former contest-only states have uniform source-activity counts.
Pursue these remaining scope-specific gaps using held inputs first. This does
not complete nationwide native precinct coverage.

**Next held Alaska review:** complete native 2026 app-shape delta decoding
produces all 402 topology decisions without new acquisition or repairs.
81 paths are valid as OGC polygons without repairs; 321 retain source
self-intersection/topology holds. All map approvals remain false until native
ring/display semantics and election-vintage qualifications are independently
checked. Reuse the already-reconciled 523 reporting-unit counts, including
402 geographic, 120 pooled district and one federal-overseas unit. Do not
repair source paths, allocate pooled/federal counts, infer rates or substitute
locator repairs just to force a map.

**Accepted live:** website `cb79d84` connects West Virginia's separate county
modes and all 64 Colorado returned-and-processed counts. Pages `42717017978`,
guard `42717018339` and native artifact `13717918487` pass. Actual payload is
**988,185,251 / tar 990,709,760 bytes**. All 16 checked production files match
the artifact; desktop/mobile native values, Methods/source recovery and all
51 geographic interactions pass. All 436 earlier complete routes remain.
The deployment sync timeout is resolved. Do not repeat these successful
acquisitions, packages, builds, releases or acceptance checks for activity.

Colorado's already-held original workbook now supports **all 64 county
returned-and-processed counts**. Complete release `439743253` includes the
original, seven worksheets' cells, all three native mode frames, full 2026 county
reference, code and results. Its 1,023,255-byte / 16-member ZIP, six full assets,
612 source checks, 402 further checks, two blocked-network reproductions,
156 tests and desktop/mobile native-value checks pass. No county rates,
cast-ballot relabeling or precinct coverage is inferred. Do not reacquire this
source or publish another research-only proposal instead of finishing the view.

West Virginia's complete **220 county/mode decisions** are now published in
immutable release `439728452`, targeting website source `d0371e8`. It preserves
three independent county ballot snapshots (52 held), separate **55-county early
and 55-county returned** frames, and 55 download-only request records.
All six complete assets, original workbook cells, 687 independent checks, two
blocked-network reproductions, 152 tests and local desktop/mobile/all-51
interactions pass. All-method counts are never replaced with early/returned
counts, modes are never added, and all rates remain withheld. Native Pages and
actual-production acceptance passed in the combined successor above; do not
declare nationwide completion. The five newly
denied county results products and the statewide challenge
remain stopped. Reuse these originals and the full source package, not another
county crawl or a repeat acquisition.

Continue the remaining county gaps using held inputs first. Hawaii's
administration integration is complete above; do not restart it or a completed
historical-control family. Delaware's held candidate JSON contains no native
participation fields. Its separate 41-House-district native turnout query is
already published, but those counts are not allocated to the three counties.

Indiana's complete numerical/source package is now immutable at release
`439670388`: all 93 original statistics rows, 92 county decisions, 24 independent
follow-ups and 103 Monroe reporting units. It supports **75 county counts /
17 held** and **83 current-reference mapped units / 20 geometry holds**.
Every original zero, literal measure, separate clock/status conflict and the
unchanged partial state subtotal survive; no rates or candidate substitutions.
The 28,598,360-byte / 133-member full archive, all eight assets, 4,425 independent
checks and two exact blocked-network reproductions are verified. Website
`9377b8c` is **live and production-verified**: Pages `42703763791`, native artifact
`13712737717`, actual payload **988,132,436 / tar 990,658,560 bytes**. Exact
unqueried production files, desktop/mobile native values/source recovery and all
51 county/precinct interactions pass. All 436 old complete routes remain.
Do not repeat this successful acquisition, package, deployment or acceptance.
Continue the 16 contest-only states, Maine and within-state gaps. West Virginia's
declared general-results product reaches robot verification and is stopped;
follow independently published county originals, not another client or state
survey/candidate allocation. Its separate historical-results page lacks a
2026 general link, but the elections index declares the challenged product.

The navigation repair is live at website `9513311`: state/year/measure
selections are retained, absent data is explicit and failed sources can be
retried. Website `2694065` then replaced contest-count fallbacks with explicit
native ballot parents for all **44 Idaho and 53 North Dakota counties**.
Idaho has 43 reviewed source-registration fractions; Twin Falls stays held.
North Dakota's 53 rates and denominators stay held. All 1,344 earlier
reporting-unit rows and their precinct holds survive. Both states use
separately hash-verified **2026 Census county references**, not older precincts.

The complete 97-query download includes every selected/held result, sufficient
originals, geometry and offline code. Original-workbook/API checks, two exact
reproductions, 131 tests and actual production desktop/mobile/native-value and
51-jurisdiction interaction audits pass. Pages `42663520237`, native artifact
`13696510311`: actual payload **983,878,341** / tar **986,388,480** bytes.
All old links, short Methods and 436 complete-download routes are preserved.

**Still not nationwide observed turnout:** source county observations now cover
31 states plus D.C. (some only one or two counties), including Maryland's separate
Cards Cast measure, Indiana's mixed labels, Colorado's returned/processed counts
West Virginia's separate source modes and Hawaii's four native reporting
administrations, with separate RI/VT municipalities.
This is not 31-state complete voter/ballot coverage.
Sixteen states retain explicitly labelled
contest-count fallbacks and Maine has no county layer. Mapped precinct
participation remains partial in seven states
(ID, ND, MN, MI, NM, VA, IN) plus D.C.
Website `a218d82` now exposes the already-held **523 Alaska / 496 Hawaii**
source-unit observations as selectable/searchable counts, without pretending
held boundaries or rates exist. Pages `42666789732` succeeded; exact live
script/index, desktop/mobile source checks and all 51 navigation checks pass.
Website `23f0a33` additionally exposes **1,763 Arizona / 2,768 Arkansas /
432 Wyoming** complete native CSV records. All 4,963 records and 83 missing ballot
totals survive; missing counts are not zeros and all rates/maps remain held.
Pages `42670805978`, native artifact `13699406690`: actual **984,124,912 payload /
986,644,480 tar bytes**. Exact production script/index, all 5,982 source-unit IDs,
desktop/mobile missing/zero/deeplink/download/retry checks and all 51 geographic
selections pass. The current map integration, website `965fbc2`, connects D.C.'s already-reviewed
144 native precinct ballot/registration records and official-app reference,
with provisional-source fractions and explicit older-reference provenance.
It also exposes Virginia's 710 existing reference joins as counts only. All 710
mapped ballot values independently match the native `ballotsCast` field,
including 260 where the distinct `voterTurnout` field differs. The basis text
names the `voterTurnout` object, not a substituted count. Reuse the unchanged
source/map package; retain all 1,819 exclusions and withhold all rates.
Both maps are accepted on actual production: every native value, desktop/mobile
sidebar/retry and all-state navigation check passes. Pages `42675737057`
succeeded; native artifact `13701385628` has **984,130,264 payload /
986,644,480 tar bytes**, with the exact scripts/pointer, complete new inputs,
old downloads and short Methods preserved. This supersedes the earlier D.C.
executions that failed inside GitHub before building.

**Whole-state 2026 participation is the current priority, not another navigation
or registration-frame exercise.** Real default-page state clicks reproduce the
remaining gap: Texas/New York/Michigan previously showed county candidate counts,
not participation. Passing navigation tests or drawing polygons is not coverage.

Website `51f8010` is live and connects the complete 24-county-equivalent Maryland
**Cards Cast** report, explicitly not qualified cast ballots or unique voters.
Every rate/denominator stays withheld; all 25 native county/state records and the
full original PDF survive in its complete 633,225-byte download. It also includes
the preserved Bay/Isabella explicit ballot parents and unchanged 63 source units;
the other 81 Michigan counties remain missing. Both complete archives, 2026 county
references, exact offline reproductions, 139 focused/page/context tests, four build
tests, Astro checks, desktop/mobile source values/retries and all 51 geographic
selections pass on actual production. Pages `42687510890` succeeded; actual native
artifact `13706930410` has 987,714,304 payload /990,238,720 tar bytes. Scripts, both
complete archives, generated MD/MI APIs and all 436 old full routes match the
verified deployment. The generated JSON is byte-identical across platforms;
only gzip's platform byte differs locally. Both bounded integrations are accepted,
not nationwide completion. Do not reacquire or repackage successful sources.

The complete Ohio 88-report attempt returned88 exact-route403s and no PDFs/counts.
Ohio/New York statewide roots and Michigan's dashboard also returned403, while
South Carolina's declared general-results link reaches a verification challenge.
All remain stopped; no alternative-client/cache/mirror promotion. The source-access
ledger preserves every query without pretending metadata are a numerical release.
Texas's candidate-table "Ballots Cast" and New York's governor-vote proxy remain
excluded. Continue distinct permitted whole-state participation publications or
held originals, starting with the remaining large gaps, then test actual integration
and publication. Do not allocate surveys, candidate votes or district totals.

Alaska's encoded portal geometry still has unresolved topology; Delaware's
41 district observations cannot be apportioned to counties. Keep Texas
registration-frame research paused; do not substitute another research release
or a repeated completed source campaign for this live geographic integration.

**Latest priority: 2026, then an audit.** The new statewide Civic demographic
package is published: 671 supported model shares across all 50 survey states,
with complete source/disclosure holds and explicit D.C. absence. Its existing
2026 Demographics integration is live at `5005b2e`; all 36 production browser
configurations and the [post-integration audit](docs/AUDIT.md) pass. Models
remain separate from reported ballots. Resume genuinely unresolved observed
demographic, denominator and election-year geography evidence, not this
completed calculation, publication, interface or audit.
Older 2002 selection is paused; do not restart completed historical batches.

**Reported already-voted profiles completed:** new use of the held LVB
reduction gives 124 disclosure-qualified profiles across 49 source states
(46 overall / 78 age), with all 306 decisions and 612 stage cells retained.
Native LVB5 is an Already voted response, not an administratively verified
ballot. Other/unresolved combines future intentions, nonintentions and
unknowns, NOT nonvoters/staying home. Field period/calibration unqualified;
no common-date early-vote curve, pooled/national profile or model joint.
Old parent masks, n100/n30, legacy marginal-difference and age-complement
guards retain 182 holds, including one extra whole-age-profile hold.
Sixteen tests, 20,712 checks and two exact offline reproductions pass;
complete safe inputs/code/tests/query/results published without private
fine cells. Ohio's distinct primary-certification release and Iowa's
primary-results index returned403 and remain stopped; no cached count
or denied body used. Native28, age study, old 1,530 model-query bytes and
website unchanged; broader 49 independent administrative gaps remain open.

**New same-age registration-frame scenario completed:** already-held SC
65-Up Female/Male/Unknown-gender cells give a complete derived 1,045,477
registration units, not a printed age parent. The accepted public Civic
SC 65+ group has 553 cases and native model classes 518/35. Its own
propensity transported to that stock yields 1,028,954.96 participant /
16,522.04 nonparticipant SOURCE UNITS, not observed voters or staying home.
Boundary labels match; population/status/field-period/age-clock
exchangeability stays UNVALIDATED. The November 2 report label is not a
known cutoff/clock/timezone. All 255 state/age decisions include 254 holds;
other states lack selected age inputs here, not a claim of world absence.
No CA 66+ substitution, bin splitting, unknown recovery, under-65 complement,
statewide probability allocation or local estimates. Fifteen tests,
1,963 checks and two exact offline reproductions pass; complete sufficient
inputs/code/tests/queries/results published. All 1,530 existing model
queries/native28/website unchanged; broader 49 independent gaps remain open.

**Maryland general-election references completed; native28:** exact declared
workbooks give 4,293,322 ACTIVE and 283,680 INACTIVE registrations as of
October 18, 2026, kept separate. The distinct unofficial PDF reports 2,079,801
Cards Cast / 4,293,322 Eligible Voters, 48.44%, run November 8 at 7:44 p.m.,
timezone unspecified; actual title includes MIB2. These are not certified
unique voters/ballots or complete canvass. All 350 stock cells, 25 card
references and 66 accounting rows reconcile; same-agency products are not
independent population validation. No participation-by-party joint or
precinct records. One unvalidated statewide ACTIVE-frame transport adds
a scenario without fitting to cards; all 50 other states / 51 prior
dispositions / 33 scenarios remain exact. Current native28 has 51 state/D.C.
rows, 52 dispositions and 34 scenarios, NOT 34 states. Fourteen tests,
4,006 checks and two exact offline reproductions pass; complete sufficient
inputs/code/tests/queries/results published. The stopped October monthly
PDF was not retried; an older web preview was not a numerical input.
Existing CPS/2026 models/website unchanged; broader 49 independent gaps open.

**Four-election, every-state CPS histories published:** newly acquired
2018/2020 originals add 1,734 group snapshots, extending the complete
query to3,468 rows across2018/2020/2022/2024. All1,734 accepted2022/2024
registered queries/rates remain exact. The1,734 same-type comparison
decisions preserve three registered and one citizen missing-endpoint
holds; arithmetic is not harmonized population or causal change.
Older1018-character records lack PRSUPINT; native-9 is not invented
noninterview status, and the2018literal question-date placeholder stays.
Unknown registration/voting and sparse diagnostics survive. Fifteen
tests,550,090 checks and two exact offline reproductions pass; complete
sufficient inputs/codebooks/code/tests/queries/results are published
without raw respondent identifiers. Native27/2026 models/website unchanged;
broader independent2026 demographic/precinct/population gaps remain open.

**2026 retrospective-response classifications published:** separate
nonpartisan package reuses held Civic joints for77 supported tables
(33 recalled2022House /44 recalled2024President), not77states.
All102 state/contest decisions /408cell queries /204conditional-rate
queries include25holds. Other/unresolved prior responses retain explicit
nonvote AND unknown together, never classified as prior nonvoters.
Current-state/source weights do not certify prior residence/population,
observed2026turnout or new/returning voters. Existing100current-parent
checks remain exact; no source reduction/model campaign rerun.
Fifteen tests,4,652checks and two exact offline reproductions pass;
complete sufficient safe inputs/code/tests/queries/results are published.
NYHomeNoJS returned403 and is stopped; no cached count promoted.
Native27, existing model outputs and website unchanged; broader gaps open.

**Every-state CPS registration-supported groups published:** new
PES1/PES2 joint analysis covers all 1,734 state/year/group queries for
2022/2024, with 1,731 conditional estimates, three empty frames and383
sparse registered-case flags. Routed voters and explicit registration-yes
responses define the source frame, not independently validated registry
membership. Unknown registration stays outside it; voting unknowns within
it stay in the full denominator. All 1,734 prior citizen-frame totals
remain exact. Fifteen tests, 234,228 checks and two exact offline
reproductions pass; complete sufficient inputs/code/tests/queries/results
are published without respondent identifiers or private fine cells.
No administrative population, 2026 projection, local allocation or new
rate/map/view. Louisiana's facts/parish routes yield context/unresolved
host only; Nevada's news route is200/challenge, NOT403/statistical input.
Current native27, website and broader49 independent evidence gaps unchanged.

**Mississippi multiyear frames completed as a separate package:** new
October2022/2024 reports extend the held2026 frame to three dated ACTIVE
stocks and three registration-stock comparisons, not turnout/retention.
Two separate historical CPS rounded CVAP marginal-ratio scenarios have
unvalidated date/status/registry transport; complements do not identify
reported nonvoters or unknown responses. Existing2026 Civic units are
reused exactly, with all three cross-year model comparisons held.
All nine year/source decisions, 246 county rows / 492 counts / 246
percentages survive. Nineteen tests, 4,433 independent checks and two
exact offline reproductions pass; complete sufficient originals/public
inputs/code/tests/queries/results are published. Native27's51state
decisions/51dispositions/33scenarios and website remain unchanged.
No new local/group allocation or rate/map/view; broader gaps stay open.

**Mississippi active-register frame integrated conditionally:** version27
adds October's derived all-82-county sum of 1,888,362 ACTIVE registrations,
not a printed statewide parent or qualified November population.
One unvalidated dated/status-specific frame scenario uses full Civic
weights; conditional units are not observed people or staying home.
All 328 factual cells / 164 counts / 82 percentages are preserved.
Mixed CVAP vintages and three percentages above100 remain context, never
turnout, a model denominator or evidence of illegal voting.
Fourteen tests, 2,384 checks and two exact offline reproductions pass;
the complete original/input/code/test/query/result package is published.
All fifty other state rows / fifty controls / 32 scenarios survive;
now 51 dispositions / 33 scenarios, not33states. No new rate/map/view.
New Hampshire's homepage403 is stopped; Illinois's declared totals page
is200/application error, not403. Neither yields numerical evidence or
global absence. Broader independent demographic/precinct gaps remain open.

**Indiana primary-context register integrated conditionally:** version26
adds its explicit 4,713,746 Registered Voters from the 2026 PRIMARY report,
not November election-time population or an inferred registration date.
One separate scenario transports the general Civic propensity to that
primary stock under unvalidated cross-election/frame assumptions.
Conditional units are not observed people or staying home. Native primary
807,059 Total Voters / 553,110 Election Day / 253,949 Absentee are context
only, never general ballots, model validation/calibration or a matched
residual. All 92 counties / 665 cells / 372 counts / 186 source percentages
are retained; 97 equations and all rounding diagnostics pass. Raw percentage
binary lexemes are preserved; voter counts stay exact. Thirteen tests,
6,164 checks and two exact offline reproductions pass. All fifty other
state rows, 48 controls and 31 scenarios survive; now 50 dispositions /
32 scenarios, not 32 states. Complete original/inputs/code/tests/queries/
results are published; no new rate/map/website view. Illinois's two
HTTP200 navigation pages remain unqualified numerical discovery, not403/
paid-only/global absence; no purchase, personal voter file or guessed report.
Earlier source holds/releases/models and the provider-frame package survive.

**Reported demographic-frame arithmetic published:** the new provider
package covers all 408 state/mode/dimension decisions and 511 group/held
rows, with 135 source-native counts / 32 demographic views in 11 states.
Percentages use each demographic response's own total, not a population
or larger mode denominator. All Unknown/Undesignated/native-bin labels
and twelve zeros survive. Twelve parent-total discrepancies remain
explicit; no residual-to-unknown imputation. Matching dates/totals do not
validate equivalent frames. Provider404s for AL/DC/MA/NH are source-specific
holds, not zero voting. These are partial provider count compositions,
NOT group turnout, accepted/cast/unique-person certification, survey
projection or independent official validation. All 376 other scope
decisions remain held. Twelve tests, 13,997 checks and two exact offline
reproductions pass; complete sufficient source inputs/code/tests/queries/
results are published. Existing captured reductions were reused without
new acquisition or collector rerun. Native controls25, all survey models,
source403 holds and website remain unchanged; broader gaps stay open.

**D.C. native references integrated without survey projection:** version25
adds September 30 registrations and four separate voting-mode reports.
All 13 pages / 20 factual grids / 4,517 raw slots / 1,515 count slots
preserve 23 unknowns and seven printed zeros. Printed ward headers, not
page order, identify all eight wards / 144 registration precincts.
Merged detention cells do not shift dates; blank mail-report days are
not filled or treated as cutoffs. The 326 complete equations reconcile;
16 remain incomplete. Twelve tests, 31,661 checks and two exact offline
reproductions pass. No cross-mode generic cast/unique-person sum,
received-to-cast promotion, residence-ward rate or matched September
denominator. D.C.'s Civic sample stays absent: no projected model or
extra conditional scenario. The prior 185,086 ballot / 457,371 register
reference, all 51 state rows, 43 controls and 31 scenarios survive
byte-identically; now 48 dispositions / 31 scenarios, not 31 states.
Complete permitted factual inputs/code/tests/queries/results are published;
no new website view. Michigan's statistics index and Tennessee's election
index returned403 and are stopped without alternate clients/caches/mirrors
or cached counts. Broader independent group/precinct evidence gaps remain.

**Alabama monthly active/combined frames integrated separately:** version24
adds October's 3,390,357 active and 3,853,181 combined registrations,
not November inferred from the URL directory. Exact cutoff day/clock/
timezone remain unknown. The overlapping frames are never added;
462,824 inactive registrations do not establish nonparticipation or
ineligibility. All ten month sheets / 15,400 slots / 14,280 count slots
preserve 2,293 blanks and 666 formula caches without execution or zero
filling. Independent readers agree; 911 complete equations reconcile,
1,339 remain incomplete. Ten tests, 164,529 checks and two exact offline
reproductions pass. All 51 prior state rows, 41 controls and 29 scenarios
remain byte-identical, including Alabama's existing election denominator/
count/rate/scenario. Two new conditional statewide source-register frames
are unvalidated, not observed turnout or staying home; no local/group
allocation, linked ballot residual, rate/map/website approval. Now 43
dispositions / 31 scenarios, not 31 states. The complete original/input/
code/test/query/result package is published; prior releases/holds survive.
Broader independent demographic participation and precinct gaps remain open.

**Same-type historical model arithmetic delivered:** the new public AP
comparison package retains all 6,426 decisions and computes 505 supported
state/group/pair contrasts, each with two separate native weight views.
Pairs are 2018-to-2022 midterms and 2020-to-2024 presidential elections.
Only already-public supported endpoints and exact native code/label
matches enter the arithmetic. Full denominators/unknown model masses
are retained; sex/gender and race contrasts remain held.
Ten tests, 183,662 checks and two exact offline reproductions pass.
This is not observed turnout change, validated model/population
equivalence, a fixed cohort, individual switching or a causal estimate.
No original reduction or old public campaign was rerun.
Complete prior public inputs/queries/code/tests/results are downloadable;
current controls23 and website remain unchanged. New MO registration-index
and OH aggregate-portal403 routes are stopped, with actual byte/hash
receipts, no cached counts or individual voter downloads. The new
automatic snapshot parent is preserved; broader native evidence gaps
remain open.

**Minnesota registered-only snapshot integrated:** version23 adds
3,927,036 Registered Voters as of the native November 2 table caption,
excluding the separate 94,621 preregistrants aged16/17. The current
table is not assigned the older linked workbook dates. All 87 counties /
267 cells / 176 counts and both separate population totals are verified
by independent parsers. Ten tests, 1,351 checks and two exact offline
reproductions pass. Conditional registered-only units remain unvalidated,
not observed participation, legal eligibility or election-time population.
All fifty other state rows, 40 prior controls and 28 scenarios survive;
now 41 dispositions / 29 scenarios. Prior partial MN results stay held.
A distinct MT results-export page returned200 with a visible TEST banner:
unqualified, no test count selected or modeled. Its separate denied
registration-index route remains stopped. Complete factual inputs/code/
tests/queries are downloadable. No new website view, ballots/residual,
rates/maps, group/local allocation or population validation.

**Idaho dated register integrated separately:** version22 adds the
official 2026-11 Total 1,056,803. The actual published selector values
and CSV template were followed, not guessed. All three original views /
44 counties / 35 legislative / two congressional districts preserve
609 raw cells and 504 count slots; 102 equations reconcile.
Ten tests, 3,051 independent checks and two exact offline reproductions
pass. The index's November 2 update is not a qualified registry cutoff,
clock or active-only status. Conditional registry units remain unvalidated.
The primary 731,980 ballot count and registration disagreement are not
repaired; its primary denominator/rate remain null. Only separate-scenario
availability changes in the state query. All fifty other states, 39 prior
controls and 27 scenarios survive; now 40 dispositions / 28 scenarios.
Complete originals/inputs/code/tests/queries are downloadable. No new
website view, matched ballot/model residual, local/group allocation or
observed-staying-home/population claim. Broader gaps remain open.

**Oregon monthly register integrated separately:** version21 adds the
native 3,112,307 monthly Total, prepared November 3, not a qualified
registration cutoff or active-only status. All seven pages / 2,220
slots retain 44 observed zeros and 74 percentages; 298 equations
reconcile. Ten tests, 9,907 independent checks and two exact offline
reproductions pass. Conditional monthly-register units remain unvalidated,
not observed participation/staying home. Every prior state row is
byte-identical; 37 prior controls and 26 scenarios survive, with
39 dispositions / 27 scenarios now available.
The distinct returned-envelope report's formal-analysis warning is
respected: held context only, no model/calibration use or cast substitute.
Legacy fine-cell zero-filling is not reused. Full originals/new views/
sufficient inputs/code/tests/queries are downloadable. No new website
view, matched group rates, population validation or local allocation.
Broader independent participation and precinct gaps remain open.

**Historical state-group models extended:** the new AP/NORC package
provides 1,603 supported non-overall state/year/group cells across
2018/2020/2022/2024, each with two separately labelled weight views.
All 12,138 query decisions and sparse/source/disclosure holds remain.
Group views are supported in 45/44/40/46 states, not all groups everywhere.
Fourteen tests, 243,257 new independent checks and two exact blocked
offline reproductions pass; all 2,114 positive-cell partitions are checked
with synchronized weight-stage masks. The successful original native
reductions/verification were reused, not repeated.
These are source-weighted registered-frame models, not administrative
turnout or validated populations. Native categories, 2018 inference caveat,
2022 DE/WV and absent-RACETH5 holds, and D.C. absence remain explicit.
No class-case support or design interval is fabricated. Complete permitted
inputs/code/tests/queries/prior AP package are downloadable; no new
website view. Version20 controls and the broader independent administrative
participation/precinct gaps remain open.

**Further registration-source holds:** direct acquisition of Iowa's
separately declared November registration PDF and preliminary participation
release returned403, as did Wisconsin's statistics page, Massachusetts's
distinct modern statistics hub and Kentucky's registration index.
All five routes are stopped without alternate clients/caches/mirrors,
guessed files or promotion of web-parsed counts. The six-observation
machine ledger also preserves Iowa's separate legacy-index404.
Actual body sizes/hashes are recorded where available; Wisconsin's
unexposed body fields remain null. Native numerical inputs were not
acquired, so version20 controls/estimates/complete downloads are unchanged.
Pursue genuinely distinct permitted products or already-held numerical
evidence; do not loop through these routes.

**Nebraska filtered registry report integrated:** version20 adds its
explicit 1,265,022 Grand Total, not estimated VEP or legal-eligibility
certification. Native processed November 1 / printed November 2 clocks
are distinct, not independently qualified registration cutoffs or live
updates; timezone, active/inactive status and filter criteria remain
unknown. All 93 counties / 752 count slots preserve 126 blanks without
zero filling or shifted columns. Twelve tests, 5,018 independent checks
and two exact offline reproductions pass. All 102 accounting checks
are evaluated; 29 complete equations reconcile, 73 remain incomplete.
The complete query has 51 state/D.C. rows, 37 dispositions and 26
conditional scenarios; fifty unaffected states, 36 prior controls and
25 prior scenarios survive. Conditional filtered registry units are
not observed participation/staying home; no ballots/residual, population
validation, rate/map, local/group allocation or new website view.
Full original/sufficient inputs/code/tests/queries are downloadable.
Montana's distinct registration index returned 403 and is stopped;
Nevada remains iframe-only unqualified discovery, not an actual 403
or acquired native numerical input. Broader independent demographic
participation and precinct-coverage gaps remain open.

**South Carolina registration workbook integrated:** version19 adds the
explicit overall state parent 3,470,220. November 2 is the declared report
label, not an embedded registration cutoff/clock; status/timezone remain
unknown. All nine views / 46 counties per view / 14,121 cells / 6,768
registration slots and 945 missing count cells are preserved without
zero filling or complement recovery. Ten tests, 87,960 independent checks
and two exact offline reproductions pass. All 2,588 accounting equations
were evaluated; fully observed ones reconcile and incomplete ones remain
incomplete. The complete query has 51 state/D.C. rows, 36 dispositions
and 25 conditional scenarios; all fifty unaffected states, 24 prior
frames and 35 controls survive. Native demographic margins describe
registration stocks, not participating voters or CPS/Civic-equivalent
groups. No group/local probability allocation, observed staying-home
claim, native ballots/residual or new rate/map/website view.
Full original/sufficient inputs/code/tests/queries are downloadable.
Successful acquisition and frozen independent snapshot were reused.

**West Virginia preliminary source reference integrated:** version18 adds
the agency's 463,912 ballots cast / 1,210,385 registered / printed38.33%
from its November 6 release. Publication is not the count or registration
cutoff; clocks/timezone remain unknown. Counts were preliminary before
canvass, not complete/certified/generic turnout. Early cast and absentee
received stay nonadditive; historical percentages remain unmatched context.
Ten tests, 199 independent checks and two exact offline reproductions pass.
The complete query has 51 state/D.C. rows, 35 dispositions and 24 conditional
scenarios; all fifty unaffected states, 23 prior frames and 34 controls
survive. Native-minus-model is not validation or observed staying home.
All permitted factual numerical inputs/code/tests/queries are downloadable;
full page prose/app code/contact details stay outside the release.
No new rate/map/website view.

**Kansas dated workbook frame integrated:** version17 adds the native
October 1 Grand Total 2,027,520. All four worksheets / 105 counties /
169 districts / four repeated state parents survive; the repeated
geographic margins are counted once, not as four populations. All
2,645 cells and 1,946 accounting slots retain 299 blank/empty values,
without zero filling, missing-party complements or formula execution.
Date-only cells do not establish a midnight clock. Ten tests, 24,725
independent checks and two exact offline reproductions pass.
The complete query has 51 state/D.C. rows, 34 control dispositions and
23 conditional frames; all fifty unaffected states, 22 prior frames
and 33 controls are preserved. Party affiliation is not votes;
active/inactive status and population transport remain unqualified.
No native ballots/residual, local allocation or new rate/map/website view.
Full original workbook, sufficient inputs, code, tests and queries are
downloadable. November/December index entries were unlinked, not guessed.

**Oklahoma/Pennsylvania source-registration frames integrated:** version16
adds two explicit native parents: Oklahoma 2,455,735, declared as of
November 1 with a separate printed clock / absent timezone; Pennsylvania
9,052,695, labelled for the November 3 general election but with registration
cutoff/time/timezone unknown. Do not turn the election label into a registry
date. All 144 counties, two state parents and 730 native count cells reconcile.
Ten tests, 3,021 independent checks and two exact offline reproductions pass.
The complete 51-state/D.C. query has 33 dispositions and 22 conditional
frames; all 49 unaffected state rows, twenty prior frames and 31 controls
survive. Party affiliation remains registration accounting, not votes;
active/inactive status and population transport are unqualified. Ballots/
residual, local allocation and new rate/map/website view remain withheld.
Both full originals, sufficient inputs, code, tests and numerical queries
are downloadable. Earlier access holds and releases remain intact.

**New Jersey dated total-registration frame integrated:** version15 adds
the native total 6,747,375 dated November 3, 2026. All 21 counties / 242
count cells and original party codes are preserved as registration
accounting, not votes. Active/inactive status and exact clock are
unspecified; election-day dating is not independent cohort/population
validation. Ten tests, 507 independent checks and two exact offline
reproductions pass. The complete query has 51 state/D.C. rows, 31 control
dispositions and twenty conditional frames; all fifty unaffected states,
nineteen prior frames and thirty controls survive. State ballots/residual
remain null, with no local allocation or new rate/map/website view.
New York's November workbook and Maryland's October PDF returned 403
on direct acquisition; both routes are stopped and no cached counts used.
Full successful native inputs, receipts, code, tests and queries are downloadable.

**Connecticut dated active-register frame integrated:** version14 adds the
native October 19 active-registration parent 2,255,397, not election-time
population or a replacement for partial results registrations. All 169 towns,
2,550 count cells, source literals and native arithmetic are preserved.
Separate results versions and thirteen zero-registration / fourteen
zero-voted towns remain held; zeros are not zero populations.
Eleven tests, 4,651 independent checks and two exact offline reproductions pass.
The complete 51-state/D.C. query now has thirty control dispositions and
nineteen conditional scenarios; all fifty unaffected states, eighteen prior
frames and 29 prior controls survive. Native statewide ballots/residual,
population validation, local/group allocation and new rate/map approval
remain withheld. Full native inputs, code, tests and numerical queries are
downloadable; no website view changed.

**Following registration-source screening:** Texas's November page and
Maine's separately advertised March active/inactive workbooks returned 403;
all three routes are stopped, without another client/cache/mirror or
search-snippet denominator. Louisiana's declared statewide link contains an
unresolved environment hostname and returned 502; no target was guessed.
These are source-access/link holds, not evidence that the underlying
populations are zero or that no data exist. Four observations are recorded
in the source ledger; complete version14 analyses/downloads are unchanged.

**Utah dated active-register frame integrated:** immutable `438718321`
adds the native November 2 active parent, not an election-time denominator
or a replacement for county-report registrations. Version13 has 51 state/D.C.
rows, 29 source-control disposition records and eighteen conditional frames.
Native arithmetic discrepancies, all ten state / 228 county affiliation rows,
29 county participation rows and all prior counting/denominator holds remain.
Eight tests, 197 independent checks and two exact offline reproductions pass;
all 50 unaffected states, seventeen prior frames and 28 prior controls survive.
Native statewide ballots/residual remain null; no party-vote inference,
population validation, new state rate/map or website view. Raw operational/
personnel worksheets remain excluded; complete permitted numerical inputs
and queries are downloadable.

**South Dakota derived complete-county frame integrated:** immutable
`438706606` adds a clearly labeled 66-county registration aggregate, not a
native statewide parent. Version12 has 51 state/D.C. rows, 28 source-control
disposition records and seventeen conditional frames. Each county is counted
once; repeated vote-center registrations, unqualified `CurrentDateTime`,
all 671 original unit bytes and 596 available / 75 held rate decisions remain
unchanged. Eight tests, 1,280 independent checks and two exact offline
reproductions pass; all 50 unaffected states, sixteen prior frames and 27
prior controls survive. Native statewide ballots/residual remain null; no
native parent, population validation, new state rate/map or website view.
This supersedes the older screening-only note without promoting a county
sum to a native statewide source field.

**Alaska native federal frame integrated:** immutable `438694717` adds
explicit federal ballots/registration parents, not candidate totals or
generalized statewide turnout. Version11 has 51 state/D.C. rows, 27
source-control disposition records and sixteen conditional frames. Federal
overseas/governor scope differences, uncertified 400/403 reporting, missing
timezone and all 523 reporting-unit bytes/quality holds remain intact.
Eight tests, 615 independent checks and two exact offline reproductions pass;
all 50 unaffected states, fifteen prior frames and 26 prior controls survive.
Generic cast-ballot/rate/map/final-RCV approval remains withheld. The native
contrast is not observed staying home or population validation. No new
acquisition, old candidate/CSV/geometry reduction or website view.

**Virginia registration-only frame integrated:** immutable `438683276`
adds the explicit native state registration parent, corroborated across all
133 localities without replacing the state ballot zero. Version10 has 51
state/D.C. rows, 26 source-control disposition records and fifteen conditional
frames; no observed statewide ballot reference is added. Every locality
clock/status, all 2,529 prior precinct rows and the 69 locality/House residual
scopes remain intact. Seven tests, 1,612 independent checks and two exact
offline reproductions pass; all 50 unaffected states, fourteen prior frames
and 25 prior controls survive. State ballots/turnout/residual stay analytically
null. No acquisition, old candidate/precinct/geometry reduction, population
validation or website view. Continue genuinely missing supported frames.

**Arizona registration-only frame integrated:** immutable `438672280`
adds the explicit native state registration parent without repairing its
inconsistent active/inactive components or statewide ballot zero. Version09
has 51 state/D.C. rows, 25 source-control disposition records and fourteen
conditional frames; the new record is not an observed statewide ballot
reference. All 15 county / 1,763 precinct rows and the missing virtual
observation remain intact. Seven tests, 295 independent checks and two exact
offline reproductions pass; all 50 unaffected states, thirteen prior frames
and 24 prior controls survive. Native state ballots/turnout/residual stay
analytically null. No new acquisition, old candidate/precinct reduction,
population validation or website view. Continue genuinely missing supported
frames, not this completed integration.

**Washington registration-only frame integrated:** immutable `438661685`
adds the held explicit state `totalVoters` parent, not a repaired state ballot
count. Version08 has 51 state/D.C. rows, 24 source-control disposition records
and thirteen conditional frames; the new record is registration-only, not an
observed statewide ballot reference. Literal state zero, missing analytic
state ballots/residual, 39 county / 9,588 unit rows and King's unallocated
ballots remain intact. Seven tests, 419 independent checks and two exact
offline reproductions pass; all 50 unaffected state rows, twelve prior frames
and 23 prior controls survive. Both denied routes remain stopped. No new
acquisition, completed native-unit reduction, population validation or website
view. Continue genuinely missing source frames, not this completed increment.

**Arkansas explicit parent frame integrated:** immutable `438650649` adds
the held native state/75-county registration parents, not a reconstruction
of incomplete precinct registrations. Version07 has all 51 state/D.C. rows,
23 controls and twelve conditional frames. All 2,768 leaf rows and their
1,108 missing registrations / 82 missing ballots remain unchanged.
Six tests, 579 independent checks and two exact offline reproductions pass;
all 50 unaffected states, eleven prior frames and 22 prior controls survive.
Unofficial partial reporting, register-definition and rate/map holds remain;
no observed demographic turnout, local allocation or website view is claimed.
The Washington index and distinct results product returned403 and remain
stopped. Continue other supported statewide sources, not retries or substitutes.

**Delaware held statewide frame integrated:** immutable `438634132` adds the
previously published separate ALL/41-district source to complete version06:
51 state/D.C. rows, 22 controls and eleven conditional frames. Missing turnout
clock/timezone, unapproved native rate/map/completion flags and separate
candidate context remain unchanged. Six tests, 327 independent checks and two
exact offline reproductions pass; all 50 unaffected state rows and ten prior
frames are preserved. No new source acquisition, candidate reconstruction,
population validation or website view. Do not repeat this completed increment.

**New Mexico native state reference complete:** immutable `438620865` adds
33 counties and 2,204 source precincts, independently reconciled and retained
in the complete 51-state query. Version05 now has 21 native controls and ten
conditional frames. All 50 unaffected states and nine previous scenarios are
preserved. Native sign-in/Votes Cast semantics, unofficial status, distinct
October30 registration snapshot and zero-denominator hold remain explicit.
Six tests, 9,018 independent checks and two exact offline reproductions pass.
No new website view or demographic/local survey allocation is claimed. Continue
genuinely missing state/group frames; do not repeat this completed acquisition,
reduction, reproduction or release.

**California registration corroboration complete:** immutable `438609932`
retains all 58 county/age/preregistration vectors and preserves every prior
state row and nine scenarios byte-identically. It adds dated native evidence,
not another estimate or a group turnout rate. Preregistration overlap and
incompatible age bins remain explicit; do not repeat the completed acquisition
or numerical/reproduction checks. Georgia's three new direct403 holds remain
stopped. Continue distinct supported whole-state sources, not alternate clients
or inferred denominators.

**Every state is the required scope, not Florida-only additions.** A complete
2022/2024 demographic package is now published for all 50 states plus D.C.
The state-selectable integration is live and exact-production verified at
`ca883d0`: choose Demographics, 2022 or 2024, then Geography.
Nationwide 2026 demographic and precinct coverage remains unfinished;
no state survey estimate is allocated to local geography.

**Methods/documentation increment complete:** the website's short estimation
overview and organized GitHub guides are published and exact-production verified.
Accepted website revision is `96d7257`; the earlier `5e11695` repair remains a
preserved baseline. Resume genuinely unresolved statewide/group denominator,
return-reconciliation and election-year geography evidence below. Do not repeat
the completed Methods build/publication or prior successful research packages.
The broader project remains open; the single 45-minute continuation stays active.

| Priority / task | Status | Required result |
|---|---|---|
| Utah dated native active-register parent | Complete numerical integration and fully verified research publication | Release `438718321`: native Totalactive1784255 dated11/02/2026, NOT election-timeR or county-report denominator substitute. ConditionalDATED ACTIVE1133689.62/650565.38 units under unvalidated exchangeability. Inactive314971/combinedtotal2099225 arithmeticdiscrepancy1 retained, not repaired. All10state/228county affiliationrows are registrationaccounting, notpartyvotes;29priorcounty participationbytes/26reports/19counted+18paired/sixholds+fourmissing/oldDavis/Wayne/backend-zero holds preserved. Version13: 51 rows, 29 source records, eighteen frames. Eighttests/197 independentchecks/two blocked exact reproductions pass; all50 unaffectedstates/seventeen priorframes/28controls intact. Native statewide ballots/residualNULL; no acquisition, old PDF/OCR/workbook reduction, denominator substitution, rate/map/population approval or website view. |
| South Dakota derived complete-county frame | Complete numerical integration and fully verified research publication | Release `438706606`: derived sum628563 from66 unique native countyVoters parents, NOT native statewide field; conditional296578.40/331984.60 units under unvalidated exchangeability. CountycalcVoterTurnout310298 diagnosticonly; native statewide ballots/residualNULL. Repeated registrations at12vote-center counties ignored; exact native IDs/literal suffixes matched. CurrentDateTime semantics/timezone unqualified, not updateclock. Original671unitgzipbytes/596available+75held rate decisions/duplicates preserved. Version12: 51 rows, 28 source records, seventeen frames. Eighttests/1280 independentchecks/two blocked exact reproductions pass; all50 unaffected states/sixteen priorframes/27controls intact. No native statewide parent, acquisition, old candidate/workbook/HTML reduction, new state rate/map/population approval or website view. |
| Held Alaska native federal parent | Complete numerical integration and fully verified research publication | Release `438694717`: b215906 native federal ballots/v605433 registered, not t213009 candidate selections. Conditional291012.21/314420.79 units and native-minus -75106.21 remain unvalidated source contrasts. Governor215776/604611 differs exactly federaloverseas130/822; no scopeblend. Native400/403 reporting, uncertified, timezoneabsent, schemaformat2024 not electionyear2026. All523 originalunit gzipbytes/402geo/120pooled/1federal and221accounting/63ballots>registration holds preserved. Version11: 51 rows, 27 disposition records, sixteen frames. Eighttests/615 independentchecks/two blocked exact reproductions pass; all50 unaffected states/fifteen priorframes/26controls intact. Genericcast/rate/map/finalRCV/population approval stays withheld; no acquisition or old candidate/CSV/geometry reduction. |
| Held Virginia registration-only parent | Complete numerical integration and fully verified research publication | Release `438683276`: explicit state totalVoters6494441, conditional units3762883.24/2731557.76 under unvalidated exchangeability. All133 locality/registration totals and native active+inactive components agree; definitions remain unqualified. State ballotsCast0 retained raw, selected statewide ballots/turnout/native-minus-model NULL; locality3593781 not substituted. All133 clocks/statuses and2529 priorprecinct rows preserved; precinct2798626 partial, all69 locality/House residual scopes unallocated. Version10: 51 rows, 26 disposition records, fifteen frames. Seven tests/1612 independent checks/two blocked exact reproductions pass; all50 unaffected states/fourteen prior frames/25 controls survive. No acquisition, old candidate/precinct/geometry reduction, rate/map/population approval or website view. |
| Held Arizona registration-only parent | Complete numerical integration and fully verified research publication | Release `438672280`: explicit state totalVoters4374827, conditional units2195821.90/2179005.10 under unvalidated exchangeability. Active/inactive components remain inconsistent; registration totals never repaired. State ballotsCast0 retained raw, selected statewide ballots/turnout/native-minus-model NULL; county2248900 not substituted. All15county/1763precinct CSV bytes and missing Mohave virtual observation intact. Version09: 51 rows, 25 disposition records, fourteen frames; no observed statewide ballot reference added. Seven tests/295 independent checks/two blocked exact reproductions pass; all50 unaffected states/thirteen prior frames/24 controls survive. No acquisition, old candidate/precinct reduction, rate/map/population approval or website view. |
| Held Washington registration-only parent | Complete numerical integration and fully verified research publication | Release `438661685`: explicit state totalVoters5170951, conditional units3431936.67/1739014.33 under unvalidated exchangeability. State ballotsCast0 retained raw, selected statewide ballots/turnout/native-minus-model NULL; county2266746 never substitutes. All39county/9588unit CSV bytes and King601199 unallocated ballots preserved. Version08: 51 rows, 24 disposition records, thirteen frames; one register-only record and no observed statewide ballot reference added. Seven tests/419 independent checks/two blocked exact reproductions pass; all50 unaffected states/twelve prior frames/23 controls survive. No new acquisition, old unit reduction, rate/map/population approval or website view. |
| Held Arkansas state/county parent frame | Complete numerical integration and fully verified research publication | Release `438650649`: explicit 1856404 registeredVoters / 893026 totalBallotsCast, all 75 county parents and unchanged 2768 precinct records. Version07: 51 state/D.C. rows, 23 controls, twelve conditional frames. Native v173 UTC clock and unofficial partial reporting retained; missing leaf fields never imputed. Conditional units are not observed staying home or validated populations. Six tests, 579 independent checks and two blocked exact reproductions pass; all 50 unaffected state rows, eleven prior frames and 22 prior controls preserved. No new acquisition, candidate reduction, rate/map approval or website view. |
| Held Delaware statewide register frame | Complete numerical integration and fully verified research publication | Release `438634132`: separate384862 BallotsCast/810407 RegVoters and all41 House districts, complete51-state query/22controls/11frames. Conditional397682.55/412724.45 units preserve unvalidated source-register exchangeability; no observed staying-home claim. Clock/timezone absent, native approvalsfalse, no countyallocation or candidateclock substitution. Six tests/327 independent checks/two blocked exact reproductions pass; all50 unaffectedstates/ten priorframes/21controls preserved. Existing native/candidate/survey verification reused, notrerun. |
| New Mexico native2026 participation | Complete numerical package; fully verified research publication | Release `438620865`: all 33county/2204precinct native counts, registered denominator1469718, nativeparticipants731209/49.75%; full51-state query,21controls/ten scenarios. Conditional units765694.90/704023.10 retain unvalidated exchangeability. The separate1462993 October30 register never repairs the election denominator; zeroR has no analyticrate. All50 unaffected rows/nine prior scenarios preserved; six tests/9018 independent checks/two blocked exact reproductions pass. No new websiteview, generic cast-ballot relabeling or cohort/population certification. |
| Native California 2026 register corroboration | Published and fully verified; estimates unchanged | Release `438609932`: all eight originals, 58 counties/separate totals, native age and overlapping preregistration frames; complete 51-state query. Six tests, 2,256 independent checks and two exact offline reproductions pass the 24-member ZIP. The 23,273,590 count matches the existing CA denominator; all nine scenarios remain byte-identical. No population/age transport, group turnout or new website view. Broader native evidence gaps remain. |
| 2026 statewide demographic models | Complete package, live interface and requested audit verified | Immutable `438581821`: 671 models / all 1,530 state/group decisions, 50 source states and explicit D.C. absence. Five tests, 28,496 independent checks and two exact offline reproductions pass. Website `5005b2e`, Pages `42534719520` and actual artifact `13638962850` pass all 36 production configurations; all 1,734 historical values and 436 complete routes survive. The post-integration audit adds 9,092 checks of exact fractions, held statistics, positive-cell complements and complete archives. No new source/runtime defect found; the legacy landing-checker baseline was corrected without runtime changes. Observed demographic turnout, population frames and nationwide precinct participation remain unresolved. Do not repeat this completed increment. |
| Every-state demographic participation | Complete historical package and live interface verified | Release `438552376`: all 51 jurisdictions in both 2022/2024; 1,734 state/year/group queries, 1,733 positive-source estimates and one absent Idaho group, all 11,906 source decisions, 5,202 nonresponse scenarios and 6,120 partitions. Seven full assets, 582,345 independent checks, six focused tests and two exact offline reproductions verify the 26,243,365-byte ZIP. Website `ca883d0` / Pages `42530121113` / native artifact `13637596097` passes all 30 production configurations and strict content/tar limits (981,301,627 / 983,808,000 bytes), preserving all old links, IDs, 436 complete routes and 106-word Methods. State filters retain national histories, native categories, full unknowns, sparse diagnostics and missing-not-zero. Do not rerun this completed increment; nationwide 2026 demographic/precinct evidence remains unresolved. |
| Extend statewide native registration frames: Florida | Published numerical package; complete reproducible code included | Version 04 / release `438515810` adds one Florida whole-state conditional scenario and a separate native participant/model comparison. Full query: 51 states/D.C., 20 controls, 14 selected references, nine scenarios; all 50 unaffected rows, 19 prior controls and eight scenarios identical. Native TOTAL 8,335,497 / 13,704,495; conditional model units 7,475,648.38 / 6,228,846.62 under unvalidated register exchangeability. Source clocks null, statewide flags blank, 60 provisional / 64 overseas county holds preserved; generic cast fields remain null for Florida. All nine full assets verified; 21 tests, 4,165 independent checks and two byte-identical offline reproductions pass the 23-member / 20,157,249-byte ZIP. No new source acquisition, demographic/local allocation, observed staying-home or website view. Broader denominator/geography gaps remain; do not repeat this completed numerical/publication work. |
| Short website Methods overview | Complete; exact-production verified | Live `96d7257`, Pages `42517487539`, artifact `13632291877`. A 106-word estimation overview links directly to GitHub methods; archive hidden by default. All 24 production modes, 51 targeted Node tests, four build tests and credential checks pass. Actual downloaded artifact content 981,248,921 / tar 983,756,800 bytes; all 3,107 old links, 263 IDs, 436 complete relocations and pinned data preserved. Governing `methods-overview-production-acceptance-01.json`. No new estimates or sources. |
| Organized GitHub methods | Complete; published and remotely verified | Concise README and current METHODOLOGY, separate data/reproduction guides, indexed source ledger, preserved package notes and original protocol; initial revision `4546524`. All 64 documentation links/anchors, reader/test names and 11 complete immutable download assets verified. Methods explain actual estimators and conditional assumptions; proposed/failed models stay explicit. Both old local HEADs/indices/unrelated files preserved. No need to repeat this documentation reorganization. |
| User-reported website navigation and missing-detail repair | Complete and exact-production verified | Live revision `5e11695`, Pages `42502356194`, artifact `13625184708`. Per-tab selections persist; Precincts uses loaded multistate coverage and retains NC specialization; missing participation detail exposes separate county candidate counts; Methods is grouped. All seven tab/failure/no-JS configurations, three fallback configurations, existing survey/landing checks, 62 outline checks and exact 9,718 TX / 4,105 MN precinct-value checks pass. All old links, IDs, full downloads and data remain. Do not repeat this completed repair; resume the held EAC historical controls below. |
| 1. Download Pushbuild national CSV snapshot | Acquired and byte-verified | Complete pinned archive and all 40 state CSVs held; proceed to candidate/count/geography controls. File presence is not county coverage. |
| 2. Acquire all declared Senate race files | Acquired | All 70 race responses plus national index, original comparison CSV and receipts held. No more duplicate acquisition is needed for this snapshot. |
| 3. Reconcile exact 2026 returns | Six identifier joins qualified and published; count/round gaps remain | All 34,492 native rows and original fields remain. The six missing county IDs now have corroborated reference IDs in separate columns, retaining native blanks. Of 23 additional named pairs, 22 counts agree and one difference remains with clocks. Original 7,165 equal/215 different cross-checks remain a separate baseline, not silently replaced. Four RI gaps resolve to an explicit 755-vote Overseas/Federal unit, not allocation. Of 234 civic candidate controls, 229 reconcile, four AK noncounty controls are held, and the ME 882-write-in gap remains. |
| 4. Build the actual 2024-to-2026 House panel | Exact source-count join computed, independently verified and published | Complete 3,152-county/5,192-fragment query, including all 2,639 positive pairs and 2,228 known-screen passes. Preserve all exclusions; same district labels do not establish matched boundaries. Next qualify remaining source/control and boundary exceptions and use the exact contest context alongside actual participation controls, not as measured turnout. |
| 5. Finish five-wave survey numerical outputs | Computed, selected packages published, Civic/AP views live and verified | Civic plus AP 2018/2020/2022/2024 tables exist. AP native verification covers 532,866 source and 12,024 aggregate rows, with 132,196 checks. Its selected public package has 602 rows and all 710 broad-query decisions, eight tests, 29,172 cached-selection/rate checks and byte-identical offline reproduction under two seeds. The historical view is live; every one of the 602 rows passed production checks. Preserve the 2018 qualifier, 2022 DE/WV holds and absent 2022 RACETH5. Do not repeat completed reductions or publication campaigns. |
| 6. Reconstruct the margin-change components | Civic computed and independently verified | Both 2024-President-to-modeled-2026-House and 2022-House-to-modeled-2026-House have switching, modeled nonparticipation, no-prior-contest-vote entry, other, unresolved and denominator components. All 714 separate demographic partitions reconcile. Do not call these original-coalition population or causal persuasion estimates. |
| 7. Tie returns and participation controls to estimates | Both held-source expansion increments verified and published | All 51 state/D.C. rows, 19 native observations, 13 selected state references and eight conditional registration-frame scenarios are persistent. VT and RI add scenarios after native-frame review; ID remains ballot-only and DC has no Civic sample. RI's declared parent registration is 794,266, not a repair of Federal-unit zero registration; its parent ballot zero is not statewide zero. MN remains partial, WY registration null, and HI's six-ballot discrepancy retained. AL/HI/NC/OR/RI have cast-ballot measure comparisons; CA/CO/VT retain other native numerator meanings. Sixteen tests, 1,953 new independent checks and two byte-identical offline reproductions passed, preserving the previous six scenarios and all 15 controls. Next extend supported historical matches and genuinely new whole-state controls, not these completed reductions. |
| 8. Integrate and verify supported estimates | Existing estimates preserved through verified UI repair | Latest accepted main `5e11695`, Pages `42502356194`, attempt 1, fresh artifact `13625184708`: uploaded/deployed identity and actual 981,247,039-byte payload/983,756,800-byte tar pass. All 3,103 prior links, 260 IDs and previous full assets remain; Methods and multistate Precincts are usable, with no added script URLs. Source-matched original survey views remain intact. Four intact archived snapshot relocations free space; all 432 previous full-download receipts remain in the new 436-file manifest. Governing receipt: `website-repair-production-acceptance-01.json`; earlier registration acceptance remains preserved. |
| 9. Close statewide historical/2026 holes | Direct Wyoming statewide reference published and live in version 02; broader coverage ongoing | Complete 255 state/year query, 434 study/weight comparisons, 18 selected references (15 qualified cast and three other measures), 16 conditional rows, 11 comparisons and 18 mode rows. The complete 25-observation ledger retains the original held Wyoming unit aggregate and Natrona +2 conflict, while separately selecting the explicit primary state PDF/workbook total 198,198. No R or geography is inferred. Ten historical/26 combined tests, 1,973 new independent checks and two byte-identical offline reproductions passed; all unaffected and modeled outputs remain unchanged. All 19 production browser modes pass for the updated source-selection view, with every old complete download retained. Do not repeat this completed increment; broader group denominators, histories and geography remain ongoing. |
| 10. Add additional source-supported precinct detail | Secondary to national/state work | Reuse existing Minnesota/Hawaii/Wyoming originals first; get missing whole-state releases/layouts rather than restarting county-by-county research. Local leads below are useful additions, not the critical path. |
| 11. Qualify remaining statewide registration frames | Wyoming's two declared reports and three supported scenarios published and live; broader frames ongoing | Complete 360 native county/state records, 105 accounting rows, 24 snapshot changes, two source comparisons, three separate AP/Civic whole-state conditional frames and 681 full survey dispositions are in immutable release `438053365`. Seven tests, 4,885 independent checks and two exact offline reproductions pass all 20 members/642,261-byte ZIP. Registers 297,639 (2022) / 281,219 (2026) do not fill election-time denominators; active/inactive and EDR inclusion are undeclared here. Native parties are accounting, not behavior. No county/precinct survey allocation. The folded view now passes all 24 production modes and four native direct-link configurations. Do not repeat this completed acquisition/reduction/publisher/build; continue genuinely missing state/group denominators. |
| 12. Extend historical controls with held EAC inputs | Complete, independently verified and published | Immutable `participation-eac-state-controls-20261108-01`, release `438401507`: complete 561 state/year grid, 15 native/held observations, ten selected references / nine qualified source-defined participation references, six Alaska AP frames, all 602 survey decisions and ten adjacent snapshot comparisons. Eleven original A-table registration joins match exact identities and frozen values. Ten focused tests, 11,326 independent checks and two blocked-network byte-identical reproductions pass all 21 members / 192,220,123-byte ZIP. All nine authenticated-draft and anonymous-public full assets match. Earlier Alaska rows, Maine UOCAVA-only, NH/RI unproved labels and Alaska 2024 highest-office proxy remain held; no harmonization, statewide unit summation or local survey allocation. Do not repeat this completed parse/reduction/reproduction/release or the huge workbook scan. No new website view is claimed. |
| 13. Extend historical demographic registration/participation frames | Held CPS increment computed, independently verified and published | Complete immutable CPS release `438418451`: all 28 originals; 3,203 native group-count rows (2000-2024), 2,573 percentage frames (31 elections, 1964-2024), 4,540 full workbook-row decisions, 3,792 nonresponse assignments, 2,407 same-election-type comparisons and all 602 AP frame decisions. All ten full assets match authenticated-draft and anonymous-public bytes. Nine tests, 221,990 independent checks and two byte-identical blocked-network reproductions pass all 43 members / 1,289,064-byte ZIP. Native margins, zero/N, merged unknowns and age/race/citizenship/education breaks remain. No population-scaled AP counts, observed staying home, local allocation or new website view. Do not rerun completed reductions or publication; extend genuinely missing native group/geographic frame evidence and independent source comparisons. |
| 14. Extend native historical state registration frames | Computed, independently verified and published | Immutable CPS state release `438432114`: all four original presidential/congressional voting/registration workbooks, 5,202 native cells, 2,754 complete state/year/population pairs (1972-2024), all 2,503 preserved voter observations, 2,550 same-election-type snapshots, 768 separate AP state diagnostics and all 1,204 query/frame decisions. Seven tests, 80,133 independent checks and two byte-identical blocked-network reproductions pass all 19 members / 368,608-byte ZIP. All nine full assets verified anonymously. Native early largest-state coverage, 153 absent citizen columns, unavailable N and pre-1996 citizenship breaks remain. No percentages-as-registration-counts, administrative validation or local allocation. Do not repeat this completed reader/reproduction/publication; continue genuinely missing native statewide/group denominator and geographic evidence. No new website view claimed. |

No delegated collector/reconstruction output is currently assumed complete.
The initial three jobs failed before execution and are being recovered directly;
do not wait for them or describe them as running.
Direct recovery has now produced the actual downloaded/reconciled/numerical
artifacts above; it is no longer waiting on a replacement agent.

The newest complete private outputs are `survey-reconstruction-all-states-20261108-01/`,
`national-house-comparison-20261108-02/`, and
`senate-cross-source-reconciliation-02/` in the active session artifact workspace.
The House `01` draft and initial Senate `01` queries are preserved; use the stated
successors. The tested portable Civic code is now maintained in the project;
disclosure-reviewed Civic aggregate delivery is now published as immutable release
`participation-civic-estimates-20261108-01`. Its integration into the existing
default-closed research view is now live and exact-production verified.
The corrected four-wave AP numerical outputs are
`ap-votecast-participation-estimates-05/`, with independent proof
`ap-votecast-four-wave-independent-verification-01.json`; earlier AP drafts are
preserved but are not the current verified schema.

AP's reviewed public package is versioned at
`data/ap-votecast-aggregates/20261108-01/`, with maintained
`scripts/ap_public_aggregates.py`. Its
[complete immutable AP download](https://github.com/hanshanley/margin_of_error/releases/tag/participation-ap-history-20261108-01)
contains 218 national and 384 whole-state overall rows. The 710 broad-query
dispositions retain 64 nonresponse/disclosure holds, 30 support holds,
10 absent-2022-RACETH5 queries and four DE/WV state holds. No private state
demographic cells or raw source records are exported. The support screen uses
total positive-weight cases (500 whole-state, 1,000 national), not a minimum
per modeled-outcome class, which the cached statistics do not contain.
It is not a precision or anonymity guarantee. All unknowns remain in the full
overall denominators. Native group labels, four separate weight frames and the
2018 47-state inference qualifier remain intact.

The exact House result is `house-exact-panel-20261108-03/`; `01` and `02`
are preserved predecessors. All seven numerical query files are byte-identical
to the independently verified `02` result; `03` adds the complete offline
reproduction interface. The full public download is
[immutable House release](https://github.com/hanshanley/margin_of_error/releases/tag/participation-house-exact-panel-20261108-01),
not a metadata-only inventory. `scripts/house_panel.py` preserves all 11,782
historical source rows (including six withheld), all 12,405 current county
candidate rows, 34 historical no-ballot records and all 1,418 current candidate
controls. Of those controls, 1,375 match arithmetically within the same source,
18 have differing located/district scopes, seven lack located county rows,
and 18 lack a matching provider district candidate. These are not independent
outcome validation. All affected county comparisons remain screened out.

The [complete Senate identifier package](https://github.com/hanshanley/margin_of_error/releases/tag/participation-senate-identifiers-20261108-01)
now qualifies all six source-missing county reference joins: Minnesota's
Lac qui Parle `27073`, Lake of the Woods `27077` and McLeod `27085`;
Montana's Lewis and Clark `30049`; Oklahoma's Le Flore `40079`; and
South Dakota's Oglala Lakota `46102`. This is a separate `resolved_fips` field,
not an invented native declaration. Original identifier/eligibility fields,
all 34,492 native rows and their votes/parties/clocks remain intact.
The 956,205-byte, 12-member ZIP includes all sufficient aggregate inputs,
complete queries, code and tests. Six tests, 69,225 independent checks and
two blocked-network, byte-identical offline reproductions passed.
The remaining single additional count difference is not reconciled away;
Maine write-ins, round qualifications and earlier source-count exceptions remain.

The [expanded conditional state-control package](https://github.com/hanshanley/margin_of_error/releases/tag/participation-state-controls-20261108-03)
is a 20,124,248-byte, 20-member ZIP plus all six full query/summary supplements.
Maintained `scripts/participation_controls.py` uses verified public Civic
aggregates, the frozen nationwide snapshot `20261108T023946Z`, the eight reviewed
2026 observations, UF initial estimates, exact state House context and the
already-held qualified Hawaii/Wyoming/Minnesota/Vermont/Idaho/Rhode Island/D.C.
source versions.
The eight `R*p`/`R*(1-p)` scenarios (AL/CA/CO/HI/NC/OR/RI/VT) explicitly assume
exchangeability of each state's survey propensity to that particular native
registered denominator. This is not validated; weight target/calibration and
field period remain unqualified. Source-defined, active, active-and-inactive,
eligible/pre-registered and native-undefined registration frames are not
harmonized. No independent outcome or original-coalition validation is claimed.
The source-weighted model's nonvoters are not administratively observed people
staying home; eligibility/death/migration stay null. Georgia's unqualified
registration total and North Dakota's unsupplied eligible denominator remain
null, not derived from UF VEP or a printed percentage.

Hawaii's declared statewide summary supplies 365,897 ballots and 853,399
registrations. Its 496 native units sum to 365,903 ballots; the six-ballot
difference, zero registrations and all precinct rate holds remain unrepaired.
Repeated statewide registration values across contests are never added.
Wyoming's 191,688 separate ballots reconcile across all 23 counties and 432
precincts; no registered denominator is supplied, and the Washakie candidate
category conflict remains. Minnesota's 4,105 native rows include only 2,490
reported flags and 15 ballot-mode discrepancies. Its 1,224,405 ballot sum and
3,986,420 registration-unit sum remain explicitly partial, not statewide
turnout or a state survey allocation target. No blocked endpoint or completed
font recovery was retried. The archive retains all sufficient public aggregate
inputs and original sources without acquisition session headers.

The next four-state increment retains all 247 Vermont municipalities, 986
Idaho units, 40 Rhode Island localities and 144 D.C. precincts. Vermont's
506,512 registrations support a conditional scenario, but its source-labeled
311,009 "Votes Cast" remain distinct from qualified cast ballots; all six
municipal rate holds and the 311,429 House accounting total remain.
Rhode Island's native parent `totalVoters` is explicitly 794,266 and equals
the sum of all locality registration fields. Use that parent denominator,
not inferred registration for its Federal unit (756 ballots, zero native
registration). All 39 municipalities plus that separate unit supply 364,082
ballots; the native parent ballot zero is not statewide zero. Its clock
differs from the older 755-vote Senate snapshot. Idaho's 731,980 separate
ballots cover 44 counties; Twin Falls registration (41,878 workbook vs 42,990
API), seven House/ballot-report differences and pooled-unit holds remain.
No state registration denominator is adopted. D.C.'s independently reconciled
185,086 ballots and 457,371 registrations do not create a Civic sample.

All seven version-03 assets were fully verified before and after immutable
publication. Sixteen tests and 1,953 new independent checks passed, including
preservation of the preceding six scenarios, 47 unaffected state rows and all
15 preceding controls. Two network/DNS/external-command blocked reproductions
matched every member and the complete ZIP. The initial and MN/HI/WY versions
remain immutable, with their earlier verification proofs intact. The new
outputs are published research downloads; no new website view, build or
deployment is claimed. Continue matched historical ballot/registration
controls from already-held sources alongside earlier-year demographic data;
the cumulative CES access hold is not a reason to stop the other work.

The [complete historical participation package](https://github.com/hanshanley/margin_of_error/releases/tag/participation-historical-controls-20261108-02)
is public and fully byte-verified, with maintained
`scripts/historical_participation_controls.py`. Hawaii historical native
ballots/registrations are 398,657/756,751 (2018), 579,784/832,466 (2020),
419,363/861,358 (2022) and 522,236/860,868 (2024). These reconcile separate
summaries and PDFs; registration definitions and voting-mode labels are not
silently harmonized. Wyoming's 198,198 native 2022 workbook sum remains held:
Natrona precinct/statewide 22,955 versus printed county 22,957. No registered
denominator or approved cast-ballot change is inferred from that held
aggregate. All 255 state/year
combinations remain in the query, so these selected histories do not imply
nationwide administrative coverage. AP and Civic remain separate source-
weighted model constructs, not a harmonized panel. The existing current
estimates are preserved. The compact administrative-history context is now
live and exact-production verified in the existing folded research section.
The completed source-resolution increment selects a **separate** Wyoming 2022
statewide reference: its original statewide ballot PDF and native summary
workbook both print 198,198, and their 23 county values match the native
precinct sums. The two-ballot Natrona county-print conflict and original held
aggregate stay intact; no registration or boundary approval is inferred.
The direct state observation is now selected in complete immutable version 02,
with both observations and every selection disposition in the 25-row ledger.
The updated context is live and exact-production verified, retaining all
first-version downloads rather than replacing them. Do not rerun this
successful build, publisher or acceptance campaign. The distinct 1978-2026
statistics package is also complete and published, but its pre-election
registration counts do not resolve missing election-time denominators.
Continue the genuinely missing, declared registration reports and supported
whole-state historical/group controls instead.

The accepted Pages tar has only 12,800 bytes of headroom under the strict
1,000,000,000-byte cap. A later automatic research snapshot has legitimately
advanced the underlying source repository; it was preserved in the House
source-only publication rather than reset. The next website increment must
measure its actual full build against current source context, keep large
complete downloads external and preserve every old route. The accepted Civic
artifact is not a size guarantee for a future build. The current website
workflow explicitly pins research source `792e3d`; the later automatic research
snapshot does not automatically change those staged website inputs. Preserve
that verified pin rather than changing it just because research main advanced.

## Reconciliation holes that must remain visible

- **Alaska:** statewide and state-House-district reporting is not county reporting.
  Never store statewide history as an apparently valid Anchorage county result.
- **Connecticut:** nine planning regions and the historical eight counties differ;
  the supplied combined builder duplicates some planning-region totals. Repair
  with actual same-geography inputs, not division/allocation of duplicated values.
- **Senate:** 2020-to-2026 regular same-seat comparison differs from Florida/Ohio
  special elections and from 2024-President-to-2026-Senate context.
- **Reporting hierarchy:** county, town and township rows can coexist. Select one
  valid reporting level per aggregation; retain all unused rows with reasons.
- **Missing identifiers:** keep missing FIPS as unresolved rather than inventing
  matches. Names alone do not prove geography or candidate identity.
- **Uncontested/independent/fusion/RCV:** preserve literal choices and rounds;
  do not force every contest into a uniform Democratic-versus-Republican race.
- **Source timing and dependence:** disagreement across snapshots is recorded,
  not overwritten. NYT/civic-derived secondary products are not independent checks.
- **Participation:** candidate votes, expected votes, returned envelopes, accepted
  ballots, counted ballots and credited voter histories are different measures.

## Survey estimation contract

Use the actual supplied files now, with their source-specific limitations:

1. Retain the full registered/source frame and all model-voter/nonvoter and
   unknown categories. A current-voter-only subset cannot estimate full-frame
   nonparticipation. Nonmissing intended choice is not proof of completed voting.
2. Keep recalled 2024 presidential nonvote distinct from no 2024 ballot,
   first-ever voting, first general election and new eligibility.
3. Use documented AP state/national weights and state exclusions. The 2018
   publisher reports electorate estimates for 47 states despite respondents in
   all 50; 2022 Delaware/West Virginia are national-only. Do not infer inference
   validity just from positive weight mass.
4. Civic `CHEP_WEIGHT` exploratory conditional/source-weighted results may proceed
   while its exact target/calibration/field-period metadata remain unresolved.
   Do not relabel pooled source estimates as nationally representative or the
   model's nonvoters as administratively measured people staying home.
5. Prior/current choices are actual joint questions, not products of unrelated
   marginals. Preserve routing, forced hypotheticals, unknowns, other choices
   and native disclosure codes. Do not fit the current electorate to its old
   partisan composition.
6. Normalize margin contributions correctly:
   `Delta(M/T) = mean(1/T)*Delta M + mean(M)*Delta(1/T)`.
   Keep the denominator term; do not divide raw-vote components by a margin-point
   swing or force all shares between zero and one hundred.
7. Raw survey weight units are not people. Any population bridge needs an explicit
   matched denominator and scaling assumption. Death, migration and eligibility
   components are unknown unless measured, not silent zeros.
8. Use separate source-native demographic dimensions first. Do not invent
   respondent county/precinct geocodes or allocate state survey estimates locally.

## Additional supplied sources to pursue, not forget

| Source / hole | Next action |
|---|---|
| MIT county presidential DOI `10.7910/DVN/VOQCHQ` | Recorded native denied route stays stopped. Keep this specific acquisition gap explicit; use distinct already held official/MEDSL sources where suitable, not a bypass. |
| CES cumulative DOI `10.7910/DVN/II2DB6` | Native metadata request returned HTTP 403 on November 8, 2026 at 03:54:39 UTC; exact route stopped. No dataset/guide acquired and no alternate-client/cache/mirror bypass. Qualification awaits permitted source access or supplied originals. Continue using already held CES common/panel inputs and distinct historical sources for their supported years. |
| 2026 CES | Record the actual published team delivery schedule and public-release status; do not wait for a future file before using Civic 2026 now. |
| ANES cumulative file | Separately supplied historical lead; review permitted native access and measurement/weight definitions. Earlier denied ANES route is not permission to bypass it. |
| Minnesota statewide precinct House + turnout + layout | Deduplicate against current saved MN packages; acquire only missing/new whole-state originals and reconcile precinct/counties/ballots separately from House votes. |
| Hawaii statewide `media.txt` | Reuse current/historical originals if already held; otherwise freeze complete native text and layout, preserving mail/in-person/ballot definitions. |
| Wyoming official statewide county reports | Reuse previously qualified reports and anomalies; acquire missing precinct returns only where genuinely new. |
| Wayne MI, King WA, San Mateo CA, Monroe FL | Recorded native download/portal leads; check existing originals and relevant releases first. Do not turn optional local detail into a nationwide bottleneck. |
| EAVS / state ballots / registration-history inputs | Statewide/bulk matched controls, original frames and completed histories; requests/access limits handled explicitly, not missing-as-zero. |

## Completion and publication rules

An increment is complete only after its intended output, not merely its source
inventory, is persistent and verified. Keep `SOURCES.md`, this queue and actual
query/manifests consistent. Completed successful source reductions are reused;
do not repeat huge checksums, fits, builds or browser campaigns just for activity.

Preserve all old complete downloads and immutable versions. Raw respondent/voter
records, IDs, private fine cells and individual scores remain private. Public
results need a complete permitted aggregate query/code/results package, not just
metadata. Large new packages stay on verified external immutable delivery rather
than breaking the website's strict actual payload and tar limits.

Preserve unrelated dirty work and the real Git index. Source documents alone
need no full website rebuild. UI changes require focused tests, existing checks,
build and exact live-source/browser acceptance before being called deployed.
