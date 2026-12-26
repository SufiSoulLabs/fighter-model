"""GrappleMap, looked through and drawn, so that a person can choose a piece. Needs numpy and Pillow.
  python fighters/tools/drawn-look.py find 'uchi.?mata|harai'     every moving piece whose name, tag or source says so: number, pictures, name, source, how high the two heads start and end (above .95 = standing)
  python fighters/tools/drawn-look.py standing                    every moving piece that begins with both on their feet, names or not: how we found the wrist lock and the suplex that a search by name had missed
  python fighters/tools/drawn-look.py strip OUT.png 1142 1144+1143   twelve pictures of each, pieces joined by +   red and blue are the two people"""
import re, sys, pathlib, tempfile, urllib.request, numpy as np; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'moves')); import drawn as D
f = pathlib.Path(tempfile.gettempdir()) / 'GrappleMap-032c8f9.txt'
if not f.exists(): f.write_bytes(urllib.request.urlopen(D.HOME, timeout=120).read())
G = D.read(f.read_text(encoding='utf8')); hd = D.JOINTS.index('head'); what, *a = sys.argv[1:] or ['help']
def line(i): n, h, v = G[i]; print(i, len(v), '|', n[:48], '|', ' / '.join(x.replace('ref: ', '')[:75] for x in h if x.startswith('ref')), '| heads', np.round(v[0][:, hd, 1], 1), '->', np.round(v[-1][:, hd, 1], 1))
if what == 'find':
    for i, (n, h, v) in enumerate(G):
        if len(v) > 1 and re.search(a[0], n + ' ' + ' '.join(h), re.I): line(i)
elif what == 'standing':
    for i, (n, h, v) in enumerate(G):
        if len(v) > 1 and v[0][:, hd, 1].min() > .95: line(i)
elif what == 'strip':
    from PIL import Image, ImageDraw
    L = [(0,2),(2,4),(1,3),(3,5),(4,6),(5,7),(6,8),(7,9),(8,9),(8,10),(9,11),(20,21),(21,22),(10,21),(11,21),(10,12),(11,13),(12,14),(13,15),(8,20),(9,20)]; W = 150; out, *C = a; im = Image.new('RGB', (W * 12, len(C) * W), 'white'); d = ImageDraw.Draw(im)
    for r, c in enumerate(C):
        X = D.join(G, [int(i) for i in c.split('+')]); q = X[..., (0, 2)].reshape(-1, 2); m = q.mean(0); v = np.linalg.svd(q - m, full_matrices=False)[2][0]
        for k, t in enumerate(np.linspace(0, len(X) - 1, 12).round().astype(int)):
            for p, col in ((0, (200, 30, 30)), (1, (30, 60, 200))):
                x = k * W + W / 2 + (X[t, p][:, (0, 2)] - m) @ v * 62; y = (r + 1) * W - 10 - X[t, p][:, 1] * 62
                for s, e in L: d.line([(x[s], y[s]), (x[e], y[e])], fill=col, width=2)
                d.ellipse([x[22] - 6, y[22] - 6, x[22] + 6, y[22] + 6], fill=col)
        d.text((3, r * W + 2), c, fill='black')
    im.save(out)
else: print(__doc__)
