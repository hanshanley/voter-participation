"""Package the complete research prototype, not a production turnout release."""

import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import platform
import shutil
import sys
import zipfile

import numpy as np

from scripts.build_demographic_pilot_viewer import build as build_viewer
from scripts.demographic_pilot_sources import encoded
from scripts.verify_national_demographic_pilot import verify


ROOT = Path(__file__).resolve().parents[1]
CODE = ('demographic_pilot_sources.py', 'national_demographic_pilot.py', 'precinct_ecological_pilot.py',
        'verify_national_demographic_pilot.py', 'build_demographic_pilot_viewer.py',
        'render_national_demographic_pilot.py', 'package_national_demographic_pilot.py', 'cps_state_groups.py')
TESTS = ('test_national_demographic_pilot.py', 'test_precinct_ecological_pilot.py', 'test_cps_state_groups.py')
README = '''NATIONAL-FIRST DEMOGRAPHIC PARTICIPATION RESEARCH PILOT

Open index.html in a browser. It works offline and starts with the United States;
the place control drills into all 50 states and D.C. for age and race/Hispanic
origin. Religion is a national source description and a conditional scenario;
state religion scenarios remain explicit holds, not geographic assignments.

This is NOT a qualified measurement of 2026 demographic turnout. Historical CPS
results describe reported voting among civilian noninstitutionalized adult
citizens; CES results distinguish self-reported voting from a voter-file record.
No Record of Voting conflates unmatched files and no turnout evidence. It does
not establish abstention. The cumulative source has no validated 2024 turnout.
Post-wave weights are unavailable in some years. Every native outcome, weight
selection, missing category and support decision is in the complete query set.

2026 CONDITIONAL SCENARIOS
Frozen 2024 CPS reference populations are combined with historical group odds
and each state's source-defined UF ballot benchmark. This assumes that those
ballots correspond to that civilian adult-citizen frame: this has NOT been
independently verified. CPS adult citizens are not legal VEP. The model is not a
2026 demographic population count, and source-frame/migration/eligibility and
recording error are not repaired by matching totals. Private CHEP respondent
records are not used; its native LIKELYVOTER classifier is not rebranded turnout.

The prespecified historical prior averages local and national source rates with
25 equivalent source cases, a regularization assumption, not a survey-design
variance calculation. Sensitivity varies reference/prior year, unknown-outcome
assignment, half/base/double contrasts and +/-3% ballot benchmarks. Exact
feasibility bounds use only the specified reference populations and totals.
Neither range is a confidence interval or complete source/transport uncertainty.
Groupwise extrema need not be jointly attainable. Age, race and religion are
separate marginal views; never add counts across those dimensions.

Religion shares are directly reported in CES, then scaled only as a hypothetical
to the national CPS reference population. No personal religious identity or
state religion population is assigned from a location, name or race. Its wide
prior/source sensitivity is material; no current religious turnout measurement
is claimed. "Nothing in Particular" is not the same as religion not reported.

PRECINCT ECOLOGICAL BACKTEST
2024 NC source fractions use 2022 priors; an additional locked 2022 midterm test
uses 2020 priors. Whole counties are held out, and group participation outcomes
are hidden from fitting. Source group registration margins and held-out total
participation are supplied. It tests allocation CONDITIONAL ON KNOWN TOTALS in
reconciled source subsets, not actual 2026 precinct turnout, a new Census-to-
precinct join, or independently validated population behavior. Initial 2024
baseline review informed exploratory method development. All fixed prior
strengths and poor fits remain; no method was selected to minimize target group
error. Historical priors with each local total supplied may equal or beat the
aggregate regression; "prior only" means no new ecological coefficient fit,
not an unconstrained prediction with no current aggregate information.

REPRODUCE
Use the implementation, Python major/minor, NumPy and architecture recorded in
numerical-runtime.json. Existing project simulation/test dependencies suffice.
  python reproduce.py --output reproduced
This verifies every included file and regenerates EVERY numerical CSV/JSON and
the HTML reader with external operations blocked. It compares all bytes against
outputs/. No private original file or source access is needed. The input CPS
cache consists of already-public aggregate cells; no new fine private joints
or respondent records are included. Original input qualifications are retained.

FIGURES
PNG and vector SVG are included in both publication backgrounds and mobile
layouts, with exact plotted data, captions, alt text and source hashes. Changing
the paper color preserves all nonpaper PNG pixels. Optional rendering uses
Matplotlib and Pillow; its version is recorded in rendering-runtime.json.
  python -m scripts.render_national_demographic_pilot --product outputs --output figures-regenerated
Numerical replay does not substitute freshly rendered images for the actual
included publication images. Their source-data and image hashes are verified.

SOURCES
Census CPS November 2022/2024 public voting survey aggregates, documented PWSSWGT;
Kuriwaki/CES cumulative 2006-2024 version 10 via UC Berkeley SDA public tables;
Michael McDonald, UF Election Lab 2026 ballot benchmarks (CC-BY-4.0);
held public NCSBE voter-history/registration aggregates. Exact URLs, query
parameters, body hashes and limitations are retained in inputs and provenance.
The CES guide is linked and hashed, not redistributed without a verified license.
Existing live data, source models, workflow pins and maps are unchanged.
'''
REPRODUCE = '''import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import socket
import subprocess
import sys
from unittest.mock import patch
import numpy as np

root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from scripts.national_demographic_pilot import build as national
from scripts.precinct_ecological_pilot import build as ecology
from scripts.build_demographic_pilot_viewer import build as viewer
from scripts.verify_national_demographic_pilot import verify
parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
expected=json.loads((root/'numerical-runtime.json').read_text())
actual=dict(implementation=sys.implementation.name,python_major_minor=list(sys.version_info[:2]),numpy=np.__version__,machine=platform.machine())
if actual!=expected:raise ValueError('Exact replay needs the declared numerical reference runtime: '+str(expected))
checks=json.loads((root/'checksums.json').read_text())
for name,pin in checks.items():
 path=Path(name)
 if path.is_absolute() or '..' in path.parts:raise ValueError('Unsafe packet member')
 body=(root/path).read_bytes()
 if dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())!=pin:raise ValueError('Changed packet member: '+name)
output=args.output.resolve();output.mkdir()
attempts=[]
def deny(*a,**k):
 attempts.append(True)
 raise RuntimeError('External operations are blocked during numerical replay')
with patch.object(socket,'socket',deny),patch.object(socket,'create_connection',deny),patch.object(socket,'getaddrinfo',deny),patch.object(subprocess,'Popen',deny),patch.object(os,'system',deny):
 national(root/'inputs',output/'national')
 ecology(root/'inputs',output/'ecology')
 ecology(root/'inputs',output/'ecology-midterm',2022,2020)
 viewer(output,output/'index.html')
 proof=verify(root/'inputs',output)
count=0
for name in checks:
 if name.startswith('outputs/'):
  if (root/name).read_bytes()!=(output/name[len('outputs/'):]).read_bytes():raise ValueError('Replay output differs: '+name)
  count+=1
if (root/'index.html').read_bytes()!=(output/'index.html').read_bytes():raise ValueError('Research reader differs')
print(json.dumps(dict(status='passed',complete_numerical_outputs=count,reader_reproduced=True,network_requests=len(attempts),independent_verification=proof),sort_keys=True))
'''


