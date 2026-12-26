"""The map of the ground: which position leads to which, and by what, out of GrappleMap (public domain, drawn after teachers): python fighters/measure/ground.py FOLDER   (FOLDER/GrappleMap.txt; fetched when missing)
A position belongs to the first of GROUPS among its own tags. A way begins and ends at a drawn position: found by the distances between all joints, so wherever and however turned it was drawn. How often a way is drawn says how much teachers show it, NOT how often it happens in a fight."""
import collections, pathlib, sys, urllib.request, numpy as np
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / 'moves')]; import drawn as D
f = pathlib.Path(sys.argv[1]) / 'GrappleMap.txt'; f.exists() or urllib.request.urlretrieve(D.HOME, f); L = D.read(f.read_text())
GROUPS = [('mount', {'mount', 's_mount', 'high_mount'}), ('back', {'back', 'back_mount', 'seatbelt'}), ('half guard', {'half_guard', 'deep_half', 'quarter_guard', 'lockdown', 'half_butterfly'}), ('guard', {'full_guard', 'closed_guard', 'open_guard', 'butterfly', 'rubber_guard', 'spider_guard', 'de_la_riva', 'x_guard', 'single_leg_x', 'z_guard', 'combat_base', 'seated_guard'}), ('side control', {'side_control', 'knee_on_belly', 'north_south', 'judo_side', 'top_on_side', 'scarf_hold', 'kesa'}), ('turtle', {'turtle', 'front_headlock', 'referee'}), ('standing', {'standing'})]
tags = lambda n: set(' '.join(x[5:] for x in n if x.startswith('tags:')).split()); up = np.triu_indices(46, 1)
def sign(p): p = p.reshape(46, 3); return np.linalg.norm(p[up[0]] - p[up[1]], axis=1)
def group(t): return next((g for g, s in GROUPS if s & t), None)
pos = [(n, tags(t), P) for n, t, P in L if len(P) == 1]; ways = [(n, tags(t), P) for n, t, P in L if len(P) > 1]; X = np.array([sign(P[0]) for _, _, P in pos]).astype(np.float32); G = [group(t) for _, t, _ in pos]
LR = [D.JOINTS.index({'_l': j[:-2] + '_r', '_r': j[:-2] + '_l'}.get(j[-2:], j)) for j in D.JOINTS]
def where(p):      # also with the two people changed over, and as in a mirror (left and right limbs change over)
    p = p.reshape(2, 23, 3); T = np.stack([sign(q) for q in (p, p[::-1], p[:, LR], p[::-1][:, LR])]).astype(np.float32); d = np.stack([np.abs(X - s).max(1) for s in T]).min(0); i = int(d.argmin()); return i if d[i] < .02 else None
M, N, lost = collections.Counter(), collections.defaultdict(list), 0
for n, t, P in ways:
    a, b = where(P[0]), where(P[-1])
    if a is None or b is None: lost += 1; continue
    M[G[a], G[b]] += 1; N[G[a], G[b]].append(n.replace('\\n', ' '))
print(len(pos), 'positions,', len(ways), 'ways between them,', lost, 'not found again;', {str(k): v for k, v in collections.Counter(G).most_common()})
print('\nfrom, to: ways drawn')
for (a, b), k in M.most_common():
    if a and b and a != b: print(f'{a} -> {b}: {k}   e.g. ' + '; '.join(N[a, b][:3])[:150])
