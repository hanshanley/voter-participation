"""Package complete2026population alternatives, native life tables and retained sensitivities."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import zipfile


REPRODUCE='''import hashlib,importlib.util,json,os,shutil,socket,subprocess,sys,tempfile,unittest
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
sys.path.insert(0,str(root));os.environ['CPS2026_LIFE_TABLE_INPUTS']=str(root/'inputs')
suite=unittest.defaultTestLoader.discover(str(root/'tests'),pattern='test_participation_2026_population.py')
if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():raise RuntimeError('Population tests failed')
from scripts.participation_2026_population import build
from scripts.participation_2026_life_tables import read_table
from scripts.build_2026_population_reader import build as reader
from verify_independently import verify
tables=json.loads((root/'inputs/native-life-table-cells.json').read_text())
for year,rows in tables.items():
 if read_table((root/('inputs/CDC-life-table-'+year+'-Table01.xlsx')).read_bytes(),int(year))!=rows:raise ValueError('Native life-table replay differs')
def compare(actual,expected):
 names={p.name for p in expected.iterdir()}
 if {p.name for p in actual.iterdir()}!=names:raise ValueError('Output inventory differs')
 for name in sorted(names):
  if (actual/name).read_bytes()!=(expected/name).read_bytes():raise ValueError('Numerical replay differs:'+name)
 return len(names)
with tempfile.TemporaryDirectory() as temporary:
 base=Path(temporary);out=base/'results';build(root/'inputs',out);count=compare(out,root/'results')
 page=base/'index.html';reader(root/'inputs',out,page)
 if page.read_bytes()!=(root/'index.html').read_bytes():raise ValueError('Reader replay differs')
 independent=verify(root/'inputs',out)
 old_inputs=base/'older-inputs';shutil.copytree(root/'inputs',old_inputs)
 for path in (root/'older-period-sensitivity/inputs').iterdir():shutil.copyfile(path,old_inputs/path.name)
 spec=importlib.util.spec_from_file_location('older_population',root/'older-period-sensitivity/implementation.py');older=importlib.util.module_from_spec(spec);spec.loader.exec_module(older)
 old_out=base/'older-results';older.build(old_inputs,old_out);old_count=compare(old_out,root/'older-period-sensitivity/results')
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',numerical_outputs=count,older_sensitivity_outputs=old_count,native_life_table_rows=sum(map(len,tables.values())),reader_byte_identical=True,independent_checks=independent['independent_checks'],external_operations=len(attempts))))
'''


def encoded(value):return (json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()


def pin(body):return dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())


def build(repository,work,output):
    output.mkdir(parents=True)
    members={'reproduce.py':REPRODUCE.encode()}
    for path in sorted((work/'inputs-final').iterdir()):members['inputs/'+path.name]=path.read_bytes()
    for path in sorted((work/'results-publication').iterdir()):members['results/'+path.name]=path.read_bytes()
    for path in sorted((work/'older-period-sensitivity').rglob('*')):
        if path.is_file():members['older-period-sensitivity/'+path.relative_to(work/'older-period-sensitivity').as_posix()]=path.read_bytes()
    for name in ('README.txt','index.html','verify_independently.py','independent-final-verification.json','independent-native-age-final.json',
                 'CDC-native-qualification-final.json','browser-final-acceptance.json','source-receipts.json','protocol-freeze.json',
                 'survival-freeze.json','survival-final-freeze.json'):
        members[name]=(work/name).read_bytes()
    for name in ('participation_2026_population.py','participation_2026_life_tables.py','build_2026_population_reader.py','package_2026_population.py',
                 'all_state_group_pooling.py','repaired_demographic_participation.py','demographic_repair_sources.py'):
        members['scripts/'+name]=(repository/'scripts'/name).read_bytes()
    members['tests/test_participation_2026_population.py']=(repository/'tests/test_participation_2026_population.py').read_bytes()
    members['checksums.json']=encoded({name:pin(body) for name,body in sorted(members.items())})
    with zipfile.ZipFile(output/'complete-analysis.zip','x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,body in sorted(members.items()):
            entry=zipfile.ZipInfo(name,date_time=(2026,12,10,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED
            entry.external_attr=0o644<<16;archive.writestr(entry,body,compresslevel=9)
    for path in sorted((work/'results-publication').glob('*.csv')):(output/(path.name+'.gz')).write_bytes(gzip.compress(path.read_bytes(),mtime=0))
    for name in ('README.txt','index.html'):(output/name).write_bytes((work/name).read_bytes())
    (output/'summary.json').write_bytes((work/'results-publication/summary.json').read_bytes())
    receipt={p.name:pin(p.read_bytes()) for p in sorted(output.iterdir())}
    (output/'download.json').write_bytes(encoded(receipt));return receipt


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('repository','work','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args();print(json.dumps(build(args.repository,args.work,args.output)))
