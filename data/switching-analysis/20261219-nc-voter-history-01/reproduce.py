"""Offline reproduction of decomposition.json from the published aggregate tables.

Run from the extracted complete-analysis.zip:  python3 reproduce.py
Uses only the Python standard library and no network. Recomputes the decomposition from transitions-statewide.csv,
continuing-voters-party-2022-by-2026.csv and the two bundled national-05 inputs, then checks the result is
byte-identical to the published decomposition.json and that every bundled file matches input-pins.json.
Rebuilding the aggregate tables themselves requires the NCSBE statewide files (see README.txt section 6).
"""

import hashlib
import json
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here / 'scripts'))
import switching_nc_voter_history_decomposition as decomp  # noqa: E402

pins = json.loads((here / 'input-pins.json').read_text())
for name, pin in pins['bundled'].items():
    data = (here / name).read_bytes()
    assert len(data) == pin['bytes'] and hashlib.sha256(data).hexdigest() == pin['sha256'], name
with tempfile.TemporaryDirectory() as tmp:
    decomp.decompose(here, here / 'national05', tmp)
    fresh = (Path(tmp) / 'decomposition.json').read_bytes()
assert fresh == (here / 'decomposition.json').read_bytes(), 'decomposition.json differs'
print('reproduced decomposition.json byte-for-byte;', len(pins['bundled']), 'bundled inputs verified')
