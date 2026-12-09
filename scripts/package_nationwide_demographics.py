"""Package complete nationwide public aggregate inputs, queries, code and replay."""
import argparse
import ast
import gzip
import hashlib
import json
from pathlib import Path
import zipfile


README = '''NATIONWIDE DEMOGRAPHIC PARTICIPATION

Country, all 50 states and D.C.; participation, not partisan voting behavior.
Full historical source queries: CPS age/race-Hispanic/sex/education 2018-2024;
CES religion 2008-2024; CES family income 2020/2022/2024. Presidential and
midterm elections remain distinct. Older published histories remain available
in the existing explorer and earlier complete downloads.

2026 CONDITIONAL RESEARCH, NOT MEASURED GROUP TURNOUT
For each of six separate dimensions, reference population is the frozen 2024
CPS civilian adult-citizen total. Group shares partially pool source-weighted
local composition toward its same-source national composition:
  share_g = (n_state * local_share_g + lambda * national_share_g)/(n_state+lambda)
The central reference year is 2024; prior rates use 2022 self-reported yes divided
by FULL group source weight, including unknown voting responses. Prior rates
partially pool toward the same national group using lambda=25 raw-case units.
A common log-odds offset calibrates group scenario ballots to each state's
retained UF 2026 benchmark. This is not a new independent population estimate.
The complete protocol and every source receipt are inside inputs/.

All 324 prespecified assumption combinations are retained: reference/prior
2022 or 2024; pooling 25/100/500; unknown assignment 0/.5/1; prior contrast
.5/1/2; benchmark .97/1/1.03. Ranges are NOT confidence intervals or complete
uncertainty. Exact feasible limits condition on each assumed state partition.
U.S. group results sum all 51 state/DC models; they are not averaged rates.
Sample-zero public source cells can have modeled positive reference shares;
this is explicit borrowing, not measured population or recovery of private
withheld Civic cells. A nationally empty reference category remains unavailable.

Religion and income use citizen-filtered CES survey composition as a hypothetical
population reference. National adult weights are not independently state-
representative, and conversion to a CPS citizen frame is ASSUMED. Income is
family income, NOT household income; sex is not surveyed gender. The age
distribution is frozen as a hypothetical cross-section, not a same-person cohort.
Unknown demographics and unknown voting responses remain separate. No individual
religion/race is inferred from geography; no state model is spread onto precincts.
No Record of Voting and No Voter File are NOT confirmed individual nonvoting.

The 2022-to-2024 check hides target GROUP voting outcomes but supplies target
state total and group composition. This is a source-frame given-total backtest,
NOT independent population validation, 2026 validation or a prospective forecast.
Historical group percentages are public source descriptions, not design CIs.
Tiny source samples are explicit; source support screens are not precision rules.

Current SSRS/CNN religion-composition evidence is compared separately for five
compatible broad national categories, with D.C. excluded from BOTH terms. Those
scenarios disagree materially for some groups; neither is selected as truth.
The poll's outcome-calibrated weights are not independent validation. The
retained November 4 native timestamp is not a new December 9 source acquisition.
All 73 selected released composition tables are included, not metadata alone.

Historical/administrative data, the prior pilot and additional-evidence release,
old source masks, existing House switching models and downloads are unchanged.
No current measured nationwide demographic rate or national precinct map is claimed.
UF source: Michael McDonald, University of Florida Election Lab, CC BY 4.0;
retained 2026 v0.3 HTTP edition December 8, collected December 9. Native status
and count clocks remain in the full original row export, not inferred dates.
CPS: U.S. Census Bureau; CES cumulative: https://doi.org/10.7910/DVN/II2DB6,
public Berkeley SDA ces-cumulative-2024-v10 aggregate queries. Every exact URL,
filter, row/column/control, weighting choice, native body and hash is included.

REPRODUCE (CPython 3.12+, standard library):
  python3 reproduce.py
This verifies every member, blocks network/DNS/child-process operations, runs
the included focused tests and regenerates EVERY numerical output byte-for-byte.
The independent original-DOM verifier optionally requires beautifulsoup4.
No respondent files, personal identifiers or private model fits are included.
'''

REPRODUCE = '''import hashlib,json,os,runpy,socket,subprocess,sys,tempfile,unittest
from pathlib import Path
root=Path(__file__).resolve().parent
if sys.version_info<(3,12):raise RuntimeError('CPython 3.12 or newer is required')
pins=json.loads((root/'checksums.json').read_text())
for name,pin in pins.items():
 b=(root/name).read_bytes()
 if pin!=dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest()):raise ValueError('Changed packet member: '+name)
attempts=[]
def deny(*args,**kwargs):
 attempts.append('external operation');raise RuntimeError('Offline reproduction forbids external operations')
socket.socket=socket.create_connection=socket.getaddrinfo=deny
subprocess.Popen=subprocess.run=subprocess.call=deny
os.system=os.popen=deny
sys.path.insert(0,str(root))
suite=unittest.defaultTestLoader.discover(str(root/'tests'),pattern='test_nationwide_demographic_participation.py')
if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():raise RuntimeError('Focused tests failed')
from scripts.nationwide_demographic_participation import build
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';build(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Numerical replay differs: '+name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',outputs=len(expected),network_or_external_attempts=len(attempts))))
'''


def build(repository, inputs, results, output, verifier):
    output.mkdir(parents=True)
    members = {'README.txt': README.encode(), 'reproduce.py': REPRODUCE.encode(),
               'verify_nationwide.py': verifier.read_bytes()}
    queue, seen = ['nationwide_demographic_participation'], set()
    while queue:
        module = queue.pop()
        if module in seen:
            continue
        seen.add(module)
        path = repository / 'scripts' / (module + '.py')
        members['scripts/' + path.name] = path.read_bytes()
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.ImportFrom) and (node.module or '').startswith('scripts.'):
                queue.append(node.module.split('.')[1])
    members['tests/test_nationwide_demographic_participation.py'] = (
        repository / 'tests/test_nationwide_demographic_participation.py').read_bytes()
    for folder, source in [('inputs', inputs), ('results', results)]:
        for path in sorted(source.iterdir()):
            if path.is_file():
                members[folder + '/' + path.name] = path.read_bytes()
    pins = {name: dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest()) for name, body in sorted(members.items())}
    members['checksums.json'] = (json.dumps(pins, sort_keys=True, indent=2) + '\n').encode()
    with zipfile.ZipFile(output / 'complete-analysis.zip', 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, body in sorted(members.items()):
            entry = zipfile.ZipInfo(name, date_time=(2026, 12, 9, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, body, compresslevel=9)
    for path in sorted(results.glob('*.csv')):
        (output / (path.name + '.gz')).write_bytes(gzip.compress(path.read_bytes(), mtime=0))
    (output / 'viewer-data.json.gz').write_bytes(gzip.compress((results / 'viewer-data.json').read_bytes(), mtime=0))
    (output / 'README.txt').write_text(README)
    receipt = {p.name: dict(bytes=p.stat().st_size, sha256=hashlib.sha256(p.read_bytes()).hexdigest())
               for p in sorted(output.iterdir())}
    (output / 'download.json').write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('repository', 'inputs', 'results', 'output', 'verifier'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.repository, args.inputs, args.results, args.output, args.verifier)))
