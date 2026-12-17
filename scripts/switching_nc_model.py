"""Hierarchical ecological model of NC Senate vote choice by party x race x age, with validation and decomposition."""

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import itertools
import json
from pathlib import Path
import tempfile
import zipfile

import numpy as np

from scripts.switching_data_nc_pilot import encoded, pin, results, stats
from scripts.switching_nc_pilot_analysis import CES_2022, batch_inputs, r6

DATES = {'2022':'20221108', '2026':'20261103'}
PARTIES = ('DEM', 'REP', 'OTHER')
RACES = ('W', 'B', 'OTHER')
AGES = ('Age 18 - 25', 'Age 26 - 40', 'Age 41 - 65', 'Age Over 66')
CELLS = list(itertools.product(PARTIES, RACES, AGES))
CLEAN_SHARE = 0.01
PRIOR = dict(interaction=1.0, county=0.5, precinct=0.5)
FOLDS = 5
BOOTSTRAP = 40
STEPS = 15000
CHECK_STEPS = 8000
MIN_SURVEY_RESPONDENTS = 20


def party(code):return code if code in ('DEM', 'REP') else 'OTHER'


def race(code):return code if code in ('W', 'B') else 'OTHER'


def design():
    columns = ['intercept'] + [f'p:{p}' for p in PARTIES[1:]] + [f'r:{r}' for r in RACES[1:]] + [f'a:{a}' for a in AGES[1:]]
    columns += [f'pr:{p}|{r}' for p in PARTIES[1:] for r in RACES[1:]] + [f'pa:{p}|{a}' for p in PARTIES[1:] for a in AGES[1:]]
    columns += [f'ra:{r}|{a}' for r in RACES[1:] for a in AGES[1:]]
    X = np.zeros((len(CELLS), len(columns)))
    for i, (p, r, a) in enumerate(CELLS):
        active = {'intercept', f'p:{p}', f'r:{r}', f'a:{a}', f'pr:{p}|{r}', f'pa:{p}|{a}', f'ra:{r}|{a}'}
        X[i] = [c in active for c in columns]
    penalty = np.array([0.0 if c == 'intercept' or c.count(':') == 1 and '|' not in c else 1 / PRIOR['interaction'] ** 2
                        for c in columns])
    return X, penalty, columns


def load(folder):
    data = {}
    for year, date in DATES.items():
        cells, votes, county_votes, total, outside = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter), Counter(), Counter()
        for row in stats(folder / f'nc-history_stats_{date}.zip')[0]:
            if row['age'] not in AGES:raise ValueError('Unexpected NC age band')
            key = (row['county_desc'].upper(), row['precinct_abbrv'].strip().upper())
            cells[key][party(row['party_cd']), race(row['race_code']), row['age']] += int(row['total_voters'])
        for row in results(folder / f'nc-results_pct_{date}.zip'):
            if not row['Contest Name'].upper().startswith('US SENATE'):continue
            county, precinct = row['County'].upper(), row['Precinct'].strip().upper()
            side = {'DEM':'D', 'REP':'R'}.get(row['Choice Party']); n = int(row['Total Votes'])
            total[county] += n
            if side:county_votes[county][side] += n
            if row['Real Precinct'] == 'Y':
                if side:votes[county, precinct][side] += n
            else:outside[county] += n
        clean = {c for c in total if outside[c] / total[c] < CLEAN_SHARE}
        units = []
        for key in sorted(votes):
            if key[0] in clean and key in cells and votes[key]['D'] + votes[key]['R'] > 0:
                units.append(dict(id='P|' + '|'.join(key), county=key[0], precinct=True, cells=cells[key], D=votes[key]['D'], R=votes[key]['R']))
        for county in sorted(set(total) - clean):
            merged = Counter()
            for key, value in cells.items():
                if key[0] == county:merged.update(value)
            units.append(dict(id='C|' + county, county=county, precinct=False, cells=merged,
                              D=county_votes[county]['D'], R=county_votes[county]['R']))
        statewide = Counter()
        for value in cells.values():statewide.update(value)
        data[year] = dict(units=units, statewide=statewide, credited=sum(statewide.values()),
                          D=sum(v['D'] for v in county_votes.values()), R=sum(v['R'] for v in county_votes.values()))
    return data


