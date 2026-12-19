"""Estimated citizen voting-age population by geography x race x age x education from ACS 5-year summary-file extracts.

Race: WHITE (White alone, not Hispanic), BLACK (Black alone), HISPANIC, ASIAN (Asian alone), OTHER (remainder, floored
at zero; Black and Asian alone include small Hispanic shares). Age: 18-24, 25-44, 45-64, 65+. Education: COLLEGE
(bachelor's or higher) or NONCOLLEGE. Margins come from race x age (B01001 iterations), race x education for ages 25+
(C15002 iterations) and age x education (B15001); the joint is fitted by iterative proportional fitting. Ages 18-24 take
the county's 18-24 education split for every race. Each race's adult citizenship rate (B05003 iterations) is applied to
all its cells.
"""

import csv
import io
import itertools
import json
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np

RACES = ('WHITE', 'BLACK', 'HISPANIC', 'ASIAN', 'OTHER')
AGES = ('18-24', '25-44', '45-64', '65+')
EDUCATION = ('NONCOLLEGE', 'COLLEGE')
GROUPS = list(itertools.product(RACES, AGES, EDUCATION))
SUFFIX = {'WHITE':'h', 'BLACK':'b', 'HISPANIC':'i', 'ASIAN':'d'}
ITERATED = {'18-24':(7, 8), '25-44':(9, 10, 11), '45-64':(12, 13), '65+':(14, 15, 16)}
ITERATED = {a:list(lines) + [l + 15 for l in lines] for a, lines in ITERATED.items()}
TOTAL = {'18-24':range(7, 11), '25-44':range(11, 15), '45-64':range(15, 20), '65+':range(20, 26)}
TOTAL = {a:list(lines) + [l + 24 for l in lines] for a, lines in TOTAL.items()}
ADULTS, CITIZENS = (8, 19), (9, 11, 20, 22)
RACE_EDUCATION = {'NONCOLLEGE':(3, 4, 5, 8, 9, 10), 'COLLEGE':(6, 11)}
AGE_BLOCKS = {'18-24':(3,), '25-44':(11, 19), '45-64':(27,), '65+':(35,)}  # B15001 male block headers; female = +41


def age_education_lines(age, education):
    lines = []
    for start in AGE_BLOCKS[age]:
        for offset in ((6, 7) if education == 'COLLEGE' else (1, 2, 3, 4, 5)):lines += [start + offset, start + offset + 41]
    return lines


def table(archive, name):
    with archive.open(name + '.csv') as stream:
        return {row['GEO_ID']:row for row in csv.DictReader(io.TextIOWrapper(stream, 'utf-8'), delimiter='|')}


def value(row, table_id, line):
    try:return max(float(row.get(f'{table_id.upper()}_E{line:03d}', '')), 0.0)
    except ValueError:return 0.0


def ipf(race_age, race_edu, age_edu, iterations=60):
    """Joint race x age x education for ages 25+ matching three two-way margins (all scaled to race_age's total)."""
    total = race_age.sum()
    if total <= 0:return np.zeros(race_age.shape + (2,))
    race_edu = race_edu * total / max(race_edu.sum(), 1e-9); age_edu = age_edu * total / max(age_edu.sum(), 1e-9)
    x = np.ones(race_age.shape + (2,)) * total / (race_age.size * 2)
    for _ in range(iterations):
        for target, axes in ((race_age, 2), (race_edu, 1), (age_edu, 0)):
            current = x.sum(axes)
            ratio = np.divide(target, current, out=np.zeros_like(current), where=current > 0)
            x *= np.expand_dims(ratio, axes)
    return x * np.divide(race_age, x.sum(2), out=np.zeros_like(race_age), where=x.sum(2) > 0)[:, :, None]


POPEST_MODE = 'age'   # 'age': estimates set county totals by age band, ACS keeps the race mix; 'race_age': race x age totals


