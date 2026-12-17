TURNOUT BY REGISTERED PARTY, 2022 VS 2026: FIVE STATES

Second analysis from docs/SWITCHING_DATA_PLAN.md. Only five states publish
official counts of who voted by registered party for both the 2022 and 2026
general elections: Colorado, Kentucky, Louisiana, Maryland and North Carolina.
All are public aggregate counts; no individual voter records were used.

1. OBSERVED: REGISTERED DEMOCRATS GAINED TURNOUT GROUND IN EVERY STATE
Democratic minus Republican turnout rate (points), 2022 -> 2026:
  Colorado      -3.2 -> +4.2      Louisiana  -12.7 -> -3.0
  Kentucky      -4.2 -> +2.3      Maryland    -6.8 -> +4.0
  North Carolina -7.3 -> +9.0
File: party-turnout-by-state.csv (registered, voted and rate by party).

2. HOW MUCH OF EACH STATE'S SWING DID TURNOUT COMPOSITION EXPLAIN?
Each party group's 2022 vote margin comes from CES 2022 validated voters in
that state (self-reported registration), calibrated on the logit scale so the
groups reproduce the actual 2022 result exactly and stay between -1 and +1.
Applying those margins to the observed 2026 mix of voters by party gives the
turnout-composition effect; the rest is vote-choice change within groups.
  State  Contest            Swing   Turnout composition   CES reliability
  CO     US Senate          +10.8   +3.7 (34%)            adequate
  MD     US House total     +10.3   +4.8 (47%)            low (survey off 6.3 pts)
  NC     US Senate          +22.8   +5.3 (23%)            adequate
  KY     US Senate          +11.3   -0.5 (about 0%)       adequate
  LA     US Senate          +26.3   -0.3 (about 0%)       low (276 respondents)
A higher turnout rate is not the same as a larger share of voters. In
Kentucky registered Democrats voted at a higher rate, but Democratic
registration fell from 1.61M to 1.38M, so their share of voters barely
moved; the swing there was almost entirely within-group vote change.
In Kentucky and Louisiana, 90-97% party loyalty cannot reproduce the 2022
result at all, because many registered Democrats vote Republican; the
assumption scan is reported as not applicable there.
File: swing-decomposition-by-state.csv.

Correction to the NC pilot (data/switching-analysis/20261217-02): its
"party alone +7.2 points" figure reused the calibration shift from the party
by age model. Calibrated on its own, party alone gives +5.3 points here. The
main NC figure (+4.9 by party and age) is unaffected.

CAVEATS
- Registered party is not vote choice. Within-group change includes switching,
  shifts among unaffiliated voters, candidate effects and changes in which
  members of each party turned out.
- Kentucky's reports are labeled unofficial (run after rolls reopen).
  Colorado's 2022 counts are ballots returned through Nov 13 (2,557,562),
  not certified accepted ballots (2,543,316). Maryland counts recorded
  ballots, including rejected ones.
- 2022 contest counts: MIT Election Data and Science Lab statewide Senate file
  and Maryland's official 2022 congressional breakdown. 2026 counts: the
  project's source-verified congressional feed, not yet certified.
- Maryland has no 2026 Senate race; it uses the statewide US House total, all
  eight districts contested by both parties in both years.

REPRODUCE
complete-analysis.zip (GitHub release asset) holds every pinned input, the
CES weighted party cells (not respondent rows), code, tests and results.
Unzip and run `python3.12 reproduce.py` with openpyxl, xlrd and
pdfplumber==0.11.8 installed. `extract-ces` rebuilds the cells from the public
CES 2022 file (doi:10.7910/DVN/PR4L8P, SHA256 dcdaeba6...).
