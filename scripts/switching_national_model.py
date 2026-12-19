"""National county model of the 2022-to-2026 midterm swing: who voted (race x age x education) and how they voted.

Units are counties (statewide in AK and CT) in every state with the same statewide office on the ballot in both
midterms (governor, else US Senate), using NPR/AP county results. Citizen adults per county and group come from ACS
5-year tables (2018-22 for 2022, 2020-24 for 2026; see acs_cvap_v2).

Stage 1 (turnout): logit tau[u, g] = group effects + state x race/age/education effects + unit effect, fitted to county
voters / citizen adults (binomial with overdispersion). 2022 adds CPS 2022 state turnout by race, age and education,
shifted on the logit scale to each state's actual turnout so CPS over-reporting cancels.
Stage 2 (choice): logit sigma[u, g] with the same structure, fitted to county two-party results with groups weighted
by their estimated voters. 2022 adds CES 2022 validated voters' choice in the same contest, by state x race, age and
education.
2026 effects are centered on the 2022 estimates (panel prior), so group gaps move only where county data require.
"""

import csv
import hashlib
import io
import json
import zipfile
import zlib
from collections import defaultdict
from pathlib import Path

import numpy as np

from scripts.switching_national_acs import AGES, EDUCATION, GROUPS, POPEST_FILE, RACES, cvap, popest_targets, read_popest

YEARS = ('2022', '2026')
ACS = {'2022':'acs5-2022-county-extract.zip', '2026':'acs5-2024-county-extract.zip'}
STATEWIDE_UNIT = {'AK', 'CT'}
FIPS = {'AL':'01', 'AK':'02', 'AZ':'04', 'AR':'05', 'CA':'06', 'CO':'08', 'CT':'09', 'DE':'10', 'DC':'11', 'FL':'12', 'GA':'13',
        'HI':'15', 'ID':'16', 'IL':'17', 'IN':'18', 'IA':'19', 'KS':'20', 'KY':'21', 'LA':'22', 'ME':'23', 'MD':'24', 'MA':'25',
        'MI':'26', 'MN':'27', 'MS':'28', 'MO':'29', 'MT':'30', 'NE':'31', 'NV':'32', 'NH':'33', 'NJ':'34', 'NM':'35', 'NY':'36',
        'NC':'37', 'ND':'38', 'OH':'39', 'OK':'40', 'OR':'41', 'PA':'42', 'RI':'44', 'SC':'45', 'SD':'46', 'TN':'47', 'TX':'48',
        'UT':'49', 'VT':'50', 'VA':'51', 'WA':'53', 'WV':'54', 'WI':'55', 'WY':'56'}
DIMENSIONS = dict(race=(RACES, 0), age=(AGES, 1), education=(EDUCATION, 2))
INDEX = {d:np.array([g[i] for g in GROUPS]) for d, (_, i) in DIMENSIONS.items()}
PRIOR = dict(interaction=1.0, state=0.5, unit=0.5, change_state=0.3, change_interaction=0.3, change_unit=0.3)
CPS_GROUPS = {'White, non-Hispanic':('race', 'WHITE'), 'Black, non-Hispanic':('race', 'BLACK'), 'Hispanic, any race':('race', 'HISPANIC'),
              'Asian, non-Hispanic':('race', 'ASIAN'), 'Other, non-Hispanic':('race', 'OTHER'), '18 to 24 Years':('age', '18-24'),
              '25 to 44 Years':('age', '25-44'), '45 to 64 Years':('age', '45-64'), '65 Years and Over':('age', '65+'),
              "Bachelor's degree or more":('education', 'COLLEGE')}
CPS_NONCOLLEGE = ('Less than 9th grade', '9th–12th grade, no diploma', 'High school / GED', "Some college / associate's degree")
CPS_DESIGN_EFFECT = 2.0
CES_CONTEST = {'G':('CC22_413', 'GovCand{}Party'), 'H':('CC22_412', 'HouseCand{}Party'), 'S':('CC22_411', 'SenCand{}Party')}


def sigmoid(x):return 1 / (1 + np.exp(-x))


def logit(p):return np.log(p / (1 - p))


# ---------------------------------------------------------------- results

def races(raw):
    out = {}
    for year in YEARS:
        with zipfile.ZipFile(Path(raw) / f'npr-{year}.zip') as archive:
            names = set(archive.namelist())
            for office, file in (('G', 'gov.json'), ('S', 'senate.json')):
                for race in json.loads(archive.read(file))['results']:
                    if 'Runoff' in race['type'] or 'Special' in race['type'] or race['state'] not in FIPS:continue
                    county = f'counties/{race["state"]}-{race["id"]}.json'
                    rows = json.loads(archive.read(county))['results'] if county in names else []
                    out[year, race['state'], office] = dict(state=race, counties=rows)
    return out


def party_votes(candidates):
    return (sum(c['votes'] for c in candidates if c['party'] == 'Dem'), sum(c['votes'] for c in candidates if c['party'] == 'GOP'),
            sum(c['votes'] for c in candidates))


def contest_table(raw):
    """Chosen office per state and per-year unit results; voters = largest statewide-contest total in the unit."""
    all_races = races(raw); chosen = {}
    for state in FIPS:
        for office in ('G', 'S'):
            if all((y, state, office) in all_races for y in YEARS) and all(
                    min(party_votes(all_races[y, state, office]['state']['candidates'])[:2]) > 0 for y in YEARS):
                chosen[state] = office; break
    units = {y:defaultdict(lambda:dict(D=0, R=0, total=0)) for y in YEARS}; voters = {y:defaultdict(int) for y in YEARS}
    for (year, state, office), race in all_races.items():
        rows = race['counties'] if state not in STATEWIDE_UNIT and race['counties'] else [race['state']]
        per_unit = defaultdict(lambda:[0, 0, 0])
        for row in rows:
            geo = '0400000US' + FIPS[state] if state in STATEWIDE_UNIT or row['level'] == 'state' else '0500000US' + str(row['fips'])[:5]
            for i, v in enumerate(party_votes(row['candidates'])):per_unit[geo][i] += v
        for geo, (d, r, total) in per_unit.items():
            voters[year][geo] = max(voters[year][geo], total)
            if chosen.get(state) == office:
                u = units[year][geo]; u['state'] = state; u['D'] += d; u['R'] += r; u['total'] += total
    for y in YEARS:
        for geo, u in units[y].items():u['voters'] = voters[y][geo]
    return chosen, {y:dict(units[y]) for y in YEARS}


MERGED = {'0500000US29KC':('29095', '29047', '29165', '29037', '36000')}  # Kansas City reports separately from its four counties
HOUSE_CSV = 'house-sources/house-county-results.csv'  # relative to the inputs folder


def house_results(path, skip):
    """County U.S. House results for states without a same-office statewide race; drops counties containing a district
    piece without both a Democrat and a Republican in either year."""
    to_unit = {f:g for g, fs in MERGED.items() for f in fs}
    pieces = defaultdict(lambda:defaultdict(int))
    with open(path, newline='') as stream:
        for row in csv.DictReader(stream):
            if row['state'] in skip or row['year'] not in YEARS or row['district'] == 'MAYOR':continue
            geo = to_unit.get(row['county_fips'], '0500000US' + row['county_fips'])
            pieces[row['year'], row['state'], geo, row['district']][row['party']] += int(row['votes'])
    units = {y:defaultdict(lambda:dict(D=0, R=0, total=0)) for y in YEARS}; tainted = {y:set() for y in YEARS}
    for (year, state, geo, district), v in pieces.items():
        if v['DEM'] == 0 or v['REP'] == 0:tainted[year].add(geo)
        u = units[year][geo]; u['state'] = state; u['D'] += v['DEM']; u['R'] += v['REP']; u['total'] += sum(v.values())
    return {y:{g:dict(u, voters=u['total']) for g, u in units[y].items()} for y in YEARS}, tainted


CROSS_OFFICE = {'ND':{'2022':'S', '2026':'H'}}  # no same-office D-vs-R contest in both years (2022 House had no Democrat)


def npr_units(race, state):
    rows = race['counties'] if state not in STATEWIDE_UNIT and race['counties'] else [race['state']]
    out = defaultdict(lambda:dict(D=0, R=0, total=0))
    for row in rows:
        geo = '0400000US' + FIPS[state] if state in STATEWIDE_UNIT or row['level'] == 'state' else '0500000US' + str(row['fips'])[:5]
        d, r, t = party_votes(row['candidates']); u = out[geo]; u['state'] = state; u['D'] += d; u['R'] += r; u['total'] += t
    return {g:dict(u, voters=u['total']) for g, u in out.items()}


_POPEST = {}


POPULATION_MODES = ('age', 'race_age', 'acs')   # first is primary, chosen by population_selection


def population_(inputs, election, vintage, mode=None):
    """Citizen adults by unit x group on an election date: ACS citizenship and education, rescaled to Census population
    estimates (Vintage 2025) for that date. mode 'age' rescales county totals by age band (ACS race mix kept), 'race_age'
    rescales race x age totals, 'acs' uses the ACS 5-year files alone."""
    mode = mode or POPULATION_MODES[0]; path = Path(inputs) / POPEST_FILE; targets = None
    if path.exists() and mode != 'acs':
        if str(path) not in _POPEST:_POPEST[str(path)] = read_popest(path)
        targets = popest_targets(_POPEST[str(path)], election)
    return cvap(Path(inputs) / ACS[vintage], targets, mode=mode)


