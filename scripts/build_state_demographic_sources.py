"""Reproduce the complete selected state demographic source expansion offline."""

import argparse
from collections import Counter
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import zipfile

from scripts.state_demographic_participation import (
    arkansas_rows, encoded, load, louisiana_rows, south_carolina_absentee_rows,
    verify_louisiana_originals, write_csv,
)


def build(inputs, output):
    inputs, output = Path(inputs), Path(output)
    for name, expected in load(inputs / 'input-pins.json').items():
        if Path(name).is_absolute() or '..' in Path(name).parts:
            raise ValueError('Unsafe source input path')
        body = (inputs / name).read_bytes()
        if {'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest()} != expected:
            raise ValueError('Changed frozen source input: ' + name)
    if output.exists():
        raise ValueError('Reproduction needs a fresh output directory')
    la = louisiana_rows(load(inputs / 'LA-accepted-counts.json.gz'))
    la_proof = verify_louisiana_originals(la, [inputs / 'originals' / name for name in
        ('2026_1103_sta.xlsx', '2026_1103_par.xlsx')])
    sc = south_carolina_absentee_rows(inputs / 'originals/SC-2026-absentee-race.xlsx')
    ar, ar_controls = arkansas_rows(load(inputs / 'AR-complete-selected-facts.json'))
    model_body = (inputs / 'accepted-all-state-2026-models.csv.gz').read_bytes()
    model_csv = gzip.decompress(model_body)
    with zipfile.ZipFile(inputs / 'accepted-all-state-2026-primary.zip') as archive:
        if archive.read('results/complete-2026-model-estimates.csv') != model_csv:
            raise ValueError('Existing all-state model query differs from its accepted complete archive')
    models = list(csv.DictReader(io.StringIO(model_csv.decode())))
    scopes = Counter(row['state'] for row in models)
    if (len(models) != 1768 or len(scopes) != 52 or set(scopes.values()) != {34}
            or any(row['election_year'] != '2026' or row['measured_population_2026_qualified'].lower() != 'false'
                   for row in models)):
        raise ValueError('Existing conditional model scope, target year or qualification differs')
    coverage = load(inputs / 'state-source-scope.json')
    if len(coverage) != 51 or {r['state_code'] for r in coverage} != set(scopes) - {'US'}:
        raise ValueError('The source ledger must retain every state and DC')
    for row in coverage:
        row['retained_2026_model_rows'] = scopes[row['state_code']]
        row['retained_models_are_measured_turnout'] = False
    output.mkdir()
    write_csv(output / 'complete-LA-2026-native-race-participation.csv.gz', la)
    write_csv(output / 'complete-SC-2026-race-absentee-activity.csv.gz', sc)
    write_csv(output / 'complete-AR-early-age-sex-2022-2024-2026.csv.gz', ar)
    write_csv(output / 'complete-AR-source-frame-checks.csv.gz', ar_controls)
    write_csv(output / 'complete-all-51-source-decisions.csv.gz', coverage)
    (output / 'complete-2026-model-estimates.csv.gz').write_bytes(model_body)
    (output / 'source-observations.json').write_bytes((inputs / 'source-observations.json').read_bytes())
    summary = dict(target_year=2026, jurisdictions=51, retained_model_scopes=52,
        retained_model_rows=len(models), models_reestimated=False,
        louisiana_group_rows=len(la), louisiana_new_precinct_group_rows=sum(r['level'] == 'precinct' for r in la),
        louisiana_statewide=[r for r in la if r['level'] == 'state'], louisiana_original_checks=la_proof,
        south_carolina_activity_queries=len(sc),
        south_carolina_state_returned_ballots=[{'native_race': r['native_race'], 'count': r['count']}
            for r in sc if r['native_area'] == 'Total' and r['native_scope'] == 'total'
            and r['metric'] == 'ballots_total_returned'],
        arkansas_group_rows=len(ar), arkansas_frame_checks=len(ar_controls),
        arkansas_state_checks=[r for r in ar_controls if r['area'] == 'state'],
        nationwide_measured_2026_group_turnout_qualified=False,
        new_eligible_population_rates_or_precinct_polygons_added=False,
        old_GitHub_downloads_retained=True)
    (output / 'summary.json').write_bytes(encoded(summary))
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = build(args.inputs, args.output)
    print(json.dumps({key: value for key, value in result.items() if not isinstance(value, (dict, list))}))
