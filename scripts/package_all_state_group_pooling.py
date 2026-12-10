"""Package complete nationwide pooled estimates, comparisons, reader and offline replay."""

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
suite=unittest.defaultTestLoader.discover(str(root/'tests'),pattern='test_all_state_group_pooling.py')
if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():raise RuntimeError('Model tests failed')
from scripts.all_state_group_pooling import build
from scripts.build_all_state_group_reader import build as reader
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';build(root/'original-repair.zip',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Numerical replay differs:'+name)
 page=Path(temporary)/'index.html';reader(root/'original-repair.zip',out,page)
 if page.read_bytes()!=(root/'index.html').read_bytes():raise ValueError('Reader replay differs')
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',numerical_outputs=len(expected),reader_byte_identical=True,external_operations=len(attempts))))
'''


def pin(body):return dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())


def build(repository,work,output):
    output.mkdir(parents=True)
    original=repository/'data/demographic-participation-repair/20261210-01/complete-analysis.zip'
    members={'reproduce.py':REPRODUCE.encode(),'original-repair.zip':original.read_bytes()}
    for name in ('README.txt','protocol.json','protocol-freeze.json','index.html','independent-final-verification.json',
                 'final-browser-acceptance.json','reader-final-binding.json','verify_independently.py'):
        members[name]=(work/name).read_bytes()
    for name in ('all_state_group_pooling.py','build_all_state_group_reader.py','package_all_state_group_pooling.py','repaired_demographic_participation.py'):
        members['scripts/'+name]=(repository/'scripts'/name).read_bytes()
    members['tests/test_all_state_group_pooling.py']=(repository/'tests/test_all_state_group_pooling.py').read_bytes()
    for path in sorted((work/'results-verified').iterdir()):members['results/'+path.name]=path.read_bytes()
    members['checksums.json']=encoded({name:pin(body) for name,body in sorted(members.items())})
    with zipfile.ZipFile(output/'complete-analysis.zip','x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,body in sorted(members.items()):
            entry=zipfile.ZipInfo(name,date_time=(2026,12,10,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED
            entry.external_attr=0o644<<16;archive.writestr(entry,body,compresslevel=9)
    for path in sorted((work/'results-verified').glob('*.csv')):
        (output/(path.name+'.gz')).write_bytes(gzip.compress(path.read_bytes(),mtime=0))
    for name in ('README.txt','index.html','protocol.json'):(output/name).write_bytes((work/name).read_bytes())
    (output/'summary.json').write_bytes((work/'results-verified/summary.json').read_bytes())
    receipt={p.name:pin(p.read_bytes()) for p in sorted(output.iterdir())}
    (output/'download.json').write_bytes(encoded(receipt));return receipt


def encoded(value):return (json.dumps(value,indent=2,sort_keys=True)+'\n').encode()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('repository','work','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args();result=build(args.repository,args.work,args.output)
    print(json.dumps({'complete-analysis.zip':result['complete-analysis.zip']}))
