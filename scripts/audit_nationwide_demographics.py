"""Independent statistical diagnostics for the frozen nationwide scenario packet."""

import argparse
from collections import defaultdict
import csv
import gzip
import hashlib
import io
import json
import math
from pathlib import Path
import statistics
import zipfile


SOURCE_SHA = 'e4eedb5bfa350d5d7a6c79fe31456f8a70c3d1a28face0d806fb00f9c27394c8'
DIMS = ('age', 'race', 'sex', 'education', 'religion', 'income')
CENTRAL = (2024, 2022, 25, 0.0, 1.0, 1.0)
AXES = ('reference_year', 'prior_year', 'pooling_strength', 'unknown_assignment', 'log_odds_contrast', 'ballot_factor')


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()


def csv_body(rows):
    fields = sorted({key for row in rows for key in row})
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader(); writer.writerows(rows)
    return stream.getvalue().encode()


def quantile(values, q):
    values = sorted(values)
    if not values:
        return None
    at = (len(values)-1)*q
    lo, hi = math.floor(at), math.ceil(at)
    return values[lo] + (at-lo)*(values[hi]-values[lo])


def logodds(p):
    p = max(1e-8, min(1-1e-8, p))
    return math.log(p/(1-p))


def expit(z):
    return 1/(1+math.exp(-z)) if z >= 0 else math.exp(z)/(1+math.exp(z))


def allocate(populations, probabilities, total):
    n = math.fsum(populations)
    if not 0 <= total <= n or n <= 0 or len(populations) != len(probabilities):
        raise ValueError('Incompatible conditional allocation')
    if total == 0 or total == n:
        return [p if total else 0.0 for p in populations]
    offsets = [logodds(p) for p in probabilities]
    lower, upper = -65.0, 65.0
    for _ in range(85):
        middle = (lower+upper)/2
        fitted = math.fsum(pop*expit(z+middle) for pop, z in zip(populations, offsets))
        if fitted < total:
            lower = middle
        else:
            upper = middle
    values = [pop*expit(z+(lower+upper)/2) for pop, z in zip(populations, offsets)]
    if abs(math.fsum(values)-total) > max(.0001, n*1e-11):
        raise ValueError('Independent allocation failed its margin')
    return values


def source_rate(row, unknown=0):
    if unknown == 'MAR':
        denominator = row['yes']+row['no']
        return row['yes']/denominator if denominator else None
    return (row['yes']+unknown*row['unknown'])/row['total'] if row['total'] else None


def prior(local, country, strength=25, unknown=0, national_only=False, effective_n=None):
    values = []
    for row, pooled in zip(local, country):
        u = unknown[row['group_code']] if isinstance(unknown, dict) else unknown
        national_rate = source_rate(pooled, u)
        local_rate = source_rate(row, u)
        if national_rate is None:
            values.append(.5)
        elif national_only or local_rate is None:
            values.append(national_rate)
        else:
            n = effective_n.get((row['year'], row['state_code'], row['dimension'], row['group_code']), row['source_cases']) if effective_n else row['source_cases']
            values.append((n*local_rate+strength*national_rate)/(n+strength) if n+strength else national_rate)
    return values


def composition(local, country, strength=25):
    n = sum(row['source_cases'] for row in local)
    w, national_w = sum(row['total'] for row in local), sum(row['total'] for row in country)
    if not n or not w or not national_w:
        raise ValueError('Empty reference composition')
    return [(n*a['total']/w+strength*b['total']/national_w)/(n+strength) for a,b in zip(local,country)]


