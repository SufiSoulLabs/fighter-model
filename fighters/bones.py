"""Bones do not change their length and knees do not bend backwards: puts a clip of two-person recording or drawing right. mend(P) with P frames x joints x 3 (up is 1), gives the clip back and how far joints had to go.
Hips, shoulders, feet and hands stay where they were seen, because that is where the two bodies touch; knees and elbows move. Only when hand or foot is further away than the limb is long does it come nearer.
Lengths in cm, floor at 0. Toes: in the photo recordings they were never seen (the reader has no toes) and pointed anywhere. Where the knee would bend backwards they are turned to where a bent knee points."""
import numpy as np
norm = lambda a: np.linalg.norm(a, axis=-1, keepdims=True); unit = lambda a: a / np.maximum(norm(a), 1e-6); dot = lambda a, b: (a * b).sum(-1, keepdims=True)
def soft(a, n=5): k = np.hanning(n + 2)[1:-1]; k /= k.sum(); return np.apply_along_axis(lambda c: np.convolve(np.pad(c, n // 2, 'edge'), k, 'valid'), 0, a)
def mend(P, names):
    P = P.astype(float).copy(); was = P.copy(); I = {b: i for i, b in enumerate(names)}
    for up, mid, end in (('thigh', 'calf', 'foot'), ('upperarm', 'lowerarm', 'hand')):
        j = [[I[f'{b}_{s}'] for b in (up, mid, end)] for s in 'lr']; l1 = np.median([norm(P[:, a] - P[:, b]) for a, b, _ in j]); l2 = np.median([norm(P[:, b] - P[:, c]) for _, b, c in j])
        for a, b, c in j:
            A, C = P[:, a], P[:, c]; d = norm(C - A); D = np.clip(d, abs(l1 - l2) + .15 * l2, (l1 + l2) * .998); e = unit(C - A); N = A + e * D; side = P[:, b] - A; side = unit(soft(side - e * dot(side, e)))
            x = (D ** 2 + l1 ** 2 - l2 ** 2) / 2 / D; side = unit(side - e * dot(side, e)); P[:, b] = A + e * x + side * np.sqrt(np.maximum(l1 ** 2 - x ** 2, 0))
            if up == 'thigh': P[:, I['ball_' + names[a][-1]]] += N - C
            P[:, c] = N
    for s in 'lr':
        t, k, a, o = (P[:, I[f'{b}_{s}']] for b in ('thigh', 'calf', 'foot', 'ball')); d1, d2 = unit(k - t), unit(a - k); L = np.median(norm(o - a)); toe = unit(o - a); bent = d1 - d2 * dot(d1, d2); w = np.clip((norm(bent) - .15) / .25, 0, 1); bent = unit(bent); wrong = np.clip(.35 - dot(toe, bent), 0, 1.35) * w
        old = toe; toe = unit(soft(toe + bent * wrong * 1.3)); high = a[:, 1:2]; low = np.clip((22 - high) / 8, 0, 1)      # near the floor a foot lies on it: the toes no lower than 2 cm, turned about the ankle and not pushed
        flat = toe * [1, 0, 1]; flat = np.where(norm(flat) > .3, flat, flat + old * [1, 0, 1] + bent * [1, 0, 1]); down = np.clip((2.5 - high) / L, -.75, .3); lie = unit(flat) * np.sqrt(1 - down ** 2) + [0, 1, 0] * down; toe = unit(toe * (1 - low) + lie * low); P[:, I['ball_' + s]] = a + toe * L
    return P, norm(P - was)[..., 0]
