"""Exit-poll evidence for the all-state model (NBC News / National Election Pool state exit polls).

Exit polls report, for each group, its share of voters and its vote. Their biases (sampling frame, weighting) are measured
in 2022 against the model anchored to CES and CPS and calibrated to official results, pooled nationally by group on the
logit scale, and removed before the 2024 or 2026 exit polls are used as evidence on group vote shares (two-party
Democratic share) and group turnout (share of voters times the state's voters, over the group's citizen adults).
"""

import json
import zipfile
from collections import defaultdict

import numpy as np

NONWHITE = ('BLACK', 'HISPANIC', 'ASIAN', 'OTHER')
# Questions asked the same way in 2022, 2024 and 2026, mapped to (race set, education set, age set); None = all.
CELLS = {
    ('race x sex', 'white men'):(('WHITE',), None, None), ('race x sex', 'white women'):(('WHITE',), None, None),
    ('race x sex', 'black men'):(('BLACK',), None, None), ('race x sex', 'black women'):(('BLACK',), None, None),
    ('race x sex', 'latino men'):(('HISPANIC',), None, None), ('race x sex', 'latino women'):(('HISPANIC',), None, None),
    ('race x sex', 'all other races'):(('ASIAN', 'OTHER'), None, None), ('race x sex', 'all others'):(('ASIAN', 'OTHER'), None, None),
    ('education x race', 'white college graduates'):(('WHITE',), ('COLLEGE',), None),
    ('education x race', 'white voters, college graduates'):(('WHITE',), ('COLLEGE',), None),
    ('education x race', 'white non-college graduates'):(('WHITE',), ('NONCOLLEGE',), None),
    ('education x race', 'white voters, no college degree'):(('WHITE',), ('NONCOLLEGE',), None),
    ('education x race', 'non white college graduates'):(NONWHITE, ('COLLEGE',), None),
    ('education x race', 'voters of color, college graduates'):(NONWHITE, ('COLLEGE',), None),
    ('education x race', 'non white non-college graduates'):(NONWHITE, ('NONCOLLEGE',), None),
    ('education x race', 'voters of color, no college degree'):(NONWHITE, ('NONCOLLEGE',), None),
    ('age', '18-44'):(None, None, ('18-24', '25-44')), ('age', '45-64'):(None, None, ('45-64',)), ('age', '65 or over'):(None, None, ('65+',)),
}
QUESTIONS = {'sex by race':'race x sex', 'gender by race':'race x sex', 'education by race':'education x race', 'age':'age',
             'in which age group are you?':'age', 'to which age group do you belong?':'age'}
EXIT_DESIGN_N = 750          # effective respondents per state poll after design effects
EXIT_CELL_CAP = 300          # cap on effective respondents for any one group cell


def logit(p):return np.log(p / (1 - p))


def sigmoid(x):return 1 / (1 + np.exp(-x))


def read_polls(path):
    """{(year, state, office): [(question, label, share, dem_pct, rep_pct)]}; suppressed values are None."""
    out = {}
    with zipfile.ZipFile(path) as archive:
        for name in archive.namelist():
            if not name.endswith('.json'):continue
            record = json.loads(archive.read(name)); poll = record['poll']; src = record['source']
            parties = [c.get('party') for c in poll.get('candidates', [])]
            if 'dem' not in parties or 'gop' not in parties:continue
            d, r = parties.index('dem'), parties.index('gop'); rows = []
            for q in poll['polls']:
                for a in q['answers']:
                    values = [v['value'] if isinstance(v, dict) else v for v in a.get('values', [])]
                    share = float(str(a.get('percent', '')).rstrip('%') or 'nan')
                    dem = values[d] if len(values) > max(d, r) and values[d] >= 0 else None
                    rep = values[r] if len(values) > max(d, r) and values[r] >= 0 else None
                    rows.append((q['question'], a['label'], share, dem, rep))
            out[src['year'], src['state'], src['office']] = rows
    return out


def group_cells(rows):
    """Harmonized cells [(key, (races, educations, ages), share of voters, Democratic two-party share or None)]."""
    seen, cells = set(), defaultdict(lambda:[0.0, 0.0, 0.0, True])
    for question, label, share, dem, rep in rows:
        family = QUESTIONS.get(question.strip().lower()); key = (family, label.strip().lower())
        if family is None or key not in CELLS or key in seen or not np.isfinite(share):continue
        seen.add(key); spec = CELLS[key]; c = cells[spec]; c[0] += share
        if dem is not None and rep is not None and dem + rep > 0:c[1] += share * dem / (dem + rep); c[2] += share
        else:c[3] = False
    return [(spec, spec, share / 100, d / w if complete and w else None) for spec, (share, d, w, complete) in cells.items()]


