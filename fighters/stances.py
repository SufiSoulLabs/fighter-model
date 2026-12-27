"""stances.txt and steps.txt -> `stance` of every style in styles.json, and stances.json for the drawing; habits.json -> `lean`; both into model.json too: python3 fighters/stances.py   (after styles.py)"""
import json, pathlib
h = pathlib.Path(__file__).parent; S = json.loads((h / 'styles.json').read_text()); B = json.loads((h / 'book/styles-book.json').read_text()); alias = {a: n for n, s in S.items() for a in (n, *s.get('aka', []))}; out, seen, odd = {}, {}, []
for l in (h / 'stances.txt').read_text().splitlines():
    if not l or l[0] == '#': continue
    n, v, say, who, src = [x.strip() for x in l.split('|')]; v = [float(x) for x in v.split()]; assert len(v) == 14, l; out[n] = dict(v=v, say=say, src=src)
    for w in who.split(', '):
        k = alias.get(w)
        if not k: odd.append(w); continue
        assert k not in seen, f'{w}: {n} and {seen[k]}'; seen[k] = n
for l in (h / 'steps.txt').read_text().splitlines():
    if l and l[0] != '#': n, how, sec, up, src = [x.strip() for x in l.split('|')]; assert how == 'pass', l; out[n]['step'] = dict(time=float(sec), up=[float(x) for x in up.split()], src=src)
BODY = {'hand', 'throw', 'kick', 'hold', 'knee', 'elbow', 'head', 'body'}; bare = [n for n in B if any(m['kind'] in BODY for m in B[n]['moves'])]
print('not a name we know:', odd); print('styles of the body without a stance:', [n for n in bare if n not in seen]); print({n: list(seen.values()).count(n) for n in out})
for n, s in S.items(): s.pop('stance', None); s |= {'stance': seen[n]} if n in seen else {}
P = json.loads((h / 'par.json').read_text()) if (h / 'par.json').exists() else {}; L = json.loads((h / 'habits.json').read_text()) if (h / 'habits.json').exists() else {}
for n, s in S.items(): s.pop('lean', None); s.pop('par', None); s |= {'lean': L[n]} if L.get(n) else {}; s |= {'par': P[n]} if n in P and L.get(n) else {}
C = json.loads((h / 'chain.json').read_text())     # combinations: the numbers, and the sports that throw them
for n, s in S.items(): s.pop('chain', None); s |= {'chain': 1} if n in C['styles'] else {}
W = json.loads((h / 'sense.json').read_text())     # the good judgement of the specialists
for n, s in S.items(): s.pop('sense', None); s |= {'sense': W[n]} if n in W else {}
gone = {l.split('|')[0].strip() for l in (h / 'out.txt').read_text().splitlines() if l and l[0] != '#'}; assert not set(L) - set(S) - gone, set(L) - set(S)
(h / 'styles.json').write_text(json.dumps(S, ensure_ascii=False, separators=(',', ':'))); (h / 'stances.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
if (h / 'model.json').exists(): m = json.loads((h / 'model.json').read_text()); m |= {'styles': S, 'stances': out, 'chain': C}; (h / 'model.json').write_text(json.dumps(m, ensure_ascii=False, separators=(',', ':')))
