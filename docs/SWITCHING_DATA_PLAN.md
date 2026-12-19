# Data plan: switching versus stay-home estimates

[Remaining work](../REMAINING.md) | [Methods](../METHODOLOGY.md) | [Data](DATA.md)

## Progress

**December 17, first batch** ([data](../data/switching-data/20261217-01/)): North
Carolina 2022/2024/2026 precinct results, aggregate credited-voter and
registration statistics, and 2022/2024 boundaries; Pew's 2022 validated-voter
benchmarks. Results link to history statistics for every precinct. About
26-31% of NC House votes sit in countywide absentee, early-voting or
provisional units, but 52 counties put over 99% in home precincts in all three
years. Still blocked: NC 2026 boundaries and precinct-to-block files (behind a
recorded source stop; decision D4 below), precinct retention counts (D1), and
CES 2026 and Pew 2026 (not yet published).

D4. Retry the NC SBE boundary files behind the December 11 stop: allow or skip
(default: skip).

**December 17, first analysis** ([NC pilot](../data/switching-analysis/20261217-01/)):
observed NC turnout by registered party moved sharply toward Democrats
(Democrats 51.3% to 62.2%, Republicans 58.6% to 53.2%). Holding each party's 2022
vote margin fixed, that turnout composition explains +3.7 to +5.7 points of the
+22.8-point Senate margin swing; +17.1 to +19.2 points is vote-choice change
within registration groups (switching, unaffiliated shift, candidate effects).
Precinct ecological inference failed its 2020-to-2022 backtest against Pew and
is published only as a documented failure. [Version 02](../data/switching-analysis/20261217-02/)
replaces assumed loyalty with CES 2022 validated-voter margins by party and age:
turnout composition explains +4.9 points (+7.2 by party alone), about 16-32% of the
swing across all methods.

**December 17, five states** ([analysis](../data/switching-analysis/20261217-states-01/)):
Colorado, Kentucky, Louisiana, Maryland and NC publish turnout by registered party
for both years. Registered Democrats gained turnout ground in all five; turnout
composition explains about 23-47% of the swing in CO, MD and NC and about none in
KY and LA, where Democratic registration shrank and many registered Democrats vote
Republican. This release also corrects the NC pilot's party-only figure (+5.3,
not +7.2). Oregon and Delaware publish 2022 only; Nevada blocked access. The Census download host, held
after a single rate-limit response, is usable again for research downloads.

**December 17, NC model** ([analysis](../data/switching-analysis/20261217-nc-model-01/)):
a hierarchical ecological model of precinct Senate results on NC's counts of who
voted by registered party x race x age (36 groups, county and precinct effects,
overdispersion). It beats the party-only baseline on county holdout (8.2 vs 8.9
points in 2022, 6.0 vs 6.9 in 2026). Turnout mix explains +9.3 points (county
bootstrap 8.6-9.9) of the swing and vote choice +13.4; across four model variants
turnout explains about 31-41%. Precinct data cannot separate white Democrats from
white unaffiliated voters, and adding CES 2022 evidence for them barely moves the
split. Precinct-level splits cover 1,033 matched precincts.

**December 17, all states** ([current version](../data/switching-analysis/20261217-national-02/)): a county model
for all 50 states and DC (governor or Senate in both years in 39 states; county House results in DC and 10
states; a cross-office comparison only in ND, whose 2022 House race had no Democrat). Groups are race x age x college degree from ACS; turnout is
anchored to CPS 2022 and choice to CES 2022 validated voters. Because no 2026 survey exists yet, 2026 uses
the survey-anchored 2022 effects plus the change between purely ecological fits, the most accurate of three
methods when 2024 was treated as a pseudo-2026. Who voted explains about 33% (31-36%) of the +15.0-point
swing. Modeled changes in the White and Black shares of voters match official NC and LA counts within 0.4
points. Party registration is not in the groups; the NC precinct model shows that omission understates the
turnout share (41% vs 29% in NC).

**December 17, registered party** ([analysis](../data/switching-analysis/20261217-national-03/)): without party,
turnout differences between Democrats and Republicans inside a demographic group count as vote choice (in NC the
precinct model gives 26% for who voted without party and 41% with it). A party layer now uses official county counts
of who voted by party in NC, LA, MD and CO; given only county totals it reproduces NC's precinct result (9.28 vs 9.27
points). Party raises the turnout share in NC (28% to 40%) and CO (31% to 57%) and lowers it in LA (34% to 24%);
nationally 32.5% becomes 33.4%. A search of all party-registration states found no other state publishing county voters
by party for both years (AZ, FL, IA, MA, NV and NY refused automated access). Estimating voters by party from
registration alone failed validation in NC, LA and MD and is not used; voter files with vote history (decision D1)
remain the only route to party turnout in other states.

