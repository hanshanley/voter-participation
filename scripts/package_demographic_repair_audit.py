"""Package the complete independent audit and entire frozen repair predecessor."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import zipfile


REPRODUCE='''import hashlib,json,os,socket,subprocess,sys,tempfile,unittest
from pathlib import Path
root=Path(__file__).resolve().parent
if sys.version_info<(3,12):raise RuntimeError('CPython3.12+required')
pins=json.loads((root/'checksums.json').read_text())
for name,pin in pins.items():
 body=(root/name).read_bytes()
 if pin!=dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest()):raise ValueError('Changed packet member:'+name)
attempts=[]
def deny(*a,**k):
 attempts.append('external operation');raise RuntimeError('Offline replay forbids external operations')
socket.socket=socket.create_connection=socket.getaddrinfo=deny
subprocess.Popen=subprocess.run=subprocess.call=deny
os.system=os.popen=deny
sys.path.insert(0,str(root))
suite=unittest.defaultTestLoader.discover(str(root/'tests'),pattern='test_audit_demographic_repair.py')
if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():raise RuntimeError('Audit tests failed')
from scripts.audit_demographic_repair import build
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results'
 build(root/'complete-original-repair.zip',out,root/'public-national-income-allocation-inputs.csv')
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Numerical replay differs:'+name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',outputs=len(expected),external_operations=len(attempts))))
'''


def pin(body):
    return dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())


def build(repository,work,output):
    output.mkdir(parents=True)
    members={'reproduce.py':REPRODUCE.encode()}
    for name in ('complete-original-repair.zip','public-national-income-allocation-inputs.csv',
                 'AUDIT.txt','issue-ledger.json','protocol.json','frozen-evidence.json',
                 'source-audit-qualification.json','independent-audit-verification.json',
                 'actual-live-binding-acceptance.json','verify_audit_outputs.py'):
        members[name]=(work/name).read_bytes()
    for name in ('audit_demographic_repair.py','package_demographic_repair_audit.py'):
        members['scripts/'+name]=(repository/'scripts'/name).read_bytes()
    name='test_audit_demographic_repair.py'
    members['tests/'+name]=(repository/'tests'/name).read_bytes()
    for path in sorted((work/'calculations-final').iterdir()):
        members['results/'+path.name]=path.read_bytes()
    members['checksums.json']=(json.dumps({n:pin(b) for n,b in sorted(members.items())},indent=2,sort_keys=True)+'\n').encode()
    with zipfile.ZipFile(output/'complete-audit.zip','x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,body in sorted(members.items()):
            entry=zipfile.ZipInfo(name,date_time=(2026,12,10,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED
            entry.external_attr=0o644<<16;archive.writestr(entry,body,compresslevel=9)
    for path in sorted((work/'calculations-final').glob('*.csv')):
        (output/(path.name+'.gz')).write_bytes(gzip.compress(path.read_bytes(),mtime=0))
    for name in ('AUDIT.txt','issue-ledger.json','protocol.json'):
        (output/name).write_bytes((work/name).read_bytes())
    (output/'summary.json').write_bytes((work/'calculations-final/summary.json').read_bytes())
    receipt={p.name:pin(p.read_bytes()) for p in sorted(output.iterdir())}
    (output/'download.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    return receipt


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('repository','work','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    result=build(args.repository,args.work,args.output)
    print(json.dumps({'complete-audit.zip':result['complete-audit.zip']}))
