import gzip
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

P = Path(__file__).resolve().parent
index = json.loads((P / 'inputs/native/index.json').read_text())
expected = {}
for family, declaration in index['layers'].items():
    value = json.loads(gzip.decompress((P / 'inputs/native' / declaration['file']).read_bytes()))
    expected[family] = [[r['key'], r['observation']['count']['value'],
        r['observation']['denominator']['value'] if r['observation']['denominator'] else None] for r in value['rows']]
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page()
    page.goto('https://www.themarginoferror.com/voter-participation/?year=2026', wait_until='domcontentloaded', timeout=90000)
    page.evaluate("window.__validationRejections=[];window.addEventListener('participation:automatic-runtime-rejected',e=>window.__validationRejections.push(e.detail?.component))")
    cases = []
    for family, rows in expected.items():
        result = page.evaluate('''async family => {
          const module=await import('/scripts/participation-native-bindings.js');
          const result=await module.loadBoundNative(family);
          return result.binding.rows.map(r=>[r.key,r.observation.count.value,r.observation.denominator?.value??null]);
        }''', family)
        assert result == rows, family
        cases.append(dict(family=family, exact_current_source_rows=len(rows)))
    active = page.evaluate('''async () => {
      const m=await(await import('/scripts/participation-automatic-runtime.js')).loadAutomaticRuntime();
      const native=await(await import('/scripts/participation-native-bindings.js')).loadNativeIndex();
      const counts=await(await import('/scripts/participation-counts.js')).loadCountIndex();
      return {runtime:m.version,native_version:native.entry.version,counts_version:counts.entry.version,
        native_automatic:!!native.automatic_runtime,counts_automatic:!!counts.automatic_runtime,
        rejections:window.__validationRejections};
    }''')
    assert active['native_automatic'] and active['counts_automatic'] and not active['rejections'], active
    browser.close()
proof = dict(status='passed', production=True, response_overrides=False,
    automatic_runtime_advanced_during_audit=True, cases=cases, active=active,
    exact_precinct_rows_verified=sum(r['exact_current_source_rows'] for r in cases))
(P / 'advanced-runtime-native-acceptance.json').write_text(json.dumps(proof, indent=2) + '\n')
print(json.dumps(proof), flush=True)
