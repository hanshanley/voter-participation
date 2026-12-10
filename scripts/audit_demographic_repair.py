"""Independent statistical audit of the frozen demographic repair aggregate packet."""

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


ORIGINAL_SHA = '6a81e6a4a06bb0198905828cc2a99ef142af510a1bb79278a96ca832f2d7faff'
METHODS = ('flat-state', 'national', 'pooled-25', 'pooled-100', 'pooled-500', 'local', 'raw-pooled-25')
PAIRS = ((2018, 2020), (2018, 2022), (2018, 2024), (2020, 2022), (2020, 2024), (2022, 2024))
SCREENS = (1, 30, 100, 200)
NUMBERS = ('n', 'weight', 'weight_squared', 'positive_n', 'nonvote_n', 'unknown_n',
           'positive_weight', 'nonvote_weight', 'unknown_weight', 'reference_n',
           'reference_weight', 'assumed_nonvote_weight')


def encoded(value):
    return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()


def csv_body(rows):
    if not rows:
        raise ValueError('Empty complete query needs an explicit schema')
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def read_original(path):
    body = Path(path).read_bytes()
    if hashlib.sha256(body).hexdigest() != ORIGINAL_SHA:
        raise ValueError('Frozen repair packet changed')
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        for name, pin in json.loads(archive.read('checksums.json')).items():
            data = archive.read(name)
            if pin != dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest()):
                raise ValueError('Changed original member: ' + name)
        cells = list(csv.DictReader(io.StringIO(archive.read('inputs/historical-source-cells.csv').decode())))
        for row in cells:
            row['year'] = int(row['year'])
            for key in NUMBERS:
                row[key] = int(row[key]) if key.endswith('_n') or key == 'n' else float(row[key])
        inputs = {name: archive.read(name) for name in archive.namelist() if name.startswith('inputs/')}
        results = {name: list(csv.DictReader(io.StringIO(archive.read(name).decode())))
                   for name in archive.namelist() if name.startswith('results/') and name.endswith('.csv')}
    return cells, inputs, results


def index(cells):
    out = {(r['source'], r['year'], r['state'], r['dimension'], r['group']): r for r in cells}
    if len(out) != len(cells):
        raise ValueError('Duplicate audited source cell')
    return out


def probability(row, assignment=0):
    if row is None or row['weight'] <= 0:
        return None
    y, u, total = row['positive_weight'], row['unknown_weight'], row['weight']
    if assignment == 'MAR':
        return y / (total-u) if total-u > 1e-12 else None
    return (y + assignment*u) / total


def prior(local, national, method, assignment=0):
    if method == 'flat-state':
        return .5
    np, lp = probability(national, assignment), probability(local, assignment)
    if np is None:
        raise ValueError('No national prior for declared group')
    if method == 'national' or lp is None:
        return np
    if method == 'local':
        return lp
    raw = method == 'raw-pooled-25'
    strength = 25 if raw else int(method.split('-')[1])
    n = local['n'] if raw else local['weight'] ** 2 / local['weight_squared']
    return (n*lp+strength*np)/(n+strength)


def solve(populations, probabilities, target, contrast=1):
    if (len(populations) != len(probabilities) or not populations
            or any(not math.isfinite(n) or n < 0 for n in populations)
            or any(not math.isfinite(p) or not 0 <= p <= 1 for p in probabilities)
            or not math.isfinite(target) or not 0 <= target <= sum(populations)):
        raise ValueError('Infeasible audit allocation')
    if target == 0 or target == sum(populations):
        return [float(target > 0)] * len(populations)
    odds = [(max(1e-9, min(1-1e-9, p))/(1-max(1e-9, min(1-1e-9, p))))**contrast
            for p in probabilities]
    def fitted(multiplier):
        return [multiplier*o/(1+multiplier*o) for o in odds]
    def total(multiplier):
        return math.fsum(n*p for n, p in zip(populations, fitted(multiplier)))
    lo, hi = 0., 1.
    while total(hi) < target:
        hi *= 2
    for _ in range(90):
        middle = (lo+hi)/2
        if total(middle) < target:
            lo = middle
        else:
            hi = middle
    return fitted((lo+hi)/2)


