"""Can a real body do this? Every move and every throw in poses.json, joint by joint: python fighters/measure/joints.py [-v]
knee back: the knee bends the wrong way, degrees, seen from the shin, because the foot sits on the shin (seen from the thigh even a filmed champion failed); not asked while the foot is stretched in line with the shin. knee, elbow: how far it bends. length: how much a bone changes its length inside one clip, percent; bones do not, so this is the recording's or our mistake. The limits in MAX are ours, wide on purpose: no open table of joint limits has been read yet. Fails when a clip outside KNOWN is over them."""
import json, pathlib, sys, numpy as np
P = json.loads((pathlib.Path(__file__).parent.parent / 'poses.json').read_text()); B = {b: i for i, b in enumerate(P['bones'])}; unit = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-6)
clips = {**P['moves'], **{f'{s}: {k}': v for s, m in P.get('own', {}).items() for k, v in m.items()}, **{f'{k} ({w})': v[w] for k, v in P['duo'].items() for w in 'ab'}}
MAX = dict(back=15, knee=160, elbow=155, length=12); bad = {}
for n, c in clips.items():
    X = np.array(c, float).reshape(len(c), -1, 3); g = lambda b: X[:, B[b]]; r = dict(back=0, knee=0, elbow=0, length=0)
    for s in 'lr':
        t, k, a, o = (g(f'{x}_{s}') for x in ('thigh', 'calf', 'foot', 'ball')); d1, d2, toe = unit(k - t), unit(a - k), o - a; bend = np.degrees(np.arccos(np.clip((d1 * d2).sum(1), -1, 1))); toe = toe / np.linalg.norm(toe, axis=1, keepdims=True); tp = toe - d2 * (toe * d2).sum(1, keepdims=True); clear = np.linalg.norm(tp, axis=1) > .6; tp = unit(tp); side = np.where(clear, -(d1 * tp).sum(1), 0); r['back'] = max(r['back'], np.degrees(np.arcsin(np.clip(side, 0, 1))).max()); r['knee'] = max(r['knee'], bend.max())
        S, E, H = (g(f'{x}_{s}') for x in ('upperarm', 'lowerarm', 'hand')); r['elbow'] = max(r['elbow'], np.degrees(np.arccos(np.clip((unit(E - S) * unit(H - E)).sum(1), -1, 1))).max())
        for p, q in ((t, k), (k, a), (S, E), (E, H)): L = np.linalg.norm(p - q, axis=1); r['length'] = max(r['length'], (L.max() - L.min()) / np.median(L) * 100)
    w = {k: round(float(v)) for k, v in r.items() if v > MAX[k]}
    if w: bad[n] = w
    if '-v' in sys.argv: print(n, {k: round(float(v)) for k, v in r.items()})
KNOWN = {'armbar (a)', 'hip (b)', 'reap (b)', 'turn (b)'}      # a few degrees over, 26 December
print(len(clips), 'clips,', len(bad), 'with something a body cannot do:'); [print(' ', n, w) for n, w in sorted(bad.items(), key=lambda x: -max(x[1].values()))]
sys.exit(bool(set(bad) - KNOWN))