def support(points, index):
    output = []
    for row in points:
        if row['state_code'] == 'US' or row['conditional_voting_pct'] is None:
            continue
        code, dim, group = row['state_code'], row['dimension'], row['group_code']
        ref, prev = index[2024,code,dim,group], index[2022,code,dim,group]
        output.append(dict(state_code=code, dimension=dim, group_code=group, group=row['group'],
            reference_n=ref['source_cases'], prior_n=prev['source_cases'],
            reference_unknown_pct=100*ref['unknown']/ref['total'] if ref['total'] else None,
            prior_unknown_pct=100*prev['unknown']/prev['total'] if prev['total'] else None,
            prior_national_pooling_fraction=25/(prev['source_cases']+25),
            reference_sample_zero=ref['source_cases']==0, prior_sample_zero=prev['source_cases']==0,
            ref_n100_but_prior_under30=ref['source_cases']>=100 and prev['source_cases']<30,
            reference_citizens=row['reference_citizens'], point_pct=row['conditional_voting_pct'],
            selected_range_width_pp=row['sensitivity_max_pct']-row['sensitivity_min_pct'],
            exact_feasible_width_pp=row['exact_feasible_max_pct']-row['exact_feasible_min_pct'],
            group_population_independently_qualified=False))
    return output


def kish(archive, history):
    mapping = {'age_group':'age','race_ethnicity':'race','sex':'sex','education':'education'}
    fips = {row['state_fips']:row['state_code'] for row in csv.DictReader(io.StringIO(archive.read('inputs/CPS-complete-four-year-citizen-query.csv').decode()))}
    tallies = defaultdict(lambda:[0.0,0.0,0])
    for row in csv.DictReader(io.StringIO(archive.read('inputs/CPS-complete-joint-cells.csv').decode())):
        weight = float(row['citizens_weighted'])
        eff = float(row['weight_only_effective_n']) if row['weight_only_effective_n'] else 0
        square = weight*weight/eff if eff else 0
        for field,dim in mapping.items():
            target=tallies[int(row['year']),fips[row['state_fips']],dim,row[field]]
            target[0]+=weight;target[1]+=square;target[2]+=int(row['sample_n'])
    estimates, output = {}, []
    for (year,code,dim,group),(weight,square,n) in sorted(tallies.items()):
        eff=weight*weight/square if square else 0
        estimates[year,code,dim,group]=eff
        if eff > n+1e-5:
            raise ValueError('Invalid reconstructed weight concentration')
        output.append(dict(year=year,state_code=code,dimension=dim,group_code=group,raw_n=n,
            approximate_weight_concentration_n=eff,raw_to_concentration_ratio=n/eff if eff else None,
            reconstructed_from_public_cell_moments=True,design_based_effective_n=False,
            confidence_interval_available=False))
    return estimates,output


def historical_tests(index, protocol):
    output=[]
    codes=sorted({key[1] for key in index if key[1]!='US'})
    for dim in DIMS:
        pairs=protocol['CES_religion_time_pairs'] if dim=='religion' else protocol['CES_income_time_pairs'] if dim=='income' else protocol['CPS_time_pairs']
        for before,after in pairs:
            names=[key[3] for key in index if key[:3]==(after,'US',dim)]
            for code in codes:
                target=[index[after,code,dim,g] for g in names]
                local=[index[before,code,dim,g] for g in names]
                national=[index[before,'US',dim,g] for g in names]
                nat_target=[index[after,'US',dim,g] for g in names]
                population=[r['total'] for r in target];n=sum(population);ballots=sum(r['yes'] for r in target)
                pooled=prior(local,national)
                smoothed=[n*s for s in composition(target,nat_target)]
                variants={
                    'aggregate_equal_rate':([v*ballots/n for v in population],population),
                    'pooled_prior_only':([v*p for v,p in zip(population,pooled)],population),
                    'unpooled_calibrated':(allocate(population,prior(local,national,strength=0),ballots),population),
                    'national_pattern_calibrated':(allocate(population,prior(local,national,national_only=True),ballots),population),
                    'published_oracle_composition':(allocate(population,pooled,ballots),population),
                    'full_composition_pooling':(allocate(smoothed,pooled,ballots),smoothed)}
                for method,(values,denominators) in variants.items():
                    for row,value,denom in zip(target,values,denominators):
                        if not row['total']:
                            continue
                        predicted=100*value/denom if denom else None
                        actual=100*row['yes']/row['total']
                        output.append(dict(dimension=dim,state_code=code,group_code=row['group_code'],group=row['group'],
                            prior_year=before,target_year=after,same_election_type=before%4==after%4,
                            direction=('presidential' if before%4==0 else 'midterm')+'_to_'+('presidential' if after%4==0 else 'midterm'),
                            method=method,target_n=row['source_cases'],target_source_weight=row['total'],
                            published_source_screen=row['source_support_screen'],
                            actual_source_pct=actual,predicted_pct=predicted,error_pp=predicted-actual if predicted is not None else None,
                            predicted_count_minus_source_count=value-row['yes'],
                            reference_composition_error_pp=100*(denom-row['total'])/n,
                            target_state_total_supplied=True,independent_population_validation=False))
    return output


