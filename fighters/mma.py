"""The MMA master: python fighters/mma.py brain.npz [small]   -> mma.json (then pack.py puts it into model.json)
One fighter who holds six styles (SIX) and may change every 1.5 s. The brain that fights stays as it is; only a small picker is trained, on bouts: how good is each style right now, from what any fighter sees, never the other one's card (master.py, whose parts it uses).
An old master hid in one style. So he does not always take the best one: he takes the better ones more often (heat). The heat is chosen from the table printed here: used equally as many styles as possible while he stays ahead."""
import sys, json, jax, jax.numpy as jnp, numpy as np, optax, ring as R, train as T, master as M
SIX = ['boxing', 'kickboxing', 'muay thai', 'freestyle wrestling', 'judo', 'brazilian jiu-jitsu']; I6 = np.array([M.NAMES.index(x) for x in SIX]); may = jnp.zeros(M.n, bool).at[I6].set(True); SMALL = len(sys.argv) > 2
NOW = json.loads((M.here / 'mma.json').read_text()); Z, CALM = NOW['pace'], NOW['calm']; KEPT = ('every', 'heat', 'stay', 'taste', 'calm', 'pace')     # taste: a little more wish for the styles that kick, because he should look good (the owner: aesthetics first). The settings stay as they are; only net and each are learned
_f = [str(json.loads((M.here / 'moves.json').read_text()).get(n, {}).get('limb', '')).startswith('foot') for n in R.NAMES]; KIND = np.array([CALM.get('down' if R.GRAB[i] and R.DOWN_S[i] > 0 else 'hold' if R.GRAB[i] else 'legs' if R.HEIGHT[i] < .8 else 'body' if R.HEIGHT[i] < 1.35 else 'high' if _f[i] else 'head', 0) for i in range(R.K)])
_l = np.array(R.LEANS); _h = _l[:, R.HITS:R.ACTS]; _l[:, R.HITS:R.ACTS] = np.where((KIND != 0) & (_h > -20), np.maximum(_h + KIND, -19.9), _h); MINE = jnp.array(_l); TASTE = jnp.zeros(M.n).at[I6].set(jnp.array(NOW['taste'])); FREE_ = jnp.array([n in Z['free'] for n in M.NAMES])
def rhythm(s, pick, burst, rest):
    """ways() for the master as fighter.js has it: he practises as he fights, with his patience (pace). Keep the two the same"""
    W = R.ways(s); L = s['lean'][:, 0]; w = L[:, :R.ACTS]; g = s['x'][:, 1] - s['x'][:, 0]; late = R.flip(s['late'][0])[:, 0]; kind = late[:, R.PHASES:]; opening = late[:, R.REST] > .5; comes = (late[:, R.WIND] > .5) & (g <= kind[:, 0] + R.REACHES)
    far = lambda l: jnp.where(R.FLOOR | (l[:, R.HITS:R.ACTS] <= -20), 0, R.REACH).max(-1); long, theirs = far(L), far(s['lean'][:, 1]); short = long < theirs - .1; own = ~FREE_[pick]; calm = own & (burst <= 0) & (rest > 0); hold = jnp.where(calm, jnp.where(opening | (late[:, R.STUN] > .5), Z['open'], Z['hold']), 0.)
    dare = jnp.where(short, jnp.minimum(L[:, R.ACTS + 3], 0), L[:, R.ACTS + 3]) - Z['sure'] * own; v = w[:, R.HITS:] + jnp.where(R.GRAB, (L[:, R.ACTS + 1] * opening)[:, None], 0) - jnp.where(R.GRAB & (calm & (comes | opening))[:, None], Z['shoot'], hold[:, None])
    hits = jnp.where(g[:, None] > R.REACH + .25 + dare[:, None], jnp.minimum(v, 0) - R.FAR * (L != 0).any(-1, keepdims=True) - Z['patient'] * ~R.GRAB, v)
    go = jnp.where(calm, -Z['keep'] * (g < theirs + Z['far']) - R.INSIDE * (short & (g > long + .25)), jnp.where(own & comes, -Z['halt'], Z['go'] * (own & (g > long - Z['in'])))); out = jnp.where(calm & (g < theirs + Z['near']), Z['keep'], 0.)
    low, high, grab, hips = (kind[:, k] > .5 for k in (4, 5, 6, 9)); fits = jnp.stack([~low & ~grab, high, low & ~grab, hips], -1) & comes[:, None]; W = W.at[:, 0, R.GUARDS].add(Z['cover'] * fits)     # he defends more willingly than a man of one style
    return W.at[:, 0].set(jnp.concatenate([W[:, 0, :R.HITS].at[:, R.IN].add(go).at[:, R.OUT].add(out), hits], -1))
