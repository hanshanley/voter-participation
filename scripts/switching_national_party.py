"""Party layer for the all-state model: split county groups by registered party where turnout by party is published.

For each state with county counts of voters by registered party in both years:
1. Citizens by group x party: a CES 2022 prior (official registration among citizens, by race x age x degree), raked to
   county registration by party where published (unregistered and unaffiliated citizens are OTHER).
2. Voters by group x party: the national model's voters by group, raked to the official county voters by party, with a
   CES prior for relative turnout by party within groups.
3. Choice by party: logit S[unit, group, party] = national logit S[unit, group] + party effect + party x race effect +
   unit effect. 2022 party effects are anchored to CES 2022 validated voters by official registration; 2026 uses the
   stable-bias step (anchored 2022 plus the change between unanchored fits). Both years are calibrated to official
   results with a state-wide shift.
Validated in North Carolina: with county totals only, the layer attributes 9.28 points (40%) of the Senate swing to who
voted, against 9.27 points (41%) from the precinct model with the full party x race x age joint. Estimating voters by party
from registration alone (estimated_voters) failed the same test, so only states publishing voters by party are used.
"""

import csv
import io
import json
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np

PARTIES = ('DEM', 'REP', 'OTHER')
PARTY_CES = {'2':0, '8':1}
PARTY_FILE = 'party-sources/party-turnout-by-county.csv'
PRIOR_FILE = 'ces2022-party-priors.csv'
CELL_FILE = 'ces2022-validated-party-cells.csv'
TURNOUT_FILE = 'ces2022-party-turnout-cells.csv'
STEPS = 4000


def sigmoid(x):return 1 / (1 + np.exp(-x))


def number(value):return int(float(str(value).replace(',', '')))


# ---------------------------------------------------------------- official counts

def county_names(geo_zip):
    """{(state fips, normalized name): county fips} from the Census cartographic county file."""
    sys.path.insert(0, str(Path(__file__).resolve().parent / 'vendor_pyshp'))
    import shapefile
    with zipfile.ZipFile(geo_zip) as archive:
        name = [n for n in archive.namelist() if n.endswith('.dbf')][0]
        reader = shapefile.Reader(dbf=io.BytesIO(archive.read(name)))
        fields = [f[0] for f in reader.fields[1:]]
        return {(r[fields.index('STATEFP')], norm(r[fields.index('NAME')])):r[fields.index('GEOID')] for r in reader.records()}


def norm(name):
    name = re.sub(r'[^A-Z ]', '', str(name).upper().replace('SAINT ', 'ST ').replace('ST. ', 'ST '))
    return re.sub(r'\b(COUNTY|PARISH)\b', '', name).strip()


def nc_counts(history, voter_stats):
    def read(path):
        out = defaultdict(lambda:np.zeros(3))
        with zipfile.ZipFile(path) as archive, archive.open(archive.namelist()[0]) as stream:
            for row in csv.DictReader(io.TextIOWrapper(stream, 'utf-8', errors='replace'), delimiter='\t'):
                out[row['county_desc'].upper()][{'DEM':0, 'REP':1}.get(row['party_cd'], 2)] += int(row['total_voters'])
        return out
    voted, registered = read(history), read(voter_stats)
    return {'0500000US37' + f'{2 * i + 1:03d}':dict(registered=registered[n], voted=voted[n]) for i, n in enumerate(sorted(voted))}


def la_counts(path):
    if str(path).endswith('.xls'):
        import xlrd
        sheet = xlrd.open_workbook(str(path), logfile=io.StringIO()).sheet_by_index(0); rows = [sheet.row_values(i) for i in range(sheet.nrows)]
    else:
        import openpyxl
        rows = [list(r) for r in openpyxl.load_workbook(path, read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True)]
    out, parish, reg = {}, None, None
    for row in rows:
        if len(row) < 16:continue
        label = str(row[1] or '').strip()
        if label.startswith('PAR '):parish, reg = int(label[4:]), np.array([number(row[c] or 0) for c in (7, 11, 15)], float)
        elif label == '# VOTING' and parish:
            out['0500000US22' + f'{2 * parish - 1:03d}'] = dict(registered=reg, voted=np.array([number(row[c] or 0) for c in (7, 11, 15)], float)); parish = None
    return out


