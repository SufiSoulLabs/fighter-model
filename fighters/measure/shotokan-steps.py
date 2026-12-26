# python measure/shotokan-steps.py RAW   (RAW holds the unpacked 135_*.npz, Carnegie Mellon subject 135, one person, Shotokan forms)
# A step: one foot leaves its place, the other stays, and it lands again. Lengths are shares of the leg (thigh + shin), so they fit any body.
import sys, glob, numpy as np
B = "pelvis spine_01 spine_02 spine_03 neck_01 Head clavicle_l upperarm_l lowerarm_l hand_l clavicle_r upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l ball_l thigh_r calf_r foot_r ball_r".split()
I = {b: i for i, b in enumerate(B)}; FPS = 60; np.set_printoptions(precision=2, suppress=True); ALL = []
for f in sorted(glob.glob(sys.argv[1] + '/135_*.npz')):
    m = np.load(f)['m'][..., :3, 3]; leg = np.median(np.linalg.norm(m[:, I['thigh_l']] - m[:, I['calf_l']], axis=1) + np.linalg.norm(m[:, I['calf_l']] - m[:, I['foot_l']], axis=1))
    up = int(np.argmax(np.abs(np.median(m[:, I['Head']] - m[:, I['foot_l']], 0)))); fl = [a for a in range(3) if a != up]
    k = np.ones(7) / 7; sm = lambda x: np.stack([np.convolve(np.pad(x[:, c], 3, 'edge'), k, 'valid') for c in range(x.shape[1])], 1)
    P = {s: sm(m[:, I['foot_' + s]]) / leg for s in 'lr'}; h = sm(m[:, I['pelvis']]) / leg
    v = {s: np.r_[0, np.linalg.norm(np.diff(P[s][:, fl], axis=0), axis=1)] * FPS for s in 'lr'}; low = min(np.percentile(P[s][:, up], 5) for s in 'lr'); n = 0
    for s, o in ('lr', 'rl'):
        go = v[s] > .5; e = np.flatnonzero(np.diff(np.r_[0, go, 0]))
        for a, b in zip(e[::2], e[1::2]):
            a = max(0, a - 1); b = min(b, len(go) - 1); d = np.linalg.norm(P[s][b, fl] - P[s][a, fl]); lift = P[s][a:b + 1, up].max() - low
            slip = np.linalg.norm(P[o][b, fl] - P[o][a, fl]); hip = np.linalg.norm(h[b, fl] - h[a, fl]); side = (m[a, I['thigh_l']] - m[a, I['thigh_r']])[fl]
            FW = np.array([-side[1], side[0]]); FW /= np.linalg.norm(FW) + 1e-9; toe = (m[a, I['ball_l']] - m[a, I['foot_l']] + m[a, I['ball_r']] - m[a, I['foot_r']])[fl]; FW = FW if FW @ toe > 0 else -FW; was = (P[s][a, fl] - P[o][a, fl]) @ FW; now = (P[s][b, fl] - P[o][b, fl]) @ FW
            if d > .35 and slip < .25 and 6 <= b - a <= 120: ALL.append([f[-20:-4], s, a, b, d, (b - a) / FPS, lift, slip, hip, h[a:b + 1, up].max() - h[a:b + 1, up].min(), was, now]); n += 1
    print(f.split('/')[-1], 'steps', n, 'leg', round(float(leg), 3), 'up axis', up)
A = np.array([r[4:] for r in ALL]); print('name side from to | length time lift slip hip rise before after'); [print(*r[:4], np.array(r[4:])) for r in ALL if len(sys.argv) > 2]
print('n', len(A), 'quarter, middle, three quarters'); [print(n, np.percentile(A[:, i], [25, 50, 75])) for i, n in enumerate('length time lift slip hip rise before after'.split())]
L = A[(A[:, 0] > 1.4) & (A[:, 2] < .4)]; print('long steps with the foot low:', len(L)); [print(n, np.percentile(L[:, i], [25, 50, 75])) for i, n in enumerate('length time lift slip hip rise before after'.split())]
print('back foot passes to the front:', int(((L[:, 6] < -.4) & (L[:, 7] > .4)).sum()), '| front foot passes to the back:', int(((L[:, 6] > .4) & (L[:, 7] < -.4)).sum()))
