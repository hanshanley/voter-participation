"""Package complete nationwide precinct validation inputs, queries and replay."""

import argparse
import ast
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

import numpy as np


REPRODUCE = '''import hashlib
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import unittest

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / 'code'))
import numpy as np
from scripts.precinct_demographic_validation import build
from scripts.verify_precinct_demographic_validation import verify
runtime = json.loads((root / 'runtime.json').read_text())
assert list(sys.version_info[:2]) == runtime['python_major_minor']
assert np.__version__ == runtime['numpy']
for name, pin in json.loads((root / 'checksums.json').read_text()).items():
    body = (root / name).read_bytes()
    assert len(body) == pin['bytes'] and hashlib.sha256(body).hexdigest() == pin['sha256'], name
operations = []
def block(name):
    def denied(*args, **kwargs):
        operations.append(name)
        raise RuntimeError('Offline replay blocked ' + name)
    return denied
socket.socket.connect = block('socket.connect')
socket.create_connection = block('create_connection')
socket.getaddrinfo = block('DNS')
subprocess.Popen = block('child_process')
subprocess.run = block('child_process')
os.system = block('shell')
os.popen = block('shell')
for call in (lambda: socket.create_connection(('offline.invalid', 443)),
             lambda: socket.getaddrinfo('offline.invalid', 443),
             lambda: subprocess.run(['offline-probe'])):
    try:
        call()
    except RuntimeError:
        pass
assert len(operations) == 3
operations.clear()
tests = unittest.defaultTestLoader.discover(str(root / 'code/tests'), pattern='test_precinct_demographic_validation.py')
result = unittest.TextTestRunner(verbosity=2).run(tests)
assert result.wasSuccessful() and result.testsRun >= 4
target = root / 'reproduced'
build(root / 'inputs', target)
queries = sorted((root / 'queries').iterdir())
assert {f.name for f in target.iterdir()} == {f.name for f in queries}
for source in queries:
    assert source.read_bytes() == (target / source.name).read_bytes(), source.name
independent = verify(root / 'inputs', target)
assert not operations
proof = dict(status='passed', numerical_outputs=len(queries), unit_tests=result.testsRun,
             guard_probes=3, external_operations=0, independent_verification=independent)
(root / 'offline-replay-acceptance.json').write_text(json.dumps(proof, indent=2)+'\\n')
print(json.dumps(proof), flush=True)
'''


def code_paths(root):
    pending = ['scripts/precinct_demographic_validation.py', 'scripts/verify_precinct_demographic_validation.py',
               'scripts/package_precinct_demographic_validation.py',
               'tests/test_precinct_demographic_validation.py']
    found = set()
    while pending:
        name = pending.pop()
        if name in found:
            continue
        found.add(name)
        for node in ast.walk(ast.parse((root / name).read_text())):
            if isinstance(node, ast.ImportFrom) and node.module:
                if node.module == 'scripts':
                    candidates = ['scripts/' + value.name + '.py' for value in node.names]
                elif node.module.startswith('scripts.'):
                    candidates = [node.module.replace('.', '/') + '.py']
                else:
                    candidates = []
                pending.extend(path for path in candidates if (root / path).is_file() and path not in found)
    return sorted(found)


