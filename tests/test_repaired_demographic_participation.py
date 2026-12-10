import io
import math
import unittest
import zipfile

from scripts.demographic_repair_sources import CPS_FIELDS, cps_reduce, conservative_ces_outcome
from scripts.repaired_demographic_participation import backtest, calibrate, country_allocations, rate, select_models


def cell(year, state, group, n, y, unknown=0, dimension='age'):
    return dict(source='CPS', year=year, state=state, dimension=dimension, group=group,
                n=n, weight=n, weight_squared=n, positive_weight=y,
                nonvote_weight=n-y-unknown, unknown_weight=unknown,
                positive_n=y, nonvote_n=n-y-unknown, unknown_n=unknown)


class RepairedParticipationTests(unittest.TestCase):
    def test_income_parser_uses_native_year_layouts_and_preserves_unknowns(self):
        for year in (2018, 2024):
            width = 1018 if year == 2018 else 1020
            data = []
            for income, voted in ((8, 1), (9, 2), (-1, -9)):
                row = dict(month=11, year=year, income=income, state=1, age=35, sex=2,
                           education=39, race=1, hispanic=2, person_type=2, citizenship=1,
                           weight=10000, income_allocation=0, voted=voted)
                fields = dict(CPS_FIELDS, voted=(1001, 1002) if year == 2018 else (1003, 1004))
                line = bytearray(b' ' * width)
                for key, (a, b) in fields.items():
                    line[a-1:b] = str(row[key]).rjust(b-a+1).encode()
                data.append(bytes(line) + b'\n')
            body = io.BytesIO()
            with zipfile.ZipFile(body, 'w') as archive:
                archive.writestr(f'nov{year % 100}pub.dat', b''.join(data))
            rows, _ = cps_reduce(body.getvalue(), year)
            income_rows = {r['group']: r for r in rows if r['state'] == 'AL' and r['dimension'] == 'income'}
            self.assertEqual(income_rows['Under $30,000']['positive_weight'], 1)
            self.assertEqual(income_rows['$30,000-$49,999']['nonvote_weight'], 1)
            self.assertEqual(income_rows['Income not supplied']['unknown_weight'], 1)
            self.assertEqual(income_rows['Income not supplied']['nonvote_weight'], 0)

    def test_unmatched_and_contradictory_reports_are_not_recorded_abstention(self):
        row = dict(TS_voterstatus='NA', TS_g2024='NA', votereg_post='2', CC24_401='5')
        self.assertEqual(conservative_ces_outcome(row, 2024), 'unknown')
        row.update(votereg_post='1', CC24_401='5')
        self.assertEqual(conservative_ces_outcome(row, 2024), 'unknown')
        row.update(CC24_401='1')
        self.assertEqual(conservative_ces_outcome(row, 2024), 'assumed_nonvote')
        row.update(TS_voterstatus='1', TS_g2024='7', CC24_401='5')
        self.assertEqual(conservative_ces_outcome(row, 2024), 'record_nonvote')

    def test_missing_history_bounds_keep_full_denominator(self):
        row = cell(2024, 'AL', 'a', 100, 40, 20)
        self.assertEqual(rate(row), .4)
        self.assertEqual(rate(row, 'classifiable-MAR'), .5)
        self.assertEqual(rate(row, 'upper-classification'), .6)
        self.assertIsNone(rate(cell(2024, 'AL', 'a', 100, 0, 100), 'classifiable-MAR'))

    def test_calibration_reconciles_and_preserves_odds_ratio(self):
        probabilities = calibrate([30, 70], [.2, .8], 51)
        self.assertAlmostEqual(30 * probabilities[0] + 70 * probabilities[1], 51)
        odds = [p / (1 - p) for p in probabilities]
        self.assertAlmostEqual(odds[1] / odds[0], 16)
        self.assertEqual(calibrate([1, 2], [.1, .9], 0), [0, 0])
        self.assertEqual(calibrate([1, 2], [.1, .9], 3), [1, 1])
        for target in (-1, 4, math.nan):
            with self.assertRaises(ValueError):
                calibrate([1, 2], [.1, .9], target)

    def test_support_screen_does_not_select_on_outcome_counts(self):
        rows = [cell(y, s, 'a', 100, 100 if y == 2022 else 50)
                for y in (2018, 2022) for s in ('AL', 'US')]
        predictions = backtest(rows, 2018, 2022)
        self.assertEqual(len(predictions), 5)
        self.assertTrue(all(r['common_support_screen'] for r in predictions))

    def test_selection_cannot_consume_2024_targets(self):
        rows = []
        for dimension in ('age', 'race', 'sex', 'education', 'income'):
            for year in (2018, 2022):
                for state in ('AL', 'AK', 'US'):
                    for group, yes in [('a', 30), ('b', 70)]:
                        rows.append(cell(year, state, group, 100, yes, dimension=dimension))
        selected = select_models(rows)
        adversarial = [dict(r, year=2024, positive_weight=99, nonvote_weight=1) for r in rows if r['year'] == 2022]
        self.assertEqual(select_models(rows + adversarial), selected)

    def test_partial_state_sum_is_not_promoted_to_national_group(self):
        base = dict(state='AL', dimension='religion', group='a', method='national',
                    unknown_rule='lower-classification', reference_n=100,
                    historical_post_or_CPS_n=80, assumed_group_population=1000,
                    conditional_ballots=300, conditional_pct=30,
                    aggregate_feasible_low_pct=0, aggregate_feasible_high_pct=100)
        complete, partial = country_allocations([base], {'AL', 'AK'})
        self.assertEqual(complete, [])
        self.assertEqual(partial[0]['state'], 'PARTIAL-US')
        self.assertEqual(partial[0]['missing_states'], 'AK')
        complete, partial = country_allocations([base, dict(base, state='AK')], {'AL', 'AK'})
        self.assertEqual(partial, [])
        self.assertEqual(complete[0]['conditional_ballots'], 600)
        self.assertEqual(complete[0]['conditional_pct'], 30)
        with self.assertRaises(ValueError):
            country_allocations([base, base], {'AL', 'AK'})


if __name__ == '__main__':
    unittest.main()
