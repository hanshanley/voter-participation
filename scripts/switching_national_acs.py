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
import zipfile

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


def cvap(path):
    """Return {GEO_ID: array[len(RACES), len(AGES), len(EDUCATION)]} of estimated citizen adults."""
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
        ae = np.array([[sum(value(age_edu_table[geo], 'b15001', l) for l in age_education_lines(a, e)) for e in EDUCATION] for a in AGES])
        re[-1] = np.maximum(ae[1:].sum(0) - re[:-1].sum(0), 0)
        adults['OTHER'] = max(sum(value(cit_total[geo], 'b05003', l) for l in ADULTS) - sum(adults.values()), 0)
        citizens['OTHER'] = max(sum(value(cit_total[geo], 'b05003', l) for l in CITIZENS) - sum(citizens.values()), 0)
        for i, r in enumerate(RACES):rate[i] = min(max(citizens[r] / adults[r], 0.0), 1.0) if adults[r] > 0 else 1.0
        joint = np.zeros((len(RACES), len(AGES), 2))
        young = ae[0] / ae[0].sum() if ae[0].sum() > 0 else np.array([1.0, 0.0])
        joint[:, 0, :] = ra[:, [0]] * young[None, :]
        joint[:, 1:, :] = ipf(ra[:, 1:], re, ae[1:])
        out[geo] = joint * rate[:, None, None]
    return out
