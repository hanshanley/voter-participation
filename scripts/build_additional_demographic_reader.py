"""Build an offline, national-first reader for the additional evidence."""

import argparse
import csv
import json
from pathlib import Path


PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Additional voter-participation evidence</title><style>
:root{color:#1a1a1a;background:#f7f5f0;font:17px/1.5 Georgia,serif}*{box-sizing:border-box}
body{margin:0}main{max-width:1000px;margin:auto;padding:36px 24px 70px}h1{font-size:2rem;font-weight:500;line-height:1.15;margin:0 0 12px}
h2{font-size:1.45rem;font-weight:500;margin:26px 0 10px}p{max-width:80ch}a{color:#3d6f8c}label{display:flex;flex-direction:column;gap:4px}
select{font:inherit;color:inherit;background:transparent;border:1px solid #aaa;padding:8px;max-width:100%;min-width:0}
.controls{display:flex;flex-wrap:wrap;gap:14px;margin:20px 0}.controls label{flex:1 1 190px}.note{font:15px/1.45 system-ui,sans-serif;color:#555}
.rule{border-top:1px solid #d6d3cc;margin-top:24px;padding-top:10px}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}
th,td{text-align:left;vertical-align:top;padding:10px 8px;border-bottom:1px solid #d6d3cc}th{font:14px/1.3 system-ui,sans-serif}td:first-child{width:53%}
td.num,th.num{text-align:right}details{margin-top:24px}summary{cursor:pointer;padding:9px 0}section[hidden]{display:none}
@media(max-width:600px){main{padding:24px 16px 50px}h1{font-size:1.65rem}h2{font-size:1.3rem}.controls{gap:10px}.controls label{flex-basis:100%}th,td{padding:9px 5px}td:first-child{width:45%}table{font-size:15px}}
</style></head><body><main><h1>Additional participation evidence</h1>
<p>New administrative records and direct survey tables, kept separate from assumptions about national turnout.</p>
<label for="view">Explore<select id="view"><option value="national">National religion scenarios</option><option value="nc">2026 North Carolina records</option><option value="history">Historical state religion</option></select></label>
<section id="national"><h2>A current-voter-informed national scenario</h2>
<p><strong>This is an illustration, not measured 2026 turnout.</strong> It combines the 2026 poll's religious mix with citizen-filtered CES religious composition and a frozen 2024 CPS population reference. Both population and ballots exclude D.C.</p>
<label for="faith">Religious affiliation<select id="faith"></select></label><div id="national-result" aria-live="polite"></div>
<details><summary>What the calculation assumes</summary><p>The current poll must describe all ballot-casters; historical religious composition must carry forward to the CPS civilian adult-citizen population. Religious labels must mean comparable things. These assumptions are not independently validated. There are no group-specific poll bases or design confidence intervals here.</p>
<p>Tests vary historical composition, population and ballots by +/-3%, whole-point source rounding, and hypothetical unresolved responses of 0%, 2.5% and 5%. Low/high assignments are marginal, not simultaneous group populations. Incompatible ratios are retained as rejected scenarios, not clipped to 100%.</p></details>
<details><summary>All national scenario values</summary><div id="all-national"></div></details></section>
<section id="nc" hidden><h2>2026 North Carolina registered-source participation</h2>
<p>Participation credits from the November 24 history export divided by the election-day registration stock. These are <strong>within-group source fractions</strong>, not each group's share of voters or legal-eligibility turnout.</p>
<div class="controls"><label>County<select id="county"></select></label><label>Source precinct label<select id="precinct"></select></label><label>Group dimension<select id="dimension"><option value="age">Age</option><option value="race_code">Race</option><option value="ethnic_code">Ethnicity</option><option value="sex_code">Administrative sex</option><option value="overall">Overall</option></select></label></div>
<div id="nc-result" aria-live="polite"></div><p class="note">All 100 counties are included. Precinct labels are source reporting identifiers, not newly approved polygons. Missing groups in the complete export represent zero recorded credits, not confirmed abstention. Fractions above 100% or with no registration denominator remain held. A native blank race code is distinct from “Undesignated.” The oldest native age label is “Age Over 66”; the agency page labels it “66+.” No birthdays or boundaries have been inferred.</p></section>
<section id="history" hidden><h2>Direct state-by-religion survey evidence</h2>
<p>Each percentage uses the full religious group's source-weight denominator. Self-reported voting and a voter-file record are different measurements. “No Record of Voting” may include unmatched files and does not establish abstention. National survey weights do not independently qualify state population estimates.</p>
<div class="controls"><label>State<select id="state"></select></label><label>Election<select id="year"><option>2022</option><option>2024</option><option>2020</option></select></label><label>Measurement<select id="measure"><option value="self_reported_voting">Self-reported voting</option><option value="voter_file_record_positive">Voter-file record positive</option></select></label></div><div id="historical-result" aria-live="polite"></div>
<p class="note">Sparse source descriptions stay unavailable, not zero. Screening requires 100 answered cases and 30 in each of the two main source outcomes; this is not a precision guarantee. 2024 validated turnout is absent from this cumulative release. 2024 self-report uses the year weight because a post-wave weight is not supplied; 2020/2022 self-report uses the post-wave weight.</p></section>
<div class="rule"><p><a id="download" href="https://github.com/hanshanley/voter-participation/releases/download/additional-demographic-evidence-20261209/complete-analysis.zip">Complete data, queries, inputs and reproduction code</a></p>
<p><a href="https://github.com/hanshanley/voter-participation/releases/download/national-demographic-pilot-20261209/complete-analysis.zip">Earlier complete national/state age and race pilot</a></p>
<p class="note">Sources: NCSBE election-specific history/registration aggregate files and published turnout tables; CES cumulative v10 public state tables via Berkeley SDA; the retained November 4, 2026 SSRS/CNN poll edition; Census CPS 2024; UF Election Lab 2026 benchmarks. No private respondent records are used. Religion is directly reported, never assigned to people from geography. Existing live estimates and maps are unchanged.</p></div>
<noscript><p>JavaScript is required for this offline explorer. Every numerical result is also available in the complete CSV query files.</p></noscript>
</main><script id="evidence" type="application/json">__DATA__</script><script>
const data=JSON.parse(document.getElementById('evidence').textContent),$=id=>document.getElementById(id);
const number=n=>Number(n).toLocaleString('en-US'),pct=(n,d=1)=>n===null?'Unavailable':Number(n).toFixed(d)+'%';
const labels={race_code:{A:'Asian',B:'Black or African American',I:'American Indian or Alaska Native',M:'Two or More Races',O:'Other',P:'Native Hawaiian or Pacific Islander',U:'Undesignated',W:'White','':'Not supplied (blank code)'},ethnic_code:{HL:'Hispanic or Latino',NL:'Not Hispanic or Latino',UN:'Undesignated'},sex_code:{F:'Female',M:'Male',U:'Undesignated'}};
function options(element,rows){element.replaceChildren(...rows.map(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;return option}));}
function table(container,headers,rows){const t=document.createElement('table'),thead=document.createElement('thead'),tr=document.createElement('tr');headers.forEach((value,i)=>{const th=document.createElement('th');th.textContent=value;if(i)th.className='num';tr.append(th)});thead.append(tr);t.append(thead);const body=document.createElement('tbody');for(const row of rows){const line=document.createElement('tr');row.forEach((value,i)=>{const cell=document.createElement(i?'td':'th');cell.textContent=value;if(i)cell.className='num';line.append(cell)});body.append(line)}t.append(body);container.append(t);}
function paragraph(container,text,cls=''){const p=document.createElement('p');p.textContent=text;p.className=cls;container.append(p);}
options($('faith'),data.national.map(row=>[row.group,row.group]));
function national(){const row=data.national.find(row=>row.group===$('faith').value),container=$('national-result');container.replaceChildren();table(container,['What this number describes','Percent'],[['Share of current poll voters',pct(row.source_2026_voter_share_pct)],['Share of 2024 source citizens (weighted)',pct(row.source_2024_population_share_pct)],['Illustrative within-group participation ratio',pct(row.conditional_rate_pct)]]);paragraph(container,'Among feasible tested assumptions: '+pct(row.feasible_sensitivity_min_pct)+' to '+pct(row.feasible_sensitivity_max_pct)+'. This is not a confidence interval. '+row.infeasible_cases+' of '+row.cases+' scenarios were incompatible with the assumed populations.','note');paragraph(container,'Population reference support: '+number(row.population_cases)+' source cases. This is not the current poll’s group sample size.','note');}
table($('all-national'),['Group','Illustrative ratio'],data.national.map(row=>[row.group,pct(row.conditional_rate_pct)]));
const counties=[...new Set(data.nc.filter(row=>row[0]==='county').map(row=>row[1]))].sort();options($('county'),[['','All North Carolina'],...counties.map(name=>[name,name])]);
function precincts(){const county=$('county').value;options($('precinct'),[['','All source precincts'],...[...new Set(data.nc.filter(row=>row[0]==='precinct_label'&&row[1]===county).map(row=>row[2]))].sort().map(name=>[name,name||'(blank precinct label)'])]);$('precinct').disabled=!county;}
function nc(){const county=$('county').value,precinct=$('precinct').value,dimension=$('dimension').value,level=precinct?'precinct_label':county?'county':'state';const rows=data.nc.filter(row=>row[0]===level&&row[1]===county&&row[2]===precinct&&row[3]===dimension),container=$('nc-result');container.replaceChildren();table(container,['Group','Credits / registered stock','Source fraction'],rows.map(row=>[(labels[dimension]||{})[row[4]]??row[4],number(row[5])+' / '+number(row[6]),row[7]===null?'Held':pct(row[7],2)]));paragraph(container,'History updated November 24, 2026; registration stock dated November 3. No registered-minus-history count is being labeled “stayed home.”','note');}
options($('state'),data.states);$('state').value='NC';
function historical(){const state=$('state').value,year=Number($('year').value),measure=$('measure').value,container=$('historical-result');container.replaceChildren();const rows=data.history.filter(row=>row.state_code===state&&row.year===year&&row.measurement===measure);if(!rows.length){paragraph(container,'This measurement is not available in the source for this year. It is not zero turnout.');return}table(container,['Religious affiliation','Source cases','Full-group fraction'],rows.map(row=>[row.group,number(row.source_cases),row.selected_description_pct===null?'Insufficient support':pct(row.selected_description_pct)]));}
for(const id of ['faith'])$(id).addEventListener('change',national);for(const id of ['dimension','precinct'])$(id).addEventListener('change',nc);$('county').addEventListener('change',()=>{precincts();nc()});for(const id of ['state','year','measure'])$(id).addEventListener('change',historical);
$('view').addEventListener('change',()=>{for(const id of ['national','nc','history'])$(id).hidden=id!==$('view').value});precincts();national();nc();historical();
</script></body></html>'''


def build(product, output):
    def rows(name):
        with (product / name).open(newline='') as stream:
            return list(csv.DictReader(stream))
    nc = [[row['level'], row['county'], row['precinct_abbrv'], row['dimension'], row['group_code'],
           int(row['history_credits']), int(row['election_day_registration_stock']),
           float(row['source_registered_fraction_pct']) if row['source_registered_fraction_pct'] else None]
          for row in rows('complete-NC-2026-source-unit-demographic-fractions.csv')]
    national = rows('complete-US50-current-religion-summary.csv')
    for row in national:
        for key in ['conditional_rate_pct', 'source_2026_voter_share_pct', 'source_2024_population_share_pct',
                    'feasible_sensitivity_min_pct', 'feasible_sensitivity_max_pct']:
            row[key] = float(row[key]) if row[key] else None
        for key in ['infeasible_cases', 'cases', 'population_cases']:
            row[key] = int(row[key])
    history = rows('complete-CES-state-religion-descriptions.csv')
    for row in history:
        row['year'] = int(row['year'])
        row['source_cases'] = int(row['source_cases'])
        row['selected_description_pct'] = float(row['selected_description_pct']) if row['selected_description_pct'] else None
    history.sort(key=lambda row: (row['state_code'], row['year'], row['measurement'],
                                 int(row['group_code']) if row['group_code'] != '.' else 99))
    native = rows('complete-CES-state-religion-native-cells.csv')
    states = sorted({row['state_code']: row['native_state'] for row in native}.items(), key=lambda row: row[1])
    data = json.dumps(dict(nc=nc, national=national, history=history, states=states), separators=(',', ':'), allow_nan=False).replace('<', '\\u003c')
    output.write_bytes(PAGE.replace('__DATA__', data).encode('utf-8'))
    return dict(NC_rows=len(nc), historical_rows=len(history), national_groups=len(national), bytes=output.stat().st_size)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--product', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.product, args.output)))
