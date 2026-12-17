SWITCHING VS STAY-HOME DATA: FIRST BATCH (NORTH CAROLINA PILOT + BENCHMARKS)

This is the first data batch from docs/SWITCHING_DATA_PLAN.md. It collects
public aggregate data only. No individual voter records were acquired, no
account or payment was used, and no recorded source stop was retried.
It contains data, not switching or stay-home estimates.

NORTH CAROLINA PILOT (2022, 2024, 2026 general elections)
Sources: NC State Board of Elections public files, all pinned by SHA256.
- Precinct results (results_pct) for all three elections. Votes are split by
  election day, early voting, mail and provisional.
- Aggregate history statistics: voters credited with voting, by home
  precinct, voting method, party registration, age, race and sex. Credited
  voters: 3,786,905 (2022), 5,705,861 (2024), 4,238,931 (2026).
- Aggregate registration statistics for the same groups.
- Precinct boundary files for 2022 and 2024.

What the data show:
- Precinct labels link perfectly between results and history statistics in
  all three years (2,655 / 2,658 / 2,626 real precincts). They link to the
  same-year boundary file for 99.9% (2022) and 99.8% (2024) of precincts.
- 26.3% (2022), 31.0% (2024) and 27.9% (2026) of US House votes are reported
  in countywide absentee, early-voting, provisional or transfer units, not
  in home precincts. In 52 of 100 counties under 1% of House votes fall
  outside real precincts in all three elections. Those counties are the
  clean pilot area (nc-precinct-linkage.csv flags them).
- Only 2,509 of 2,626 2026 precincts match a 2024 boundary code.

Source defects, kept and handled explicitly: the history-statistics files
contain a stray NUL byte in the empty final field of 2 (2022), 15 (2024) and
22 (2026) rows. The builder blanks the NUL only in that position and refuses
a NUL anywhere else.

Not acquired, and why:
- 2026 precinct boundaries (SBE_PRECINCTS_20260824.zip) and official
  precinct-to-Census-block files: NC SBE lists them, but they sit behind a
  source stop recorded on December 11. Fetching them needs the owner's
  approval.
- Counts of who voted in both elections: these require voter-file history
  (plan decision D1). History statistics count each election separately.

VALIDATED BENCHMARK: PEW RESEARCH CENTER, 2022 MIDTERMS
Report, topline and detailed tables from "Republican Gains in 2022 Midterms
Driven Mostly by Turnout Advantage" (July 12, 2023). The panel matched 7,041
adult citizens to official turnout records for 2018, 2020 and 2022.
pew-2022-validated-benchmarks.json lists each figure with its report page;
the builder checks every quoted sentence against the PDF text:
- 68% of 2020 presidential voters voted in 2022: 71% of Trump voters, 67% of
  Biden voters.
- 95% of 2018 Republican and 92% of 2018 Democratic House voters stayed
  with their party in 2022; net switching moved the balance 1-2 points to
  the GOP. 6% of 2020-to-2022 voters crossed party lines.
These are national 2022 benchmarks for backtesting. CES 2026 and Pew's 2026
study are not yet published; CES 2022 and 2024 (with validated turnout) are
already used elsewhere in this project.

FILES
nc-federal-precinct-results.csv.gz   federal contests by precinct and method
nc-precinct-credited-voters.csv.gz   credited voters by precinct, method, party
nc-precinct-registration.csv.gz      registered voters by precinct and party
nc-precinct-linkage.csv.gz           precinct presence across sources and years
nc-county-outside-precinct-shares.csv.gz  House votes outside real precincts
pew-2022-validated-benchmarks.json, summary.json, input-pins.json,
fetch-receipts.jsonl (every request, including the stop that was honored)
complete-analysis.zip (GitHub release asset): all 20 original files, code,
tests and results. Unzip and run `python3.12 reproduce.py` with
pypdf==6.16.0; it checks every checksum and rebuilds all outputs offline.
