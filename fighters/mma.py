"""The MMA master: python fighters/mma.py brain.npz [small]   -> mma.json (then pack.py puts it into model.json)
One fighter who holds six styles (SIX) and may change every 1.5 s. The brain that fights stays as it is; only a small picker is trained, on bouts: how good is each style right now, from what any fighter sees, never the other one's card (master.py, whose parts it uses).
An old master hid in one style. So he does not always take the best one: he takes the better ones more often (heat). The heat is chosen from the table printed here: used equally as many styles as possible while he stays ahead."""
import sys, json, jax, jax.numpy as jnp, numpy as np, optax, ring as R, train as T, master as M
SIX = ['boxing', 'kickboxing', 'muay thai', 'freestyle wrestling', 'judo', 'brazilian jiu-jitsu']; I6 = np.array([M.NAMES.index(x) for x in SIX]); may = jnp.zeros(M.n, bool).at[I6].set(True); SMALL = len(sys.argv) > 2
def main(name):
    M.WHO = jnp.array(np.concatenate([np.repeat(I6, 32), np.flatnonzero(M.REAL)])); bouts = jax.jit(M.bouts.__wrapped__)     # half his opponents are of the six, half anybody
    p = T.load(np.load(name)); a, b, key = jax.random.split(jax.random.PRNGKey(4), 3); q = (T.layers(a, [len(M.SEES), 64, 33], .1), T.layers(b, [R.CARD, 64, 33], .1)); opt = optax.adam(2e-3); data = []
    def loss(q, f, c, y, w): return (w * optax.sigmoid_binary_cross_entropy(jnp.take_along_axis(M.value(q, f), c[:, None], 1)[:, 0], y)).sum() / w.sum() + 1e-4 * sum((x[0] ** 2).sum() for l in q for x in l)
    @jax.jit
    def fit(q, D, key):
        def f(c, k): q, S = c; i = jax.random.randint(k, (2048,), 0, len(D[2])); u, S = opt.update(jax.grad(loss)(q, *[x[i] for x in D]), S, q); return (optax.apply_updates(q, u), S), None
        return jax.lax.scan(f, (q, opt.init(q)), jax.random.split(key, 300 if SMALL else 1500))[0][0]
    for r in range(3 if SMALL else 7):
        key, a, b = jax.random.split(key, 3); f, c, live, y, _ = bouts(p, q, a, may, 1e3 if r < 2 else .3, -1); data.append((f.reshape(-1, f.shape[-1]), c.reshape(-1), jnp.tile(y, len(c)), live.reshape(-1) * 1.)); print(f'round {r}: wins {float(y.mean()):.1%}', flush=True); q = fit(q, [jnp.concatenate(x) for x in zip(*data)], b)
    M.WHO = jnp.array(I6); six = jax.jit(lambda *a: M.bouts.__wrapped__(*a)); reps = 1 if SMALL else 3
    def judge(heat, one=-1):
        W, U = [], np.zeros((6, 6))
        for t in range(reps):
            _, c, live, y, foe = six(p, q, jax.random.PRNGKey(70 + t), may, heat, one); c, live, foe = map(np.array, (c, live, foe)); W.append([y[foe == i].mean() for i in I6])
            for j, i in enumerate(I6): U[j] += np.bincount(np.searchsorted(np.sort(I6), c[:, foe == i][live[:, foe == i]]), minlength=6)[np.argsort(np.argsort(I6))]
        U /= U.sum(1, keepdims=True); u = U.mean(0); return np.mean(W, 0), U, np.exp(-(u * np.log(u + 1e-9)).sum())
    print('heat, wins against the six, as many styles as used equally; one single style alone:'); print('  alone', {SIX[j]: round(float(judge(.1, int(i))[0].mean()), 2) for j, i in enumerate(I6)}, flush=True)
    for h in (.02, .1, .2, .4, .8, 1e3): W, U, e = judge(h); print(f'  {h:g}: {W.mean():.0%} ({", ".join(f"{x} {w:.0%}" for x, w in zip(SIX, W))}) {e:.1f} styles', flush=True); h == .2 and print(np.round(100 * U).astype(int))
    g = np.array(T.run(q[1], M.B[I6])); L = lambda l: [[np.round(np.array(x), 5).tolist() for x in k] for k in l]
    (M.here / 'mma.json').write_text(json.dumps(dict(styles=SIX, every=1.5, heat=.05, stay=.2, calm=dict(down=-3, body=4, high=4, head=-2, legs=2.5), pace=json.loads((M.here / 'mma.json').read_text()).get('pace'), sees=np.array(M.SEES).tolist(), net=L(q[0]), each=np.round(g, 5).tolist()), separators=(',', ':')))
if __name__ == '__main__': main(sys.argv[1])
