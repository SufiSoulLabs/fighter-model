"""Real human bodies for the fighters: python fighters/body.py MPFB2_DATA   ->  body.json  (skin, bones, hands; one build for each row of builds.txt)
The body is MakeHuman's (CC0), out of the free package anny:  pip download --no-deps anny==0.6.2 -d W && cd W && python -m zipfile -e anny-*.whl x   -> MPFB2_DATA is W/x/anny/data/mpfb2
hands.json: finger directions taken from CC0 clips by hand, for Vesper. Needs numpy and fast-simplification.
OURS, NOT MEASURED: how much of a build is muscle where builds.txt has no source for it, and 1 kg a litre for a whole body, lungs and all."""
import gzip, json, sys, pathlib, numpy as np, fast_simplification as fs
D = pathlib.Path(sys.argv[1]); here = pathlib.Path(__file__).parent; FACES = 2600
V0, F = [], []
for l in open(D / '3dobjs/base.obj'):
    p = l.split()
    if p[:1] == ['v']: V0.append([float(x) for x in p[1:4]])
    elif p[:1] == ['f']: F.append([int(q.split('/')[0]) - 1 for q in p[1:]])
V0 = np.array(V0); G = json.loads((D / 'mesh_metadata/basemesh_vertex_groups.json').read_text()); ids = lambda n: np.concatenate([np.arange(a, b + 1) for a, b in G[n]])
W = json.loads((D / 'rigs/standard/weights.game_engine.json').read_text())['weights']; T = np.array([t for q in F for t in ([q[0], q[1], q[2]], [q[0], q[2], q[3]])[:len(q) - 2]]); on = np.zeros(len(V0), bool); on[ids('body')] = True; T = T[on[T].all(1)]
def target(n, of='macrodetails'):
    d = np.zeros_like(V0)
    for l in gzip.open(D / 'targets' / of / f'{n}.target.gz', 'rt'):
        p = l.split()
        if p and p[0] != '#': d[int(p[0])] += [float(x) for x in p[1:4]]
    return d
um = {(m, w): target(f'universal-male-young-{m}muscle-{w}weight') for m in ('average', 'max') for w in ('min', 'average', 'max')}
base = V0 + sum(target(f'{r}-male-young') for r in ('african', 'asian', 'caucasian')) / 3
BELLY = target('stomach-pregnant-incr', 'stomach') * .22 + target('torso-scale-horiz-incr', 'torso') * .35 + target('hip-scale-horiz-incr', 'hip') * .3 + target('buttocks-volume-incr', 'buttocks') * .3 + sum(target(f'measure-{x}-circ-incr', 'torso') * k for x, k in (('waist', 1), ('underbust', .7), ('bust', .45), ('hips', .8)))
def mix(w, m, belly=0):      # w: -1 the thinnest, 0 average, 1 the heaviest shape there is, above that further the same way. m: muscle
    o = 'max' if w > 0 else 'min'; k = abs(w); return base + BELLY * belly + sum(s * (um[n, 'average'] * (1 - k) + um[n, o] * k) for n, s in (('average', 1 - m), ('max', m)))
turn = lambda a: a[..., [2, 1, 0]] * .1      # forward, up, left; metres
body = np.unique(T); vol = lambda v: abs(np.einsum('ij,ij->i', v[T[:, 0]], np.cross(v[T[:, 1]], v[T[:, 2]])).sum()) / 6
def fit(h, kg, m, leg):
    def find(make, ok, lo, hi):
        for _ in range(26):
            x = (lo + hi) / 2; v = turn(make(x)); v = v * h / np.ptp(v[body, 1]); lo, hi = (x, hi) if ok(v) else (lo, x)
        return x, v
    light = lambda v: vol(v) * 1000 < kg
    if leg: w, _ = find(lambda x: mix(x, m), lambda v: thick(v, 'thigh_l', 'calf_l', .5)[0] < leg, -1., 2.); b, v = find(lambda x: mix(w, m, x), light, 0., 4.)      # the thigh as it was measured, the rest of the weight around the middle
    else: b, (w, v) = 0, find(lambda x: mix(x, m), light, -1., 1.2)
    v[:, 1] -= v[body, 1].min(); return v, w, b
BONES = json.loads((here / 'poses.json').read_text())['bones']; cube = dict(neck_01='neck', Head='head', clavicle='clavicle', upperarm='shoulder', lowerarm='elbow', hand='hand', thigh='upper-leg', calf='knee', foot='ankle', ball='foot-1')
R = json.loads((D / 'rigs/standard/rig.game_engine.json').read_text())
def joint(v, b, end='head'): h = R[b if b in R else b.lower()][end]; return v[ids(h['cube_name'])].mean(0) if h['strategy'] == 'CUBE' else v[h['vertex_indices']].mean(0)
FING = dict(Thumb='thumb', Index='index', Middle='middle', Ring='ring', Pinky='pinky'); HANDS = json.loads((here / 'hands.json').read_text()); unit = lambda a: a / np.linalg.norm(a)
def between(a, b):
    a, b = unit(a), unit(b); c = np.cross(a, b); d = a @ b; K = np.array([[0, -c[2], c[1]], [c[2], 0, -c[0]], [-c[1], c[0], 0]]); return np.eye(3) + K + K @ K / (1 + d)
