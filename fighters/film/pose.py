"""Puts real bodies into a filmed fight: python film/pose.py MHR_ASSETS IN.raw OUT.bin [pictures a second]      (IN.raw: tools/film.cjs OUT.raw ...)
The body is MHR, the Momentum Human Rig (Meta, Apache 2.0, github.com/facebookresearch/MHR): 127 joints, its own limits for every joint, and flesh that learned from scans how it moves with a pose.
For the whole fight at once we look for the angles that follow the recorded points best and stay human: inside the limits, feet that stand do not slide, nothing goes through the floor, an arm or the other man, no jerks, eyes on the other.
The weights below are OUR OWN, by eye. Needs torch and `pip install mhr`; assets: mhr-download-assets --lod 1"""
import sys, time, pathlib, numpy as np, torch
from mhr import MHR
from scipy.spatial.transform import Rotation as Rot
BONES = 'pelvis spine_01 spine_02 spine_03 neck_01 Head clavicle_l upperarm_l lowerarm_l hand_l clavicle_r upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l ball_l thigh_r calf_r foot_r ball_r'.split(); B = {b: i for i, b in enumerate(BONES)}
MAP = {**{f'{a}_{s}': f'{s}_{b}' for s in 'lr' for a, b in dict(upperarm='uparm', lowerarm='lowarm', hand='wrist', thigh='upleg', calf='lowleg', foot='foot', ball='ball').items()}, 'neck_01': 'c_neck', 'Head': 'c_head'}
FACES = [[-94, 138, -12, 173, -71, -191, -38, 111, -174, 44, 155, 127, 101, 38, -116, 80, 22, 177, -76, 87], [8, -157, 14, -214, -115, 27, 64, -55, 176, 328, -34, 30, -88, -135, 35, 130, 132, -85, 63, -90]]
torch.set_num_threads(4); unit = lambda v: v / (v.norm(dim=-1, keepdim=True) + 1e-8)
def qmul(a, b): ax, ay, az, aw = a.unbind(-1); bx, by, bz, bw = b.unbind(-1); return torch.stack([aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz], -1)
def qrot(q, v): u = q[..., :3]; t = 2 * torch.cross(u, v.expand(u.shape), dim=-1); return v + q[..., 3:] * t + torch.cross(u, t, dim=-1)
qinv = lambda q: q * torch.tensor([-1., -1, -1, 1])
class Rig:
    def __init__(s, assets):
        s.m = MHR.from_files(assets, device='cpu', lod=1); z = np.load(f'{assets}/rig.npz', allow_pickle=False); s.names = [str(n) for n in z['parameter_names'][:204]]; s.P = {n: i for i, n in enumerate(s.names)}; s.J = {str(n): i for i, n in enumerate(z['joint_names'])}
        k = z['limit_parameter_index']; ok = k < 136; s.li = torch.tensor(k[ok]).long(); s.lo, s.hi = torch.tensor(z['limit_min'][ok]), torch.tensor(z['limit_max'][ok]); s.pre = z['joint_prerotations'][s.J['root']]; s.rest = s.state(torch.zeros(1, 204))[0].detach()
    def state(s, p): c = s.m.character_torch; return c.joint_parameters_to_skeleton_state(c.model_parameters_to_joint_parameters(torch.cat([p, p.new_zeros(len(p), 117)], 1)))
    def fingers(s, kind):      # fist: rolled in and the thumb over it; open: a hand that takes hold
        o = {}
        for f in ('index', 'middle', 'ring', 'pinky'):
            for i, a in zip('123', (1.42, 1.55, 1.25) if kind else (.42, .5, .3)): o[f'{f}{i}_rz'] = a
        o.update(dict(thumb0_ry=.35, thumb0_rz=.35, thumb1_rz=.75, thumb2_rz=.85, thumb3_rz=1.0) if kind else dict(thumb1_rz=.15, thumb2_rz=.25, thumb3_rz=.2)); return {s.P[f'{h}_{k}']: v for h in 'lr' for k, v in o.items()}