def quantile(values, q):
    values = sorted(values)
    at = (len(values)-1)*q
    a = int(at)
    return values[a] + (values[min(a+1, len(values)-1)]-values[a])*(at-a)


def source_audit(cells):
    idx = index(cells)
    output = []
    for row in cells:
        if not math.isclose(row['weight'], row['positive_weight']+row['nonvote_weight']+row['unknown_weight'], rel_tol=1e-10, abs_tol=1e-7):
            raise ValueError('Audited outcome partition differs')
        overall = idx[row['source'], row['year'], row['state'], 'overall', 'All']
        eff = row['weight']**2 / row['weight_squared'] if row['weight_squared'] else None
        output.append(dict(source=row['source'], year=row['year'], state=row['state'],
                           dimension=row['dimension'], group=row['group'], n=row['n'],
                           weight_concentration_n_not_design=eff,
                           postwave_or_CPS_unknown_pct=100*row['unknown_weight']/row['weight'] if row['weight'] else None,
                           assumed_selfreport_nonvote_pct=100*row['assumed_nonvote_weight']/row['weight'] if row['weight'] else None,
                           reference_share_pct=100*row['reference_weight']/overall['reference_weight'],
                           outcome_frame_share_pct=100*row['weight']/overall['weight'],
                           source_frame_share_difference_pp=100*(row['weight']/overall['weight']-row['reference_weight']/overall['reference_weight']),
                           postwave_missing_raw_n=row['reference_n']-row['n'],
                           conditional_MAR_minus_lower_pp=100*(probability(row, 'MAR')-probability(row))
                           if probability(row, 'MAR') is not None else None))
    partitions = defaultdict(list)
    for row in cells:
        if row['dimension'] != 'overall':
            partitions[row['source'], row['year'], row['state'], row['dimension']].append(row)
    for (source, year, state, _), parts in partitions.items():
        overall = idx[source, year, state, 'overall', 'All']
        for key in NUMBERS:
            if not math.isclose(sum(p[key] for p in parts), overall[key], rel_tol=1e-10, abs_tol=1e-6):
                raise ValueError('Source demographic partition failed: '+key)
    for row in cells:
        if row['state'] == 'US':
            parts = [r for r in cells if r['source'] == row['source'] and r['year'] == row['year']
                     and r['state'] != 'US' and r['dimension'] == row['dimension'] and r['group'] == row['group']]
            for key in NUMBERS:
                if not math.isclose(sum(p[key] for p in parts), row[key], rel_tol=1e-10, abs_tol=1e-6):
                    raise ValueError('Source country aggregation failed')
    return output


def historical(cells):
    idx = index(cells)
    output = []
    for source in ('CPS', 'CES-common'):
        pairs = PAIRS if source == 'CPS' else ((2022, 2024),)
        for previous, target in pairs:
            groups = defaultdict(list)
            for row in cells:
                if row['source'] == source and row['year'] == target and row['state'] != 'US' and row['dimension'] != 'overall' and row['weight']:
                    groups[row['state'], row['dimension']].append(row)
            for (state, dimension), rows in sorted(groups.items()):
                total = math.fsum(r['weight'] for r in rows)
                target_total = math.fsum(r['positive_weight'] for r in rows)
                for composition in ('target-supplied', 'lagged-reference25'):
                    if composition == 'target-supplied':
                        populations = [r['weight'] for r in rows]
                    else:
                        local_refs = [idx.get((source, previous, state, dimension, r['group'])) for r in rows]
                        national_refs = [idx[source, previous, 'US', dimension, r['group']] for r in rows]
                        n = sum(r['reference_n'] for r in local_refs if r)
                        lt = sum(r['reference_weight'] for r in local_refs if r)
                        nt = sum(r['reference_weight'] for r in national_refs)
                        shares = [(n*(lr['reference_weight']/lt if lr and lt else 0)+25*nr['reference_weight']/nt)/(n+25)
                                  for lr, nr in zip(local_refs, national_refs)]
                        populations = [total*s/sum(shares) for s in shares]
                    for method in METHODS:
                        probabilities = [prior(idx.get((source, previous, state, dimension, r['group'])),
                                               idx[source, previous, 'US', dimension, r['group']], method) for r in rows]
                        fitted = solve(populations, probabilities, target_total)
                        for row, p in zip(rows, fitted):
                            observed = probability(row)
                            output.append(dict(source=source, prior_year=previous, target_year=target,
                                               state=state, dimension=dimension, group=row['group'],
                                               composition=composition, method=method, target_n=row['n'],
                                               target_source_weight=row['weight'],
                                               observed_pct=100*observed, predicted_pct=100*p,
                                               error_pp=100*(p-observed), absolute_error_pp=100*abs(p-observed)))
    return output