def masks(groups_index, spec):
    races, educations, ages = spec; m = np.ones(len(groups_index['race']), bool)
    for dim, values in (('race', races), ('education', educations), ('age', ages)):
        if values is not None:m &= np.isin(groups_index[dim], values)
    return m


def model_values(fit, state_idx, mask):
    E = fit['N'] * fit['T']; rows = fit['state_idx'] == state_idx; m = rows[:, None] & mask[None, :]
    return float(E[m].sum() / E[rows].sum()), float((E * fit['S'])[m].sum() / E[m].sum())


def estimate_bias(polls, year, offices, fit, states, index):
    """Exit poll minus model, logit scale, by harmonized group: {(dim, groups): dict(share=..., choice=..., n=...)}."""
    acc = defaultdict(lambda:dict(share=[], choice=[]))
    for (y, state, office), rows in polls.items():
        if y != year or state not in states or office != offices.get(state):continue
        s = states.index(state)
        for key, spec, share, dem in group_cells(rows):
            m_share, m_choice = model_values(fit, s, masks(index, spec))
            if 0.01 < share < 0.99 and 0.001 < m_share < 0.999:acc[key]['share'].append(logit(share) - logit(m_share))
            if dem is not None and 0.01 < dem < 0.99:acc[key]['choice'].append(logit(dem) - logit(m_choice))
    return {k:dict(share=float(np.mean(v['share'])) if v['share'] else 0.0, choice=float(np.mean(v['choice'])) if v['choice'] else 0.0,
                   share_sd=float(np.std(v['share'])) if v['share'] else None, choice_sd=float(np.std(v['choice'])) if v['choice'] else None,
                   polls=len(v['share'])) for k, v in acc.items()}


def evidence(polls, year, offices, rows_by_state, fit_N, states, index, bias):
    """Bias-corrected terms: turnout [(state, mask, k, n)] and choice [(state, mask, k, n)] in the national model's format."""
    turnout, choice = [], []
    for (y, state, office), rows in polls.items():
        if y != year or state not in states or office != offices.get(state):continue
        s = states.index(state); units = rows_by_state[state]
        voters = sum(u['voters'] for u in units); N = fit_N[state]
        for key, spec, share, dem in group_cells(rows):
            mask = masks(index, spec); b = bias.get(key)
            if b is None or not 0.01 < share < 0.99:continue
            n = min(share * EXIT_DESIGN_N, EXIT_CELL_CAP)
            if n < 15:continue
            corrected_share = sigmoid(logit(share) - b['share']); citizens = N[:, mask].sum()
            rate = corrected_share * voters / citizens
            if 0.02 < rate < 0.98:turnout.append((s, mask, rate * n, n))
            if dem is not None and 0.01 < dem < 0.99:
                choice.append((s, mask, float(sigmoid(logit(dem) - b['choice'])) * n, n))
    return turnout, choice


def exit_update(rows, states, prior, turnout_terms, choice_terms, steps=4000):
    """Update a year's stable-bias estimate with exit-poll evidence. National group effects stay fixed; state group effects
    and unit effects are refitted with a prior centered on the stable-bias values and the exit-poll terms added; the
    result is calibrated to official results (per-state shift)."""
    from scripts.switching_national_model import Model, pearson, sigmoid as sg, stable_bias_year
    N = np.array([r['N'] for r in rows]); si = np.array([states.index(r['state']) for r in rows])
    trials = np.array([r['trials'] for r in rows]); V = np.array([r['voters'] for r in rows], float)
    D = np.array([r['D'] for r in rows], float); R = np.array([r['R'] for r in rows], float); W = N / N.sum(1, keepdims=True)
    model = Model(len(states), len(rows))
    tp = model.fit(si, W, V, trials, dispersion=prior['phi']['turnout'], steps=steps, survey=turnout_terms, center=prior['turnout'], frozen={'beta'})
    E = N * sg(model.logits(tp, si))
    cp = model.fit(si, E / E.sum(1, keepdims=True), D, D + R, dispersion=prior['phi']['choice'], steps=steps, survey=choice_terms,
                   center=prior['choice'], frozen={'beta'})
    updated = dict(turnout=tp, choice=cp, phi=prior['phi'])
    return stable_bias_year(rows, states, updated, updated, updated, steps=steps)


def cell_label(spec):
    races, educations, ages = spec
    parts = ['+'.join(races) if races else None, educations[0] if educations else None, '+'.join(ages) if ages else None]
    return ' x '.join(p for p in parts if p)


