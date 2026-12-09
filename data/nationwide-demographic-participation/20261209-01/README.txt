NATIONWIDE DEMOGRAPHIC PARTICIPATION

Country, all 50 states and D.C.; participation, not partisan voting behavior.
Full historical source queries: CPS age/race-Hispanic/sex/education 2018-2024;
CES religion 2008-2024; CES family income 2020/2022/2024. Presidential and
midterm elections remain distinct. Older published histories remain available
in the existing explorer and earlier complete downloads.

2026 CONDITIONAL RESEARCH, NOT MEASURED GROUP TURNOUT
For each of six separate dimensions, reference population is the frozen 2024
CPS civilian adult-citizen total. Group shares partially pool source-weighted
local composition toward its same-source national composition:
  share_g = (n_state * local_share_g + lambda * national_share_g)/(n_state+lambda)
The central reference year is 2024; prior rates use 2022 self-reported yes divided
by FULL group source weight, including unknown voting responses. Prior rates
partially pool toward the same national group using lambda=25 raw-case units.
A common log-odds offset calibrates group scenario ballots to each state's
retained UF 2026 benchmark. This is not a new independent population estimate.
The complete protocol and every source receipt are inside inputs/.

All 324 prespecified assumption combinations are retained: reference/prior
2022 or 2024; pooling 25/100/500; unknown assignment 0/.5/1; prior contrast
.5/1/2; benchmark .97/1/1.03. Ranges are NOT confidence intervals or complete
uncertainty. Exact feasible limits condition on each assumed state partition.
U.S. group results sum all 51 state/DC models; they are not averaged rates.
Sample-zero public source cells can have modeled positive reference shares;
this is explicit borrowing, not measured population or recovery of private
withheld Civic cells. A nationally empty reference category remains unavailable.

Religion and income use citizen-filtered CES survey composition as a hypothetical
population reference. National adult weights are not independently state-
representative, and conversion to a CPS citizen frame is ASSUMED. Income is
family income, NOT household income; sex is not surveyed gender. The age
distribution is frozen as a hypothetical cross-section, not a same-person cohort.
Unknown demographics and unknown voting responses remain separate. No individual
religion/race is inferred from geography; no state model is spread onto precincts.
No Record of Voting and No Voter File are NOT confirmed individual nonvoting.

The 2022-to-2024 check hides target GROUP voting outcomes but supplies target
state total and group composition. This is a source-frame given-total backtest,
NOT independent population validation, 2026 validation or a prospective forecast.
Historical group percentages are public source descriptions, not design CIs.
Tiny source samples are explicit; source support screens are not precision rules.

Current SSRS/CNN religion-composition evidence is compared separately for five
compatible broad national categories, with D.C. excluded from BOTH terms. Those
scenarios disagree materially for some groups; neither is selected as truth.
The poll's outcome-calibrated weights are not independent validation. The
retained November 4 native timestamp is not a new December 9 source acquisition.
All 73 selected released composition tables are included, not metadata alone.

Historical/administrative data, the prior pilot and additional-evidence release,
old source masks, existing House switching models and downloads are unchanged.
No current measured nationwide demographic rate or national precinct map is claimed.
UF source: Michael McDonald, University of Florida Election Lab, CC BY 4.0;
retained 2026 v0.3 HTTP edition December 8, collected December 9. Native status
and count clocks remain in the full original row export, not inferred dates.
CPS: U.S. Census Bureau; CES cumulative: https://doi.org/10.7910/DVN/II2DB6,
public Berkeley SDA ces-cumulative-2024-v10 aggregate queries. Every exact URL,
filter, row/column/control, weighting choice, native body and hash is included.

REPRODUCE (CPython 3.12+, standard library):
  python3 reproduce.py
This verifies every member, blocks network/DNS/child-process operations, runs
the included focused tests and regenerates EVERY numerical output byte-for-byte.
The independent original-DOM verifier optionally requires beautifulsoup4.
No respondent files, personal identifiers or private model fits are included.