MD_FIPS = {'ALLEGANY':'001', 'ANNE ARUNDEL':'003', 'BALTIMORE COUNTY':'005', 'CALVERT':'009', 'CAROLINE':'011', 'CARROLL':'013', 'CECIL':'015',
           'CHARLES':'017', 'DORCHESTER':'019', 'FREDERICK':'021', 'GARRETT':'023', 'HARFORD':'025', 'HOWARD':'027', 'KENT':'029',
           'MONTGOMERY':'031', "PRINCE GEORGE'S":'033', "QUEEN ANNE'S":'035', "SAINT MARY'S":'037', 'SOMERSET':'039', 'TALBOT':'041',
           'WASHINGTON':'043', 'WICOMICO':'045', 'WORCESTER':'047', 'BALTIMORE CITY':'510'}


def md_counts(path):
    import pdfplumber
    header = 'LBE Election Day Early Voting Vote By Mail Provisional Eligible Voters TURNOUT'
    with pdfplumber.open(path) as document:lines = [l for page in document.pages for l in page.extract_text().splitlines()]
    out = defaultdict(lambda:dict(registered=np.zeros(3), voted=np.zeros(3))); section = None
    for index, line in enumerate(lines):
        if line.strip() == header:section = lines[index - 1].strip(); continue
        if not section or section == 'Statewide':continue
        match = re.match(r"^([A-Za-z' .]+?)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+([\d,]+)\s+[\d.]+%", line.strip())
        if not match or match.group(1).upper() == 'TOTAL':continue
        values = [number(x) for x in match.groups()[1:]]; p = {'Democrat':0, 'Republican':1}.get(section, 2)
        geo = '0500000US24' + MD_FIPS[match.group(1).upper()]
        out[geo]['voted'][p] += sum(values[:4]); out[geo]['registered'][p] += values[4]
    return dict(out)


def co_counts(path, sheet, names):
    import openpyxl
    rows = [r for r in openpyxl.load_workbook(path, read_only=True, data_only=True)[sheet].iter_rows(values_only=True) if any(c is not None for c in r)]
    head = next(i for i, r in enumerate(rows) if r[0] == 'COUNTY'); columns = [str(c) for c in rows[head]]
    out = {}
    for r in rows[head + 1:]:
        if r[0] in (None, 'Grand Total') or str(r[0]).startswith('Total'):continue
        if str(r[0]).upper().startswith('END OF'):break
        voted = np.zeros(3)
        for c, v in zip(columns, r):
            if c in ('COUNTY', 'VOTER COUNTS', 'Grand Total', 'None') or v is None:continue
            voted[{'DEM':0, 'REP':1}.get(c, 2)] += number(v)
        out['0500000US' + names['08', norm(r[0])]] = dict(registered=None, voted=voted)
    return out


def read_party_csv(path):
    """Agent-collected official county counts: {(state, year): {geo: dict(registered, voted)}} (registered may be None)."""
    out = defaultdict(lambda:defaultdict(lambda:dict(registered=np.full(3, np.nan), voted=np.full(3, np.nan))))
    with open(path, newline='') as stream:
        for row in csv.DictReader(stream):
            if not row['county_fips'] or row['county_fips'].endswith('000'):continue
            cell = out[row['state'], str(row['year'])]['0500000US' + row['county_fips'].zfill(5)]; p = PARTIES.index(row['party'])
            if row['registered'] not in ('', None):cell['registered'][p] = float(row['registered'])
            if row['voted'] not in ('', None):cell['voted'][p] = float(row['voted'])
    clean = {}
    for key, units in out.items():
        clean[key] = {g:dict(registered=v['registered'] if np.isfinite(v['registered']).all() else None,
                             voted=v['voted'] if np.isfinite(v['voted']).all() else None)
                      for g, v in units.items() if np.isfinite(v['voted']).all() or np.isfinite(v['registered']).all()}
    return clean


