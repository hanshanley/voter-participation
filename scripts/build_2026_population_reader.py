"""Build an offline2026population-reference comparison without promoting a new default."""

import argparse
import csv
import html
import io
import json
from pathlib import Path
import zipfile

PAGE='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>2026 participation: population references</title>
<style>:root{background:#F2EFE7;color:#1A1A1A;font:17px/1.5 Georgia,serif}*{box-sizing:border-box}body{max-width:980px;margin:auto;padding:28px 20px 50px}h1{font-size:clamp(28px,5vw,40px);font-weight:normal;line-height:1.15}h2{font-size:24px;font-weight:normal}p{max-width:76ch}.note,label,summary,footer,.metric{font:15px/1.5 system-ui,sans-serif}.controls{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:26px 0}label{min-width:0}select{font:17px system-ui,sans-serif;padding:11px;width:100%;margin-top:7px;background:#F7F5F0;color:inherit;border:1px solid #8a877f;min-width:0}.row{border-top:1px solid #c9c6bd;padding:17px 0}.row h3{margin:0 0 12px;font-size:21px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px}.metric{display:flex;flex-direction:column;justify-content:space-between}.number{font:24px Georgia,serif;display:block;margin:4px 0}.warning{font:14px/1.5 system-ui,sans-serif;color:#7f3928}details{margin:22px 0;border-top:1px solid #aaa79f;padding-top:14px}summary{cursor:pointer;min-height:32px}.diagnostic{font:15px/1.5 system-ui,sans-serif}a{color:#3D6F8C}footer{margin-top:28px}@media(max-width:550px){body{padding:22px 16px 40px}.controls{grid-template-columns:1fr;gap:14px}.pair{gap:16px}.metric{font-size:14px}}</style>
<body><header><h1>2026 participation: population references</h1><p>Same retained 2026 ballot totals. Different assumed group populations.</p><p class="note"><strong>Both columns are conditional model estimates, not measured group turnout.</strong> The eligible-frame scenario applies older survey group shares to each state's estimated 2026 voting-eligible population. It does not identify those groups' actual eligible populations.</p></header>
<div class="controls"><label>Geography<select id="geography" disabled>@@OPTIONS@@</select></label><label>Group dimension<select id="dimension" disabled><option value="age">Age</option><option value="race">Race / Hispanic ethnicity</option><option value="sex">Source-defined sex</option><option value="education">Education</option><option value="income">Family income</option><option value="religion">Religious affiliation</option></select></label></div>
<h2 id="selection">2026 · United States · Age</h2><p class="note">Within-group participation percentages. Different demographic dimensions overlap; do not add them.</p>
<main id="rows" aria-live="polite">@@FALLBACK@@</main><noscript><p>JavaScript is off. Country age comparisons remain above; complete tables contain every state/group.</p></noscript>
<details id="cohort"><summary>Age-cohort and survival diagnostics—not a replacement estimate</summary><p class="note">A two-year age reference includes source-age16/17citizens as prospective adults. Its survival-adjusted version uses national CDC period life tables published before each target election. Topcoded80-84and85+ages use explicit stationary-life-table mixtures, not fabricated exact ages. No individual deaths, state/citizen-specific survival, migration or naturalization are identified.</p><p class="note">Survival improves age-composition errors in these exploratory historical comparisons, but not turnout accuracy consistently. All target outcomes were already seen. The original points remain retained, not silently replaced or independently validated.</p></details>
<details><summary>Denominators, uncertainty and complete evidence</summary><p class="note" id="country-control">@@CONTROL@@</p><p class="note">Estimated eligible population, CPS civilian adult citizens and registration stocks are different frames. Neither comparison is a confidence interval. The complete CSVs include exact aggregate-compatible bounds, every historical prediction and negative state comparison. Sparse references retain national borrowing; no state estimates are assigned to precincts.</p><p class="note">Fresh CPS2026files could not be acquired because of a standing download-host access hold. The retained CPS originals and newly acquired CDC life tables are identified separately. Research delivery does not change the live website default.</p></details>
<footer><a href="https://github.com/hanshanley/voter-participation/releases/tag/participation2026-population-20261210">Complete new results, source inputs and offline replay</a><p><a href="https://github.com/hanshanley/voter-participation/releases/tag/participation2026-primary-20261210">Retained2026reader and current-election source comparisons</a></p></footer>
<script type="application/json" id="data">@@DATA@@</script><script>
const payload=JSON.parse(document.querySelector('#data').textContent);const geography=document.querySelector('#geography'),dimension=document.querySelector('#dimension'),rows=document.querySelector('#rows');
const labels={age:'Age',race:'Race / Hispanic ethnicity',sex:'Source-defined sex',education:'Education',income:'Family income',religion:'Religious affiliation'};
const order={income:['Under $30,000','$30,000-$49,999','$50,000-$99,999','$100,000-$149,999','$150,000 or more'],education:['Less than 9th grade','9th-12th grade, no diploma','High school / GED',"Some college / associate's degree","Bachelor's degree or more"],religion:['Protestant','Roman Catholic','Mormon','Eastern or Greek Orthodox','Jewish','Muslim','Buddhist','Hindu','Atheist','Agnostic','Nothing in particular','Something else','Religion not supplied']};
function node(tag,text,cls){const n=document.createElement(tag);n.textContent=text;if(cls)n.className=cls;return n}
function render(){const state=geography.value,field=dimension.value;rows.replaceChildren();document.querySelector('#selection').textContent='2026 · '+payload.names[state]+' · '+labels[field];document.querySelector('#cohort').hidden=field!=='age';const selected=payload.baseline.filter(r=>r.state===state&&r.dimension===field);if(order[field])selected.sort((a,b)=>order[field].indexOf(a.group)-order[field].indexOf(b.group));
for(const r of selected){const current=payload.alternatives.filter(a=>a.state===state&&a.dimension===field&&a.group===r.group);const eligible=current.find(a=>a.case==='2026_VEP_static_composition');const card=node('article','','row');card.dataset.group=r.group;card.dataset.baseline=r.conditional_pct;card.dataset.eligible=eligible.conditional_pct;card.append(node('h3',r.group));const pair=node('div','','pair');for(const [label,value,cls] of [['Retained citizen-reference',r.conditional_pct,'baseline'],['2026 eligible-frame scenario',eligible.conditional_pct,'eligible']]){const m=node('div',label,'metric');m.append(node('strong',Number(value).toFixed(1)+'%','number '+cls));pair.append(m)}card.append(pair);
if(field==='age'){const naive=current.find(a=>a.case==='2026_VEP_cohort_age'),survival=current.find(a=>a.case==='2026_VEP_survival_age');card.dataset.naive=naive.conditional_pct;card.dataset.survival=survival.conditional_pct;const detail=document.createElement('details');detail.append(node('summary','Age-reference diagnostics'));detail.append(node('p','Two-year aging: '+Number(naive.conditional_pct).toFixed(1)+'%; with period-life-table survival: '+Number(survival.conditional_pct).toFixed(1)+'%.','diagnostic'));card.append(detail)}
if(r.reference_sample_zero==='True')card.append(node('p',state==='US'?'Includes states with no local source cases; their group references are modeled through national borrowing.':'No local source reference cases; nationally borrowed, not observed.','warning'));rows.append(card)}rows.dataset.state=state;rows.dataset.dimension=field;}
geography.disabled=false;dimension.disabled=false;geography.addEventListener('change',render);dimension.addEventListener('change',render);render();
</script></body></html>'''


def build(inputs,results,output):
    with zipfile.ZipFile(inputs/'prior2026-analysis.zip') as archive:
        baseline=list(csv.DictReader(io.StringIO(archive.read('results/complete-2026-model-estimates.csv').decode())))
        with zipfile.ZipFile(io.BytesIO(archive.read('inputs/model-analysis.zip'))) as pooled:
            with zipfile.ZipFile(io.BytesIO(pooled.read('original-repair.zip'))) as repaired:uf=json.loads(repaired.read('inputs/UF-original-qualified-frame.json'))
    names={r['state_code']:r['state'] for r in uf['rows']};names['US']='United States'
    with (results/'complete-2026-population-alternatives.csv').open() as stream:alternatives=list(csv.DictReader(stream))
    summary=json.loads((results/'summary.json').read_text());control=summary['population_control']
    message=(f"The native UF national eligible-population estimate is {control['native_US_VEP']:,}; its state sum is {control['state_sum_VEP']:,}. "
             f"The {control['native_US_minus_state_sum']:,} difference is not equal to the separately supplied {control['native_US_eligible_overseas']:,} overseas estimate. "
             f"The national/state ineligible-felon estimates differ by {control['national_minus_state_felon_estimates']:,}; displayed noncitizen percentages imply another {float(control['state_minus_national_implied_noncitizen_mass']):,.1f} difference. "
             "These native component aggregation differences explain the arithmetic apart from rounding, not why the source aggregates differ. Country scenarios sum state frames; no gap is assigned to states or groups.")
    fallback=[]
    for r in baseline:
        if r['state']=='US' and r['dimension']=='age':
            alt=next(a for a in alternatives if a['state']=='US' and a['dimension']=='age' and a['group']==r['group'] and a['case']=='2026_VEP_static_composition')
            fallback.append('<article class="row"><h3>'+html.escape(r['group'])+'</h3><p class="note">Retained citizen-reference: '+format(float(r['conditional_pct']),'.1f')+'%;2026eligible-frame scenario: '+format(float(alt['conditional_pct']),'.1f')+'%.</p></article>')
    options=''.join('<option value="'+html.escape(s)+'">'+html.escape(names[s])+'</option>' for s in ['US']+sorted((s for s in names if s!='US'),key=lambda s:names[s]))
    data=json.dumps(dict(names=names,baseline=baseline,alternatives=alternatives),sort_keys=True,separators=(',',':')).replace('<',r'\u003c')
    output.write_bytes(PAGE.replace('@@OPTIONS@@',options).replace('@@FALLBACK@@',''.join(fallback)).replace('@@CONTROL@@',html.escape(message)).replace('@@DATA@@',data).encode())


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('inputs','results','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args();build(args.inputs,args.results,args.output)