def scores(rows):
    grouped=defaultdict(list)
    for row in rows:
        if row['error_pp'] is None:
            continue
        for name,keep in [('all_positive_targets',True),('published_source_screen',row['published_source_screen']),
                          ('target_n100',row['target_n']>=100),('target_n30',row['target_n']>=30)]:
            if keep:
                grouped[row['dimension'],row['prior_year'],row['target_year'],row['method'],name].append(row)
    output=[]
    for (dim,before,after,method,screen),parts in sorted(grouped.items()):
        errors=[r['error_pp'] for r in parts];weights=[r['target_source_weight'] for r in parts]
        state=defaultdict(list)
        for row in parts:state[row['state_code']].append(abs(row['error_pp']))
        output.append(dict(dimension=dim,prior_year=before,target_year=after,method=method,screen=screen,
            cells=len(parts),states=len(state),MAE_pp=statistics.mean(map(abs,errors)),
            RMSE_pp=math.sqrt(statistics.mean(e*e for e in errors)),bias_pp=statistics.mean(errors),
            median_absolute_error_pp=statistics.median(map(abs,errors)),p90_absolute_error_pp=quantile(list(map(abs,errors)),.9),
            max_absolute_error_pp=max(map(abs,errors)),
            source_weighted_MAE_pp=sum(w*abs(e) for w,e in zip(weights,errors))/sum(weights),
            state_balanced_MAE_pp=statistics.mean(statistics.mean(values) for values in state.values()),
            independence_or_statistical_significance_claim=False))
    return output


def additional_stress(index,points,benchmarks,eff,protocol):
    output=[];witnesses=[]
    codes=sorted({r['state_code'] for r in points if r['state_code']!='US'})
    point_index={(r['state_code'],r['dimension'],r['group_code']):r for r in points}
    for dim in DIMS:
        names=[key[3] for key in index if key[:3]==(2024,'US',dim)]
        national_acc=defaultdict(lambda:defaultdict(lambda:[0.0,0.0]))
        for code in codes:
            ref=[index[2024,code,dim,g] for g in names]
            local=[index[2022,code,dim,g] for g in names]
            nat=[index[2022,'US',dim,g] for g in names]
            base=[point_index[code,dim,g]['reference_citizens'] or 0 for g in names]
            ballots=benchmarks[code];pop=sum(base)
            variants={'within_group_MAR':(base,prior(local,nat,unknown='MAR')),
                      'national_prior_only':(base,prior(local,nat,national_only=True)),
                      'equal_group_rates':(base,[.5]*len(names)),
                      'reversed_historical_priors':(base,[1-p for p in prior(local,nat)])}
            if dim not in ('religion','income'):
                variants['Kish_prior_diagnostic']=(base,prior(local,nat,effective_n=eff))
            for scale in protocol['population_scale_factors']:
                variants[f'reference_population_scale_{scale}']=([n*scale for n in base],prior(local,nat))
            for target in names:
                variants['differential_high_'+target]=(base,prior(local,nat,unknown={g:float(g==target) for g in names}))
                variants['differential_low_'+target]=(base,prior(local,nat,unknown={g:float(g!=target) for g in names}))
            for method,(population,probabilities) in variants.items():
                values=allocate(population,probabilities,ballots)
                if method in ('equal_group_rates','reversed_historical_priors'):
                    witnesses.append(dict(state_code=code,dimension=dim,method=method,aggregate_ballots=ballots,
                        modeled_sum=sum(values),max_group_departure_from_published_pp=max(
                            abs(100*v/n-point_index[code,dim,g]['conditional_voting_pct']) for g,n,v in zip(names,population,values) if n),
                        same_aggregate_total=True,group_rates_identified=False))
                for group,n,value in zip(names,population,values):
                    if not n or method.startswith('differential_') and method.split('_',2)[2]!=group:
                        continue
                    original=point_index[code,dim,group]
                    percent=100*value/n
                    national_acc[method][group][0]+=n;national_acc[method][group][1]+=value
                    output.append(dict(state_code=code,dimension=dim,group_code=group,group=original['group'],method=method,
                        conditional_pct=percent,change_from_published_pp=percent-original['conditional_voting_pct'],
                        outside_published_assumption_range=percent<original['sensitivity_min_pct']-1e-8 or percent>original['sensitivity_max_pct']+1e-8,
                        confidence_interval=False))
        for method,groups in national_acc.items():
            for group,(n,value) in groups.items():
                original=point_index['US',dim,group];percent=100*value/n
                output.append(dict(state_code='US',dimension=dim,group_code=group,group=original['group'],method=method,
                    conditional_pct=percent,change_from_published_pp=percent-original['conditional_voting_pct'],
                    outside_published_assumption_range=percent<original['sensitivity_min_pct']-1e-8 or percent>original['sensitivity_max_pct']+1e-8,
                    confidence_interval=False))
    return output,witnesses