class cast:
    """man 0 or 1: his dials (muscle.npz), his face (FACES: thrown with dice and chosen by eye), his muscle"""
    def __init__(s, R, k):
        z = np.load(pathlib.Path(__file__).parent / 'muscle.npz'); s.R, s.id = R, torch.tensor(z[f'id{k}']).clone(); s.id[20:40] = torch.tensor(FACES[k]) / 100; s.push = torch.tensor(z[f'push{k}'].astype('f4')); s.scale = torch.zeros(204); s.scale[136:204] = torch.tensor(z[f'p{k}'])[136:204]; F = R.m.faces; v = R.m.character_torch.blend_shape(torch.cat([s.id, torch.zeros(72)])[None])[0]; n = torch.zeros_like(v); f = torch.cross(v[F[:, 1]] - v[F[:, 0]], v[F[:, 2]] - v[F[:, 0]], dim=-1); [n.index_add_(0, F[:, i], f) for i in range(3)]; s.off = unit(n) * s.push[:, None]; s.k = k
        # MHR closes its eyes' openings with a sheet of skin from lid to lid (its edges shrink when the eye shuts): cut out, and an eyeball set where the lids say it lies
        g = R.m.character_torch.blend_shape.shape_vectors[45:]; from mhr import FACE_EXPRESSION_NAMES as FN; b0 = R.m.character_torch.blend_shape.base_shape; shut = b0 + g[FN.index('eyesClosed_L')] + g[FN.index('eyesClosed_R')]; e = F[:, [[0, 1], [1, 2], [2, 0]]]; d0, d1 = ((q[e[..., 0]] - q[e[..., 1]]).norm(dim=-1) for q in (b0, shut)); eye = R.rest[[R.J['l_eye'], R.J['r_eye']], :3]; close = torch.cdist(b0[F].mean(1), eye).min(1)[0] < 2.6; sheet = close & (((d1 / d0) < .55) & (d0 > .07)).sum(1).ge(2); s.sheet = sheet; r = .0; s.balls = []
        with torch.no_grad(): sk, st = s.skin(s.scale[None], bare=True); fc = torch.zeros(1, 72); fc[0, [FN.index('eyesClosed_L'), FN.index('eyesClosed_R')]] = 1; sc = s.skin(s.scale[None], fc, bare=True)[0][0]
        for i, side in enumerate('lr'):
            rim = torch.unique(F[sheet & (v[F[:, 0], 0] * (1 - 2 * i) > 0)]); p = sk[0, rim]; j = st[0, R.J[f'{side}_eye'], :3]; c = j.clone(); r = 1.4
            for _ in range(200): q = p - c; c = c + (q * (1 - (r + .015) / q.norm(dim=1, keepdim=True))).mean(0) * torch.tensor([.6, .3, 1.5])
            lid = sc[(sc - c - torch.tensor([0, 0, 1.2])).norm(dim=1) < 1.35]      # back into the head until the shut lids lie over it
            for _ in range(80):
                if (lid - c).norm(dim=1).quantile(.06) > r + .02: break
                c = c - torch.tensor([0, 0, .01])
            s.balls.append((c, r))
        a, b = torch.meshgrid(torch.linspace(0, np.pi, 19), torch.linspace(0, 2 * np.pi, 29)[:-1], indexing='ij'); s.ball = torch.stack([torch.sin(a) * torch.cos(b), torch.sin(a) * torch.sin(b), torch.cos(a)], -1).reshape(-1, 3).float(); m = len(s.ball); q = lambda i, j: i * 28 + j % 28; bf = torch.tensor([t for i in range(18) for j in range(28) for t in ((q(i, j), q(i + 1, j), q(i + 1, j + 1)), (q(i, j), q(i + 1, j + 1), q(i, j + 1)))]); s.eyeF = torch.cat([bf + 18439, bf + 18439 + m]); s.F = F[~sheet]; hs = st[0, R.J['c_head']]; s.eyeC = [qrot(qinv(hs[3:7])[None], (c - hs[:3])[None])[0] for c, _ in s.balls]; s.headrest = hs[3:7]
    def skin(s, p, face=None, look=None, bare=False):
        """(n, 204) angles, (n, 72) face, (n, 3) point the eyes look at (cm) -> (n, 18439 + eyeballs, 3) in cm"""
        c = s.R.m.character_torch; jp = c.model_parameters_to_joint_parameters(torch.cat([p, p.new_zeros(len(p), 117)], 1)); st = c.joint_parameters_to_skeleton_state(jp); v = c.blend_shape(torch.cat([s.id.expand(len(p), 45), torch.zeros(len(p), 72) if face is None else face], 1)) + s.off + s.R.m.pose_correctives_model(joint_parameters=jp); v = c.skin_points(skel_state=st, rest_vertex_positions=v)
        if bare: return v, st
        h = st[:, s.R.J['c_head']]; turn = qmul(h[:, 3:7], qinv(s.headrest)[None].expand(len(h), 4)); ahead = qrot(turn, torch.tensor([0., 0, 1])); up = qrot(turn, torch.tensor([0., 1, 0])); eyes = []
        for i, (c0, (_, r)) in enumerate(zip(s.eyeC, s.balls)):
            c1 = h[:, :3] + qrot(h[:, 3:7], c0); z = ahead
            if look is not None: d = unit(look - c1); k = (d * ahead).sum(-1, keepdim=True).clamp(-1, 1); most = .42; ang = torch.acos(k); side = unit(d - k * ahead); z = torch.where(ang > most, ahead * np.cos(most) + side * np.sin(most), d) if True else d
            x = unit(torch.cross(up, z, dim=-1)); y = torch.cross(z, x, dim=-1); B_ = torch.stack([x, y, z], -1); eyes.append(c1[:, None] + r * (s.ball @ B_.transpose(1, 2)))
        return torch.cat([v] + eyes, 1), st
    def rest(s):
        with torch.no_grad(): return s.skin(s.scale[None])[0][0]