def assemble(raw, house_csv=None, pop_mode=None):
    house_csv = house_csv or Path(raw) / HOUSE_CSV
    chosen, results = contest_table(raw)
    population = {y:population_(raw, y, y, pop_mode) for y in YEARS}
    if house_csv and Path(house_csv).exists():
        house, tainted = house_results(house_csv, set(chosen))
        bad = tainted['2022'] | tainted['2026']
        house_states = sorted({u['state'] for u in house['2022'].values()} - set(CROSS_OFFICE))
        for y in YEARS:
            results[y].update({g:u for g, u in house[y].items() if u['state'] in house_states and g not in bad})
        all_races = races(raw)
        for state, offices in CROSS_OFFICE.items():
            if state in chosen:continue
            for y, office in offices.items():
                if office == 'H':results[y].update({g:u for g, u in house[y].items() if u['state'] == state and g not in tainted[y]})
                elif (y, state, office) in all_races:results[y].update(npr_units(all_races[y, state, office], state))
            chosen[state] = '/'.join(offices[y] for y in YEARS)
        for y in YEARS:
            for g, fips in MERGED.items():
                parts = ['0500000US' + f for f in fips if '0500000US' + f in population[y]]
                population[y][g] = sum(population[y][q] for q in parts)
        chosen.update({s:'H' for s in house_states})
    common = set.intersection(*[{g for g, u in results[y].items() if g in population[y] and u['D'] + u['R'] > 0} for y in YEARS])
    data = {}
    for y in YEARS:
        rows = [dict(geo=g, **results[y][g], N=population[y][g].reshape(-1)) for g in sorted(common)]
        for r in rows:r['trials'] = max(r['N'].sum(), 1.1 * r['voters'])
        data[y] = rows
    covered = {r['state'] for r in data['2022']}
    return {k:v for k, v in chosen.items() if k in covered}, data


# ---------------------------------------------------------------- evidence

def cps_terms(path, data, states, year='2022'):
    """CPS 2022 state group turnout, logit-shifted to the state's actual turnout: [(state_idx, mask, k, n)]."""
    with open(path, newline='') as stream:
        rows = [r for r in csv.DictReader(stream) if r['year'] == year and r['reported_voting_pct'] not in ('', 'NA')]
    by_state = defaultdict(dict)
    for r in rows:by_state[r['state_code']][r['group']] = r
    terms = []
    for s, name in enumerate(states):
        cells = by_state.get(name, {}); units = [u for u in data if u['state'] == name]
        if 'All' not in cells or not units:continue
        actual = sum(u['voters'] for u in units) / sum(u['trials'] for u in units)
        shift = logit(actual) - logit(float(cells['All']['reported_voting_pct']) / 100)
        groups = dict(CPS_GROUPS)
        noncollege = [cells[g] for g in CPS_NONCOLLEGE if g in cells]
        if noncollege:
            w = sum(float(c['citizen_weight_units']) for c in noncollege)
            rate = sum(float(c['reported_voting_pct']) * float(c['citizen_weight_units']) for c in noncollege) / w
            cells = dict(cells, _noncollege=dict(reported_voting_pct=rate, sample_n=sum(int(c['sample_n']) for c in noncollege)))
            groups['_noncollege'] = ('education', 'NONCOLLEGE')
        for label, (dim, value) in groups.items():
            if label not in cells:continue
            n = int(cells[label]['sample_n']) / CPS_DESIGN_EFFECT
            rate = float(cells[label]['reported_voting_pct']) / 100
            if n < 15 or not 0 < rate < 1:continue
            terms.append((s, INDEX[dim] == value, float(sigmoid(logit(rate) + shift)) * n, n))
    return terms


def ces_cells(path, chosen, year='2022', item_for=None):
    """item_for(state, row) -> 'D' / 'R' / None; defaults to the 2022 governor/Senate contest chosen per state."""
    if item_for is None:
        def item_for(state, row):
            item, party_field = CES_CONTEST[chosen[state].split('/')[0]]
            answer = row.get(item, '')
            if not answer.isdigit():return None
            party = row.get(party_field.format(answer), '')
            return 'D' if party.startswith('Democrat') else 'R' if party.startswith('Republican') else None
    return _ces_cells(path, set(chosen), year, item_for)


