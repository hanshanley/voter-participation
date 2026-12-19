NORTH CAROLINA: WHO VOTED IN 2022 AND 2026, MEASURED FROM THE STATE VOTER HISTORY FILES

The all-state release (data/switching-analysis/20261217-national-05) estimates "who voted" from a county model. North
Carolina publishes every voter's general-election participation record, so for NC the question can be checked with
measured histories instead of a model. This release links the NCSBE statewide history file to the statewide registration
file by voter ID (NCID), sorts everyone who voted in the 2022 or 2026 general election into a transition, and splits the
2022-to-2026 change in the electorate's party mix into people who stopped voting, people who started, and continuing
voters who changed registration. Only aggregate counts are published; no name, ID, address or birth date.

1. RESULT
The NC US Senate two-party Democratic margin moved +23.4 points from 2022 to 2026 (national-05). Measured from the voter
files, with each registered party carrying national-05's estimate of how that party's voters split:
                                              Margin points   Share of swing
  Who voted                                       +7.8             33%
    2022 voters who did not vote in 2026          +2.7
    2026 voters who did not vote in 2022          +5.1
  Continuing voters changing registered party     -1.6
  Vote choice (remainder)                        +17.3             74%
Holding each party's split at its 2022 or its 2026 value instead gives who-voted shares of 32% and 35%. Letting the split
also vary by race inside each party gives 31%. Counting re-registration with who voted (the strictest reading) gives
+6.2 points, 26%. national-05's county model put who voted for NC at +6.4 points (27%) without registered party and
+9.0 points (39%) with it; the measured 26-35% sits between them, closer to the version without party. The figures are
not strictly comparable: national-05 splits over county x race x age (x party) groups with a Shapley rule, and this
release splits over registered party.

2. WHO VOTED (counts of people with a general-election credit)
  Voted 2022                                    3,789,793
  Voted 2026                                    4,242,359
  Both                                          2,877,938
  2022 only (stopped)                             911,855   D 28.8%  R 38.8%  other/unaffiliated 32.4%
  2026 only                                     1,364,421   D 36.9%  R 21.1%  other/unaffiliated 42.0%
    returning (earlier NC general credit)       1,036,125
    newly of age (born 2005 or later)              97,984
    other first NC credit (moved in, newly registered, or ID change)  230,312
  Party mix of the electorate: 2022 D 33.9 / R 34.4 / other 31.7; 2026 D 34.5 / R 29.2 / other 36.3.
People who stopped voting leaned Republican and people who started leaned Democratic and unaffiliated: that difference
is the measured who-voted effect. Most of it comes from 2022 voters still on the active rolls (+2.8 of the +2.7 dropoff
term; inactive and removed records net -0.1) and from returning voters (+3.7 of the +5.1 entry term).

3. RACE CHECK
Race-only composition (registered race, holding each race's split fixed) moves the margin +3.3 points. White voters fall
from 77.3% to 71.2% of the electorate and Black voters rise from 17.5% to 20.6%; national-05 modeled 75.1 -> 69.4 and
18.4 -> 21.9, so the model's race shift is close to the measured one.

4. WHAT THIS DOES AND DOES NOT SHOW
- A missing credit is not proof that someone did not vote: NCSBE warns history files take weeks to finalize, and NCID
  changes, moves and removals break links. The 4,242,359 people with a 2026 credit are 821 (0.02%) fewer than the
  4,243,180 ballots in the NCSBE results snapshot the site uses, so history coverage is close to complete.
- Voter files contain no vote choice. Party splits come from national-05; registered party is not a vote.
- "Other first NC credit" includes people who moved into NC; it is not a count of first-time voters.
- Re-registration is a change in registered party among continuing voters. It arguably belongs with vote choice; both
  readings are shown.
- Registered race and gender are as recorded by the state; 'UNKNOWN' party (27 people) is folded into other.
- 19 people born 2005 or later have a 2022 credit; they are kept as recorded.

5. FILES
  transitions-statewide.csv               transition x party at time of vote x registration status x race (no suppression)
  transitions-by-county-party.csv         transition x county where voted x party (cells under 10 blanked)
  transitions-by-party-race-age.csv       transition x party x race x age in 2026 (cells under 10 blanked)
  transitions-by-party-gender.csv         transition x party x gender
  continuing-voters-party-2022-by-2026.csv  registered party in 2022 x 2026 for people who voted both times
  decomposition.json                      every term above, all variants, party and race shares
  panel-meta.json                         row counts, match rate, duplicate credits, 2026 voting methods
  input-pins.json                         byte counts and SHA-256 of every input and of the NCSBE originals
  complete-analysis.zip                   all of the above plus code, tests, national-05 inputs and reproduce.py

6. REPRODUCING
  Offline, from the extracted complete-analysis.zip:  python3 reproduce.py
  (recomputes decomposition.json byte-for-byte from the published tables). From the NCSBE originals:
  python3 scripts/switching_nc_voter_history.py ncvhis_Statewide.zip ncvoter_Statewide.zip PANEL_DIR
  python3 scripts/switching_nc_voter_history_decomposition.py aggregate PANEL_DIR OUT
  python3 scripts/switching_nc_voter_history_decomposition.py decompose OUT data/switching-analysis/20261217-national-05 OUT
The NCSBE files are public (https://s3.amazonaws.com/dl.ncsbe.gov/data/) but contain names and addresses, so they are
pinned by hash rather than redistributed. NCSBE replaces them weekly; the pinned versions are dated 14 December 2026.
