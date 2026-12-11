# 2026 participation: all-state access and additional demographic sources

[Complete analysis, inputs, code and tests](complete-analysis.zip) |
[All 51 state/DC decisions](complete-all-51-source-decisions.csv.gz) |
[Complete unchanged 2026 model query](complete-2026-model-estimates.csv.gz)

Every state and D.C. retains its existing **34 conditional 2026 group estimates**;
the separate country scope brings the query to 1,768 rows. These remain models,
not measured nationwide demographic turnout. The complete preceding 2026 study
is also inside the ZIP, unchanged. No historical GitHub download is replaced.

## Additional numerical evidence

| Source | Complete new query | Meaning |
| --- | --- | --- |
| Louisiana | [11,349 race/group observations](complete-LA-2026-native-race-participation.csv.gz) | State, 64 parishes and 3,718 native precinct records; 11,154 precinct/group observations newly exposed in this export. State/parish groups were already available. |
| Arkansas | [1,824 age/sex observations for 2022, 2024 and 2026](complete-AR-early-age-sex-2022-2024-2026.csv.gz) | State and all 75 counties; source-reported early in-person and accepted absentee counts, not full-election turnout. |
| South Carolina | [10,152 race/area/scope/activity queries](complete-SC-2026-race-absentee-activity.csv.gz) | Absentee applications, issued ballots and returned ballots; not accepted/counted votes or a turnout rate. |

Louisiana's statewide source-registered fractions are White 961,891 / 1,857,434
(51.79%), Black 463,358 / 936,941 (49.45%), and Other race 75,275 / 191,623
(39.28%). The denominator is the report's post-election active/inactive stock,
not independently qualified legal eligibility. No count-update clock is supplied.
Zero-stock rates remain unavailable. Native race is not mapped to CPS's exclusive
race/Hispanic categories. Native precinct identifiers do not qualify new polygons.

Arkansas's demographic coverage and registration stocks differ from its whole-source
totals. The 2026 age counts omit 643 of the 612,962 reported early counts, and sex
counts omit 3,032 despite retaining the separate native "Not listed" category.
The demographic stock is 1,854,135, versus a separate whole-source stock of
1,845,417; its age/sex partitions also differ. Every difference is retained in
[456 complete frame checks](complete-AR-source-frame-checks.csv.gz). Count/stock
ratios are unqualified diagnostics. Current October stocks are **never used as
2022/2024 denominators**. TurnoutTracker is a third-party source paid for by the
Democratic Party of Arkansas, not the state elections office. Its modeled
"Likely ethnicity," registration-recency classifications and allocated historical
legislative districts are excluded. Data run through November 2, 2026; the native
publication clock is November 3 at 10:23, UTC-06:00.

South Carolina's nine native race views include ALL and eight categories, including
Unknown. Total, non-UOCAVA and UOCAVA overlap hierarchically; applications and ballots
are different measures. The all-race returned-ballot count is 44,014, not a count
of accepted votes. Blank cells stay missing and zeros stay zero. No unmatched
registration table is joined to manufacture turnout.

## Nationwide source status

The ledger retains every state/DC, the sources actually inspected, acquired versus
held observations, and the complete existing 2026 model links. A search result is
not a numerical input. An inspected source's absence or denial does not prove that
all data in that state are unavailable. North Carolina's previously delivered
history/registered-stock evidence remains included in the preceding study.

The SC history portal lists elections only through 2024. The inspected RDH/L2 page
describes older aggregated voter-file histories, not a qualified November 2026
all-state turnout product. The RI page's declared map filters a primary-election
location layer; it is not admitted as general-election demographic turnout. Actual
access holds for other inspected products remain in the source observation ledger,
with no invented numerical substitutes. Full-election age/race/sex denominators
and education/income/religion measurements are not manufactured for missing states.

## Reproduce offline

Extract the ZIP and use Python 3.12:

```sh
python3.12 code/replay.py --package . --output reproduced
```

The command runs four focused tests, verifies every input/member checksum, and
reproduces all eight outputs with network/DNS/child-process operations blocked.
LA/SC counts are reread from complete original workbooks. AR is selected-factual
replay, not extraction of excluded publisher application code or a new voter-file
reduction. Its complete used state/county/day/age/sex facts are included. The
preceding model archive is verified/copied, not refitted. This checks source and
accounting fidelity, not independent population or individual-history validation.

Sources: [LA statewide catalog](https://electionstatistics.sos.la.gov/default.aspx?Stats=Post_Election_Statistics&Type=Statewide),
[SC participation catalog](https://scvotes.gov/elections-statistics/voter-participation/),
[Arkansas source](https://www.turnouttracker.com/),
[preceding complete 2026 study](https://github.com/hanshanley/voter-participation/releases/tag/participation2026-primary-20261210).
The website's defaults, earlier estimates and all prior releases remain unchanged.

Other complete GitHub downloads remain available:
[2026 population-reference alternatives](https://github.com/hanshanley/voter-participation/releases/tag/participation2026-population-20261210)
and [nationwide precinct statistical validation](https://github.com/hanshanley/voter-participation/releases/tag/precinct-demographic-validation-20261211-01).