def score(predictions):
    grouped = defaultdict(list)
    for row in predictions:
        grouped[tuple(row[k] for k in ('source', 'prior_year', 'target_year', 'dimension', 'composition', 'method'))].append(row)
    output = []
    for key, all_rows in sorted(grouped.items()):
        for screen in SCREENS:
            rows = [r for r in all_rows if r['target_n'] >= screen]
            if not rows:
                continue
            states = defaultdict(list)
            for row in rows:
                states[row['state']].append(row)
            weight = math.fsum(r['target_source_weight'] for r in rows)
            worst = max(rows, key=lambda r:r['absolute_error_pp'])
            output.append(dict(zip(('source', 'prior_year', 'target_year', 'dimension', 'composition', 'method'), key),
                               screen=screen, states=len(states), cells=len(rows),
                               single_supported_group_states=sum(len(v)==1 for v in states.values()),
                               cell_MAE_pp=statistics.mean(r['absolute_error_pp'] for r in rows),
                               state_macro_MAE_pp=statistics.mean(statistics.mean(r['absolute_error_pp'] for r in v) for v in states.values()),
                               source_population_weighted_MAE_pp=math.fsum(r['absolute_error_pp']*r['target_source_weight'] for r in rows)/weight,
                               signed_bias_pp=statistics.mean(r['error_pp'] for r in rows),
                               p90_absolute_error_pp=quantile([r['absolute_error_pp'] for r in rows], .9),
                               worst_absolute_error_pp=worst['absolute_error_pp'], worst_state=worst['state'],
                               worst_group=worst['group'],
                               source_population_coverage_pct=100*weight/math.fsum(r['target_source_weight'] for r in all_rows)))
    return output


def stability(predictions, selected):
    grouped = defaultdict(lambda: defaultdict(list))
    for row in predictions:
        if row['source'] == 'CPS' and row['composition'] == 'target-supplied' and row['target_n'] >= 100 and row['method'] not in ('flat-state', 'raw-pooled-25'):
            grouped[row['prior_year'], row['target_year'], row['dimension']][row['state']].append(row)
    output = []
    order = ('national', 'pooled-25', 'pooled-100', 'pooled-500', 'local')
    for (pyear, tyear, dimension), by_state in sorted(grouped.items()):
        for excluded in ['NONE'] + sorted(by_state):
            losses = defaultdict(list)
            for state, rows in by_state.items():
                if state == excluded:
                    continue
                for method in order:
                    losses[method].append(statistics.mean(r['absolute_error_pp'] for r in rows if r['method']==method))
            means = {k:statistics.mean(v) for k,v in losses.items()}
            winner = min(order,key=lambda m:(means[m], order.index(m)))
            output.append(dict(prior_year=pyear,target_year=tyear,dimension=dimension,
                               excluded_state=excluded,diagnostic_winner=winner,
                               frozen_production_method=selected[dimension],
                               same_as_frozen_method=winner==selected[dimension],
                               state_macro_MAE_pp=means[winner], chosen_for_production=False))
    return output


