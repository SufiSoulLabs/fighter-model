"""The MMA master: python fighters/mma.py brain.npz [small]   -> mma.json (then pack.py puts it into model.json)
One fighter who holds six styles (SIX) and may change every 1.5 s. The brain that fights stays as it is; only a small picker is trained, on bouts: how good is each style right now, from what any fighter sees, never the other one's card (master.py, whose parts it uses).
An old master hid in one style. So he does not always take the best one: he takes the better ones more often (heat). The heat is chosen from the table printed here: used equally as many styles as possible while he stays ahead."""
import sys, json, jax, jax.numpy as jnp, numpy as np, optax, ring as R, train as T, master as M
SIX = ['boxing', 'kickboxing', 'muay thai', 'freestyle wrestling', 'judo', 'brazilian jiu-jitsu']; I6 = np.array([M.NAMES.index(x) for x in SIX]); may = jnp.zeros(M.n, bool).at[I6].set(True); SMALL = len(sys.argv) > 2
NOW = json.loads((M.here / 'mma.json').read_text()); Z, CALM = NOW['pace'], NOW['calm']; KEPT = ('every', 'heat', 'stay', 'taste', 'calm', 'pace')     # taste: a little more wish for the styles that kick, because he should look good (the owner: aesthetics first). The settings stay as they are; only net and each are learned
_f = [str(json.loads((M.here / 'moves.json').read_text()).get(n, {}).get('limb', '')).startswith('foot') for n in R.NAMES]; KINDS = lambda CALM: np.array([CALM.get('down' if R.GRAB[i] and R.DOWN_S[i] > 0 else 'hold' if R.GRAB[i] else 'legs' if R.HEIGHT[i] < .8 else 'body' if R.HEIGHT[i] < 1.35 else 'high' if _f[i] else 'head', 0) for i in range(R.K)])
KIND = np.stack([KINDS(CALM.get(n, CALM)) for n in M.NAMES])     # a style may have its own aim
_l = np.array(R.LEANS); _h = _l[:, R.HITS:R.ACTS]; _l[:, R.HITS:R.ACTS] = np.where((KIND != 0) & (_h > -20), np.maximum(_h + KIND, -19.9), _h); MINE = jnp.array(_l); TASTE = jnp.zeros(M.n).at[I6].set(jnp.array(NOW['taste'])); FREE_ = jnp.array([n in Z['free'] for n in M.NAMES])
WIT = ('cover', 'halt', 'go', 'sure', 'patient', 'timed', 'punish', 'setup', 'hold', 'in'); _s = json.loads((M.here / 'sense.json').read_text()); SENSE = jnp.array([[_s.get(n, {}).get(k, 0.) for k in WIT] for n in M.NAMES], jnp.float32); assert not SENSE[:, 2:5].any(), 'wiser() knows only cover, halt, timed, setup, hold and punish'
STOP = R.GRAB & ((R.HIPS > 0) | R.HIGH) & ~R.FLOOR; BIG, GRIP = STOP & (R.DOWN_S > 0), STOP & ~(R.DOWN_S > 0) & ~R.LOCK     # throws, and standing holds, that a sprawl or a duck can stop     # the good judgement of the specialists
OWN = dict(Z, hold=Z['grip'])     # pace.hold is something else: his rest between bursts
MY_WIT = jnp.maximum(jnp.where(FREE_[:, None], jnp.array([OWN[k] if k in ('cover', 'patient', 'timed', 'setup', 'hold') else 0. for k in WIT]), jnp.array([OWN.get(k, 0.) for k in WIT])), jnp.array([Z['learnt'].get(n, 0.) for n in M.NAMES])[:, None] * SENSE) * jnp.array([[0. if n in Z['plain'] and k in ('patient', 'sure', 'go') else 1. for k in WIT] for n in M.NAMES])     # and the master's: his own or the part of it he has learnt
C = json.loads((M.here / 'chain.json').read_text()); FLOWS = jnp.array([n in C['styles'] for n in M.NAMES]); _m = json.loads((M.here / 'moves.json').read_text()); _limb = [_m[n]['limb'] for n in R.NAMES]; HAND = jnp.array([l.startswith('hand') for l in _limb])
SIDES = jnp.array([{'straight': 0, 'cross': 1, 'hook': 2, 'upper': 1}.get(n, 1 if l.endswith('_l') else 0) for n, l in zip(R.NAMES, _limb)]); JAB, CROSS = R.NAMES.index('straight'), R.NAMES.index('cross')     # 0 the front hand, 1 the back one, 2 either
# Strangers: invented characters nobody has met, made like fighter.js card('a name'): no habits, no judgement, no combinations. Only opponents, numbered after the real styles
NEW = 400; _r = np.random.default_rng(12); _v = _r.random((NEW, 9)); _v = np.concatenate([np.clip(.5 + (_v[:, :6] - .5) * 1.15 + (_v[:, :6] - .5) ** 3, 0, 1), _v[:, 6:] * 2 - 1], 1); _f3 = np.zeros((NEW, R.K)); [_f3.__setitem__((i, _r.choice(R.K, 3, replace=False)), 1) for i in range(NEW)]
_new = jnp.array(np.concatenate([_v, _f3], 1), jnp.float32); _z = lambda a: jnp.concatenate([a, jnp.zeros((NEW, *a.shape[1:]), a.dtype)]); FOE = dict(card=jnp.concatenate([R.BOOK, _new]), lean=_z(R.LEANS), edge=jnp.concatenate([M.THEIRS * R.PAR, M.fair(_new)]), flows=_z(FLOWS), sense=_z(SENSE))
def chains(s, W, flows, combo, side):
    """the combinations of fighter.js (chain.json, `chained` and `again` in ways), for both: which blow he wishes for after a blow"""
    w = s['lean'][..., R.HITS:R.ACTS]; g = (s['x'][:, 1] - s['x'][:, 0])[:, None, None]; last = s['move'][..., None]; on = (flows & (combo > 0) & (s['since'] < .35))[..., None]; same = SIDES == side[..., None]; k = jnp.arange(R.K)
    v = jnp.where((last == JAB) & (k == CROSS), jnp.maximum(w, 0) + C['say'] + C['two'], w + jnp.where((last == JAB) & (k == JAB) | (SIDES == 2) | ~same, C['say'], -C['say'])); v = jnp.where(g > R.REACH + .25, -C['say'], v); v = jnp.where(R.GRAB | (w <= -20), -30., v)
    first = jnp.full(W[..., :R.HITS].shape, -30.).at[..., 0].set(-C['say']).at[..., 1].set(1. - C['say']); twice = flows[..., None] & (s['since'] < .6)[..., None] & HAND & HAND[s['move']][..., None] & (k != JAB) & same
    return jnp.where(on, jnp.concatenate([first, v], -1), W.at[..., R.HITS:].add(-C['again'] * twice))
