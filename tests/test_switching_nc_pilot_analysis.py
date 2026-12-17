import numpy as np

from scripts import switching_nc_pilot_analysis as analysis


def turnout(year, dem, rep, una):
    return [dict(election=year, registered_party=p, registered=v * 2, credited_voters=v, turnout_pct=50.0)
            for p, v in (('DEM', dem), ('REP', rep), ('UNA', una))]


def test_counterfactual_parts_add_to_the_observed_change_and_vanish_without_composition_change():
    same = turnout('2022', 400, 500, 300) + turnout('2026', 400, 500, 300)
    for row in analysis.counterfactual(same, -50, 70):
        assert abs(row['turnout_composition_pp']) < 1e-6
        assert abs(row['turnout_composition_pp'] + row['within_group_vote_choice_pp'] - row['observed_change_pp']) < 1e-5
    shifted = turnout('2022', 400, 500, 300) + turnout('2026', 600, 400, 300)
    rows = analysis.counterfactual(shifted, -50, -50 * 1300 / 1200)
    assert rows and all(r['turnout_composition_pp'] > 0 for r in rows)
    assert all(abs(r['turnout_composition_pp'] + r['within_group_vote_choice_pp'] - r['observed_change_pp']) < 1e-5 for r in rows)


def test_transition_rows_are_projected_onto_probabilities():
    rows = analysis.project_rows(np.array([[2., -1, .5, 0], [.1, .1, .1, .1]]))
    assert np.allclose(rows.sum(1), 1) and (rows >= 0).all()


def test_ces_counterfactual_calibrates_to_2022_and_small_cells_use_the_party_margin(tmp_path):
    import zipfile
    header = 'county_desc\tprecinct_abbrv\tage\tparty_cd\ttotal_voters\r\n'
    def history(date, counts):
        body = header + ''.join(f'WAKE\t01\t{a}\t{p}\t{v}\r\n' for (p, a), v in counts.items())
        with zipfile.ZipFile(tmp_path / f'nc-history_stats_{date}.zip', 'w') as archive:archive.writestr('h.txt', body)
    counts = {(p, a):100 for p in ('DEM', 'REP', 'UNA') for a in analysis.AGES}
    history('20221108', counts); history('20261103', counts)
    cells = [dict(party=p, age=a, respondents=40 if a != analysis.AGES[0] else 5, weight=10.0,
                  weighted_net_d={'DEM':9.0, 'REP':-9.0, 'UNA_OTHER':0.0}[p] if a != analysis.AGES[0] else 10.0)
             for p in ('DEM', 'REP', 'UNA_OTHER') for a in analysis.AGES]
    result = analysis.ces_counterfactual(tmp_path, cells, -60, 120)
    assert abs(result['party_by_age_turnout_composition_pp']) < 1e-6
    assert abs(result['party_by_age_within_cell_vote_choice_pp'] - 100 * 180 / 1200) < 1e-6
    party = {'DEM':(9 * 3 + 10) / 40, 'REP':(-27 + 10) / 40, 'UNA_OTHER':10 / 40}
    for p, value in party.items():
        assert abs(result['cell_net_d_margin'][f'{p}|{analysis.AGES[0]}'] - value) < 1e-6