def validation(polls, fits, states, offices, index, bias22):
    """Model vs exit polls: 2022 and 2026 levels (raw and, for 2026, corrected by the 2022 bias) and 2022-to-2026 changes."""
    def comparisons(year):
        out = {}
        for (y, state, office), rows in polls.items():
            if y != year or state not in states:continue
            s = states.index(state); same_office = office == offices.get(state)
            for key, spec, share, dem in group_cells(rows):
                if not 0 < share < 1:continue
                m_share, m_choice = model_values(fits[year], s, masks(index, spec))
                entry = out.setdefault((state, spec), dict(exit_share=share, model_share=m_share, exit_choice=None, model_choice=m_choice))
                if same_office and dem is not None:entry['exit_choice'] = dem
        return out
    def summarize(pairs, corrected=False):
        result = {}
        for what in ('share', 'choice'):
            diffs = []
            for (state, spec), e in pairs.items():
                x = e[f'exit_{what}']
                if x is None or not 0.01 < x < 0.99:continue
                if corrected and spec in bias22:x = float(sigmoid(logit(x) - bias22[spec][what]))
                diffs.append((cell_label(spec), 100 * (e[f'model_{what}'] - x)))
            by = defaultdict(list)
            for label, d in diffs:by[label].append(d)
            result[what] = dict(cells=len(diffs), mae_pp=round(float(np.mean([abs(d) for _, d in diffs])), 3) if diffs else None,
                                mean_model_minus_exit_pp={k:round(float(np.mean(v)), 2) for k, v in sorted(by.items())})
        return result
    c22, c26 = comparisons('2022'), comparisons('2026')
    change = {}
    for what in ('share', 'choice'):
        model, exit_ = [], []
        for key in set(c22) & set(c26):
            a, b = c22[key], c26[key]
            if a[f'exit_{what}'] is None or b[f'exit_{what}'] is None:continue
            model.append(100 * (b[f'model_{what}'] - a[f'model_{what}'])); exit_.append(100 * (b[f'exit_{what}'] - a[f'exit_{what}']))
        model, exit_ = np.array(model), np.array(exit_)
        change[what] = dict(cells=len(model), states=len({k[0] for k in set(c22) & set(c26)}),
                            mae_pp=round(float(np.mean(np.abs(model - exit_))), 3) if len(model) else None,
                            correlation=round(float(np.corrcoef(model, exit_)[0, 1]), 3) if len(model) > 2 else None,
                            same_direction=round(float(np.mean(np.sign(model) == np.sign(exit_))), 3) if len(model) else None,
                            mean_model_change_pp=round(float(model.mean()), 3) if len(model) else None,
                            mean_exit_change_pp=round(float(exit_.mean()), 3) if len(model) else None)
    return dict(note='NBC News / National Election Pool state exit polls; shares of voters and two-party Democratic shares by harmonized group',
                states={'2022':len({k[0] for k in c22}), '2026':len({k[0] for k in c26})},
                levels_2022=summarize(c22), levels_2026_raw=summarize(c26), levels_2026_bias_corrected=summarize(c26, True),
                change_2022_to_2026=change, bias_2022_logit={cell_label(k):dict(share=round(v['share'], 3), choice=round(v['choice'], 3), polls=v['polls'])
                                                             for k, v in bias22.items()})


def comparison_rows(polls, fits, states, offices, index):
    """Every harmonized exit-poll cell next to the model's value for the same state, year and group."""
    out = []
    for (year, state, office), rows in sorted(polls.items()):
        if year not in fits or state not in states:continue
        s = states.index(state)
        for key, spec, share, dem in group_cells(rows):
            m_share, m_choice = model_values(fits[year], s, masks(index, spec))
            out.append(dict(year=year, state=state, exit_office=office, model_office=offices.get(state), group=cell_label(spec),
                            exit_share_of_voters_pct=round(100 * share, 3), model_share_of_voters_pct=round(100 * m_share, 3),
                            exit_dem_two_party_pct=round(100 * dem, 3) if dem is not None else None,
                            model_dem_two_party_pct=round(100 * m_choice, 3), same_office=office == offices.get(state)))
    return out


def composition_change(polls, fits, states, index, official_states=None):
    """Mean 2022-to-2026 change in share of voters by group, exit polls vs model, in states polled in both years."""
    both = sorted({k[1] for k in polls if k[0] == '2022'} & {k[1] for k in polls if k[0] == '2026'} & set(states))
    acc = defaultdict(lambda:defaultdict(list))
    for (year, state, office), rows in polls.items():
        if state not in both or year not in ('2022', '2026'):continue
        for key, spec, share, dem in group_cells(rows):
            acc[cell_label(spec)][year, state].append((share, model_values(fits[year], states.index(state), masks(index, spec))[0]))
    out = {}
    for label, d in sorted(acc.items()):
        pairs = [st for st in both if ('2022', st) in d and ('2026', st) in d]
        if not pairs:continue
        mean = lambda y, i:float(np.mean([np.mean([x[i] for x in d[y, st]]) for st in pairs]))
        out[label] = dict(states=len(pairs), exit_change_pp=round(100 * (mean('2026', 0) - mean('2022', 0)), 2),
                          model_change_pp=round(100 * (mean('2026', 1) - mean('2022', 1)), 2))
    return dict(states=both, by_group=out)
