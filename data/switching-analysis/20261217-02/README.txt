NORTH CAROLINA PILOT: WHAT DROVE THE 2022-TO-2026 SENATE SWING?

First analysis from docs/SWITCHING_DATA_PLAN.md. It uses only public aggregate
data from the first data batch plus NC's 2020 precinct results and statistics.
No individual voter records were used.

1. OBSERVED: TURNOUT BY REGISTERED PARTY
NC counts voters credited with voting by their registered party, so this
differential turnout is measured directly, not modeled:
  Registered party   2022 turnout   2026 turnout
  Democrats              51.3%          62.2%
  Republicans            58.6%          53.2%
  Unaffiliated           44.8%          48.0%
Registered Republicans out-voted Democrats by 7.3 points in 2022; in 2026
Democrats out-voted Republicans by 9.0 points. Registration also shifted
(Democrats -157k, Republicans +105k, unaffiliated +530k).
File: nc-turnout-by-registered-party.csv (2022, 2024, 2026, every party).

2. COMPOSITION COUNTERFACTUAL: HOW MUCH OF THE SWING IS TURNOUT?
The Senate D-R margin moved from -3.2 to +19.6 points of voters, a +22.8-point
swing. Holding each registered party's 2022 vote margin fixed and applying the
2026 mix of voters by party explains +3.7 to +5.7 points (about 15-25%).
The remaining +17.1 to +19.2 points (about 75-85%) is change in vote choice
within registration groups. Ranges cover 16 assumptions: Democratic and
Republican loyalty of 90-97% and 2% other or blank, with unaffiliated voters
calibrated to reproduce 2022 exactly.
The within-group part is not pure switching. It also includes a shift among
unaffiliated voters, candidate effects (different candidates in 2022 and
2026), and changes in which members of each group turned out.
File: nc-senate-composition-counterfactual.csv.

2b. SURVEY-BASED VERSION (CES 2022 VALIDATED VOTERS)
Instead of assumed loyalty, each group's 2022 Senate margin comes from the
1,019 NC respondents in the 2022 Cooperative Election Study whose 2022 vote was
confirmed in official records, split by self-reported party registration and
age (12 cells; cells under 30 respondents use their party's margin). A single
uniform shift of 3.8 points aligns the cells with the actual 2022 result (the
survey implies -7.1, actual -3.2). Applied to the observed 2026 mix of voters
by party and age, turnout composition explains +4.9 points of the swing (about
21%); by party alone it explains +7.2 points. Age shifts within parties partly
offset the party shift. Across all methods, turnout composition explains about
16-32% of the swing.
File: nc-senate-ces-cell-counterfactual.json. The packet keeps the weighted
cell totals, not respondent rows; `extract-ces` in the analysis script rebuilds
them from the public CES file (doi:10.7910/DVN/PR4L8P, file 10140882, SHA256
dcdaeba631e0bdf50f3d7dcf4dcde7cc980e4281ff5dab87efcaa7353ca089bc).

3. PRECINCT ECOLOGICAL INFERENCE: TESTED AND NOT RELIABLE
A transition table fitted across precincts in counties that report nearly
all votes by home precinct gives corner solutions (Democratic loyalty about
100%) and changes when the counties are split in half. Backtested on 2020-to-
2022 against Pew's verified national panel, it gives Biden voters 59% and
Trump voters 74% turnout (Pew: 67% and 71%) and 2% crossover (Pew: 6%):
it exaggerates differential turnout and understates switching. Its results
are published for transparency, labeled not reliable, and are not estimates.
File: nc-precinct-ei-pilot.json.

WHAT WOULD MAKE THIS RELIABLE
Counts of registrants who voted in both elections, by precinct and party
(decision D1), would turn the composition step into a full observed turnout
transition. Validated 2026 panels (CES 2026, Pew 2026) are needed to check
vote choice. Both are listed in the data plan.

REPRODUCE
complete-analysis.zip (GitHub release asset) holds the pinned first-batch
packet, the 2020 NC originals, code, tests and results. Unzip and run
`python3.12 reproduce.py` with numpy and pypdf==6.16.0 installed.