def hands(v, how):
    v = v.copy(); rest = v.copy()
    for s, side in (('l', 1), ('r', -1)):
        J = lambda f, k: joint(rest, f'{f}_0{k}_{s}'); al = unit(J('middle', 1) - joint(rest, f'hand_{s}')); ac = J('index', 1) - J('pinky', 1); ac = unit(ac - al * (ac @ al)); pa = np.cross(al, ac); pa *= np.sign(pa @ [0, -.7, -side])
        for d, f in FING.items():
            at = J(f, 1)
            for k in (1, 2, 3):
                b = f'{f}_0{k}_{s}'; a, z = J(f, k), J(f, k + 1) if k < 3 else joint(rest, b, 'tail'); q = HANDS[how][d][k - 1]; to = unit(al * q[0] + ac * q[1] + pa * q[2]); M = between(z - a, to)
                for i, w in W[b]: v[i] += w * (M @ (rest[i] - a) + at - rest[i])
                at = at + to * np.linalg.norm(z - a)
    return v
def thick(v, a, b, at):      # front to back, and across, of a limb at a share of its length, metres
    A, B = joint(v, a), joint(v, b); d = unit(B - A); f = unit(np.array([1., 0, 0]) - d * d[0]); s = np.cross(d, f); own = {i for i, x in W[a] if x > .5}; P = v[[i for i in body if i in own]]; o = P - A; al = o @ d; near = (abs(al - at * np.linalg.norm(B - A)) < .012) & (np.linalg.norm(o - np.outer(al, d), axis=1) < .17); return round(float(np.ptp(o[near] @ f)), 3), round(float(np.ptp(o[near] @ s)), 3)
rows = [[x.strip() for x in l.split('|')] for l in (here / 'builds.txt').read_text().splitlines() if l and l[0] != '#']; out = {}; mid = None
for n, h, kg, m, leg, who, src in rows:
    v, w, b = fit(float(h), float(kg), float(m), float(leg)); out[n] = v; print(n, 'weight shape', round(w, 2), 'belly', round(b, 2), 'litres', round(vol(v) * 1000, 1), 'height', round(float(np.ptp(v[body, 1])), 3)); assert -1 < w < 1.15 and b < 3.5 and abs(vol(v) * 1000 - float(kg)) < 1, 'this build is outside what the shapes can do'
for n, v in out.items(): print(n, 'thigh', thick(v, 'thigh_l', 'calf_l', .5), 'upper arm', thick(v, 'upperarm_l', 'lowerarm_l', .5), 'calf', thick(v, 'calf_l', 'foot_l', .3))
v = hands(out[rows[0][0]], 'loose')[body]; at = np.full(len(V0), -1); at[body] = np.arange(len(body)); v1, t1 = fs.simplify(v.astype('f4'), at[T].astype('i4'), target_count=FACES)
near = np.array([np.argmin(((v - p) ** 2).sum(1)) for p in v1]); pick, back = np.unique(near, return_inverse=True); t1 = back[t1]; t1 = t1[(t1[:, 0] != t1[:, 1]) & (t1[:, 1] != t1[:, 2]) & (t1[:, 0] != t1[:, 2])]; pick = body[pick]
w = np.zeros((len(V0), len(BONES)))
for b, L in W.items():
    b = {'head': 'Head'}.get(b, b); k = BONES.index(b if b in BONES else f'hand_{b[-1]}' if b[-2:] in ('_l', '_r') else 'pelvis')
    for i, x in L: w[i, k] += x
w = w[pick]; top = np.argsort(-w, 1)[:, :3]; x = np.take_along_axis(w, top, 1); x /= x.sum(1, keepdims=True)
cm = lambda a: np.round(a * 1000).astype(int).reshape(-1).tolist(); grip = np.flatnonzero((w[:, [BONES.index('hand_l'), BONES.index('hand_r')]]).sum(1) > .5)
J = dict(bones=BONES, faces=t1.reshape(-1).tolist(), bone=top.reshape(-1).tolist(), much=np.round(x * 100).astype(int).reshape(-1).tolist(), hand=grip.tolist(), builds={})
for n, h, kg, m, leg, who, src in rows:
    v = out[n]; J['builds'][n] = dict(at=cm(np.stack([joint(v, b) for b in BONES])), fist=cm(hands(v, 'fist')[pick]), open=cm(hands(v, 'open')[pick][grip]), kg=float(kg), m=float(h), styles=[a.strip() for a in who.split(',')], src=src)
(here / 'body.json').write_text(json.dumps(J, separators=(',', ':'))); print(len(pick), 'points', len(t1), 'faces', (here / 'body.json').stat().st_size // 1000, 'KB')