def arrays(units, counties):
    N = np.array([[u['cells'][c] for c in CELLS] for u in units], float)
    W = N / N.sum(1, keepdims=True)
    D = np.array([u['D'] for u in units], float); R = np.array([u['R'] for u in units], float)
    county = np.array([counties.index(u['county']) for u in units]); precinct = np.array([u['precinct'] for u in units])
    return W, D, R, county, precinct


def sigmoid(x):return 1 / (1 + np.exp(-x))


def fit(units, counties, X, penalty, dispersion=1.0, steps=STEPS, party_only=False, race_slopes=False, survey=None):
    W, D, R, county, is_precinct = arrays(units, counties)
    race_of_cell = np.array([RACES.index(c[1]) for c in CELLS])
    k = X.shape[1]; beta = np.zeros(k); kappa = np.zeros(len(counties)); eps = np.zeros(len(units))
    lam = np.zeros((len(counties), len(RACES)))
    mask = np.ones(k)
    if party_only:mask = np.array([1.0 if i < len(PARTIES) else 0.0 for i in range(k)])
    params = [beta, kappa, eps, lam]; m = [np.zeros_like(p) for p in params]; v = [np.zeros_like(p) for p in params]
    scale = (D + R).sum() / dispersion
    for step in range(1, steps + 1):
        theta = X @ (beta * mask)
        eta = (kappa[county] + eps * is_precinct)[:, None] + (lam[county][:, race_of_cell] if race_slopes else 0)
        S = sigmoid(theta[None, :] + eta)
        pi = np.clip((W * S).sum(1), 1e-9, 1 - 1e-9)
        g = (D / pi - R / (1 - pi)) / dispersion
        G = W * S * (1 - S) * g[:, None]
        grad_theta = -G.sum(0)
        if survey:
            # Statewide survey cells: binomial evidence on the voter-weighted mean share of their member cells.
            for cells, weights, d, n in survey:
                share = (weights * S[:, cells]).sum() / weights.sum()
                share = min(max(share, 1e-9), 1 - 1e-9); gs = d / share - (n - d) / (1 - share)
                dshare = weights * S[:, cells] * (1 - S[:, cells]) / weights.sum()
                grad_theta[cells] -= gs * dshare.sum(0)
                G[:, cells] += gs * dshare
        grad_beta = (X.T @ grad_theta) * mask / scale + penalty * beta / scale
        grad_eta = -G.sum(1) / scale
        grad_kappa = np.bincount(county, grad_eta, len(counties)) + kappa / PRIOR['county'] ** 2 / scale
        grad_eps = grad_eta * is_precinct + eps / PRIOR['precinct'] ** 2 / scale
        grad_lam = np.zeros_like(lam)
        if race_slopes:
            by_race = np.stack([-G[:, race_of_cell == r].sum(1) for r in range(len(RACES))], 1) / scale
            for r in range(len(RACES)):grad_lam[:, r] = np.bincount(county, by_race[:, r], len(counties))
            grad_lam += lam / PRIOR['county'] ** 2 / scale
        for i, grad in enumerate((grad_beta, grad_kappa, grad_eps, grad_lam)):
            m[i] = 0.9 * m[i] + 0.1 * grad; v[i] = 0.999 * v[i] + 0.001 * grad ** 2
            params[i] -= 0.05 * (m[i] / (1 - 0.9 ** step)) / (np.sqrt(v[i] / (1 - 0.999 ** step)) + 1e-12)
    theta = X @ (beta * mask)
    return dict(beta=beta * mask, kappa=kappa, eps=eps, lam=lam if race_slopes else np.zeros_like(lam), theta=theta)


