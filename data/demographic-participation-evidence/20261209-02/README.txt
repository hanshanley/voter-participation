ADDITIONAL DEMOGRAPHIC PARTICIPATION EVIDENCE

Extract the complete ZIP and open index.html in a browser. It works offline.
National religion scenarios come first; use Explore for 2026 NC county/source-
precinct age, race, ethnicity and administrative-sex fractions, or direct
historical state/religion survey descriptions.

WHAT IS GENUINELY NEW
The full NCSBE election-specific aggregate exports contain 805,752 history rows
and 666,449 registration rows, covering all 100 counties. They supply 4,238,931
participation credits (updated November 24) and 7,902,361 election-day registrations
(dated November 3). All 15 published age/race/ethnicity counts and rounded rates
match the original aggregate numerators and denominators exactly to rounding.
The 49,798 complete source-unit/group fractions retain every county/precinct
label and unknown demographic category. This is not a new polygon map.

Illustrative published NC registered-source fractions: age 18-25 32.80%, older
group 72.05%, White 57.41%, Black 54.03%, Asian 48.46%, Hispanic/Latino 41.93%.
Each is participation credits divided by THAT GROUP'S registration stock, not
its share of voters. The oldest native export label is "Age Over 66" while the
agency page says "66+"; native age labels are not silently recoded. A native
blank race code is distinct from Undesignated. Twenty-two NUL ballot-style
fields are preserved in the numerical original, not dropped with their counts.

History credits are not independently certified physical ballots or legal VEP.
The history and registration source dates differ. Omitted groups in the complete
aggregate represent zero recorded credits, not confirmed individual abstention.
Do not label registered-minus-history counts "stayed home", or match precinct
names to polygons/earlier elections without separate boundary evidence.

Direct CES cumulative public state x religion tables add 11,271 native outcome
cells and 3,315 historical descriptions across 2020/2022/2024 and 51 jurisdictions.
There are 394 supported SOURCE descriptions under the stated screen; measures,
years and overlapping queries are not independent samples. Full source weights,
unweighted cases, missing outcomes and sparse groups remain in the queries.
Record-positive history is not the same as self-reported voting. No Record of
Voting includes unmatched files and is NOT confirmed abstention. Validated 2024
turnout is absent in this release. National survey weights do not independently
qualify state population estimates. The source gives no state design CIs here.

CURRENT RELIGION SCENARIOS
Existing released 2026 SSRS/CNN source files contain actual religious-composition
questions that were not in the earlier pilot. All 73 selected released tables
(46 jurisdictions including the national source) are retained without partisan
candidate preferences. They describe the SHARE OF CURRENT SOURCE VOTERS, not
the fraction of each religious group that voted. Native suppression stays -1.

The national House source's eight detailed religious shares inform a separate
US50-only scenario. Both the UF ballot benchmark and CPS reference exclude DC.
Conditional group ballots = UF ballots * current-poll religious share.
Hypothetical group population = frozen CPS citizen population * CES group share.
Their ratio is a conditional participation illustration, NOT measured or qualified
2026 religious turnout. Compatible named labels are used; all other source
categories stay in an opaque remainder, not inferred individual identities.
The historical religious mix must transport across sources and years; the poll
must describe all ballot-casters. Those assumptions are not validated.

All 972 cases vary 2022/2024 religious references, +/-3% population/ballot factors,
whole-point poll rounding, and 0/2.5/5% hypothetical unresolved responses. These
are selected sensitivities, NOT confidence intervals or full uncertainty. Low/high
assignments are marginal and not jointly attainable. Infeasible cases remain
explicit with raw ratios, not clipped to 100%. Small-group scenarios can become
uninformative even though their point calculation is arithmetically feasible.

SOURCE ACCESS AND EXISTING PRODUCTS
PRRI's 2025 atlas and the Census 2025 ACS release-schedule route returned 403;
those exact routes are stopped, not bypassed or treated as global data absence.
Pew's RLS public methodology is available, but its actual microdata landing asks
for an account. No login, acquisition or mirror workaround was attempted.
Direct public CES state aggregates and official NC exports are legitimate new
evidence, not a bypass of a restricted respondent file. No private respondent
records, publisher application code, or copyrighted methodology PDF is included.
Existing live counts, models, workflow pins, maps and the prior pilot are unchanged.

REPRODUCE EVERY NUMERICAL OUTPUT AND THE READER
Use CPython 3.12 (the native NUL-containing TSV is not accepted by Python 3.9 CSV).
No numerical third-party package is required for reproduction.
  python reproduce.py --output reproduced
All input/code/output hashes are verified first. Every numerical CSV/JSON and
the HTML reader are regenerated with network, DNS and child operations blocked,
then compared byte-for-byte. The packet contains both entire official numeric
ZIPs, layouts, full CES native tables, selected current-poll facts, full reference
tables, queries, code and tests. No private originals or online source access is
required. Optional independent native verification uses the recorded installed
BeautifulSoup version and does not import the primary analysis modules.
  python verification/verify_additional.py --inputs inputs --product outputs --output independent.json
  python -m pytest -q tests/test_additional_demographic_evidence.py

The original publication/independent receipts and source provenance are included.
The independent checker uses literal TSV splitting plus SQL GROUP BY, a separate
HTML DOM reader and exact Fraction arithmetic, not the primary aggregation code.
