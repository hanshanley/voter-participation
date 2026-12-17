NORTH CAROLINA MODEL: STAY-HOME VS VOTE CHOICE IN THE 2022-TO-2026 SENATE SWING

A hierarchical ecological model replaces the assumed-loyalty and survey-cell
counterfactuals of the NC pilot (data/switching-analysis/20261217-02). It uses
only public aggregate data: NC precinct Senate results and NC's counts of
voters credited with voting by precinct x registered party x race x age, for
2022 and 2026. No individual voter records were used.

1. MODEL
Each precinct's two-party Democratic Senate share is modeled as the turnout-
weighted mix of 36 groups (registered party DEM/REP/other x race White/Black/
other x four age bands), with group shares on the logit scale, shrunk party x
race, party x age and race x age interactions, county effects and precinct
effects. The binomial likelihood is scaled by estimated overdispersion (257 in
2022, 172 in 2026). Clean units are precincts in counties that report at least
99% of Senate votes by home precinct; other counties enter as county totals
(1,269 units in 2022, 1,414 in 2026). Each year is fitted separately.

2. RESULT: TURNOUT MIX EXPLAINS ABOUT 40% OF THE SWING
The margin per credited voter moved about +22.7 points. A symmetric (Shapley)
split of the modeled change:
  Turnout mix (who voted, observed)       +9.3 points  (5-95%: 8.6 to 9.9)
  Vote choice within groups (modeled)    +13.4 points  (5-95%: 12.2 to 15.4)
  Senate roll-off                         about 0
Ranges are a 40-draw county bootstrap of the whole fit. "Turnout mix" counts
only shifts in the observed mix of party x race x age groups. "Vote choice" is
the change in each group's Democratic share; it includes switching, ticket-
splitting, candidate effects and changes in which members of a group voted.
The earlier pilot attributed +5.3 points to turnout by registered party alone;
adding race and age to the mix raises the turnout share.

3. VALIDATION AND SENSITIVITY
Whole counties were held out in five folds and predicted without their own
effects (vote-weighted mean absolute error, points):
  Variant                              2022    2026   Turnout mix   Vote choice
  Party x race x age (primary)         8.17    5.96      +9.27        +13.42
  Registered party only                8.93    6.91      +7.03        +15.84
  Plus county x race effects           8.46    6.31      +9.43        +13.41
  Plus county x race and CES 2022      8.34    6.31      +8.45        +13.77
The primary variant has the lowest mean holdout error. Across variants turnout
mix explains about 31-41% of the swing. Refitting with twice the optimizer
steps moves no group share by more than 0.22 points (summary.json,
"convergence").

4. WHAT THE DATA CANNOT IDENTIFY
Precinct totals cannot separate white registered Democrats from white
unaffiliated voters: the primary model puts white Democrats at 75% Democratic
in 2022, while CES 2022 validated voters, classified by official file
registration, put them at 93% (220 respondents). Adding the CES cells as
evidence lifts white Democrats to 88% and lowers white unaffiliated voters to
47%, with almost no change in holdout error or the split above. Black
Republicans (6 CES respondents) are poorly identified: 10-18% Democratic in
2022 across race-aware variants. Use group shares in nc-cell-vote-shares.csv with these
limits in mind; the turnout/choice split is robust to them.

5. PRECINCTS
nc-precinct-model-decomposition.csv applies the same split to the 1,033 clean
precincts matched across years in 52 counties (1.44 million 2026 voters).
Median precinct: turnout mix +4.8 points, vote choice +14.7; turnout mix is
negative in 18% of precincts. The modeled change differs from the actual
change (actual_change_pp) by 2.7 points on average because precinct effects
are shrunk. Precinct rows are point estimates without intervals; aggregate
them rather than ranking single precincts. Clean-county precincts are not a
representative sample of the state.

FILES
summary.json                         decomposition, bootstrap ranges, holdout,
                                     sensitivity variants, convergence check
nc-cell-vote-shares.csv              36 groups: voters and Democratic share
nc-precinct-model-decomposition.csv  precinct split
nc-ces-check.csv                     model vs CES 2022 by party x race
complete-analysis.zip                (GitHub release asset) pinned inputs,
                                     CES weighted cells, code, tests, results

REPRODUCE
Unzip complete-analysis.zip and run `python3.12 reproduce.py` with numpy
installed (about 5 minutes). It verifies every member's checksum, blocks
network and subprocess access, reruns the model and compares every output
(numbers within 0.05 points, for cross-platform floating point).
`extract-ces` rebuilds the CES cells from the public CES 2022 file
(doi:10.7910/DVN/PR4L8P, SHA256 dcdaeba6...) using official registration
(TS_partyreg) and validated 2022 voters.
