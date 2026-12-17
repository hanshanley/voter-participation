ALL 50 STATES AND DC: WHO VOTED VS HOW THEY VOTED IN THE 2022-TO-2026 MIDTERM SWING

A county model of the 2022-to-2026 midterm swing for every state and DC. It estimates turnout and two-party vote choice
for 40 groups (race x age x college degree) in each of 3,098 county units, then splits each swing into population change,
differential turnout (who stayed home or showed up) and vote choice. Only public aggregate data were used; no individual
voter records. This release supersedes data/switching-analysis/20261217-national-01, which compared West Virginia
across offices because its 2026 county House results had not yet been retrieved; West Virginia now compares House
with House. Every other input is unchanged.

1. RESULT
The Democratic two-party margin moved +15.0 points across all 50 states and DC (109.6 million voters in 2022, 120.7 million
in 2026). Symmetric (Shapley) split, with 5-95% bootstrap ranges:
  Population change (citizen adults by group)    +0.4   (0.3 to 0.5)
  Differential turnout (who voted)               +4.5   (4.3 to 5.1)
  Vote choice within groups                      +10.2  (9.3 to 10.5)
Who voted explains about 33% of the swing (31-37%); vote choice about two thirds. Differential turnout helped Democrats in
every state, most in Louisiana (+10.1), Alabama and Mississippi (+8.2), Missouri (+6.9) and Indiana (+6.6); least in DC,
South Dakota and Hawaii (under +2; South Dakota's range reaches zero). Vote choice ranges from -7.0 (Kansas) to +40 (Rhode Island) and
carries candidate effects: each state compares the same office in different years with different candidates.

Group estimates (all 50 states and DC, 2022 -> 2026):
  Turnout: White 52 -> 53%, Black 38 -> 50%, Hispanic 32 -> 42%, Asian 33 -> 44%; ages 18-24 23 -> 29%;
           college graduates 62 -> 70%, non-college 39 -> 41%.
  Share of voters who were White fell from 74% to 68%; Black rose from 10% to 12%, Hispanic from 9% to 12%.
  Every group moved toward Democrats; White voters 42 -> 47% Democratic, college graduates 58 -> 64%,
  non-college 43 -> 51%.

2. DATA
- Results: NPR/AP county results for governor (36 states) or US Senate (KY, LA, NC) in both years; county US House results
  from MIT Election Lab precinct files (2022) and state canvasses (2026) for DC, DE, IN, MO, MS, MT, NJ, UT, VA, WA and
  WV. North Dakota's 2022 House race had no Democrat, so it compares the 2022 Senate with the 2026 House and is
  flagged. House areas without both parties are dropped; Kansas City is merged with its four counties; Alaska and
  Connecticut are statewide units.
- Population: ACS 5-year summary files (2018-22 for 2022, 2020-24 for 2026), citizen adults by race x age x degree from
  three published two-way tables by iterative proportional fitting.
- Anchors: CPS 2022 state turnout by race, age and degree (shifted to each state's actual turnout so over-reporting
  cancels); CES 2022 validated voters' choice in each state's contest (weighted cells only; no respondent rows).

3. METHOD
Two stages per year: group turnout fitted to county voters / citizen adults, then group vote shares fitted to county
two-party results with groups weighted by their estimated voters. Each has national, state and county effects. Both years
are calibrated to official results (group effects fixed; county effects and a per-state shift refitted). No 2026 survey
exists yet, so 2026 uses a stable-bias estimate: the survey-anchored 2022 group effects plus the change between purely
ecological 2022 and 2026 fits. That choice was made by a test on 2024 (below), before looking at 2026 results.

4. VALIDATION (validation.json)
- Official counts never used in fitting. Change in the share of voters, 2022 to 2026:
    NC White: official -6.1, model -6.2     NC Black: +3.1 vs +3.2     NC Hispanic: +2.0 vs +1.6
    LA White: official -6.9, model -6.9     LA Black: +5.8 vs +6.0
  County levels are less exact: LA's Black share is 5 points too high in both years.
- Held-out counties (5 folds): turnout error 3.7 points vs 5.6 for each state's average; two-party share 10.3 vs 13.1 (2022)
  and 9.6 vs 13.1 (2026). Demographics do not explain all local partisanship; county effects absorb the rest in-sample.
- CES 2022 state group shares: within sampling error with the CES anchor (error 2.5 points vs 2.9 from sampling alone);
  7.5 points without it, mostly the education gap, which county data alone get wrong.
- 2024 as a pseudo-2026 (no 2024 surveys used, scored against CES 2024 and CPS 2024): stable-bias errors 4.7 points for
  group vote shares (5.3 for education), 5.1 for their change since 2022, 3.9 for group turnout; the panel-prior
  alternative 6.7 / 11.0 / 6.8 / 4.4; county data alone 8.4 / 14.8 / 7.9 / 4.3.

5. LIMITS
- Ecological estimates: individual switching is not observed. "Vote choice" includes switching, ticket-splitting,
  candidate effects and changes in which members of a group voted.
- Groups omit party registration. In North Carolina, where turnout by party is observed, the precinct model with party
  (data/switching-analysis/20261217-nc-model-01) attributes 41% of the Senate swing to who voted; this model gives 28%
  there. Turnout differences within a race x age x degree group count here as vote choice, so the 33% national figure
  is probably a lower bound.
- 2026 group turnout and choice rest on the 2022 survey anchors and county variation; CES 2026 and CPS 2026 (expected in
  2027) will allow a direct check.
- ACS 5-year files overlap (2020-22 appear in both), which damps the population-change component.
- Panel-prior sensitivity (2026 effects shrunk toward 2022): differential turnout +5.0, vote choice +9.4.

FILES
swing-decomposition-by-state.csv  51 jurisdictions plus all-state and 50 same-office totals: actual and modeled change, three parts,
                                  5-95% ranges, composition share, panel-prior sensitivity
group-turnout-and-vote.csv        turnout, share of voters and Democratic share by group, year and state (national ranges)
county-swing-decomposition.csv    3,098 county units: results, citizen adults and the three-part split
validation.json, summary.json     every validation above; method, coverage and national figures
state-swing-composition-vs-choice.png/.svg, county-turnout-contribution-map.png/.svg, chart-data-state-swing.json
complete-analysis.zip             (GitHub release asset) all pinned inputs, code, tests, results and figures

REPRODUCE
Unzip complete-analysis.zip and run `python3.12 reproduce.py [workers]` with numpy, openpyxl and xlrd installed (about
20 minutes on 10 cores). It checks every member's checksum, blocks network and subprocess access, reruns the model with
its 40 bootstrap draws and validations, and compares every output (relative 1e-3 or absolute 0.1). Charts need matplotlib:
`python3.12 code/scripts/switching_national_charts.py inputs <folder with results>`. `extract-ces` rebuilds the CES cells
from the public CES 2022 (doi:10.7910/DVN/PR4L8P) and 2024 (doi:10.7910/DVN/X11EP6) files.
