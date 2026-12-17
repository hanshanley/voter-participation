"""NC pilot: observed turnout by party registration, a composition counterfactual and an EI backtest."""

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import itertools
import json
from pathlib import Path
import shutil
import tempfile
import zipfile

import numpy as np

from scripts.switching_data_nc_pilot import encoded, pin, results, stats

BATCH_SHA = '873112abdc0f7fc3f50e81bbe78e59e3492ff5b32475934c80b12367a9ace2b5'
LOYALTY = (0.90, 0.925, 0.95, 0.97)
OTHER_SHARE = 0.02
CLEAN_SHARE = 0.01
PEW = dict(Biden_turnout_pct=67, Trump_turnout_pct=71, crossover_pct=6, loyalty_pct_low=92, loyalty_pct_high=95)
CATS = ('D', 'R', 'O', 'A')


def r6(value):return round(float(value), 6)


def batch_inputs(path):
    body = Path(path).read_bytes()
    if hashlib.sha256(body).hexdigest() != BATCH_SHA:raise ValueError('Changed first data batch')
    archive = zipfile.ZipFile(io.BytesIO(body)); folder = Path(path).parent / 'batch'
    folder.mkdir(exist_ok=True)
    for name in archive.namelist():
        if name.startswith('inputs/'):(folder / Path(name).name).write_bytes(archive.read(name))
    return folder


def party_turnout(folder, elections):
    rows = []
    for year, date in elections.items():
        credited, registered = Counter(), Counter()
        for row in stats(folder / f'nc-history_stats_{date}.zip')[0]:credited[row['party_cd']] += int(row['total_voters'])
        for row in stats(folder / f'nc-voter_stats_{date}.zip')[0]:registered[row['party_cd']] += int(row['total_voters'])
        for party in sorted(registered):
            rows.append(dict(election=year, registered_party=party, registered=registered[party],
                             credited_voters=credited[party], turnout_pct=r6(100 * credited[party] / registered[party])))
        if set(credited) - set(registered):raise ValueError('Credited party absent from registration')
    return rows


def senate_margin(folder, date):
    votes = Counter()
    for row in results(folder / f'nc-results_pct_{date}.zip'):
        if row['Contest Name'].upper().startswith('US SENATE'):
            votes[{'DEM':'D', 'REP':'R'}.get(row['Choice Party'], 'O')] += int(row['Total Votes'])
    return votes['D'] - votes['R']


def composition(turnout):
    def groups(year):
        rows = [r for r in turnout if r['election'] == year]
        out = {'DEM':0, 'REP':0, 'UNA_OTHER':0}
        for r in rows:out[r['registered_party'] if r['registered_party'] in ('DEM', 'REP') else 'UNA_OTHER'] += r['credited_voters']
        return out
    return groups('2022'), groups('2026')


def counterfactual(turnout, margin22, margin26):
    v22, v26 = composition(turnout)
    t22, t26 = sum(v22.values()), sum(v26.values())
    rows = []
    for d_loyal, r_loyal in itertools.product(LOYALTY, LOYALTY):
        m_dem = d_loyal - (1 - d_loyal - OTHER_SHARE)
        m_rep = -(r_loyal - (1 - r_loyal - OTHER_SHARE))
        m_una = (margin22 - v22['DEM'] * m_dem - v22['REP'] * m_rep) / v22['UNA_OTHER']
        if not -1 <= m_una <= 1:continue
        held = v26['DEM'] * m_dem + v26['REP'] * m_rep + v26['UNA_OTHER'] * m_una
        rows.append(dict(dem_loyalty=d_loyal, rep_loyalty=r_loyal, other_or_blank_share=OTHER_SHARE,
                         implied_unaffiliated_net_margin=r6(m_una),
                         observed_change_pp=r6(100 * (margin26 / t26 - margin22 / t22)),
                         turnout_composition_pp=r6(100 * (held / t26 - margin22 / t22)),
                         within_group_vote_choice_pp=r6(100 * (margin26 - held) / t26)))
    return rows


def project_rows(T):
    out = np.empty_like(T)
    for i, v in enumerate(T):
        u = np.sort(v)[::-1]; c = np.cumsum(u) - 1
        k = np.nonzero(u - c / (np.arange(len(v)) + 1) > 0)[0][-1]
        out[i] = np.maximum(v - c[k] / (k + 1), 0)
    return out


