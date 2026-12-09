"""Build a self-contained, national-first research reader with state drill-down."""

import argparse
import json
from pathlib import Path

HTML = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>National demographic turnout pilot | The Margin of Error</title>
<style>
:root{color-scheme:light;--paper:#f2efe7;--ink:#1a1a1a;--muted:#6b6b6b;--rule:#d6d3cc;--accent:#c85a3d;--blue:#3d6f8c}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 Georgia,serif}
main{max-width:1080px;padding:38px 26px 70px;margin:auto}h1{font-size:clamp(28px,4vw,42px);line-height:1.15;font-weight:400;margin:.4em 0}
h2{font-size:25px;font-weight:400;margin:1.5em 0 .4em}h3{font-size:21px;font-weight:400}p{max-width:78ch;margin:.7em 0}
.eyebrow,.small,figcaption,label,select,table,summary,button{font-family:Arial,sans-serif}.eyebrow,.small,figcaption{font-size:14px;color:var(--muted)}
.eyebrow{letter-spacing:.03em}a{color:inherit;text-underline-offset:3px;text-decoration-color:var(--accent)}
.controls{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:26px 0}
label{display:grid;gap:7px;min-width:0;font-size:14px;color:var(--muted)}select,button{min-height:44px;background:transparent;color:var(--ink);border:1px solid #aaa59a;border-radius:0;padding:9px;font-size:15px;width:100%}
button{cursor:pointer}.research-note{border-top:2px solid var(--ink);border-bottom:1px solid var(--rule);padding:10px 0;margin:20px 0}
table{width:100%;border-collapse:collapse;font-size:15px;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:13px 10px;border-bottom:1px solid var(--rule);vertical-align:top}
thead th{font-size:13px}tbody th{font-weight:400;width:43%}.numeric{text-align:right}td small,th small{display:block;color:var(--muted);font-size:12px;margin-top:3px;font-weight:400}
caption{text-align:left;font-size:14px;color:var(--muted);margin:14px 0}.source-note{font:14px/1.65 Arial,sans-serif;color:var(--muted)}
details{border-top:1px solid var(--rule);padding:15px 0}summary{cursor:pointer;font-size:15px}figure{margin:32px 0}img{display:block;max-width:100%;height:auto}figcaption{margin-top:8px}
.table-wrap{overflow-x:auto}#held{font:16px/1.7 Arial,sans-serif;padding:16px 0}footer{margin-top:45px;padding-top:20px;border-top:1px solid var(--rule)}[hidden]{display:none!important}
@media(max-width:700px){main{padding:24px 15px 50px}.controls{grid-template-columns:repeat(2,minmax(0,1fr));gap:13px}h2{font-size:23px}th,td{padding:11px 6px}table{font-size:14px}tbody th{width:42%}td small,th small{font-size:12px}figure{margin-inline:0}}
</style></head><body><main>
<header><p class="eyebrow">The Margin of Error · Research pilot · December 2026</p>
<h1>Participation within demographic groups</h1>
<p>Start with the United States, then inspect individual states. Historical survey descriptions and 2026 conditional models are kept separate.</p>
<p class="small">The percentages describe voting <em>within a group</em>, not that group's share of all voters. No party-choice estimates are shown here.</p></header>
<div class="controls">
<label>Evidence<select id="evidence"><option value="history">Historical survey</option><option value="scenario">2026 model scenario</option></select></label>
<label>Breakdown<select id="dimension"><option value="age_group">Age</option><option value="race_ethnicity">Race / Hispanic origin</option><option value="religion">Religion</option></select></label>
<label>Place<select id="scope"></select></label>
<label>Election year<select id="year"></select></label>
</div>
<label id="religion-control" hidden style="max-width:380px">Religion measure<select id="religion-measure"><option value="self">Says they voted · year weights</option><option value="record">Has a voter-file record · year weights</option><option value="post">Says they voted · post-wave weights</option></select></label>
<section aria-live="polite"><h2 id="selection"></h2><p id="definition"></p><p id="research" class="research-note" hidden></p>
<p id="held" hidden></p><div class="table-wrap" id="results"><table><caption id="table-caption"></caption><thead id="table-head"></thead><tbody id="table-body"></tbody></table></div>
<p id="source-note" class="source-note"></p></section>
<details><summary>What the 2026 scenarios assume</summary>
<p>The age/race model uses the frozen 2024 Census CPS civilian noninstitutionalized adult-citizen population as a reference. Historical group contrasts are shifted to match each state's UF ballot benchmark. This assumes a population-frame correspondence; it is not a verified match to legal voting eligibility or 2026 group populations.</p>
<p>Religion uses directly reported national CES religious affiliation, not a Census religion count or a person's location. The scenario scales those survey shares to the CPS reference total. No religious identity is assigned to a precinct or a person, and state religion scenarios remain held.</p>
<p>The sensitivity grid varies source/reference year, nonresponse assignments, half/base/double prior contrasts and hypothetical ±3% ballot benchmarks. The exact feasible ranges use only the specified group populations and aggregate totals. These ranges are groupwise and are not jointly attainable at every extreme.</p>
<p>Neither range is a confidence interval, nor does it cover all sampling, source, measurement, population-transport or frame uncertainty. Matching total ballots is a constraint, not validation of individual turnout.</p></details>
<details><summary>What the precinct backtest can tell us</summary><p>The North Carolina backtest hides 2024 group participation counts and holds out entire counties. The fit receives group registration margins and aggregate participation totals, not the hidden group outcomes. Historical priors come from 2022.</p>
<p>Both source partitions and the population frame must reconcile. These are native registered-voter source aggregates, not Census citizen populations or new 2026 precinct estimates. Bad/unassigned units stay outside the model. The complete admission decisions, fits and predictions remain in the download.</p>
<p id="ecology-note"></p></details>
<h2>The evidence behind the pilot</h2>
<figure><picture><source media="(max-width:700px)" srcset="figures/national-CPS-age-race-mobile.website.svg"><img src="figures/national-CPS-age-race.website.svg" alt="National CPS reported voting by age and race in 2022 and 2024." loading="lazy"></picture><figcaption>CPS survey outcomes, with unknown/noninterview cases retained in the denominator.</figcaption></figure>
<figure><picture><source media="(max-width:700px)" srcset="figures/national-CES-religion-mobile.website.svg"><img src="figures/national-CES-religion.website.svg" alt="CES religious groups: reported voting and voting-file record are different measures." loading="lazy"></picture><figcaption>Identical year-specific survey weights are used for both plotted CES measures. No matching record does not confirm abstention.</figcaption></figure>
<figure><picture><source media="(max-width:700px)" srcset="figures/precinct-inference-backtest-mobile.website.svg"><img src="figures/precinct-inference-backtest.website.svg" alt="Historical priors reduce held-out ecological allocation errors; totals alone are not enough." loading="lazy"></picture><figcaption>One-state historical backtest, conditional on known aggregate totals. All prespecified strengths, including poor fits, remain in the complete results.</figcaption></figure>
<footer><h2>Complete data and reproduction</h2><p><a href="https://github.com/hanshanley/voter-participation/releases/download/national-demographic-pilot-20261209/complete-analysis.zip" download>Complete pilot: every query, scenario, admission decision, source aggregate, code and tests (ZIP)</a></p>
<p class="small">Census CPS 2022/2024 public aggregates; CES cumulative 2006-2024 version 10 via UC Berkeley SDA; UF Election Lab 2026 source-defined ballot benchmarks; held public North Carolina registration/history aggregates. This pilot does not modify the live participation model or certify completed 2026 demographic turnout.</p></footer>
<noscript><p>Interactive selections require JavaScript. The figures above and every national/state query in the complete ZIP remain available.</p></noscript>
</main><script type="application/json" id="pilot-data">__DATA__</script>
<script>
const data=JSON.parse(document.getElementById('pilot-data').textContent), $=id=>document.getElementById(id);
const names=__NAMES__, groups={age_group:'Age',race_ethnicity:'Race / Hispanic origin',religion:'Religion'};
const format=value=>value===null||value===undefined?'Unavailable':Number(value).toFixed(1)+'%';
const el=(tag,text)=>{const node=document.createElement(tag);if(text!==undefined)node.textContent=text;return node;};
for(const [value,name] of [['US','United States'],...Object.entries(names).sort((a,b)=>a[1].localeCompare(b[1]))]){const option=el('option',name);option.value=value;$('scope').append(option);}
function render(){
 const kind=$('evidence').value, dimension=$('dimension').value, scope=$('scope').value;
 const preferred=$('year').value||'2024', years=kind==='scenario'?['2026']:dimension==='religion'?data.metadata.CES_national_religion_years.map(String):['2022','2024'];
 $('year').replaceChildren(...years.map(year=>{const option=el('option',year);option.value=year;return option;}));
 $('year').value=years.includes(preferred)?preferred:years.at(-1);const year=Number($('year').value);
 $('religion-control').hidden=kind!=='history'||dimension!=='religion';
 $('selection').textContent=(scope==='US'?'United States':names[scope])+' · '+year+' · '+groups[dimension];
 $('table-body').replaceChildren();$('table-head').replaceChildren();$('held').hidden=true;$('results').hidden=false;
 $('research').hidden=kind!=='scenario';
 $('research').textContent='Conditional research scenario—not measured 2026 group turnout. Colored/model ranges describe selected assumptions, not confidence intervals. The reference population is frozen, not an observed 2026 group count.';
 let rows=[];
 if(kind==='scenario'){
  rows=data.scenarios.filter(row=>row.state_code===scope&&row.dimension===dimension);
  $('definition').textContent='Modeled ballots divided by the specified group reference population. State totals constrain the result; they do not identify which members voted.';
  $('table-caption').textContent='Central scenario / selected assumption range';
  const head=el('tr');for(const text of ['Group','Scenario / sensitivity'])head.append(el('th',text));$('table-head').append(head);
  for(const row of rows){
   const tr=el('tr'),th=el('th',row.group);th.scope='row';
   const td=el('td');td.className='numeric';
   if(row.conditional_voting_pct==null){td.textContent='Not estimated';}
   else if(dimension==='religion'&&!row.source_supported){td.textContent='Source support held';}
   else{td.append(el('strong',format(row.conditional_voting_pct)),el('small',format(row.sensitivity_min_pct)+' to '+format(row.sensitivity_max_pct)));}
   if(row.small_reference_sample)th.append(el('small','Sparse survey reference; not a precise local population count'));
   if(row.exact_feasible_min_pct!=null)td.append(el('small','Totals alone: '+format(row.exact_feasible_min_pct)+' to '+format(row.exact_feasible_max_pct)));
   tr.append(th,td);$('table-body').append(tr);
  }
  $('source-note').textContent=dimension==='religion'?'National CES religion shares and historical survey priors; no religious population is inferred from precinct geography. The full source and matching assumptions remain material.':'CPS 2024 reference composition, partially pooled CPS 2022 prior and source-defined UF state/DC ballot benchmarks. This is not a legal-VEP or registered-voter denominator.';
  if(dimension==='religion'&&scope!=='US'){ $('held').textContent='State religion scenarios are held: no reviewed state religion population reference has been admitted. This is not zero turnout.';$('held').hidden=false;$('results').hidden=true; }
 }else if(dimension==='religion'){
  const query={self:'reported-year-weight',record:'validated-year-weight',post:'reported-post-weight'}[$('religion-measure').value];
  rows=data.CES.filter(row=>row.year===year&&row.query===query);
  rows.sort((a,b)=>(a.group_code==='.'?99:Number(a.group_code))-(b.group_code==='.'?99:Number(b.group_code)));
  $('definition').textContent=$('religion-measure').value==='record'?'Share of each weighted adult-citizen survey group with a voting-file record. No record includes unmatched files and does not establish abstention.':'Share of each weighted adult-citizen survey group reporting that they voted. It is not independently verified population turnout.';
  $('source-note').textContent='CES national source only. Unknown outcomes stay in the full selected weighted base. Do not compare CPS and CES levels as if they were one survey. For 2024, this cumulative release supplies neither validated turnout nor post-wave weights.';
  if(scope!=='US'){ $('held').textContent='This CES religion pilot is national. It does not supply a qualified state religion estimate; no demographic identities are assigned from geography.';$('held').hidden=false;$('results').hidden=true; }
 }else{
  rows=data.CPS.filter(row=>row.year===year&&row.dimension===dimension&&row.state_code===scope);
  const order=data.scenarios.filter(row=>row.state_code==='US'&&row.dimension===dimension).map(row=>row.group);
  rows.sort((a,b)=>order.indexOf(a.group)-order.indexOf(b.group));
  $('definition').textContent='Reported voting divided by all weighted civilian noninstitutionalized adult citizens in that group. Unknown/noninterview outcomes remain in the denominator.';
  $('source-note').textContent='Census CPS descriptive survey estimate, not legal eligibility, a registered-voter rate or a ballot-file count. No design-based confidence intervals are estimated here. Headline support requires 100 source cases and 30 in each yes/no outcome; full values and diagnostics are retained in the ZIP.';
 }
 if(kind==='history'){
  $('table-caption').textContent=dimension==='religion'?'CES source description · '+$('religion-measure').selectedOptions[0].textContent:'CPS source-reported voting, not share of the electorate';
  const measure=dimension==='religion'&&$('religion-measure').value==='record'?'Voting record (%)':'Reported voting (%)';
  const head=el('tr');for(const text of ['Group',measure,'Unresolved (%)'])head.append(el('th',text));$('table-head').append(head);
  for(const row of rows){const tr=el('tr'),th=el('th',row.group);th.scope='row';th.append(el('small','Source cases: '+row.source_cases.toLocaleString('en-US')));
   const value=dimension==='religion'?row.source_weighted_positive_pct:row.reported_voting_pct, unknown=dimension==='religion'?row.source_weighted_unknown_pct:row.unknown_pct;
   const td=el('td',value==null?'Not available':row.supported?format(value):'Support held');td.className='numeric';const missing=el('td',dimension==='religion'&&row.disposition==='outcome_not_available_not_zero'?'Not in release':format(unknown));missing.className='numeric';tr.append(th,td,missing);$('table-body').append(tr);}
 }
 if(!rows.length&& !$('results').hidden){$('held').textContent='No admitted source rows for this selection. Missing is not zero.';$('held').hidden=false;$('results').hidden=true;}
}
for(const id of ['evidence','dimension','scope','year','religion-measure'])$(id).addEventListener('change',render);
$('ecology-note').textContent=__ECOLOGY__;
render();
</script></body></html>'''


def build(product, output):
    data = json.loads((product / 'national/viewer-data.json').read_text())
    evidence = 'Historical-prior and aggregate-fit results are conditional on current totals, not independent forecasts. See all county-held-out errors in the ZIP.'
    midterm = product / 'ecology-midterm/complete-ecological-validation-by-group.csv'
    if midterm.is_file():
        import csv
        with midterm.open(newline='') as source:
            rows = list(csv.DictReader(source))
        values = {}
        for dimension in ['race', 'age']:
            selected = [row for row in rows if row['method'] == 'historical_prior_ridge_1' and row['dimension'] == dimension]
            total = sum(float(row['registered_in_selected_units']) for row in selected)
            values[dimension] = sum(float(row['group_rate_MAE_pp']) * float(row['registered_in_selected_units']) for row in selected) / total
        evidence += f" The locked 2022 midterm test had {values['race']:.1f} pp race and {values['age']:.1f} pp age error for the same prespecified combined model. This remains a one-state source-frame test, not nationwide 2026 validation."
    text = HTML.replace('__DATA__', json.dumps(data, separators=(',', ':'), allow_nan=False).replace('<', chr(92) + 'u003c'))
    text = text.replace('.website.svg', '.website.png')
    text = text.replace('__NAMES__', json.dumps(data['metadata']['jurisdiction_names'], sort_keys=True)).replace('__ECOLOGY__', json.dumps(evidence))
    output.write_text(text)
    return dict(bytes=output.stat().st_size, self_contained=True, network_requests_required=False,
                default='national_2024_CPS_age', state_religion_inference=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--product', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.product, args.output)))
