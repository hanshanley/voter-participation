DEMOGRAPHIC PARTICIPATION: SOURCE AND ESTIMATION REPAIR

Participation, not candidate choice. Country, all 50 states and D.C.
Research successor to the December 9 scenarios and December 10 statistical audit.
The original releases and live website are unchanged; this is a separately
versioned corrected research analysis, not a secretly replaced production model.

WHAT CHANGED

1. Family income now comes from CPS itself, paired with the same respondents'
   voting answers and civilian adult-citizen denominator. The old income model
   used CES survey composition as a hypothetical CPS population. Four historical
   election files (2018, 2020, 2022, 2024) support five prespecified nominal-income
   groups. These are family incomes, NOT household incomes. HEFAMINC occupies
   positions 39-40; its native allocation code is retained. Census explicitly
   cautions that approximately 20 percent of income values are allocated/imputed.
   Bins are not fixed purchasing-power or same-person cohorts.

2. CPS pooling is selected using ONLY 2018->2022, before the new 2024 income
   outcomes were calculated. Five candidate prior methods are retained. The
   selected methods are national group patterns for age, sex and income;
   pooling strength 500 for race/Hispanic ethnicity and education. Pooling uses
   group weight-concentration support, not a claimed survey-design sample size.
   No 2026 partisan return or 2024 group error selects the winner.

3. Religion uses the richer held CES common-content files: direct citizenship,
   survey state, adult commonweight reference composition, commonpostweight for
   post-wave outcomes, and actual validated-record fields. Recorded nonvote,
   assumed self-reported nonvote and unresolved history are distinguished.
   Unmatched claimed voters and contradictory nonregistration/voting reports
   stay unknown. Native Stata metadata qualifies the numeric codes; the guide's
   visibly displaced frequency-table counts are NOT used as a code-label map.
   National-pattern religion allocation is a disclosed post-audit design choice,
   not a newly selected winner or an untouched confirmatory test.

4. An independent public religion population source is actually captured:
   Pew's 2023-24 Religious Landscape Study public report embeds 261 composition
   cells for 87 geographies, including every state, D.C. and the country.
   All three broad percentages are retained, including zeros and unshown or
   rounding differences. These are ADULT affiliation shares, not fine-faith
   citizen denominators or turnout. No account-gated respondent data were used,
   and CES/Pew categories are not silently harmonized.

NEW CHECK, NOT A 2026 FORECAST TEST

This check supplies the target state's total and group composition, then hides
target group outcomes. Primary error is the average across states of each state's
average group absolute error; group inclusion uses total raw n>=100, NEVER a
requirement for both yes and no counts. Support is not precision certification.

2022->2024 CPS source-frame errors, percentage points:
Dimension       Fixed weak pooling 25     Historically selected     Cells/States
Age                         4.210                     3.398             187/51
Race/Hispanic                2.669                     2.312             103/51
Sex                         1.190                     1.139             102/51
Education                   2.736                     2.373             164/51
Family income               4.316                     3.537             245/51

The 2024 CPS income joint outcomes are a genuinely new target for this repair.
Other 2024 dimensions had already been inspected during the earlier audit and
remain exploratory diagnostic reuse. Additional 2020->2024 results and every
candidate, tiny positive target and support decision are included, not selected
away. Two comparisons with the same 2024 target are not independent replications.
The fixed-25 comparison here uses effective support and new matched inputs;
it is NOT a byte-for-byte reconstruction of the entire older model. Income
scores cannot be directly compared with old CES income scores/categories.

2024 NATIONAL CPS REPORTED-VOTING SHARES
Under $30,000: 48.849%; $30,000-$49,999: 56.340%; $50,000-$99,999: 65.642%;
$100,000-$149,999: 71.104%; $150,000 or more: 75.918%.
These are source-weighted yes/full citizen-denominator estimates. Unknown voting
weight remains 12.46-17.49% across these groups; it is not confirmed abstention.
The complete source table also supplies respondent-only/MAR and upper endpoints.
Survey nonresponse, income allocation and survey-design error are not eliminated.

