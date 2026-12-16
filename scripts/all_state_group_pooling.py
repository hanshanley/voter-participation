"""Complete state/group conditional estimates with historically compared temporal pooling."""

import argparse
from collections import defaultdict
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import statistics
import zipfile

from scripts.repaired_demographic_participation import calibrate, NUMBERS


ORIGINAL_SHA='6a81e6a4a06bb0198905828cc2a99ef142af510a1bb79278a96ca832f2d7faff'
CANDIDATES=('national','temporal-100-h4','temporal-500-h4','temporal-2000-h4',
            'temporal-100-hinf','temporal-500-hinf','temporal-2000-hinf')
METHODS=CANDIDATES+('latest-local','latest-pooled500')
DIMENSIONS=('age','race','sex','education','income','religion')
# The 2026 ballots are UF counts, so the default population frame is UF's 2026 eligible population.
FRAMES=('UF2026-state-VEP','CPS2024-civilian-citizen-legacy')
SUPPORTED_N=100
LIMITED_N=30
ITEM_NONRESPONSE_GROUPS={('religion','Religion not supplied')}


def encoded(value):return (json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()


def csv_body(rows):
    stream=io.StringIO(newline='');writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader();writer.writerows(rows);return stream.getvalue().encode()


def read_original(path):
    body=Path(path).read_bytes()
    if hashlib.sha256(body).hexdigest()!=ORIGINAL_SHA:raise ValueError('Frozen matched-source predecessor changed')
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        rows=list(csv.DictReader(io.StringIO(archive.read('inputs/historical-source-cells.csv').decode())))
        benchmarks=json.loads(archive.read('inputs/2026-ballot-benchmarks.json'))
    for row in rows:
        row['year']=int(row['year'])
        for key in NUMBERS:row[key]=int(row[key]) if key.endswith('_n') or key=='n' else float(row[key])
    return rows,benchmarks


def population_frames(path,model,benchmarks,frame=FRAMES[0]):
    if frame not in FRAMES:raise ValueError('Unknown2026population frame')
    if frame==FRAMES[1]:return {s:model.index['CPS',2024,s,'overall','All']['weight'] for s in model.states}
    with zipfile.ZipFile(Path(path)) as archive:uf=json.loads(archive.read('inputs/UF-original-qualified-frame.json'))
    native={r['state_code']:r for r in uf['rows'] if r['state_code']!='US'}
    if set(native)!=set(model.states) or any(native[s]['year']!=2026 for s in native):
        raise ValueError('Incomplete2026eligible-population frame')
    if any(native[s]['ballots']!=benchmarks[s] for s in model.states):
        raise ValueError('Eligible-population frame and ballot benchmark come from different sources')
    frames={s:float(native[s]['vep']) for s in model.states}
    if any(not math.isfinite(v) or v<=benchmarks[s] for s,v in frames.items()):raise ValueError('Invalid2026eligible population')
    return frames


def evidence_tier(dimension,group,reference_cases,prior_anchor_cases):
    if (dimension,group) in ITEM_NONRESPONSE_GROUPS:return 'item_nonresponse_not_population_group'
    support=min(reference_cases,prior_anchor_cases)
    if support>=SUPPORTED_N:return 'historically_scored_support'
    if support>=LIMITED_N:return 'limited_state_evidence'
    return 'insufficient_state_evidence_national_pattern'


def source(dimension):return 'CES-common' if dimension=='religion' else 'CPS'


def probability(row,unknown=0):
    if not row or not row['weight']:return None
    y,u,w=(row[k] for k in ('positive_weight','unknown_weight','weight'))
    if unknown=='MAR':return y/(w-u) if w-u>1e-12 else None
    if not 0<=unknown<=1:raise ValueError('Invalid unknown-participation assignment')
    return (y+unknown*u)/w


def logit(p):
    p=max(1e-9,min(1-1e-9,p));return math.log(p/(1-p))


def logistic(x):return 1/(1+math.exp(-max(-700,min(700,x))))


class Model:
    def __init__(self,rows):
        self.rows=rows
        self.index={(r['source'],r['year'],r['state'],r['dimension'],r['group']):r for r in rows}
        if len(self.index)!=len(rows):raise ValueError('Duplicate source cell')
        self.states=sorted({r['state'] for r in rows if r['state']!='US'})
        self.groups={d:sorted({r['group'] for r in rows if r['dimension']==d and r['state']=='US'}) for d in DIMENSIONS}
        self.years={s:sorted({r['year'] for r in rows if r['source']==s}) for s in ('CPS','CES-common')}

    def get(self,year,state,dimension,group):return self.index.get((source(dimension),year,state,dimension,group))

    def anchor(self,target,dimension,force=None):
        years=[y for y in self.years[source(dimension)] if y<target]
        if not years:raise ValueError('No preceding source year; never use target/future outcomes')
        if force is not None:
            if force not in years:raise ValueError('Requested prior year not preceding target')
            return force
        matched=[y for y in years if y%4==target%4]
        return max(matched or years)

    def method_anchor(self,target,dimension,method,force=None):
        if method.startswith('latest-'):
            return max(y for y in self.years[source(dimension)] if y<target)
        return self.anchor(target,dimension,force)

    def prior(self,target,state,dimension,group,method,unknown=0,force_anchor=None):
        if method not in METHODS:raise ValueError('Unknown declared method')
        anchor=self.method_anchor(target,dimension,method,force_anchor)
        national=self.get(anchor,'US',dimension,group)
        base=probability(national,unknown)
        if base is None:raise ValueError('National prior unavailable; not zero')
        if method=='national':return base,0.,0.
        previous=[y for y in self.years[source(dimension)] if y<target]
        if method.startswith('latest-'):
            year=max(previous);local=self.get(year,state,dimension,group);nat=self.get(year,'US',dimension,group)
            lp,np=probability(local,unknown),probability(nat,unknown)
            if lp is None:return np,0.,0.
            n=local['weight']**2/local['weight_squared']
            return ((lp,n,1.) if method=='latest-local' else ((n*lp+500*np)/(n+500),n,n/(n+500)))
        _,penalty,horizon=method.split('-');penalty=float(penalty)
        total,weighted=0.,0.
        for year in previous:
            local=self.get(year,state,dimension,group);nat=self.get(year,'US',dimension,group)
            lp,np=probability(local,unknown),probability(nat,unknown)
            if lp is None or np is None:continue
            n=local['weight']**2/local['weight_squared']
            smoothed=(n*lp+.5)/(n+1)
            national_n=nat['weight']**2/nat['weight_squared']
            smooth_national=(national_n*np+.5)/(national_n+1)
            decay=1. if horizon=='hinf' else 2**(-(target-year)/4)
            weight=n*decay*(1. if year%4==target%4 else .5)
            total+=weight;weighted+=weight*(logit(smoothed)-logit(smooth_national))
        residual=weighted/(total+penalty)
        return logistic(logit(base)+residual),total,total/(total+penalty)

    def shares(self,year,state,dimension,strength=25):
        if strength<=0:raise ValueError('Full-coverage reference requires explicit positive borrowing')
        groups=self.groups[dimension]
        local=[self.get(year,state,dimension,g) for g in groups]
        national=[self.get(year,'US',dimension,g) for g in groups]
        if any(r is None or r['reference_weight']<=0 for r in national):raise ValueError('National category absent, not a modeled population')
        count=sum(r['reference_n'] for r in local if r)
        total=sum(r['reference_weight'] for r in local if r)
        nt=sum(r['reference_weight'] for r in national)
        if total<=0:raise ValueError('No state reference')
        shares=[(count*(lr['reference_weight']/total if lr else 0)+strength*nr['reference_weight']/nt)/(count+strength)
                for lr,nr in zip(local,national)]
        if not math.isclose(sum(shares),1.,abs_tol=1e-12) or min(shares)<=0:raise ValueError('Modeled reference partition invalid')
        return shares,strength/(count+strength)


def backtests(model):
    predictions=[]
    for target in (2020,2022,2024):
        for dimension in DIMENSIONS:
            if target not in model.years[source(dimension)] or not any(y<target for y in model.years[source(dimension)]):continue
            previous=max(y for y in model.years[source(dimension)] if y<target)
            groups=model.groups[dimension]
            for state in model.states:
                actual=[model.get(target,state,dimension,g) for g in groups]
                total=sum(r['weight'] for r in actual if r)
                ballots=sum(r['positive_weight'] for r in actual if r)
                shares,_=model.shares(previous,state,dimension)
                for composition in ('lagged-reference25','target-supplied'):
                    pops=[total*s for s in shares] if composition=='lagged-reference25' else [r['weight'] if r else 0 for r in actual]
                    positive=[i for i,p in enumerate(pops) if p>0]
                    for method in METHODS:
                        priors=[model.prior(target,state,dimension,g,method)[0] for g in groups]
                        fitted=calibrate([pops[i] for i in positive],[priors[i] for i in positive],ballots)
                        interior=[(i,p) for i,p in zip(positive,fitted) if 0<p<1]
                        stable=max(interior,key=lambda pair:pair[1]*(1-pair[1])) if interior else None
                        offset=logit(stable[1])-logit(priors[stable[0]]) if stable else 0.
                        all_fitted=([float(ballots>0)]*len(groups) if ballots in (0,total) else
                                    [logistic(logit(p)+offset) for p in priors])
                        for i,p in zip(positive,fitted):all_fitted[i]=p
                        for g,row,p in zip(groups,actual,all_fitted):
                            observed=probability(row)
                            predictions.append(dict(target_year=target,prior_anchor=model.method_anchor(target,dimension,method),
                                                     state=state,dimension=dimension,group=g,method=method,composition=composition,
                                                     target_source_n=row['n'] if row else 0,target_source_weight=row['weight'] if row else 0,
                                                     observed_pct=100*observed if observed is not None else None,
                                                     predicted_pct=100*p,absolute_error_pp=100*abs(p-observed) if observed is not None else None,
                                                     target_missing_not_zero=observed is None))
    return predictions


def score(predictions):
    grouped=defaultdict(list)
    for row in predictions:grouped[row['target_year'],row['dimension'],row['method'],row['composition']].append(row)
    result=[]
    for key,all_rows in sorted(grouped.items()):
        for screen in (1,30,100,200):
            rows=[r for r in all_rows if r['target_source_n']>=screen and r['absolute_error_pp'] is not None]
            if not rows:continue
            states=defaultdict(list)
            for row in rows:states[row['state']].append(row['absolute_error_pp'])
            weight=sum(r['target_source_weight'] for r in rows)
            worst=max(rows,key=lambda r:r['absolute_error_pp'])
            result.append(dict(zip(('target_year','dimension','method','composition'),key),screen=screen,
                               cells=len(rows),states=len(states),state_macro_MAE_pp=statistics.mean(statistics.mean(v) for v in states.values()),
                               cell_MAE_pp=statistics.mean(r['absolute_error_pp'] for r in rows),
                               source_population_weighted_MAE_pp=sum(r['target_source_weight']*r['absolute_error_pp'] for r in rows)/weight,
                               worst_error_pp=worst['absolute_error_pp'],worst_state=worst['state'],worst_group=worst['group']))
    return result


def select(metrics):
    output={};decisions=[]
    for dimension in DIMENSIONS:
        if dimension=='religion':
            output[dimension]='national';continue
        losses={}
        for method in CANDIDATES:
            rows=[r for r in metrics if r['dimension']==dimension and r['method']==method and r['target_year'] in (2020,2022)
                  and r['composition']=='lagged-reference25' and r['screen']==100]
            if {r['target_year'] for r in rows}!={2020,2022}:raise ValueError('Incomplete training episodes')
            losses[method]=statistics.mean(r['state_macro_MAE_pp'] for r in rows)
        winner=min(CANDIDATES,key=lambda m:(losses[m],CANDIDATES.index(m)));output[dimension]=winner
        for method in CANDIDATES:decisions.append(dict(dimension=dimension,method=method,training_targets='2020;2022',
                                                      selection_loss_pp=losses[method],selected=method==winner,
                                                      target2024_used=False,returns2026_used=False))
    return output,decisions


def current_scenarios(model,selected,benchmarks,frames):
    rows=[]
    for dimension in DIMENSIONS:
        groups=model.groups[dimension]
        for state in model.states:
            total=frames[state]
            def case(name,method=None,reference=2024,anchor=None,contrast=1.,pseudo=25,popfactor=1.,ballotfactor=1.,rule=0,target_group=None):
                method=method or selected[dimension]
                shares,reference_borrowing=model.shares(reference,state,dimension,pseudo)
                pops=[total*popfactor*s for s in shares]
                probabilities=[];evidence=[]
                for g in groups:
                    assignment=(rule if g==target_group else 'MAR') if target_group is not None else rule
                    p,n,borrowing=model.prior(2026,state,dimension,g,method,assignment,anchor)
                    probabilities.append(logistic(contrast*logit(p)));evidence.append((n,borrowing))
                try:
                    fitted=calibrate(pops,probabilities,benchmarks[state]*ballotfactor);status='feasible'
                except ValueError:
                    fitted=[None]*len(groups);status='infeasible_not_clipped'
                for g,pop,p,(n,local_weight) in zip(groups,pops,fitted,evidence):
                    anchor_year=model.method_anchor(2026,dimension,method,anchor)
                    ref=model.get(reference,state,dimension,g);prior_row=model.get(anchor_year,state,dimension,g)
                    rows.append(dict(state=state,dimension=dimension,group=g,case=name,method=method,
                                     target_unknown_group=target_group,unknown_rule=str(rule),reference_year=reference,
                                     prior_anchor=anchor_year,contrast=contrast,reference_pseudocount=pseudo,
                                     population_factor=popfactor,ballot_factor=ballotfactor,status=status,
                                     reference_cases=ref['reference_n'] if ref else 0,
                                     prior_anchor_cases=prior_row['n'] if prior_row else 0,
                                     reference_sample_zero=ref is None or ref['reference_n']==0,
                                     reference_national_borrowing_weight=reference_borrowing,
                                     temporal_support_weight_not_independent_n=n,local_residual_weight=local_weight,
                                     assumed_group_population=pop,conditional_pct=100*p if p is not None else None,
                                     conditional_ballots=pop*p if p is not None else None,
                                     measured_population_2026_qualified=False))
            case('selected-reference')
            for method in METHODS:case('method-'+method,method=method)
            for rule in ('MAR',1):case('uniform-unknown-'+str(rule),rule=rule)
            case('reference-year-2022',reference=2022)
            case('anchor-year-2024',anchor=2024)
            for contrast in (.5,2.):case('contrast-'+str(contrast),contrast=contrast)
            for pseudo in (10,100):case('reference-pseudocount-'+str(pseudo),pseudo=pseudo)
            for factor in (.9,1.1):case('population-'+str(factor),popfactor=factor)
            for factor in (.97,1.03):case('ballots-'+str(factor),ballotfactor=factor)
            for group in groups:
                for assignment in (0,.25,.5,.75,1):case('nonuniform-unknown',rule=assignment,target_group=group)
    grouped=defaultdict(list)
    for row in rows:
        grouped[tuple(row[k] for k in ('dimension','group','case','method','target_unknown_group','unknown_rule'))].append(row)
    national=[]
    for _,parts in sorted(grouped.items(),key=lambda x:str(x[0])):
        if len(parts)!=51 or {r['state'] for r in parts}!=set(model.states):raise ValueError('No partial national modeled group sums')
        row=dict(parts[0],state='US')
        for key in ('reference_cases','prior_anchor_cases','assumed_group_population','temporal_support_weight_not_independent_n'):
            row[key]=sum(r[key] for r in parts)
        row['reference_sample_zero']=any(r['reference_sample_zero'] for r in parts)
        row['reference_national_borrowing_weight']=sum(r['reference_national_borrowing_weight']*r['assumed_group_population'] for r in parts)/row['assumed_group_population']
        row['local_residual_weight']=sum(r['local_residual_weight']*r['assumed_group_population'] for r in parts)/row['assumed_group_population']
        if any(r['conditional_ballots'] is None for r in parts):row.update(status='infeasible_not_clipped',conditional_pct=None,conditional_ballots=None)
        else:
            row['conditional_ballots']=sum(r['conditional_ballots'] for r in parts)
            row['conditional_pct']=100*row['conditional_ballots']/row['assumed_group_population']
        national.append(row)
    return rows+national


def envelopes(scenarios,model,benchmarks,frames,frame=FRAMES[0]):
    grouped=defaultdict(list)
    for row in scenarios:grouped[row['state'],row['dimension'],row['group']].append(row)
    result=[]
    for (state,dimension,group),parts in sorted(grouped.items()):
        center=next(r for r in parts if r['case']=='selected-reference')
        feasible=[r['conditional_pct'] for r in parts if r['conditional_pct'] is not None]
        population=center['assumed_group_population']
        if state=='US':
            state_rows=[r for r in scenarios if r['state']!='US' and r['dimension']==dimension and r['group']==group and r['case']=='selected-reference']
            lower=sum(max(0,benchmarks[r['state']]-(frames[r['state']]-r['assumed_group_population'])) for r in state_rows)
            upper=sum(min(benchmarks[r['state']],r['assumed_group_population']) for r in state_rows)
            frame_total=sum(frames.values())
        else:
            frame_total=frames[state]
            lower=max(0,benchmarks[state]-(frame_total-population));upper=min(benchmarks[state],population)
        tier=evidence_tier(dimension,group,center['reference_cases'],center['prior_anchor_cases'])
        reported=tier in ('historically_scored_support','limited_state_evidence') and center['conditional_pct'] is not None
        result.append(dict(center,expanded_stress_min_pct=min(feasible),expanded_stress_max_pct=max(feasible),
                           exact_conditional_feasible_low_pct=100*lower/population,
                           exact_conditional_feasible_high_pct=100*upper/population,
                           assumption_range_is_confidence_interval=False,
                           reference_status='modeled_national_borrowing_for_sample_zero' if center['reference_sample_zero'] else 'observed_source_composition_with_modeled_borrowing',
                           population_frame=frame,population_frame_total=frame_total,
                           evidence_support_cases=min(center['reference_cases'],center['prior_anchor_cases']),
                           evidence_tier=tier,
                           reported_state_estimate_pct=center['conditional_pct'] if reported else None,
                           reported_estimate_withheld_not_zero=not reported))
    return result


def improvement_decisions(predictions,selected):
    indexed={(r['state'],r['dimension'],r['group'],r['method']):r for r in predictions
             if r['target_year']==2024 and r['composition']=='lagged-reference25'}
    grouped=defaultdict(list)
    for row in indexed.values():
        if row['method']==selected[row['dimension']]:grouped[row['state'],row['dimension']].append(row)
    result=[]
    for (state,dimension),parts in sorted(grouped.items()):
        parts=[r for r in parts if r['target_source_n']>=100 and r['absolute_error_pp'] is not None]
        current=statistics.mean(r['absolute_error_pp'] for r in parts) if parts else None
        losses={m:statistics.mean(indexed[state,dimension,r['group'],m]['absolute_error_pp'] for r in parts) if parts else None
                for m in ('national','latest-pooled500')}
        result.append(dict(state=state,dimension=dimension,selected_method=selected[dimension],
                           exploratory_target_year=2024,supported_groups_n100=len(parts),selected_MAE_pp=current,
                           same_anchor_national_MAE_pp=losses['national'],latest_pooled500_MAE_pp=losses['latest-pooled500'],
                           change_versus_national_pp=current-losses['national'] if parts else None,
                           change_versus_latest_pooled500_pp=current-losses['latest-pooled500'] if parts else None,
                           selected_using_target2024=False,individual_state_improvement_guaranteed=False))
    return result


def build(original,output,frame=FRAMES[0]):
    cells,benchmarks=read_original(original);model=Model(cells)
    frames=population_frames(original,model,benchmarks,frame)
    predictions=backtests(model);metrics=score(predictions);selected,decisions=select(metrics)
    scenarios=current_scenarios(model,selected,benchmarks,frames);points=envelopes(scenarios,model,benchmarks,frames,frame)
    improvements=improvement_decisions(predictions,selected)
    if len(points)!=1768 or len({(r['state'],r['dimension'],r['group']) for r in points})!=1768:raise ValueError('Incomplete country/state/group product')
    tiers=defaultdict(int)
    for row in points:tiers[('US' if row['state']=='US' else 'state')+':'+row['evidence_tier']]+=1
    summary=dict(selected_methods=selected,all_states_and_DC=51,national_and_state_scopes=52,qualified_source_groups=34,
                 complete_selected_rows=len(points),modeled_sample_zero_state_rows=sum(r['reference_sample_zero'] for r in points if r['state']!='US'),
                 backtest_rows=len(predictions),score_rows=len(metrics),scenario_rows=len(scenarios),
                 population_frame=frame,population_frame_total=sum(frames.values()),ballots=sum(benchmarks[s] for s in model.states),
                 evidence_tiers=dict(sorted(tiers.items())),supported_case_threshold=SUPPORTED_N,limited_case_threshold=LIMITED_N,
                 reported_state_rows=sum(r['reported_state_estimate_pct'] is not None for r in points if r['state']!='US'),
                 country_requires_all51states=True,all2024outcomes_already_seen=True,measured_population_turnout_qualified=False,
                 comparisons2024=[r for r in metrics if r['target_year']==2024 and r['screen']==100 and r['composition']=='lagged-reference25'
                                  and r['method'] in {selected[r['dimension']],'national','latest-pooled500'}])
    output.mkdir(parents=True)
    for name,rows in [('complete-rolling-historical-predictions.csv',predictions),('complete-rolling-historical-scores.csv',metrics),
                      ('complete-historical-selection.csv',decisions),('complete-2026-expanded-scenarios.csv',scenarios),
                      ('complete-all-state-group-estimates.csv',points),('complete-state-improvement-decisions.csv',improvements)]:
        (output/name).write_bytes(csv_body(rows))
    (output/'summary.json').write_bytes(encoded(summary));return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--frame',choices=FRAMES,default=FRAMES[0])
    args=parser.parse_args();summary=build(args.original,args.output,args.frame)
    print(json.dumps({k:v for k,v in summary.items() if k!='comparisons2024'}))