def strike(s, a, flows, own, combo, side, step, burst, key):
    """one step of the ring with combinations: how many blows he has in mind, going in with the next one, a short rest between them"""
    m = a - R.HITS; hit = (s['phase'] == R.FREE) & (m >= 0) & flows; m = jnp.clip(m, 0); on = (combo > 0) & (s['since'] < .35); kind = SIDES[m]; u = jax.random.uniform(key, (5, *a.shape)); plan = jnp.where((u[0] >= C['one']) & ~R.GRAB[m], 1 + jnp.cumprod(u[1:4] < C['more'], 0).sum(0), 0)
    side = jnp.where(hit, jnp.where(kind == 2, jnp.where(on & (side == 0), 1, 0), kind), side); step = jnp.where(hit, C['step'] * on, step); combo = jnp.where(hit, jnp.where(on, combo - 1, plan), combo); mv = jnp.where(hit, m, s['move'])
    gap = (s['x'][:, 1] - s['x'][:, 0])[:, None]; d = jnp.where(flows & ((s['phase'] == R.WIND) | hit) & (gap > R.REACH[mv] + C['room']), jnp.minimum(step, C['pace'] * R.DT), 0); s = dict(s, x=s['x'] + jnp.array([1., -1.]) * d); n, i = R.step(s, a)
    more = i['land'] & (combo > 0) & flows & ~R.GRAB[n['move']]; n['timer'] = jnp.where(more & (n['phase'] == R.REST), jnp.minimum(n['timer'], C['link']), n['timer']); burst = jnp.where(i['land'][:, 0] & ~more[:, 0] & own, 0, burst); return n, i, jnp.where(R.flip(i['clean']), 0, combo), side, step - d, burst
