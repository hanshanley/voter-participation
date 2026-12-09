"""Render the bounded research pilot; no dependency on another local project."""

import argparse
import csv
import math
import hashlib
from html import escape
import json
from pathlib import Path
import textwrap

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from matplotlib.text import Text
from scripts.cps_state_groups import GROUPS


PAPER, WEBSITE = '#F7F5F0', '#F2EFE7'
INK, MUTED, GRID = '#1A1A1A', '#6B6B6B', '#D6D3CC'
ACCENT, BLUE = '#C85A3D', '#3D6F8C'
SHORT = {'18 to 24 Years': '18-24', '25 to 44 Years': '25-44', '45 to 64 Years': '45-64',
         '65 Years and Over': '65+', 'Eastern or Greek Orthodox': 'Orthodox'}


def read_csv(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def save(fig, output, stem, caption, alt):
    png, svg = output / (stem + '.png'), output / (stem + '.svg')
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    canvas = fig.bbox
    outside = []
    for text in fig.findobj(match=Text):
        if text.get_visible() and text.get_text():
            box = text.get_window_extent(renderer)
            if box.x0 < -1 or box.y0 < -1 or box.x1 > canvas.width + 1 or box.y1 > canvas.height + 1:
                outside.append(text.get_text())
    if outside:
        raise ValueError('Clipped chart text: ' + repr(outside))
    fig.savefig(png, dpi=100 if fig.get_figwidth() > 5 else 200,
                metadata={'Software': 'The Margin of Error research pilot'})
    fig.savefig(svg, metadata={'Date': None, 'Creator': 'The Margin of Error', 'Description': alt})
    plt.close(fig)
    with Image.open(png) as original:
        pixels = np.array(original.convert('RGBA'))
        mask = np.all(pixels[:, :, :3] == [247, 245, 240], axis=2)
        updated = pixels.copy()
        updated[mask, :3] = [242, 239, 231]
        if not np.array_equal(updated[~mask], pixels[~mask]):
            raise ValueError('Publication background changed foreground content')
        Image.fromarray(updated, 'RGBA').save(output / (stem + '.website.png'), compress_level=9)
    vector = svg.read_text()
    website_vector = vector.replace('#f7f5f0', '#f2efe7')
    if website_vector.replace('#f2efe7', '#f7f5f0') != vector:
        raise ValueError('SVG publication variants differ beyond background')
    (output / (stem + '.website.svg')).write_text(website_vector)
    receipt = dict(caption=caption, alt=alt,
                   images={path.name: dict(bytes=path.stat().st_size, sha256=hashlib.sha256(path.read_bytes()).hexdigest())
                           for path in output.glob(stem + '.*') if path.suffix in ('.png', '.svg')},
                   foreground_pixels_preserved=True)
    (output / (stem + '.caption.json')).write_text(json.dumps(receipt, indent=2) + '\n')


def setup(mobile, panels=2):
    fig, axes = plt.subplots(panels, 1, figsize=(4.2, 10.2)) if mobile else plt.subplots(1, panels, figsize=(12, 8))
    axes = list(np.atleast_1d(axes))
    fig.subplots_adjust(left=.40 if mobile else .16, right=.94 if mobile else .98,
                        top=.75 if mobile else .75, bottom=.28 if mobile else .24,
                        hspace=.65, wspace=.9)
    for ax in axes:
        ax.set_facecolor(PAPER)
        ax.grid(axis='x', color=GRID, linewidth=.6)
        ax.set_axisbelow(True)
        ax.spines[['top', 'left', 'right']].set_visible(False)
        ax.spines['bottom'].set_color(GRID)
        ax.tick_params(length=0, labelcolor=MUTED, labelsize=10.5 if mobile else 12)
    return fig, axes


def heading(fig, title, subtitle, notes, mobile):
    short = {'Reported voting among adult citizens': 'Who reported voting?',
             'Religion: two different turnout measures': 'Religion: two measures',
             'Historical priors improve this backtest': 'Testing precinct inference'}
    fig.text(.045, .96, textwrap.fill(short.get(title, title), 25) if mobile else title, fontsize=17 if mobile else 23,
             fontweight='bold', va='top')
    fig.text(.045, .89, textwrap.fill(subtitle, 40) if mobile else subtitle,
             fontsize=10.5 if mobile else 14, color=MUTED, va='top')
    fig.text(.045, .035, '\n'.join(textwrap.fill(note, 43 if mobile else 122) for note in notes),
             fontsize=10.5 if mobile else 11.5, color=MUTED, va='bottom')


def render(product, output):
    output.mkdir()
    plt.rcParams.update({'font.family': 'DejaVu Serif', 'figure.facecolor': PAPER, 'axes.facecolor': PAPER,
                         'savefig.facecolor': PAPER, 'text.color': INK, 'axes.labelcolor': INK,
                         'svg.fonttype': 'none', 'svg.hashsalt': 'national-demographic-pilot-v1',
                         'text.parse_math': False})
    cps = read_csv(product / 'national/complete-CPS-national-state-survey-estimates.csv')
    ces = read_csv(product / 'national/complete-CES-national-religion-descriptions.csv')
    ecological = read_csv(product / 'ecology/complete-ecological-validation-by-group.csv')
    plot_rows = [dict(row, figure='CPS-national') for row in cps if row['state_code'] == 'US' and row['dimension'] in ['age_group', 'race_ethnicity']]
    compare = [row for row in ces if row['year'] == '2022' and row['query'] in ['reported-year-weight', 'validated-year-weight'] and row['group_code'] != '.']
    plot_rows.extend(dict(row, figure='CES-religion-common-base') for row in compare)
    metrics = {}
    for dimension in ['race', 'age']:
        for method in ['unregularized_ecological', 'historical_prior_only', 'historical_prior_ridge_1']:
            chosen = [row for row in ecological if row['dimension'] == dimension and row['method'] == method]
            denominator = sum(float(row['registered_in_selected_units']) for row in chosen)
            metrics[dimension, method] = sum(float(row['group_rate_MAE_pp']) * float(row['registered_in_selected_units']) for row in chosen) / denominator
        chosen = [row for row in ecological if row['dimension'] == dimension and row['method'] == 'historical_prior_ridge_1']
        denominator = sum(float(row['registered_in_selected_units']) for row in chosen)
        metrics[dimension, 'proportional'] = sum(float(row['proportional_MAE_pp']) * float(row['registered_in_selected_units']) for row in chosen) / denominator
    for key, value in metrics.items():
        plot_rows.append(dict(figure='ecological-errors', dimension=key[0], method=key[1], MAE_pp=value))
    columns = sorted({key for row in plot_rows for key in row})
    with (output / 'complete-plotted-data.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator='\n'); writer.writeheader(); writer.writerows(plot_rows)
    for mobile in [False, True]:
        suffix = '-mobile' if mobile else ''
        fig, axes = setup(mobile)
        for ax, dimension, title in zip(axes, ['age_group', 'race_ethnicity'], ['Age', 'Race / Hispanic origin']):
            selected = [row for row in cps if row['state_code'] == 'US' and row['year'] == '2024' and row['dimension'] == dimension]
            names = list(GROUPS[dimension])
            for year, color, offset in [('2022', BLUE, .12), ('2024', ACCENT, -.12)]:
                lookup = {row['group']: float(row['reported_voting_pct']) for row in cps if row['state_code'] == 'US' and row['year'] == year and row['dimension'] == dimension}
                for i, name in enumerate(names):
                    value = lookup[name]
                    ax.scatter([value], [i + offset], color=color, s=35, zorder=3)
                    ax.text(value + 1.8, i + offset, f'{value:.1f}%', fontsize=9.5 if mobile else 11, va='center', color=color)
            ax.set(yticks=range(len(names)), yticklabels=[textwrap.fill(SHORT.get(name, name), 13 if mobile else 20) for name in names],
                   xlim=(0, 100), ylim=(len(names) - .5, -.5), xticks=[0, 25, 50, 75, 100])
            ax.set_title(title, fontsize=12 if mobile else 15, loc='left', pad=12)
        caption = 'Reported voting divided by all weighted civilian noninstitutionalized adult citizens in each source group.'
        heading(fig, 'Reported voting among adult citizens', 'United States, including D.C.  Blue: 2022 midterm.  Terracotta: 2024 presidential.',
                ['Census CPS public survey aggregates. Percentages are within each group, not shares of voters.',
                 'Unknown/noninterview cases remain in the denominator. No design confidence intervals are estimated here.'], mobile)
        save(fig, output, 'national-CPS-age-race' + suffix, caption,
             'Paired national CPS source-reported voting percentages by age and exclusive race/Hispanic-origin groups in 2022 and 2024. Unknown outcomes remain in the full adult-citizen denominator.')
        fig, axes = setup(mobile, panels=1)
        ax = axes[0]
        fig.subplots_adjust(left=.40 if mobile else .25, top=.75)
        names = [row['group'] for row in sorted(compare, key=lambda row: int(row['group_code'])) if row['query'] == 'reported-year-weight']
        for i, name in enumerate(names):
            selected = {row['query']: row for row in compare if row['group'] == name}
            if not all(row['supported'] == 'True' for row in selected.values()):
                ax.text(2, i, 'Sparse outcome support', fontsize=9 if mobile else 11, color=MUTED, va='center')
                continue
            yes = float(selected['reported-year-weight']['source_weighted_positive_pct'])
            record = float(selected['validated-year-weight']['source_weighted_positive_pct'])
            ax.plot([record, yes], [i, i], color=GRID, linewidth=1.5)
            ax.scatter([record, yes], [i, i], color=[BLUE, ACCENT], s=30, zorder=3)
        ax.set(yticks=range(len(names)), yticklabels=[textwrap.fill(SHORT.get(name, name), 13 if mobile else 19) for name in names],
               xlim=(0, 100), ylim=(len(names) - .5, -.5), xticks=[0, 25, 50, 75, 100])
        heading(fig, 'Religion: two different turnout measures', '2022 CES adult-citizen sample. Blue: voting record. Terracotta: says voted.',
                ['Identical year-specific weights and group denominators; missing outcomes are retained.',
                 'No record includes unmatched files, not confirmed abstention. The gap is not a measure of false reporting.',
                 'Groups need 100 source cases and 30 in each outcome for headline display; all queries are downloadable.'], mobile)
        save(fig, output, 'national-CES-religion' + suffix,
             'Source-weighted positive reports and voting-file records, using the same full survey base. These measures are not interchangeable.',
             'National 2022 CES religion groups, comparing the weighted percentage saying they voted with the percentage having a voting record. Some smaller outcome cells are held. No record does not confirm abstention.')
        fig, axes = setup(mobile)
        methods = [('unregularized_ecological', 'Precinct fit alone', MUTED),
                   ('proportional', 'Proportional allocation', '#A9A69F'),
                   ('historical_prior_only', 'Prior + totals', BLUE),
                   ('historical_prior_ridge_1', 'Prior + fitted effects', ACCENT)]
        limit = max(20, 5 * math.ceil(max(metrics.values()) / 5))
        for ax, dimension in zip(axes, ['race', 'age']):
            for index, (method, label, color) in enumerate(methods):
                value = metrics[dimension, method]
                ax.barh(index, value, height=.5, color=color, zorder=2)
                ax.text(value + .3, index, f'{value:.1f}', fontsize=10.5 if mobile else 12, va='center')
            ax.set(yticks=range(len(methods)), yticklabels=[textwrap.fill(label, 15 if mobile else 22) for _, label, _ in methods],
                   xlim=(0, limit), ylim=(len(methods) - .5, -.5), xticks=np.linspace(0, limit, 5))
            ax.set_title(dimension.title(), fontsize=12 if mobile else 15, loc='left', pad=12)
            ax.set_xlabel('Mean absolute error\n(percentage points)' if mobile else 'Mean absolute error (percentage points)', fontsize=10.5 if mobile else 12)
        improves = all(metrics[dimension, 'historical_prior_only'] < metrics[dimension, 'proportional'] for dimension in ['race', 'age'])
        title = 'Historical priors improve this backtest' if improves else 'Group turnout is hard to infer'
        heading(fig, title, 'North Carolina, 2024. Five county holdouts; hidden group outcomes checked afterward.',
                ['Only reconciled registered-voter source partitions are included. Current aggregate totals are supplied to every allocation.',
                 'The prior uses 2022 data. The combined model uses prespecified ridge strength 1; other strengths remain in the full results.',
                 'This is conditional allocation accuracy in one state, not independent 2026 turnout validation.'], mobile)
        save(fig, output, 'precinct-inference-backtest' + suffix,
             'Registration-weighted absolute group-rate errors on held-out counties, comparing source-prior and ecological allocations.',
             'Two panels compare county-held-out age and race allocation errors in North Carolina. All methods use the same held-out source subset. Lower errors are better.')
    numerical = {str(path.relative_to(product)): hashlib.sha256(path.read_bytes()).hexdigest()
                 for path in [product / 'national/complete-CPS-national-state-survey-estimates.csv',
                              product / 'national/complete-CES-national-religion-descriptions.csv',
                              product / 'ecology/complete-ecological-validation-by-group.csv']}
    for path in output.glob('*.caption.json'):
        receipt = json.loads(path.read_text())
        receipt['numerical_input_sha256'] = numerical
        receipt['renderer_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        path.write_text(json.dumps(receipt, indent=2) + '\n')
    return metrics


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--product', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    render(args.product, args.output)