def scenario_stress(cells, selected, benchmarks, original_results):
    idx = index(cells)
    baselines = [r for r in original_results['results/complete-2026-selected-and-ranges.csv'] if r['state'] != 'US']
    grouped = defaultdict(list)
    for row in baselines:
        grouped[row['state'], row['dimension']].append(row)
    output, coverage = [], []
    for (state, dimension), baseline in sorted(grouped.items()):
        source = 'CES-common' if dimension == 'religion' else 'CPS'
        method = 'national' if dimension == 'religion' else selected[dimension]
        all_groups = sorted(r['group'] for r in cells if r['source']==source and r['year']==2024 and r['state']=='US' and r['dimension']==dimension)
        existing = {r['group']:r for r in baseline}
        missing = [g for g in all_groups if g not in existing]
        coverage.append(dict(state=state,dimension=dimension,reference_groups=len(all_groups),
                             supplied_groups=len(existing),sample_zero_reference_groups=len(missing),
                             missing_groups=';'.join(missing),full_reference_partition_qualified=not bool(missing)))
        def case(name, refyear=2024, prioryear=2022, contrast=1., popfactor=1., ballotfactor=1., pseudocount=0., target_group=None, unknown_value=None):
            local = [idx.get((source,refyear,state,dimension,g)) for g in all_groups]
            national = [idx[source,refyear,'US',dimension,g] for g in all_groups]
            nt = math.fsum(r['reference_weight'] for r in national)
            lt = math.fsum(r['reference_weight'] for r in local if r)
            n = sum(r['reference_n'] for r in local if r)
            shares = [((n*(lr['reference_weight']/lt if lr and lt else 0)+pseudocount*nr['reference_weight']/nt)/(n+pseudocount)
                       if pseudocount else lr['reference_weight']/lt if lr else 0) for lr,nr in zip(local,national)]
            present = [(g,s) for g,s in zip(all_groups,shares) if s>0]
            pop = idx['CPS',2024,state,'overall','All']['weight']*popfactor
            populations = [pop*s for _,s in present]
            target = benchmarks[state]*ballotfactor
            probabilities = []
            for g,_ in present:
                assignment = (unknown_value if g==target_group else 'MAR') if target_group is not None else 0
                probabilities.append(prior(idx.get((source,prioryear,state,dimension,g)),idx[source,prioryear,'US',dimension,g],method,assignment))
            try:
                fitted = solve(populations,probabilities,target,contrast)
                status='feasible'
            except ValueError:
                fitted=[None]*len(present)
                status='infeasible_not_clipped'
            for (g,_),population,p in zip(present,populations,fitted):
                old=existing.get(g)
                value=100*p if p is not None else None
                output.append(dict(state=state,dimension=dimension,group=g,case=name,
                                   case_target_group=target_group,reference_year=refyear,prior_year=prioryear,
                                   contrast=contrast,population_factor=popfactor,ballot_factor=ballotfactor,
                                   reference_pseudocount=pseudocount,unknown_assignment_target=unknown_value,
                                   status=status,conditional_pct=value,assumed_population=population,
                                   baseline_pct=float(old['conditional_pct']) if old else None,
                                   difference_pp=value-float(old['conditional_pct']) if old and value is not None else None,
                                   outside_original15_setting_range=bool(old and value is not None and
                                       (value<float(old['selected_assumption_min_pct'])-1e-8 or value>float(old['selected_assumption_max_pct'])+1e-8)),
                                   previously_unavailable_source_group=old is None))
        case('frozen-reference')
        case('prior-year-2024',prioryear=2024)
        case('reference-year-2022',refyear=2022)
        for contrast in (.5,2.):case('contrast-'+str(contrast),contrast=contrast)
        for factor in (.9,1.1):case('population-'+str(factor),popfactor=factor)
        for factor in (.97,1.03):case('ballots-'+str(factor),ballotfactor=factor)
        if dimension=='religion':
            for strength in (25,100):case('religion-reference-borrowing-'+str(strength),pseudocount=strength)
        case('uniform-MAR',target_group='NONE',unknown_value=0)
        for g in sorted(existing):
            for value in (0,.25,.5,.75,1):
                case('nonuniform-unknown',target_group=g,unknown_value=value)
    return output,coverage