def _ces_cells(path, states, year, item_for):
    fips_to_state = {v:k for k, v in FIPS.items()}; out = defaultdict(lambda:[0.0, 0.0, 0])
    with open(path, encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            state = fips_to_state.get(row['inputstate'].zfill(2))
            if state not in states or row[f'TS_g{year}'] not in set('123456') or row['vvweight_post'] in ('', 'NA'):continue
            side = item_for(state, row)
            if side is None:continue
            race = 'HISPANIC' if row['hispanic'] == '1' or row['race'] == '3' else {'1':'WHITE', '2':'BLACK', '4':'ASIAN'}.get(row['race'], 'OTHER')
            age = int(year) - int(row['birthyr']); age = '18-24' if age < 25 else '25-44' if age < 45 else '45-64' if age < 65 else '65+'
            education = 'COLLEGE' if row['educ'] in ('5', '6') else 'NONCOLLEGE'
            w = float(row['vvweight_post'])
            for dim, value in (('race', race), ('age', age), ('education', education)):
                cell = out[state, dim, value]; cell[1] += w; cell[2] += 1
                if side == 'D':cell[0] += w
    return [dict(state=s, dimension=d, group=g, weighted_d=v[0], weighted_two_party=v[1], respondents=v[2]) for (s, d, g), v in sorted(out.items())]


def ces_terms(cells, states, minimum=20):
    terms = []
    for c in cells:
        if c['state'] in states and c['respondents'] >= minimum and c['weighted_two_party'] > 0:
            n = c['respondents']; terms.append((states.index(c['state']), INDEX[c['dimension']] == c['group'], c['weighted_d'] / c['weighted_two_party'] * n, n))
    return terms


# ---------------------------------------------------------------- model

def design():
    cols = ['intercept'] + [f'race:{r}' for r in RACES[1:]] + [f'age:{a}' for a in AGES[1:]] + [f'education:{e}' for e in EDUCATION[1:]]
    cols += [f'race*age:{r}|{a}' for r in RACES[1:] for a in AGES[1:]] + [f'race*education:{r}|{e}' for r in RACES[1:] for e in EDUCATION[1:]]
    cols += [f'age*education:{a}|{e}' for a in AGES[1:] for e in EDUCATION[1:]]
    def active(c, g):
        if c == 'intercept':return True
        kind, value = c.split(':'); dims = kind.split('*'); values = value.split('|')
        return all(g[DIMENSIONS[d][1]] == v for d, v in zip(dims, values))
    X = np.array([[active(c, g) for c in cols] for g in GROUPS], float)
    interaction = np.array(['*' in c for c in cols])
    return X, interaction, cols


class Model:
    """logit p[u, g] = X beta + state effects by race, age and education + unit effect."""

    def __init__(self, n_states, n_units):
        self.X, self.interaction, self.columns = design()
        self.params = dict(beta=np.zeros(self.X.shape[1]), unit=np.zeros(n_units), shift=np.zeros(n_states),
                           **{f's_{d}':np.zeros((n_states, len(v))) for d, (v, _) in DIMENSIONS.items()})

    def logits(self, p, state_idx, use_unit=True):
        eta = (self.X @ p['beta'])[None, :] + sum(p[f's_{d}'][state_idx][:, INDEX_POS[d]] for d in DIMENSIONS) + p['shift'][state_idx][:, None]
        return eta + (p['unit'][:, None] if use_unit else 0)

    def prior_scale(self, center):
        """Per-parameter prior sd and center (2022 estimates for a panel prior)."""
        if center is None:
            beta_sd = np.where(self.interaction, PRIOR['interaction'], np.inf)
            return {k:np.zeros_like(v) for k, v in self.params.items()}, dict(beta=beta_sd, unit=PRIOR['unit'], shift=np.inf, **{f's_{d}':PRIOR['state'] for d in DIMENSIONS})
        beta_sd = np.where(self.interaction, PRIOR['change_interaction'], np.inf)
        return center, dict(beta=beta_sd, unit=PRIOR['change_unit'], shift=np.inf, **{f's_{d}':PRIOR['change_state'] for d in DIMENSIONS})

    def fit(self, state_idx, weights, successes, trials, dispersion=1.0, steps=4000, lr=0.05, survey=(), use_unit=True, center=None,
            start=None, frozen=(), free_shift=False):
        """free_shift: estimate an unpenalized per-state shift (used only to calibrate a refit with frozen group effects)."""
        frozen = set(frozen) | (set() if free_shift else {'shift'})
        p = {k:v.copy() for k, v in (start or center or self.params).items()}
        if not use_unit:p['unit'] = np.zeros_like(p['unit'])
        mu, sd = self.prior_scale(center)
        m = {k:np.zeros_like(v) for k, v in p.items()}; v2 = {k:np.zeros_like(v) for k, v in p.items()}
        scale = trials.sum() / dispersion; S = p['s_race'].shape[0]
        onehot = np.zeros((S, len(state_idx))); onehot[state_idx, np.arange(len(state_idx))] = 1
        Wt = weights * trials[:, None]; state_group_weight = onehot @ Wt
        if survey:
            t_state = np.array([t[0] for t in survey]); t_mask = np.array([t[1] for t in survey], float)
            t_k = np.array([t[2] for t in survey]); t_n = np.array([t[3] for t in survey])
            t_den = (state_group_weight[t_state] * t_mask).sum(1)
        for step in range(1, steps + 1):
            P = sigmoid(self.logits(p, state_idx, use_unit))
            pi = np.clip((weights * P).sum(1), 1e-9, 1 - 1e-9)
            G = weights * P * (1 - P) * ((successes / pi - (trials - successes) / (1 - pi)) / dispersion)[:, None]
            if survey:
                SG = onehot @ (Wt * P)
                share = np.clip((SG[t_state] * t_mask).sum(1) / t_den, 1e-9, 1 - 1e-9)
                coef = (t_k / share - (t_n - t_k) / (1 - share)) / t_den
                C = np.zeros((S, len(GROUPS))); np.add.at(C, t_state, coef[:, None] * t_mask)
                G += C[state_idx] * Wt * P * (1 - P)
            grads = dict(beta=-(self.X.T @ G.sum(0)), shift=-np.bincount(state_idx, G.sum(1), S),
                         unit=-G.sum(1) if use_unit else np.zeros_like(p['unit']),
                         **{f's_{d}':-np.stack([np.bincount(state_idx, G[:, INDEX_POS[d] == j].sum(1), S) for j in range(len(v))], 1)
                            for d, (v, _) in DIMENSIONS.items()})
            for k in p:
                if k in frozen:continue
                grads[k] = (grads[k] + (p[k] - mu[k]) / np.square(sd[k])) / scale
                m[k] = 0.9 * m[k] + 0.1 * grads[k]; v2[k] = 0.999 * v2[k] + 0.001 * grads[k] ** 2
                p[k] -= lr * (m[k] / (1 - 0.9 ** step)) / (np.sqrt(v2[k] / (1 - 0.999 ** step)) + 1e-12)
        if not use_unit:p['unit'] = np.zeros_like(p['unit'])
        self.params = p
        return p


INDEX_POS = {d:np.array([values.index(g[i]) for g in GROUPS]) for d, (values, i) in DIMENSIONS.items()}


def pearson(successes, trials, pi, k):
    return float(((successes - trials * pi) ** 2 / (trials * pi * (1 - pi))).sum() / max(len(trials) - k, 1))


def fit_year(rows, states, center=None, cps=(), ces=(), steps=4000):
    """Two-stage fit for one year; center = previous-year params for the panel prior."""
    N = np.array([r['N'] for r in rows]); si = np.array([states.index(r['state']) for r in rows])
    trials = np.array([r['trials'] for r in rows]); V = np.array([r['voters'] for r in rows], float)
    D = np.array([r['D'] for r in rows], float); R = np.array([r['R'] for r in rows], float)
    W = N / N.sum(1, keepdims=True)
    turnout = Model(len(states), len(rows))
    base = turnout.fit(si, W, V, trials, steps=steps // 3, use_unit=False, survey=cps, center=center and center['turnout'])
    phi_t = pearson(V, trials, (W * sigmoid(turnout.logits(base, si, False))).sum(1), turnout.X.shape[1])
    tp = turnout.fit(si, W, V, trials, dispersion=phi_t, steps=steps, survey=cps, center=center and center['turnout'])
    T = sigmoid(turnout.logits(tp, si)); E = N * T; Ew = E / E.sum(1, keepdims=True)
    choice = Model(len(states), len(rows))
    base = choice.fit(si, Ew, D, D + R, steps=steps // 3, use_unit=False, survey=ces, center=center and center['choice'])
    phi_c = pearson(D, D + R, (Ew * sigmoid(choice.logits(base, si, False))).sum(1), choice.X.shape[1])
    cp = choice.fit(si, Ew, D, D + R, dispersion=phi_c, steps=steps, survey=ces, center=center and center['choice'])
    return dict(turnout=tp, choice=cp, T=T, S=sigmoid(choice.logits(cp, si)), N=N, state_idx=si, phi=dict(turnout=phi_t, choice=phi_c))


# ---------------------------------------------------------------- decomposition

def decompose(N22, N26, T22, T26, S22, S26):
    """Shapley split of the change in two-party margin among voters into population change, differential turnout and
    vote choice. Inputs are group arrays for one geography (or summed over units by the caller)."""
    def margin(N, T, S):
        E = N * T; return float((E * (2 * S - 1)).sum() / E.sum())
    corners = {}
    for a, b, c in np.ndindex(2, 2, 2):corners[a, b, c] = margin((N22, N26)[a], (T22, T26)[b], (S22, S26)[c])
    def effect(axis):
        total = 0.0
        for other in np.ndindex(2, 2):
            hi, lo = list(other), list(other); hi.insert(axis, 1); lo.insert(axis, 0)
            weight = 1 / 3 if sum(other) in (0, 2) else 1 / 6
            total += weight * (corners[tuple(hi)] - corners[tuple(lo)])
        return 100 * total
    return dict(observed_change_pp=100 * (corners[1, 1, 1] - corners[0, 0, 0]), population_change_pp=effect(0),
                differential_turnout_pp=effect(1), vote_choice_pp=effect(2))


GROUP_KEYS = ('beta', 's_race', 's_age', 's_education')


def stable_bias_year(rows, states, anchored, eco_base, eco_year, steps=4000):
    """Survey-anchored base-year group effects plus the change between purely ecological fits. Group effects stay fixed;
    unit effects and a per-state shift (equal for every group in the state) are refitted to the year's results."""
    N = np.array([r['N'] for r in rows]); si = np.array([states.index(r['state']) for r in rows])
    trials = np.array([r['trials'] for r in rows]); V = np.array([r['voters'] for r in rows], float)
    D = np.array([r['D'] for r in rows], float); R = np.array([r['R'] for r in rows], float); W = N / N.sum(1, keepdims=True)
    out = {}
    for stage in ('turnout', 'choice'):
        start = {k:anchored[stage][k] + eco_year[stage][k] - eco_base[stage][k] for k in anchored[stage]}
        model = Model(len(states), len(rows))
        if stage == 'turnout':
            weights, success, trial, phi = W, V, trials, eco_year['phi']['turnout']
        else:
            E = N * out['T']; weights, success, trial, phi = E / E.sum(1, keepdims=True), D, D + R, eco_year['phi']['choice']
        params = model.fit(si, weights, success, trial, dispersion=phi, steps=steps, start=start, frozen=GROUP_KEYS, free_shift=True)
        out[stage] = params; out['T' if stage == 'turnout' else 'S'] = sigmoid(model.logits(params, si))
    return dict(turnout=out['turnout'], choice=out['choice'], T=out['T'], S=out['S'], N=N, state_idx=si, phi=eco_year['phi'])


def anchored_year(rows, states, cps=(), ces=(), steps=4000):
    """Survey-anchored fit, then calibrated to the year's official results: group effects fixed, unit effects and a
    per-state shift refitted (the same calibration the 2026 stable-bias estimate receives)."""
    fit = fit_year(rows, states, cps=cps, ces=ces, steps=steps)
    return stable_bias_year(rows, states, fit, fit, fit, steps=steps)


# ---------------------------------------------------------------- pipeline

PARTY_REGISTRATION_STATES = ('AK', 'AZ', 'CA', 'CO', 'CT', 'DE', 'DC', 'FL', 'IA', 'ID', 'KS', 'KY', 'LA', 'ME', 'MD', 'MA', 'NE', 'NV', 'NH', 'NJ',
                             'NM', 'NY', 'NC', 'OK', 'OR', 'PA', 'RI', 'SD', 'UT', 'WV', 'WY')
CES_FILES = {'2022':'ces2022-validated-contest-cells.csv', '2024':'ces2024-validated-president-cells.csv'}
CPS_FILE = 'cps-state-demographic-participation.csv'
DRAWS, FOLDS, FIRST_SEED = 40, 5, 1000
PARTS = ('observed_change_pp', 'population_change_pp', 'differential_turnout_pp', 'vote_choice_pp')
SHARE_MIN_SWING = 5.0  # composition shares are not reported for smaller swings (unstable ratios)


def r6(x):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), 6)


def write_csv(path, rows):
    stream = io.StringIO(newline=''); writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader(); writer.writerows(rows); Path(path).write_bytes(stream.getvalue().encode())


def read_cells(path):
    with open(path, newline='') as stream:
        return [dict(r, weighted_d=float(r['weighted_d']), weighted_two_party=float(r['weighted_two_party']), respondents=int(r['respondents']))
                for r in csv.DictReader(stream)]


def extract_ces(inputs, ces2022, ces2024):
    """Reduce public CES files to weighted state x group cells (no respondent rows are kept)."""
    chosen, _ = assemble(inputs)
    cells22 = ces_cells(ces2022, chosen)
    cells24 = ces_cells(ces2024, {s:'P' for s in FIPS}, year='2024', item_for=lambda s, row:{'1':'D', '2':'R'}.get(row['CC24_410']))
    for year, cells in (('2022', cells22), ('2024', cells24)):
        write_csv(Path(inputs) / CES_FILES[year], [dict(c, weighted_d=r6(c['weighted_d']), weighted_two_party=r6(c['weighted_two_party'])) for c in cells])
    from scripts import switching_national_party as party
    def item(state, row):
        field, party_field = CES_CONTEST[chosen[state].split('/')[0]]; answer = row.get(field, '')
        if not answer.isdigit():return None
        name = row.get(party_field.format(answer), '')
        return 'D' if name.startswith('Democrat') else 'R' if name.startswith('Republican') else None
    party.extract_ces_party(ces2022, inputs, chosen, dict(fips=FIPS, item=item), {FIPS[s] for s in PARTY_REGISTRATION_STATES})
    return len(cells22), len(cells24)


def group_value(f, mask, what):
    E = f['N'] * f['T']
    return float(E[mask].sum() / f['N'][mask].sum()) if what == 'turnout' else float((E * f['S'])[mask].sum() / E[mask].sum())


def cell_mask(f, states, state, dim, group):
    return (f['state_idx'] == states.index(state))[:, None] & (INDEX[dim] == group)[None, :]


def nc_official(path):
    out = defaultdict(lambda:defaultdict(float))
    with zipfile.ZipFile(path) as archive, archive.open(archive.namelist()[0]) as stream:
        for row in csv.DictReader(io.TextIOWrapper(stream, 'utf-8', errors='replace'), delimiter='\t'):
            race = 'HISPANIC' if row['ethnic_code'] == 'HL' else {'W':'WHITE', 'B':'BLACK', 'A':'ASIAN', 'U':None}.get(row['race_code'], 'OTHER')
            if race:out[row['county_desc'].upper()][race] += int(row['total_voters'])
    names = sorted(out)
    return {'0500000US37' + f'{2 * i + 1:03d}':dict(out[n]) for i, n in enumerate(names)}


def la_official(path):
    if str(path).endswith('.xls'):
        import xlrd
        sheet = xlrd.open_workbook(str(path), logfile=io.StringIO()).sheet_by_index(0); rows = [sheet.row_values(i) for i in range(sheet.nrows)]
    else:
        import openpyxl
        rows = [list(r) for r in openpyxl.load_workbook(path, read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True)]
    out, parish = {}, None
    for row in rows:
        if len(row) < 7:continue
        label = str(row[1] or '').strip()
        if label.startswith('PAR '):parish = int(label[4:])
        elif label == '# VOTING' and parish:
            white, black, other = (float(row[i] or 0) for i in (4, 5, 6))
            out['0500000US22' + f'{2 * parish - 1:03d}'] = dict(WHITE=white, BLACK=black, OTHER=other); parish = None
    return out


def official_validation(inputs, data, fits):
    """Modeled race composition of voters vs official counts (never used in fitting)."""
    official = dict(NC={y:nc_official(Path(inputs) / 'official' / f'nc-history_stats_{d}.zip') for y, d in (('2022', '20221108'), ('2026', '20261103'))},
                    LA={'2022':la_official(Path(inputs) / 'official' / 'la-2022_1108_sta.xls'), '2026':la_official(Path(inputs) / 'official' / 'la-2026_1103_sta.xlsx')})
    groups = dict(NC=dict(WHITE=('WHITE',), BLACK=('BLACK',), HISPANIC=('HISPANIC',)), LA=dict(WHITE=('WHITE', 'HISPANIC'), BLACK=('BLACK',)))
    out = {}
    for state, years in official.items():
        index = {y:{r['geo']:i for i, r in enumerate(data[y])} for y in YEARS}
        for label, modeled_races in groups[state].items():
            res, share = {}, {}
            for y in YEARS:
                f = fits[y]; E = f['N'] * f['T']; pairs = []
                for geo, counts in years[y].items():
                    if geo not in index[y]:continue
                    i = index[y][geo]; m = np.isin(np.array([g[0] for g in GROUPS]), modeled_races)
                    pairs.append((counts.get(label, 0) / sum(counts.values()), E[i, m].sum() / E[i].sum(), data[y][i]['voters'], geo))
                share[y] = {p[3]:p for p in pairs}
                o, mo, w = (np.array([p[k] for p in pairs], float) for k in range(3))
                res[y] = dict(units=len(pairs), weighted_mae_pp=r6(100 * np.average(np.abs(mo - o), weights=w)), bias_pp=r6(100 * np.average(mo - o, weights=w)),
                              correlation=r6(np.corrcoef(o, mo)[0, 1]), statewide_official_pct=r6(100 * np.average(o, weights=w)), statewide_model_pct=r6(100 * np.average(mo, weights=w)))
            common = sorted(set(share['2022']) & set(share['2026']))
            o = np.array([share['2026'][g][0] - share['2022'][g][0] for g in common]); mo = np.array([share['2026'][g][1] - share['2022'][g][1] for g in common])
            w = np.array([share['2026'][g][2] for g in common])
            res['change'] = dict(units=len(common), weighted_mae_pp=r6(100 * np.average(np.abs(mo - o), weights=w)), bias_pp=r6(100 * np.average(mo - o, weights=w)),
                                 correlation=r6(np.corrcoef(o, mo)[0, 1]),
                                 statewide_official_change_pp=r6(res['2026']['statewide_official_pct'] - res['2022']['statewide_official_pct']),
                                 statewide_model_change_pp=r6(res['2026']['statewide_model_pct'] - res['2022']['statewide_model_pct']))
            out[f'{state}|{label}'] = res
    ages = {}
    for y, d in (('2022', '20221108'), ('2026', '20261103')):
        counts = defaultdict(int)
        with zipfile.ZipFile(Path(inputs) / 'official' / f'nc-history_stats_{d}.zip') as archive, archive.open(archive.namelist()[0]) as stream:
            for row in csv.DictReader(io.TextIOWrapper(stream, 'utf-8', errors='replace'), delimiter='\t'):counts[row['age']] += int(row['total_voters'])
        total = sum(counts.values()); f = fits[y]; E = f['N'] * f['T']; m = f['state_idx'] == sorted({r['state'] for r in data['2022']}).index('NC')
        ages[y] = dict(official_pct={k:r6(100 * v / total) for k, v in sorted(counts.items())},
                       model_pct={a:r6(100 * E[m][:, INDEX['age'] == a].sum() / E[m].sum()) for a in AGES})
    out['NC|age'] = dict(note='Official NC age bands (18-25, 26-40, 41-65, 66+) differ from the model bands (18-24, 25-44, 45-64, 65+)', **ages)
    out['notes'] = ('Shares of voters. NC excludes voters with undesignated race; NC Hispanic is ethnicity HL. LA records race only, so LA WHITE is '
                    'compared with modeled WHITE + HISPANIC. Official counts are credited voters, not the contest totals used as model voters.')
    return out


def predict_rows(params, rows, states):
    model = Model(len(states), len(rows)); si = np.array([states.index(r['state']) for r in rows])
    return sigmoid(model.logits(params, si, False))


def county_holdout(data, states, cps, ces, steps=3000):
    fold = np.array([zlib.crc32(r['geo'].encode()) % FOLDS for r in data['2022']])
    err = {y:defaultdict(list) for y in YEARS}
    for k in range(FOLDS):
        train = {y:[r for r, f in zip(data[y], fold) if f != k] for y in YEARS}; test = {y:[r for r, f in zip(data[y], fold) if f == k] for y in YEARS}
        a22 = anchored_year(train['2022'], states, cps=cps, ces=ces, steps=steps)
        e22 = fit_year(train['2022'], states, steps=steps); e26 = fit_year(train['2026'], states, steps=steps)
        b26 = stable_bias_year(train['2026'], states, a22, e22, e26, steps=steps)
        for y, f in (('2022', a22), ('2026', b26)):
            rows = test[y]; N = np.array([r['N'] for r in rows]); E = N * predict_rows(f['turnout'], rows, states)
            share = (E * predict_rows(f['choice'], rows, states)).sum(1) / E.sum(1); turnout = E.sum(1) / N.sum(1)
            for i, r in enumerate(rows):
                tr = [q for q in train[y] if q['state'] == r['state']]
                if not tr:continue
                err[y]['model_turnout'].append(abs(turnout[i] - r['voters'] / r['trials']))
                err[y]['base_turnout'].append(abs(sum(q['voters'] for q in tr) / sum(q['trials'] for q in tr) - r['voters'] / r['trials']))
                err[y]['model_share'].append(abs(share[i] - r['D'] / (r['D'] + r['R'])))
                err[y]['base_share'].append(abs(sum(q['D'] for q in tr) / sum(q['D'] + q['R'] for q in tr) - r['D'] / (r['D'] + r['R'])))
                err[y]['w_turnout'].append(r['trials']); err[y]['w_share'].append(r['D'] + r['R'])
    out = {}
    for y in YEARS:
        e = {k:np.array(v) for k, v in err[y].items()}
        out[y] = dict(units=len(e['w_share']), turnout_mae_pp=dict(model=r6(100 * np.average(e['model_turnout'], weights=e['w_turnout'])),
                                                                   state_average=r6(100 * np.average(e['base_turnout'], weights=e['w_turnout']))),
                      two_party_share_mae_pp=dict(model=r6(100 * np.average(e['model_share'], weights=e['w_share'])),
                                                  state_average=r6(100 * np.average(e['base_share'], weights=e['w_share']))))
    return out


def survey_scores(fits, states, cells, minimum=50):
    """Model minus survey for state x group two-party shares; fits = {name: fit}."""
    out = {}
    for name, f in fits.items():
        rows = []
        for c in cells:
            if c['respondents'] < minimum or c['state'] not in states:continue
            truth = c['weighted_d'] / c['weighted_two_party']; se = np.sqrt(truth * (1 - truth) / c['respondents'])
            mask = cell_mask(f, states, c['state'], c['dimension'], c['group'])
            if not mask.any():continue
            rows.append((c['dimension'], group_value(f, mask, 'choice') - truth, se))
        out[name] = {dim:dict(cells=len(sel), mae_pp=r6(100 * np.mean([abs(d) for _, d, _ in sel])), bias_pp=r6(100 * np.mean([d for _, d, _ in sel])),
                              share_within_2se=r6(np.mean([abs(d) <= 2 * se for _, d, se in sel])), sampling_only_mae_pp=r6(100 * np.sqrt(2 / np.pi) * np.mean([se for _, _, se in sel])))
                     for dim in ('race', 'age', 'education', 'all') for sel in [[r for r in rows if dim == 'all' or r[0] == dim]]}
    return out


def rows_2024(inputs, data, states, pop_mode=None):
    population = population_(inputs, '2024', '2026', pop_mode)
    for g, fips in MERGED.items():population[g] = sum(population['0500000US' + f] for f in fips if '0500000US' + f in population)
    pres = {}
    with zipfile.ZipFile(Path(inputs) / 'npr-2024.zip') as archive:
        for name in archive.namelist():
            if not (name.startswith('counties/') and name.endswith('-0.json')):continue
            for row in json.loads(archive.read(name))['results']:
                st = row['state']; fips = str(row['fips'])[:5]
                if st not in states or st in STATEWIDE_UNIT:continue
                merged = [g for g, fs in MERGED.items() if fips in fs]
                geo = merged[0] if merged else '0500000US' + fips
                d, r, t = party_votes(row['candidates']); u = pres.setdefault(geo, dict(state=st, D=0, R=0, voters=0))
                u['D'] += d; u['R'] += r; u['voters'] += t
        for row in json.loads(archive.read('president.json'))['results']:
            if row['state'] in STATEWIDE_UNIT and row['state'] in states and 'seat' not in row:
                d, r, t = party_votes(row['candidates']); pres['0400000US' + FIPS[row['state']]] = dict(state=row['state'], D=d, R=r, voters=t)
    keep = [i for i, r in enumerate(data['2022']) if r['geo'] in pres and pres[r['geo']]['D'] + pres[r['geo']]['R'] > 0]
    rows24 = [dict(geo=data['2022'][i]['geo'], **pres[data['2022'][i]['geo']], N=population[data['2022'][i]['geo']].reshape(-1),
                   trials=max(population[data['2022'][i]['geo']].sum(), 1.1 * pres[data['2022'][i]['geo']]['voters'])) for i in keep]
    return keep, rows24


def subset_fit(f, keep):
    return dict(f, N=f['N'][keep], T=f['T'][keep], S=f['S'][keep], state_idx=f['state_idx'][keep],
                turnout=dict(f['turnout'], unit=f['turnout']['unit'][keep]), choice=dict(f['choice'], unit=f['choice']['unit'][keep]))


def exit_test_2024(inputs, data, states, a22, e22, polls, bias22, steps=4000):
    """Does adding 2024 exit polls (bias-corrected with 2022) to the stable-bias estimate improve it? Scored on CES/CPS 2024."""
    from scripts import switching_national_exit as exitpolls
    keep, rows24 = rows_2024(inputs, data, states); a22k, e22k = subset_fit(a22, keep), subset_fit(e22, keep)
    e24 = fit_year(rows24, states, steps=steps); b24 = stable_bias_year(rows24, states, a22k, e22k, e24, steps=steps)
    by_state = {s:[r for r in rows24 if r['state'] == s] for s in states}
    N = {s:np.array([r['N'] for r in by_state[s]]) for s in states if by_state[s]}
    turnout, choice = exitpolls.evidence(polls, '2024', {s:'president' for s in states}, by_state, N, states, INDEX, bias22)
    x24 = exitpolls.exit_update(rows24, states, b24, turnout, choice, steps=steps)
    polled = sorted({states[t[0]] for t in choice}); cells24 = read_cells(Path(inputs) / CES_FILES['2024'])
    cps = {(t[0], tuple(t[1])):(t[2] / t[3], t[3]) for t in cps_terms(Path(inputs) / CPS_FILE, rows24, states, year='2024')}
    out = dict(polled_states=polled)
    for label, sel in (('polled_states', set(polled)), ('other_states', set(states) - set(polled))):
        scores = survey_scores(dict(stable_bias=b24, exit_updated=x24), states, [c for c in cells24 if c['state'] in sel])
        result = {}
        for name, fit in (('stable_bias', b24), ('exit_updated', x24)):
            errors = [group_value(fit, (fit['state_idx'] == s)[:, None] & np.array(mask)[None, :], 'turnout') - truth
                      for (s, mask), (truth, n) in cps.items() if n >= 50 and states[s] in sel]
            result[name] = dict(choice_mae_pp=scores[name]['all']['mae_pp'], education_choice_mae_pp=scores[name]['education']['mae_pp'],
                                turnout_mae_pp=r6(100 * np.mean(np.abs(errors))))
        out[label] = result
    return out


def pseudo_2024(inputs, data, states, a22, e22, cells22, cells24, steps=4000, pop_mode=None):
    """Estimate 2024 groups without 2024 surveys by three methods; score against CES 2024 and CPS 2024."""
    population = population_(inputs, '2024', '2026', pop_mode)
    for g, fips in MERGED.items():population[g] = sum(population['0500000US' + f] for f in fips if '0500000US' + f in population)
    pres = {}
    with zipfile.ZipFile(Path(inputs) / 'npr-2024.zip') as archive:
        for name in archive.namelist():
            if not (name.startswith('counties/') and name.endswith('-0.json')):continue
            for row in json.loads(archive.read(name))['results']:
                st = row['state']; fips = str(row['fips'])[:5]
                if st not in states or st in STATEWIDE_UNIT:continue
                merged = [g for g, fs in MERGED.items() if fips in fs]
                geo = merged[0] if merged else '0500000US' + fips
                d, r, t = party_votes(row['candidates']); u = pres.setdefault(geo, dict(state=st, D=0, R=0, voters=0))
                u['D'] += d; u['R'] += r; u['voters'] += t
        for row in json.loads(archive.read('president.json'))['results']:
            if row['state'] in STATEWIDE_UNIT and row['state'] in states and 'seat' not in row:
                d, r, t = party_votes(row['candidates']); pres['0400000US' + FIPS[row['state']]] = dict(state=row['state'], D=d, R=r, voters=t)
    keep = [i for i, r in enumerate(data['2022']) if r['geo'] in pres and pres[r['geo']]['D'] + pres[r['geo']]['R'] > 0]
    base = [data['2022'][i] for i in keep]
    rows24 = [dict(geo=r['geo'], **pres[r['geo']], N=population[r['geo']].reshape(-1), trials=max(population[r['geo']].sum(), 1.1 * pres[r['geo']]['voters'])) for r in base]
    sub = lambda f:dict(f, N=f['N'][keep], T=f['T'][keep], S=f['S'][keep], state_idx=f['state_idx'][keep],
                        turnout=dict(f['turnout'], unit=f['turnout']['unit'][keep]), choice=dict(f['choice'], unit=f['choice']['unit'][keep]))
    a22k, e22k = sub(a22), sub(e22)
    e24 = fit_year(rows24, states, steps=steps)
    methods = dict(stable_bias=stable_bias_year(rows24, states, a22k, e22k, e24, steps=steps),
                   panel_prior=fit_year(rows24, states, center=dict(turnout=a22k['turnout'], choice=a22k['choice']), steps=steps), ecological_only=e24)
    old = {(c['state'], c['dimension'], c['group']):c for c in cells22}
    result = dict(units=len(rows24), choice_vs_ces2024=survey_scores(methods, states, cells24), choice_change_vs_ces=dict(), turnout_vs_cps2024=dict())
    for name, f in methods.items():
        diffs = defaultdict(list)
        for c in cells24:
            o = old.get((c['state'], c['dimension'], c['group']))
            if c['respondents'] < 50 or not o or o['respondents'] < 50:continue
            m = cell_mask(f, states, c['state'], c['dimension'], c['group'])
            if not m.any():continue
            change = group_value(f, m, 'choice') - group_value(a22k, m, 'choice')
            diffs[c['dimension']].append(change - (c['weighted_d'] / c['weighted_two_party'] - o['weighted_d'] / o['weighted_two_party']))
        diffs['all'] = sum(diffs.values(), [])
        result['choice_change_vs_ces'][name] = {k:dict(cells=len(v), mae_pp=r6(100 * np.mean(np.abs(v)))) for k, v in diffs.items()}
    cps = {y:{(t[0], tuple(t[1])):(t[2] / t[3], t[3]) for t in cps_terms(Path(inputs) / CPS_FILE, rows, states, year=y)} for y, rows in (('2022', base), ('2024', rows24))}
    for name, f in methods.items():
        level, change = [], []
        for (s, mask), (truth, n) in cps['2024'].items():
            if n < 50:continue
            m = (f['state_idx'] == s)[:, None] & np.array(mask)[None, :]
            value = group_value(f, m, 'turnout'); level.append(value - truth)
            if (s, mask) in cps['2022'] and cps['2022'][s, mask][1] >= 50:
                change.append(value - group_value(a22k, m, 'turnout') - (truth - cps['2022'][s, mask][0]))
        result['turnout_vs_cps2024'][name] = dict(cells=len(level), level_mae_pp=r6(100 * np.mean(np.abs(level))), change_mae_pp=r6(100 * np.mean(np.abs(change))))
    return result


_BOOT = {}


def _bootstrap_draw(seed):
    rng = np.random.default_rng(seed); data, states = _BOOT['data'], _BOOT['states']
    picks = []
    for s in states:
        idx = [i for i, r in enumerate(data['2022']) if r['state'] == s]
        picks += list(rng.choice(idx, len(idx)))
    rows = {y:[dict(data[y][i], geo=f'{data[y][i]["geo"]}#{j}') for j, i in enumerate(picks)] for y in YEARS}
    cps = [(s, m, rng.binomial(int(round(n)), k / n) * n / int(round(n)), n) for s, m, k, n in _BOOT['cps']]
    ces = [(s, m, float(rng.binomial(int(n), k / n)), n) for s, m, k, n in _BOOT['ces']]
    a22 = anchored_year(rows['2022'], states, cps=cps, ces=ces)
    e22 = fit_year(rows['2022'], states); e26 = fit_year(rows['2026'], states)
    b26 = stable_bias_year(rows['2026'], states, a22, e22, e26)
    result = summarize(a22, b26, states)
    if _BOOT.get('party'):
        from scripts import switching_national_party as party
        ctx = _BOOT['party']; cells = [dict(c, weighted_d=rng.binomial(c['respondents'], c['weighted_d'] / c['weighted_two_party']) / max(c['respondents'], 1) * c['weighted_two_party'])
                                      if c['weighted_two_party'] else c for c in ctx['cells']]
        result['party'] = party.combined({'2022':a22, '2026':b26, 'states':states}, rows, ctx['counts'], ctx['priors'], cells, GROUPS, RACES)
    return seed, result


def summarize(a22, b26, states):
    out = dict(national=decompose(a22['N'], b26['N'], a22['T'], b26['T'], a22['S'], b26['S']), states={}, groups={})
    for s, name in enumerate(states):
        m = a22['state_idx'] == s
        out['states'][name] = decompose(a22['N'][m], b26['N'][m], a22['T'][m], b26['T'][m], a22['S'][m], b26['S'][m])
    for year, f in (('2022', a22), ('2026', b26)):
        E = f['N'] * f['T']
        for d, (values, _) in DIMENSIONS.items():
            for v in values:
                g = INDEX[d] == v
                out['groups'][f'{year}|{d}|{v}'] = dict(turnout=float(E[:, g].sum() / f['N'][:, g].sum()), dem_share=float((E * f['S'])[:, g].sum() / E[:, g].sum()),
                                                         electorate_share=float(E[:, g].sum() / E.sum()))
    return out


def bootstrap(data, states, cps, ces, draws, workers, party_context=None):
    import multiprocessing as mp
    _BOOT.update(data=data, states=states, cps=cps, ces=ces, party=party_context)
    seeds = list(range(FIRST_SEED, FIRST_SEED + draws))
    if workers <= 1:return [_bootstrap_draw(s)[1] for s in seeds]
    with mp.get_context('fork').Pool(workers) as pool:results = dict(pool.map(_bootstrap_draw, seeds))
    return [results[s] for s in seeds]


def tables(chosen, data, states, a22, b26, panel26, draws):
    contest = {'G':'governor', 'S':'US Senate', 'H':'US House', 'S/H':'2022 US Senate vs 2026 US House', 'H/S':'2022 US House vs 2026 US Senate'}
    interval = lambda v:[r6(np.percentile(v, 5)), r6(np.percentile(v, 95))]
    scope_rows = []
    for scope in ['ALL', 'SAME_OFFICE'] + states:
        if scope == 'ALL':m = np.ones(len(data['2022']), bool)
        elif scope == 'SAME_OFFICE':m = np.isin(a22['state_idx'], [states.index(s) for s in states if '/' not in chosen[s]])
        else:m = a22['state_idx'] == states.index(scope)
        point = decompose(a22['N'][m], b26['N'][m], a22['T'][m], b26['T'][m], a22['S'][m], b26['S'][m])
        panel = decompose(a22['N'][m], panel26['N'][m], a22['T'][m], panel26['T'][m], a22['S'][m], panel26['S'][m])
        boot = [b['national'] if scope == 'ALL' else b['states'][scope] for b in draws] if scope != 'SAME_OFFICE' else []
        rows = [[r for r, k in zip(data[y], m) if k] for y in YEARS]
        actual = 100 * (sum(r['D'] - r['R'] for r in rows[1]) / sum(r['D'] + r['R'] for r in rows[1]) - sum(r['D'] - r['R'] for r in rows[0]) / sum(r['D'] + r['R'] for r in rows[0]))
        same = sum('/' not in chosen[s] for s in states)
        row = dict(scope={'ALL':'All 50 states and DC', 'SAME_OFFICE':f'{same} same-office jurisdictions'}.get(scope, scope),
                   contest='mixed' if scope in ('ALL', 'SAME_OFFICE') else contest[chosen[scope]], units=int(m.sum()),
                   voters_2022=int(sum(r['voters'] for r in rows[0])), voters_2026=int(sum(r['voters'] for r in rows[1])), actual_two_party_margin_change_pp=r6(actual))
        for k in PARTS:
            name = 'modeled_change_pp' if k == 'observed_change_pp' else k
            row[name] = r6(point[k]); lo, hi = interval([b[k] for b in boot]) if boot else (None, None)
            row[name.replace('_pp', '_5pct')], row[name.replace('_pp', '_95pct')] = lo, hi
        big = abs(point['observed_change_pp']) >= SHARE_MIN_SWING
        row['composition_share_of_modeled_change_pct'] = r6(100 * (point['population_change_pp'] + point['differential_turnout_pp']) / point['observed_change_pp']) if big else None
        shares = [100 * (b['population_change_pp'] + b['differential_turnout_pp']) / b['observed_change_pp'] for b in boot if abs(b['observed_change_pp']) >= SHARE_MIN_SWING]
        row['composition_share_5pct'], row['composition_share_95pct'] = interval(shares) if big and shares else (None, None)
        row['panel_prior_differential_turnout_pp'] = r6(panel['differential_turnout_pp']); row['panel_prior_vote_choice_pp'] = r6(panel['vote_choice_pp'])
        scope_rows.append(row)
    group_rows = []
    for scope in ['ALL'] + states:
        m = np.ones(len(data['2022']), bool) if scope == 'ALL' else a22['state_idx'] == states.index(scope)
        for year, f in (('2022', a22), ('2026', b26)):
            E = f['N'][m] * f['T'][m]
            for d, (values, _) in DIMENSIONS.items():
                for v in values:
                    g = INDEX[d] == v
                    row = dict(scope='All 50 states and DC' if scope == 'ALL' else scope, year=year, dimension=d, group=v,
                               citizen_adults=int(round(f['N'][m][:, g].sum())), estimated_voters=int(round(E[:, g].sum())),
                               turnout_pct=r6(100 * E[:, g].sum() / f['N'][m][:, g].sum()), electorate_share_pct=r6(100 * E[:, g].sum() / E.sum()),
                               dem_two_party_pct=r6(100 * (E * f['S'][m])[:, g].sum() / E[:, g].sum()))
                    for metric, name in (('turnout', 'turnout_pct'), ('electorate_share', 'electorate_share_pct'), ('dem_share', 'dem_two_party_pct')):
                        lo, hi = interval([100 * b['groups'][f'{year}|{d}|{v}'][metric] for b in draws]) if scope == 'ALL' else (None, None)
                        row[name + '_5pct'], row[name + '_95pct'] = lo, hi
                    group_rows.append(row)
    county_rows = []
    for i, (u22, u26) in enumerate(zip(data['2022'], data['2026'])):
        part = decompose(a22['N'][i], b26['N'][i], a22['T'][i], b26['T'][i], a22['S'][i], b26['S'][i])
        margin = lambda u:(u['D'] - u['R']) / (u['D'] + u['R'])
        county_rows.append(dict(geo_id=u22['geo'], state=u22['state'], contest=contest[chosen[u22['state']]], voters_2022=int(u22['voters']), voters_2026=int(u26['voters']),
                                citizen_adults_2022=int(round(a22['N'][i].sum())), citizen_adults_2026=int(round(b26['N'][i].sum())),
                                actual_margin_2022_pp=r6(100 * margin(u22)), actual_margin_2026_pp=r6(100 * margin(u26)), actual_change_pp=r6(100 * (margin(u26) - margin(u22))),
                                modeled_change_pp=r6(part['observed_change_pp']), population_change_pp=r6(part['population_change_pp']),
                                differential_turnout_pp=r6(part['differential_turnout_pp']), vote_choice_pp=r6(part['vote_choice_pp'])))
    return scope_rows, group_rows, county_rows




def selection_metrics(official, holdout, pseudo):
    race = float(np.mean([abs(official[k]['change']['statewide_model_change_pp'] - official[k]['change']['statewide_official_change_pp'])
                          for k in ('NC|WHITE', 'NC|BLACK', 'NC|HISPANIC', 'LA|WHITE', 'LA|BLACK')]))
    age = official['NC|age']
    old = abs((age['2026']['model_pct']['65+'] - age['2022']['model_pct']['65+']) - (age['2026']['official_pct']['Age Over 66'] - age['2022']['official_pct']['Age Over 66']))
    return dict(race_composition_change_error_pp=r6(race), age_65_change_error_pp=r6(old), county_holdout_turnout_mae_pp=holdout['2026']['turnout_mae_pp']['model'],
                test_2024_turnout_change_mae_pp=pseudo['turnout_vs_cps2024']['stable_bias']['change_mae_pp'])


def population_variant(inputs, mode):
    """Refit and validate under another population treatment (no bootstrap)."""
    chosen, data = assemble(inputs, pop_mode=mode); states = sorted({r['state'] for r in data['2022']})
    cps = cps_terms(Path(inputs) / CPS_FILE, data['2022'], states)
    cells22, cells24 = read_cells(Path(inputs) / CES_FILES['2022']), read_cells(Path(inputs) / CES_FILES['2024']); ces = ces_terms(cells22, states)
    a22 = anchored_year(data['2022'], states, cps=cps, ces=ces); e22 = fit_year(data['2022'], states); e26 = fit_year(data['2026'], states)
    b26 = stable_bias_year(data['2026'], states, a22, e22, e26)
    metrics = selection_metrics(official_validation(inputs, data, {'2022':a22, '2026':b26}), county_holdout(data, states, cps, ces),
                                pseudo_2024(inputs, data, states, a22, e22, cells22, cells24, pop_mode=mode))
    return dict(metrics=metrics, decomposition={k:r6(v) for k, v in decompose(a22['N'], b26['N'], a22['T'], b26['T'], a22['S'], b26['S']).items()})


def population_selection(results):
    """Pre-set rule: lowest mean of each metric divided by the best variant's value."""
    keys = list(next(iter(results.values()))['metrics']); best = {k:min(r['metrics'][k] for r in results.values()) for k in keys}
    for r in results.values():r['score'] = r6(np.mean([r['metrics'][k] / best[k] for k in keys]))
    return min(results, key=lambda m:results[m]['score'])


def party_tables(point, draws, scope_rows, chosen):
    interval = lambda v:[r6(np.percentile(v, 5)), r6(np.percentile(v, 95))] if v else [None, None]
    base = {r['scope']:r for r in scope_rows}; rows = []
    keys = ('observed_change_pp', 'population_registration_pp', 'differential_turnout_pp', 'vote_choice_pp')
    for scope in ['ALL'] + sorted(point['states']):
        value = point['national'] if scope == 'ALL' else point['states'][scope]
        boot = [d['party']['national'] if scope == 'ALL' else d['party']['states'].get(scope) for d in draws if d.get('party')]
        boot = [b for b in boot if b]
        row = dict(scope='All 50 states and DC, party-adjusted' if scope == 'ALL' else scope,
                   units_with_party=sum(c['units'] for c in point['coverage'].values()) if scope == 'ALL' else point['coverage'][scope]['units'],
                   voters_by_party='official county counts')
        for k in keys:
            name = 'modeled_change_pp' if k == 'observed_change_pp' else k
            row[name] = r6(value[k]); row[name.replace('_pp', '_5pct')], row[name.replace('_pp', '_95pct')] = interval([b[k] for b in boot])
        share = lambda d:100 * (d['population_registration_pp'] + d['differential_turnout_pp']) / d['observed_change_pp']
        comp = lambda d:d['population_registration_pp'] + d['differential_turnout_pp']
        row['composition_pp'] = r6(comp(value)); row['composition_5pct'], row['composition_95pct'] = interval([comp(b) for b in boot])
        big = abs(value['observed_change_pp']) >= SHARE_MIN_SWING
        row['composition_share_pct'] = r6(share(value)) if big else None
        row['composition_share_5pct'], row['composition_share_95pct'] = interval([share(b) for b in boot if abs(b['observed_change_pp']) >= SHARE_MIN_SWING]) if big else (None, None)
        reference = base['All 50 states and DC' if scope == 'ALL' else scope]
        row['without_party_composition_share_pct'] = reference['composition_share_of_modeled_change_pct']
        rows.append(row)
    composition = [dict(state=state, year=year, party=p, voter_share_pct=r6(v['voter_share_pct']), turnout_pct=r6(v['turnout_pct']),
                        dem_two_party_pct=r6(v['dem_two_party_pct']))
                   for state, years in sorted(point['parties'].items()) for year, parties in years.items() for p, v in parties.items()]
    return rows, composition


def build(inputs, output, workers=8, draws=DRAWS, validate=True):
    inputs = Path(inputs)
    for name, expected in json.loads((inputs / 'input-pins.json').read_text()).items():
        body = (inputs / name).read_bytes()
        if dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest()) != expected:raise ValueError('Changed pinned input: ' + name)
    chosen, data = assemble(inputs); states = sorted({r['state'] for r in data['2022']})
    cps = cps_terms(inputs / CPS_FILE, data['2022'], states)
    cells22, cells24 = read_cells(inputs / CES_FILES['2022']), read_cells(inputs / CES_FILES['2024'])
    ces = ces_terms(cells22, states)
    a22 = anchored_year(data['2022'], states, cps=cps, ces=ces)
    panel26 = fit_year(data['2026'], states, center=dict(turnout=a22['turnout'], choice=a22['choice']))
    e22 = fit_year(data['2022'], states); e26 = fit_year(data['2026'], states)
    b26 = stable_bias_year(data['2026'], states, a22, e22, e26)
    from scripts import switching_national_party as party
    party_ctx, party_point = None, None
    if (inputs / party.PRIOR_FILE).exists():
        party_ctx = dict(counts=party.party_counts(inputs), priors=party.read_priors(inputs / party.PRIOR_FILE, GROUPS), cells=party.read_cells(inputs / party.CELL_FILE))
        turnout_cells = party.read_turnout_cells(inputs / party.TURNOUT_FILE)
        party_point = party.combined({'2022':a22, '2026':b26, 'states':states}, data, party_ctx['counts'], party_ctx['priors'], party_ctx['cells'], GROUPS, RACES)
    draws_out = bootstrap(data, states, cps, ces, draws, workers, party_context=party_ctx)
    scope_rows, group_rows, county_rows = tables(chosen, data, states, a22, b26, panel26, draws_out)
    output = Path(output); output.mkdir(parents=True, exist_ok=True)
    write_csv(output / 'swing-decomposition-by-state.csv', scope_rows)
    write_csv(output / 'group-turnout-and-vote.csv', group_rows)
    write_csv(output / 'county-swing-decomposition.csv', county_rows)
    party_rows = []
    if party_point:
        party_rows, composition_rows = party_tables(party_point, draws_out, scope_rows, chosen)
        write_csv(output / 'party-adjusted-decomposition.csv', party_rows); write_csv(output / 'party-composition.csv', composition_rows)
    validation = {}
    if validate:
        output.mkdir(parents=True, exist_ok=True)
        validation = dict(official_composition=official_validation(inputs, data, {'2022':a22, '2026':b26}),
                          county_holdout=county_holdout(data, states, cps, ces),
                          ces_2022=survey_scores(dict(without_ces=anchored_year(data['2022'], states, cps=cps), with_ces=a22), states, cells22),
                          pseudo_2026_test_on_2024=pseudo_2024(inputs, data, states, a22, e22, cells22, cells24))
        if party_point:
            validation['party_registration_only_test'] = dict(
                note='Voters by party estimated from county registration alone vs official voters by party; registration-only estimates are not used',
                states=party.registration_test({'2022':a22, '2026':b26, 'states':states}, data, party_ctx['counts'], party_ctx['priors'], party_ctx['cells'],
                                               turnout_cells, GROUPS, RACES))
        if (inputs / POPEST_FILE).exists():
            primary = dict(metrics=selection_metrics(validation['official_composition'], validation['county_holdout'], validation['pseudo_2026_test_on_2024']),
                           decomposition={k:r6(v) for k, v in decompose(a22['N'], b26['N'], a22['T'], b26['T'], a22['S'], b26['S']).items()})
            variants = {POPULATION_MODES[0]:primary, **{m:population_variant(inputs, m) for m in POPULATION_MODES[1:]}}
            chosen_mode = population_selection(variants)
            validation['population_treatment'] = dict(
                note=('Who voted is sensitive to how population is dated. Variants: age = Census estimates set county totals by age band '
                      '(ACS race mix kept); race_age = estimates set race x age totals; acs = ACS 5-year files alone. Pre-set rule: lowest mean of '
                      'each metric divided by the best value; the primary run uses the first mode in POPULATION_MODES.'),
                primary=POPULATION_MODES[0], selected_by_rule=chosen_mode, variants=variants)
        exit_zip = inputs / 'exit-sources' / 'nbc-exit-polls.zip'
        if exit_zip.exists():
            from scripts import switching_national_exit as exitpolls
            polls = exitpolls.read_polls(exit_zip); names = {'G':'governor', 'S':'senate', 'H':'house'}
            offices = {s:names[chosen[s].split('/')[0]] for s in states}
            bias22 = exitpolls.estimate_bias(polls, '2022', offices, a22, states, INDEX)
            validation['exit_polls'] = exitpolls.validation(polls, {'2022':a22, '2026':b26}, states, offices, INDEX, bias22)
            validation['exit_polls']['composition_change_states_polled_both_years'] = exitpolls.composition_change(polls, {'2022':a22, '2026':b26}, states, INDEX)
            validation['exit_polls']['test_on_2024'] = exit_test_2024(inputs, data, states, a22, e22, polls, bias22)
            write_csv(output / 'exit-poll-comparison.csv', exitpolls.comparison_rows(polls, {'2022':a22, '2026':b26}, states, offices, INDEX))
        vep = inputs / 'reference' / 'uf2026-state-vep.csv'
        if vep.exists():
            with open(vep, newline='') as stream:frame = {r['state']:float(r['vep']) for r in csv.DictReader(stream)}
            unadjusted = cvap(inputs / ACS['2026']); adjusted = population_(inputs, '2026', '2026')
            rows = []
            for st in states:
                g = '0400000US' + FIPS[st]
                if st in frame and g in adjusted:rows.append((st, unadjusted[g].sum() / frame[st] - 1, adjusted[g].sum() / frame[st] - 1, frame[st]))
            w = np.array([r[3] for r in rows])
            validation['population_2026_vs_independent_vep'] = dict(
                note='State citizen adults (model denominators) vs the UF 2026 voting-eligible population used in the 2026 participation release',
                acs_only=dict(weighted_mean_abs_pct=r6(100 * np.average(np.abs([r[1] for r in rows]), weights=w)), total_ratio=r6(sum(unadjusted['0400000US' + FIPS[r[0]]].sum() for r in rows) / w.sum())),
                with_population_estimates=dict(weighted_mean_abs_pct=r6(100 * np.average(np.abs([r[2] for r in rows]), weights=w)), total_ratio=r6(sum(adjusted['0400000US' + FIPS[r[0]]].sum() for r in rows) / w.sum())))
        reference = inputs / 'reference' / 'nc-model-01-summary.json'
        if party_point and 'NC' in party_point['states'] and reference.exists():
            nc = json.loads(reference.read_text())['statewide_decomposition']; layer = party_point['states']['NC']
            validation['party_layer_vs_nc_precinct_model'] = dict(
                note='NC Senate: party layer with county party totals only vs precinct model with the official party x race x age joint',
                party_layer=dict(composition_pp=r6(layer['population_registration_pp'] + layer['differential_turnout_pp']), modeled_change_pp=r6(layer['observed_change_pp'])),
                precinct_model=dict(composition_pp=r6(nc['turnout_mix_pp']), modeled_change_pp=r6(nc['observed_change_pp'])))
        (output / 'validation.json').write_text(json.dumps(validation, indent=1, sort_keys=True) + '\n')
    national = scope_rows[0]
    summary = dict(
        question='How much of the 2022-to-2026 midterm swing came from who voted versus how groups voted?',
        coverage=dict(jurisdictions=len(states), units=len(data['2022']), contests={s:chosen[s] for s in states},
                      cross_office=[s for s in states if '/' in chosen[s]]),
        national=national, same_office=scope_rows[1], party_adjusted=party_rows[0] if party_rows else None, groups=[g for g in group_rows if g['scope'] == 'All 50 states and DC'],
        bootstrap=dict(draws=len(draws_out), resampling='counties within states; CES and CPS cells redrawn binomially'),
        method=dict(groups='race (5) x age (4) x college degree (2) = 40', turnout='county voters / citizen adults; CPS 2022 anchors',
                    population='Census population estimates (Vintage 2025) rolled to each election date set county totals by age band; ACS 5-year race mix, citizenship and college degree',
                    calibration='both years: group effects fixed, unit effects and a per-state shift refitted so modeled results match official results',
                    choice='county two-party results; CES 2022 validated-voter anchors', year_2026='stable-bias: anchored 2022 effects plus the change '
                    'between unanchored 2022 and 2026 fits; county effects refitted to 2026 (chosen by the 2024 pseudo-test)'),
        interpretation=dict(population_change='change in citizen adults by group between election dates (Census population estimates by age, ACS race mix, citizenship and degree)',
                            differential_turnout='change in group turnout rates (who stayed home or showed up)',
                            vote_choice='change in each group\'s two-party Democratic share; includes switching, candidate effects, ticket-splitting '
                                        'and changes in which members of a group voted'),
        individual_records_used=False)
    (output / 'summary.json').write_text(json.dumps(summary, indent=1, sort_keys=True, default=float) + '\n')
    return summary