def fit(X, Y, w, steps=20000):
    T = project_rows(np.eye(4) * .8 + .05); W = w / w.sum()
    with np.errstate(all='ignore'):
        lr = 1 / (2 * np.linalg.eigvalsh((X * W[:, None]).T @ X).max())
        for _ in range(steps):T = project_rows(T - lr * 2 * (X * W[:, None]).T @ (X @ T - Y))
    return T


def precinct_panel(folder, before, after, contests):
    panel, total, outside = defaultdict(Counter), Counter(), Counter()
    for year, date, contest in ((before, *contests[before]), (after, *contests[after])):
        for row in results(folder / f'nc-results_pct_{date}.zip'):
            if not row['Contest Name'].upper().startswith(contest):continue
            key = (row['County'].upper(), row['Precinct'].strip().upper()); votes = int(row['Total Votes'])
            total[year, key[0]] += votes
            if row['Real Precinct'] != 'Y':outside[year, key[0]] += votes; continue
            panel[key][{'DEM':'D', 'REP':'R'}.get(row['Choice Party'], 'O') + year] += votes
        for kind, name in (('B', 'history'), ('N', 'voter')):
            for row in stats(folder / f'nc-{name}_stats_{date}.zip')[0]:
                panel[row['county_desc'].upper(), row['precinct_abbrv'].strip().upper()][kind + year] += int(row['total_voters'])
    counties = {c for (_, c) in total if all(outside[y, c] / total[y, c] < CLEAN_SHARE for y in (before, after) if total[y, c])}
    X, Y, w, county = [], [], [], []
    for (c, p), v in sorted(panel.items()):
        if c not in counties or not all(v[k + y] for k in ('D', 'R', 'B', 'N') for y in (before, after)):continue
        frame = max(v['N' + before], v['N' + after])
        def share(y):
            ballots = max(v['B' + y], v['D' + y] + v['R' + y] + v['O' + y])
            return [v['D' + y], v['R' + y], ballots - v['D' + y] - v['R' + y], frame - ballots]
        X.append(share(before)); Y.append(share(after)); w.append(frame); county.append(c)
    X, Y, w = np.array(X, float), np.array(Y, float), np.array(w, float)
    return X / w[:, None], Y / w[:, None], w, np.array(county)


def ei_summary(X, Y, w):
    T = fit(X, Y, w); x = (X * w[:, None]).sum(0)
    both = x[0] * (T[0, 0] + T[0, 1]) + x[1] * (T[1, 1] + T[1, 0])
    return dict(precincts=len(w), dem_to_turnout_pct=r6(100 * (1 - T[0, 3])), rep_to_turnout_pct=r6(100 * (1 - T[1, 3])),
                crossover_pct=r6(100 * (x[0] * T[0, 1] + x[1] * T[1, 0]) / both),
                dem_loyalty_pct=r6(100 * T[0, 0] / (1 - T[0, 3])), rep_loyalty_pct=r6(100 * T[1, 1] / (1 - T[1, 3])),
                switching_margin_pp=r6(100 * 2 * (x[1] * T[1, 0] - x[0] * T[0, 1]) / w.sum()),
                stay_home_margin_pp=r6(100 * (x[1] * T[1, 3] - x[0] * T[0, 3]) / w.sum()),
                entry_margin_pp=r6(100 * x[3] * (T[3, 0] - T[3, 1]) / w.sum()),
                transition={a:{b:r6(T[i, j]) for j, b in enumerate(CATS)} for i, a in enumerate(CATS)})


def ei(folder, before, after, contests):
    X, Y, w, county = precinct_panel(folder, before, after, contests)
    names = sorted(set(county)); half = np.isin(county, names[::2])
    return dict(before=before, after=after, clean_counties=len(names), pooled=ei_summary(X, Y, w),
                half_even_counties=ei_summary(X[half], Y[half], w[half]),
                half_odd_counties=ei_summary(X[~half], Y[~half], w[~half]))


