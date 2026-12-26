"""The muscle of the film's two men: python film/muscle.py MHR_ASSETS MAN0.json MAN1.json   ->  film/muscle.npz
MHR learned its bodies from scans of all sorts of people; none of its own dials makes a trained fighter. So the free MakeHuman body, set to muscular, is laid beside it: MHR takes its pose and build, and what is left between the two skins (muscle, not fat) is kept, smoothed, at most 2.5 cm, never on head, hands and feet."""
import sys, json, pathlib, numpy as np, torch
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix, diags
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from pose import Rig, unit, BONES, MAP
R = Rig(sys.argv[1]); F = R.m.faces.numpy(); N = R.rest_v = 18439; out = {}
A = coo_matrix((np.ones(6 * len(F)), (np.r_[F[:, 0], F[:, 1], F[:, 2], F[:, 1], F[:, 2], F[:, 0]], np.r_[F[:, 1], F[:, 2], F[:, 0], F[:, 0], F[:, 1], F[:, 2]])), (N, N)).tocsr(); A.data[:] = 1; A = diags(1 / np.asarray(A.sum(1))[:, 0]) @ A
def normals(v): n = np.zeros_like(v); f = np.cross(v[F[:, 1]] - v[F[:, 0]], v[F[:, 2]] - v[F[:, 0]]); [np.add.at(n, F[:, k], f) for k in range(3)]; return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)
lbs = R.m.character_torch.linear_blend_skinning; far = np.asarray(R.m.character_torch.mesh.rest_vertices); part = np.array([n for n, _ in sorted(R.J.items(), key=lambda x: x[1])])[lbs.skin_indices.numpy()[np.arange(N), lbs.skin_weights.numpy().argmax(1)]]
soft = ~np.array([any(k in p for k in ('head', 'neck', 'jaw', 'eye', 'tongue', 'teeth', 'wrist', 'pinky', 'ring', 'middle', 'index', 'thumb', 'foot', 'ball', 'subt', 'talo', 'transv')) for p in part])
for k in (0, 1):
    M = json.load(open(sys.argv[2 + k])); turn = lambda a: np.array(a).reshape(-1, 3)[:, [2, 1, 0]] / 10; V = turn(M['builds']['judo']['fist']); at = turn(M['builds']['judo']['at']); body = np.unique(np.array(M['faces'])); top = np.array(M['bone']).reshape(-1, M['per'])[:, 0]; use = body[~np.isin(top[body], [M['bones'].index(b) for b in ('hand_l', 'hand_r', 'Head', 'foot_l', 'foot_r', 'ball_l', 'ball_r')])]
    tri = np.array(M['faces']).reshape(-1, 3); tri = tri[np.isin(tri, use).all(1)]; w = np.random.default_rng(0).dirichlet((1, 1, 1), (6, len(tri))); target = (V[tri][None] * w[..., None]).sum(2).reshape(-1, 3); tree = cKDTree(target); joints = torch.tensor(at).float(); jm = torch.tensor([R.J[MAP[b]] for b in BONES if b in MAP]); jt = joints[[i for i, b in enumerate(M['bones']) if b in MAP]]
    names = R.names; free = [i for i in range(68) if 'flexible' not in names[i]] + [R.P[n] for n in ('scale_spine_length', 'scale_neck_length', 'scale_uparms', 'scale_lowarms', 'scale_hip_width', 'scale_uplegs', 'scale_lowlegs', 'scale_shoulder_width')]; x = torch.zeros(1, len(free), requires_grad=True); I = torch.zeros(1, 45); I[0, 0] = -1.2; I[0, 1] = -1.6; idn = I.clone().requires_grad_(True); opt = torch.optim.Adam([x, idn], lr=.03); sf = torch.tensor(np.flatnonzero(soft))
    for it in range(420):
        p = torch.zeros(1, 204); p[:, free] = x * torch.tensor([10. if i < 3 else 1. for i in free]); v, s = R.m(idn, p, None); L = ((s[0, jm, :3] - jt) ** 2).sum(-1).mean() * (.05 if it < 200 else .01) + (x[:, 3:] ** 2).mean() * .5 + ((idn / 2.2) ** 4).mean() * .3 + (idn[:, 20:] ** 2).mean()
        if it > 100: q = v[0, sf]; j = tree.query(q.detach().numpy())[1]; L = L + ((q - torch.tensor(target[j]).float()) ** 2).sum(-1).clamp(max=16).mean() * .3
        opt.zero_grad(); L.backward(); opt.step()
        if it % 60 == 59: print(k, it, float(L), flush=True)
    with torch.no_grad(): p[:, free] = x * torch.tensor([10. if i < 3 else 1. for i in free]); v, s = R.m(idn, p, None); v = v[0].numpy()
    n = normals(v); d = np.zeros(N)
    # along the skin's own direction only, seen from five places round each point, so a point under the arm does not jump to the ribs
    dist, j = tree.query(v, 8); off = ((target[j] - v[:, None]) * n[:, None]).sum(-1); side = np.linalg.norm((target[j] - v[:, None]) - off[..., None] * n[:, None], axis=-1); d = np.where(dist.min(1) < 4, (off * np.exp(-side ** 2 / 1.)).sum(1) / (np.exp(-side ** 2 / 1.).sum(1) + 1e-6), 0); m = soft.astype(float)
    for _ in range(12): m = np.minimum(A @ m, soft)
    d = np.clip(d, -1.2, 2.5) * m
    for _ in range(4): d = A @ d
    # back into the resting skin: the push is told in the frame of the bones that carry the point
    out[f'push{k}'] = d.astype('f2'); out[f'id{k}'] = idn.detach().numpy()[0]; out[f'p{k}'] = p.detach().numpy()[0]; out[f'v{k}'] = v; print(k, 'left between the skins', np.abs(d[soft]).mean().round(2), 'cm; dials', idn.detach().numpy()[0, :8].round(2), 'scales', x.detach().numpy()[0, -8:].round(2))
np.savez_compressed(pathlib.Path(__file__).parent / 'muscle.npz', **{a: b for a, b in out.items() if a[0] != 'v'})
z = [out['v0'], out['v0'] + normals(out['v0']) * out['push0'][:, None].astype(float), out['v1'] + normals(out['v1']) * out['push1'][:, None].astype(float)]
np.array(z).astype('f4').tofile('v3.bin')