def predict(model, units, counties, use_effects=True):
    W, D, R, county, is_precinct = arrays(units, counties)
    race_of_cell = np.array([RACES.index(c[1]) for c in CELLS])
    if use_effects:
        eta = (model['kappa'][county] + model['eps'] * is_precinct)[:, None] + model['lam'][county][:, race_of_cell]
    else:eta = np.zeros((len(units), 1))
    S = sigmoid(model['theta'][None, :] + eta)
    return (W * S).sum(1), S


def dispersion(units, counties, X, penalty):
    model = fit(units, counties, X, penalty, steps=CHECK_STEPS)
    W, D, R, *_ = arrays(units, counties)
    pi, _ = predict(model, units, counties, use_effects=False)
    n = D + R
    return float(((D - n * pi) ** 2 / (n * pi * (1 - pi))).sum() / (len(units) - X.shape[1]))


def statewide_shares(model, units, counties):
    _, S = predict(model, units, counties)
    N = np.array([[u['cells'][c] for c in CELLS] for u in units], float)
    return (N * S).sum(0) / np.maximum(N.sum(0), 1)


def holdout(units, counties, X, penalty, phi, variants=None):
    variants = variants or {'party_race_age_model':{}, 'party_only_baseline':dict(party_only=True)}
    names = sorted(set(u['county'] for u in units)); folds = {c:i % FOLDS for i, c in enumerate(names)}
    errors = defaultdict(list)
    for fold in range(FOLDS):
        train = [u for u in units if folds[u['county']] != fold]; test = [u for u in units if folds[u['county']] == fold]
        for name, options in variants.items():
            options = dict(options); survey = options.pop('survey', None)
            model = fit(train, counties, X, penalty, phi, steps=CHECK_STEPS, survey=survey(train) if survey else None, **options)
            pi, _ = predict(model, test, counties, use_effects=False)
            for u, p in zip(test, pi):errors[name].append((abs(p - u['D'] / (u['D'] + u['R'])), u['D'] + u['R']))
    return {k:dict(units=len(v), vote_weighted_mae_pp=r6(100 * sum(e * w for e, w in v) / sum(w for _, w in v)),
                   median_abs_error_pp=r6(100 * float(np.median([e for e, _ in v])))) for k, v in errors.items()}


def decompose(n22, n26, s22, s26, r22, r26):
    """Symmetric split of the change in margin per voter into turnout mix, vote choice and Senate roll-off."""
    w22, w26 = n22 / n22.sum(), n26 / n26.sum(); m22, m26 = 2 * s22 - 1, 2 * s26 - 1
    a22, a26 = w22 @ m22, w26 @ m26
    mix = 0.5 * ((w26 - w22) @ m22 + (w26 - w22) @ m26)
    choice = 0.5 * (w22 @ (m26 - m22) + w26 @ (m26 - m22))
    rbar = 0.5 * (r22 + r26)
    return dict(observed_change_pp=100 * (r26 * a26 - r22 * a22), turnout_mix_pp=100 * rbar * mix,
                vote_choice_pp=100 * rbar * choice, senate_rolloff_pp=100 * (r26 - r22) * 0.5 * (a22 + a26))


def ces_check(path_cells, shares22, statewide22):
    with open(path_cells, newline='') as stream:rows = list(csv.DictReader(stream))
    model = {}
    n = np.array([statewide22[c] for c in CELLS], float)
    for p, r in itertools.product(PARTIES, RACES):
        idx = [i for i, c in enumerate(CELLS) if c[0] == p and c[1] == r]
        model[p, r] = float((n[idx] * shares22[idx]).sum() / n[idx].sum())
    out = []
    for row in rows:
        key = (row['party'], row['race'])
        survey = float(row['weighted_d']) / float(row['weighted_two_party']) if float(row['weighted_two_party']) else None
        out.append(dict(party=key[0], race=key[1], ces_respondents=int(row['respondents']),
                        ces_two_party_d_pct=r6(100 * survey) if survey is not None else None,
                        model_two_party_d_pct=r6(100 * model[key]),
                        difference_pp=r6(100 * (model[key] - survey)) if survey is not None else None))
    return out


