"""Package corrected 2026 group participation: matched eligible-population frame and evidence tiers."""

import argparse
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import tempfile
import zipfile

from scripts.all_state_group_pooling import FRAMES, LIMITED_N, SUPPORTED_N, build

PINS={'original-repair.zip':'6a81e6a4a06bb0198905828cc2a99ef142af510a1bb79278a96ca832f2d7faff',
      'predecessor-pooling.zip':'1b1333c6f3f3c78e31e5692793c8557c2755fb21e587ec2781ff2507b3f6cbe3',
      'independent-population-alternatives.csv.gz':'b6143ad69f35186403f67d6f4f266fc7b8af5b78f1b7c332feb379c7f6725990'}
UNCHANGED=('complete-rolling-historical-predictions.csv','complete-rolling-historical-scores.csv',
           'complete-historical-selection.csv','complete-state-improvement-decisions.csv')
CODE=('scripts/all_state_group_pooling.py','scripts/repaired_demographic_participation.py',
      'scripts/package_2026_corrected_participation.py','tests/test_all_state_group_pooling.py')
TARGET=dict(election_year=2026,election_date='2026-11-03',election_type='general-midterm',
            measure='conditional_modeled_within_group_participation')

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
if not unittest.TextTestRunner(verbosity=1).run(suite).wasSuccessful():raise RuntimeError('Model tests failed')
from scripts.package_2026_corrected_participation import compute
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';compute(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Numerical replay differs:'+name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',numerical_outputs=len(expected),external_operations=len(attempts))))
'''


def pin(body):return dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())


def encoded(value):return (json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()


def rows(body):return list(csv.DictReader(io.StringIO(body.decode())))


def csv_body(data):
    stream=io.StringIO(newline='');writer=csv.DictWriter(stream,fieldnames=list(data[0]),lineterminator='\n')
    writer.writeheader();writer.writerows(data);return stream.getvalue().encode()


def key(row):return row['state'],row['dimension'],row['group']


def verified_inputs(inputs):
    bodies={name:(Path(inputs)/name).read_bytes() for name in PINS}
    for name,sha in PINS.items():
        if hashlib.sha256(bodies[name]).hexdigest()!=sha:raise ValueError('Changed pinned input:'+name)
    return bodies


def compute(inputs,output):
    bodies=verified_inputs(inputs)
    with zipfile.ZipFile(io.BytesIO(bodies['predecessor-pooling.zip'])) as archive:
        predecessor={name.removeprefix('results/'):archive.read(name) for name in archive.namelist() if name.startswith('results/')}
        if archive.read('original-repair.zip')!=bodies['original-repair.zip']:raise ValueError('Predecessor used a different original')
    independent=[r for r in rows(gzip.decompress(bodies['independent-population-alternatives.csv.gz']))
                 if r['case']=='2026_VEP_static_composition']
    with tempfile.TemporaryDirectory() as temporary:
        legacy,corrected=Path(temporary)/'legacy',Path(temporary)/'corrected'
        build(Path(inputs)/'original-repair.zip',legacy,FRAMES[1])
        build(Path(inputs)/'original-repair.zip',corrected,FRAMES[0])
        for name in (*UNCHANGED,'complete-2026-expanded-scenarios.csv'):
            if (legacy/name).read_bytes()!=predecessor[name]:raise ValueError('Legacy frame no longer reproduces predecessor:'+name)
        for name in UNCHANGED:
            if (corrected/name).read_bytes()!=predecessor[name]:raise ValueError('Historical validation changed with the2026frame:'+name)
        old={key(r):r for r in rows(predecessor['complete-all-state-group-estimates.csv'])}
        columns=list(next(iter(old.values())))
        legacy_rows=rows((legacy/'complete-all-state-group-estimates.csv').read_bytes())
        if csv_body([{c:r[c] for c in columns} for r in legacy_rows])!=predecessor['complete-all-state-group-estimates.csv']:
            raise ValueError('Legacy frame no longer reproduces predecessor estimates byte-for-byte')
        new={key(r):r for r in rows((corrected/'complete-all-state-group-estimates.csv').read_bytes())}
        check={key(r):r for r in independent}
        if set(check)!=set(new):raise ValueError('Independent cross-check scope differs')
        largest=max(abs(float(check[k]['conditional_pct'])-float(new[k]['conditional_pct'])) for k in new)
        if largest>1e-9:raise ValueError('Corrected frame disagrees with the independent2026VEP calculation')
        estimates=[dict(TARGET,**new[k]) for k in sorted(new)]
        comparison=[]
        for k in sorted(new):
            before,after=old[k],new[k]
            comparison.append(dict(state=k[0],dimension=k[1],group=k[2],
                                   legacy_frame='CPS2024-civilian-citizen',legacy_conditional_pct=float(before['conditional_pct']),
                                   legacy_assumed_group_population=float(before['assumed_group_population']),
                                   corrected_frame=after['population_frame'],corrected_conditional_pct=float(after['conditional_pct']),
                                   corrected_assumed_group_population=float(after['assumed_group_population']),
                                   change_pp=float(after['conditional_pct'])-float(before['conditional_pct']),
                                   independent_2026_VEP_static_pct=float(check[k]['conditional_pct']),
                                   evidence_tier=after['evidence_tier'],evidence_support_cases=int(after['evidence_support_cases']),
                                   reported_state_estimate_pct=float(after['reported_state_estimate_pct']) if after['reported_state_estimate_pct'] else None))
        output.mkdir(parents=True)
        (output/'complete-2026-corrected-estimates.csv').write_bytes(csv_body(estimates))
        (output/'complete-2026-frame-correction-comparison.csv').write_bytes(csv_body(comparison))
        (output/'complete-2026-corrected-scenarios.csv').write_bytes((corrected/'complete-2026-expanded-scenarios.csv').read_bytes())
        for name in UNCHANGED:(output/name).write_bytes((corrected/name).read_bytes())
        model_summary=json.loads((corrected/'summary.json').read_bytes())
    states=[r for r in comparison if r['state']!='US']
    tiers={}
    for row in comparison:
        label=('US' if row['state']=='US' else 'state')+':'+row['evidence_tier'];tiers[label]=tiers.get(label,0)+1
    summary=dict(TARGET,model_rows=len(estimates),scopes=len({r['state'] for r in comparison}),
                 population_frame=FRAMES[0],population_frame_total=model_summary['population_frame_total'],
                 ballots=model_summary['ballots'],implied_overall_pct=100*model_summary['ballots']/model_summary['population_frame_total'],
                 legacy_frame_reproduced_exactly=True,historical_validation_unchanged=True,
                 independent_2026_VEP_max_abs_difference_pp=largest,
                 state_change_pp_range=[min(r['change_pp'] for r in states),max(r['change_pp'] for r in states)],
                 supported_case_threshold=SUPPORTED_N,limited_case_threshold=LIMITED_N,evidence_tiers=dict(sorted(tiers.items())),
                 reported_state_rows=sum(r['reported_state_estimate_pct'] is not None for r in states),
                 withheld_state_rows=sum(r['reported_state_estimate_pct'] is None for r in states),
                 country=[dict(dimension=r['dimension'],group=r['group'],legacy_pct=r['legacy_conditional_pct'],
                               corrected_pct=r['corrected_conditional_pct'],evidence_tier=r['evidence_tier'])
                          for r in comparison if r['state']=='US'],
                 measured_group_turnout=False,group_eligibility_independently_qualified=False,source_priors_refitted=False)
    (output/'summary.json').write_bytes(encoded(summary))
    return summary


def package(repository,inputs,output,readme):
    output.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as temporary:
        results=Path(temporary)/'results';summary=compute(inputs,results)
        members={'reproduce.py':REPRODUCE.encode(),'README.txt':Path(readme).read_bytes()}
        members.update({'inputs/'+name:(Path(inputs)/name).read_bytes() for name in PINS})
        members.update({name:(Path(repository)/name).read_bytes() for name in CODE})
        members.update({'results/'+p.name:p.read_bytes() for p in sorted(results.iterdir())})
        members['checksums.json']=encoded({name:pin(body) for name,body in sorted(members.items())})
        with zipfile.ZipFile(output/'complete-analysis.zip','x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
            for name,body in sorted(members.items()):
                entry=zipfile.ZipInfo(name,date_time=(2026,12,16,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED
                entry.external_attr=0o644<<16;archive.writestr(entry,body,compresslevel=9)
        for name in ('complete-2026-corrected-estimates.csv','complete-2026-frame-correction-comparison.csv',
                     'complete-2026-corrected-scenarios.csv'):
            (output/(name+'.gz')).write_bytes(gzip.compress((results/name).read_bytes(),mtime=0))
        (output/'summary.json').write_bytes((results/'summary.json').read_bytes())
    (output/'README.txt').write_bytes(Path(readme).read_bytes())
    receipt={p.name:pin(p.read_bytes()) for p in sorted(output.iterdir())}
    (output/'download.json').write_bytes(encoded(receipt));return summary,receipt


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    run=sub.add_parser('compute');run.add_argument('--inputs',type=Path,required=True);run.add_argument('--output',type=Path,required=True)
    pack=sub.add_parser('package')
    for name in ('repository','inputs','output','readme'):pack.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    if args.command=='compute':print(json.dumps({k:v for k,v in compute(args.inputs,args.output).items() if k!='country'}))
    else:
        summary,receipt=package(args.repository,args.inputs,args.output,args.readme)
        print(json.dumps({'complete-analysis.zip':receipt['complete-analysis.zip'],'withheld_state_rows':summary['withheld_state_rows']}))
