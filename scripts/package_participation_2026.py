"""Package the complete2026primary reader, native aggregate evidence and queries."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import zipfile


REPRODUCE='''import hashlib,io,json,os,socket,subprocess,sys,tempfile,unittest,zipfile
from pathlib import Path
root=Path(__file__).resolve().parent
if sys.version_info<(3,12):raise RuntimeError('CPython3.12+required')
for name,pin in json.loads((root/'checksums.json').read_text()).items():
 body=(root/name).read_bytes()
 if pin!=dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest()):raise ValueError('Changed packet member:'+name)
attempts=[]
def deny(*a,**k):
 attempts.append('external operation');raise RuntimeError('Offline replay forbids external operations')
socket.socket=socket.create_connection=socket.getaddrinfo=deny
subprocess.Popen=subprocess.run=subprocess.call=deny
os.system=os.popen=deny
sys.path.insert(0,str(root))
suite=unittest.defaultTestLoader.discover(str(root/'tests'),pattern='test_participation_2026_primary.py')
if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():raise RuntimeError('2026tests failed')
from scripts.participation_2026_primary import build
from scripts.build_all_state_group_reader import build as reader
with tempfile.TemporaryDirectory() as temporary:
 base=Path(temporary);out=base/'results';build(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Numerical replay differs:'+name)
 with zipfile.ZipFile(root/'inputs/model-analysis.zip') as archive:
  original=base/'original-repair.zip';original.write_bytes(archive.read('original-repair.zip'))
  old=base/'legacy-results';old.mkdir();(old/'complete-all-state-group-estimates.csv').write_bytes(archive.read('results/complete-all-state-group-estimates.csv'))
  legacy_body=archive.read('index.html')
 page=base/'index.html';reader(original,out,page,focus2026=True)
 if page.read_bytes()!=(root/'index.html').read_bytes():raise ValueError('2026reader replay differs')
 legacy=base/'legacy.html';reader(original,old,legacy)
 if legacy.read_bytes()!=legacy_body:raise ValueError('Legacy reader behavior changed')
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',numerical_outputs=len(expected),reader_byte_identical=True,legacy_reader_byte_identical=True,external_operations=len(attempts))))
'''


def encoded(value):return (json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()


def pin(body):return dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())


def build(repository,work,output):
    output.mkdir(parents=True)
    members={'reproduce.py':REPRODUCE.encode()}
    for path in sorted((work/'inputs').iterdir()):members['inputs/'+path.name]=path.read_bytes()
    for path in sorted((work/'results').iterdir()):members['results/'+path.name]=path.read_bytes()
    for name in ('README.txt','index.html','independent-verification.json','browser-acceptance.json'):
        members[name]=(work/name).read_bytes()
    for name in ('participation_2026_primary.py','build_all_state_group_reader.py','package_participation_2026.py'):
        members['scripts/'+name]=(repository/'scripts'/name).read_bytes()
    members['tests/test_participation_2026_primary.py']=(repository/'tests/test_participation_2026_primary.py').read_bytes()
    members['checksums.json']=encoded({name:pin(body) for name,body in sorted(members.items())})
    with zipfile.ZipFile(output/'complete-analysis.zip','x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,body in sorted(members.items()):
            entry=zipfile.ZipInfo(name,date_time=(2026,12,10,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED
            entry.external_attr=0o644<<16;archive.writestr(entry,body,compresslevel=9)
    for path in sorted((work/'results').glob('*.csv')):(output/(path.name+'.gz')).write_bytes(gzip.compress(path.read_bytes(),mtime=0))
    for name in ('README.txt','index.html'):(output/name).write_bytes((work/name).read_bytes())
    (output/'summary.json').write_bytes((work/'results/summary.json').read_bytes())
    receipt={p.name:pin(p.read_bytes()) for p in sorted(output.iterdir())}
    (output/'download.json').write_bytes(encoded(receipt));return receipt


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('repository','work','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args();print(json.dumps(build(args.repository,args.work,args.output)))
