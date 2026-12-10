import unittest

from scripts.audit_nationwide_demographics import allocate, composition, prior, scores, source_rate


def row(group,yes,no,unknown,n=100):
    return dict(year=2022,state_code='AL',dimension='age',group_code=group,
                yes=yes,no=no,unknown=unknown,total=yes+no+unknown,source_cases=n)


class StatisticalAuditTests(unittest.TestCase):
    def test_exact_aggregate_fit_cannot_identify_group_rates(self):
        population=[400,600]
        first=allocate(population,[.2,.8],500)
        equal=allocate(population,[.5,.5],500)
        reverse=allocate(population,[.8,.2],500)
        for values in (first,equal,reverse):
            self.assertAlmostEqual(sum(values),500)
            self.assertTrue(all(0<=v<=n for v,n in zip(values,population)))
        self.assertLess(first[0],equal[0]);self.assertGreater(reverse[0],equal[0])

    def test_unknown_assignment_and_within_group_MAR_are_distinct(self):
        high,low=row('A',40,10,50),row('B',10,40,50)
        self.assertEqual(source_rate(high,0),.4)
        self.assertEqual(source_rate(low,0),.1)
        self.assertEqual(source_rate(high,'MAR'),.8)
        self.assertEqual(source_rate(low,'MAR'),.2)
        self.assertNotEqual(source_rate(high,'MAR')-source_rate(high,0),
                            source_rate(low,'MAR')-source_rate(low,0))

    def test_differential_unknowns_change_rates_while_preserving_total(self):
        local=[row('A',20,30,50),row('B',20,30,50)]
        high=allocate([100,100],prior(local,local,unknown={'A':1,'B':0}),100)
        low=allocate([100,100],prior(local,local,unknown={'A':0,'B':1}),100)
        self.assertGreater(high[0]-low[0],40)
        self.assertAlmostEqual(sum(high),sum(low))

    def test_effective_n_changes_borrowing_not_source_rate(self):
        local=[row('A',10,90,0,n=1000)];country=[row('A',50,50,0,n=2000)]
        first=prior(local,country)
        effective=prior(local,country,effective_n={(2022,'AL','age','A'):10})
        self.assertGreater(effective[0],first[0])

    def test_composition_smoothing_differs_from_oracle_reference(self):
        local=[row('A',50,50,0,n=100),row('B',0,0,0,n=0)]
        country=[row('A',50,50,0),row('B',50,50,0)]
        actual=composition(local,country)
        self.assertAlmostEqual(sum(actual),1)
        self.assertGreater(actual[1],0)
        self.assertNotEqual(actual,[1,0])

    def test_error_reporting_exposes_outcome_selected_screen(self):
        base=dict(dimension='religion',prior_year=2022,target_year=2024,method='test',
                  target_source_weight=100,target_n=100)
        rows=[dict(base,state_code='AL',error_pp=1,published_source_screen=True),
              dict(base,state_code='AK',error_pp=20,published_source_screen=False)]
        output={r['screen']:r for r in scores(rows)}
        self.assertEqual(output['published_source_screen']['cells'],1)
        self.assertEqual(output['target_n100']['cells'],2)
        self.assertEqual(output['all_positive_targets']['MAE_pp'],10.5)
        self.assertEqual(output['published_source_screen']['MAE_pp'],1)


if __name__=='__main__':
    unittest.main()