def build(inputs, output):
    inputs = Path(inputs)
    pins = json.loads((inputs / 'input-pins.json').read_text())
    for name, expected in pins.items():
        if pin((inputs / name).read_bytes()) != expected:raise ValueError('Changed pinned input: ' + name)
    output = Path(output); output.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary); shutil.copy(inputs / 'first-batch-complete-analysis.zip', work)
        folder = batch_inputs(work / 'first-batch-complete-analysis.zip')
        for name in ('nc-results_pct_20201103.zip', 'nc-history_stats_20201103.zip', 'nc-voter_stats_20201103.zip'):
            shutil.copy(inputs / name, folder / name)
        turnout = party_turnout(folder, {'2022':'20221108', '2024':'20241105', '2026':'20261103'})
        margin22, margin26 = senate_margin(folder, '20221108'), senate_margin(folder, '20261103')
        scenarios = counterfactual(turnout, margin22, margin26)
        current = ei(folder, '2022', '2026', {'2022':('20221108', 'US SENATE'), '2026':('20261103', 'US SENATE')})
        backtest = ei(folder, '2020', '2022', {'2020':('20201103', 'US PRESIDENT'), '2022':('20221108', 'US SENATE')})
    def table(rows):
        stream = io.StringIO(newline='')
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
        return stream.getvalue().encode()
    (output / 'nc-turnout-by-registered-party.csv').write_bytes(table(turnout))
    (output / 'nc-senate-composition-counterfactual.csv').write_bytes(table(scenarios))
    (output / 'nc-precinct-ei-pilot.json').write_bytes(encoded(dict(
        current_2022_to_2026=current, backtest_2020_to_2022=backtest, pew_2020_to_2022_national=PEW,
        status='not_reliable_do_not_publish_as_estimates',
        reason='Corner solutions, unstable across county halves, and backtest exaggerates differential turnout '
               'and understates switching relative to the verified Pew panel.')))
    summary = dict(
        state='NC', senate_margin_votes={'2022':margin22, '2026':margin26},
        turnout_composition_pp_range=[min(r['turnout_composition_pp'] for r in scenarios), max(r['turnout_composition_pp'] for r in scenarios)],
        within_group_vote_choice_pp_range=[min(r['within_group_vote_choice_pp'] for r in scenarios), max(r['within_group_vote_choice_pp'] for r in scenarios)],
        observed_change_pp=scenarios[0]['observed_change_pp'], scenarios=len(scenarios),
        observed_quantities=['credited voters by registered party', 'registered voters by party', 'Senate votes'],
        assumed_quantities=['party loyalty of registered Democrats and Republicans', 'other/blank share'],
        within_group_includes=['switching', 'unaffiliated shift', 'candidate effects', 'which members of each group turned out'],
        individual_records_used=False)
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


REPRODUCE = '''import hashlib,json,os,socket,subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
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
sys.path.insert(0,str(root/'code'))
from scripts.switching_nc_pilot_analysis import build
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';build(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 for name in sorted(expected):
  if (out/name).read_bytes()!=(root/'results'/name).read_bytes():raise ValueError('Replay differs:'+name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',outputs=len(expected),external_operations=0)))
'''
CODE = ('scripts/switching_nc_pilot_analysis.py', 'scripts/switching_data_nc_pilot.py',
        'tests/test_switching_nc_pilot_analysis.py', 'tests/test_switching_data_nc_pilot.py')


def package(repository, inputs, readme, output):
    output = Path(output); output.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as temporary:
        results_dir = Path(temporary) / 'results'; build(inputs, results_dir)
        members = {'reproduce.py':REPRODUCE.encode(), 'README.txt':Path(readme).read_bytes()}
        members.update({'inputs/' + p.name:p.read_bytes() for p in sorted(Path(inputs).iterdir())})
        members.update({'code/' + name:(Path(repository) / name).read_bytes() for name in CODE})
        members.update({'results/' + p.name:p.read_bytes() for p in sorted(results_dir.iterdir())})
        members['checksums.json'] = encoded({name:pin(body) for name, body in sorted(members.items())})
        with zipfile.ZipFile(output / 'complete-analysis.zip', 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for name, body in sorted(members.items()):
                entry = zipfile.ZipInfo(name, date_time=(2026, 12, 17, 0, 0, 0)); entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o644 << 16; archive.writestr(entry, body, compresslevel=9)
        for path in sorted(results_dir.iterdir()):(output / path.name).write_bytes(path.read_bytes())
    (output / 'README.txt').write_bytes(Path(readme).read_bytes())
    (output / 'input-pins.json').write_bytes((Path(inputs) / 'input-pins.json').read_bytes())
    return pin((output / 'complete-analysis.zip').read_bytes())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    run = sub.add_parser('build')
    run.add_argument('--inputs', type=Path, required=True); run.add_argument('--output', type=Path, required=True)
    pack = sub.add_parser('package')
    for name in ('repository', 'inputs', 'readme', 'output'):pack.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'build':print(json.dumps(build(args.inputs, args.output), sort_keys=True))
    else:print(json.dumps(package(args.repository, args.inputs, args.readme, args.output)))