def wiser(s, W, foe):
    """wise() of fighter.js for the specialist he meets"""
    c, h, t, p, u, o = (FOE['sense'][foe][:, WIT.index(k)] for k in ('cover', 'halt', 'timed', 'punish', 'setup', 'hold')); w = s['lean'][:, 1]; g = s['x'][:, 1] - s['x'][:, 0]; late = R.flip(s['late'][0])[:, 1]; kind = late[:, R.PHASES:]; opening = (late[:, R.REST] > .5) | (late[:, R.STUN] > .5); comes = (late[:, R.WIND] > .5) & (g <= kind[:, 0] + R.REACHES)
    low, high, grab, hips = (kind[:, k] > .5 for k in (4, 5, 6, 9)); fits = jnp.stack([~low & ~grab, high, low & ~grab, hips], -1) & comes[:, None]; near = g[:, None] <= R.REACH + .25 + jnp.minimum(w[:, R.ACTS + 3], 1.)[:, None]
    hits = W[:, 1, R.HITS:] + p[:, None] * (opening[:, None] & near & ~R.GRAB & (w[:, R.HITS:R.ACTS] > -20)) - t[:, None] * (R.GRAB & (R.DOWN_S > 0) & ~opening[:, None]) - (u[:, None] * BIG + o[:, None] * GRIP) * ~opening[:, None]
    return W.at[:, 1].set(jnp.concatenate([W[:, 1, :R.HITS].at[:, R.IN].add(-h * comes).at[:, R.GUARDS].add(c[:, None] * fits), hits], -1))
def rhythm(s, pick, burst, rest):
    """ways() for the master as fighter.js has it: he practises as he fights, with his patience (pace). Keep the two the same"""
    W = R.ways(s); L = s['lean'][:, 0]; w = L[:, :R.ACTS]; g = s['x'][:, 1] - s['x'][:, 0]; late = R.flip(s['late'][0])[:, 0]; kind = late[:, R.PHASES:]; opening = late[:, R.REST] > .5; comes = (late[:, R.WIND] > .5) & (g <= kind[:, 0] + R.REACHES)
    far = lambda l: jnp.where(R.FLOOR | (l[:, R.HITS:R.ACTS] <= -20), 0, R.REACH).max(-1); long, theirs = far(L), far(s['lean'][:, 1]); short = long < theirs - .1; own = ~FREE_[pick]; calm = own & (burst <= 0) & (rest > 0); hold = jnp.where(calm, jnp.where(opening | (late[:, R.STUN] > .5), Z['open'], Z['hold']), 0.)
    cover, halt, go_, sure, patient, timed, punish, setup, grip, in_ = MY_WIT[pick].T; Y = Z['prey']; prey = ~((s['lean'][:, 1][:, R.HITS:R.ACTS] > -20) & R.GRAB & (R.DOWN_S > 0)).any(-1)     # his style knows no throw at all
    blows = ((s['lean'][:, 1][:, R.HITS:R.ACTS] > -20) & ~R.GRAB).any(-1)     # may the other one strike at all
    dare = jnp.where(short, jnp.minimum(L[:, R.ACTS + 3], 0), L[:, R.ACTS + 3]) - sure; v = w[:, R.HITS:] + jnp.where(R.GRAB, (jnp.where(prey, jnp.maximum(L[:, R.ACTS + 1], Y['open']), L[:, R.ACTS + 1]) * opening)[:, None], 0) - jnp.where(R.GRAB & (calm & (comes | opening))[:, None], Z['shoot'], hold[:, None]) - jnp.where(R.HIPS > 0, timed[:, None], Z['quick']) * (R.GRAB & (R.DOWN_S > 0) & ~(opening | (late[:, R.STUN] > .5) | prey)[:, None]) - (setup[:, None] * BIG + (grip * blows)[:, None] * GRIP) * ~(opening | (late[:, R.STUN] > .5))[:, None]
    v = v + Z['reap'] * (R.GRAB & (R.DOWN_S > 0) & ~(R.HIPS > 0) & ~R.HIGH & ~R.FLOOR & (w[:, R.HITS:] > -20) & blows[:, None] & ~own[:, None])
    v = v + punish[:, None] * ((opening | (late[:, R.STUN] > .5))[:, None] & ~R.GRAB & (w[:, R.HITS:] > -20)); v = v + Y['kick'] * (prey[:, None] & jnp.array(_f) & ~R.FLOOR & (w[:, R.HITS:] > -20) & (R.REACH > theirs[:, None] + .1)); throw = R.GRAB & (R.DOWN_S > 0); v = v + (prey[:, None] & R.GRAB & (w[:, R.HITS:] > -20)) * jnp.where(R.FLOOR, Y['pin'], throw * (jnp.where(g[:, None] > R.REACH - Y['deep'], -Y['far'], Y['more']) - Y['wind'] * (late[:, R.WIND] > .5)[:, None]))
    hits = jnp.where(g[:, None] > R.REACH + .25 + dare[:, None], jnp.minimum(v, 0) - R.FAR * (L != 0).any(-1, keepdims=True) - patient[:, None] * ~R.GRAB, v)
    go = jnp.where(calm, -Z['keep'] * (g < theirs + Z['far']) - R.INSIDE * (short & (g > long + .25)), jnp.where(prey & ~own, jnp.where(comes, -Y['go'] / 2, Y['go'] * (g > .75)), jnp.where(comes, -halt, go_ * (g > long - in_)))); out = jnp.where(calm & (g < theirs + Z['near']), Z['keep'], 0.)
    low, high, grab, hips = (kind[:, k] > .5 for k in (4, 5, 6, 9)); fits = jnp.stack([~low & ~grab, high, low & ~grab, hips], -1) & comes[:, None]; W = W.at[:, 0, R.GUARDS].add(cover[:, None] * fits)     # he defends more willingly than a man of one style
    return W.at[:, 0].set(jnp.concatenate([W[:, 0, :R.HITS].at[:, R.IN].add(go).at[:, R.OUT].add(out), hits], -1))
