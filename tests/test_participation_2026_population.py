import unittest
import os
from pathlib import Path
import io
import xml.etree.ElementTree as ET
import zipfile

from scripts.participation_2026_population import aggregate_age,population_controls,reference_shares,qualified_periods
from scripts.participation_2026_life_tables import survival_factor,read_table,NS


class Population2026Tests(unittest.TestCase):
    def row(self,age,**more):
        return dict(year=2024,month=11,state=1,age=age,person_type=2,citizenship=1,weight=10000,**more)

    def test_age_cohorts_include_new_adults_and_move_only_correct_boundaries(self):
        rows=[self.row(age) for age in (15,16,17,22,23,24,25,42,43,44,45,62,63,64,65,80,85)]
        cells,_=aggregate_age(rows,2024);lookup={(r['state'],r['age_shift_years'],r['group']):r['n'] for r in cells}
        self.assertEqual([lookup['AL',0,g] for g in ('18-24','25-44','45-64','65+')],[3,4,4,3])
        self.assertEqual([lookup['AL',2,g] for g in ('18-24','25-44','45-64','65+')],[3,4,4,5])
        self.assertEqual([lookup['US',2,g] for g in ('18-24','25-44','45-64','65+')],[3,4,4,5])

    def test_unknown_citizenship_forces_and_zero_weights_not_population(self):
        rows=[self.row(18),dict(self.row(18),citizenship=5),dict(self.row(18),citizenship=-1),
              dict(self.row(18),person_type=3),dict(self.row(18),weight=0)]
        result,_=aggregate_age(rows,2024)
        self.assertTrue(all(r['n']==1 and r['weight_units']==10000 for r in result))
        with self.assertRaises(ValueError):aggregate_age([dict(self.row(18),year=2026)],2024)

    def test_sample_zero_gets_explicit_national_reference_not_zero_population(self):
        index={}
        for i,group in enumerate(('18-24','25-44','45-64','65+')):
            index[2024,'US',2,group]=dict(n=100,weight_units=1000)
            if i:index[2024,'AL',2,group]=dict(n=10,weight_units=100)
        shares=reference_shares(index,2024,'AL',2)
        self.assertGreater(shares[0],0)
        self.assertAlmostEqual(sum(shares),1)

    def test_national_eligibility_discrepancy_is_not_repaired_with_overseas(self):
        class Model:
            states=['AL','DC']
            index={('CPS',2024,s,'overall','All'):dict(weight=100) for s in states}
        uf=dict(rows=[dict(state_code=s,year=2026,vep=n,vap=n+10,ballots=60,numeric=dict(ELIGIBLE_OVERSEAS=110,NONCITIZEN_PCT=0,INELIGIBLE_FELONS_TOTAL=10))
                      for s,n in [('AL',120),('DC',180),('US',400)]])
        _,control=population_controls(uf,Model())
        self.assertEqual(control['native_US_minus_state_sum'],100)
        self.assertEqual(control['remaining_difference_after_overseas'],-10)
        self.assertFalse(control['overseas_allocated_to_states_or_groups'])

    def test_topcodes_use_interval_and_open_tail_not_fake_exact_ages(self):
        rows=[dict(age=a,Lx=100-a/2,Tx=10000-a*90) for a in range(101)]
        self.assertAlmostEqual(survival_factor(79,rows),rows[81]['Lx']/rows[79]['Lx'])
        self.assertAlmostEqual(survival_factor(80,rows),sum(r['Lx'] for r in rows[82:87])/sum(r['Lx'] for r in rows[80:85]))
        self.assertAlmostEqual(survival_factor(85,rows),rows[87]['Tx']/rows[85]['Tx'])
        self.assertNotEqual(survival_factor(85,rows),rows[87]['Lx']/rows[85]['Lx'])
        with self.assertRaises(ValueError):survival_factor(83,rows)

    def test_future_release_or_mislabeled_period_is_refused(self):
        controls=[dict(target_year=t,period_year=p,published_date=d,target_election_date=e) for t,p,d,e in
                  [(2020,2017,'2019-06-24','2020-11-03'),(2022,2020,'2022-08-08','2022-11-08'),
                   (2024,2021,'2023-11-07','2024-11-05'),(2026,2024,'2026-08-25','2026-11-03')]]
        reference=[dict(target_year=2022,CDC_period_year=2020)]
        self.assertEqual(qualified_periods(controls,reference)[2022],2020)
        with self.assertRaises(ValueError):qualified_periods(controls,[dict(target_year=2022,CDC_period_year=2019)])
        controls[1]=dict(controls[1],published_date='2023-01-01')
        with self.assertRaises(ValueError):qualified_periods(controls,reference)

    def test_real_native_table_wrong_year_and_swapped_roles_are_refused(self):
        root=os.environ.get('CPS2026_LIFE_TABLE_INPUTS')
        if not root:self.skipTest('Set CPS2026_LIFE_TABLE_INPUTS to qualified aggregate inputs')
        body=(Path(root)/'CDC-life-table-2024-Table01.xlsx').read_bytes()
        self.assertEqual(len(read_table(body,2024)),101)
        with self.assertRaises(ValueError):read_table(body,2023)
        with zipfile.ZipFile(io.BytesIO(body)) as archive:
            members={n:archive.read(n) for n in archive.namelist()}
        name=next(n for n in members if n.startswith('xl/worksheets/') and n.endswith('.xml'))
        doc=ET.fromstring(members[name]);cells={c.attrib['r']:c for c in doc.findall('.//x:c',NS)}
        first=cells['B3'].find('x:v',NS);second=cells['C3'].find('x:v',NS);first.text,second.text=second.text,first.text
        members[name]=ET.tostring(doc);output=io.BytesIO()
        with zipfile.ZipFile(output,'w') as archive:
            for name,value in members.items():archive.writestr(name,value)
        with self.assertRaises(ValueError):read_table(output.getvalue(),2024)


if __name__=='__main__':unittest.main()
