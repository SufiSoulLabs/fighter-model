"""How grapplers get from one position to the next, counted in real no-gi jiu-jitsu matches: python fighters/measure/grapplers.py FILE   FILE = NGJJ_Data/ngW3.csv of github.com/brighalvy/amcModels (GPL-3: only sums are used here, no names, no rows), the data of Halverson and others 2026, arxiv.org/abs/2610.31787.
TKD takedown, SWP sweep, GPS guard pass, BTK back taken, SUB submission, with A behind it: tried and not finished; PGD pulls guard, CLI clinch, RST starts again. Jiu-jitsu without blows, NOT MMA: there a man underneath is hit and wants up."""
import csv, sys, collections
R = list(csv.DictReader(open(sys.argv[1]))); M = collections.OrderedDict(); C = collections.Counter(); N = collections.defaultdict(collections.Counter)
for r in R: M.setdefault((r['Year'], r['Category'], r['Combat']), []).append(r)
for m in M.values():
    for r in m: C[r['Code']] += 1
    for a, b in zip(m, m[1:]): N[a['Code']][b['Code'] + (' (same man)' if a['Athlete'] == b['Athlete'] else ' (the other)')] += 1
print(len(R), 'actions,', len(M), 'matches,', sorted({r['Year'] for r in R})); print(dict(C.most_common()))
for n in ('TKD', 'SWP', 'GPS', 'BTK', 'SUB'): a, b = C[n], C[n + 'A']; print(f'{n}: finished {a}, tried and not finished {b}: works {100 * a / max(a + b, 1):.0f}%')
for n in ('TKD', 'PGD', 'SWP', 'GPS', 'BTK', 'BTKA', 'SUBA'): t = sum(N[n].values()); print(f'after {n} ({t}):', ', '.join(f'{k} {100 * v / t:.0f}%' for k, v in N[n].most_common(7)))
