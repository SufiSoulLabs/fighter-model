"""Recorded moves as joint places, side view first (forward, up, sideways, in cm), for the shadows on the test page: python3 fighters/poses.py -> poses.json"""
import json, pathlib, numpy as np
from measure import book, places, B, I, CUTS, STRIKES, pair, strike
from bones import mend
out = {}
for n, m in book['moves'].items():
    if n in ('swing', 'swung'): continue
    P = places(m, n in CUTS); P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; out[n] = np.round(P[..., [2, 1, 0]] * 100).astype(int).reshape(len(P), -1).tolist()
blows = {}
for n in STRIKES: blows[n] = np.round(strike(n)[2]).astype(int).reshape(-1, len(B) * 3).tolist()
def chin(c, rest=15):
    """In ten of the cut kicks the head hangs 30 to 73 degrees forward all the way through, also standing in guard: that is how their skeleton was drawn, not what the man did (the other recordings: -35 to 20). The whole clip is turned back until its middle picture holds the head like our body at rest; the nods in it stay."""
    X = np.array(c, float).reshape(len(c), len(B), 3); u = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9); g = lambda b: X[:, B.index(b)]; up = u(g('neck_01') - g('spine_02')); fwd = u(np.cross(up, g('upperarm_l') - g('upperarm_r'))); side = np.cross(fwd, up); h = g('Head') - g('neck_01'); a = np.degrees(np.arctan2((h * fwd).sum(-1), (h * up).sum(-1))); m = np.median(a)
    if m < 25: return c
    k = np.radians(m - rest); f, y, z = (h * fwd).sum(-1), (h * up).sum(-1), (h * side).sum(-1); X[:, B.index('Head')] = g('neck_01') + ((f * np.cos(k) - y * np.sin(k))[:, None] * fwd + (y * np.cos(k) + f * np.sin(k))[:, None] * up + z[:, None] * side); return np.round(X).astype(int).reshape(len(c), -1).tolist()
out = {n: chin(c) for n, c in out.items()} | blows
# Two defences: the shin raised against a low kick (recorded), the legs thrown back against a takedown (drawn)
for n, c, a, k in (('shin', 'w-check', None, 5), ('sprawl', 'd-sprawl', 9, 9)):
    P = pair(c)[0]; P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; a = a or int(P[:, [I['calf_l'], I['calf_r']], 1].max(1).argmax()); t = np.clip(np.r_[a - k * np.array([1, 2 / 3, 1 / 3, 0]), a + np.arange(1, 10) * 1.25], 0, len(P) - 1).round().astype(int); out[n] = np.round(P[t]).astype(int).reshape(-1, len(B) * 3).tolist()
# Getting up from the ground, drawn after BJ Penn's and Greg Jackson's MMA books (ground.txt): only the one who gets up
for n, c in (('rise', 'd-getup'), ('bail', 'd-bail')): P = mend(pair(c)[0], B)[0]; P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; out[n] = np.round(P[::2]).astype(int).reshape(-1, len(B) * 3).tolist()
out |= json.loads((pathlib.Path(__file__).parent / 'react.json').read_text())     # blown off his feet by the last heavy blow (react.py)
# Two people at once, 30 pictures a second: [first picture, the picture where he has hold of the other one, last picture]. Both stand round the middle between them, turned so that the other one is always in front
duo = {}
for n, (c, a, k, z) in dict(tackle=('w-legs', 12, 25, 51), throw=('w-down', 22, 30, 70), lift=('w-lift', 2, 8, 46), clinch=('w-tie', 8, 14, 50), waist=('w-waist', 0, 4, 28), pin=('w-top', 0, 2, 25),
    hip=('d-hip', 0, 9, 42), reap=('d-osoto', 6, 20, 60), shoulder=('d-seoi', 7, 20, 66), trip=('d-inside', 0, 14, 72), snap=('d-snap', 0, 2, 12), choke=('d-choke', 0, 6, 60), guillotine=('d-guillotine', 0, 6, 30), armbar=('d-armbar', 10, 26, 70), triangle=('d-triangle', 0, 14, 62), armlock=('d-kimura', 0, 9, 60), leglock=('d-kneebar', 0, 6, 40), turn=('d-turn', 0, 0, 77)).items():
    fixed = [mend(P, B) for P in pair(c, a, z + 1)]; print(n, 'joints moved, cm: middle', *(f'{np.median(d):.1f}' for _, d in fixed), 'most', *(f'{d.max():.0f}' for _, d in fixed)); out2 = [np.round(P).astype(int).reshape(len(P), -1).tolist() for P, _ in fixed]
    duo[n] = dict(hold=k - a, a=out2[0], b=out2[1])
f = pathlib.Path(__file__).parent / 'poses.json'; own = {p.stem: json.loads(p.read_text()) for p in sorted((f.parent / 'own').glob('*.json'))}
def even(c): X = np.array(c, float).reshape(len(c), len(B), 3); return np.round(mend(X, B)[0]).astype(int).reshape(len(c), -1).tolist()      # single moves: only the few whose bones changed their length by more than a tenth
def stretch(c): X = np.array(c, float).reshape(len(c), len(B), 3); return max(np.ptp(L := np.linalg.norm(X[:, B.index(f'{a}_{s}')] - X[:, B.index(f'{b}_{s}')], axis=1)) / np.median(L) for s in 'lr' for a, b in (('thigh', 'calf'), ('calf', 'foot'), ('upperarm', 'lowerarm'), ('lowerarm', 'hand')))
for D in (out, *own.values()):
    for n, c in D.items():
        if stretch(c) > .1: print('evened', n); D[n] = even(c)
f.write_text(json.dumps({'bones': B, 'moves': out, 'duo': duo, 'own': own}, separators=(',', ':'))); print(f.stat().st_size // 1024, 'KB')
