import unittest

from scripts.all_state_group_pooling import Model, backtests, probability, select


def cell(year,state,dimension,group,n,yes):
    return dict(source='CES-common' if dimension=='religion' else 'CPS',year=year,state=state,dimension=dimension,
                group=group,n=n,weight=n,weight_squared=n,positive_weight=yes,nonvote_weight=n-yes,
                unknown_weight=0,reference_n=n,reference_weight=n)


class AllStateGroupPoolingTests(unittest.TestCase):
    def test_reference_sample_zero_borrows_without_becoming_observed(self):
        rows=[cell(2024,'US','religion','a',100,50),cell(2024,'US','religion','b',100,50),cell(2024,'AL','religion','a',100,50)]
        model=Model(rows);shares,weight=model.shares(2024,'AL','religion',25)
        self.assertAlmostEqual(sum(shares),1)
        self.assertAlmostEqual(shares[1],.1)
        self.assertEqual(weight,.2)
        self.assertIsNone(model.get(2024,'AL','religion','b'))
        with self.assertRaises(ValueError):model.shares(2024,'AL','religion',0)

    def test_anchor_prefers_same_type_and_refuses_target_or_future(self):
        model=Model([cell(y,'US','age','a',100,50) for y in (2018,2020,2022,2024)])
        self.assertEqual(model.anchor(2024,'age'),2020)
        self.assertEqual(model.anchor(2026,'age'),2022)
        self.assertEqual(model.method_anchor(2026,'age','latest-pooled500'),2024)
        self.assertEqual(model.method_anchor(2024,'age','latest-local'),2022)
        with self.assertRaises(ValueError):model.anchor(2024,'age',2024)

    def test_temporal_prior_cannot_read_target_or_future_outcomes(self):
        rows=[cell(y,s,'age','a',100,40 if s=='AL' else 50) for y in (2018,2020,2022) for s in ('AL','US')]
        baseline=Model(rows).prior(2024,'AL','age','a','temporal-100-h4')
        hostile=[cell(y,s,'age','a',100,100) for y in (2024,2026) for s in ('AL','US')]
        self.assertEqual(Model(rows+hostile).prior(2024,'AL','age','a','temporal-100-h4'),baseline)

    def test_zero_local_history_uses_national_prior_not_zero_turnout(self):
        model=Model([cell(y,'US','religion','a',100,70) for y in (2022,2024)])
        p,n,weight=model.prior(2026,'AL','religion','a','temporal-100-h4')
        self.assertAlmostEqual(p,.7);self.assertEqual(n,0);self.assertEqual(weight,0)

    def test_unknown_outcomes_not_silently_removed_or_declared_nonvoting(self):
        row=dict(cell(2022,'AL','age','a',100,40),unknown_weight=20,nonvote_weight=40)
        self.assertEqual(probability(row),.4)
        self.assertEqual(probability(row,'MAR'),.5)
        self.assertEqual(probability(row,1),.6)
        with self.assertRaises(ValueError):probability(row,1.1)

    def test_selection_cannot_choose_using_2024_losses(self):
        from scripts.all_state_group_pooling import CANDIDATES
        rows=[dict(dimension=d,method=m,target_year=y,composition='lagged-reference25',screen=100,
                   state_macro_MAE_pp=1 if m=='national' else 2)
              for d in ('age','race','sex','education','income') for m in CANDIDATES for y in (2020,2022)]
        chosen,_=select(rows)
        adversarial=[dict(r,target_year=2024,state_macro_MAE_pp=100 if r['method']=='national' else 0) for r in rows]
        self.assertEqual(select(rows+adversarial)[0],chosen)

    def test_near_boundary_backtest_keeps_calibrated_probabilities(self):
        rows=[]
        for dimension in ('age','race','sex','education','income'):
            for year in (2018,2020,2022,2024):
                for group in ('a','b'):
                    rows.append(cell(year,'US',dimension,group,1000,500))
                    yes=(100 if group=='a' else 1) if year==2018 else 80
                    rows.append(cell(year,'AL',dimension,group,100,yes))
        result=[r for r in backtests(Model(rows)) if r['target_year']==2020 and r['dimension']=='age'
                and r['composition']=='target-supplied' and r['method']=='latest-local']
        self.assertAlmostEqual(sum(r['predicted_pct'] for r in result),160,places=8)

    def frame_archive(self,directory,ballots=40):
        import json,zipfile
        from pathlib import Path
        path=Path(directory)/'original.zip'
        rows=[dict(state_code='AL',year=2026,vep=200.,ballots=ballots),dict(state_code='US',year=2026,vep=210.,ballots=ballots)]
        with zipfile.ZipFile(path,'w') as archive:archive.writestr('inputs/UF-original-qualified-frame.json',json.dumps(dict(rows=rows)))
        return path

    def test_2026_frame_is_the_same_source_as_the_ballot_benchmark(self):
        import tempfile
        from scripts.all_state_group_pooling import FRAMES,population_frames
        model=Model([cell(2024,'AL','overall','All',100,60)])
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(population_frames(self.frame_archive(directory),model,{'AL':40}),{'AL':200.})
            self.assertEqual(population_frames(self.frame_archive(directory),model,{'AL':40},FRAMES[1]),{'AL':100})
            with self.assertRaises(ValueError):population_frames(self.frame_archive(directory,ballots=41),model,{'AL':40})
            with self.assertRaises(ValueError):population_frames(self.frame_archive(directory),model,{'AL':40},'unknown')

    def test_thin_and_nonresponse_rows_keep_modeled_values_but_are_not_reported(self):
        from scripts.all_state_group_pooling import envelopes,evidence_tier
        self.assertEqual(evidence_tier('age','a',100,250),'historically_scored_support')
        self.assertEqual(evidence_tier('age','a',250,30),'limited_state_evidence')
        self.assertEqual(evidence_tier('age','a',29,250),'insufficient_state_evidence_national_pattern')
        self.assertEqual(evidence_tier('religion','Religion not supplied',9999,9999),'item_nonresponse_not_population_group')
        def row(group,cases,pct):
            return dict(state='AL',dimension='religion',group=group,case='selected-reference',reference_cases=cases,
                        prior_anchor_cases=cases,reference_sample_zero=cases==0,assumed_group_population=50.,conditional_pct=pct)
        rows=envelopes([row('a',150,30.),row('b',5,50.),row('Religion not supplied',150,40.)],None,{'AL':60},{'AL':200.})
        reported={r['group']:r['reported_state_estimate_pct'] for r in rows}
        self.assertEqual(reported,{'a':30.,'b':None,'Religion not supplied':None})
        self.assertEqual({r['group']:r['conditional_pct'] for r in rows},{'a':30.,'b':50.,'Religion not supplied':40.})
        self.assertTrue(all(r['population_frame_total']==200. for r in rows))
        self.assertEqual(rows[0]['exact_conditional_feasible_low_pct'],0)
        self.assertEqual(rows[0]['exact_conditional_feasible_high_pct'],100)
        tight=envelopes([row('a',150,90.)],None,{'AL':190},{'AL':200.})[0]
        self.assertEqual(tight['exact_conditional_feasible_low_pct'],80)


if __name__=='__main__':unittest.main()