RELIGION REMAINS ESPECIALLY UNCERTAIN

CES citizen post-wave unknown-history weight is 16.97% in 2022 and 25.68% in
2024. The 2024 record/self-report lower classification is 60.41%, compared with
81.28% when unresolved records are excluded under an additional MAR assumption.
Neither is an unconditional, independently validated population turnout rate.
On the new 2022->2024 classification check, national-pattern state-macro error is
5.447 pp versus 6.286 for weak pooling, but n>=100 support covers only 132 cells
in 37 states. All source cells and missing reference decisions remain available.
Post-wave attrition, voter-file errors, citizenship response, national adult
weights and religion-population correspondence remain genuine limitations.

2026 CONDITIONAL OUTPUTS

25,290 deterministic scenarios, 1,686 selected provisional allocations and
1,768 country/state/group decisions are included across the six dimensions.
Source sample-zero religious references yield explicit unavailable decisions,
not zero population or recovered private cells. Country allocations sum states,
not rates, and require every state/DC. Seven incomplete country religion groups
are explicitly held; all 105 method/rule partial sums survive in a separate
PARTIAL-US query with exact missing-state lists, never a false national estimate.
Frozen 2024 CPS citizen totals are hypothetical 2026 frames; every
state/dimension allocation reconciles to the retained UF ballot benchmark.

All five prior methods and three unknown rules are retained. This deliberately
limited 15-setting stress is NOT a confidence interval, complete uncertainty,
or replacement for the older archive's broader assumption grid. Exact state-total
feasible limits are supplied separately and can remain 0-100%. The lower-rule
reference is a historical reported/classified-pattern assumption, NOT evidence
that unresolved people stayed home. No group rate is declared measured 2026
turnout; no source is allocated to precinct polygons or personal religious labels.

WHAT COULD NOT BE FIXED WITH PRESENT INPUTS

Official CPS person replicate weights/layouts are declared but source-stopped;
the new Census replicate landing returned 403. No denied route, alternate format
or mirror was retried. Kish diagnostics do not replace replicate-design variance,
so no design confidence intervals are fabricated. ACS 2025 PUMS is a candidate
whose actual release/download was not acquired or qualified here, not a presumed
available input. Fine religious citizen populations and independently validated
2026 demographic outcomes remain unresolved; current group participation cannot
be identified from one statewide ballot total alone.

SOURCES AND REPRODUCTION

CPS: U.S. Census Bureau November 2018/2020/2022/2024 public-use files and complete
native codebooks. CES: Cooperative Election Study common content, 2022 release4
doi:10.7910/DVN/PR4L8P and 2024 release9 doi:10.7910/DVN/X11EP6, CC0 metadata/data.
Pew Research Center, https://www.pewresearch.org/religious-landscape-study/ .
UF Election Lab/Michael McDonald, retained 2026 v0.3 collected December 9,
CC BY 4.0; full qualified original frame and literal status fields are included.

The ZIP contains COMPLETE broad sufficient inputs, every numerical query, native
CPS codebooks, selection protocol/freeze, exact source/tests and source decisions.
Raw respondent records and copyrighted publisher applications/guides stay private.
The numerical public replay starts from complete broad sufficient statistics,
NOT an asserted native-record re-extraction. Private independent readers checked
all four CPS income sources, both CES sources and all 4,590 conditional vectors:
129,090 checks, using a distinct multiplicative-odds solver, not the estimator.

Extract the entire ZIP. With CPython 3.12 or newer, run:
  python3 reproduce.py
This verifies every member, runs seven focused tests and reproduces all eight
numerical outputs byte-for-byte with network/DNS/child operations blocked.
Native extraction functions/CLI are also supplied for authorized holders of the
original survey files, with explicit original SHA256 checks and no network calls.
