# Collector state publication recovery

Collection [48875546549](https://github.com/hanshanley/voter-participation/actions/runs/48875546549)
completed acquisition but failed publication: its complete collector state was
461,127,083 decoded bytes, exceeding the unchanged 400,000,000-byte guard.
The original failed run and its artifact remain preserved; it is not relabeled
successful.

## Lossless correction

[Producer 7663a46](https://github.com/hanshanley/voter-participation/commit/7663a46edfff4a80d4370117c5c5c83feddf0eda)
indexes identical same-source product/feed factual bodies by checksum rather than
storing them twice. All payloads and source metadata remain present. Hydration
restores every original field, compaction is idempotent, and corrupt, missing,
recursive or conflicting references fail closed. No size guard was raised.
The same captured state now occupies 343,314,815 decoded bytes.

The saved capture was repackaged without source requests. All 23 complete output
bodies and the original collection timestamp, 2026-12-11T21:06:43.264914+00:00,
remain unchanged. A fresh extracted replay reproduces those outputs with external
operations blocked. All 91 intake tests pass locally. Actual hosted recovery
[48884181060](https://github.com/hanshanley/voter-participation/actions/runs/48884181060)
passes 1,654 tests and 55 subtests, activates the staged packet and **skips source
collection**. Later durable source-access stops remain preserved.

The downstream publisher is
[48887567253](https://github.com/hanshanley/margin_of_error/actions/runs/48887567253).
It succeeds and consumes the exact recovered source. All 644 archive members
and 90 public count/native files verify; all 320 outputs reproduce from a fresh
extraction with network operations blocked and zero network requests. Actual
production readers at 390px and 1280px accept all 51 jurisdiction vectors,
including 38,648 count records, with no automatic-runtime rejection or response
override. The source and runtime receipts distinguish these acceptance stages.
No website build, model refit or new geographic join was started.

## Full numerical downloads

[Complete recovered source packet, 80,659,124 bytes](https://raw.githubusercontent.com/hanshanley/voter-participation/126ef95028acb157b69649d7488888850ae6fb79/snapshots/ccfd6fbb081af8b1293a18ee639a37e8edfa10831d84e3a2ed73acbddd774210/complete-results.zip)
contains complete source facts, all numerical queries, exact code, tests and
offline replay. SHA256:
`0bf1a431d1e553a27754f7610bcc0d50ed4ea9967d3d107ced66f5ff871100ba`.
Its [commit-pinned pointer](https://raw.githubusercontent.com/hanshanley/voter-participation/577032ac7855a90299cd0eacc6c26c10b0e7af0e/latest.json)
links every complete output with byte/hash pins. These are full downloads, not
metadata substitutes.

[Complete recovered runtime, 396,887,685 bytes](https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-13cf4dd2e965923f322898aa71895e88b87c93ac8780c5f856d12661ed4836fa/complete-analysis.zip)
is anonymously byte-verified and server-immutable. SHA256:
`ae5579183088aa86c5f7a274a145ca2767e3340e2494ca2032d2dcf63b35e649`.
It preserves the complete source packet, all numerical inputs, exact code and
the full 320-output offline replay, not just this recovery report.

The separately published
[all-state demographic source expansion](https://github.com/hanshanley/voter-participation/tree/65495d494337b3334b684dfc4dfd7ab77eaa6e41/data/state-demographic-sources/20261211-01)
retains every state/DC, all 1,768 conditional 2026 estimates and the complete
preceding study, with additional Louisiana, South Carolina and Arkansas source
queries. All prior releases and full-data links remain available.

This is storage/publication recovery, not a new statistical fit, population
qualification, precinct polygon join or website-default change. Native measures,
source clocks, uncertainty, missing values and scientific holds remain distinct.
