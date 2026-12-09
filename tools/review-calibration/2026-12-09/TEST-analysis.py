# SYNTHETIC TEST CODE - NOT REAL
import csv
rows = {r['period']: r for r in csv.DictReader(l for l in open('TEST-results.csv') if not l.startswith('#'))}
def share(r, near_col):
    n = int(r['n']); near = int(r[near_col]); bg = int(r['background'])
    return 100 * (near - bg) / n
we = share(rows['weekend_2025'], 'near_2pct')
wd = share(rows['weekday_2025'], 'near_1pct')
print(f'weekend {we:.1f}%  weekday {wd:.1f}%  difference {we - wd:.1f} points')
