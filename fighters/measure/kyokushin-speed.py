"""How fast adults of Kyokushin strike: from the first movement of the foot or hand to the furthest point"""
import collections; from kyokushin_bones import *
N={'1':('punch',('wl','wr')),'2':('front kick',('al','ar')),'3':('low round kick',('al','ar')),'4':('high round kick',('al','ar')),'5':('spinning back kick',('al','ar'))}; Q=collections.defaultdict(lambda:collections.defaultdict(list))
for f in glob.glob('kya/**/*.npz',recursive=True):
    b=f[-28:-4] if 0 else f.split('/')[-1]; who=b.split('-')[3]; s=b.split('-S0')[1][0]; e=b.split('-E0')[1][0]; R=load(f[:-4]+'.c3d')
    if who not in ADULT or any(k not in ADULT for k in R): continue
    if e=='4': who=[k for k in R if k!=who][0]
    A=R[who]; nm,l=N[s]; H,_=hits(A,l); L=np.nanmedian(sum(np.linalg.norm(A[:,i('h'+x)]-A[:,i('k'+x)],axis=1)+np.linalg.norm(A[:,i('k'+x)]-A[:,i('a'+x)],axis=1) for x in 'lr')/2)
    for t in H:
        V={k:np.linalg.norm(np.gradient(A[:,i(k)],axis=0),axis=1)*62.5 for k in l}; k=max(l,key=lambda k:V[k][t]); v=V[k]; a=t
        while a>0 and v[a]>.5: a-=1
        d=np.linalg.norm(A[:,i(k),:2]-A[:,i('po'),:2],axis=1); c=t+int(np.argmax(d[t:t+16])); r=c
        while r<len(v)-1 and not (v[r]<.5 and A[r,i(k),2]<A[a,i(k),2]+.08): r+=1
        Q[nm][who].append(((c-a)/62.5,(r-c)/62.5,v[t],d[c]/L*.8,(A[c,i(k),2]/L*.8)))
for nm in Q: m=[np.median(x,0) for x in Q[nm].values()]; print(f'{nm}: {len(m)} people, {sum(map(len,Q[nm].values()))} blows; start to furthest {np.median(m,0)[0]:.2f}s ({np.percentile([x[0] for x in m],10):.2f}-{np.percentile([x[0] for x in m],90):.2f}); back {np.median(m,0)[1]:.2f}s; top speed {np.median(m,0)[2]:.1f} m/s; reach {np.median(m,0)[3]:.2f}; height {np.median(m,0)[4]:.2f}')