def party_counts(inputs):
    """All county party counts: {state: {year: {geo: counts}}}, both years required."""
    inputs = Path(inputs); names = county_names(inputs / 'geo' / 'cb_2024_us_county_20m.zip'); official = inputs / 'official'
    counts = defaultdict(dict)
    counts['NC'] = {y:nc_counts(official / f'nc-history_stats_{d}.zip', official / f'nc-voter_stats_{d}.zip') for y, d in (('2022', '20221108'), ('2026', '20261103'))}
    counts['LA'] = {'2022':la_counts(official / 'la-2022_1108_sta.xls'), '2026':la_counts(official / 'la-2026_1103_sta.xlsx')}
    counts['MD'] = {'2022':md_counts(official / 'md-2022-official-by-party-and-county.pdf'), '2026':md_counts(official / 'md-2026-official-by-party-and-county.pdf')}
    counts['CO'] = {'2022':co_counts(official / 'co-2022-election-activity-20221113.xlsx', 'All_Returned_Ballots_By_County', names),
                    '2026':co_counts(official / 'co-2026-general-election-activity-final.xlsx', 'All_Accepted_Ballots_By_County', names)}
    if (inputs / PARTY_FILE).exists():
        for (state, year), units in read_party_csv(inputs / PARTY_FILE).items():
            if state not in ('NC', 'LA', 'MD', 'CO'):counts[state][year] = units
    return {s:v for s, v in counts.items() if all(v.get(y) for y in ('2022', '2026'))}


# ---------------------------------------------------------------- CES priors and cells

def ces_group(row, year):
    race = 'HISPANIC' if row['hispanic'] == '1' or row['race'] == '3' else {'1':'WHITE', '2':'BLACK', '4':'ASIAN'}.get(row['race'], 'OTHER')
    age = int(year) - int(row['birthyr']); age = '18-24' if age < 25 else '25-44' if age < 45 else '45-64' if age < 65 else '65+'
    return race, age, 'COLLEGE' if row['educ'] in ('5', '6') else 'NONCOLLEGE'


