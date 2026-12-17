import numpy as np

from scripts import switching_national_party as party


def test_rake_matches_both_margins_and_mode_requires_both_years():
    rng = np.random.default_rng(1); seed = rng.uniform(0.1, 1, (6, 3))
    row, col = rng.uniform(10, 50, 6), np.array([40.0, 30.0, 20.0])
    x = party.rake(seed, row, col)
    assert np.allclose(x.sum(1), row) and np.allclose(x.sum(0), col * row.sum() / col.sum(), rtol=1e-6)
    observed = {y:{'g':dict(registered=None, voted=np.ones(3))} for y in ('2022', '2026')}
    registration = {y:{'g':dict(registered=np.ones(3), voted=None)} for y in ('2022', '2026')}
    assert party.mode(observed) == 'observed' and party.mode(registration) == 'registration'


def test_party_choice_recovers_party_loyalty_from_survey_and_county_variation():
    rng = np.random.default_rng(2); units, groups = 60, 4
    race_index = np.array([0, 0, 1, 1]); L = np.zeros((units, groups))
    truth = np.array([0.92, 0.06, 0.5])
    E = rng.uniform(50, 500, (units, groups, 3)) * rng.dirichlet(np.ones(3), (units, groups)) * 3
    D = (E * truth).sum((1, 2)); R = E.sum((1, 2)) - D
    survey = [(np.eye(3)[[p] * groups], truth[p] * 400, 400.0) for p in (0, 1)]
    S, effects = party.fit_choice(L, E, D, R, race_index, 1.0, steps=3000, survey=survey)
    shares = (E * S).sum((0, 1)) / E.sum((0, 1))
    assert np.allclose(shares, truth, atol=0.03)


def test_three_way_decomposition_adds_up():
    rng = np.random.default_rng(3); shape = (4, 5, 3)
    args = [rng.uniform(1, 9, shape), rng.uniform(1, 9, shape)] + [rng.uniform(.2, .8, shape) for _ in range(4)]
    d = party.decompose3(*args)
    assert abs(d['population_registration_pp'] + d['differential_turnout_pp'] + d['vote_choice_pp'] - d['observed_change_pp']) < 1e-9
