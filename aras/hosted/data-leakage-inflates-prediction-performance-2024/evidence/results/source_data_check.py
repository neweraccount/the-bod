# ARA-authored helper (written by the ARA compiler, NOT part of the paper's code).
# Purpose: recompute the summary statistics quoted in this ARA from the paper's own
# Source Data workbook (per-seed prediction-performance values; no participant-level data).
#
# Input : data/source_data.xlsx from https://github.com/mattrosenblatt7/leakage_neuroimaging
#         at commit 0980c685342131b34958c3f00cdc3f6512de84ac (byte-identical to the
#         journal's Source Data file 41467_2024_46150_MOESM4_ESM.xlsx), and
#         data/pheno_similarity.csv from the same commit (7 aggregate rows).
# Output: markdown printed to stdout (saved as source_data_check.md next to this file).
# Usage : python source_data_check.py <path/to/source_data.xlsx> <path/to/pheno_similarity.csv>
# Requires pandas + openpyxl.
#
# Conventions: "median" = median over the 100 cross-validation seeds of a pipeline;
# "delta" = median(leaky pipeline) - median(gold standard), same dataset and phenotype.
# All values are printed to 3 decimals.
import sys

import pandas as pd

XLSX, PHENO = sys.argv[1], sys.argv[2]
S = pd.read_excel(XLSX, sheet_name=None)

LT = {'gold': 'Gold standard', 'gold_minus_covars': 'No covariate regression',
      'gold_minus_site': 'No site correction', 'gold_minus_site_covars': 'No site or covariate',
      'gold_zscore': 'Z-score phenotype (removed from paper)', 'leak_zscore': 'Leaky z-score (removed from paper)',
      'leak_feature': 'Leaky feature selection', 'leak_site': 'Leaky site correction',
      'leak_covars': 'Leaky covariate regression', 'leak_family': 'Family leakage',
      'leak_subj_5': 'Subject leakage (5%)', 'leak_subj_10': 'Subject leakage (10%)',
      'leak_subj_20': 'Subject leakage (20%)'}
ORDER = list(LT.values())
PH = {'age': 'Age', 'ap': 'Attention problems', 'attn': 'Attention problems', 'mr': 'Matrix reasoning',
      'Age': 'Age', 'Attention problems': 'Attention problems', 'Matrix reasoning': 'Matrix reasoning'}


def num(df, cols):
    df = df.copy()
    for c in cols:
        df[c] = pd.to_numeric(df[c])
    return df


def md(df, idx=True):
    df = df.reset_index() if idx else df
    names = ['/'.join(str(p) for p in c if str(p)) if isinstance(c, tuple) else str(c) for c in df.columns]
    head = '| ' + ' | '.join(names) + ' |'
    sep = '|' + '---|' * len(df.columns)
    rows = []
    for _, r in df.iterrows():
        cells = []
        for v in r.values:
            if isinstance(v, float):
                cells.append('' if pd.isna(v) else f'{v:.3f}')
            else:
                cells.append(str(v))
        rows.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join([head, sep] + rows)


def norm(df):
    df = df.copy()
    df['leakage_type'] = df['leakage_type'].map(lambda x: LT.get(x, x))
    df['pheno'] = df['pheno'].map(lambda x: PH.get(x, x))
    return df


def order_cols(t):
    cols = [c for c in ORDER if c in t.columns]
    return t[cols]


def median_table(sheet, metric, dataset=None):
    df = norm(num(S[sheet], [metric]))
    if dataset:
        df = df[df.dataset == dataset]
    t = df.groupby(['dataset', 'pheno', 'leakage_type'])[metric].median().unstack('leakage_type')
    return order_cols(t)


def delta_table(t):
    return t.sub(t['Gold standard'], axis=0).drop(columns=['Gold standard'])


out = []
P = out.append
P('# Source Data recomputation (ARA-authored)\n')
P('Produced by `source_data_check.py` from the paper\'s Source Data workbook (sheet names in each heading). '
  'Values are medians over the 100 cross-validation seeds unless stated; deltas are median(leaky) - median(gold standard). '
  'These are ARA-computed numbers, not numbers printed in the paper.\n')

# Main-text HCPD figures 2-5 (r) and Supplementary Fig. 1 (q2)
for sheet, title in [('figure_2', 'Fig. 2'), ('figure_3', 'Fig. 3'), ('figure_4', 'Fig. 4'), ('figure_5', 'Fig. 5')]:
    df = norm(num(S[sheet], ['r', 'q2']))
    n = df.groupby(['pheno', 'leakage_type']).seed.nunique()
    t = df.groupby(['pheno', 'leakage_type'])[['r', 'q2']].median()
    P(f'## {title} (sheet `{sheet}`, HCPD): median r and q2 per pipeline; seeds per cell: {sorted(set(n))}\n')
    P(md(t) + '\n')