REPRODUCE = '''"""Offline replay: verify checksums, block network and subprocesses, rerun the full model, compare every output."""
import csv, hashlib, io, json, math, os, socket, ssl, subprocess, sys, tempfile
from pathlib import Path
for module in ('pdfplumber', 'openpyxl', 'xlrd'):
    __import__(module)  # load readers (and anything they import) before network access is blocked
root = Path(__file__).resolve().parent
for name, pin in json.loads((root / 'checksums.json').read_text()).items():
    body = (root / name).read_bytes()
    if pin != dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest()):raise ValueError('Changed packet member: ' + name)
attempts = []
def deny(*a, **k):
    attempts.append('external'); raise RuntimeError('Offline replay forbids external operations')
socket.socket = socket.create_connection = socket.getaddrinfo = deny
subprocess.Popen = subprocess.run = subprocess.call = deny
os.system = os.popen = deny
sys.path.insert(0, str(root / 'code'))
from scripts.switching_national_model import build
def same(a, b):
    if isinstance(a, dict):return isinstance(b, dict) and a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list):return isinstance(b, list) and len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    try:x, y = float(a), float(b)
    except (TypeError, ValueError):return a == b
    if math.isnan(x) or math.isnan(y):return math.isnan(x) and math.isnan(y)
    return math.isclose(x, y, rel_tol=1e-3, abs_tol=0.1)
def parsed(path):
    text = path.read_text()
    return json.loads(text) if path.suffix == '.json' else list(csv.DictReader(io.StringIO(text)))
workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
with tempfile.TemporaryDirectory() as temporary:
    out = Path(temporary) / 'results'; build(root / 'inputs', out, workers=workers)
    expected = {p.name for p in (root / 'results').iterdir()}
    if {p.name for p in out.iterdir()} != expected:raise ValueError('Output inventory differs')
    exact = 0
    for name in sorted(expected):
        if (out / name).read_bytes() == (root / 'results' / name).read_bytes():exact += 1; continue
        if not same(parsed(out / name), parsed(root / 'results' / name)):raise ValueError('Replay differs beyond tolerance: ' + name)
if attempts:raise RuntimeError('Unexpected external operations')
print(json.dumps(dict(status='pass', outputs=len(expected), byte_identical=exact, tolerance='rel 1e-3 or abs 0.1', external_operations=0)))
'''
CODE = ('scripts/switching_national_exit.py', 'scripts/switching_national_model.py', 'scripts/switching_national_acs.py', 'scripts/switching_national_party.py', 'scripts/switching_national_charts.py',
        'scripts/vendor_pyshp/shapefile.py', 'scripts/vendor_pyshp/LICENSE.TXT', 'tests/test_switching_national_model.py',
        'tests/test_switching_national_party.py', 'tests/test_switching_national_exit.py')


