# Which of the master's six styles beats whom, if he stays in it all the time? python fighters/measure/mma-alone.py   In the ring of the training, 15 s. Look here before turning a knob: it shows in which style he loses
import sys, pathlib; H = pathlib.Path(__file__).parents[1]; sys.path.insert(0, str(H)); sys.argv = ['x']; import jax, jax.numpy as jnp, numpy as np, mma as A, master as M, train as T, ring as R
M.N=2048; p=T.load(np.load(H / 'brain.npz')); M.value=lambda q,f: jnp.zeros((f.shape[0],M.n)); M.WHO=jnp.array(A.I6); b=jax.jit(A.bouts)
print('one style alone (row) against', A.SIX)
for i,n in zip(A.I6,A.SIX):
    _,c,l,y,foe=b(p,None,jax.random.PRNGKey(3),A.may,1.,int(i)); y,foe=map(np.array,(y,foe)); print(n.ljust(22),[round(100*y[foe==j].mean()) for j in A.I6],flush=True)