def identification(original_results):
    rows=[]
    for row in original_results['results/complete-2026-selected-and-ranges.csv']:
        lo,hi=(float(row[k]) for k in ('aggregate_feasible_low_pct','aggregate_feasible_high_pct'))
        a,b=(float(row[k]) for k in ('selected_assumption_min_pct','selected_assumption_max_pct'))
        rows.append(dict(state=row['state'],dimension=row['dimension'],group=row['group'],
                         feasible_width_pp=hi-lo, selected_grid_width_pp=b-a,
                         feasible_essentially_zero_to_100=lo<1e-7 and hi>100-1e-7,
                         selected_grid_is_identification_or_confidence_interval=False))
    return rows


def corrected_decisions(cells, original_results, coverage, selected):
    idx=index(cells)
    partition={(r['state'],r['dimension']):r for r in coverage}
    output=[]
    for row in original_results['results/complete-2026-selected-and-ranges.csv']:
        state,dimension,group=(row[k] for k in ('state','dimension','group'))
        source='CES-common' if dimension=='religion' else 'CPS'
        prior_row=idx.get((source,2022,state,dimension,group))
        reference_row=idx.get((source,2024,state,dimension,group))
        affected=([partition[state,dimension]] if state!='US' else
                  [r for (s,d),r in partition.items() if d==dimension])
        incomplete=[r for r in affected if r['sample_zero_reference_groups']]
        output.append(dict(state=state,dimension=dimension,group=group,
                           source_2022_prior_n=prior_row['n'] if prior_row else 0,
                           source_2022_prior_unknown_pct=100*prior_row['unknown_weight']/prior_row['weight'] if prior_row and prior_row['weight'] else None,
                           source_2024_reference_n=reference_row['reference_n'] if reference_row else 0,
                           missing_reference_partition_states=';'.join(r['state'] for r in incomplete),
                           complete_reference_partition=not bool(incomplete),
                           model_reference_assigns_zero_share_to_source_sample_zero_groups=bool(incomplete),
                           corrected_evidence_label=('conditional_incomplete_partition_no_population_inference' if incomplete else 'conditional_source_frame_not_population_validation'),
                           conditional_pct=float(row['conditional_pct']),
                           selected_15_setting_low_pct=float(row['selected_assumption_min_pct']),
                           selected_15_setting_high_pct=float(row['selected_assumption_max_pct']),
                           exact_conditional_feasible_low_pct=float(row['aggregate_feasible_low_pct']),
                           exact_conditional_feasible_high_pct=float(row['aggregate_feasible_high_pct']),
                           prior_method='national' if dimension=='religion' else selected[dimension],
                           selected_range_is_confidence_or_identification_interval=False,
                           measured_2026_population_turnout_qualified=False,numerical_value_changed=False))
    return output


def additional_envelopes(stress):
    own=defaultdict(list)
    vectors=defaultdict(dict)
    baselines={}
    for row in stress:
        if row['difference_pp'] is not None and row['case']=='frozen-reference':
            baselines[row['state'],row['dimension'],row['group']]=row['conditional_pct']
        if row['case']=='nonuniform-unknown' and row['group']==row['case_target_group'] and row['conditional_pct'] is not None:
            own[row['state'],row['dimension'],row['group']].append(row)
        if row['conditional_pct'] is not None and row['baseline_pct'] is not None:
            key=tuple(row[k] for k in ('state','dimension','case','case_target_group','unknown_assignment_target'))
            vectors[key][row['group']]=row['conditional_pct']
    output=[]
    for (state,dimension,group),parts in sorted(own.items()):
        values=[r['conditional_pct'] for r in parts]
        output.append(dict(state=state,dimension=dimension,group=group,
                           baseline_pct=parts[0]['baseline_pct'],
                           nonuniform_min_pct=min(values),nonuniform_max_pct=max(values),
                           nonuniform_width_pp=max(values)-min(values),
                           maximum_absolute_shift_pp=max(abs(r['difference_pp']) for r in parts),
                           any_outside_original_15_setting_range=any(r['outside_original15_setting_range'] for r in parts),
                           interpretation='five hypothetical group-specific unknown assignments, others MAR; not a confidence interval'))
    pairs=defaultdict(lambda:dict(compared_cases=0,reversal=False))
    for (state,dimension,*_),values in vectors.items():
        names=sorted(values)
        for i,a in enumerate(names):
            for b in names[i+1:]:
                original=baselines[state,dimension,a]-baselines[state,dimension,b]
                current=values[a]-values[b]
                p=pairs[state,dimension,a,b]
                p['compared_cases']+=1
                p['reversal']|=original*current < -1e-10
    rankings=[dict(state=s,dimension=d,first_group=a,second_group=b,**v)
              for (s,d,a,b),v in sorted(pairs.items())]
    return output,rankings