for sheet, metric, label in [('figure_s1', 'r', 'r'), ('figure_s1', 'q2', 'q2')]:
    t = median_table(sheet, metric)
    P(f'## All datasets, ridge, median {label} (sheet `{sheet}`; used for Figs. 2-5, 7, Supp. Figs. 1, 5, 6)\n')
    P(md(t.T) + '\n')
    P(f'### Delta {label} = median(leaky) - median(gold), ridge, all datasets\n')
    d = delta_table(t)
    P(md(d.T) + '\n')
    P(f'### Range of delta {label} across dataset x phenotype cells (min / max), ridge\n')
    P(md(d.agg(['min', 'max']).T) + '\n')
    P(f'### Same range excluding HCPD (ABCD, HBN, PNC only), ridge\n')
    dd = d[d.index.get_level_values('dataset') != 'hcpd']
    P(md(dd.agg(['min', 'max']).T) + '\n')

for sheet, model in [('figure_s10', 'SVR'), ('figure_s11', 'CPM')]:
    for metric in ['r', 'q2']:
        t = median_table(sheet, metric)
        P(f'## {model}, median {metric} (sheet `{sheet}`; Supp. Figs. 10-13)\n')
        P(md(t.T) + '\n')
        d = delta_table(t)
        P(f'### {model}: range of delta {metric} across dataset x phenotype cells (min / max)\n')
        P(md(d.agg(['min', 'max']).T) + '\n')

for metric in ['r', 'q2']:
    t = median_table('figure_10', metric)
    P(f'## Structural connectome (HCPD DTI), ridge, median {metric} (sheet `figure_10`; Fig. 10 / Supp. Fig. 14)\n')
    P(md(t.T) + '\n')
    d = delta_table(t)
    P(f'### DTI: range of delta {metric} across phenotypes (min / max)\n')
    P(md(d.agg(['min', 'max']).T) + '\n')

# Fig. 6 twin
df = num(S['figure_6'], ['r'])
t = df.groupby(['pheno', 'leakage_type']).r.agg(['median', 'count']).unstack('leakage_type')
P('## Fig. 6 (sheet `figure_6`, ABCD twins, ridge): median r and number of seeds\n')
P(md(t) + '\n')
m = df.groupby(['pheno', 'leakage_type']).r.median().unstack()
P('### Fig. 6 delta r (twin leakage - gold standard)\n')
P(md((m['Twin leakage'] - m['Gold standard']).to_frame('delta_r')) + '\n')

# Supp Fig 2/3 twin across models
df = num(S['figure_s2'], ['r'])
m = df.groupby(['pheno', 'model_type', 'leak_twins']).r.median().unstack('leak_twins')
m.columns = ['no_leakage_median_r' if c is False or c == False else 'twin_leakage_median_r' for c in m.columns]  # noqa: E712
m['delta_r'] = m['twin_leakage_median_r'] - m['no_leakage_median_r']
P('## Supp. Figs. 2-3 (sheet `figure_s2`, ABCD twins): median r by phenotype x model\n')
P(md(m) + '\n')
ps = pd.read_csv(PHENO)
ps['mae_ratio'] = ps['all_twin_mae'] / ps['all_other_mae']
P('## Supp. Fig. 3 phenotype similarity (data/pheno_similarity.csv; MAE ratio = all_twin_mae / all_other_mae, as in make_plots.ipynb)\n')
P(md(ps, idx=False) + '\n')

# Supp Fig 4 simulation
df = num(S['figure_s4'], ['r'])
g = df.groupby(['pheno', 'family_percentage', 'leak']).r
t = pd.concat([g.median().rename('median'), g.quantile(0.025).rename('p2.5'), g.quantile(0.975).rename('p97.5')], axis=1).unstack('leak')
t.columns = [f'{a}_{"family_leakage" if b else "no_leakage"}' for a, b in t.columns]
t['delta_median'] = t['median_family_leakage'] - t['median_no_leakage']
P(f'## Supp. Fig. 4 (sheet `figure_s4`, ABCD family-percentage simulation, ridge); seeds = {df.seed.nunique()}\n')
P(md(t) + '\n')

# Fig. 7
df = num(S['figure_7'], ['r_diff', 'q2_diff'])
g = df.groupby('leakage_type')
t = pd.concat([g.r_diff.median().rename('median_delta_r'), g.r_diff.quantile(.25).rename('q1_delta_r'),
               g.r_diff.quantile(.75).rename('q3_delta_r'), g.q2_diff.median().rename('median_delta_q2'),
               g.q2_diff.quantile(.25).rename('q1_delta_q2'), g.q2_diff.quantile(.75).rename('q3_delta_q2'),
               g.size().rename('n_rows')], axis=1).sort_values('median_delta_r', ascending=False)
