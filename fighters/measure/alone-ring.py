"""The master kept in ONE style against each of the six: where is his skill weak? python fighters/measure/alone-ring.py [style,style]   PACE='{"learnt":{...}}' and CALM try other settings. About 500 bouts a pair, half a minute. FOE="muay thai" gives all 3,000 bouts to one opponent. His choosing (mma.py) can only be as good as the styles it chooses from"""
import os, sys, pathlib, json; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import mma, jax, jax.numpy as jnp, numpy as np; M, T = mma.M, mma.T; M.N = 3072
p = T.load(np.load(M.here / 'brain.npz')); M.value = lambda q, f: jnp.zeros((f.shape[0], M.n)); FOES = [os.environ['FOE']] if 'FOE' in os.environ else mma.SIX; WHO = [M.NAMES.index(x) for x in FOES]; M.WHO = jnp.array(WHO); go = jax.jit(mma.bouts)
print(' ' * 24, ' '.join(x.split()[-1][:9].rjust(10) for x in FOES))
for s in (sys.argv[1].split(',') if len(sys.argv) > 1 else mma.SIX):
    *_, y, foe = go(p, None, jax.random.PRNGKey(21), mma.may, 1., jnp.array(mma.I6[mma.SIX.index(s)])); y, foe = np.array(y), np.array(foe); w = [y[foe == i].mean() for i in WHO]; print(s.ljust(24), ' '.join(f'{x:10.0%}' for x in w), f'{np.mean(w):7.0%}', flush=True)