def grid_audit(archive,points,checks):
    point_index={(r['state_code'],r['dimension'],r['group_code']):r for r in points}
    one_axis=[];orderings=defaultdict(lambda:[math.inf,-math.inf]);bucket=[];last=None
    native_checks={r['group']:r for r in checks}
    current=defaultdict(lambda:defaultdict(float))
    def finish(rows):
        if not rows:return
        code,dim=rows[0]['state_code'],rows[0]['dimension']
        usable=[r for r in rows if r['conditional_voting_pct'] is not None and
                (r['group_code'] not in ('.','13','14') if dim=='income' else r['group_code']!='.' if dim=='religion' else True)]
        for i,a in enumerate(usable):
            for b in usable[i+1:]:
                key=(code,dim,a['group_code'],b['group_code']);delta=a['conditional_voting_pct']-b['conditional_voting_pct']
                orderings[key][0]=min(orderings[key][0],delta);orderings[key][1]=max(orderings[key][1],delta)
    with archive.open('results/complete-2026-sensitivity-query.csv') as raw:
        for row in csv.DictReader(io.TextIOWrapper(raw)):
            setting=tuple(float(row[key]) for key in AXES)
            identity=(row['state_code'],row['dimension'],setting)
            if identity!=last:finish(bucket);bucket=[];last=identity
            pct=float(row['conditional_voting_pct']) if row['conditional_voting_pct'] else None
            item=dict(row,conditional_voting_pct=pct);bucket.append(item)
            if pct is not None and sum(a!=b for a,b in zip(setting,CENTRAL))==1:
                original=point_index[row['state_code'],row['dimension'],row['group_code']]
                axis=next(AXES[i] for i,(a,b) in enumerate(zip(setting,CENTRAL)) if a!=b)
                one_axis.append(dict(state_code=row['state_code'],dimension=row['dimension'],group_code=row['group_code'],
                    group=row['group'],axis=axis,setting=str(setting),conditional_pct=pct,
                    change_from_central_pp=pct-original['conditional_voting_pct']))
            if row['dimension']=='religion' and row['state_code'] not in ('US','DC'):
                for label,check in native_checks.items():
                    if row['group_code'] in check['group_codes']:current[setting][label]+=float(row['modeled_ballots'])
    finish(bucket)
    ordering_rows=[dict(state_code=code,dimension=dim,first_group=a,second_group=b,min_difference_pp=limits[0],
                       max_difference_pp=limits[1],ranking_reverses=limits[0]<0<limits[1]) for (code,dim,a,b),limits in sorted(orderings.items())]
    comparison=[]
    for setting,groups in sorted(current.items()):
        total=next(iter(native_checks.values()))['aggregate_ballots']*setting[-1]
        for label,weight in groups.items():
            published=native_checks[label]['native_current_voter_share_pct'];pred=100*weight/total
            comparison.append(dict(setting=str(setting),central=setting==CENTRAL,group=label,native_pct=published,
                model_pct=pred,difference_pp=pred-published,within_nearest_integer_rounding=published-.5<=pred<=published+.5,
                formal_sampling_test=False,category_and_frame_match_assumed=True))
    return one_axis,ordering_rows,comparison