def report(summary, inventory):
    text = ['# Precinct demographics against the 2026 midterm', '',
        'All 50 states and D.C. were probed. This is a national source and reader audit, '
        'with direct demographic error measurement where matched administrative truth is actually supplied.', '',
        '## National findings', '',
        f"The accepted inputs contain {summary['native_mapped_source_rows']:,} mapped source-unit appearances, "
        f"{summary['exact_context_count_joins']:,} exact count/Census-context joins, and "
        f"{summary['Census_context_rows']:,} complete county/precinct Census profiles. "
        'No demographic partition arithmetic discrepancy was found. '
        f"The {summary['native_reporting_table_appearances']:,} reporting-table appearances overlap some map rows; "
        'they are not an additional population.', '',
        'Resident age, race/Hispanic origin, education and income describe residents, not voters. '
        'Native participation fractions retain each source\'s denominator; they are not pooled across states '
        'or converted into individual group turnout. Religion is not inferred from geography. '
        'A coverage count of zero means no loaded qualified source unit, not zero voters.', '',
        '| State | Mapped source units | Exact context joins | Qualified native fractions | Reporting table appearances |',
        '| --- | ---: | ---: | ---: | ---: |']
    for row in inventory:
        text.append('| ' + ' | '.join(str(row[key]) for key in ('state_name', 'current_mapped_source_units',
            'exact_context_count_joins', 'native_qualified_source_fractions', 'native_reporting_table_appearances')) + ' |')
    text += ['', '## Direct 2026 demographic validation', '',
        'NC supplies direct public history-credit and election-day registration aggregates. '
        'All 2,626 nonblank precinct labels in all 100 counties enter each of the four native dimensions; '
        '30 unassigned county/precinct-label cases remain explicitly excluded, not allocated. '
        'These are registered-source fractions, not physical ballots or legal-eligibility turnout. '
        'The native label "Age Over 66" is preserved; exact age-boundary equivalence is not certified.', '',
        'Five methods, two prior years and all 498,940 precinct/group predictions remain downloadable. '
        'The primary prior is 2022 (midterm); 2024 is sensitivity. Entire counties are held out of the '
        'ecological fit, and target group outcomes are hidden. The conditional methods are supplied actual '
        '2026 precinct totals. They test allocation, not an unconditional turnout forecast. '
        'The historical-unconditional comparator is not supplied those totals. '
        'No strength or production method was selected using these 2026 errors; this is exploratory, '
        'not a newly untouched confirmatory test.', '',
        'Registration-weighted mean absolute error, percentage points; group stocks >=100 '
        '(a size screen, not a respondent sample or precision guarantee):', '',
        '| Native dimension | Historical prior, calibrated | Fixed ridge 1 | Proportional | Unregularized ecological | Historical prior, unconditional |',
        '| --- | ---: | ---: | ---: | ---: | ---: |']
    for dimension in ('age', 'race', 'sex', 'ethnicity'):
        selected = {row['method']: row['registration_weighted_MAE_pp'] for row in summary['scores']
            if row['prior_year'] == 2022 and row['dimension'] == dimension and row['minimum_group_registration_stock'] == 100}
        methods = ('historical_prior_calibrated', 'historical_prior_ridge_1', 'proportional',
                   'unregularized_ecological', 'historical_prior_unconditional')
        text.append('| ' + dimension + ' | ' + ' | '.join(f'{selected[method]:.2f}' for method in methods) + ' |')
    text += ['', 'The proportional race baseline is better than the historical-prior and fixed-ridge alternatives '
        'on this score. Unregularized inference is especially poor for native sex categories. '
        'Even the better averages conceal substantial local errors. Matching precinct totals does not '
        'identify individual histories or certify each demographic rate. No numerical winner is silently '
        'promoted to the live website.', '',
        'NC history credits total 4,238,931 versus 4,242,662 in the retained administrative ballot snapshot '
        '(difference -3,731). History was updated November 24; the retained ballot report has its own '
        'earlier native clock. Registration stocks differ too. These are source/frame/accounting '
        'differences, not a model residual, proven abstention, missing voters or a source-number repair. '
        'Every county comparison is retained.', '',
        '## Reader checks and scope limits', '',
        'Actual production checks exercise all 51 jurisdictions on phone and desktop: 126 precinct '
        'navigation/source/held-frame cases, and 134 demographic-context cases, including all 51 county '
        'inventories at both widths and 22 supported precinct profiles with exact displayed age, race '
        'and education checks. Missing income and excluded geometry stay unavailable; county values '
        'are not substituted for held precincts. No valid data or style response was replaced. '
        'The existing phone table can wrap its share heading/percentage symbol; this audit verifies '
        'numbers and source meaning, not a redesign.', '',
        'The national coverage CSV retains every unsupported state, its actual loaded inventory and '
        'next evidence requirement. A passing interface or Census arithmetic check does not establish '
        'nationwide measured demographic turnout. Direct group-outcome validation is supplied here '
        'by NC only; the all-state deliverable is not presented as 50 independent demographic truth sets.', '',
        'New RDH 2026 releases were inspected as additional leads. Florida explicitly allocates some '
        'county votes to precincts in nine counties and uses a mixed boundary provenance. Maryland '
        'describes candidate/ballot-question election returns. Neither inspected product is promoted '
        'to independent demographic participation truth or used to recover stopped sources. '
        'See source-review.json for exact declared links and limitations.', '',
        '## Complete downloads and replay', '',
        'The complete-analysis.zip contains all 156 complete numerical/source inputs, every query, '
        'exact code, tests, runtime requirements and an offline replay. Original accepted Census '
        'reductions and government aggregate reductions are reused; replay does not claim to '
        'recollect sources or reconstruct personal records. Full upstream numerical/source '
        'archives remain linked in inputs/source-manifest.json.', '',
        'With Python 3.12 and the NumPy version in requirements.txt, extract the entire ZIP and run:', '',
        '```sh', 'python3.12 reproduce.py', '```', '',
        'The replay blocks/probes networking, DNS and child processes; runs the focused tests; '
        'reproduces all numerical queries byte-for-byte; and runs the separate full-query verifier. '
        'Native names, zeros, unavailable fractions, failed methods, all county and group scores '
        'and broad feasible limits remain included. Sensitivity, feasibility and descriptive '
        'correlations are not confidence intervals.', '']
    return '\n'.join(text).encode()


