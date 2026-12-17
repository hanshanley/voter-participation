from collections import Counter

import numpy as np

from scripts import switching_nc_model as model


def synthetic(seed=1, counties=8, per=25, truth=None):
    rng = np.random.default_rng(seed)
    truth = truth if truth is not None else np.array([.9 if p == 'DEM' else .08 if p == 'REP' else .5 + (.3 if r == 'B' else 0)
                                                       for p, r, _ in model.CELLS])
    units = []
    for c in range(counties):
        for i in range(per):
            n = rng.integers(20, 400, len(model.CELLS)) * rng.dirichlet(np.ones(len(model.CELLS)) * .7) * len(model.CELLS)
            cells = Counter({cell:int(x) + 1 for cell, x in zip(model.CELLS, n)})
            w = np.array([cells[c] for c in model.CELLS], float)
            d = int(round((w * truth).sum()))
            units.append(dict(id=f'P|{c}|{i}', county=f'C{c}', precinct=True, cells=cells, D=d, R=int(w.sum()) - d))
    return units, sorted({u['county'] for u in units}), truth


def test_noise_free_aggregates_recover_party_by_race_shares():
    units, counties, truth = synthetic()
    X, penalty, _ = model.design()
    # Noise-free data with unit dispersion is the slowest case to converge; real fits are checked in build().
    fit = model.fit(units, counties, X, penalty, steps=20000)
    statewide = Counter()
    for u in units:statewide.update(u['cells'])
    got = model.group_shares(model.statewide_shares(fit, units, counties), statewide)
    want = model.group_shares(truth, statewide)
    assert max(abs(got[k] - want[k]) for k in want) < 4


def test_decomposition_is_additive_and_isolates_each_channel():
    rng = np.random.default_rng(3)
    n22, n26 = rng.uniform(10, 100, 9), rng.uniform(10, 100, 9)
    s22, s26 = rng.uniform(.1, .9, 9), rng.uniform(.1, .9, 9)
    part = model.decompose(n22, n26, s22, s26, .95, .9)
    assert abs(part['turnout_mix_pp'] + part['vote_choice_pp'] + part['senate_rolloff_pp'] - part['observed_change_pp']) < 1e-9
    same_mix = model.decompose(n22, 3 * n22, s22, s26, .9, .9)
    assert abs(same_mix['turnout_mix_pp']) < 1e-9 and abs(same_mix['senate_rolloff_pp']) < 1e-9
    same_choice = model.decompose(n22, n26, s22, s22, .9, .9)
    assert abs(same_choice['vote_choice_pp']) < 1e-9


def test_holdout_scores_every_unit_once_per_variant_and_never_trains_on_its_county(monkeypatch):
    units, counties, _ = synthetic(counties=10, per=3)
    X, penalty, _ = model.design()
    seen = []
    real = model.fit
    def spy(train, *args, **kwargs):
        seen.append({u['county'] for u in train}); return real(train, *args, **{**kwargs, 'steps':50})
    monkeypatch.setattr(model, 'fit', spy)
    out = model.holdout(units, counties, X, penalty, 1.0)
    assert set(out) == {'party_race_age_model', 'party_only_baseline'}
    assert all(v['units'] == len(units) for v in out.values())
    assert all(len(s) == 8 for s in seen)


def test_survey_evidence_pulls_an_unidentified_group_toward_the_survey_and_skips_small_cells():
    units, counties, truth = synthetic(seed=5)
    statewide = Counter()
    for u in units:statewide.update(u['cells'])
    X, penalty, _ = model.design()
    ces = {(p, r):dict(respondents='500' if (p, r) == ('OTHER', 'W') else '5', weighted_two_party='500', weighted_d='450')
           for p in model.PARTIES for r in model.RACES}
    terms = model.survey_terms(ces, units)
    assert len(terms) == 1
    plain = model.group_shares(model.statewide_shares(model.fit(units, counties, X, penalty, steps=3000), units, counties), statewide)
    pulled = model.group_shares(model.statewide_shares(model.fit(units, counties, X, penalty, steps=3000, survey=terms), units, counties), statewide)
    assert pulled['OTHER|W'] > plain['OTHER|W'] + 1


def test_county_race_effects_change_predictions_only_when_enabled():
    units, counties, _ = synthetic(counties=4, per=5)
    X, penalty, _ = model.design()
    off = model.fit(units, counties, X, penalty, steps=200)
    on = model.fit(units, counties, X, penalty, steps=200, race_slopes=True)
    assert not off['lam'].any() and on['lam'].any()
    assert on['lam'].shape == (len(counties), len(model.RACES))