def extract_ces_party(ces2022, inputs, chosen, contest_items, party_state_fips):
    """Weighted CES 2022 cells (no respondent rows): citizens and validated voters by group x party in party-registration
    states, and validated voters' two-party choice by state x party x race in each state's contest."""
    priors = defaultdict(lambda:[0.0, 0.0]); cells = defaultdict(lambda:[0.0, 0.0, 0]); turnout = defaultdict(lambda:[0.0, 0.0, 0])
    fips_state = {v:k for k, v in contest_items['fips'].items()}
    with open(ces2022, encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            fips = row['inputstate'].zfill(2); group = ces_group(row, '2022'); party = PARTIES[PARTY_CES.get(row['TS_partyreg'], 2)]
            voted = row['TS_g2022'] in set('123456')
            state = fips_state.get(fips)
            if fips in party_state_fips and row['commonweight'] not in ('', 'NA'):
                cell = priors[group + (party,)]; cell[0] += float(row['commonweight']); cell[1] += float(row['commonweight']) * voted
                cell = turnout[state, party]; cell[0] += float(row['commonweight']); cell[1] += float(row['commonweight']) * voted; cell[2] += 1
            if state in chosen and voted and row['vvweight_post'] not in ('', 'NA'):
                side = contest_items['item'](state, row)
                if side is None:continue
                for key in ((state, party, group[0]), (state, party, 'ALL')):
                    c = cells[key]; c[1] += float(row['vvweight_post']); c[2] += 1
                    if side == 'D':c[0] += float(row['vvweight_post'])
    write = lambda path, header, rows:Path(path).write_text(','.join(header) + '\n' + ''.join(','.join(str(x) for x in r) + '\n' for r in rows))
    write(Path(inputs) / PRIOR_FILE, ('race', 'age', 'education', 'party', 'weighted_citizens', 'weighted_validated_voters'),
          [k + (round(v[0], 6), round(v[1], 6)) for k, v in sorted(priors.items())])
    write(Path(inputs) / TURNOUT_FILE, ('state', 'party', 'weighted_citizens', 'weighted_validated_voters', 'respondents'),
          [k + (round(v[0], 6), round(v[1], 6), v[2]) for k, v in sorted(turnout.items())])
    write(Path(inputs) / CELL_FILE, ('state', 'party', 'race', 'weighted_d', 'weighted_two_party', 'respondents'),
          [k + (round(v[0], 6), round(v[1], 6), v[2]) for k, v in sorted(cells.items())])


def read_priors(path, groups):
    pop = np.ones((len(groups), 3)); voted = np.full((len(groups), 3), 0.5); index = {g:i for i, g in enumerate(groups)}
    with open(path, newline='') as stream:
        for r in csv.DictReader(stream):
            i, p = index[r['race'], r['age'], r['education']], PARTIES.index(r['party'])
            pop[i, p] += float(r['weighted_citizens']); voted[i, p] += float(r['weighted_validated_voters'])
    return pop / pop.sum(1, keepdims=True), voted / pop


def read_cells(path):
    with open(path, newline='') as stream:
        return [dict(r, weighted_d=float(r['weighted_d']), weighted_two_party=float(r['weighted_two_party']), respondents=int(r['respondents']))
                for r in csv.DictReader(stream)]


def survey_terms(cells, state, groups, minimum=20):
    terms = []
    for c in cells:
        if c['state'] != state or c['respondents'] < minimum or not c['weighted_two_party']:continue
        mask = np.zeros((len(groups), 3)); p = PARTIES.index(c['party'])
        for i, g in enumerate(groups):
            if c['race'] == 'ALL' or g[0] == c['race']:mask[i, p] = 1
        terms.append((mask, c['weighted_d'] / c['weighted_two_party'] * c['respondents'], float(c['respondents'])))
    return terms


# ---------------------------------------------------------------- layer

def rake(seed, row, col, iterations=200):
    x = np.maximum(seed, 1e-12).copy(); col = col * row.sum() / max(col.sum(), 1e-12)
    for _ in range(iterations):
        x *= (row / np.maximum(x.sum(1), 1e-12))[:, None]; x *= (col / np.maximum(x.sum(0), 1e-12))[None, :]
    return x * (row / np.maximum(x.sum(1), 1e-12))[:, None]


def joint(N, T, counts, prior_pop, prior_turnout):
    seed = N[:, None] * prior_pop; reg = counts.get('registered')
    if reg is not None:Np = rake(seed, N, np.array([reg[0], reg[1], max(N.sum() - reg[0] - reg[1], 0.0)]))
    else:Np = seed
    rel = prior_turnout / np.maximum((prior_pop * prior_turnout).sum(1, keepdims=True), 1e-12)
    E = rake(Np * np.minimum(T[:, None] * rel, 0.99), N * T, np.asarray(counts['voted'], float))
    return Np, E


def fit_choice(L, E, D, R, race_index, dispersion, steps=STEPS, lr=0.05, survey=(), start=None, frozen=False):
    """logit S[u, g, p] = L[u, g] + a[p] + b[p, race] + unit[u] (+ state shift when frozen; a, b, OTHER and WHITE fixed)."""
    U = len(D); a = np.zeros(3) if start is None else start['a'].copy(); b = np.zeros((3, 5)) if start is None else start['b'].copy()
    unit, shift = np.zeros(U), np.zeros(1)
    mask_a = np.array([1.0, 1.0, 0.0]); mask_b = np.ones((3, 5)); mask_b[2] = 0; mask_b[:, 0] = 0
    params = [a, b, unit, shift]; m = [np.zeros_like(x) for x in params]; v = [np.zeros_like(x) for x in params]
    W = E / E.sum((1, 2), keepdims=True); n = D + R; scale = n.sum() / dispersion
    eta = lambda:L[:, :, None] + (a * mask_a)[None, None, :] + (b * mask_b)[:, race_index].T[None, :, :] + unit[:, None, None] + shift[0]
    for step in range(1, steps + 1):
        S = sigmoid(eta()); pi = np.clip((W * S).sum((1, 2)), 1e-9, 1 - 1e-9)
        G = W * S * (1 - S) * ((D / pi - R / (1 - pi)) / dispersion)[:, None, None]
        for mask, k, nn in survey:
            w = E * mask[None]; share = np.clip((w * S).sum() / w.sum(), 1e-9, 1 - 1e-9)
            G += (k / share - (nn - k) / (1 - share)) * w * S * (1 - S) / w.sum()
        grads = [np.zeros(3) if frozen else -G.sum((0, 1)) * mask_a / scale + a / 9 / scale,
                 np.zeros((3, 5)) if frozen else -np.stack([G[:, race_index == r, :].sum((0, 1)) for r in range(5)], 1) * mask_b / scale + b / scale,
                 -G.sum((1, 2)) / scale + unit / 0.25 / scale, np.array([-G.sum() / scale]) if frozen else np.zeros(1)]
        for i, grad in enumerate(grads):
            m[i] = 0.9 * m[i] + 0.1 * grad; v[i] = 0.999 * v[i] + 0.001 * grad ** 2
            params[i] -= lr * (m[i] / (1 - 0.9 ** step)) / (np.sqrt(v[i] / (1 - 0.999 ** step)) + 1e-12)
    return sigmoid(eta()), dict(a=a * mask_a, b=b * mask_b, shift=float(shift[0]))


def mode(counts):
    """'observed' if every unit has voters by party in both years, 'registration' if every unit has registration by party."""
    years = [counts[y].values() for y in ('2022', '2026')]
    if all(c.get('voted') is not None for v in years for c in v):return 'observed'
    if all(c.get('registered') is not None for v in years for c in v):return 'registration'
    return None


def state_layer(state, fits, data, counts, priors, cells, groups, races, units=None, steps=STEPS, turnout_cells=None, force=None):
    """Party-split arrays for one state: {year: dict(N, T, S)} over (unit, group, party), plus fitted party effects.
    Voters by party are observed (official counts) or, where only registration is published, estimated."""
    race_index = np.array([races.index(g[0]) for g in groups]); s = fits['states'].index(state)
    idx = np.where(fits['2022']['state_idx'] == s)[0] if units is None else units
    kind = force or mode(counts)
    idx = np.array([i for i in idx if all(data[y][i]['geo'].split('#')[0] in counts[y] for y in ('2022', '2026'))], int)
    estimated = estimated_voters(state, fits, data, idx, counts, priors, turnout_cells, groups, steps=steps) if kind == 'registration' else None
    prep = {}
    for y in ('2022', '2026'):
        f = fits[y]; rows = [data[y][i] for i in idx]; keep = list(range(len(rows)))
        if estimated:Np, E = estimated[y]['N'], estimated[y]['E']
        else:
            Np, E = zip(*[joint(f['N'][idx[k]], f['T'][idx[k]], counts[y][rows[k]['geo'].split('#')[0]], *priors) for k in keep])
            Np, E = np.array(Np), np.array(E)
        sub = idx[keep]
        prep[y] = dict(N=Np, E=E, L=np.log(f['S'][sub] / (1 - f['S'][sub])), D=np.array([rows[k]['D'] for k in keep], float),
                       R=np.array([rows[k]['R'] for k in keep], float), phi=f['phi']['choice'], geo=[rows[k]['geo'] for k in keep])
    if prep['2022']['geo'] != prep['2026']['geo']:raise ValueError('Party counts cover different units in the two years: ' + state)
    args = lambda y:(prep[y]['L'], prep[y]['E'], prep[y]['D'], prep[y]['R'], race_index, prep[y]['phi'])
    _, anchored = fit_choice(*args('2022'), survey=survey_terms(cells, state, groups), steps=steps)
    _, eco22 = fit_choice(*args('2022'), steps=steps); _, eco26 = fit_choice(*args('2026'), steps=steps)
    S22, p22 = fit_choice(*args('2022'), start=anchored, frozen=True, steps=steps)
    S26, p26 = fit_choice(*args('2026'), start=dict(a=anchored['a'] + eco26['a'] - eco22['a'], b=anchored['b'] + eco26['b'] - eco22['b']), frozen=True, steps=steps)
    out = {}
    for y, S in (('2022', S22), ('2026', S26)):
        N, E = prep[y]['N'], prep[y]['E']
        out[y] = dict(N=N, T=np.divide(E, N, out=np.zeros_like(E), where=N > 0), S=S, D=prep[y]['D'], R=prep[y]['R'], geo=prep[y]['geo'])
    out['effects'] = {'2022':p22, '2026':p26}; out['mode'] = kind
    return out


def decompose3(N22, N26, T22, T26, S22, S26):
    def margin(N, T, S):
        E = N * T; return float((E * (2 * S - 1)).sum() / E.sum())
    corners = {k:margin((N22, N26)[k[0]], (T22, T26)[k[1]], (S22, S26)[k[2]]) for k in np.ndindex(2, 2, 2)}
    def effect(axis):
        total = 0.0
        for other in np.ndindex(2, 2):
            hi, lo = list(other), list(other); hi.insert(axis, 1); lo.insert(axis, 0)
            total += (1 / 3 if sum(other) in (0, 2) else 1 / 6) * (corners[tuple(hi)] - corners[tuple(lo)])
        return 100 * total
    return dict(observed_change_pp=100 * (corners[1, 1, 1] - corners[0, 0, 0]), population_registration_pp=effect(0),
                differential_turnout_pp=effect(1), vote_choice_pp=effect(2))


def party_summary(layer, groups):
    out = {}
    for y in ('2022', '2026'):
        E = layer[y]['N'] * layer[y]['T']; S = layer[y]['S']
        out[y] = {p:dict(voter_share_pct=100 * E[:, :, i].sum() / E.sum(), dem_two_party_pct=100 * (E * S)[:, :, i].sum() / E[:, :, i].sum(),
                         turnout_pct=100 * E[:, :, i].sum() / layer[y]['N'][:, :, i].sum()) for i, p in enumerate(PARTIES)}
    return out


def combined(fits, data, counts, priors, cells, groups, races, steps=STEPS, turnout_cells=None):
    """Party layers for every state with counts, plus the national decomposition with party-split units substituted."""
    layers, states = {}, fits['states']
    for state in sorted(counts):
        if state in states and mode(counts[state]) == 'observed':  # registration-only estimates failed validation (see registration_test)
            layers[state] = state_layer(state, fits, data, counts[state], priors, cells, groups, races, steps=steps, turnout_cells=turnout_cells)
    parts = {y:dict(N=[], T=[], S=[]) for y in ('2022', '2026')}
    for s, state in enumerate(states):
        idx = np.where(fits['2022']['state_idx'] == s)[0]
        layer = layers.get(state); covered = set(layer['2022']['geo']) if layer else set()
        for y in ('2022', '2026'):
            f = fits[y]; rest = [i for i in idx if data[y][i]['geo'] not in covered]
            for key in ('N', 'T', 'S'):
                parts[y][key].append(f[key][rest].reshape(-1))
                if layer:parts[y][key].append(layer[y][key].reshape(-1))
    flat = {y:{k:np.concatenate(v) for k, v in parts[y].items()} for y in parts}
    national = decompose3(flat['2022']['N'], flat['2026']['N'], flat['2022']['T'], flat['2026']['T'], flat['2022']['S'], flat['2026']['S'])
    out = dict(national=national, states={}, parties={}, coverage={})
    for state, layer in layers.items():
        out['states'][state] = decompose3(layer['2022']['N'], layer['2026']['N'], layer['2022']['T'], layer['2026']['T'], layer['2022']['S'], layer['2026']['S'])
        out['parties'][state] = party_summary(layer, groups); out['coverage'][state] = dict(units=len(layer['2022']['geo']), voters_by_party=layer['mode'])
    return out


def read_turnout_cells(path):
    with open(path, newline='') as stream:
        return {(r['state'], r['party']):(float(r['weighted_citizens']), float(r['weighted_validated_voters']), int(r['respondents'])) for r in csv.DictReader(stream)}


def fit_turnout(Lt, Np, V, dispersion, steps=STEPS, lr=0.05, survey=(), start=None, frozen=False):
    """logit T[u, g, p] = Lt[u, g] + c[p] + unit[u] (+ shift when frozen); c[OTHER] = 0. Binomial on unit voters / citizens.
    survey: [(party index, k, n)] evidence on the state turnout rate of a party's citizens."""
    U = len(V); c = np.zeros(3) if start is None else start['c'].copy(); unit, shift = np.zeros(U), np.zeros(1); mask = np.array([1.0, 1.0, 0.0])
    params = [c, unit, shift]; m = [np.zeros_like(x) for x in params]; v = [np.zeros_like(x) for x in params]
    n = Np.sum((1, 2)); W = Np / n[:, None, None]; scale = n.sum() / dispersion
    eta = lambda:Lt[:, :, None] + (c * mask)[None, None, :] + unit[:, None, None] + shift[0]
    for step in range(1, steps + 1):
        T = sigmoid(eta()); pi = np.clip((W * T).sum((1, 2)), 1e-9, 1 - 1e-9)
        G = W * T * (1 - T) * ((V / pi - (n - V) / (1 - pi)) / dispersion)[:, None, None]
        for p, k, nn in survey:
            w = Np[:, :, p]; rate = np.clip((w * T[:, :, p]).sum() / w.sum(), 1e-9, 1 - 1e-9)
            G[:, :, p] += (k / rate - (nn - k) / (1 - rate)) * w * T[:, :, p] * (1 - T[:, :, p]) / w.sum()
        grads = [np.zeros(3) if frozen else -G.sum((0, 1)) * mask / scale + c / 9 / scale, -G.sum((1, 2)) / scale + unit / 0.25 / scale,
                 np.array([-G.sum() / scale]) if frozen else np.zeros(1)]
        for i, grad in enumerate(grads):
            m[i] = 0.9 * m[i] + 0.1 * grad; v[i] = 0.999 * v[i] + 0.001 * grad ** 2
            params[i] -= lr * (m[i] / (1 - 0.9 ** step)) / (np.sqrt(v[i] / (1 - 0.999 ** step)) + 1e-12)
    return sigmoid(eta()), dict(c=c * mask)


def turnout_survey(cells, state, actual_rate, design_effect=2.0):
    """CES validated turnout by party in the state, logit-shifted so the CES overall rate equals the actual rate."""
    rows = {p:cells.get((state, p)) for p in PARTIES}
    if any(r is None or r[2] < 30 for r in rows.values()):return []
    overall = sum(r[1] for r in rows.values()) / sum(r[0] for r in rows.values())
    shift = np.log(actual_rate / (1 - actual_rate)) - np.log(overall / (1 - overall)); out = []
    for i, p in enumerate(PARTIES):
        rate = sigmoid(np.log(rows[p][1] / rows[p][0] / (1 - rows[p][1] / rows[p][0])) + shift); n = rows[p][2] / design_effect
        out.append((i, rate * n, n))
    return out


def estimated_voters(state, fits, data, units, counts, priors, turnout_cells, groups, steps=STEPS):
    """Voters by group x party when only registration by party is published: party turnout effects estimated from county
    variation, anchored in 2022 to CES and carried to 2026 by the stable-bias step; both years calibrated to unit voters."""
    from scripts.switching_national_model import Model
    s = fits['states'].index(state); prep = {}
    for y in ('2022', '2026'):
        f = fits[y]; rows = [data[y][i] for i in units]
        Np = np.array([joint(f['N'][i], f['T'][i], dict(registered=counts[y][r['geo'].split('#')[0]]['registered'], voted=np.ones(3)), *priors)[0]
                       for i, r in zip(units, rows)])
        model = Model(len(fits['states']), len(units))
        Lt = model.logits(f['turnout'], f['state_idx'][units], use_unit=False)
        V = np.array([r['voters'] for r in rows], float)
        prep[y] = dict(Np=Np, Lt=Lt, V=np.minimum(V, Np.sum((1, 2)) * 0.99), phi=f['phi']['turnout'])
    actual = prep['2022']['V'].sum() / prep['2022']['Np'].sum()
    args = lambda y:(prep[y]['Lt'], prep[y]['Np'], prep[y]['V'], prep[y]['phi'])
    _, anchored = fit_turnout(*args('2022'), survey=turnout_survey(turnout_cells, state, actual), steps=steps)
    _, eco22 = fit_turnout(*args('2022'), steps=steps); _, eco26 = fit_turnout(*args('2026'), steps=steps)
    T22, _ = fit_turnout(*args('2022'), start=anchored, frozen=True, steps=steps)
    T26, _ = fit_turnout(*args('2026'), start=dict(c=anchored['c'] + eco26['c'] - eco22['c']), frozen=True, steps=steps)
    return {'2022':dict(N=prep['2022']['Np'], E=prep['2022']['Np'] * T22), '2026':dict(N=prep['2026']['Np'], E=prep['2026']['Np'] * T26)}


def registration_test(fits, data, counts, priors, cells, turnout_cells, groups, races, steps=STEPS):
    """For states with official voters by party and registration: observed layer vs registration-only estimate."""
    out = {}
    for state in sorted(counts):
        if state not in fits['states'] or mode(counts[state]) != 'observed':continue
        if not all(c.get('registered') is not None for y in ('2022', '2026') for c in counts[state][y].values()):continue
        result = {}
        for kind in ('observed', 'registration'):
            layer = state_layer(state, fits, data, counts[state], priors, cells, groups, races, steps=steps, turnout_cells=turnout_cells, force=kind)
            d = decompose3(layer['2022']['N'], layer['2026']['N'], layer['2022']['T'], layer['2026']['T'], layer['2022']['S'], layer['2026']['S'])
            shares = {y:(100 * (layer[y]['N'] * layer[y]['T']).sum((0, 1)) / (layer[y]['N'] * layer[y]['T']).sum()).round(3).tolist() for y in ('2022', '2026')}
            result[kind] = dict(composition_pp=round(d['population_registration_pp'] + d['differential_turnout_pp'], 6),
                                modeled_change_pp=round(d['observed_change_pp'], 6), voter_share_by_party_pct=shares)
        out[state] = result
    return out
