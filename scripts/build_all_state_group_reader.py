"""Build a self-contained country/state reader without network-dependent data."""

import argparse
import csv
import html
import json
from pathlib import Path
import zipfile


TEMPLATE='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Participation scenarios: every state and supported group</title>
<style>
:root{color-scheme:light;background:#F2EFE7;color:#1A1A1A;font:17px/1.5 Georgia,serif}*{box-sizing:border-box}body{max-width:980px;margin:0 auto;padding:32px 22px 60px}h1{font-size:clamp(28px,5vw,42px);line-height:1.15;font-weight:normal;margin:0 0 12px}h2{font-size:24px;font-weight:normal}p{max-width:75ch}a{color:#3D6F8C}header{border-bottom:1px solid #aaa79f;padding-bottom:22px}.definition{font-family:system-ui,sans-serif;font-size:15px;max-width:75ch}.controls{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:26px 0}label{display:block;font:15px/1.4 system-ui,sans-serif}select{font:17px system-ui,sans-serif;color:inherit;background:#F7F5F0;border:1px solid #8a877f;border-radius:0;padding:11px;width:100%;margin-top:7px;min-width:0}.row{border-top:1px solid #c9c6bd;padding:18px 0}.row-head{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:18px;align-items:baseline}.group{font-size:21px;margin:0}.point{font:24px/1.3 Georgia,serif;font-variant-numeric:tabular-nums;white-space:nowrap}.range,.support{font:15px/1.5 system-ui,sans-serif;margin:7px 0;max-width:78ch}.support{color:#55534d}.warning{font:15px/1.5 system-ui,sans-serif;color:#7f3928}details{margin-top:24px;border-top:1px solid #aaa79f;padding-top:14px}summary{cursor:pointer;min-height:32px}footer{margin-top:30px;font:15px/1.5 system-ui,sans-serif}.view-title{margin:0 0 9px}.note{font:15px/1.5 system-ui,sans-serif}@media(max-width:550px){body{padding:24px 16px 40px}.controls{grid-template-columns:1fr;gap:14px}.group{font-size:19px}.point{font-size:22px}.row-head{gap:12px}.range,.support{font-size:15px}}
</style><body><header><h1>Participation scenarios</h1><p>Every state and supported group, with the assumptions visible.</p>
<p class="definition"><strong>Not measured 2026 turnout.</strong> These estimates distribute a state's retained ballot benchmark using historical survey patterns and an assumed population frame. Missing source cases are explicitly modeled through national borrowing, not new observations.</p></header>
<div class="controls"><label>Geography<select id="geography" disabled>@@OPTIONS@@</select></label><label>Group dimension<select id="dimension" disabled><option value="age">Age</option><option value="race">Race / Hispanic ethnicity</option><option value="sex">Source-defined sex</option><option value="education">Education</option><option value="income">Family income</option><option value="religion">Religious affiliation</option></select></label></div>
<h2 class="view-title" id="view-title">United States · Age</h2><p class="note">Conditional participation percentage within each assumed group. Groups in different dimensions overlap and must not be added.</p>
<main id="rows" aria-live="polite">@@FALLBACK@@</main><noscript><p>JavaScript is off. The national age reference is shown above; the complete download includes every state/group result.</p></noscript>
<details><summary>What the ranges and support mean</summary><p>The expanded stress range varies historical method, prior/reference year, population, ballot benchmark, national reference borrowing, contrast and group-specific unknown participation. It is not a confidence interval or complete uncertainty. Exact aggregate-compatible feasible limits are shown separately.</p><p>Reference cases are from 2024; prior-anchor cases are from the stated historical election. A zero is no observed source cases, not zero population or zero turnout. Current population validity remains unqualified. Source-defined family income is not household income; CPS sex is not harmonized survey gender.</p><p>Temporal pooling was chosen using rolling 2020/2022 comparisons, not 2026 partisan returns. All 2024 outcomes have already been inspected; later scores are exploratory. Some individual state/group errors worsen even when average error improves. Income and religion keep the simpler national prior.</p></details>
<footer><a href="https://github.com/hanshanley/voter-participation/releases/tag/all-state-group-pooling-20261210">Complete analysis, all queries and reproducible download</a><p>This reader works entirely offline. No respondent records, personal religious classifications or new precinct allocations are included.</p></footer>
<script id="data" type="application/json">@@DATA@@</script><script>
const payload=JSON.parse(document.querySelector('#data').textContent);const geography=document.querySelector('#geography');const dimension=document.querySelector('#dimension');const rows=document.querySelector('#rows');
const labels={age:'Age',race:'Race / Hispanic ethnicity',sex:'Source-defined sex',education:'Education',income:'Family income',religion:'Religious affiliation'};
const order={income:['Under $30,000','$30,000-$49,999','$50,000-$99,999','$100,000-$149,999','$150,000 or more'],education:['Less than 9th grade','9th-12th grade, no diploma','High school / GED',"Some college / associate's degree","Bachelor's degree or more"],religion:['Protestant','Roman Catholic','Mormon','Eastern or Greek Orthodox','Jewish','Muslim','Buddhist','Hindu','Atheist','Agnostic','Nothing in particular','Something else','Religion not supplied']};
function node(tag,text,className){const el=document.createElement(tag);el.textContent=text;if(className)el.className=className;return el}
function render(){const state=geography.value;const field=dimension.value;rows.replaceChildren();document.querySelector('#view-title').textContent=payload.names[state]+' · '+labels[field];
const selected=payload.rows.filter(r=>r.state===state&&r.dimension===field);if(order[field])selected.sort((a,b)=>order[field].indexOf(a.group)-order[field].indexOf(b.group));
for(const r of selected){const row=document.createElement('article');row.className='row';row.dataset.group=r.group;row.dataset.point=r.conditional_pct;row.dataset.low=r.expanded_stress_min_pct;row.dataset.high=r.expanded_stress_max_pct;const head=document.createElement('div');head.className='row-head';head.append(node('h3',r.group,'group'),node('div',Number(r.conditional_pct).toFixed(1)+'%','point'));row.append(head);
row.append(node('p','Expanded assumption stress: '+Number(r.expanded_stress_min_pct).toFixed(1)+'–'+Number(r.expanded_stress_max_pct).toFixed(1)+'%','range'));
row.append(node('p','Exact aggregate-compatible limits: '+Number(r.exact_conditional_feasible_low_pct).toFixed(1)+'–'+Number(r.exact_conditional_feasible_high_pct).toFixed(1)+'%','support'));
row.append(node('p','2024 reference cases: '+Number(r.reference_cases).toLocaleString('en-US')+'; '+r.prior_anchor+' prior-anchor cases: '+Number(r.prior_anchor_cases).toLocaleString('en-US')+'. Method: '+(r.method==='national'?'national pattern':'historically pooled')+'.','support'));
if(r.reference_sample_zero==='True')row.append(node('p',state==='US'?'At least one state has no local reference cases for this group. Its share is modeled through national borrowing; the country total includes all 51 state/DC models.':'No local reference cases. This group’s reference share is modeled through national borrowing, not observed locally.','warning'));
rows.append(row)}rows.dataset.state=state;rows.dataset.dimension=field;}
geography.disabled=false;dimension.disabled=false;geography.addEventListener('change',render);dimension.addEventListener('change',render);render();
</script></body></html>'''


EVIDENCE_SCRIPT='''
function renderEvidence(state,field){const box=document.querySelector('#current-evidence');box.replaceChildren();
if(field==='religion'){const evidence=payload.evidence.filter(r=>r.state_code===(state==='US'?'US50':state));
box.append(node('h2','2026 survey evidence'+(state==='US'?' · 50 states, excluding D.C.':'')));
if(!evidence.length){box.append(node('p','No state-specific table is supplied in this retained study. The 2026 estimates below remain modeled; national survey shares have not been assigned to this state.','note'));return}
box.append(node('p','Voter-composition shares are not within-group turnout. The alternative rate scales those shares by 2026 ballots and the assumed group population. Different office/question views are the same study, not independent samples.','note'));
const sources=[...new Set(evidence.map(r=>r.race_type+'|'+r.source_question_id))].sort((a,b)=>Number(b.split('|')[1])-Number(a.split('|')[1])||a.localeCompare(b));
for(const [i,key] of sources.entries()){const parts=evidence.filter(r=>r.race_type+'|'+r.source_question_id===key);const details=document.createElement('details');details.open=i===0;const first=parts[0];details.append(node('summary',({HG:'House',SG:'Senate',GG:'Governor'}[first.race_type]||first.race_type)+' survey context · '+(first.source_question_id==='100326'?'detailed religion':'broad religion')));
for(const r of parts){const supplied=r.source_voter_composition_pct!=='';const value=r.poll_scaled_conditional_rate_pct===''?(supplied?'infeasible assumed frames; not clipped':'not supplied'):Number(r.poll_scaled_conditional_rate_pct).toFixed(1)+'%';const evidenceRow=node('p',r.group+': '+(supplied?Number(r.source_voter_composition_pct).toFixed(0)+'% of 2026 poll voters':'2026 poll share not supplied')+'; ballot-scaled/reference-population scenario '+value+'.','range');Object.assign(evidenceRow.dataset,{office:r.race_type,question:r.source_question_id,group:r.group,share:r.source_voter_composition_pct,rate:r.poll_scaled_conditional_rate_pct});details.append(evidenceRow)}
details.append(node('p','Native source timestamp: '+first.source_native_timestamp+'. Rounded shares and population correspondence remain uncertain. No confidence interval is supplied.','support'));box.append(details)}
}else if(state==='NC'&&['age','race','sex'].includes(field)){const kinds={age:['age'],race:['race_code','ethnic_code'],sex:['sex_code']};const evidence=payload.nc.filter(r=>kinds[field].includes(r.dimension));
box.append(node('h2','Official NC 2026 record fractions'));
box.append(node('p','History credits divided by the election-day registration stock—not eligible-population turnout or necessarily unique ballots. These native categories/age boundaries are not matched to the modeled groups below. Race and ethnicity are separate, overlapping partitions.','note'));
for(const r of evidence)box.append(node('p',r.dimension+' · '+(r.group_code||'native blank')+': '+Number(r.source_registered_fraction_pct).toFixed(1)+'% ('+Number(r.history_credits).toLocaleString('en-US')+' history credits / '+Number(r.election_day_registration_stock).toLocaleString('en-US')+' registered source records).','support'));
}}
'''


def build(original,results,output,*,focus2026=False):
    with (results/('complete-2026-model-estimates.csv' if focus2026 else 'complete-all-state-group-estimates.csv')).open() as stream:rows=list(csv.DictReader(stream))
    with zipfile.ZipFile(original) as archive:uf=json.loads(archive.read('inputs/UF-original-qualified-frame.json'))
    names={r['state_code']:r['state'] for r in uf['rows']};names['US']='United States'
    scopes=['US']+sorted((s for s in names if s!='US'),key=lambda s:names[s])
    options=''.join('<option value="'+html.escape(s)+'">'+html.escape(names[s])+'</option>' for s in scopes)
    fallback=''.join('<article class="row"><div class="row-head"><h3 class="group">'+html.escape(r['group'])+'</h3><div class="point">'+format(float(r['conditional_pct']),'.1f')+'%</div></div><p class="range">Conditional modeled reference; not observed turnout.</p></article>' for r in rows if r['state']=='US' and r['dimension']=='age')
    payload=dict(names=names,rows=rows);template=TEMPLATE
    if focus2026:
        if any(r['election_year']!='2026' or r['election_date']!='2026-11-03' for r in rows):raise ValueError('Reader target must be explicit2026')
        with (results/'complete-2026-current-religion-comparisons.csv').open() as stream:payload['evidence']=list(csv.DictReader(stream))
        with (results/'complete-2026-NC-state-record-fractions.csv').open() as stream:payload['nc']=list(csv.DictReader(stream))
        template=template.replace('Participation scenarios: every state and supported group','2026 participation estimates: every state and supported group')
        template=template.replace('<h1>Participation scenarios</h1><p>Every state and supported group, with the assumptions visible.</p>',
                                  '<h1>2026 participation estimates</h1><p>November 3, 2026 general election · Country, all 50 states and D.C.</p>')
        template=template.replace('<strong>Not measured 2026 turnout.</strong>', '<strong>Model-estimated, not observed group turnout.</strong> The target is 2026; 2024 is a reference year and historical test, not the result year.')
        template=template.replace('United States · Age</h2>','2026 · United States · Age</h2>')
        template=template.replace('Conditional participation percentage within each assumed group.','2026 conditional participation percentage within each assumed group.')
        template=template.replace('<main id="rows"','<section id="current-evidence"></section><main id="rows"')
        template=template.replace("payload.names[state]+' · '+labels[field]","'2026 · '+payload.names[state]+' · '+labels[field]")
        template=template.replace('rows.dataset.dimension=field;}', 'rows.dataset.dimension=field;renderEvidence(state,field);}')
        template=template.replace('geography.disabled=false;',EVIDENCE_SCRIPT+'\ngeography.disabled=false;')
        template=template.replace('all-state-group-pooling-20261210','participation2026-primary-20261210')
    data=json.dumps(payload,sort_keys=True,separators=(',',':')).replace('<',r'\u003c')
    body=template.replace('@@OPTIONS@@',options).replace('@@FALLBACK@@',fallback).replace('@@DATA@@',data).encode()
    with output.open('xb') as stream:stream.write(body)
    return len(body)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('original','results','output'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--focus2026',action='store_true')
    args=parser.parse_args();print(build(args.original,args.results,args.output,focus2026=args.focus2026))