def read_ces(path):
    with open(path, newline='') as stream:return {(r['party'], r['race']):r for r in csv.DictReader(stream)}


def survey_terms(ces, units):
    """Binomial evidence on each party x race group's statewide share from validated CES voters (n >= 20)."""
    N = np.array([[u['cells'][c] for c in CELLS] for u in units], float); terms = []
    for (p, rc), row in sorted(ces.items()):
        k = int(row['respondents']); total = float(row['weighted_two_party'])
        if k < MIN_SURVEY_RESPONDENTS or not total:continue
        cells = [i for i, c in enumerate(CELLS) if c[:2] == (p, rc)]
        terms.append((cells, N[:, cells], float(row['weighted_d']) / total * k, k))
    return terms


def group_shares(shares, statewide):
    n = np.array([statewide[c] for c in CELLS], float); out = {}
    for p, rc in itertools.product(PARTIES, RACES):
        idx = [i for i, c in enumerate(CELLS) if c[:2] == (p, rc)]
        out[f'{p}|{rc}'] = r6(100 * float((n[idx] * shares[idx]).sum() / n[idx].sum()))
    return out


def extract_ces(path):
    """Validated NC voters by official file registration (TS_partyreg; blank = unaffiliated) x race, Senate 2022."""
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != CES_2022['sha256']:raise ValueError('Changed CES 2022 file')
    reg = {'2':'DEM', '8':'REP'}; tw, dw, n = Counter(), Counter(), Counter()
    with open(path, encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            if (row['inputstate'] != '37' or row['TS_g2022'] not in set('123456')
                    or row['vvweight_post'] in ('', 'NA') or row['CC22_411'] not in ('1', '2')):continue
            key = (reg.get(row['TS_partyreg'], 'OTHER'), {'1':'W', '2':'B'}.get(row['race'], 'OTHER'))
            w = float(row['vvweight_post']); tw[key] += w; n[key] += 1
            if row['CC22_411'] == '1':dw[key] += w
    return [dict(party=p, race=r, respondents=n[p, r], weighted_two_party=r6(tw[p, r]), weighted_d=r6(dw[p, r]))
            for p, r in itertools.product(PARTIES, RACES)]


def build(inputs, output):
    inputs = Path(inputs)
    for name, expected in json.loads((inputs / 'input-pins.json').read_text()).items():
        if pin((inputs / name).read_bytes()) != expected:raise ValueError('Changed pinned input: ' + name)
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary); (work / 'batch.zip').write_bytes((inputs / 'first-batch-complete-analysis.zip').read_bytes())
        data = load(batch_inputs(work / 'batch.zip'))
    X, penalty, columns = design()
    counties = sorted({u['county'] for d in data.values() for u in d['units']})
    ces = read_ces(inputs / 'ces2022-nc-party-race-cells.csv')
    survey = lambda units:survey_terms(ces, units)
    variants = {'party_race_age_model':{}, 'party_only_baseline':dict(party_only=True),
                'county_race_effects':dict(race_slopes=True), 'county_race_effects_ces_2022':dict(race_slopes=True, survey=survey)}
    fits, validation, phi, variant_shares = {}, {}, {}, defaultdict(dict)
    for year, d in data.items():
        phi[year] = dispersion(d['units'], counties, X, penalty)
        year_variants = {k:({o:v for o, v in opt.items() if o != 'survey'} if year != '2022' else opt) for k, opt in variants.items()}
        validation[year] = holdout(d['units'], counties, X, penalty, phi[year], year_variants)
        for name, options in year_variants.items():
            options = dict(options); terms = options.pop('survey', None)
            model = fit(d['units'], counties, X, penalty, phi[year], survey=terms(d['units']) if terms else None, **options)
            if name == 'party_race_age_model':fits[year] = model
            variant_shares[name][year] = statewide_shares(model, d['units'], counties)
    shares = variant_shares['party_race_age_model']
    n22 = np.array([data['2022']['statewide'][c] for c in CELLS], float); n26 = np.array([data['2026']['statewide'][c] for c in CELLS], float)
    r = {y:(data[y]['D'] + data[y]['R']) / data[y]['credited'] for y in DATES}
    point = decompose(n22, n26, shares['2022'], shares['2026'], r['2022'], r['2026'])
    sensitivity = {name:dict(decomposition={k:r6(v) for k, v in decompose(n22, n26, vs['2022'], vs['2026'], r['2022'], r['2026']).items()},
                             party_race_two_party_d_pct={y:group_shares(vs[y], data[y]['statewide']) for y in DATES},
                             holdout_vote_weighted_mae_pp={y:validation[y][name]['vote_weighted_mae_pp'] for y in DATES})
                   for name, vs in variant_shares.items()}
    # Convergence check: refit the primary model with twice the optimizer steps and report the largest movement.
    longer = {y:statewide_shares(fit(d['units'], counties, X, penalty, phi[y], steps=2 * STEPS), d['units'], counties) for y, d in data.items()}
    long_point = decompose(n22, n26, longer['2022'], longer['2026'], r['2022'], r['2026'])
    convergence = dict(steps=STEPS, compared_with_steps=2 * STEPS,
                       max_group_share_change_pp=r6(max(abs(a - b) for y in DATES for a, b in zip(group_shares(shares[y], data[y]['statewide']).values(),
                                                                                             group_shares(longer[y], data[y]['statewide']).values()))),
                       decomposition_change_pp={k:r6(long_point[k] - point[k]) for k in point})
    rng = np.random.default_rng(20261217); draws = []
    for _ in range(BOOTSTRAP):
        chosen = list(rng.choice(counties, len(counties)))
        draw = {}
        for year, d in data.items():
            units = [dict(u, id=u['id'] + f'#{i}', county=f'{u["county"]}#{i}') for i, c in enumerate(chosen) for u in d['units'] if u['county'] == c]
            names = sorted({u['county'] for u in units})
            draw[year] = statewide_shares(fit(units, names, X, penalty, phi[year], steps=CHECK_STEPS), units, names)
        draws.append(decompose(n22, n26, draw['2022'], draw['2026'], r['2022'], r['2026']))
    interval = {k:[r6(np.percentile([d[k] for d in draws], q)) for q in (5, 95)] for k in point}
    check = ces_check(inputs / 'ces2022-nc-party-race-cells.csv', shares['2022'], data['2022']['statewide'])
    cell_rows = [dict(party=p, race=rc, age=a, voters_2022=int(n22[i]), voters_2026=int(n26[i]),
                      two_party_d_2022_pct=r6(100 * shares['2022'][i]), two_party_d_2026_pct=r6(100 * shares['2026'][i]),
                      change_pp=r6(100 * (shares['2026'][i] - shares['2022'][i])))
                 for i, (p, rc, a) in enumerate(CELLS)]
    precinct_rows = []
    units = {y:{u['id']:u for u in data[y]['units'] if u['precinct']} for y in DATES}
    for uid in sorted(set(units['2022']) & set(units['2026'])):
        local = {}
        for y in DATES:
            _, S = predict(fits[y], [units[y][uid]], counties); local[y] = S[0]
        u22, u26 = units['2022'][uid], units['2026'][uid]
        a = np.array([u22['cells'][c] for c in CELLS], float); b = np.array([u26['cells'][c] for c in CELLS], float)
        part = decompose(a, b, local['2022'], local['2026'], (u22['D'] + u22['R']) / a.sum(), (u26['D'] + u26['R']) / b.sum())
        actual = 100 * ((u26['D'] - u26['R']) / b.sum() - (u22['D'] - u22['R']) / a.sum())
        precinct_rows.append(dict(county=u22['county'], precinct=uid.split('|')[2], voters_2022=int(a.sum()), voters_2026=int(b.sum()),
                                  actual_change_pp=r6(actual), **{k:r6(v) for k, v in part.items()}))
    summary = dict(
        state='NC', contest='US Senate, two-party, 2022 vs 2026', cells=len(CELLS), design_columns=columns,
        units={y:dict(total=len(d['units']), precincts=sum(u['precinct'] for u in d['units'])) for y, d in data.items()},
        dispersion=phi, statewide_decomposition={k:r6(v) for k, v in point.items()}, bootstrap_5_95=interval, bootstrap_draws=BOOTSTRAP,
        holdout_by_county=validation, ces_2022_check=check, sensitivity=sensitivity, convergence=convergence,
        primary_variant=dict(name='party_race_age_model', chosen_before_decomposition_by='mean county-holdout error across years',
                             lowest_mean_holdout_variant=min(sensitivity, key=lambda k:sum(sensitivity[k]['holdout_vote_weighted_mae_pp'].values()))),
 matched_precincts=len(precinct_rows),
        interpretation=dict(turnout_mix='who voted, by registered party x race x age (observed counts)',
                            vote_choice='modeled change in each group\'s two-party Democratic share; includes switching, '
                                        'within-group differences in who turned out, and candidate effects',
                            senate_rolloff='change in the share of credited voters casting a D or R Senate vote'),
        individual_records_used=False)
    output = Path(output); output.mkdir(parents=True)
    for name, rows in (('nc-cell-vote-shares.csv', cell_rows), ('nc-precinct-model-decomposition.csv', precinct_rows), ('nc-ces-check.csv', check)):
        stream = io.StringIO(newline=''); writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows); (output / name).write_bytes(stream.getvalue().encode())
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


