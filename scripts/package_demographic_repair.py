"""Package the complete corrected aggregate inputs, outputs, source and offline replay."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import zipfile


REPRODUCE = '''import hashlib,json,os,socket,subprocess,sys,tempfile,unittest
from pathlib import Path
root=Path(__file__).resolve().parent
if sys.version_info<(3,12):raise RuntimeError('CPython 3.12+ required')
pins=json.loads((root/'checksums.json').read_text())
for name,pin in pins.items():
 body=(root/name).read_bytes()
 if pin!=dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest()):raise ValueError('Changed packet member: '+name)
attempts=[]
def deny(*a,**k):
 attempts.append('external operation');raise RuntimeError('External operation blocked')
socket.socket=socket.create_connection=socket.getaddrinfo=deny
subprocess.Popen=subprocess.run=subprocess.call=deny
os.system=os.popen=deny
sys.path.insert(0,str(root))
suite=unittest.defaultTestLoader.discover(str(root/'tests'),pattern='test_repaired_demographic_participation.py')
if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():raise RuntimeError('Focused tests failed')
from scripts.repaired_demographic_participation import build
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';build(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Numerical replay differs: '+name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',outputs=len(expected),external_operations=len(attempts))))
'''


def pin(body):
    return dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest())


def build(repository, inputs, results, report, output):
    output.mkdir(parents=True)
    members = {'README.txt': report.read_bytes(), 'reproduce.py': REPRODUCE.encode()}
    for name in ('demographic_repair_sources.py', 'repaired_demographic_participation.py', 'package_demographic_repair.py'):
        members['scripts/' + name] = (repository / 'scripts' / name).read_bytes()
    name = 'test_repaired_demographic_participation.py'
    members['tests/' + name] = (repository / 'tests' / name).read_bytes()
    for folder, path in (('inputs', inputs), ('results', results)):
        for item in sorted(path.iterdir()):
            if item.is_file():
                members[folder + '/' + item.name] = item.read_bytes()
    members['checksums.json'] = (json.dumps({k: pin(v) for k, v in sorted(members.items())},
                                           sort_keys=True, indent=2) + '\n').encode()
    with zipfile.ZipFile(output / 'complete-analysis.zip', 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, body in sorted(members.items()):
            entry = zipfile.ZipInfo(name, date_time=(2026, 12, 10, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, body, compresslevel=9)
    for path in sorted(results.glob('*.csv')):
        (output / (path.name + '.gz')).write_bytes(gzip.compress(path.read_bytes(), mtime=0))
    pew = inputs / 'complete-public-Pew-RLS-composition.csv'
    (output / (pew.name + '.gz')).write_bytes(gzip.compress(pew.read_bytes(), mtime=0))
    (output / 'README.txt').write_bytes(report.read_bytes())
    (output / 'summary.json').write_bytes((results / 'summary.json').read_bytes())
    receipt = {p.name: pin(p.read_bytes()) for p in sorted(output.iterdir())}
    (output / 'download.json').write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('repository', 'inputs', 'results', 'report', 'output'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    result = build(args.repository, args.inputs, args.results, args.report, args.output)
    print(json.dumps({k: v for k, v in result.items() if k == 'complete-analysis.zip'}))
