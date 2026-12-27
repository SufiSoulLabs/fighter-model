"""How far are we, counted, not felt: python3 fighters/tools/known.py   For every bare-hand style of the book, which of the five things have a source."""
import json, pathlib
h = pathlib.Path(__file__).parent.parent; J = lambda f: json.loads((h / f).read_text()); S, B, M, L = J('styles.json'), J('book/styles-book.json'), J('book/matched.json'), J('habits.json')
bare = [n for n in B if any(m['kind'] in {'hand', 'throw', 'kick', 'hold', 'knee', 'elbow', 'head', 'body'} for m in B[n]['moves']) and n in S]     # out.txt: what the owner left out is not in styles.json
fav = [(n, x) for n in bare for x in S[n]['favourites']]; ours = [(n, x) for n, x in fav if x not in S[n]['names']]; close = [(n, x) for n, x in fav if x in S[n]['stand'] and (n, x) not in ours]
rows = lambda f: {l.split('|')[0].strip() for l in (h / f).read_text().splitlines() if l and l[0] != '#'}; counted = {l.split('|')[0].strip() for l in (h / 'fights.txt').read_text().splitlines() if l and l[0] != '#'}
print(len(bare), 'bare-hand styles')
print('stands: a measured or drawn stance', sum('stance' in S[n] for n in bare))
print('does: favourites', len(fav), '| the same move', len(fav) - len(ours) - len(close), '| a close move', len(close), '| our choice', len(ours))
print('does: styles with a move done by somebody of the style', sum(any(v[1] == 'own' for v in M.get(n, {}).values()) for n in bare), '| all three favourites are the same move', sum(not S[n]['stand'] for n in bare))
print('thinks: counted in real fights', sum(n in counted for n in bare), '| rules only', sum(n in rows('rules.txt') and n not in counted for n in bare), '| a page says something', sum(bool(S[n]['said']) and n not in counted for n in bare), '| nothing', sum(not S[n]['said'] and n not in counted and n not in rows('rules.txt') for n in bare))
good = [n for n in bare if n in counted and 'stance' in S[n]]; print('stance and counts both:', good)
print('\nTHE TEN, without those left out (ten.txt says what yes means and what is missing; "does" is worked out here)'); T, C = {}, rows('favourites.txt')
for l in (h / 'ten.txt').read_text().splitlines():
    if l and l[0] != '#': n, w, y, *_ = [x.strip() for x in l.split('|')]; assert y in ('yes', 'partly', 'no') and w in ('stands', 'moves', 'defends', 'thinks') and n in B, l; n in S and T.setdefault(n, {}).update({w: y})
for n, t in T.items():
    seen = [M.get(n, {}).get(str(i), ['', 'like'])[1] in ('own', 'same', 'drawn') for i in range(len(B[n]['moves']))]; t['does'] = 'yes' if all(seen) and n in C else 'no' if not any(seen) else 'partly'; assert (t['stands'] == 'yes') == ('stance' in S[n]), n
    print(f'{n:22}', *(f'{w} {t[w]:7}' for w in ('stands', 'moves', 'does', 'defends', 'thinks')), f'| {sum(seen)} of {len(seen)} moves to be seen | not yet: ' + ', '.join(m['name'] for m, s in zip(B[n]['moves'], seen) if not s))
A = [y for t in T.values() for y in t.values()]; print('of', len(A), 'boxes: yes', A.count('yes'), '| partly', A.count('partly'), '| no', A.count('no'), '| complete styles', sum(set(t.values()) == {'yes'} for t in T.values()))
