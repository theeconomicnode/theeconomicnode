"""Post-run check (Dec 15, 2026): the discovery fee rule (explore/p022/code/a022.py) with the episode end at
'at or below 1.5x' (as used) and 'strictly below 1.5x' (protocol wording). Discovery-sample fee series only;
reads no confirmation data. Run: python3 -I fee_end_check.py > fee_end_check_output.txt"""
import pandas as pd
R = 'explore/results/'  # research archive (discovery-sample aggregates; not published)
w = pd.read_csv(R + 'q022_02_price_proof_bands/weekly.csv', comment='#').fillna(0); w['week'] = pd.to_datetime(w.week)
f = pd.read_csv(R + 'q068_03_who_sets_the_fee/daily.csv', comment='#')[['day', 'median']]; f['week'] = pd.to_datetime(f.day)
f['week'] = f.week - pd.to_timedelta(f.week.dt.weekday, unit='D'); fw = f.groupby('week')['median'].median()
w = w.set_index('week').join(fw.rename('fee')); w = w[w.index >= '2014-01-01']
w['tr'] = w.fee.rolling(52, min_periods=26).median().shift(1)
W = w.reset_index()
def run(strict):
    eps = []; i = 0
    while i < len(W) - 1:
        r = W.loc[i]
        if r.tr > 0 and r.fee > 3 * r.tr and W.loc[i + 1].fee > 3 * r.tr:
            base = r.tr; j = i
            while j < len(W) and (W.loc[j].fee >= 1.5 * base if strict else W.loc[j].fee > 1.5 * base): j += 1
            eps.append((str(W.loc[i, 'week'].date()), str(W.loc[min(j, len(W) - 1), 'week'].date()))); i = j + 1
        else: i += 1
    return eps
a, b = run(False), run(True)
print('end at or below 1.5x (as used):', a)
print('end strictly below 1.5x       :', b)
print('identical:', a == b)