def build(inputs, queries, evidence, output, root):
    output.mkdir()
    summary = json.loads((queries / 'summary.json').read_text())
    with gzip.open(queries / 'complete-all-51-state-decisions.csv.gz', 'rt') as stream:
        inventory = list(csv.DictReader(stream))
    members = {}
    for source in sorted(inputs.rglob('*')):
        if source.is_file():
            members['inputs/' + source.relative_to(inputs).as_posix()] = source.read_bytes()
    for source in sorted(queries.iterdir()):
        members['queries/' + source.name] = source.read_bytes()
    for name in code_paths(root):
        members['code/' + name] = (root / name).read_bytes()
    members['code/scripts/__init__.py'] = b''
    members['code/tests/__init__.py'] = b''
    members['runtime.json'] = (json.dumps(dict(python_major_minor=[3, 12], numpy=np.__version__), indent=2) + '\n').encode()
    members['requirements.txt'] = ('numpy==' + np.__version__ + '\n').encode()
    members['reproduce.py'] = REPRODUCE.encode()
    members['README.md'] = report(summary, inventory)
    for name in ('independent-verification.json', 'live-demographic-checker-provenance.json', 'new-source-review.json'):
        members['source-review.json' if name == 'new-source-review.json' else 'evidence/' + name] = (evidence / name).read_bytes()
    members['evidence/live-precinct-cases.json'] = (evidence / 'live-all-state-precincts.json').read_bytes()
    members['evidence/live-demographic-cases.json'] = (evidence / 'live-demographics.json').read_bytes()
    members['browser/check-demographics.py'] = (evidence / 'bounded-live-resident-checker.py').read_bytes()
    members['browser/check-precinct-maps.py'] = (evidence / 'check-precinct-maps.py').read_bytes()
    for width in (390, 1440):
        members[f'browser/production-demographics-{width}.png'] = (evidence / f'live-demographics.{width}.png').read_bytes()
    members['checksums.json'] = (json.dumps({name: dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        for name, body in sorted(members.items())}, indent=2, sort_keys=True) + '\n').encode()
    with zipfile.ZipFile(output / 'complete-analysis.zip', 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, body in sorted(members.items()):
            entry = zipfile.ZipInfo(name, (2026, 12, 11, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, body)
    (output / 'README.md').write_bytes(members['README.md'])
    body = (output / 'complete-analysis.zip').read_bytes()
    proof = dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest(), members=len(members),
        complete_input_files=len(json.loads((inputs / 'source-manifest.json').read_text())['files']))
    (output / 'packet.json').write_text(json.dumps(proof, indent=2) + '\n')
    return proof


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--queries', type=Path, required=True)
    parser.add_argument('--evidence', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.inputs, args.queries, args.evidence, args.output, Path(__file__).resolve().parents[1])), flush=True)
