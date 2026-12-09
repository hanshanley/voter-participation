import math
import unittest

from scripts.nationwide_demographic_participation import (
    CENTRAL, LABELS, STATE_CODES, add_national, backtest, cps_history,
    pooled_priors, reference_shares, scenarios,
)


def source(n, total, yes, unknown=0):
    return dict(source_cases=n, total=total, yes=yes, no=total-yes-unknown, unknown=unknown)


def fixture():
    rows = []
    for year in (2022, 2024):
        for i, code in enumerate(sorted(STATE_CODES.values())):
            for dimension in LABELS:
                for group, population, share in [('A', 1000+i*10, .35), ('B', 200+i*2, .75)]:
                    row = source(200 if group == 'A' else 50, population, population*share)
                    rows.append(dict(row, source='CPS' if dimension in ('age','race','sex','education') else 'CES',
                        year=year, state_code=code, dimension=dimension, group_code=group, group=group,
                        measurement='self_reported_voting', weight='source_weight', native_positive_pct=None,
                        source_query='fixture', source_support_screen=True))
    return add_national(rows)


class NationwideDemographicsTests(unittest.TestCase):
    def test_sample_zero_borrows_composition_not_zero_population(self):
        actual = reference_shares([source(100, 100, 40), source(0, 0, 0)],
                                  [source(200, 150, 60), source(50, 50, 30)], 25)
        self.assertAlmostEqual(sum(actual), 1)
        self.assertGreater(actual[1], 0)
        self.assertLess(actual[1], .25)

    def test_unknowns_stay_in_full_denominator(self):
        row = source(100, 100, 40, 30)
        self.assertEqual(pooled_priors([row], [row], 25, 0), [.4])
        self.assertEqual(pooled_priors([row], [row], 25, 1), [.7])

    def test_absent_local_prior_borrows_same_group_not_general_population(self):
        self.assertEqual(pooled_priors([source(0, 0, 0)], [source(100, 100, 80)], 25, 0), [.8])

    def test_country_requires_all_51_not_convenient_subset(self):
        with self.assertRaisesRegex(ValueError, 'every state'):
            add_national([dict(source(100, 100, 40), source='CPS', year=2024,
                state_code='AL', dimension='age', group_code='A', group='A',
                measurement='self_reported_voting', weight='source', source_support_screen=True)])

    def test_all_states_dimensions_reconcile_and_country_is_weighted(self):
        rows = fixture()
        uf = {code: 700+i*5 for i, code in enumerate(sorted(STATE_CODES.values()))}
        points, cases, decisions = scenarios(rows, uf, settings=(CENTRAL,))
        self.assertEqual(len(points), 52*6*2)
        self.assertEqual(len(decisions), 51*6)
        for dimension in LABELS:
            for code in list(uf) + ['US']:
                selected = [r for r in points if r['dimension'] == dimension and r['state_code'] == code]
                self.assertAlmostEqual(sum(r['modeled_ballots'] for r in selected),
                                       sum(uf.values()) if code == 'US' else uf[code], places=6)
                for row in selected:
                    self.assertLessEqual(row['exact_feasible_min_pct']-1e-8, row['conditional_voting_pct'])
                    self.assertGreaterEqual(row['exact_feasible_max_pct']+1e-8, row['conditional_voting_pct'])
            country = next(r for r in points if r['dimension']==dimension and r['state_code']=='US' and r['group']=='A')
            states = [r for r in points if r['dimension']==dimension and r['state_code']!='US' and r['group']=='A']
            expected = 100*sum(r['modeled_ballots'] for r in states)/sum(r['reference_citizens'] for r in states)
            self.assertAlmostEqual(country['conditional_voting_pct'], expected)
            self.assertFalse(math.isclose(expected, sum(r['conditional_voting_pct'] for r in states)/51, abs_tol=1e-6))

    def test_missing_benchmark_refuses_partial_country(self):
        with self.assertRaisesRegex(ValueError, 'Every state'):
            scenarios(fixture(), {'AL': 40}, settings=(CENTRAL,))

    def test_backtest_never_reads_target_group_votes_as_prior(self):
        rows = fixture()
        first = backtest(rows)
        changed = [dict(r) for r in rows]
        for row in changed:
            if row['year']==2024 and row['state_code']=='AL':
                delta = 10 if row['group']=='A' else -10
                row['yes'] += delta
                row['no'] -= delta
        second = backtest(changed)
        before = [r for r in first if r['state_code']=='AL']
        after = [r for r in second if r['state_code']=='AL']
        self.assertEqual([r['predicted_pct'] for r in before], [r['predicted_pct'] for r in after])
        self.assertNotEqual([r['observed_source_pct'] for r in before], [r['observed_source_pct'] for r in after])

    def test_citizen_history_does_not_use_registered_only_numerator(self):
        row = dict(year='2018', state_code='AL', dimension='age_group', group='18 to 24 Years',
                   citizen_weight_units='1000000', citizen_voted_weight_units='400000',
                   citizen_nonvoted_weight_units='300000', citizen_unknown_voting_weight_units='300000',
                   citizen_sample_n='200', reported_voted_weight_units='999999')
        actual = cps_history([row])[0]
        self.assertEqual((actual['total'], actual['yes'], actual['unknown']), (100, 40, 30))
        row['citizen_unknown_voting_weight_units']='1'
        with self.assertRaisesRegex(ValueError, 'partition'):
            cps_history([row])


if __name__ == '__main__':
    unittest.main()
