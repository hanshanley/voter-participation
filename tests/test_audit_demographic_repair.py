import math
import unittest

from scripts.audit_demographic_repair import corrected_decisions, historical, prior, probability, score, solve


def cell(year, state, group, n, yes, unknown=0):
    return dict(source='CPS', year=year, state=state, dimension='age', group=group,
                n=n, weight=n, weight_squared=n, positive_weight=yes,
                unknown_weight=unknown, nonvote_weight=n-yes-unknown,
                reference_n=n, reference_weight=n)


class AuditDemographicRepairTests(unittest.TestCase):
    def test_independent_odds_solver_not_linear_probability_scaling(self):
        fitted=solve([20,80],[.2,.7],50)
        self.assertAlmostEqual(20*fitted[0]+80*fitted[1],50)
        self.assertAlmostEqual((fitted[1]/(1-fitted[1]))/(fitted[0]/(1-fitted[0])),(7/3)/.25)
        self.assertEqual(solve([20,80],[0,1],0),[0,0])
        self.assertEqual(solve([20,80],[0,1],100),[1,1])
        for value in [-1,101,math.nan]:
            with self.assertRaises(ValueError):solve([20,80],[.2,.7],value)

    def test_unknowns_remain_in_full_denominator(self):
        row=cell(2022,'AL','a',100,40,20)
        self.assertEqual(probability(row),.4)
        self.assertEqual(probability(row,'MAR'),.5)
        self.assertEqual(probability(row,1),.6)
        self.assertIsNone(probability(cell(2022,'AL','a',100,0,100),'MAR'))

    def test_raw_support_and_effective_support_are_distinct(self):
        local=cell(2022,'AL','a',100,10)
        local['weight_squared']=10000
        national=cell(2022,'US','a',100,90)
        self.assertGreater(prior(local,national,'pooled-25'),prior(local,national,'raw-pooled-25'))
        self.assertEqual(prior(None,national,'local'),.9)

    def test_lagged_composition_is_not_target_composition(self):
        rows=[]
        for year in (2018,2020,2022,2024):
            for state in ('AL','US'):
                sizes=(100,100) if year<2024 else (100,300)
                for group,n,p in [('a',sizes[0],.2),('b',sizes[1],.8)]:
                    rows.append(cell(year,state,group,n,int(n*p)))
        predictions=historical(rows)
        local=[r for r in predictions if r['prior_year']==2022 and r['target_year']==2024 and r['method']=='local' and r['group']=='a']
        actual={r['composition']:r['predicted_pct'] for r in local}
        self.assertAlmostEqual(actual['target-supplied'],20)
        self.assertNotAlmostEqual(actual['lagged-reference25'],20)

    def test_score_distinguishes_state_macro_cell_and_population_losses(self):
        rows=[]
        for state,group,n,weight,error in [('AL','a',100,1,1),('AL','b',100,1,3),('AK','a',100,98,10)]:
            rows.append(dict(source='CPS',prior_year=2022,target_year=2024,state=state,dimension='age',
                             group=group,composition='target-supplied',method='local',target_n=n,
                             target_source_weight=weight,error_pp=error,absolute_error_pp=error))
        metrics=next(r for r in score(rows) if r['screen']==100)
        self.assertEqual(metrics['state_macro_MAE_pp'],6)
        self.assertAlmostEqual(metrics['cell_MAE_pp'],14/3)
        self.assertAlmostEqual(metrics['source_population_weighted_MAE_pp'],9.84)
        self.assertEqual(metrics['single_supported_group_states'],1)

    def test_total_n_support_screen_does_not_require_positive_no_counts(self):
        row=dict(source='CPS',prior_year=2022,target_year=2024,state='AL',dimension='age',group='a',
                 composition='target-supplied',method='local',target_n=100,target_source_weight=100,
                 error_pp=0,absolute_error_pp=0)
        self.assertEqual([r['screen'] for r in score([row])],[1,30,100])

    def test_corrected_decision_flags_incomplete_partition_without_changing_estimate(self):
        rows=[dict(cell(y,s,'a',100,50),source='CES-common',dimension='religion')
              for y in (2022,2024) for s in ('AL','US')]
        source={'results/complete-2026-selected-and-ranges.csv':[
            dict(state='AL',dimension='religion',group='a',conditional_pct='45',
                 selected_assumption_min_pct='40',selected_assumption_max_pct='50',
                 aggregate_feasible_low_pct='0',aggregate_feasible_high_pct='100')]}
        coverage=[dict(state='AL',dimension='religion',sample_zero_reference_groups=1)]
        result=corrected_decisions(rows,source,coverage,{})[0]
        self.assertFalse(result['complete_reference_partition'])
        self.assertTrue(result['model_reference_assigns_zero_share_to_source_sample_zero_groups'])
        self.assertEqual(result['conditional_pct'],45)
        self.assertEqual(result['source_2022_prior_n'],100)
        self.assertFalse(result['measured_2026_population_turnout_qualified'])


if __name__=='__main__':unittest.main()
