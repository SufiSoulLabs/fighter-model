"""The master kept in ONE style against each of the six: where is his skill weak? python fighters/measure/alone-ring.py [style,style]   PACE='{"learnt":{...}}' and CALM try other settings. About 500 bouts a pair, half a minute. His choosing (mma.py) can only be as good as the styles it chooses from"""
import sys, pathlib, json; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import mma, jax, jax.numpy as jnp, numpy as np; M, T = mma.M, mma.T; M.N = 3072
p = T.load(np.load(M.here / 'brain.npz')); M.value = lambda q, f: jnp.zeros((f.shape[0], M.n)); M.WHO = jnp.array(mma.I6); go = jax.jit(mma.bouts)
print(' ' * 24, ' '.join(x.split()[-1][:9].rjust(10) for x in mma.SIX))
for s in (sys.argv[1].split(',') if len(sys.argv) > 1 else mma.SIX):
    *_, y, foe = go(p, None, jax.random.PRNGKey(21), mma.may, 1., jnp.array(mma.I6[mma.SIX.index(s)])); y, foe = np.array(y), np.array(foe); w = [y[foe == i].mean() for i in mma.I6]; print(s.ljust(24), ' '.join(f'{x:10.0%}' for x in w), f'{np.mean(w):7.0%}', flush=True)
