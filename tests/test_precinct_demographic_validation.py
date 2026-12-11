import copy
import unittest

from scripts import precinct_demographic_validation as audit


class PrecinctDemographicValidationTests(unittest.TestCase):
    def test_only_explicit_reviewed_successor_can_differ_from_historical_raw_fields(self):
        row = dict(observation=dict(count=dict(value=12, status='reported'), view=dict(ballots=12),
            source=dict(fields=dict(ballots=10), url='historical'), source_clock=dict(literal='new clock')),
            properties=dict(ballots=12), paths=dict(count=['ballots']), count_successor=dict(
                contract='participation.reviewed_native_layer_count_successor.v1',
                authority=dict(historical_pre_successor_facts_retained=['observation.source.fields']),
                facts=dict(ballots=12, source_clock='new clock'), current_count_source=dict(url='current')))
        self.assertEqual(audit.native_source(row), (dict(ballots=12), 'current', True))
        for field in ('contract', 'authority', 'facts'):
            wrong = copy.deepcopy(row)
            wrong['count_successor'].pop(field)
            with self.assertRaises(ValueError):
                audit.native_source(wrong)
            nested = copy.deepcopy(row)
            nested['properties'] = dict(participation=dict(ballots=12))
            nested['paths']['count'] = ['participation', 'ballots']
            self.assertEqual(audit.native_source(nested)[0]['ballots'], 12)
            nested.pop('paths')
            self.assertEqual(audit.native_source(nested)[0]['ballots'], 12)
        wrong = copy.deepcopy(row)
        wrong.pop('count_successor')
        with self.assertRaises(ValueError):
            audit.native_source(wrong)
        wrong = copy.deepcopy(row)
        wrong['properties']['ballots'] = 10
        with self.assertRaises(ValueError):
            audit.native_source(wrong)

    def test_reference_hash_mismatch_never_assigns_demographics(self):
        observation = dict(geography=dict(join=dict(status='approved', reference_id='exact', feature_key='A')))
        layer = dict(geometry_sha256='exact')
        shard = dict(precinct_source=dict(sha256='different'))
        self.assertEqual(audit.join_context(observation, layer, shard, {'A': {'value': 5}}, 'A'),
                         (None, 'incompatible_context_reference_hash'))
        shard['precinct_source']['sha256'] = 'exact'
        self.assertEqual(audit.join_context(observation, layer, shard, {'A': {'value': 5}}, 'A')[0], {'value': 5})
        shard['precinct_reference_holds'] = [dict(key='A', reason='source geometry held')]
        self.assertEqual(audit.join_context(observation, layer, shard, {}, 'A')[1], 'explicit_context_geometry_hold')

    def test_constant_or_sparse_association_is_unavailable_not_zero_effect(self):
        self.assertIsNone(audit.correlation([1] * 40, list(range(40))))
        self.assertIsNone(audit.correlation([1, 2], [2, 4]))
        self.assertAlmostEqual(audit.correlation(list(range(40)), [-x for x in range(40)]), -1)

    def test_group_error_weighting_retains_zero_stock_without_averaging_rates(self):
        rows = [dict(group='A', registered=100, actual_history_credits=50,
                     estimated_history_credits=60, error_pp=10),
                dict(group='A', registered=900, actual_history_credits=450,
                     estimated_history_credits=432, error_pp=-2),
                dict(group='A', registered=0, actual_history_credits=0,
                     estimated_history_credits=0, error_pp=None)]
        result = audit.detailed_scores(rows, ('group',))[0]
        self.assertAlmostEqual(result['registration_weighted_MAE_pp'], 2.8)
        self.assertAlmostEqual(result['cell_macro_MAE_pp'], 6)
        self.assertAlmostEqual(result['estimated_fraction_pct'], 49.2)
        self.assertEqual(result['group_cells'], 2)


if __name__ == '__main__':
    unittest.main()
