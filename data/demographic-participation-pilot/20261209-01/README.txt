NATIONAL-FIRST DEMOGRAPHIC PARTICIPATION RESEARCH PILOT

Open index.html in a browser. It works offline and starts with the United States;
the place control drills into all 50 states and D.C. for age and race/Hispanic
origin. Religion is a national source description and a conditional scenario;
state religion scenarios remain explicit holds, not geographic assignments.

This is NOT a qualified measurement of 2026 demographic turnout. Historical CPS
results describe reported voting among civilian noninstitutionalized adult
citizens; CES results distinguish self-reported voting from a voter-file record.
No Record of Voting conflates unmatched files and no turnout evidence. It does
not establish abstention. The cumulative source has no validated 2024 turnout.
Post-wave weights are unavailable in some years. Every native outcome, weight
selection, missing category and support decision is in the complete query set.

2026 CONDITIONAL SCENARIOS
Frozen 2024 CPS reference populations are combined with historical group odds
and each state's source-defined UF ballot benchmark. This assumes that those
ballots correspond to that civilian adult-citizen frame: this has NOT been
independently verified. CPS adult citizens are not legal VEP. The model is not a
2026 demographic population count, and source-frame/migration/eligibility and
recording error are not repaired by matching totals. Private CHEP respondent
records are not used; its native LIKELYVOTER classifier is not rebranded turnout.

The prespecified historical prior averages local and national source rates with
25 equivalent source cases, a regularization assumption, not a survey-design
variance calculation. Sensitivity varies reference/prior year, unknown-outcome
assignment, half/base/double contrasts and +/-3% ballot benchmarks. Exact
feasibility bounds use only the specified reference populations and totals.
Neither range is a confidence interval or complete source/transport uncertainty.
Groupwise extrema need not be jointly attainable. Age, race and religion are
separate marginal views; never add counts across those dimensions.

Religion shares are directly reported in CES, then scaled only as a hypothetical
to the national CPS reference population. No personal religious identity or
state religion population is assigned from a location, name or race. Its wide
prior/source sensitivity is material; no current religious turnout measurement
is claimed. "Nothing in Particular" is not the same as religion not reported.

PRECINCT ECOLOGICAL BACKTEST
2024 NC source fractions use 2022 priors; an additional locked 2022 midterm test
uses 2020 priors. Whole counties are held out, and group participation outcomes
are hidden from fitting. Source group registration margins and held-out total
participation are supplied. It tests allocation CONDITIONAL ON KNOWN TOTALS in
reconciled source subsets, not actual 2026 precinct turnout, a new Census-to-
precinct join, or independently validated population behavior. Initial 2024
baseline review informed exploratory method development. All fixed prior
strengths and poor fits remain; no method was selected to minimize target group
error. Historical priors with each local total supplied may equal or beat the
aggregate regression; "prior only" means no new ecological coefficient fit,
not an unconstrained prediction with no current aggregate information.

REPRODUCE
Use the implementation, Python major/minor, NumPy and architecture recorded in
numerical-runtime.json. Existing project simulation/test dependencies suffice.
  python reproduce.py --output reproduced
This verifies every included file and regenerates EVERY numerical CSV/JSON and
the HTML reader with external operations blocked. It compares all bytes against
outputs/. No private original file or source access is needed. The input CPS
cache consists of already-public aggregate cells; no new fine private joints
or respondent records are included. Original input qualifications are retained.

FIGURES
PNG and vector SVG are included in both publication backgrounds and mobile
layouts, with exact plotted data, captions, alt text and source hashes. Changing
the paper color preserves all nonpaper PNG pixels. Optional rendering uses
Matplotlib and Pillow; its version is recorded in rendering-runtime.json.
  python -m scripts.render_national_demographic_pilot --product outputs --output figures-regenerated
Numerical replay does not substitute freshly rendered images for the actual
included publication images. Their source-data and image hashes are verified.

SOURCES
Census CPS November 2022/2024 public voting survey aggregates, documented PWSSWGT;
Kuriwaki/CES cumulative 2006-2024 version 10 via UC Berkeley SDA public tables;
Michael McDonald, UF Election Lab 2026 ballot benchmarks (CC-BY-4.0);
held public NCSBE voter-history/registration aggregates. Exact URLs, query
parameters, body hashes and limitations are retained in inputs and provenance.
The CES guide is linked and hashed, not redistributed without a verified license.
Existing live data, source models, workflow pins and maps are unchanged.
