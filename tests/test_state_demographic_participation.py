import copy
from pathlib import Path
import unittest
from unittest.mock import patch

from scripts.state_demographic_participation import (
    arkansas_rows, ratio, SC_COLUMNS, south_carolina_absentee_rows,
    verify_louisiana_originals,
)


class StateDemographicParticipationTests(unittest.TestCase):
    def test_zero_stock_and_native_rounding(self):
        self.assertIsNone(ratio(0, 0, '0.00'))
        self.assertEqual(ratio(1, 160, '0.63'), 0.625)
        for values in ((1, 160, '0.62'), (1, 0, '0.00'), (False, 1, '0.00')):
            with self.subTest(values=values), self.assertRaises(ValueError):
                ratio(*values)

    def test_louisiana_physical_identity_not_just_equal_counts(self):
        original = Path(__file__).parent / 'fixtures/louisiana-native/2026_1103_par.xlsx'
        if not original.exists():
            original = Path(__file__).resolve().parents[2] / 'inputs/originals/2026_1103_par.xlsx'
        row = dict(source_sha256='f10cbfd1af4bec0b3647ac70db5025281431fc2963a37b79ff63b074e437dfff',
                   sheet='Sheet1', level='precinct', native_id='PAR 01 W 01 P 01', identity_row=14,
                   participation_row=15, percentage_row=16, native_column='E',
                   registered_stock=1239, participants=553, native_printed_fraction_pct='44.63')
        self.assertEqual(verify_louisiana_originals([row], [original])['group_rows'], 1)
        row['native_id'] = 'PAR 01 W 01 P 02'
        with self.assertRaisesRegex(ValueError, 'identity'):
            verify_louisiana_originals([row], [original])

    def test_absentee_return_is_not_turnout_and_blanks_stay_missing(self):
        labels = ('ALL', 'Black/AA', 'White', 'Asian', 'Hispanic', 'Native American', 'Multiple', 'Other', 'Unknown')
        sheets = {}
        for number, label in enumerate(labels):
            cells = {'B2': 'Absentee Statistics for Election By Race',
                     'B4': '22596 Statewide General Election; Election Date: 11/3/2026',
                     'B6': 'Race ' + label, 'B10': 'County', 'E8': 'Total', 'M8': 'Non-UOCAVA', 'U8': 'UOCAVA'}
            for i, area in enumerate([*(f'{i:02}-AREA{i}' for i in range(1, 47)), 'Total'], 11):
                cells['B' + str(i)] = area
                for columns in SC_COLUMNS.values():
                    for column in columns:
                        cells[column + str(i)] = '0'
            cells['L11'] = None
            sheets[str(number)] = cells
        with patch('scripts.state_demographic_participation.xlsx_cells', return_value=sheets):
            rows = south_carolina_absentee_rows(None)
        selected = next(r for r in rows if r['native_race'] == 'White' and r['workbook_cell'] == 'L11')
        self.assertIsNone(selected['count'])
        self.assertIsNone(selected['group_turnout_pct'])
        self.assertFalse(selected['accepted_or_counted_ballot_qualified'])
        self.assertTrue(any(r['count'] == 0 for r in rows))
        sheets['0']['L12'] = '1'
        with patch('scripts.state_demographic_participation.xlsx_cells', return_value=sheets):
            with self.assertRaises(ValueError):
                south_carolina_absentee_rows(None)

    def test_historical_counts_never_use_current_registration(self):
        scopes = ['state', *(f'c:{i}' for i in range(75))]
        facts = dict(contract='participation.selected_public_AR_early_counts.v1', counties=list(map(str, range(75))),
                     dimensions=[dict(k='age', labels=['Young', 'Old']), dict(k='sex', labels=['Listed', 'Not listed'])],
                     days={y: [y + '-11-01'] for y in ('2022', '2024', '2026')},
                     cycles={}, current_2026_registration={}, separate_whole_registration_controls={y: 2000 for y in ('2022', '2024', '2026')},
                     native_updated='2026-11-03T10:23-06:00', original_sha256='a'*64)
        for year in facts['days']:
            facts['cycles'][year] = {area: dict(all=[[3, 0]], age=[[1, 1]], sex=[[1, 1]]) for area in scopes}
            facts['cycles'][year]['state'] = dict(all=[[225, 0]], age=[[75, 75]], sex=[[75, 75]])
        facts['current_2026_registration'] = {area: dict(all=1000, age=[500, 500], sex=[900, 100]) for area in scopes}
        rows, controls = arkansas_rows(facts)
        self.assertTrue(all(r['reported_2026_october_group_stock'] is None for r in rows if r['election_year'] != 2026))
        self.assertTrue(all(r['diagnostic_early_count_over_stock_pct'] is None for r in rows if r['election_year'] != 2026))
        self.assertEqual(next(c for c in controls if c['area'] == 'state')['unassigned_count_difference'], 75)
        self.assertTrue(all(not r['matched_population_group_turnout_qualified'] for r in rows))
        changed = copy.deepcopy(facts)
        changed['cycles']['2026']['c:0']['age'][0][0] += 1
        with self.assertRaisesRegex(ValueError, 'county demographic'):
            arkansas_rows(changed)


if __name__ == '__main__':
    unittest.main()