def allocation_audit(path,cells):
    with Path(path).open(newline='') as stream:rows=list(csv.DictReader(stream))
    grouped=defaultdict(list)
    for row in rows:
        if row['state']=='US':grouped[int(row['year']),row['group']].append(row)
    idx=index(cells)
    output=[]
    for (year,group),parts in sorted(grouped.items()):
        classes=defaultdict(lambda:defaultdict(int))
        for row in parts:
            kind=('unchanged-original' if row['allocation_class']=='unchanged-original' else
                  'longitudinal-carried-value' if row['allocation_class']=='longitudinal-value' else
                  'allocated-value' if row['allocation_class'] in ('allocated-value','longitudinal-allocated-value') else
                  'other-edit-or-missing')
            for k in ('n','weight_units','yes_units','no_units','unknown_units'):
                classes[kind][k]+=int(row.get(k,0))
        full={k:sum(v[k] for v in classes.values()) for k in ('n','weight_units','yes_units','no_units','unknown_units')}
        original=idx['CPS',year,'US','overall' if group=='All' else 'income','All' if group=='All' else group]
        if full['n']!=original['n'] or not math.isclose(full['weight_units']/10000,original['weight'],rel_tol=1e-12):
            raise ValueError('Native income allocation query does not reconcile to original CPS group')
        for kind,values in sorted(classes.items()):
            total=values['weight_units']
            output.append(dict(year=year,group=group,allocation_class=kind,
                               source_n=values['n'],weighted_group_share_pct=100*total/full['weight_units'],
                               reported_voting_pct=100*values['yes_units']/total,
                               unknown_voting_pct=100*values['unknown_units']/total,
                               full_group_reported_voting_pct=100*full['yes_units']/full['weight_units'],
                               difference_from_full_group_pp=100*(values['yes_units']/total-full['yes_units']/full['weight_units']),
                               excluded_edit_class_is_unbiased_correction=False))
    return output


def verify_original_predictions(predictions, original_results):
    idx={(r['source'],str(r['prior_year']),str(r['target_year']),r['state'],r['dimension'],r['group'],r['method']):r
         for r in predictions if r['composition']=='target-supplied'}
    max_difference=0.
    for old in original_results['results/complete-historical-predictions.csv']:
        key=tuple(old[k] for k in ('source','prior_year','target_year','state','dimension','group','method'))
        max_difference=max(max_difference,abs(idx[key]['predicted_pct']-float(old['predicted_pct'])))
    if max_difference>1e-9:raise ValueError('Independent prediction reconstruction differs')
    return dict(predictions=len(original_results['results/complete-historical-predictions.csv']),maximum_difference_pp=max_difference)