P('## Fig. 7 (sheet `figure_7`): per-seed delta pooled over datasets x phenotypes, median and quartiles\n')
P(md(t) + '\n')

# Fig. 8 coefficients and Supp Fig 8 network rank correlation
for sheet, metric, title in [('figure_8', 'r_coef', 'Fig. 8 median r_coef vs gold standard'),
                             ('figure_s8', 'spearman_network_feat', 'Supp. Fig. 8 median subnetwork rank correlation vs gold standard')]:
    t = median_table(sheet, metric)
    t = t.drop(columns=[c for c in t.columns if c.startswith('Gold') or 'removed' in c])
    P(f'## {title} (sheet `{sheet}`)\n')
    P(md(t.T) + '\n')
    P(f'### {title}: range across dataset x phenotype (min / max)\n')
    P(md(t.agg(['min', 'max']).T) + '\n')

# Supp Fig 7 coefficient-similarity matrices (11 x 11 each)
labels = ['Gold standard', 'No covariate regression', 'No site correction', 'No site or covariate',
          'Leaky covariate regression', 'Family leakage', 'Leaky feature selection', 'Leaky site correction',
          'Subject leakage (5%)', 'Subject leakage (10%)', 'Subject leakage (20%)']
P('## Supp. Fig. 7 (sheet `figure_s7`): coefficient-correlation matrices, row/column order as in the figure\n')
for _, r in S['figure_s7'].iterrows():
    rows = [[float(v) for v in line.replace('[', ' ').replace(']', ' ').split()]
            for line in r['cmat_mean'].split('\n ')]
    flat = [v for row in rows for v in row]
    k = int(round(len(flat) ** 0.5))
    mat = pd.DataFrame([flat[i * k:(i + 1) * k] for i in range(k)], index=labels[:k], columns=[f'c{j+1}' for j in range(k)])
    P(f'### {r["dataset"].upper()} - {r["pheno"]} (matrix size {k}x{k}; c1..c{k} follow the row order; NaN = pipeline unavailable)\n')
    P(md(mat) + '\n')

# Fig. 9 / Supp. Fig. 9 sample size
df = num(S['figure_9'], ['r', 'r_gold'])
df['delta_r'] = df['r'] - df['r_gold']
df = norm(df)
keep = ['Leaky feature selection', 'Leaky site correction', 'Leaky covariate regression', 'Family leakage', 'Subject leakage (20%)']
df = df[df.leakage_type.isin(keep)]
g = df.groupby(['dataset', 'pheno', 'leakage_type', 'sample_size']).delta_r
t = pd.concat([g.median().rename('median'), g.min().rename('min'), g.max().rename('max'), g.size().rename('n')], axis=1)
P('## Fig. 9 (sheet `figure_9`): per-evaluation delta r = r_leaky - r_gold (single 5-fold run), 10 resamples x 10 CV seeds\n')
P(md(t) + '\n')
df9 = norm(num(S['figure_s9'], ['r_diff_med']))
g = df9.groupby(['dataset', 'pheno', 'leakage_type', 'sample_size']).r_diff_med
t = pd.concat([g.median().rename('median'), g.min().rename('min'), g.max().rename('max'), g.size().rename('n')], axis=1)
P('## Supp. Fig. 9 (sheet `figure_s9`): delta r of medians over 10 CV seeds, per resample\n')
P(md(t) + '\n')

# Baseline strength vs leakage effect (ridge, 12 dataset x phenotype cells; used for claim C06)
t = median_table('figure_s1', 'r')
rows = []
for lt in ['Leaky feature selection', 'Subject leakage (20%)', 'Leaky covariate regression']:
    d = t[lt] - t['Gold standard']
    ok = d.notna()
    rho = t['Gold standard'][ok].rank().corr(d[ok].rank())
    rows.append({'leakage_type': lt, 'n_cells': int(ok.sum()), 'spearman_rho(gold r, delta r)': rho})
P('## Baseline strength vs leakage effect (sheet `figure_s1`, ridge): Spearman rank correlation between gold-standard median r and delta r across dataset x phenotype cells\n')
P(md(pd.DataFrame(rows), idx=False) + '\n')

# ---- Added in fix round 1 (appended so that earlier SDC line numbers are unchanged) ----

# C06: per dataset, does the phenotype with the lowest gold-standard median r have the largest delta r?
t = median_table('figure_s1', 'r')
rows = []
for lt in ['Leaky feature selection', 'Subject leakage (20%)']:
    for ds in ['abcd', 'hbn', 'hcpd', 'pnc']:
        sub = t.loc[ds]
        d = sub[lt] - sub['Gold standard']
        weakest = sub['Gold standard'].idxmin()
        largest = d.idxmax()
        rows.append({'leakage_type': lt, 'dataset': ds, 'lowest_gold_r_phenotype': weakest,
                     'largest_delta_r_phenotype': largest, 'same': 'yes' if weakest == largest else 'no'})
