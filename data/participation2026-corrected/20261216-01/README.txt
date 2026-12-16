CORRECTED 2026 GROUP PARTICIPATION: MATCHED DENOMINATOR AND EVIDENCE TIERS

This release corrects two logical problems in the 2026 conditional group
participation estimates (34 groups x 50 states, D.C. and the country). It does
not refit any model, acquire new sources or replace an older download.

1. MATCHED DENOMINATOR
The earlier estimates calibrated group rates to UF 2026 ballots but divided by
a 2024 CPS civilian adult-citizen population. Those are different universes:
the state frames summed to 236,138,219 people, while UF's own 2026 eligible
population (VEP) for the same 51 states is 249,372,732. Rates in 50 of the
51 jurisdictions were inflated; Arkansas's were slightly understated. The
model now uses each state's UF 2026 VEP, the same
source as the ballots, with unchanged modeled group shares. The implied
overall rate is 49.25%, UF's state-frame rate.

Country estimate        Previous     Corrected
Ages 18-24                 27.8%         25.4%
Ages 25-44                 44.3%         41.4%
Ages 45-64                 57.9%         55.0%
Ages 65+                   66.3%         63.7%
Female / Male          52.8/51.1     50.1/48.4

State changes range from -5.14 to +0.29 points. Arkansas is the only state
whose earlier frame exceeded its UF VEP. Assumption ranges and exact feasible
bounds are recalculated in the same frame. Every corrected point equals the
independently calculated 2026_VEP_static_composition scenario in the
population-reference release (largest difference 4e-14 points).

2. EVIDENCE TIERS AND WITHHELD STATE ESTIMATES
Method selection and historical scoring used cells with at least 100 cases.
Each state row now carries evidence_support_cases, the smaller of its
composition and participation sample sizes, and an evidence_tier:
  historically_scored_support    >=100 cases                924 state rows
  limited_state_evidence         30-99 cases                257 state rows
  insufficient_state_evidence    <30 cases: withheld        502 state rows
  item_nonresponse               "Religion not supplied"     51 state rows
reported_state_estimate_pct is blank, never zero, for withheld rows. Their
modeled value remains in conditional_pct, so groups still add exactly to each
state's ballots and population. Below 30 cases a state value is essentially
the national pattern shifted to the state's total, not a state measurement.
"Religion not supplied" is CES item nonresponse, not a population group. It
stays in the population partition so other groups are not renormalized, but
no rate is reported for it. All 33 substantive country groups are supported.

These remain CONDITIONAL participation estimates, not party choice or
measured group turnout. Group eligibility shares are assumed, not observed.

FILES
complete-2026-corrected-estimates.csv.gz       all 1,768 rows, every column
complete-2026-frame-correction-comparison.csv.gz  previous vs corrected, tiers
complete-2026-corrected-scenarios.csv.gz       all 107,536 stress scenarios
complete-analysis.zip  pinned inputs, code, tests, results, offline replay
Unzip and run `python3.12 reproduce.py`. It verifies checksums, runs the model
tests, rebuilds both frames offline, proves the legacy frame reproduces the
previous release exactly and the historical validation is unchanged, and
compares every output byte-for-byte. The December 10 releases remain intact.
