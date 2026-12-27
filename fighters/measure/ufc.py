"""What MMA fighters really do, out of 8,066 UFC fights round by round: python fighters/measure/ufc.py FILE   FILE = data/scraped/scraped_fight_details.csv of github.com/Yahlawat/UFC_Data_WEBSCRAPING (MIT; collected from ufcstats.com, 1995 to April 2025; the site itself now refuses programs, so do not try it).
ONLY SUMS leave this file: no names, no rows, nothing of the table goes into the repository. Counted: men, rounds of 5 minutes fought to the end, since 2010. "Try" = landed or not. Significant strikes are all from a distance and the hard ones in the clinch and on the ground."""
import csv, sys, re, statistics as st, collections
csv.field_size_limit(10 ** 8); KD = collections.Counter(); S = collections.defaultdict(list); W = collections.defaultdict(list); fights = 0; mix = collections.Counter()
def of(x): m = re.match(r'\s*(\d+) of (\d+)', x or ''); return (int(m[1]), int(m[2])) if m else None
def sec(x): m = re.match(r'\s*(\d+):(\d+)', x or ''); return int(m[1]) * 60 + int(m[2]) if m else None
for r in csv.DictReader(open(sys.argv[1])):
    y = re.search(r'(19|20)\d\d', r['date'] or ''); div = r['division'] or ''
    if not y or int(y[0]) < 2010 or 'Women' in div or '(5-5-5' not in (r['time_format'] or ''): continue
    try: last = int(float(r['last_round']))
    except ValueError: continue
    fights += 1; end = (r['last_round_time'] or '').strip()
    for k in range(1, last + 1):
        cut = k == last and end != '5:00'
        for i in '12': h = of(r[f'r{k}_sig_str_head_{i}']); KD['cut short' if cut else 'whole'] += float(r[f'r{k}_kd_{i}'] or 0); KD['head blows landed'] += h[0] if h else 0
        if cut: continue
        c = [sec(r[f'r{k}_ctrl_{i}']) for i in '12']
        if None in c: continue
        S['held down or against the fence, both together, s'].append(sum(c))
        for i, o in ('12', '21'):
            won = (r[f'win_loss_{i}'] or '').strip()[:1]; g = {n: of(r[f'r{k}_{n}_{i}']) for n in ('total_str', 'sig_str', 'sig_str_head', 'sig_str_body', 'sig_str_leg', 'sig_str_dist', 'sig_str_clinch', 'sig_str_ground', 'td')}
            if None in g.values(): continue
            for n, v in g.items(): S[n + ' tries'].append(v[1]); S[n + ' landed'].append(v[0]); W[n, won].append(v[1]); mix[n] += v[1]; mix[n + '!'] += v[0]
            S['holds tried'].append(float(r[f'r{k}_sub_att_{i}'] or 0)); S['turned the other over (reversals)'].append(float(r[f'r{k}_rev_{i}'] or 0)); ctrl = c[int(i) - 1]; S['his control, s'].append(ctrl)
            if g['td'][0]: S['his control in a round with a takedown, s, for each one'].append(ctrl / g['td'][0])
            S['knocked him down'].append(float(r[f'r{k}_kd_{i}'] or 0))
print(fights, 'fights,', len(S['sig_str tries']), "rounds (each man's counted by itself)")
for n, v in S.items(): q = st.quantiles(v, n=4); print(f'{n}: middle {q[1]:.0f}, half of them {q[0]:.0f} to {q[2]:.0f}, mean {st.mean(v):.2f}, any at all in {100 * sum(x > 0 for x in v) / len(v):.0f}%')
t = mix['sig_str']; print('of all significant tries:', {n[8:]: round(100 * mix[n] / t) for n in mix if n.startswith('sig_str_') and '!' not in n}); print('landed of tries:', {n: round(100 * mix[n + '!'] / mix[n]) for n in list(mix) if '!' not in n})
print('winners and losers, mean tries:', {n: (round(st.mean(W[n, 'W']), 1), round(st.mean(W[n, 'L']), 1)) for n in ('sig_str', 'td', 'sig_str_ground')})
print('knockdowns, also in the round in which it ended:', dict(KD), f"a fight {(KD['whole'] + KD['cut short']) / fights:.2f}, of these in rounds that went on to the end {KD['whole'] / fights:.2f}")
