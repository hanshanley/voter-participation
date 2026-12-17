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
