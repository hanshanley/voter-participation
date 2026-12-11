All-state 2026 participation update repair

Complete current runtime, all 320 numerical outputs, inputs, code, tests and offline replay:
https://github.com/hanshanley/margin_of_error/releases/download/automatic-participation-7d5ee121cfd71a85152fc8b945ade8d2115a68f9db25581c2d800b36a2e0f674/complete-analysis.zip
SHA256: b432b15a371132f18dbd52e5fc0fbc1df715f295195ad42cff46a4e606a63c59

Extract that entire ZIP, then use its documented Python 3.12 command:
python3.12 code/reproduce.py --replay-package . --output reproduced

All 1,768 conditional 2026 demographic estimates and offline reader:
https://github.com/hanshanley/voter-participation/releases/tag/participation2026-primary-20261210

All 2,184 population-reference alternatives, complete original inputs and historical comparisons:
https://github.com/hanshanley/voter-participation/releases/tag/participation2026-population-20261210

Commit-pinned complete research archive backups:
https://raw.githubusercontent.com/hanshanley/voter-participation/f6a07cbad36e1e85822a12685cb26ad71702b20d/data/participation2026-primary/20261210-01/complete-analysis.zip
https://raw.githubusercontent.com/hanshanley/voter-participation/a98199536b6727214b86b065ad69536e9e900f73/data/participation2026-population/20261210-01/complete-analysis.zip

The two complete CSVs here audit all 52 country/state/DC scopes and 306 state/mode frames.
They supplement, never replace, the complete numerical downloads above.
DC has participation data but no voting House seat. Missing local data are not zero.
The newest demographic research remains a separate conditional product, not a silently replaced live Groups default.
