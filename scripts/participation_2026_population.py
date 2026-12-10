"""Compare2026population-frame and two-year age-reference assumptions without refitting."""

import argparse
from collections import Counter,defaultdict
import csv
from decimal import Decimal
import hashlib
import io
import json
import math
from pathlib import Path
import statistics
import zipfile

from scripts.all_state_group_pooling import Model,logistic,logit
from scripts.demographic_repair_sources import STATE_CODES
from scripts.repaired_demographic_participation import calibrate
from scripts.participation_2026_life_tables import survival_factor

PRIMARY_SHA='97dd629ec17850bf9e3837dd2a5b4bcf5eca89a88abd15758d17c3963f6c6e7e'
AGES=('18-24','25-44','45-64','65+')
FIELDS={'month':(16,17),'year':(18,21),'state':(93,94),'age':(122,123),
        'person_type':(161,162),'citizenship':(172,173),'weight':(613,622)}


def encoded(value):return (json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()


def csv_body(rows):
    stream=io.StringIO(newline='');writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader();writer.writerows(rows);return stream.getvalue().encode()


def age_group(age):
    if age<18:raise ValueError('Not an adult in target reference')
    return AGES[0] if age<25 else AGES[1] if age<45 else AGES[2] if age<65 else AGES[3]


def aggregate_age(rows,year,survival=None):
    cells=defaultdict(Counter);audit=Counter()
    factors={age:survival_factor(age,survival) for age in [*range(16,81),85]} if survival is not None else None
    for row in rows:
        audit['source_records']+=1
        if row['year']!=year or row['month']!=11:raise ValueError('Wrong source month/year')
        if row['age']<16 or row['person_type']!=2 or row['citizenship'] not in (1,2,3,4):continue
        if row['weight']<0 or row['age']>85:raise ValueError('Invalid native age/weight')
        if row['weight']==0:continue
        state=STATE_CODES[f"{row['state']:02d}"]
        for shift in (0,2):
            if row['age']+shift<18:continue
            group=age_group(row['age']+shift)
            for scope in (state,'US'):
                weight=row['weight']*(factors[row['age']] if factors is not None and shift==2 else 1)
                cell=cells[scope,shift,group];cell['n']+=1;cell['weight_units']+=weight
    result=[]
    for (state,shift,group),cell in sorted(cells.items()):
        result.append(dict(source_year=year,target_year=year+2,state=state,age_shift_years=shift,group=group,**cell))
    return result,dict(audit)


def native_age_reference(body,year,survival=None):
    if year not in (2018,2020,2022,2024):raise ValueError('Unqualified CPS source year')
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        if archive.namelist()!=[f'nov{year%100}pub.dat']:raise ValueError('Unexpected native original')
        def records():
            with archive.open(archive.namelist()[0]) as stream:
                for line in stream:
                    line=line.rstrip(b'\r\n')
                    if len(line)!=(1018 if year<2022 else 1020):raise ValueError('Unqualified native width')
                    yield {name:int(line[a-1:b]) for name,(a,b) in FIELDS.items()}
        return aggregate_age(records(),year,survival)


def reference_shares(index,year,state,shift,strength=25):
    local=[index.get((year,state,shift,g),{'n':0,'weight_units':0}) for g in AGES]
    national=[index[year,'US',shift,g] for g in AGES]
    count=sum(r['n'] for r in local);whole=sum(r['weight_units'] for r in local);total=sum(r['weight_units'] for r in national)
    if whole<=0 or any(r['weight_units']<=0 for r in national):raise ValueError('Missing age reference frame')
    shares=[(count*r['weight_units']/whole+strength*n['weight_units']/total)/(count+strength) for r,n in zip(local,national)]
    if not math.isclose(sum(shares),1,abs_tol=1e-12):raise ValueError('Incomplete age partition')
    return shares


def qualified_periods(controls,references):
    periods={int(r['target_year']):r['period_year'] for r in controls}
    if (len(controls)!=4 or set(periods)!={2020,2022,2024,2026}
            or any(r['published_date']>=r['target_election_date'] or not r['target_election_date'].startswith(str(r['target_year'])) for r in controls)):
        raise ValueError('Unqualified life-table release timing')
    for row in references:
        if int(row['CDC_period_year'])!=periods[row['target_year']]:raise ValueError('Reference mortality period differs from its source label')
    return periods


def population_controls(uf,model):
    native={r['state_code']:r for r in uf['rows']}
    if set(native)!={'US',*model.states} or any(native[s]['year']!=2026 or native[s]['vep']<=0 for s in native):
        raise ValueError('Incomplete2026eligible-population input')
    rows=[]
    for state in model.states:
        old=model.index['CPS',2024,state,'overall','All']['weight'];new=native[state]['vep']
        rows.append(dict(state=state,source_year=2026,old_CPS2024_civilian_citizen_population=old,
                         UF2026_state_VEP=new,population_scale_ratio=new/old,ballots=native[state]['ballots'],
                         population_qualification='UF_estimated_eligible_population_not_registration',group_eligibility_qualified=False))
    total=sum(r['UF2026_state_VEP'] for r in rows);reported=native['US']['vep'];overseas=native['US']['numeric']['ELIGIBLE_OVERSEAS']
    control=dict(state_sum_VEP=total,native_US_VEP=reported,native_US_minus_state_sum=reported-total,
                 native_US_eligible_overseas=overseas,remaining_difference_after_overseas=reported-total-overseas,
                 overseas_allocated_to_states_or_groups=False,ballots=sum(r['ballots'] for r in rows),
                 native_US_overall_rate_pct=100*native['US']['ballots']/reported,state_sum_frame_overall_rate_pct=100*sum(r['ballots'] for r in rows)/total)
    def nc(r):return Decimal(str(r['vap']))*Decimal(str(r['numeric']['NONCITIZEN_PCT']))/100
    felon_difference=native['US']['numeric']['INELIGIBLE_FELONS_TOTAL']-sum(native[s]['numeric']['INELIGIBLE_FELONS_TOTAL'] for s in model.states)
    noncitizen_difference=sum(nc(native[s]) for s in model.states)-nc(native['US'])
    component_gap=Decimal(overseas)-Decimal(felon_difference)+noncitizen_difference
    control.update(national_minus_state_felon_estimates=felon_difference,
                   state_minus_national_implied_noncitizen_mass=str(noncitizen_difference),
                   source_rounding_remainder_in_component_account=str(Decimal(reported-total)-component_gap),
                   why_source_component_aggregates_differ_qualified=False)
    return rows,control


def historical(model,index,survival_index=None,periods=None):
    rows=[]
    for before,after in ((2018,2020),(2020,2022),(2022,2024)):
        for state in model.states:
            whole=model.index['CPS',after,state,'overall','All']['weight']
            ballots=sum(model.get(after,state,'age',g)['positive_weight'] for g in AGES)
            for method in ('national','temporal-2000-h4'):
                prior=[logistic(logit(model.prior(after,state,'age',g,method)[0])) for g in AGES]
                for shift,survived in ((0,False),(2,False),(2,True)) if survival_index else ((0,False),(2,False)):
                    shares=reference_shares(survival_index if survived else index,before,state,shift);populations=[whole*s for s in shares]
                    fitted=calibrate(populations,prior,ballots)
                    for group,share,p in zip(AGES,shares,fitted):
                        target=model.get(after,state,'age',group);observed=100*target['positive_weight']/target['weight']
                        actual_share=target['reference_weight']/whole
                        rows.append(dict(source_year=before,target_year=after,state=state,group=group,method=method,
                                         age_shift_years=shift,survival_adjusted=survived,CDC_period_year=periods[after] if survived else None,
                                         target_source_n=target['n'],supplied_target_total_population=whole,
                                         predicted_group_share_pct=100*share,target_group_share_pct=100*actual_share,
                                         absolute_share_error_pp=100*abs(share-actual_share),predicted_participation_pct=100*p,
                                         target_source_participation_pct=observed,absolute_participation_error_pp=abs(100*p-observed),
                                         exploratory_already_seen_target=True))
    scores=[]
    for after in (2020,2022,2024):
        for method in ('national','temporal-2000-h4'):
            for shift,survived in ((0,False),(2,False),(2,True)) if survival_index else ((0,False),(2,False)):
                for screen in (0,100):
                    subset=[r for r in rows if r['target_year']==after and r['method']==method and r['age_shift_years']==shift and r['survival_adjusted']==survived and r['target_source_n']>=screen]
                    by_state=defaultdict(list)
                    for row in subset:by_state[row['state']].append(row)
                    scores.append(dict(target_year=after,method=method,age_shift_years=shift,survival_adjusted=survived,minimum_target_n=screen,
                                       cells=len(subset),states=len({r['state'] for r in subset}),
                                       mean_absolute_share_error_pp=statistics.mean(r['absolute_share_error_pp'] for r in subset),
                                       mean_absolute_participation_error_pp=statistics.mean(r['absolute_participation_error_pp'] for r in subset),
                                       state_macro_share_MAE_pp=statistics.mean(statistics.mean(r['absolute_share_error_pp'] for r in parts) for parts in by_state.values()),
                                       state_macro_participation_MAE_pp=statistics.mean(statistics.mean(r['absolute_participation_error_pp'] for r in parts) for parts in by_state.values()),
                                       supplied_target_total_not_forecast=True,exploratory_not_confirmatory=True))
    return rows,scores


def alternatives(model,baseline,uf,index,survival_index=None):
    native={r['state_code']:r for r in uf['rows']};grouped=defaultdict(list)
    for row in baseline:
        if row['state']!='US':grouped[row['state'],row['dimension']].append(row)
    result=[]
    for (state,dimension),parts in sorted(grouped.items()):
        total=native[state]['vep'];ballots=native[state]['ballots']
        variants=[(0,False)]+([(2,False)]+([(2,True)] if survival_index else []) if dimension=='age' else [])
        for shift,survived in variants:
            groups=[r['group'] for r in parts];old=sum(float(r['assumed_group_population']) for r in parts)
            if shift:
                shares=dict(zip(AGES,reference_shares(survival_index if survived else index,2024,state,2)));shares=[shares[g] for g in groups]
            else:shares=[float(r['assumed_group_population'])/old for r in parts]
            populations=[total*s for s in shares]
            priors=[logistic(logit(model.prior(2026,state,dimension,g,parts[0]['method'])[0])) for g in groups]
            fitted=calibrate(populations,priors,ballots)
            for before,pop,p in zip(parts,populations,fitted):
                result.append(dict(election_year=2026,election_date='2026-11-03',measure='conditional_modeled_within_group_participation',
                                   state=state,dimension=dimension,group=before['group'],reference_source_year=2024,
                                   age_shift_years=shift,survival_adjusted=survived,CDC_period_year=2024 if survived else None,
                                   case='2026_VEP_survival_age' if survived else '2026_VEP_cohort_age' if shift else '2026_VEP_static_composition',method=before['method'],
                                   assumed_group_population=pop,conditional_ballots=pop*p,conditional_pct=100*p,
                                   baseline_2026_conditional_pct=float(before['conditional_pct']),change_from_baseline_pp=100*p-float(before['conditional_pct']),
                                   exact_conditional_feasible_low_pct=100*max(0,ballots-(total-pop))/pop,
                                   exact_conditional_feasible_high_pct=100*min(ballots,pop)/pop,
                                   denominator_frame='UF2026_state_VEP_with_assumed_group_composition',
                                   independently_qualified_group_eligibility=False))
    grouped=defaultdict(list)
    for row in result:grouped[row['dimension'],row['group'],row['case']].append(row)
    old={(r['dimension'],r['group']):r for r in baseline if r['state']=='US'}
    for (dimension,group,case),parts in sorted(grouped.items()):
        if len(parts)!=51 or {r['state'] for r in parts}!=set(model.states):raise ValueError('Partial country calculation')
        pop=sum(r['assumed_group_population'] for r in parts);ballots=sum(r['conditional_ballots'] for r in parts)
        result.append(dict(parts[0],state='US',assumed_group_population=pop,conditional_ballots=ballots,conditional_pct=100*ballots/pop,
                           baseline_2026_conditional_pct=float(old[dimension,group]['conditional_pct']),
                           change_from_baseline_pp=100*ballots/pop-float(old[dimension,group]['conditional_pct']),
                           exact_conditional_feasible_low_pct=sum(r['exact_conditional_feasible_low_pct']*r['assumed_group_population'] for r in parts)/pop,
                           exact_conditional_feasible_high_pct=sum(r['exact_conditional_feasible_high_pct']*r['assumed_group_population'] for r in parts)/pop,
                           denominator_frame='sum51state_VEPframes_not_native_national_UF_VEP'))
    return result


def build(inputs,output):
    for name,pin in json.loads((inputs/'input-pins.json').read_text()).items():
        body=(inputs/name).read_bytes()
        if pin!=dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest()):raise ValueError('Changed input:'+name)
    primary=(inputs/'prior2026-analysis.zip').read_bytes()
    if hashlib.sha256(primary).hexdigest()!=PRIMARY_SHA:raise ValueError('Changed accepted2026predecessor')
    with zipfile.ZipFile(io.BytesIO(primary)) as archive:
        baseline=list(csv.DictReader(io.StringIO(archive.read('results/complete-2026-model-estimates.csv').decode())))
        with zipfile.ZipFile(io.BytesIO(archive.read('inputs/model-analysis.zip'))) as pooled:
            original=pooled.read('original-repair.zip')
    with zipfile.ZipFile(io.BytesIO(original)) as archive:
        cells=list(csv.DictReader(io.StringIO(archive.read('inputs/historical-source-cells.csv').decode())))
        uf=json.loads(archive.read('inputs/UF-original-qualified-frame.json'))
    from scripts.repaired_demographic_participation import NUMBERS
    for row in cells:
        row['year']=int(row['year'])
        for key in NUMBERS:row[key]=int(row[key]) if key.endswith('_n') or key=='n' else float(row[key])
    model=Model(cells)
    with (inputs/'coarse-age-reference-cells.csv').open() as stream:references=list(csv.DictReader(stream))
    for row in references:
        for key in ('source_year','target_year','age_shift_years','n','weight_units'):row[key]=int(row[key])
    index={(r['source_year'],r['state'],r['age_shift_years'],r['group']):r for r in references}
    if len(index)!=len(references):raise ValueError('Duplicate age reference')
    for year in (2018,2020,2022,2024):
        for state in model.states+['US']:
            for group in AGES:
                row=model.get(year,state,'age',group);reference=index[year,state,0,group]
                if reference['n']!=row['reference_n'] or not math.isclose(reference['weight_units']/10000,row['reference_weight'],abs_tol=1e-7):
                    raise ValueError('New native age reduction changed old source facts')
    survival_index=None
    if (inputs/'coarse-survival-age-cells.csv').exists():
        with (inputs/'coarse-survival-age-cells.csv').open() as stream:survivors=list(csv.DictReader(stream))
        for row in survivors:
            for key in ('source_year','target_year','age_shift_years','n'):row[key]=int(row[key])
            row['weight_units']=float(row['weight_units'])
        survival_index={(r['source_year'],r['state'],r['age_shift_years'],r['group']):r for r in survivors}
        if len(survival_index)!=len(survivors):raise ValueError('Duplicate survival reference')
    periods=None
    if survival_index:
        controls=json.loads((inputs/'survival-source-periods.json').read_text())
        periods=qualified_periods(controls,survivors)
    controls,country_control=population_controls(uf,model)
    predictions,scores=historical(model,index,survival_index,periods);current=alternatives(model,baseline,uf,index,survival_index)
    decisions=[]
    for year in (2020,2022,2024):
        for state in model.states:
            parts=[r for r in predictions if r['target_year']==year and r['state']==state and r['method']=='temporal-2000-h4' and r['target_source_n']>=100]
            entry=dict(target_year=year,state=state,supported_groups=len({r['group'] for r in parts}),target_already_seen=True)
            for name,shift,survived in [('static',0,False),('aged',2,False)]+([('survival',2,True)] if survival_index else []):
                subset=[r for r in parts if r['age_shift_years']==shift and r['survival_adjusted']==survived]
                for metric in ('share','participation'):entry[name+'_'+metric+'_MAE_pp']=statistics.mean(r['absolute_'+metric+'_error_pp'] for r in subset) if subset else None
            decisions.append(entry)
    scope=[]
    for state in ['US']+model.states:
        scope.append(dict(election_year=2026,state=state,baseline_group_results=sum(r['state']==state for r in baseline),
                          population_alternative_rows=sum(r['state']==state for r in current),
                          country_population_is_state_sum_not_native_UF_US=state=='US',
                          measured_group_eligibility_qualified=False,individual_survival_or_deaths_identified=False,
                          fresh_CPS2026_source_acquired=False,source_priors_refitted=False))
    summary=dict(target_election_year=2026,alternatives=len(current),unchanged_baseline_rows=len(baseline),historical_comparison_rows=len(predictions),
                 native_source_years=[2018,2020,2022,2024],fresh_CPS2026_acquired=False,source_acquisition_blocked_not_global_absence=True,
                 population_control=country_control,all_historical_targets_already_seen=True,source_priors_refitted=False,
                 country_age=[r for r in current if r['state']=='US' and r['dimension']=='age'],historical_scores=scores)
    output.mkdir(parents=True)
    for name,rows in [('complete-2026-population-alternatives.csv',current),('complete-exploratory-age-comparisons.csv',predictions),
                      ('complete-exploratory-age-scores.csv',scores),('complete-2026-population-controls.csv',controls),
                      ('complete-2026-population-scope-ledger.csv',scope),('complete-state-age-reference-decisions.csv',decisions)]:
        (output/name).write_bytes(csv_body(rows))
    (output/'summary.json').write_bytes(encoded(summary));return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('inputs','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args();summary=build(args.inputs,args.output)
    print(json.dumps({k:v for k,v in summary.items() if k not in ('country_age','historical_scores')}))