REPRODUCE = '''import csv,hashlib,io,json,math,os,socket,subprocess,sys,tempfile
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
from scripts.switching_nc_model import build
TOL=0.05
def same(a,b):
 if isinstance(a,dict):return isinstance(b,dict) and a.keys()==b.keys() and all(same(a[k],b[k]) for k in a)
 if isinstance(a,list):return isinstance(b,list) and len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
 try:x,y=float(a),float(b)
 except (TypeError,ValueError):return a==b
 return math.isclose(x,y,abs_tol=TOL)
def parsed(path):
 text=path.read_text()
 return json.loads(text) if path.suffix=='.json' else list(csv.DictReader(io.StringIO(text)))
largest=0
with tempfile.TemporaryDirectory() as temporary:
 out=Path(temporary)/'results';build(root/'inputs',out)
 expected={p.name for p in (root/'results').iterdir()}
 if {p.name for p in out.iterdir()}!=expected:raise ValueError('Output inventory differs')
 exact=0
 for name in sorted(expected):
  if (out/name).read_bytes()==(root/'results'/name).read_bytes():exact+=1;continue
  if not same(parsed(out/name),parsed(root/'results'/name)):raise ValueError('Replay differs beyond %s points: %s'%(TOL,name))
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass',outputs=len(expected),byte_identical=exact,numeric_tolerance_pp=TOL,external_operations=0)))
'''
CODE = ('scripts/switching_nc_model.py', 'scripts/switching_nc_pilot_analysis.py', 'scripts/switching_data_nc_pilot.py',
        'tests/test_switching_nc_model.py')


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
    run = sub.add_parser('build'); run.add_argument('--inputs', type=Path, required=True); run.add_argument('--output', type=Path, required=True)
    ex = sub.add_parser('extract-ces'); ex.add_argument('--ces', type=Path, required=True); ex.add_argument('--output', type=Path, required=True)
    pack = sub.add_parser('package')
    for name in ('repository', 'inputs', 'readme', 'output'):pack.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'extract-ces':
        rows = extract_ces(args.ces); stream = io.StringIO(newline='')
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
        args.output.write_bytes(stream.getvalue().encode()); print(json.dumps(rows))
    elif args.command == 'package':print(json.dumps(package(args.repository, args.inputs, args.readme, args.output)))
    else:print(json.dumps(build(args.inputs, args.output), sort_keys=True, default=float)[:4000])
