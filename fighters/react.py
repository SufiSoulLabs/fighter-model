"""Blown off his feet: Hit_Knockback_RM of the Universal Animation Library 2 (Quaternius, CC0; an animator's free library, the maker does not say which clips are recorded): python3 react.py VESPER/library/motion [LOOK.png] -> react.json, which poses.py packs into poses.json as "flung"
Joint places like all the others (forward, up, sideways, cm), 24 pictures a second; forward is against the way he flies. He lands 3 m away in the library, 1.2 m here (OUR OWN: a fist does not throw a man 3 m). Looked at and not used: Hit_Head and Hit_Chest of library 1, from the side they are nearly nothing (5 and 20 cm)."""
import sys, json, pathlib, tempfile, numpy as np
src = pathlib.Path(sys.argv[1]); code = (pathlib.Path(__file__).parent.parent / 'library/motion/recordings.py').read_text().split('PARC_TAKES=')[0]
ns = {}; exec(code.replace("A=j['animations'][0]", "A=next(a for a in j['animations'] if a['name']==CLIP)"), ns); B = ns['B']; I = {b: i for i, b in enumerate(B)}; out = {}
for key, f, clip in (('flung', 'universal-2.glb', 'Hit_Knockback_RM'),):
    ns['CLIP'] = clip
    with tempfile.TemporaryDirectory() as t: ns['load'](str(src / f), t + '/a.npz'); P = np.load(t + '/a.npz')['m'][..., :3, 3]
    fwd = P[0, 0] - P[-1, 0]; fwd[1] = 0; fwd /= np.linalg.norm(fwd); side = np.cross([0, 1, 0], fwd)
    Q = P - P[:1, :1] * [1, 0, 1]; Q = np.stack([Q @ fwd, Q[..., 1], Q @ side], -1) * 100; Q[..., 0] -= .6 * Q[:, :1, 0]; Q = Q[np.arange(0, len(Q), 2.5).astype(int)]; out[key] = np.round(Q, 1).reshape(len(Q), -1).tolist(); h = Q[:, I['Head']] - Q[:, 0]
    print(key, len(Q), 'pictures; head against hip, forward cm:', h[:, 0].round().astype(int).tolist(), 'hip:', Q[:, 0, 0].round().astype(int).tolist(), Q[:, 0, 1].round().astype(int).tolist())
(pathlib.Path(__file__).parent / 'react.json').write_text(json.dumps(out, separators=(',', ':')))
if len(sys.argv) > 2:
    from PIL import Image, ImageDraw
    C = [('pelvis', 'spine_03'), ('spine_03', 'neck_01'), ('neck_01', 'Head'), ('upperarm_l', 'upperarm_r'), ('thigh_l', 'thigh_r')] + [(a + s, b + s) for s in ('_l', '_r') for a, b in (('upperarm', 'lowerarm'), ('lowerarm', 'hand'), ('thigh', 'calf'), ('calf', 'foot'), ('foot', 'ball'))]; im = Image.new('RGB', (1300, 480), 'white'); d = ImageDraw.Draw(im)
    for r, (k, c) in enumerate(out.items()):
        for n, i in enumerate(np.linspace(0, len(c) - 1, 10).astype(int)):
            X = np.array(c[i]).reshape(-1, 3); q = lambda b: (n * 130 + 105 + X[I[b], 0] * .7, r * 160 + 145 - X[I[b], 1] * .75)
            for a, b in C: d.line([q(a), q(b)], fill='red' if b.endswith('_r') else 'black', width=3)
            x, y = q('Head'); d.ellipse([x - 7, y - 14, x + 7, y], outline='black', width=2); d.text((n * 130 + 4, r * 160 + 4), f'{k} {i}', fill='black')
    im.save(sys.argv[2])