def bouts(p, q, key, may, heat, one, learn=0.):
    """master.py's bouts, with his patience, his aim (calm) and his staying in a style. learn: in this part of the bouts he stays in a style for long, so that the end says something about the choice"""
    N = M.N; k1, k2, k3 = jax.random.split(key, 3); s = R.start(k1, N); foe = M.WHO[jax.random.randint(k2, (N,), 0, len(M.WHO))]; day = jnp.exp(M.O.DAY * jax.random.normal(jax.random.fold_in(key, 9), (N, 2)))
    stay = jnp.where(jax.random.uniform(jax.random.fold_in(key, 8), (N,)) < learn, .95, NOW['stay'])
    def leg(c, x):
        k, first = x; s, over, won, last, burst, rest, combo, side, step = c; a, b, d = jax.random.split(k, 3); f = R.look(s)[:, 0][:, M.SEES]; pick = jax.random.categorical(a, jnp.where(may, (M.value(q, f) + TASTE) / heat, -1e9)); pick = jnp.where(~first & (jax.random.uniform(d, (N,)) < stay), last, pick); pick = jnp.where(one >= 0, one, pick)
        s = dict(s, card=jnp.stack([M.B[pick], FOE['card'][foe]], 1), lean=jnp.stack([MINE[pick], FOE['lean'][foe]], 1), edge=jnp.stack([M.EDGE[pick] * R.PAR[pick], FOE['edge'][foe]], 1) * day); was = over; flows = jnp.stack([FLOWS[pick], FOE['flows'][foe]], 1); own = ~FREE_[pick]
        def f1(c, k):
            s, over, won, burst, rest, combo, side, step = c; k, u, z = jax.random.split(k, 3); u = jax.random.uniform(u, (2, N)); a = jax.random.categorical(k, T.logits(p, R.look(s), R.can(s), chains(s, wiser(s, rhythm(s, pick, burst, rest), foe), flows, combo, side))); new = (s['phase'][:, 0] == R.FREE) & (a[:, 0] >= R.HITS) & (burst <= 0); burst = jnp.where(new, Z['burst'] * (.6 + .8 * u[0]), burst); rest = jnp.where(new, burst * (Z['ratio'][0] + (Z['ratio'][1] - Z['ratio'][0]) * u[1]), rest)
            burst, rest = jnp.where(burst > 0, burst - R.DT, burst), jnp.where((burst <= 0) & (rest > 0), rest - R.DT, rest); m, i, combo, side, step, burst = strike(s, a, flows, own, combo, side, step, burst, z); return (m, over | i['done'], jnp.where(i['done'] & ~over, i['won'][:, 0], won), burst, rest, combo, side, step), None
        (s, over, won, burst, rest, combo, side, step), _ = jax.lax.scan(f1, (s, over, won, burst, rest, combo, side, step), jax.random.split(b, M.EVERY)); return (s, over, won, pick, burst, rest, combo, side, step), (f, pick, ~was)
    n = M.STEPS // M.EVERY; z = jnp.zeros(N); (s, over, won, *_), (f, pick, live) = jax.lax.scan(leg, (s, jnp.zeros(N, bool), z, jnp.zeros(N, int), z, z, *(jnp.zeros((N, 2), k) for k in (int, int, float))), (jax.random.split(k3, n), jnp.arange(n) == 0)); y = jnp.where(over, (won + 1) / 2, jnp.where(s['hp'][:, 0] > s['hp'][:, 1], 1., 0.)); return f, pick, live, y, foe