def pin(body):
    return dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest())


def compressed(body):
    value = gzip.compress(body, compresslevel=9, mtime=0)
    return value[:9] + bytes([3]) + value[10:]


def package(inputs, product, figures, output, provenance, rendering_runtime):
    verification = verify(inputs, product)
    output.mkdir(parents=True)
    runtime = dict(implementation=sys.implementation.name, python_major_minor=list(sys.version_info[:2]),
                   numpy=np.__version__, machine=platform.machine())
    members = {'README.txt': README.encode(), 'reproduce.py': REPRODUCE.encode(),
               'numerical-runtime.json': encoded(runtime), 'numerical-verification.json': encoded(verification),
               'source-provenance.json': provenance.read_bytes(), 'rendering-runtime.json': rendering_runtime.read_bytes()}
    for path in sorted(inputs.iterdir()):
        if path.is_file():
            members['inputs/' + path.name] = path.read_bytes()
    for folder in ['national', 'ecology', 'ecology-midterm']:
        for path in sorted((product / folder).iterdir()):
            if path.is_file():
                members['outputs/' + folder + '/' + path.name] = path.read_bytes()
                if path.suffix == '.csv':
                    target = output / 'downloads' / folder / (path.name + '.gz')
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(compressed(path.read_bytes()))
    for name in CODE:
        members['scripts/' + name] = (ROOT / 'scripts' / name).read_bytes()
    for name in TESTS:
        members['tests/' + name] = (ROOT / 'tests' / name).read_bytes()
    build_viewer(product, output / 'index.html')
    members['index.html'] = (output / 'index.html').read_bytes()
    for path in sorted(figures.iterdir()):
        if path.is_file():
            members['figures/' + path.name] = path.read_bytes()
    summary = json.loads((product / 'national/summary.json').read_text())
    summary['ecological_target_years'] = [2022, 2024]
    summary['numerical_verification'] = verification
    summary['live_consumer_modified'] = False
    members['summary.json'] = encoded(summary)
    checksums = {name: pin(body) for name, body in sorted(members.items())}
    members['checksums.json'] = encoded(checksums)
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, body in sorted(members.items()):
            item = zipfile.ZipInfo(name, date_time=(2026, 12, 9, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.external_attr = 0o100644 << 16
            archive.writestr(item, body)
    archive_body = buffer.getvalue()
    (output / 'complete-analysis.zip').write_bytes(archive_body)
    for name in ['README.txt', 'summary.json', 'numerical-verification.json', 'source-provenance.json', 'rendering-runtime.json']:
        (output / name).write_bytes(members[name])
    shutil.copytree(figures, output / 'figures')
    receipt = dict(status='complete_research_packet', archive=pin(archive_body), members=len(members),
                   outputs=sum(name.startswith('outputs/') for name in checksums), numerical_runtime=runtime)
    (output / 'packet-receipt.json').write_bytes(encoded(receipt))
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--product', type=Path, required=True)
    parser.add_argument('--figures', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--provenance', type=Path, required=True)
    parser.add_argument('--rendering-runtime', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(package(args.inputs, args.product, args.figures, args.output, args.provenance, args.rendering_runtime)))
