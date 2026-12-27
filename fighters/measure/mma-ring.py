# The MMA master in the ring of the training: python fighters/measure/mma-ring.py   Must win about as often as in the game (measure/mma.mjs), or the rhythm in mma.py and fighter.js have drifted apart
import sys, json, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[1])); BRAIN = str(pathlib.Path(__file__).parents[1] / 'brain.npz'); sys.argv = ['x']; import jax, jax.numpy as jnp, numpy as np, mma as A, master as M, train as T, ring as R
M.N=1536; d=A.NOW; p=T.load(np.load(BRAIN)); net=[tuple(jnp.array(x) for x in l) for l in d['net']]; each=np.array(d['each']); E=np.zeros((M.n,each.shape[1])); E[A.I6]=each
M.value=lambda q,f:(lambda h: h[:,:-1]@jnp.array(E)[:,:-1].T+jnp.array(E)[:,-1])(T.run(net,f)); M.WHO=jnp.array(A.I6)
_,c,live,y,foe=jax.jit(A.bouts)(p,None,jax.random.PRNGKey(1),A.may,d['heat'],-1); y,foe=np.array(y),np.array(foe)
for i,n in zip(A.I6,A.SIX): print(n, round(100*y[foe==i].mean()), (foe==i).sum())