def cvap(path, targets=None, mode=None):
    """Return {GEO_ID: array[len(RACES), len(AGES), len(EDUCATION)]} of estimated citizen adults. With `targets` (population
    estimates on the election date by race x 15-19/20-24/25-44/45-64/65+, from popest_targets), each race x age total is
    rescaled to the estimate before ACS citizenship and education are applied."""
    with zipfile.ZipFile(path) as archive:
        pop = {r:table(archive, 'b01001' + s) for r, s in SUFFIX.items()}; pop_total = table(archive, 'b01001')
        cit = {r:table(archive, 'b05003' + s) for r, s in SUFFIX.items()}; cit_total = table(archive, 'b05003')
        edu = {r:table(archive, 'c15002' + s) for r, s in SUFFIX.items()}; age_edu_table = table(archive, 'b15001')
    out = {}
    for geo, total_row in pop_total.items():
        if geo not in cit_total or geo not in age_edu_table or any(geo not in t[r] for t in (pop, cit, edu) for r in SUFFIX):continue
        ra = np.zeros((len(RACES), len(AGES))); re = np.zeros((len(RACES), 2)); rate = np.ones(len(RACES))
        adults, citizens = {}, {}
        for r, s in SUFFIX.items():
            i = RACES.index(r)
            ra[i] = [sum(value(pop[r][geo], 'b01001' + s, l) for l in ITERATED[a]) for a in AGES]
            re[i] = [sum(value(edu[r][geo], 'c15002' + s, l) for l in RACE_EDUCATION[e]) for e in EDUCATION]
            adults[r] = sum(value(cit[r][geo], 'b05003' + s, l) for l in ADULTS)
            citizens[r] = sum(value(cit[r][geo], 'b05003' + s, l) for l in CITIZENS)
        ra[-1] = np.maximum([sum(value(total_row, 'b01001', l) for l in TOTAL[a]) for a in AGES] - ra[:-1].sum(0), 0)
        if targets is not None and geo in targets:
            teen = np.zeros((len(RACES), 2))   # ACS ages 15-17 and 18-19, to split the estimates' 15-19 group
            for r, s in SUFFIX.items():teen[RACES.index(r)] = [sum(value(pop[r][geo], 'b01001' + s, l) for l in (6, 21)), sum(value(pop[r][geo], 'b01001' + s, l) for l in (7, 22))]
            teen[-1] = np.maximum([sum(value(total_row, 'b01001', l) for l in (6, 30)), sum(value(total_row, 'b01001', l) for l in (7, 31))] - teen[:-1].sum(0), 0)
            share_18_19 = np.divide(teen[:, 1], teen.sum(1), out=np.full(len(RACES), 0.4), where=teen.sum(1) > 0)
            t = targets[geo]; target = np.column_stack([t[:, 0] * share_18_19 + t[:, 1], t[:, 2], t[:, 3], t[:, 4]])
            if (mode or POPEST_MODE) == 'age':
                factor = np.broadcast_to(np.divide(target.sum(0), ra.sum(0), out=np.ones(ra.shape[1]), where=ra.sum(0) > 0), ra.shape).copy()
            else:factor = np.divide(target, ra, out=np.ones_like(ra), where=ra > 0)
        else:factor = None
        ae = np.array([[sum(value(age_edu_table[geo], 'b15001', l) for l in age_education_lines(a, e)) for e in EDUCATION] for a in AGES])
        re[-1] = np.maximum(ae[1:].sum(0) - re[:-1].sum(0), 0)
        adults['OTHER'] = max(sum(value(cit_total[geo], 'b05003', l) for l in ADULTS) - sum(adults.values()), 0)
        citizens['OTHER'] = max(sum(value(cit_total[geo], 'b05003', l) for l in CITIZENS) - sum(citizens.values()), 0)
        for i, r in enumerate(RACES):rate[i] = min(max(citizens[r] / adults[r], 0.0), 1.0) if adults[r] > 0 else 1.0
        joint = np.zeros((len(RACES), len(AGES), 2))
        young = ae[0] / ae[0].sum() if ae[0].sum() > 0 else np.array([1.0, 0.0])
        joint[:, 0, :] = ra[:, [0]] * young[None, :]
        joint[:, 1:, :] = ipf(ra[:, 1:], re, ae[1:])
        if factor is not None:joint *= factor[:, :, None]
        out[geo] = joint * rate[:, None, None]
    return out


# ---------------------------------------------------------------- Census population estimates (Vintage 2025)

POPEST_FILE = 'popest-v2025-county-extract.zip'
POPEST_COLUMNS = ('STATE', 'COUNTY', 'YEAR', 'AGEGRP', 'TOT_POP', 'NHWA_MALE', 'NHWA_FEMALE', 'BA_MALE', 'BA_FEMALE', 'AA_MALE', 'AA_FEMALE',
                  'H_MALE', 'H_FEMALE')
