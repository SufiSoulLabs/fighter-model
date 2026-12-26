"""A piece of film -> 3D bodies, drawn beside the film so that a person can judge: python film.py HMR FILM START SECONDS PICTURES OUT [HOW MANY PEOPLE, tallest first, 3]     (only draw again what is saved: python film.py HMR FILM draw OUT)
HMR holds: code/ (git clone github.com/Naturalpad-studio/InstantHMR), instanthmr-medium-commercial-fit2.onnx and mhr-body.onnx (huggingface.co/momolesang/InstantHMR; ONLY the medium-commercial file may go into a product, SAM License), det.onnx (onnx-community/rfdetr_medium-ONNX, onnx/model.onnx). Needs onnxruntime and opencv.
Slow: about 8 seconds for each person in each picture on 4 processors. Saved after each picture. Films: public domain or CC BY, adults, whole bodies in view from head to foot, nobody in front. What it cannot see it guesses, and does not say so."""
import sys, time, os, glob, cv2, numpy as np; T = time.time(); hmr, film = sys.argv[1:3]; sys.path.insert(0, hmr + '/code')
from instanthmr.skeleton import SKELETON_EDGES as E
E = E[:18] + [(17, 15), (20, 18), (69, 5), (69, 6)]; C = [(80, 200, 255), (255, 160, 60), (120, 255, 120)]
def say(*a): print(f'{time.time() - T:6.1f}s', *a, flush=True)
def draw(f, j2, j3, to):      # film | film with bones | the same bones from the camera and from the side, feet on one line
    h = f.shape[0]; g = f.copy(); side = np.full((h, h, 3), 245, np.uint8)
    for k, (a, b) in enumerate(zip(j2, j3)):
        z = (b - [0, b[:, 1].max(), 0]) * h * .5
        for p, q in E:
            cv2.line(g, tuple(map(int, a[p])), tuple(map(int, a[q])), C[k % 3], h // 180)
            for ax, ox in ((0, .25), (2, .75)): cv2.line(side, *(tuple(map(int, (z[i, ax] + h * ox, z[i, 1] + h * .95))) for i in (p, q)), tuple(int(v * .7) for v in C[k % 3]), h // 200)
    cv2.imwrite(to, cv2.resize(np.hstack([f, g, side]), None, fx=.4 * 1080 / h, fy=.4 * 1080 / h))
def pictures(t0, want):
    c = cv2.VideoCapture(film); c.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
    for n in range(max(want) + 1):
        ok, f = c.read()
        if not ok: return
        if n in want: yield n, f
if sys.argv[3] == 'draw':
    D = {int(os.path.basename(p)[:-4]): np.load(p) for p in glob.glob(sys.argv[4] + '/*.npz')}
    for n, f in pictures(float(next(iter(D.values()))['t0']), set(D)): draw(f, D[n]['j2'], D[n]['j3'], f'{sys.argv[4]}/{n:03d}.jpg')
    sys.exit()
import onnxruntime as ort; from instanthmr.inference import InstantHMR
MOST = int(sys.argv[7]) if len(sys.argv) > 7 else 3; t0, sec, N, out = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; os.makedirs(out, exist_ok=True); fps = cv2.VideoCapture(film).get(5)
D = ort.InferenceSession(hmr + '/det.onnx', providers=['CPUExecutionProvider']); H = InstantHMR(hmr + '/instanthmr-medium-commercial-fit2.onnx', hmr + '/mhr-body.onnx', device='cpu'); say('models loaded')
M, SD = np.array([.485, .456, .406], np.float32), np.array([.229, .224, .225], np.float32)
def people(im):      # the up to three tallest, at least .42 of the picture high
    b, l = D.run(['pred_boxes', 'logits'], {'pixel_values': ((cv2.resize(im, (576, 576)).astype(np.float32) / 255 - M) / SD).transpose(2, 0, 1)[None]}); p = 1 / (1 + np.exp(-l[0, :, 1])); k = p > .5; b, p = b[0][k], p[k]; h, w = im.shape[:2]
    b = np.stack([(b[:, 0] - b[:, 2] / 2) * w, (b[:, 1] - b[:, 3] / 2) * h, (b[:, 0] + b[:, 2] / 2) * w, (b[:, 1] + b[:, 3] / 2) * h], 1); a = b[:, 3] - b[:, 1]; k = a > .42 * h; o = np.argsort(-a[k])[:MOST]; return b[k][o], p[k][o]
for n, f in pictures(t0, set(np.linspace(0, sec * fps - 1, N).astype(int).tolist())):
    im = f[:, :, ::-1].copy(); b, p = people(im); R = H.predict(im, b, p) if len(b) else []; say('picture', n, 'bodies', len(R))
    np.savez(f'{out}/{n:03d}.npz', box=[q.bbox for q in R], j2=[q.joints_2d for q in R], j3=[q.joints_3d_local for q in R], cam=[q.cam_trans for q in R], fps=fps, t0=t0)
    if R: draw(f, [q.joints_2d for q in R], [q.joints_3d_local for q in R], f'{out}/{n:03d}.jpg')
