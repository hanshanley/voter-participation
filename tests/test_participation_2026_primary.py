import unittest

from scripts.participation_2026_primary import current_religion, explicit_target


class Participation2026Tests(unittest.TestCase):
    def rows(self):
        return [dict(state=s,dimension='religion',group=g,assumed_group_population=100 if s=='AL' else 900,
                     conditional_ballots=20 if s=='AL' else 100)
                for s in ('AL','DC') for g in ('Roman Catholic','Jewish','Atheist','Agnostic','Nothing in particular')]

    def table(self,state='AL',pct=20):
        return dict(state_code=state,race_type='GG',question_id=264,election_date='2026-11-03',population='all_voters_source_subset',within_group_turnout=False,
                    source=dict(native_timestamp='2026-11-04T00:00:00Z',source_url='https://example.test/2026.json',original_sha256='a'*64),
                    answers=[dict(label='Catholic',native_percent=pct,supplied=True),dict(label='Jewish',native_percent=3,supplied=True),dict(label='No religious affiliation',native_percent=27,supplied=True)])

    def test_explicit_target_does_not_change_model_percentage(self):
        row=dict(state='US',conditional_pct='27.7962',reference_year='2024',prior_anchor='2022')
        result=explicit_target([row])[0]
        self.assertEqual(result['election_year'],2026)
        self.assertEqual(result['election_date'],'2026-11-03')
        for key in row:self.assertEqual(result[key],row[key])

    def test_national_poll_excludes_DC_in_both_numerator_and_denominator(self):
        result=current_religion(self.rows(),[self.table('US')],dict(AL=100,DC=500))[0]
        self.assertEqual(result['state_code'],'US50')
        self.assertEqual(result['UF_2026_ballot_benchmark'],100)
        self.assertEqual(result['assumed_group_population'],100)
        self.assertEqual(result['poll_scaled_conditional_rate_pct'],20)

    def test_offices_are_retained_not_averaged_or_counted_as_independent(self):
        first=self.table();second=dict(first,race_type='SG')
        result=current_religion(self.rows(),[first,second],dict(AL=100,DC=500))
        self.assertEqual(len(result),6)
        self.assertTrue(all(r['same_study_offices_not_independent'] for r in result))
        with self.assertRaises(ValueError):current_religion(self.rows(),[first,first],dict(AL=100,DC=500))

    def test_infeasible_poll_scaled_rate_not_clipped_to_100(self):
        result=current_religion(self.rows(),[self.table(pct=90)],dict(AL=1000,DC=500))[0]
        self.assertEqual(result['raw_poll_scaled_conditional_rate_pct'],900)
        self.assertIsNone(result['poll_scaled_conditional_rate_pct'])

    def test_rounded_source_zero_not_confirmed_zero_or_missing(self):
        result=current_religion(self.rows(),[self.table(pct=0)],dict(AL=100,DC=500))[0]
        self.assertEqual(result['source_voter_composition_pct'],0)
        self.assertTrue(result['native_rounded_zero_not_confirmed_zero'])
        self.assertGreater(result['rounding_only_raw_high_pct'],0)
        self.assertFalse(result['measured_within_group_turnout'])

    def test_wrong_election_refused_and_missing_state_not_filled(self):
        source=self.table()
        with self.assertRaises(ValueError):current_religion(self.rows(),[dict(source,election_date='2024-11-05')],dict(AL=100,DC=500))
        result=current_religion(self.rows(),[source],dict(AL=100,DC=500))
        self.assertEqual({r['state_code'] for r in result},{'AL'})

    def test_composite_no_affiliation_and_unshown_mass_not_renormalized(self):
        result=current_religion(self.rows(),[self.table()],dict(AL=100,DC=500))[-1]
        self.assertEqual(result['assumed_group_population'],300)
        self.assertEqual(result['source_voter_composition_pct'],27)
        self.assertEqual(result['poll_scaled_conditional_rate_pct'],9)
        self.assertEqual(result['source_unshown_or_rounding_difference_pp'],50)

    def test_suppressed_share_remains_unavailable_and_invalid_sources_refused(self):
        table=self.table();table['answers'][0].update(supplied=False,native_percent=None)
        result=current_religion(self.rows(),[table],dict(AL=100,DC=500))[0]
        self.assertIsNone(result['source_voter_composition_pct'])
        self.assertIsNone(result['poll_scaled_conditional_rate_pct'])
        self.assertIsNone(result['rounding_only_raw_low_pct'])
        for value in (True,float('nan'),101,-1):
            with self.subTest(value=value),self.assertRaises(ValueError):
                current_religion(self.rows(),[self.table(pct=value)],dict(AL=100,DC=500))


if __name__=='__main__':unittest.main()
