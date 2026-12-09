December 9, 2026 voting-data update audit

This packet checks all 50 states against the November 27 published snapshot,
all 52 UF jurisdictions (including separate D.C. and United States rows), and
the official 2026 Alabama county-ballot report that image-only link discovery
previously missed. Complete source decisions and every Alabama reporting-unit
reconciliation are included, not just changed rows or metadata.

The official Alabama report reconciles all 67 counties to 1,694,318 ballots,
3,854,588 registered voters and 54,107 absentee ballots. The original source
spelling "Tucsaloosa" remains in the retained PDF/native text. The admitted
county identity is Tuscaloosa. The original election-night observation remains
in the complete administrative query set, explicitly superseded rather than
deleted or added to the newer total.

The existing precinct archive is not forced to agree: Tallapoosa's reporting
units sum 300 ballots higher than the official county control, and the same
300-ballot difference propagates to the state archive sum. Those discrepancies
remain flagged. No residual is distributed to precincts or demographic groups.

Official administrative counts and UF estimated turnout benchmarks are distinct
sources. The statewide switching/no-counted-ballot model continues to use its
declared UF ballot/VEP benchmark and whole-state House inputs. Matching those
inputs is not validation of individual voter histories. New House totals cannot
establish demographic turnout; old source/inventory/round holds remain explicit.

Offline reproduction (CPython 3.12; existing pypdf, xlrd and openpyxl dependencies):
python reproduce.py --inputs inputs --output reproduced

Compare every reproduced file byte-for-byte with outputs/. Source and code pins
are in checksums.json. The separate complete automatic-analysis download in the
delivery receipt contains every source/count/model query and the full runtime
replay, not only this focused update audit. No private respondent data are included.