P('## C06 check (sheet `figure_s1`, ridge): per dataset, phenotype with the lowest gold-standard median r vs phenotype with the largest delta r\n')
P(md(pd.DataFrame(rows), idx=False) + '\n')

# C05: trend of the family-percentage simulation (delta of medians vs family fraction)
df = num(S['figure_s4'], ['r', 'family_percentage'])
g = df.groupby(['pheno', 'family_percentage', 'leak']).r.median().unstack('leak')
g['delta'] = g[True] - g[False]
rows = []
for ph, sub in g.groupby(level='pheno'):
    fr = sub.index.get_level_values('family_percentage').to_series().reset_index(drop=True)
    dl = sub['delta'].reset_index(drop=True)
    rows.append({'pheno': ph, 'n_fractions': len(dl), 'spearman_rho(fraction, delta median r)': fr.rank().corr(dl.rank()),
                 'delta_at_0.3': float(dl.iloc[0]), 'delta_at_1.0': float(dl.iloc[-1])})
P('## C05 check (sheet `figure_s4`): Spearman rank correlation between family fraction and delta of medians (family leakage - no leakage), per phenotype\n')
P(md(pd.DataFrame(rows), idx=False) + '\n')

# C07: spread across the same 10 resamples, single 5-fold run vs median over 10 CV seeds (matched counts)
df = num(S['figure_9'], ['r', 'r_gold'])
df['delta_r'] = df['r'] - df['r_gold']
df = norm(df)
df = df[df.leakage_type.isin(keep)]
G = ['dataset', 'pheno', 'leakage_type', 'sample_size']
sd_single = df.groupby(G + ['kfold_seed']).delta_r.std().groupby(G).median().rename('sd_single')
sd_med = df9.groupby(G).r_diff_med.std().rename('sd_median_of_10')
T = pd.concat([sd_single, sd_med], axis=1).dropna()
T['smaller'] = T['sd_median_of_10'] < T['sd_single']
rows = []
for lt, sub in T.groupby('leakage_type'):
    rows.append({'leakage_type': lt, 'n_combinations': len(sub), 'n_median_of_10_sd_smaller': int(sub['smaller'].sum())})
rows.append({'leakage_type': 'All five', 'n_combinations': len(T), 'n_median_of_10_sd_smaller': int(T['smaller'].sum())})
P('## C07 check (sheets `figure_9`, `figure_s9`): SD across the 10 resamples of (a) single-run delta r for one CV seed '
  '(median of this SD over the 10 seeds) and (b) delta r of medians over 10 CV seeds; count of dataset x phenotype x N '
  'combinations where (b) < (a). Both SDs use 10 values.\n')
P(md(pd.DataFrame(rows), idx=False) + '\n')
rows = []
for lt in ['Leaky feature selection', 'Subject leakage (20%)']:
    x = df9[df9.leakage_type == lt]
    rows.append({'leakage_type': lt, 'n_resample_values': len(x), 'n_at_or_below_0': int((x.r_diff_med <= 0).sum()),
                 'min_delta_r_of_medians': x.r_diff_med.min()})
P('### C07 check: delta r of medians over 10 CV seeds (sheet `figure_s9`), all datasets, phenotypes, N and resamples\n')
P(md(pd.DataFrame(rows), idx=False) + '\n')
rng = df.groupby(G).delta_r.agg(lambda x: x.max() - x.min()).unstack('sample_size')
P('### C07 check: single-run delta r range (max - min over 100 evaluations, sheet `figure_9`) larger at N = 100 than at N = 400\n')
P(md(pd.DataFrame([{'n_combinations': len(rng), 'n_range_N100_gt_N400': int((rng[100] > rng[400]).sum())}]), idx=False) + '\n')

# C11: sign agreement of delta r and delta q2 for "No covariate regression" (ridge, 12 cells)
tr = median_table('figure_s1', 'r')
tq = median_table('figure_s1', 'q2')
dr = tr['No covariate regression'] - tr['Gold standard']
dq = tq['No covariate regression'] - tq['Gold standard']
c = pd.DataFrame({'delta_r': dr, 'delta_q2': dq})
c['opposite_signs_both_abs_ge_0.01'] = ((c.delta_r * c.delta_q2 < 0) & (c.delta_r.abs() >= 0.01) & (c.delta_q2.abs() >= 0.01)).map({True: 'yes', False: 'no'})
P('## C11 check (sheet `figure_s1`, ridge): No covariate regression, delta r vs delta q2 per dataset x phenotype cell\n')
P(md(c) + '\n')

print('\n'.join(out))
