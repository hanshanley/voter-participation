from scripts import switching_party_turnout_states as states


def test_logit_calibration_reproduces_the_target_and_stays_in_bounds():
    raw = {'DEM':0.95, 'REP':-0.99, 'OTHER':0.1}
    voters = {'DEM':400, 'REP':500, 'OTHER':100}
    for target in (-480.0, 0.0, 300.0):
        shift = states.calibrate_logit(raw, voters, target)
        values = {g:states.shifted(raw[g], shift) for g in raw}
        assert abs(sum(voters[g] * values[g] for g in raw) - target) < 1e-6
        assert all(-1 < v < 1 for v in values.values())


def test_decomposition_adds_up_and_reports_infeasible_loyalty_scans(monkeypatch):
    groups22 = {'DEM':dict(registered=1000, voted=400), 'REP':dict(registered=1000, voted=500), 'OTHER':dict(registered=300, voted=100)}
    groups26 = {'DEM':dict(registered=1000, voted=500), 'REP':dict(registered=1000, voted=450), 'OTHER':dict(registered=300, voted=100)}
    cells = [dict(state='XX', party=g, respondents=200, weight=1.0, weighted_net_d=m)
             for g, m in (('DEM', 0.6), ('REP', -0.95), ('OTHER', -0.5))]
    monkeypatch.setitem(states.CONTESTS, 'XX', 'test')
    row = states.decompose('XX', groups22, groups26, -300, -200, cells)
    assert row['scan_cases'] == 0 and row['scan_turnout_composition_min_pp'] is None and 'cannot reproduce' in row['scan_status']
    assert abs(row['ces_turnout_composition_pp'] + row['ces_within_group_vote_choice_pp'] - row['observed_change_pp']) < 1e-5
    assert row['ces_turnout_composition_pp'] > 0