def main(name):
    real = np.flatnonzero(M.REAL); new = M.n + np.arange(NEW); M.WHO = jnp.array(np.concatenate([np.repeat(I6, 67), np.resize(real, 400), new])); play = jax.jit(bouts)     # a third of his opponents are of the six, a third any real style, a third strangers
    p = T.load(np.load(name)); a, b, key = jax.random.split(jax.random.PRNGKey(4), 3); q = (T.layers(a, [len(M.SEES), 64, 33], .1), T.layers(b, [R.CARD, 64, 33], .1)); opt = optax.adam(2e-3); data = []
    def loss(q, f, c, y, w): return (w * optax.sigmoid_binary_cross_entropy(jnp.take_along_axis(M.value(q, f), c[:, None], 1)[:, 0], y)).sum() / w.sum() + 1e-4 * sum((x[0] ** 2).sum() for l in q for x in l)
    @jax.jit
    def fit(q, D, key):
        def f(c, k): q, S = c; i = jax.random.randint(k, (2048,), 0, len(D[2])); u, S = opt.update(jax.grad(loss)(q, *[x[i] for x in D]), S, q); return (optax.apply_updates(q, u), S), None
        return jax.lax.scan(f, (q, opt.init(q)), jax.random.split(key, 300 if SMALL else 1500))[0][0]
    for r in range(3 if SMALL else 9):
        key, a, b = jax.random.split(key, 3); f, c, live, y, _ = play(p, q, a, may, 1e3 if r < 3 else .1, -1, .5); data.append((f.reshape(-1, f.shape[-1]), c.reshape(-1), jnp.tile(y, len(c)), live.reshape(-1) * 1.)); print(f'round {r}: wins {float(y.mean()):.1%}', flush=True); q = fit(q, [jnp.concatenate(x) for x in zip(*data)], b)
    M.WHO = jnp.array(I6); six = jax.jit(lambda *a: bouts(*a)); reps = 1 if SMALL else 3
    def judge(heat, one=-1):
        W, U = [], np.zeros((6, 6))
        for t in range(reps):
            _, c, live, y, foe = six(p, q, jax.random.PRNGKey(70 + t), may, heat, one); c, live, foe = map(np.array, (c, live, foe)); W.append([y[foe == i].mean() for i in I6])
            for j, i in enumerate(I6): U[j] += np.bincount(np.searchsorted(np.sort(I6), c[:, foe == i][live[:, foe == i]]), minlength=6)[np.argsort(np.argsort(I6))]
        U /= U.sum(1, keepdims=True); u = U.mean(0); return np.mean(W, 0), U, np.exp(-(u * np.log(u + 1e-9)).sum())
    print('heat, wins against the six, as many styles as used equally; one single style alone:'); print('  alone', {SIX[j]: round(float(judge(.1, int(i))[0].mean()), 2) for j, i in enumerate(I6)}, flush=True)
    M.WHO = M.n + jnp.arange(NEW); them = jax.jit(lambda *a: bouts(*a)); M.WHO = jnp.array(I6)
    for h in (.02, .05, .1, .2, 1e3): W, U, e = judge(h); M.WHO = M.n + jnp.arange(NEW); w = np.mean([float(them(p, q, jax.random.PRNGKey(90 + t), may, h, -1)[3].mean()) for t in range(reps)]); print(f'  {h:g}: strangers {w:.0%}, the six {W.mean():.0%} ({", ".join(f"{x} {w:.0%}" for x, w in zip(SIX, W))}) {e:.1f} styles', flush=True); h == .2 and print(np.round(100 * U).astype(int))
    g = np.array(T.run(q[1], M.B[I6])); L = lambda l: [[np.round(np.array(x), 5).tolist() for x in k] for k in l]
    (M.here / 'mma.json').write_text(json.dumps(dict(styles=SIX, **{k: NOW[k] for k in KEPT}, sees=np.array(M.SEES).tolist(), net=L(q[0]), each=np.round(g, 5).tolist()), separators=(',', ':')))
if __name__ == '__main__': main(sys.argv[1])
