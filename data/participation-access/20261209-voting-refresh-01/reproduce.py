"""Reproduce the complete December 9 voting-source update audit without networking."""

import argparse
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import shutil

from scripts import alabama_precinct_history as al


def load(path):
    body = path.read_bytes()
    return json.loads(gzip.decompress(body) if path.suffix == '.gz' else body)


def pin(body):
    return dict(bytes=len(body), sha256=hashlib.sha256(body).hexdigest())


def number(value):
    return None if value is None or value == '' else int(str(value).replace(',', ''))


def table(path, rows):
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=sorted({key for row in rows for key in row}), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def build(inputs, output):
    output.mkdir()
    runtime = load(inputs / 'current-runtime.json')
    source = load(inputs / 'current-source-pointer.json')
    assert runtime['input_results_version'] == source['version']
    model_pin = runtime['house_sources']['statewide_house_transitions']
    assert pin((inputs / 'current-model.json').read_bytes()) == dict(
        bytes=model_pin['decoded_bytes'], sha256=model_pin['decoded_sha256'])
    assert pin((inputs / 'current-congressional.json.gz').read_bytes()) == {
        key: runtime['congressional'][key] for key in ['bytes', 'sha256']}
    assert model_pin['house_results_sha256'] == runtime['congressional']['sha256']
    assert model_pin['count_snapshot_sha256'] == runtime['counts']['files']['current.json.gz']['sha256']
    assert pin((inputs / 'current-UF-turnout.json').read_bytes()) == source['files']['uf-turnout.json']
    assert pin((inputs / 'current-source-status.csv').read_bytes()) == source['files']['source-status.csv']
    old_house = {r['state_code']: r for r in load(inputs / 'previous-congressional.json.gz')['house_states']}
    congress = load(inputs / 'current-congressional.json.gz')
    new_house = {r['state_code']: r for r in congress['house_states']}
    old_uf = {r['STATE_ABV']: r for r in csv.DictReader(io.StringIO((inputs / 'previous-UF-2026.csv').read_text()))}
    new_uf = {r['state_code']: r for r in load(inputs / 'current-UF-turnout.json')['rows']}
    old_model = {r['state_code']: r for r in load(inputs / 'previous-model.json')['rows']}
    new_model = {r['state_code']: r for r in load(inputs / 'current-model.json')['rows']}
    assert set(old_house) == set(new_house) == set(old_model) == set(new_model) and len(new_model) == 50
    rows = []
    for code in sorted(new_house):
        prior, current = old_house[code]['current'], new_house[code]['current']
        a, b = old_model[code]['point'], new_model[code]['point']
        target = new_model[code]['current']
        assert target['house'] == [current['D'], current['R'], current['O'] + current.get('U', 0)]
        assert target['ballots'] == new_uf[code]['ballots'] and target['eligible'] == new_uf[code]['vep']
        assert abs(sum(b['contributions_pp'].values()) - b['recorded_change_pp']) < 1e-7
        row = dict(state_code=code, previous_ballot_benchmark=number(old_uf[code]['TOTAL_BALLOTS_COUNTED']),
                   current_ballot_benchmark=target['ballots'], current_eligible_benchmark=target['eligible'],
                   turnout_source_status=new_uf[code]['source_status_literal'],
                   whole_state_model_available=True, house_inputs_match=True, turnout_inputs_match=True,
                   current_house_comparison_qualified=new_house[code]['qualified_comparison'],
                   house_comparison_holds=json.dumps(new_house[code]['comparison_holds'], separators=(',', ':')),
                   model_context_holds=json.dumps(new_model[code]['context_holds'], separators=(',', ':')))
        for party in ['D', 'R', 'O', 'U']:
            row.update({f'previous_House_{party}': prior.get(party, 0), f'current_House_{party}': current.get(party, 0),
                        f'House_{party}_revision': current.get(party, 0) - prior.get(party, 0)})
        row['house_counts_changed'] = any(row[f'House_{party}_revision'] for party in ['D', 'R', 'O', 'U'])
        for key in ['switching', 'staying_home']:
            row.update({f'previous_{key}_contribution_pp': a['contributions_pp'][key],
                        f'current_{key}_contribution_pp': b['contributions_pp'][key],
                        f'current_{key}_sensitivity_min_pp': new_model[code]['sensitivity']['contribution_' + key]['minimum'],
                        f'current_{key}_sensitivity_max_pp': new_model[code]['sensitivity']['contribution_' + key]['maximum']})
        rows.append(row)
    table(output / 'complete-50-state-update-audit.csv', rows)
    uf_rows = []
    for code in sorted(new_uf):
        prior, current = old_uf[code], new_uf[code]
        row = dict(state_code=code, previous_ballots=number(prior['TOTAL_BALLOTS_COUNTED']),
                   current_ballots=current['ballots'], previous_status=prior['STATUS'],
                   current_status=current['source_status_literal'], previous_vep=number(prior['VEP']),
                   current_vep=current['vep'], independently_certified=False)
        row['changed'] = any(row['previous_' + field] != row['current_' + field] for field in ['ballots', 'status', 'vep'])
        row['ballot_revision'] = row['current_ballots'] - row['previous_ballots']
        uf_rows.append(row)
    assert len(uf_rows) == 52
    table(output / 'complete-52-jurisdiction-turnout-audit.csv', uf_rows)
    control = al.parse((inputs / 'AL-official-total-ballots.pdf').read_bytes(), al.CURRENT_CONTROL)
    archive_feed = al.FEEDS[2026][0]
    archive = al.parse((inputs / 'AL-precinct-archive.zip').read_bytes(), archive_feed)
    sources = load(inputs / 'AL-source-receipts.json')
    controls_entry = dict(status='reported', source=sources['index'], data={**control, 'control_report': sources['control']})
    archive_entry = dict(status='reported', source=sources['archive'], data=archive)
    for name in ['control', 'archive']:
        original = inputs / ('AL-official-total-ballots.pdf' if name == 'control' else 'AL-precinct-archive.zip')
        assert pin(original.read_bytes()) == {key: sources[name][key] for key in ['bytes', 'sha256']}
    units, counties = al.exports({al.CURRENT_CONTROL: controls_entry, archive_feed: archive_entry})
    assert len(counties) == 68 and control['complete_native_query']['TOTAL'] == [3854588, 1694318, 54107]
    table(output / 'complete-68-Alabama-county-controls.csv', counties)
    table(output / 'complete-Alabama-reporting-unit-reconciliations.csv', units)
    administrative = load(inputs / 'AL-current-shard.json.gz')['records']
    prior_administrative = load(inputs / 'AL-previous-shard.json.gz')['records']
    old_id, new_id = '75b888dec3e32bc1c0be232ab06b65d8', '4a8c696988222115208dd8e556fbf9e9'
    previous = next(row for row in prior_administrative if row['id'] == old_id)
    assert previous == next(row for row in administrative if row['id'] == old_id)
    new = next(row for row in administrative if row['id'] == new_id)
    assert new['count']['value'] == 1694318 and new['denominator']['value'] == 3854588
    table(output / 'complete-Alabama-statewide-observations.csv', [
        dict(observation_id=row['id'], ballots=row['count']['value'],
             registered=(row.get('denominator') or {}).get('value'),
             denominator_basis=(row.get('denominator') or {}).get('basis'),
             measure=row['measure']['literal'], source_url=row['source']['url'],
             superseded_by_observation_id=new_id if row['id'] == old_id else None)
        for row in administrative if row['geography']['level'] == 'state'])
    table(output / 'complete-congressional-source-decisions.csv', congress['coverage'])
    shutil.copyfile(inputs / 'current-source-status.csv', output / 'complete-source-decisions.csv')
    summary = dict(contract='participation.voting_source_update_audit.v1', states=50, turnout_jurisdictions=52,
                   house_states_with_count_revisions=sum(row['house_counts_changed'] for row in rows),
                   turnout_jurisdictions_with_revisions=sum(row['changed'] for row in uf_rows),
                   all_50_model_endpoints_match_accepted_House_and_turnout_inputs=True,
                   alabama_ballots=1694318, alabama_registered=3854588, alabama_absentee=54107,
                   alabama_election_night_ballots=previous['count']['value'],
                   alabama_administrative_ballot_revision=1694318 - previous['count']['value'],
                   alabama_official_minus_UF_benchmark=1694318 - new_uf['AL']['ballots'],
                   old_Alabama_administrative_observation_retained=True,
                   alabama_county_controls=67, alabama_reporting_units=len(units),
                   alabama_unreconciled_counties=[row['county'] for row in counties
                                                if row['county'] != 'TOTAL' and row['reconciliation'] != 'reconciled'],
                   alabama_precinct_archive_minus_official_control=next(row['archive_minus_control'] for row in counties if row['county'] == 'TOTAL'),
                   retained_selected_contest_decisions=[row['id'] for row in congress['coverage']
                                                       if row['freshness'] == 'retained_last_good' and not row.get('superseded_by_race_id')],
                   national_turnout_estimate=next(row['current_ballots'] for row in uf_rows if row['state_code'] == 'US'),
                   direct_official_Alabama_and_UF_benchmarks_remain_distinct=True,
                   behavioral_models_refitted=False, individual_histories_identified=False)
    (output / 'summary.json').write_text(json.dumps(summary, indent=2, sort_keys=True) + '\n')
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=Path('inputs'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    manifest = load(Path('checksums.json')) if Path('checksums.json').is_file() else {}
    for name, expected in manifest.items():
        path = Path(name)
        assert not path.is_absolute() and '..' not in path.parts
        assert pin(path.read_bytes()) == expected, name
    print(json.dumps(build(args.inputs, args.output), sort_keys=True))
