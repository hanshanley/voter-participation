ALL 50 STATES AND DC: WHO VOTED VS HOW THEY VOTED IN THE 2022-TO-2026 MIDTERM SWING

A county model of the 2022-to-2026 midterm swing for every state and DC. It estimates turnout and two-party vote choice
for 40 groups (race x age x college degree) in each of 3,098 county units, then splits each swing into population change,
differential turnout (who stayed home or showed up) and vote choice. Registered party is added where states publish who
voted by party, and 2026 is checked against state exit polls. Only public aggregate data were used; no individual voter
records. This release dates the population to each election day (section 2); earlier versions used ACS 5-year files
centered on 2022 for both elections (data/switching-analysis/20261217-national-04 and before).

1. RESULT
The Democratic two-party margin moved +15.0 points across all 50 states and DC (109.6 million voters in 2022, 120.7 million
in 2026). Symmetric (Shapley) split, with 5-95% bootstrap ranges:
  Population change (citizen adults by group)    +0.2   (0.1 to 0.4)
  Differential turnout (who voted)               +4.0   (3.6 to 4.7)
  Vote choice within groups                      +10.8  (10.0 to 11.3)
Who voted explains about 28% of the swing (26-33%); vote choice about 72%. Shares are not reported for states whose swing
is under 5 points. Differential turnout helped Democrats in every state, most in Louisiana (+10.8), Alabama (+9.6),
Mississippi (+9.1), South Carolina (+6.7) and Missouri (+6.3); least in Hawaii, DC and South Dakota (under +1.2; the
Hawaii and South Dakota ranges include zero). Vote choice ranges from -5.6 (Kansas) to +41 (Rhode Island) and carries
candidate effects: each state compares the same office in different years with different candidates.

Group estimates (all 50 states and DC, 2022 -> 2026):
  Turnout: White 51 -> 52%, Black 38 -> 48%, Hispanic 31 -> 39%, Asian 33 -> 39%; ages 18-24 22 -> 28%;
           college graduates 61 -> 68%, non-college 38 -> 39%.
  Share of voters who were White fell from 75% to 69%; Black rose from 10% to 12%, Hispanic from 9% to 11%.
  Every group moved toward Democrats; White voters 42 -> 47% Democratic, college graduates 58 -> 64%,
  non-college 43 -> 50%.