def solve(R, raw, scale, steps=700, log=True):
    """raw (T, 2, 22, 3) metres in our world, ctl (T, 2, 6); gives (2T, 204)"""
    pts, ctl = raw[..., :66].reshape(len(raw), 2, 22, 3), raw[..., 66:]; T = len(pts); W = torch.tensor(np.stack([-pts[..., 2], pts[..., 1], pts[..., 0]], -1).transpose(1, 0, 2, 3).reshape(2 * T, 22, 3).copy()).float(); C = torch.tensor(ctl.transpose(1, 0, 2).reshape(2 * T, 6).copy()).float(); g = lambda b: W[:, B[b]]
    hips = (g('thigh_l') + g('thigh_r')) / 2; left = unit(g('thigh_l') - g('thigh_r')); up = unit(g('spine_02') - g('pelvis')); fwd = unit(torch.cross(left, up, dim=-1)); up = torch.cross(fwd, left, dim=-1); F = torch.stack([left, up, fwd], -1).numpy(); pre = Rot.from_quat(R.pre); e = (pre.inv() * Rot.from_matrix(F) * pre).as_euler('xyz')
    for a in range(3):
        for k in range(2): e[k * T:(k + 1) * T, a] = np.unwrap(e[k * T:(k + 1) * T, a])
    p = torch.zeros(2 * T, 204); p += scale.repeat_interleave(T, 0); p[:, 3:6] = torch.tensor(e).float(); s0 = R.state(p); mid = (s0[:, R.J['l_upleg'], :3] + s0[:, R.J['r_upleg'], :3]) / 200; u = 1.0
    q = p.clone(); q[:, 0] += 1; u = float((R.state(q)[0, R.J['root'], 0] - s0[0, R.J['root'], 0]).abs() + (R.state(q)[0, R.J['root'], 1:3] - s0[0, R.J['root'], 1:3]).norm()); q = p.clone(); D = []
    for a in range(3): q = p[:1].clone(); q[:, a] += 1; D.append((R.state(q)[0, R.J['root'], :3] - s0[0, R.J['root'], :3]))
    p[:, :3] = (hips - mid) * 100 @ torch.linalg.inv(torch.stack(D)); p0 = p.clone()
    for grip in (0, 1):
        for i, v in R.fingers(1).items(): p[:, i] = v
    op = C[:, 1]; k = torch.exp(-torch.arange(-6, 7) ** 2 / 12.); k /= k.sum(); smooth = lambda x: torch.cat([torch.nn.functional.conv1d(torch.nn.functional.pad(h[None, None], (6, 6), mode='replicate'), k[None, None])[0, 0] for h in x.split(T)]); op = smooth(op)[:, None]; fi, of = R.fingers(1), R.fingers(0); ix = list(fi); p[:, ix] = torch.tensor([fi[i] for i in ix]) * (1 - op) + torch.tensor([of.get(i, 0.) for i in ix]) * op
    base = p.clone(); free = [i for i in range(68) if 'flexible' not in R.names[i]]; x = p[:, free].clone().requires_grad_(True); unit_ = torch.ones(len(free)); unit_[:3] = 100 / u * .5 if u > 5 else .5; lim = [(free.index(int(i)), a, b) for i, a, b in zip(R.li, R.lo, R.hi) if int(i) in free]; li = torch.tensor([l[0] for l in lim]); lo, hi = (torch.tensor([float(l[k]) for l in lim]) for k in (1, 2))
    y = torch.zeros_like(x).requires_grad_(True); opt = torch.optim.Adam([y], lr=.03, betas=(.9, .99)); J = R.J; rest = R.rest; name = lambda b: J[MAP[b]]
    limbs = [(a, b, w) for s in 'lr' for a, b, w in ((f'upperarm_{s}', f'lowerarm_{s}', 1.), (f'lowerarm_{s}', f'hand_{s}', 1.), (f'thigh_{s}', f'calf_{s}', 1.5), (f'calf_{s}', f'foot_{s}', 1.5), (f'foot_{s}', f'ball_{s}', .4))]; La, Lb = (torch.tensor([name(l[i]) for l in limbs]) for i in (0, 1)); Lw = torch.tensor([l[2] for l in limbs]); Ld = torch.stack([unit(g(b) - g(a)) for a, b, _ in limbs], 1); r_ = lambda a, b: unit(rest[J[b], :3] - rest[J[a], :3])
    ends = ['hand_l', 'hand_r', 'foot_l', 'foot_r']; Ei = torch.tensor([name(b) for b in ends]); Et = torch.stack([g(b) for b in ends], 1); Ew = torch.tensor([.8, .8, 2.5, 2.5]); chest = unit(g('upperarm_l') - g('upperarm_r')); back = unit(g('neck_01') - g('pelvis')); hipT = hips; duo = C[:, 0:1]
    # a foot that rests in the recording must rest here
    foot = torch.stack([g('ball_l'), g('ball_r')], 1); lowest = torch.stack([h[..., 1].flatten().quantile(.1) for h in foot.split(T)]).repeat_interleave(T)[:, None]; v = torch.zeros(2 * T, 2); v[1:] = (foot[1:] - foot[:-1]).norm(dim=-1) * FPS; v[T] = 0; still = ((v < .35) & (foot[..., 1] < lowest + .05)).float(); near = (foot[..., 1] < lowest + .05).float(); Bi = torch.tensor([J['l_ball'], J['r_ball']])
    # spheres along the bones: against each other and the other man (radius in metres, ours, from the slices of the body)
    chain = [('c_spine0', 'c_spine1', .125, 't'), ('c_spine1', 'c_spine3', .125, 't'), ('l_uparm', 'r_uparm', .085, 't'), ('l_upleg', 'r_upleg', .11, 't'), ('c_neck', 'c_head', .06, 'n'), ('c_head', 'c_head_null', .085, 'n')] + [(f'{s}_{a}', f'{s}_{b}', r, s + k) for s in 'lr' for a, b, r, k in (('uparm', 'lowarm', .048, 'u'), ('lowarm', 'wrist', .038, 'a'), ('wrist', 'middle2', .035, 'a'), ('upleg', 'lowleg', .075, 'h'), ('lowleg', 'foot', .05, 'c'))]
    S = []; [S.append((J[a], J[b], f, r, k)) for a, b, r, k in chain for f in (.1, .37, .63, .9)]; Sa, Sb = (torch.tensor([s[i] for s in S]) for i in (0, 1)); Sf = torch.tensor([s[2] for s in S])[:, None]; Sr = torch.tensor([s[3] for s in S]); kind = [s[4] for s in S]; join = {('lu', 't'), ('ru', 't'), ('lh', 't'), ('rh', 't'), ('lu', 'la'), ('ru', 'ra'), ('lh', 'lc'), ('rh', 'rc'), ('n', 't'), ('lu', 'n'), ('ru', 'n')}; own = [(i, j) for i in range(len(S)) for j in range(i) if kind[i] != kind[j] and (kind[i], kind[j]) not in join and (kind[j], kind[i]) not in join]; Oi, Oj = (torch.tensor([o[k] for o in own]) for k in (0, 1)); Rij = Sr[:, None] + Sr[None] - .022; Fl = torch.tensor([J[f'{s}_{b}'] for s in 'lr' for b in ('lowleg', 'lowarm', 'wrist', 'foot', 'ball', 'uparm')] + [J['c_head'], J['c_spine1'], J['c_spine3'], J['root']]); Fr = torch.tensor([.055, .045, .035, .066, .02, .055] * 2 + [.09, .10, .10, .11]); zf = torch.tensor([0., 0, 1]); yf = torch.tensor([0., 1, 0]); swap = torch.cat([torch.arange(T, 2 * T), torch.arange(T)]); reg = torch.full((len(free),), .012); [reg.__setitem__(free.index(R.P[n]), w) for n, w in {**{f'{s}_{b}': w for s in 'lr' for b, w in dict(wrist_ry=.8, wrist_rz=.8, lowarm_twist=.05, lowleg_twist=.4, foot_lean0=.15, ball_bend=.08, clavicle_ry=.05, clavicle_rz=.05).items()}, **{f'spine_{a}{k}': .03 for a in ('twist', 'lean', 'bend') for k in '01'}, 'neck_twist': .05, 'head_twist': .05, 'head_lean': .15, 'neck_lean': .08}.items()]; reg[:6] = 0; hand = [free.index(i) for i in R.fingers(1) if i in free]; reg[hand] = 0; t0 = time.time()
    for it in range(steps):
        for o in opt.param_groups: o['lr'] = .04 * min(1, (it + 5) / 40) * (1 if it < steps * .6 else (1 - (it - steps * .6) / (steps * .42)))
        xx = x.detach() + y * unit_; full = base.clone(); full[:, free] = xx; s = R.state(full); P = s[..., :3] / 100; turned = lambda j, v: qrot(qmul(s[:, J[j], 3:7], qinv(rest[J[j], 3:7]).expand(2 * T, 4)), v)
        d = unit(P[:, Lb] - P[:, La]); l = {'limb': ((1 - (d * Ld).sum(-1)) * Lw).sum(-1).mean() * 3}
        l['ends'] = ((P[:, Ei] - Et) ** 2).sum(-1).mul(Ew * (1 + 1.5 * duo)).sum(-1).mean() * 6; l['hips'] = ((P[:, [J['l_upleg'], J['r_upleg']]].mean(1) - hipT) ** 2).sum(-1).mean() * 30
        l['chest'] = (1 - (unit(P[:, J['l_uparm']] - P[:, J['r_uparm']]) * chest).sum(-1)).mean() * 3 + (1 - (unit(P[:, J['l_upleg']] - P[:, J['r_upleg']]) * left).sum(-1)).mean() * 3 + (1 - (unit(P[:, J['c_neck']] - P[:, [J['l_upleg'], J['r_upleg']]].mean(1)) * back).sum(-1)).mean() * 4
        head = P[:, J['c_head']]; to = unit(head[swap] - torch.tensor([0., .04, 0]) - head).detach(); l['gaze'] = ((1 - (turned('c_head', zf) * to).sum(-1)) * (1 - .85 * duo[:, 0])).mean() * .35
        l['limit'] = ((lo - xx[:, li]).clamp(min=0) ** 2 + (xx[:, li] - hi).clamp(min=0) ** 2).sum(-1).mean() * 30; l['calm'] = (xx ** 2 * reg).sum(-1).mean()
        ph = P.view(2, T, 127, 3); acc = (ph[:, 2:] - 2 * ph[:, 1:-1] + ph[:, :-2]) * FPS * FPS; l['jerk'] = (acc[:, :, 1:].norm(dim=-1).clamp(max=80) ** 2).mean() * 2.5e-5; xh = xx.view(2, T, -1)[..., 3:]; l['turns'] = ((xh[:, 2:] - 2 * xh[:, 1:-1] + xh[:, :-2]) ** 2).sum(-1).mean() * 1.2
        ball = P[:, Bi]; l['stand'] = (near * (ball[..., 1] - .021) ** 2).sum(-1).mean() * 60; bh = ball.view(2, T, 2, 3); l['slide'] = ((bh[:, 1:] - bh[:, :-1])[..., [0, 2]].norm(dim=-1) ** 2 * still.view(2, T, 2)[:, 1:]).sum(-1).mean() * 1500; l['floor'] = ((Fr - P[:, Fl, 1]).clamp(min=0) ** 2).sum(-1).mean() * 60
        if it > steps * .25:
            Q = P[:, Sa] * (1 - Sf) + P[:, Sb] * Sf; qo = Q[:, Oi] - Q[:, Oj]; l['self'] = ((Sr[Oi] + Sr[Oj] - .015 - (qo ** 2).sum(-1).add(1e-6).sqrt()).clamp(min=0) ** 2).sum(-1).mean() * 25; A, O = Q[:T], Q[T:]; close = ((A.mean(1) - O.mean(1)).norm(dim=-1) < 1.5).nonzero()[:, 0]; l['men'] = ((Rij - torch.cdist(A[close], O[close])).clamp(min=0) ** 2).sum((-1, -2)).sum() / T * 25
        L = sum(l.values()); opt.zero_grad(); L.backward(); opt.step()
        if log and (it % 100 == 0 or it == steps - 1): print(it, f'{time.time() - t0:.0f}s', ' '.join(f'{k} {float(v):.4f}' for k, v in l.items()), flush=True)
    with torch.no_grad():
        full = base.clone(); xx = x + y * unit_; a, b = lo.clone(), hi.clone(); xx[:, li] = torch.maximum(torch.minimum(xx[:, li], hi + .06), lo - .06); full[:, free] = xx; s = R.state(full); P = s[..., :3] / 100; d = unit(P[:, Lb] - P[:, La]); print('limbs off by', torch.rad2deg(torch.acos((d * Ld).sum(-1).clamp(-1, 1))).mean(0).numpy().round(1), 'degrees; ends off', ((P[:, Ei] - Et).norm(dim=-1).mean(0) * 100).numpy().round(1), 'cm')
    return full, s