def package(repository, inputs, readme, results, figures, output):
    """Write the complete analysis ZIP and the small public files for the release folder."""
    output = Path(output); output.mkdir(parents=True, exist_ok=True)
    members = {'reproduce.py':REPRODUCE.encode(), 'README.txt':Path(readme).read_bytes()}
    members.update({'inputs/' + str(p.relative_to(inputs)):p.read_bytes() for p in sorted(Path(inputs).rglob('*')) if p.is_file()})
    members.update({'code/' + name:(Path(repository) / name).read_bytes() for name in CODE})
    members.update({'results/' + p.name:p.read_bytes() for p in sorted(Path(results).iterdir())})
    members.update({'figures/' + p.name:p.read_bytes() for p in sorted(Path(figures).iterdir())})
    members['checksums.json'] = (json.dumps({n:dict(bytes=len(b), sha256=hashlib.sha256(b).hexdigest()) for n, b in sorted(members.items())}, indent=1) + '\n').encode()
    with zipfile.ZipFile(output / 'complete-analysis.zip', 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, body in sorted(members.items()):
            entry = zipfile.ZipInfo(name, date_time=(2026, 12, 17, 0, 0, 0)); entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16; archive.writestr(entry, body, compresslevel=9)
    for folder in (results, figures):
        for path in sorted(Path(folder).iterdir()):(output / path.name).write_bytes(path.read_bytes())
    (output / 'README.txt').write_bytes(Path(readme).read_bytes())
    (output / 'input-pins.json').write_bytes((Path(inputs) / 'input-pins.json').read_bytes())
    body = (output / 'complete-analysis.zip').read_bytes()
    return dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest(), members=len(members))

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    run = sub.add_parser('build'); run.add_argument('--inputs', type=Path, required=True); run.add_argument('--output', type=Path, required=True)
    run.add_argument('--workers', type=int, default=8); run.add_argument('--draws', type=int, default=DRAWS)
    ex = sub.add_parser('extract-ces'); ex.add_argument('--inputs', type=Path, required=True)
    ex.add_argument('--ces2022', type=Path, required=True); ex.add_argument('--ces2024', type=Path, required=True)
    pack = sub.add_parser('package')
    for name in ('repository', 'inputs', 'readme', 'results', 'figures', 'output'):pack.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'package':print(json.dumps(package(args.repository, args.inputs, args.readme, args.results, args.figures, args.output)))
    elif args.command == 'extract-ces':print(extract_ces(args.inputs, args.ces2022, args.ces2024))
    else:print(json.dumps(build(args.inputs, args.output, args.workers, args.draws)['national'], indent=1))