2. POPULATION ON ELECTION DAY (validation.json "population_treatment", "population_2026_vs_independent_vep")
ACS 5-year files are centered two to four years before the elections they are paired with (2018-22 for 2022, 2020-24 for
2026), which undercounts 2026 citizen adults and misses the aging electorate. Census population estimates (Vintage 2025,
July 2022-2025), rolled to each election date with each county group's latest annual growth (capped at 5% a year), now set
county totals by age band; ACS keeps the race mix, citizenship and college degree. State citizen adults for 2026 now match
the independent UF 2026 voting-eligible population within 1.2% on average (3.5% with ACS alone).
Who voted is sensitive to how population is dated, so three treatments were run and one chosen by a rule fixed before the
results were compared (lowest mean of four errors, each divided by the best variant's):
                               Race-shift error  65+ shift error  County holdout  2024 turnout-change  Who voted share
  Estimates by age (primary)        0.67              0.59            3.24              3.89                28%
  Estimates by race x age           1.04              0.23            3.41              3.91                33%
  ACS 5-year only                   0.15              2.91            3.67              4.00                33%
Errors in points: race shifts are the NC and LA official shares of voters by race; the 65+ shift is NC's official 66+
share; the last two are held-out county turnout (2026) and the 2024 test against CPS. Read the range across treatments,
28-33%, as part of the uncertainty about the composition share.

3. REGISTERED PARTY
Without party, differences in turnout between Democrats and Republicans inside the same race x age x degree group count
as vote choice. A party layer splits each county group by registered party where states publish county counts of who
voted by party in both years: North Carolina, Louisiana, Maryland and Colorado. It combines those official counts,
county registration by party (NC, LA, MD) and CES 2022 validated voters by official registration.
                  Who voted, points (5-95%)     Share of swing        Without party
  North Carolina  +9.0  (7.0 to 10.0)             39% (30-42%)           27%
  Colorado        +4.8  (4.0 to 5.7)              49% (43-61%)           20%
  Louisiana       +7.7  (5.0 to 9.5)              24% (15-32%)           35%
  Maryland        +6.7  (5.6 to 7.7)              swing too small (+3.3) to report a share
Party changes the answer in both directions: Republicans' share of voters fell in North Carolina (34% to 29%) and
Colorado (28% to 24%), raising the turnout share; in Louisiana registered Democrats moved from 69% to 92% Democratic
and registration shifted toward Republicans, lowering it. With these four states party-adjusted, who voted explains
29.2% (27-34%) of the national swing instead of 28.2%. Party composition and loyalty: party-composition.csv.
Checks (validation.json):
- North Carolina: the layer, given only county totals by party, attributes 9.0 points to who voted; the precinct model
  with the official party x race x age joint (data/switching-analysis/20261217-nc-model-01) gives 9.3.
- Registration alone does not work: voters by party estimated from county registration miss North Carolina's fall in
  Republicans' share of voters and roughly halve who voted there. Those estimates are not used.
- A search of all party-registration states found county voters by party for both years only in these four. Arizona,
  Florida, Iowa, Massachusetts, Nevada and New York refused automated access; Oregon has 2022 only; registration by party
  (both years) is included for CA, DC, DE, KS, NE, NJ, NM, OK, OR, PA, SD, WV and WY (party-sources in the ZIP).

4. 2026 EXIT POLLS (validation.json "exit_polls", exit-poll-comparison.csv)
NBC News / National Election Pool state exit polls report each group's share of voters and vote for 45 states in 2026
and 11 in 2022 (race, age 18-44 / 45-64 / 65+, and race x college degree, harmonized to the model's groups).
- How groups voted: in the 11 states polled in both years, the model's 2022-to-2026 change in group Democratic shares
  averages +7.0 points, as do the exit polls (correlation 0.63; same direction in 83% of 101 group cells).
- Who voted, by age: both show an older 2026 electorate in those states (65+ share +2.5 points in the model, +3.3 in the
  exit polls).
- Who voted, by race: the exit polls show little change (White share -0.6, Black -1.6 points across those states) while
  the model shows a more diverse electorate (White -4.2, Black +1.7). North Carolina's official counts of voters with
  recorded race side with the model: White 77.3% to 71.2% (model 75.1% to 69.4%; exit poll 74% to 73%), Black 17.5% to
  20.5% (model 18.4% to 21.9%; exit poll 16% to 17%).
- Using exit polls as evidence does not help. Adding the 2024 exit polls (bias-corrected with 2022) to the 2024
  stable-bias estimate made group vote shares worse when scored on CES 2024 (4.6 vs 4.5 points in the polled states,
  5.1 vs 4.8 elsewhere) and group turnout worse in the polled states (3.9 vs 3.0 against CPS 2024). They are used only
  as a check.

5. DATA
- Results: NPR/AP county results for governor (36 states) or US Senate (KY, LA, NC) in both years; county US House results
  from MIT Election Lab precinct files (2022) and state canvasses (2026) for DC, DE, IN, MO, MS, MT, NJ, UT, VA, WA and
  WV. North Dakota's 2022 House race had no Democrat, so it compares the 2022 Senate with the 2026 House and is
  flagged. House areas without both parties are dropped; Kansas City is merged with its four counties; Alaska and
  Connecticut are statewide units.
- Population: Census population estimates (Vintage 2025, county x age; popest-v2025-county-extract.zip with the source
  checksum) and ACS 5-year summary files (2018-22 for 2022, 2020-24 for 2026) for race mix, citizenship and degree,
  combined by iterative proportional fitting.
- Anchors: CPS 2022 state turnout by race, age and degree (shifted to each state's actual turnout so over-reporting
  cancels); CES 2022 validated voters' choice in each state's contest (weighted cells only; no respondent rows).

6. METHOD
Two stages per year: group turnout fitted to county voters / citizen adults, then group vote shares fitted to county
two-party results with groups weighted by their estimated voters. Each has national, state and county effects. Both years
are calibrated to official results (group effects fixed; county effects and a per-state shift refitted). No 2026 survey
exists yet, so 2026 uses a stable-bias estimate: the survey-anchored 2022 group effects plus the change between purely
ecological 2022 and 2026 fits. That choice was made by a test on 2024 (below), before looking at 2026 results.

7. VALIDATION (validation.json)
- Official counts never used in fitting. Change in the share of voters, 2022 to 2026:
    NC White: official -6.1, model -5.7     NC Black: +3.1 vs +3.5     NC Hispanic: +2.0 vs +1.2
    LA White: official -6.9, model -7.6     LA Black: +5.8 vs +6.8
  NC voters 66 and over (official) 31.2% to 32.2%; model 65+ 31.4% to 33.0%. County levels are less exact: LA's Black
  share is too high in both years.
- Held-out counties (5 folds): turnout error 3.6 points vs 5.4 for each state's average (2022) and 3.2 vs 4.8 (2026);
  two-party share 10.3 vs 13.1 (2022) and 9.5 vs 13.1 (2026). Demographics do not explain all local partisanship; county
  effects absorb the rest in-sample.
- CES 2022 state group shares: within sampling error with the CES anchor (error 2.5 points vs 2.9 from sampling alone);
  7.5 points without it, mostly the education gap, which county data alone get wrong.
- 2024 as a pseudo-2026 (no 2024 surveys used, scored against CES 2024 and CPS 2024): stable-bias errors 4.7 points for
  group vote shares (5.3 for education), 5.1 for their change since 2022, 3.7 for group turnout; the panel-prior
  alternative 6.7 / 11.1 / 6.8 / 4.0; county data alone 8.4 / 14.9 / 7.9 / 4.5.

8. LIMITS
- Ecological estimates: individual switching is not observed. "Vote choice" includes switching, ticket-splitting,
  candidate effects and changes in which members of a group voted.
- Party is included only in the four states that publish who voted by party. Elsewhere, turnout differences between
  parties within a race x age x degree group count as vote choice. Party moved the turnout share up in two states and
  down in one, so its net effect on the national figure outside those states is unknown, not a known lower bound.
- 2026 group turnout and choice rest on the 2022 survey anchors and county variation; CES 2026 and CPS 2026 (expected in
  2027) will allow a direct check.
- Population dating moves the composition share between 28% and 33% (section 2).
- Panel-prior sensitivity (2026 effects shrunk toward 2022): differential turnout +4.4, vote choice +10.1.

FILES
party-adjusted-decomposition.csv  party-adjusted national and NC, LA, MD, CO splits with 5-95% ranges
party-composition.csv             share of voters, turnout and Democratic share by registered party
exit-poll-comparison.csv          every harmonized exit-poll cell (2022, 2026) next to the model's value
swing-decomposition-by-state.csv  51 jurisdictions plus all-state and 50 same-office totals
group-turnout-and-vote.csv        turnout, share of voters and Democratic share by group, year and state (national ranges)
county-swing-decomposition.csv    3,098 county units: results, citizen adults and the three-part split
validation.json, summary.json     every validation above; method, coverage and national figures
state-swing-composition-vs-choice, county-turnout-contribution-map, party-adjusted-turnout-contribution (.png/.svg),
                                  chart-data-state-swing.json
complete-analysis.zip             (GitHub release asset) all pinned inputs, code, tests, results and figures

REPRODUCE
Unzip complete-analysis.zip and run `python3.12 reproduce.py [workers]` with numpy, openpyxl, xlrd and pdfplumber
installed (about 45 minutes on 10 cores, including the population variants). It checks every member's checksum, blocks
network and subprocess access, reruns the model with its 40 bootstrap draws and validations, and compares every output
(relative 1e-3 or absolute 0.1). Charts need matplotlib: `python3.12 code/scripts/switching_national_charts.py inputs
<folder with results>`. `extract-ces` rebuilds the CES cells from the public CES 2022 (doi:10.7910/DVN/PR4L8P) and 2024
(doi:10.7910/DVN/X11EP6) files; `extract_popest` in switching_national_acs rebuilds the population extract from the
Census file.