def bake(R, men, full, ctl, out):
    """every picture: for each man his root (3), 22 points (66) as floats, then the skin as whole numbers of 0.06 mm from the root. In our world, metres"""
    from mhr import FACE_EXPRESSION_NAMES as FN
    T = len(ctl); st = R.state(full)[:, :, :3]; heads = st[:, R.J['c_head']].view(2, T, 3); rng = np.random.default_rng(4); turn = lambda v: torch.stack([v[..., 2], v[..., 1], -v[..., 0]], -1) / 100; put = lambda x, w, **d: [x.__setitem__((slice(None), i), x[:, i] + w * d[f[:-2] if f[:-2] in d else f]) for i, f in enumerate(FN) if f in d or f[:-2] in d]
    faces = []
    for k in (0, 1):
        c = torch.tensor(ctl[:, k]).float(); effort, hurt = c[:, 3].clamp(max=1), c[:, 4].clamp(max=1); tired = ((60 - c[:, 2]) / 60).clamp(0, 1); s = torch.arange(T) / FPS; blink = torch.zeros(T); t = 1.
        while t < T / FPS: blink = torch.maximum(blink, (1 - ((s - t).abs() / .09)).clamp(min=0)); t += rng.uniform(1.6, 4.6)
        x = torch.zeros(T, 72); put(x, .6 * (1 - torch.maximum(effort, hurt)), browLowerer=.8, lidTightener=.35); put(x, effort * (1 - hurt), browLowerer=1., lidTightener=.6, noseWrinkler=.6, lipPressor=.5, lipStretcher=.35); put(x, hurt, eyesClosed=.75, browLowerer=1., cheekRaiser=.8, noseWrinkler=.7, lipStretcher=.7, jawDrop=.22); put(x, (blink * (1 - hurt)), eyesClosed=1.); put(x, (.25 + .75 * tired) * (.55 + .45 * torch.sin(s * 5.5 + k)) * (1 - effort) * (1 - hurt), jawDrop=.11); faces.append(x.clamp(0, 1))
    J22 = [R.J[MAP[b]] if b in MAP else R.J[{'pelvis': 'root', 'spine_01': 'c_spine0', 'spine_02': 'c_spine2', 'spine_03': 'c_spine3', 'clavicle_l': 'l_clavicle', 'clavicle_r': 'r_clavicle'}[b]] for b in BONES]
    with torch.no_grad(), open(out, 'wb') as f:
        for a in range(0, T, 32):
            b = min(T, a + 32); parts = []
            for k in (0, 1): v, s = men[k].skin(full[k * T + a:k * T + b], faces[k][a:b], heads[1 - k, a:b]); root = turn(s[:, R.J['root'], :3]); parts.append((root.numpy(), turn(s[:, J22, :3]).numpy(), ((turn(v) - root[:, None]) / .00006).round().clamp(-32767, 32767).numpy().astype('<i2')))
            for i in range(b - a):
                for r, j, v in parts: f.write(r[i].astype('<f4').tobytes() + j[i].astype('<f4').tobytes() + v[i].tobytes() + b'\0' * (-v[i].nbytes % 4))
if __name__ == '__main__':
    assets, src, out = sys.argv[1:4]; FPS = float(sys.argv[4]) if len(sys.argv) > 4 else 24.; R = Rig(assets); raw = np.fromfile(src, 'f4').reshape(-1, 2, 72); men = [cast(R, 0), cast(R, 1)]; npz = pathlib.Path(out).with_suffix('.npz')
    if npz.exists(): full = torch.tensor(np.load(npz)['p'])      # solved before: only the skin again
    else: full, _ = solve(R, raw, torch.stack([m.scale for m in men]), 520); np.savez_compressed(npz, p=full.numpy())
    bake(R, men, full, raw[..., 66:], out); print(out, len(raw), 'pictures')