def bouts(p, q, key, may, heat, one):
    """master.py's bouts, with his patience, his aim (calm) and his staying in a style"""
    N = M.N; k1, k2, k3 = jax.random.split(key, 3); s = R.start(k1, N); foe = M.WHO[jax.random.randint(k2, (N,), 0, len(M.WHO))]; day = jnp.exp(M.O.DAY * jax.random.normal(jax.random.fold_in(key, 9), (N, 2)))
    def leg(c, x):
        k, first = x; s, over, won, last, burst, rest = c; a, b, d = jax.random.split(k, 3); f = R.look(s)[:, 0][:, M.SEES]; pick = jax.random.categorical(a, jnp.where(may, (M.value(q, f) + TASTE) / heat, -1e9)); pick = jnp.where(~first & (jax.random.uniform(d, (N,)) < NOW['stay']), last, pick); pick = jnp.where(one >= 0, one, pick)
        s = dict(s, card=jnp.stack([M.B[pick], R.BOOK[foe]], 1), lean=jnp.stack([MINE[pick], R.LEANS[foe]], 1), edge=jnp.stack([M.EDGE[pick] * R.PAR[pick], M.THEIRS[foe] * R.PAR[foe]], 1) * day); was = over
        def f1(c, k):
            s, over, won, burst, rest = c; k, u = jax.random.split(k); u = jax.random.uniform(u, (2, N)); a = jax.random.categorical(k, T.logits(p, R.look(s), R.can(s), rhythm(s, pick, burst, rest))); new = (s['phase'][:, 0] == R.FREE) & (a[:, 0] >= R.HITS) & (burst <= 0); burst = jnp.where(new, Z['burst'] * (.6 + .8 * u[0]), burst); rest = jnp.where(new, burst * (Z['ratio'][0] + (Z['ratio'][1] - Z['ratio'][0]) * u[1]), rest)
            burst, rest = jnp.where(burst > 0, burst - R.DT, burst), jnp.where((burst <= 0) & (rest > 0), rest - R.DT, rest); m, i = R.step(s, a); return (m, over | i['done'], jnp.where(i['done'] & ~over, i['won'][:, 0], won), burst, rest), None
        (s, over, won, burst, rest), _ = jax.lax.scan(f1, (s, over, won, burst, rest), jax.random.split(b, M.EVERY)); return (s, over, won, pick, burst, rest), (f, pick, ~was)
    n = M.STEPS // M.EVERY; z = jnp.zeros(N); (s, over, won, *_), (f, pick, live) = jax.lax.scan(leg, (s, jnp.zeros(N, bool), z, jnp.zeros(N, int), z, z), (jax.random.split(k3, n), jnp.arange(n) == 0)); y = jnp.where(over, (won + 1) / 2, jnp.where(s['hp'][:, 0] > s['hp'][:, 1], 1., 0.)); return f, pick, live, y, foe
def main(name):
    M.WHO = jnp.array(np.concatenate([np.repeat(I6, 32), np.flatnonzero(M.REAL)])); play = jax.jit(bouts)     # half his opponents are of the six, half anybody
    p = T.load(np.load(name)); a, b, key = jax.random.split(jax.random.PRNGKey(4), 3); q = (T.layers(a, [len(M.SEES), 64, 33], .1), T.layers(b, [R.CARD, 64, 33], .1)); opt = optax.adam(2e-3); data = []
    def loss(q, f, c, y, w): return (w * optax.sigmoid_binary_cross_entropy(jnp.take_along_axis(M.value(q, f), c[:, None], 1)[:, 0], y)).sum() / w.sum() + 1e-4 * sum((x[0] ** 2).sum() for l in q for x in l)
    @jax.jit
    def fit(q, D, key):
        def f(c, k): q, S = c; i = jax.random.randint(k, (2048,), 0, len(D[2])); u, S = opt.update(jax.grad(loss)(q, *[x[i] for x in D]), S, q); return (optax.apply_updates(q, u), S), None
        return jax.lax.scan(f, (q, opt.init(q)), jax.random.split(key, 300 if SMALL else 1500))[0][0]
    for r in range(3 if SMALL else 7):
        key, a, b = jax.random.split(key, 3); f, c, live, y, _ = play(p, q, a, may, 1e3 if r < 2 else .3, -1); data.append((f.reshape(-1, f.shape[-1]), c.reshape(-1), jnp.tile(y, len(c)), live.reshape(-1) * 1.)); print(f'round {r}: wins {float(y.mean()):.1%}', flush=True); q = fit(q, [jnp.concatenate(x) for x in zip(*data)], b)
    M.WHO = jnp.array(I6); six = jax.jit(lambda *a: bouts(*a)); reps = 1 if SMALL else 3
    def judge(heat, one=-1):
        W, U = [], np.zeros((6, 6))
        for t in range(reps):
            _, c, live, y, foe = six(p, q, jax.random.PRNGKey(70 + t), may, heat, one); c, live, foe = map(np.array, (c, live, foe)); W.append([y[foe == i].mean() for i in I6])
            for j, i in enumerate(I6): U[j] += np.bincount(np.searchsorted(np.sort(I6), c[:, foe == i][live[:, foe == i]]), minlength=6)[np.argsort(np.argsort(I6))]
        U /= U.sum(1, keepdims=True); u = U.mean(0); return np.mean(W, 0), U, np.exp(-(u * np.log(u + 1e-9)).sum())
    print('heat, wins against the six, as many styles as used equally; one single style alone:'); print('  alone', {SIX[j]: round(float(judge(.1, int(i))[0].mean()), 2) for j, i in enumerate(I6)}, flush=True)
    for h in (.02, .05, .1, .2, .4, .8, 1e3): W, U, e = judge(h); print(f'  {h:g}: {W.mean():.0%} ({", ".join(f"{x} {w:.0%}" for x, w in zip(SIX, W))}) {e:.1f} styles', flush=True); h == .2 and print(np.round(100 * U).astype(int))
    g = np.array(T.run(q[1], M.B[I6])); L = lambda l: [[np.round(np.array(x), 5).tolist() for x in k] for k in l]
    (M.here / 'mma.json').write_text(json.dumps(dict(styles=SIX, **{k: NOW[k] for k in KEPT}, sees=np.array(M.SEES).tolist(), net=L(q[0]), each=np.round(g, 5).tolist()), separators=(',', ':')))
if __name__ == '__main__': main(sys.argv[1])