**December 18, exit-poll checks** ([analysis](../data/switching-analysis/20261217-national-04/)): state exit polls
(NBC News / National Election Pool, 45 states in 2026, 11 in 2022) agree with the model on how groups' votes moved
(+6.6 vs +7.0 points; correlation 0.63) but show almost no change in who voted, where the model shows a more diverse,
younger electorate. North Carolina's official records side with the model (White share of voters 77.3% to 71.2%;
model 75.0% to 68.8%; exit poll 74% to 73%). Used as evidence, 2024 exit polls made the 2024 test estimates worse,
so they are used only as a check.

**December 19, population on election day** ([analysis](../data/switching-analysis/20261217-national-05/)): earlier
versions paired each election with an ACS 5-year file centered two to four years earlier, which undercounted 2026
citizen adults and missed the aging electorate. Census population estimates (Vintage 2025), rolled to each election
date, now set county totals by age band while ACS keeps the race mix; state 2026 citizen adults then match the
independent UF voting-eligible population within 1.2% on average (3.5% before). Of three population treatments, a rule
fixed before comparing results (official race and 65+ shifts, held-out county turnout, the 2024 test) picked this one.
Who voted now explains about 28% (26-33%) of the swing, versus 33% in the earlier versions; the alternative
treatments give 33%, so 28-33% is the honest range.

## Why current estimates are not reliable

Before-and-after vote totals fit many different stories, including one with no
switching at all. All 89 comparable cases in the bounds analysis allow zero
switching. At state level, whether switching or staying home dominates survives
the 27 sensitivity cases in only 17 of 50 states. There is no national
decomposition. Better modeling of the same totals cannot fix this. The plan
below adds the data that narrows or removes the ambiguity.

| Missing evidence | What it unlocks | Workstream |
|---|---|---|
| Who voted in both elections, by precinct (turnout history) | Stay-home and new-voter counts become observed, not assumed | 4 |
| Validated individual panels (turnout and vote choice) | National and state benchmarks to test the model | 5 |
| Certified 2026 precinct ballots cast, all 51 jurisdictions | A precinct-level numerator for turnout | 1 |
| Matched 2022/2024 precinct results | The "before" side of each comparison | 2 |
| Election-specific precinct boundaries and crosswalks | Comparing the same places across years | 3 |
| Complete candidate, write-in and blank-ballot accounting | Removes uncontested and unreconciled-race distortions | 6 |

## Rules that apply to every workstream

- Every acquired source is pinned (bytes and SHA256) and published as complete
  downloads on GitHub, never as metadata only. Older releases stay unchanged.
- Default path: only free, public, aggregate sources. No accounts, purchases,
  requester attestations or retries of refused routes without approval.
- No individual records are published. Any approved record-level source is
  reduced locally to precinct counts, and only those counts are kept.
- Each state's use restrictions are followed (for example, non-commercial
  only). Missing data stays missing, never zero.
- Commits are authored by Hans W. A. Hanley without assistant attribution.

## Decisions needed from the project owner

| Decision | Options | Default until decided |
|---|---|---|
| D1. Public voter files with vote history | (a) aggregate statistics only; (b) download open-availability files and reduce them locally to precinct counts | (a) |
| D2. Free sources requiring an account (for example, Redistricting Data Hub) | allow or skip | skip |
| D3. Paid data (commercial voter-file vendors) | allow or skip | skip |

D1 matters most. Without it, Workstream 4 is limited to whatever aggregate
history statistics officials publish. Ballotpedia lists 21 states plus D.C.
with open voter-file availability (non-commercial use). North Carolina and
Ohio offer free downloads with vote history; New York, Oklahoma, Vermont,
Nevada, Florida and D.C. are free on request. Fees elsewhere range up to
thousands of dollars.

## Workstream 1: certified 2026 precinct results and ballots cast

1. For each jurisdiction, record the official certified canvass location,
   file format and certification status. Prefer statewide precinct files;
   use county canvasses where no statewide file exists.
2. Capture per precinct: ballots cast, registration, results by voting method
   (election day, early, mail, provisional), every candidate including
   write-ins, and blank and over-marked ballots where reported.
3. Record where absentee, early or central-count ballots are not assigned to
   home precincts, and keep those totals as separate units.
4. Cross-check against OpenElections and, once published, MEDSL 2026 precinct
   returns. The MEDSL 2024 release already covers all 50 states and D.C. with
   voting method.

Done when: each jurisdiction's precinct totals match its certified statewide
totals, or each difference is listed. Candidate votes are never treated as
ballots.

## Workstream 2: matched 2022 and 2024 precinct baselines