def build(source,protocol_path,output):
    if hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE_SHA:
        raise ValueError('Audit must use the exact delivered source archive')
    protocol=json.loads(protocol_path.read_text())
    if protocol['source_zip_sha256']!=SOURCE_SHA:
        raise ValueError('Audit protocol source differs')
    with zipfile.ZipFile(source) as archive:
        data=json.loads(archive.read('results/viewer-data.json'));history=data['history'];points=data['estimates']
        index={(r['year'],r['state_code'],r['dimension'],r['group_code']):r for r in history if r['measurement']=='self_reported_voting'}
        support_rows=support(points,index);eff,weight_rows=kish(archive,history)
        backtests=historical_tests(index,protocol);score_rows=scores(backtests)
        stress,witnesses=additional_stress(index,points,data['summary']['ballot_benchmarks'],eff,protocol)
        axes,rankings,current=grid_audit(archive,points,data['current_religion_checks'])
        published_backtest=list(csv.DictReader(io.StringIO(archive.read('results/complete-historical-source-backtest.csv').decode())))
        old={(r['state_code'],r['dimension'],r['group_code']):r for r in published_backtest}
        replicated=[r for r in backtests if r['method']=='published_oracle_composition' and r['prior_year']==2022 and r['target_year']==2024]
        discrepancy=max(abs(r['error_pp']-float(old[r['state_code'],r['dimension'],r['group_code']]['error_pp'])) for r in replicated)
        if discrepancy>1e-9:
            raise ValueError('Independent baseline differs from the published backtest')
        uf=json.loads(archive.read('inputs/UF-current.json'))['rows']
    summary=dict(contract='participation.nationwide_statistical_audit.v1',source_sha256=SOURCE_SHA,
        source_science_commit=protocol['science_commit'],statistical_population_validation=False,
        primary_2026_relative_group_patterns_newly_observed=False,formal_design_CIs_available=False,
        source_group_support=[],primary_backtest=[],missingness=[],identification=[],sensitivity=[],
        named_group_support=[],rank_stability=[],multi_election_comparison=[],one_axis_sensitivity=[],
        backtest_replication=dict(cells=len(replicated),max_difference_pp=discrepancy))
    for dim in DIMS:
        local=[r for r in support_rows if r['dimension']==dim];n=len(local)
        summary['source_group_support'].append(dict(dimension=dim,cells=n,
            prior_under30=sum(r['prior_n']<30 for r in local),reference_under30=sum(r['reference_n']<30 for r in local),
            prior_zero=sum(r['prior_sample_zero'] for r in local),reference_zero=sum(r['reference_sample_zero'] for r in local),
            reference_n100_prior_under30=sum(r['ref_n100_but_prior_under30'] for r in local),
            median_prior_n=statistics.median(r['prior_n'] for r in local),
            median_national_prior_pooling_fraction=statistics.median(r['prior_national_pooling_fraction'] for r in local)))
        named=[r for r in local if r['group_code'] not in ('.','13','14')] if dim in ('religion','income') else local
        summary['named_group_support'].append(dict(dimension=dim,cells=len(named),
            prior_under30=sum(r['prior_n']<30 for r in named),prior_zero=sum(r['prior_sample_zero'] for r in named),
            reference_zero=sum(r['reference_sample_zero'] for r in named)))
        rank=[r for r in rankings if r['dimension']==dim and r['state_code']!='US']
        summary['rank_stability'].append(dict(dimension=dim,pairs=len(rank),reversals=sum(r['ranking_reverses'] for r in rank)))
        pairs={}
        for r in score_rows:
            if r['dimension']==dim and r['screen']=='target_n100':
                pairs.setdefault((r['prior_year'],r['target_year']),{})[r['method']]=r['MAE_pp']
        summary['multi_election_comparison'].append(dict(dimension=dim,overlapping_election_checks=len(pairs),
            state_prior_wins=sum(values['published_oracle_composition']<values['national_pattern_calibrated'] for values in pairs.values()),
            independent_replications=False))
        summary['identification'].append(dict(dimension=dim,cells=n,
            exact_bounds_essentially_0_100=sum(r['exact_feasible_width_pp']>99.999999 for r in local),
            median_exact_feasible_width_pp=statistics.median(r['exact_feasible_width_pp'] for r in local),
            median_selected_assumption_width_pp=statistics.median(r['selected_range_width_pp'] for r in local)))
        summary['primary_backtest'].extend(r for r in score_rows if r['dimension']==dim and r['prior_year']==2022 and r['target_year']==2024)
        for year in sorted({r['year'] for r in history if r['dimension']==dim}):
            rows=[r for r in history if r['state_code']=='US' and r['dimension']==dim and r['year']==year and r['measurement']=='self_reported_voting']
            if rows:
                total=sum(r['total'] for r in rows)
                summary['missingness'].append(dict(dimension=dim,year=year,weight=rows[0]['weight'],
                    yes_pct=100*sum(r['yes'] for r in rows)/total,no_pct=100*sum(r['no'] for r in rows)/total,
                    unknown_pct=100*sum(r['unknown'] for r in rows)/total))
        for method in sorted({r['method'] for r in stress if r['dimension']==dim}):
            rows=[r for r in stress if r['dimension']==dim and r['method']==method and r['state_code']!='US']
            changes=[abs(r['change_from_published_pp']) for r in rows]
            summary['sensitivity'].append(dict(dimension=dim,method=method,cells=len(rows),median_absolute_change_pp=statistics.median(changes),
                p90_absolute_change_pp=quantile(changes,.9),max_absolute_change_pp=max(changes),
                outside_published_assumption_range=sum(r['outside_published_assumption_range'] for r in rows)))
        for axis in AXES:
            changes=[abs(r['change_from_central_pp']) for r in axes if r['dimension']==dim and r['axis']==axis and r['state_code']!='US']
            summary['one_axis_sensitivity'].append(dict(dimension=dim,axis=axis,cells=len(changes),
                median_absolute_change_pp=statistics.median(changes),max_absolute_change_pp=max(changes)))
    settings=defaultdict(list)
    for row in current:settings[row['setting']].append(row)
    summary['current_religion_check']=dict(settings=len(settings),
        all_five_categories_within_nearest_integer_rounding=sum(all(r['within_nearest_integer_rounding'] for r in group) for group in settings.values()),
        central=[r for r in current if r['central']],rounding_test_conditional_on_nearest_integer=True,
        sampling_or_population_rejection_test=False)
    citizens=sum(r['total'] for r in history if r['source']=='CPS' and r['state_code']=='US' and r['dimension']=='age' and r['year']==2024)
    states=[r for r in uf if r['state_code'] in data['summary']['state_names'] and r['state_code']!='US']
    ballots=sum(r['ballots'] for r in states);vep=sum(r['vep'] for r in states)
    summary['frame_comparison']=dict(frozen_CPS_adult_citizens=citizens,UF_2026_ballots=ballots,UF_2026_VEP=vep,
        aggregate_fraction_CPS_reference_pct=100*ballots/citizens,aggregate_fraction_UF_VEP_pct=100*ballots/vep,
        same_population_estimand=False,alternative_calibration_recommended=False)
    output.mkdir(parents=True)
    for name,rows in {'complete-source-support-audit.csv':support_rows,'complete-CPS-weight-concentration.csv':weight_rows,
                     'complete-historical-audit-predictions.csv':backtests,'complete-historical-audit-scores.csv':score_rows,
                     'complete-additional-assumption-stress.csv':stress,'complete-equal-fit-identification-witnesses.csv':witnesses,
                     'complete-one-axis-sensitivities.csv':axes,'complete-rank-stability.csv':rankings,
                     'complete-current-religion-rounding-check.csv':current}.items():
        (output/(name+'.gz')).write_bytes(gzip.compress(csv_body(rows),mtime=0))
    (output/'summary.json').write_bytes(encoded(summary))
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('source','protocol','output'):parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();result=build(args.source,args.protocol,args.output)
    print(json.dumps(dict(status='pass',support_cells=sum(r['cells'] for r in result['source_group_support']))))
