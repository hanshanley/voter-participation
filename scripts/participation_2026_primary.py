"""Make2026the explicit target and compare held current-election evidence honestly."""

import argparse
from collections import defaultdict
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import zipfile


MODEL_SHA='1b1333c6f3f3c78e31e5692793c8557c2755fb21e587ec2781ff2507b3f6cbe3'
BRIDGE={'Catholic':('Roman Catholic',),'Jewish':('Jewish',),
        'Mormon':('Mormon',),'Muslim':('Muslim',),
        'No religious affiliation':('Atheist','Agnostic','Nothing in particular')}


def encoded(value):return (json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()


def csv_body(rows):
    stream=io.StringIO(newline='');writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader();writer.writerows(rows);return stream.getvalue().encode()


def model_inputs(path):
    body=Path(path).read_bytes()
    if hashlib.sha256(body).hexdigest()!=MODEL_SHA:raise ValueError('Frozen2026model predecessor changed')
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        rows=list(csv.DictReader(io.StringIO(archive.read('results/complete-all-state-group-estimates.csv').decode())))
        original=archive.read('original-repair.zip')
    with zipfile.ZipFile(io.BytesIO(original)) as archive:benchmarks=json.loads(archive.read('inputs/2026-ballot-benchmarks.json'))
    if len(rows)!=1768 or len(benchmarks)!=51:raise ValueError('Incomplete2026model scope')
    return rows,benchmarks


def explicit_target(rows):
    return [dict(election_year=2026,election_date='2026-11-03',election_type='general-midterm',
                 measure='conditional_modeled_within_group_participation',**r) for r in rows]


def current_religion(rows,tables,benchmarks):
    lookup={(r['state'],r['group']):r for r in rows if r['dimension']=='religion'}
    output=[];seen=set()
    for table in tables:
        if (table['election_date']!='2026-11-03' or table['population']!='all_voters_source_subset'
                or table['question_id'] not in (264,100326) or table['within_group_turnout']):
            raise ValueError('Unexpected current-election composition estimand')
        identity=(table['state_code'],table['race_type'],table['question_id'])
        if identity in seen:raise ValueError('Duplicate2026source table')
        seen.add(identity)
        scope=table['state_code'];states=sorted(set(benchmarks)-{'DC'}) if scope=='US' else [scope]
        if any(s not in benchmarks for s in states):raise ValueError('Unqualified current poll geography')
        total=sum(benchmarks[s] for s in states)
        answers=table['answers']
        if len({a['label'] for a in answers})!=len(answers):raise ValueError('Duplicate native religion categories')
        for answer in answers:
            value=answer['native_percent']
            if answer['supplied'] and (isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value) or not 0<=value<=100):
                raise ValueError('Invalid supplied composition percentage')
        native_sum=sum(a['native_percent'] for a in answers if a['supplied'])
        for answer in answers:
            label=answer['label']
            if label not in BRIDGE:continue
            native=answer['native_percent']
            supported=answer['supplied'] and native>=0
            parts=[lookup[s,g] for s in states for g in BRIDGE[label]]
            population=sum(float(r['assumed_group_population']) for r in parts)
            model_ballots=sum(float(r['conditional_ballots']) for r in parts)
            if not math.isfinite(population) or population<=0:raise ValueError('Nonpositive assumed group population')
            numerator=total*native/100 if supported else None
            raw_rate=100*numerator/population if supported else None
            feasible=supported and 0<=raw_rate<=100
            output.append(dict(election_year=2026,election_date='2026-11-03',
                               state_code='US50' if scope=='US' else scope,race_type=table['race_type'],
                               source_question_id=table['question_id'],group=label,
                               source_voter_composition_pct=native if supported else None,
                               model_voter_composition_pct=100*model_ballots/total,
                               composition_difference_model_minus_source_pp=100*model_ballots/total-native if supported else None,
                               source_composition_sum_pct=native_sum,source_unshown_or_rounding_difference_pp=100-native_sum,
                               modeled_comparable_within_group_pct=100*model_ballots/population,
                               assumed_group_population=population,UF_2026_ballot_benchmark=total,
                               raw_poll_scaled_conditional_rate_pct=raw_rate,
                               poll_scaled_conditional_rate_pct=raw_rate if feasible else None,
                               rounding_only_raw_low_pct=total*max(0,native-.5)/population if supported else None,
                               rounding_only_raw_high_pct=total*min(100,native+.5)/population if supported else None,
                               native_rounded_zero_not_confirmed_zero=supported and native==0,
                               status='conditional_source_frame_comparison' if feasible else 'suppressed_or_infeasible_assumed_frames_not_clipped',
                               population_frame='50states_excludingDC' if scope=='US' else 'state_source_survey_population_bridge_assumed',
                               source_native_timestamp=table['source']['native_timestamp'],
                               source_url=table['source']['source_url'],source_original_sha256=table['source']['original_sha256'],
                               same_study_offices_not_independent=True,
                               measured_within_group_turnout=False,independently_population_qualified=False))
    return output


def build(inputs,output):
    pins=json.loads((inputs/'input-pins.json').read_text())
    for name,pin in pins.items():
        body=(inputs/name).read_bytes()
        if pin!=dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest()):raise ValueError('Changed2026evidence:'+name)
    model,benchmarks=model_inputs(inputs/'model-analysis.zip')
    current=explicit_target(model)
    tables=json.loads((inputs/'2026-religion-source-tables.json').read_text())
    religion=current_religion(model,tables,benchmarks)
    with (inputs/'NC-2026-native-fractions.csv').open() as stream:nc=[r for r in csv.DictReader(stream) if r['level']=='state']
    if len(nc)!=20 or any(r['election_date']!='2026-11-03' or r['eligible_population_turnout_qualified']!='False' for r in nc):
        raise ValueError('Unexpected NC2026native scope')
    coverage=[]
    for state in ['US']+sorted(benchmarks):
        matched=[r for r in religion if r['state_code']==('US50' if state=='US' else state)]
        coverage.append(dict(election_year=2026,state_code=state,modeled_group_results=sum(r['state']==state for r in current),
                             current_religion_comparison_rows=len(matched),
                             current_religion_source_status='supplied_current2026composition_not_turnout' if matched else 'no_state_specific_table_selected_not_global_absence',
                             direct_native_NC_record_fraction_rows=len(nc) if state=='NC' else 0,
                             native_NC_measure_not_legal_eligible_turnout=True,
                             historical_reference_or_backtest_not_target_election=True))
    output.mkdir(parents=True)
    for name,data in [('complete-2026-model-estimates.csv',current),('complete-2026-current-religion-comparisons.csv',religion),
                      ('complete-2026-NC-state-record-fractions.csv',nc),('complete-2026-evidence-coverage.csv',coverage)]:
        (output/name).write_bytes(csv_body(data))
    summary=dict(target_election_year=2026,target_election_date='2026-11-03',model_rows=len(current),
                 scopes=len(coverage),native_religion_tables=len(tables),current_religion_comparisons=len(religion),
                 states_with_current_religion_composition=len({r['state_code'] for r in religion}-{'US50'}),
                 native_NC_state_fraction_rows=len(nc),model_numbers_retuned=False,source_newly_acquired=False,
                 US_model_includes_DC=True,US_poll_comparisons_exclude_DC_in_both_terms=True,
                 poll_composition_not_within_group_turnout=True,
                 country2026_age=[dict(group=r['group'],conditional_pct=float(r['conditional_pct'])) for r in current if r['state']=='US' and r['dimension']=='age'])
    (output/'summary.json').write_bytes(encoded(summary));return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();print(json.dumps(build(args.inputs,args.output)))