1. Qualify the existing 2022 and 2024 archives (12.3M and 18.4M source rows)
   against MEDSL 2022/2024 precinct returns and VEST precinct files.
2. Give each precinct a stable identifier per election that records its source
   label, county and boundary version.
3. Keep midterm-to-midterm (2022→2026) as the main comparison and
   presidential-to-midterm (2024→2026) as a sensitivity check.

Done when: each pilot state has one 2022 and one 2024 precinct table that
reconciles to certified totals.

## Workstream 3: boundaries and crosswalks

1. Collect election-specific precinct boundaries for 2022, 2024 and 2026 from
   state and county GIS offices and VEST (Redistricting Data Hub only if D2
   allows).
2. Build crosswalks through 2020 Census blocks, weighted by voting-age
   population, between each election's precincts. Record the share of each
   precinct that moves and the uncertainty this adds.
3. Get official district assignments for precincts split by redistricting:
   Texas Legislative Council precinct-by-district data, North Carolina's
   precinct-district split reports, and their equivalents elsewhere. The 9
   split NC precincts (19,946 votes) and the 30 Texas boundary holds are the
   first targets.

Done when: crosswalks conserve vote totals within a stated tolerance, and every
unallocated vote is reported.

## Workstream 4: precinct turnout-history transitions (stay-home and entry)

This is the most valuable dataset. For each precinct it gives the number of
registrants who voted in both 2022 and 2026, in 2022 only, or in 2026 only,
plus new and removed registrants. With these counts, staying home and new
voting are observed rather than modeled. Only the choices of switchers and of
departing or arriving voters remain unknown, so the switching bounds narrow
sharply.

Path A (no individual records):
1. Inventory official aggregate statistics on vote history and participation
   (the North Carolina tables already used here are an example). Add the
   jurisdiction-level EAVS 2026 data when published.
2. Ask election offices for aggregate precinct counts of voters by history
   pattern. Request counts only, never records.

Path B (only if D1 = b):
1. Pilot North Carolina and Ohio: free downloads with vote history and
   existing project infrastructure. North Carolina also records party
   registration.
2. Reduce each file locally to precinct counts by history pattern (and by
   party registration where available). Discard names, addresses and IDs
   immediately. Keep the file's checksum and processing code so the
   aggregation can be reproduced from the original.
3. Expand to other open-availability states in order of cost and quality.

Done when: retention counts reconcile with certified ballots cast for both
elections in each pilot state.

## Workstream 5: validated benchmarks (national and state)

1. Pew Research validated voters: the 2022 study matched panelists to turnout
   records for 2016-2022, and 7,041 panelists had turnout and vote choice in
   2018, 2020 and 2022. It found turnout differences, not switching, drove
   most Republican House gains. Use it to test the 2022 decomposition now;
   add the 2026 study when published.
2. Cooperative Election Study: public survey responses include validated
   turnout. Use CES 2022 and 2024 for backtests and CES 2026 when released,
   aggregated to cells as in current project practice.
3. AP VoteCast 2026 (already used) and public aggregate reports such as
   Catalist's "What Happened" (read and cite; no data purchase).

Done when: the model's national and state decompositions are scored against
each benchmark, and states that miss are flagged.

## Workstream 6: contest comparability

1. Use certified canvasses to reconcile the 137 House races where minor
   candidates and write-ins do not add up, and resolve the other 91 held races.
2. Label uncontested races, candidate changes, same-party matchups and
   ranked-choice rounds. Exclude them from switching estimates rather than
   reading candidate changes as voter behavior.
3. Compare the same office across years. Cross-office comparisons are
   sensitivity checks only.

## Workstream 7: operations

1. Restore or replace the stopped local update dispatcher
   (`com.hanshanley.participation-schedule-fallback`) so refreshes are timely.
2. Add the core estimate tests, which are not currently run by CI, to a
   GitHub Actions workflow.

## Order of work

1. Workstreams 5, 6 and 1 for certified statewide totals. These use public
   sources and give state and national checks.
2. Workstreams 2 and 3 for the pilot states (North Carolina and Ohio, plus D.C.,
   Idaho and New Mexico, which already have qualified precinct turnout).
3. Workstream 4 for the pilots, by Path A or, if approved, Path B.
4. Rerun the bounds and decomposition with observed retention, score them
   against Workstream 5, then expand state by state.

## When estimates can be published as reliable

- Precinct: a pilot precinct is reported only with observed retention counts,
  a crosswalk within tolerance, certified ballots and a same-office contest.
  Until then, publish bounds, not point estimates.
- State: the dominant mechanism must hold across sensitivity cases and agree
  with validated benchmarks within a stated error. Otherwise label it unresolved.
- Country: built from validated state results plus a national benchmark,
  covering every state and D.C. or clearly naming what is missing.
