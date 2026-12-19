import numpy as np

from scripts import switching_national_acs as acs
from scripts import switching_national_model as model


def test_decomposition_parts_add_up_and_vanish_when_inputs_do_not_change():
    rng = np.random.default_rng(1); shape = (3, len(model.GROUPS))
    N22, N26 = rng.uniform(10, 100, shape), rng.uniform(10, 100, shape)
    T22, T26, S22, S26 = (rng.uniform(.2, .8, shape) for _ in range(4))
    part = model.decompose(N22, N26, T22, T26, S22, S26)
    assert abs(part['population_change_pp'] + part['differential_turnout_pp'] + part['vote_choice_pp'] - part['observed_change_pp']) < 1e-9
    same = model.decompose(N22, N22, T22, T22, S22, S26)
    assert abs(same['population_change_pp']) < 1e-12 and abs(same['differential_turnout_pp']) < 1e-12
    assert abs(model.decompose(N22, N26, T22, T26, S22, S22)['vote_choice_pp']) < 1e-12


def test_ipf_matches_all_three_margins():
    rng = np.random.default_rng(2); truth = rng.uniform(1, 50, (5, 3, 2))
    joint = acs.ipf(truth.sum(2), truth.sum(1), truth.sum(0))
    assert np.allclose(joint.sum(2), truth.sum(2)) and np.allclose(joint.sum(1), truth.sum(1), rtol=1e-4) and np.allclose(joint.sum(0), truth.sum(0), rtol=1e-4)


def synthetic(seed=3, units=60, states=('AA', 'BB')):
    rng = np.random.default_rng(seed); g = len(model.GROUPS)
    tau = np.where(np.array([a for _, a, _ in model.GROUPS]) == '65+', .6, .4)
    share = np.where(np.array([r for r, _, _ in model.GROUPS]) == 'BLACK', .9, .45)
    rows = []
    for i in range(units):
        N = rng.uniform(100, 3000, g) * rng.dirichlet(np.ones(g)) * g
        voters = (N * tau).sum(); d = (N * tau * share).sum()
        rows.append(dict(geo=f'u{i}', state=states[i % len(states)], N=N, trials=N.sum(), voters=voters, D=d, R=voters - d))
    return rows, list(states), tau, share


def test_stable_bias_keeps_anchored_group_effects_and_only_refits_units():
    rows, states, _, _ = synthetic()
    anchored = model.fit_year(rows, states, steps=300); eco = model.fit_year(rows, states, steps=300)
    out = model.stable_bias_year(rows, states, anchored, eco, eco, steps=200)
    for stage in ('turnout', 'choice'):
        for key in model.GROUP_KEYS:assert np.allclose(out[stage][key], anchored[stage][key])


def test_survey_cells_pull_group_share_toward_the_survey():
    rows, states, _, _ = synthetic(units=40)
    white = model.INDEX['race'] == 'WHITE'
    plain = model.fit_year(rows, states, steps=1500)
    survey = [(0, white, 0.8 * 400, 400.0)]
    pulled = model.fit_year(rows, states, ces=survey, steps=1500)
    mask = (plain['state_idx'] == 0)[:, None] & white[None, :]
    assert model.group_value(pulled, mask, 'choice') > model.group_value(plain, mask, 'choice') + 0.05


def test_house_counties_with_uncontested_pieces_are_dropped_and_kansas_city_is_merged(tmp_path):
    path = tmp_path / 'house.csv'
    lines = ['year,state,county_fips,county_name,district,party,candidate,votes,source_file']
    for year in ('2022', '2026'):
        lines += [f'{year},MO,29095,JACKSON,5,DEM,a,10,x', f'{year},MO,29095,JACKSON,5,REP,b,5,x',
                  f'{year},MO,36000,KANSAS CITY,5,DEM,a,20,x', f'{year},MO,36000,KANSAS CITY,5,REP,b,4,x',
                  f'{year},MO,29001,ADAIR,6,REP,c,7,x']
    lines += ['2022,MO,29001,ADAIR,6,DEM,d,3,x']
    path.write_text('\n'.join(lines) + '\n')
    units, tainted = model.house_results(path, skip=set())
    assert units['2026']['0500000US29KC']['D'] == 30 and units['2026']['0500000US29KC']['R'] == 9
    assert '0500000US29001' in tainted['2026'] and '0500000US29001' not in tainted['2022']


def test_cps_shift_cancels_overreporting(tmp_path):
    path = tmp_path / 'cps.csv'
    header = 'year,state_code,group,reported_voting_pct,sample_n,citizen_weight_units'
    path.write_text('\n'.join([header, '2022,AA,All,60,400,1', '2022,AA,"White, non-Hispanic",60,300,1']) + '\n')
    rows = [dict(state='AA', voters=40.0, trials=100.0)]
    (s, mask, k, n), = model.cps_terms(path, rows, ['AA'])
    assert abs(k / n - 0.4) < 1e-9 and mask.sum() == len([g for g in model.GROUPS if g[0] == 'WHITE'])


def test_population_estimates_roll_forward_with_capped_growth():
    from scripts import switching_national_acs as acs
    base = np.ones((5, 5)) * 100.0
    popest = {'g':{4:base, 5:base * 1.02, 6:base * 1.04, 7:base * 1.04 * 1.10}}
    t26 = acs.popest_targets(popest, '2026')['g']; t22 = acs.popest_targets(popest, '2022')['g']
    years = acs.ELECTION_DATES['2026'] - acs.POPEST_YEARS[7]
    assert np.allclose(t26, base * 1.04 * 1.10 * 1.05 ** years)          # 10% growth capped at 5% a year
    assert np.allclose(t22, base * 1.02 ** (acs.ELECTION_DATES['2022'] - acs.POPEST_YEARS[4]))