POPEST_YEARS = {4:2022.5, 5:2023.5, 6:2024.5, 7:2025.5}          # July 1 estimates
POPEST_AGES = {'15-19':(4,), '18-24':(5,), '25-44':(6, 7, 8, 9), '45-64':(10, 11, 12, 13), '65+':(14, 15, 16, 17, 18)}
ELECTION_DATES = {'2022':2022 + 10.25 / 12, '2024':2024 + 10.2 / 12, '2026':2026 + 10.1 / 12}
MAX_ANNUAL_GROWTH = 0.05


def extract_popest(source, output):
    """Reduce cc-est2025-alldata.csv to county rows for July 2022-2025, ages 15+, and the race columns used here."""
    import hashlib
    body = Path(source).read_bytes(); lines = body.decode('latin-1').splitlines(); header = lines[0].split(',')
    keep = [header.index(c) for c in POPEST_COLUMNS]; out = [','.join(POPEST_COLUMNS)]
    for line in lines[1:]:
        cells = line.split(',')
        if cells[header.index('SUMLEV')] != '050' or int(cells[header.index('YEAR')]) not in POPEST_YEARS:continue
        if int(cells[header.index('AGEGRP')]) < 4:continue
        out.append(','.join(cells[i] for i in keep))
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('popest-county-race-age.csv', '\n'.join(out) + '\n')
        archive.writestr('source.json', json.dumps(dict(file='cc-est2025-alldata.csv', bytes=len(body), sha256=hashlib.sha256(body).hexdigest(),
                                                        url='https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/asrh/cc-est2025-alldata.csv'),
                                                   indent=1, sort_keys=True))
    return len(out) - 1


def read_popest(path):
    """{geo: {year code: array[len(RACES), 5]}} with columns 15-19, 20-24, 25-44, 45-64, 65+ (population, all ages 15+)."""
    bands = list(POPEST_AGES); out = defaultdict(dict)
    with zipfile.ZipFile(path) as archive, archive.open('popest-county-race-age.csv') as stream:
        for row in csv.DictReader(io.TextIOWrapper(stream, 'utf-8')):
            geo = '0500000US' + row['STATE'].zfill(2) + row['COUNTY'].zfill(3); year = int(row['YEAR']); agegrp = int(row['AGEGRP'])
            band = next(b for b, groups in POPEST_AGES.items() if agegrp in groups)
            cell = out[geo].setdefault(year, np.zeros((len(RACES), len(bands))))
            values = {r:float(row[f'{c}_MALE']) + float(row[f'{c}_FEMALE']) for r, c in (('WHITE', 'NHWA'), ('BLACK', 'BA'), ('ASIAN', 'AA'), ('HISPANIC', 'H'))}
            values['OTHER'] = max(float(row['TOT_POP']) - sum(values.values()), 0.0)
            for i, r in enumerate(RACES):cell[i, bands.index(band)] += values[r]
    states = defaultdict(dict)   # state rows (for statewide units) are sums of counties
    for geo, years in out.items():
        for y, m in years.items():states['0400000US' + geo[9:11]][y] = states['0400000US' + geo[9:11]].get(y, 0) + m
    return {**out, **states}


def popest_targets(popest, election):
    """Population by race x (15-19, 20-24, 25-44, 45-64, 65+) on an election date, from the nearest July estimates and the
    latest annual growth (capped)."""
    date = ELECTION_DATES[election]; codes = sorted(POPEST_YEARS)
    base = max([c for c in codes if POPEST_YEARS[c] <= date] or [codes[0]]); prev = base - 1 if base - 1 in POPEST_YEARS else base + 1
    years = date - POPEST_YEARS[base]; out = {}
    for geo, by_year in popest.items():
        if base not in by_year or prev not in by_year:continue
        a, b = by_year[base], by_year[prev]
        growth = np.divide(a, b, out=np.ones_like(a), where=b > 0) ** (1 if prev < base else -1)
        growth = np.clip(growth, 1 - MAX_ANNUAL_GROWTH, 1 + MAX_ANNUAL_GROWTH)
        out[geo] = a * growth ** years
    return out