def summarize(scores, stress, coverage, identification_rows, selected):
    comparisons=[]
    for dimension,method in [*selected.items(),('religion','national')]:
        source='CES-common' if dimension=='religion' else 'CPS'
        chosen=[r for r in scores if r['source']==source and r['dimension']==dimension and r['method']==method
                and r['prior_year']==2022 and r['target_year']==2024 and r['screen']==100 and r['composition']=='target-supplied'][0]
        flat=next(r for r in scores if r['source']==source and r['dimension']==dimension and r['method']=='flat-state'
                  and r['prior_year']==2022 and r['target_year']==2024 and r['screen']==100 and r['composition']=='target-supplied')
        comparisons.append(dict(dimension=dimension,selected_method=method,selected_MAE=chosen['state_macro_MAE_pp'],
                                flat_state_MAE=flat['state_macro_MAE_pp'],states=chosen['states'],cells=chosen['cells'],
                                single_supported_group_states=chosen['single_supported_group_states'],
                                source_population_coverage_pct=chosen['source_population_coverage_pct']))
    summaries={}
    for dimension in sorted({r['dimension'] for r in stress}):
        parts=[r for r in stress if r['dimension']==dimension and r['difference_pp'] is not None]
        summaries[dimension]={}
        for name in sorted({r['case'] for r in parts}):
            rows=[r for r in parts if r['case']==name]
            own=[r for r in rows if name!='nonuniform-unknown' or r['group']==r['case_target_group']]
            summaries[dimension][name]=dict(rows=len(own),median_absolute_shift_pp=statistics.median(abs(r['difference_pp']) for r in own),
                                             p90_absolute_shift_pp=quantile([abs(r['difference_pp']) for r in own],.9),
                                             max_absolute_shift_pp=max(abs(r['difference_pp']) for r in own),
                                             outside_15_setting_range=sum(r['outside_original15_setting_range'] for r in own))
    return dict(scope='post_repair_statistical_audit_not_new_population_validation',
                target2024_comparisons=comparisons,stress=summaries,
                incomplete_state_partitions=[r for r in coverage if r['sample_zero_reference_groups']],
                identification=[dict(dimension=d,cells=len(parts),near_full_width=sum(r['feasible_essentially_zero_to_100'] for r in parts),
                                     median_feasible_width_pp=statistics.median(r['feasible_width_pp'] for r in parts),
                                     median_selected_grid_width_pp=statistics.median(r['selected_grid_width_pp'] for r in parts))
                                for d in sorted({r['dimension'] for r in identification_rows})
                                for parts in [[r for r in identification_rows if r['dimension']==d and r['state']!='US']]],
                historical_score_rows=len(scores),data_error_and_design_uncertainty_identified=False)


def build(original, output, allocation=None):
    cells,inputs,old=read_original(original)
    selected=json.loads(inputs['inputs/training-selection.json'])['selected']
    benchmarks=json.loads(inputs['inputs/2026-ballot-benchmarks.json'])
    sources=source_audit(cells)
    predictions=historical(cells)
    metrics=score(predictions)
    stable=stability(predictions,selected)
    stress,coverage=scenario_stress(cells,selected,benchmarks,old)
    feasible=identification(old)
    corrected=corrected_decisions(cells,old,coverage,selected)
    missingness,rankings=additional_envelopes(stress)
    reproduction=verify_original_predictions(predictions,old)
    summary=summarize(metrics,stress,coverage,feasible,selected)
    summary.update(independent_original_prediction_reconstruction=reproduction,
                   historical_prediction_rows=len(predictions),historical_score_rows=len(metrics),
                   source_rows=len(sources),scenario_stress_rows=len(stress),selection_stability_rows=len(stable),
                   corrected_qualification_rows=len(corrected),
                   rankings=[dict(dimension=d,pairs=len(parts),reversals=sum(r['reversal'] for r in parts))
                             for d in sorted({r['dimension'] for r in rankings})
                             for parts in [[r for r in rankings if r['dimension']==d]]])
    output.mkdir(parents=True)
    for name,rows in [('complete-source-frame-audit.csv',sources),('complete-expanded-historical-predictions.csv',predictions),
                      ('complete-expanded-historical-scores.csv',metrics),('complete-selection-stability.csv',stable),
                      ('complete-2026-additional-stress.csv',stress),('complete-reference-partition-coverage.csv',coverage),
                      ('complete-identification-versus-grid.csv',feasible),
                      ('complete-corrected-evidence-decisions.csv',corrected),
                      ('complete-nonuniform-unknown-envelopes.csv',missingness),
                      ('complete-additional-rank-reversals.csv',rankings)]:
        (output/name).write_bytes(csv_body(rows))
    if allocation is not None:
        (output/'complete-national-income-allocation-audit.csv').write_bytes(csv_body(allocation_audit(allocation,cells)))
    (output/'summary.json').write_bytes(encoded(summary))
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--allocation',type=Path)
    args=parser.parse_args()
    summary=build(args.original,args.output,args.allocation)
    print(json.dumps({k:summary[k] for k in ('historical_prediction_rows','historical_score_rows','scenario_stress_rows')}))
