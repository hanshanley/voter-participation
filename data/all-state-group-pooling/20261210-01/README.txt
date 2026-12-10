ALL-STATE, ALL-SUPPORTED-GROUP PARTICIPATION IMPROVEMENTS

Open index.html after extracting the complete ZIP. The reader works offline.
It covers the country, all50states and D.C., with every one of34qualified
source-defined groups across age, race/Hispanic ethnicity, sex, education,
family income and religious affiliation:1,768complete reference estimates.
These are CONDITIONAL2026participation scenarios, not measured population rates.

ACTUAL IMPROVEMENTS
1. Learn persistent state/group departures from multiple historical elections,
   rather than rely on one noisy state/group prior. Use a national group anchor
   from the latest preceding SAME election type where available. For2026 this
   is2022; earlier2018/2020/2022/2024state deviations can contribute to the
   regularized residual. Opposite-type history receives half weight.
2. Select CPS methods ONLY on rolling2020/2022targets using preceding data,
   supplied state totals and LAGGED group composition. The2024target group
   composition is not supplied in the primary comparison. All2024outcomes had
   already been inspected before this work: later results are exploratory,
   not a fresh confirmatory forecast or independent population validation.
3. Give every national-positive source category an explicit modeled state
   reference share, even at local sample zero, through25national pseudo-cases.
   Observed reference n0 remains0 and is flagged. All75such state cells and
   seven formerly partial national groups now have conditional modeled outputs:
  82more calculations than the prior1,686selected rows, NOT82new observations.
4. National group estimates sum all51state/DCmodels. There are no partial-US
   sums labeled national. No religion is inferred for an individual or assigned
   from a precinct majority. No state estimate is spread onto precinct polygons.
5. Expand uncertainty STRESS:107,536complete scenario rows vary models,
   unknown participation by group, reference/prior year, reference borrowing,
   population, ballot benchmark and contrast. Exact aggregate-compatible feasible
   limits remain separate. Neither range is a confidence interval or complete
   source/model uncertainty; many exact feasible limits still cover0-100%.

EXPLORATORY2024COMPARISON, NOT USED FOR SELECTION
State-macro MAE in percentage points on common n>=100cells, with lagged
composition and target state totals supplied. National and temporal methods
share the same election-type-specific anchor/reference rules:
Dimension        Shared national pattern   Historically selected method
Age                                2.742                         2.667
Race/Hispanic                      2.373                         2.199
Sex                                0.935                         0.909
Education                          2.295                         2.127
Family income                      3.473                         3.473
Religion                           5.465                         5.465

Selection retained national for income; no more complicated model is forced
where earlier episodes do not justify it. Religion also retains national as its
primary because only2022/24common-content validated/post-wave years are held.
Religion temporal variants remain sensitivity, not a winner selected on2024.

Individual states/groups do NOT all improve. Against the shared national
baseline, supported state-macro error improves in31/51age,27/51race,29/51sex
and28/51education cases; the others worsen. Income is unchanged in51/51,
religion in37/37evaluable states. The complete306-row state comparison ledger
retains all14religion states without an n100target group as unavailable
evaluation, NOTzero error. Race's worst supported error increases to13.22pp
versus10.79for the latest-pooled500diagnostic, despite a better average.
Do not compare this table directly with older oracle-composition backtests as
if only the model changed. Every baseline and negative result is downloadable.

MODEL AND SOURCE DEFINITIONS
Methods selected on historical2020/2022state-macro losses:
age temporal-2000-h4; race temporal-100-h4; sex temporal-2000-h4;
education temporal-500-hinf; income national; religion national.

For each historical state/group year, smooth probabilities with half a
pseudo-positive and half a pseudo-negative in weight-concentration support
units. Subtract the same year's national group logit, accumulate effective-
support/recency/election-type-weighted residuals, and regularize toward zero
with the declared penalty. h4is a4year half-life; hinf has no time decay.
Add the resulting residual to the national anchor logit, then calibrate a
common state offset to the supplied ballot total. Weight concentration and
summed historical evidence are NOTsurvey-design n or independent respondents.
The explicit protocol, all35CPSselection candidate losses,69,768rolling
predictions and1,152score rows are included. n1/30/100/200screens all survive;
no requirement selects on both yes/no support. Source definitions are not pooled.

Reference share = (state reference n * local weighted share +
                  25 * national weighted share) / (state reference n +25).
This is hypothetical population borrowing, not measured local population.
Every selected row gives2024reference cases, actual prior-anchor cases,
reference borrowing, temporal support/local residual weight and source-zero
status. Current2026state denominators are frozen2024CPS civilian citizen totals,
not legalVEP. Religion's citizen-filtered adult CEScomposition remains a
hypothetical bridge to that total, not a qualified religious citizen census.
No currently absent national source category is invented. Existing finer
CESincome categories and older histories remain in earlier unchanged releases;
five CPSincome bins are not secretly split into unsupported narrower bins.

UNKNOWN RESPONSES AND UNCERTAINTY
The lower historical rule keeps yes/full source weight, not confirmed abstention
for unknown respondents. MARuses positive/(positive+nonvote), with unresolved
cases assigned the same within-group rate only as an assumption. Upper and
group-specific assignments0/.25/.5/.75/1are separate stresses. The expanded
state median widths are about16.07ppage,20.64race,11.00sex,20.21education,
15.25income and28.15religion, not empirical CIs. Unknown history, post-wave
nonresponse, survey errors, income allocation, current population changes,
matching error and model transport remain. No replicate weights were acquired,
no denied source retried and no design intervals fabricated.

VERIFICATION AND USE
An independent implementation imports neither new model nor audit producer.
It verifies every rolling historical/current scenario, temporal prior, selection,
score and state/national sum:915,091checks. All1,768reader rows were checked
at390/1280px, with no overflow/page errors/automatic external requests; the
phone income and desktop/phone religion views were visually inspected.
Natural income/education/source-religion ordering avoids lexical-dollar order.
Seven focused new tests and35coupled statistical tests pass. A near-boundary
backtest reconstruction issue was fixed before publication, preserving the
calibrator's probabilities rather than retransforming them through clipped
logits; a regression covers it. Latest-year diagnostic priors carry their
actual2024source-year labels, not the primary2022anchor label.

REPRODUCE, CPython3.12+STANDARDLIB
  python3 reproduce.py
This verifies complete member checksums, blocks network/DNS/child operations,
runs seven focused tests, reproduces all seven numerical files and rebuilds
the exact offline reader. It starts from the entire original repaired aggregate
packet, not privately held raw respondents or a repeated native extraction.
All six complete new CSVquery sets are also supplied separately as gzip assets.

SOURCES AND PRESERVATION
CPS U.S.Census Bureau November2018/2020/2022/2024; CEScommon2022release4
doi10.7910/DVN/PR4L8P and2024release9 doi10.7910/DVN/X11EP6, CC0 metadata/data;
UF Election Lab/MichaelMcDonald retained2026v0.3ballot benchmarks collected
December9, CC BY4.0. Full original source/weight/frame qualifications and
government codebooks are inside the original repaired archive nested here.
No raw respondent records/private fine cells/personal labels are exported.
The complete December10repair and audit releases remain byte-identical.
The live website remains the prior conditional product; this is a separately
versioned research successor and offline reader, not a silently changed live
default or a new claim of observed2026demographic turnout.
