"""How two adults of Kyokushin stand to each other, and how far each goes: ready, at the furthest point of the blow, 1 s later. Metres on legs of .80; hips to hips"""
import collections; from kyokushin_bones import *
N={'1':('punch',('wl','wr')),'2':('front kick',('al','ar')),'3':('low round kick',('al','ar')),'4':('high round kick',('al','ar')),'5':('spinning back kick',('al','ar'))}; Q=collections.defaultdict(lambda:collections.defaultdict(list)); seen=set()
leg=lambda A:np.nanmedian(sum(np.linalg.norm(A[:,i('h'+x)]-A[:,i('k'+x)],axis=1)+np.linalg.norm(A[:,i('k'+x)]-A[:,i('a'+x)],axis=1) for x in 'lr')/2); hip=lambda A:(A[:,i('hl'),:2]+A[:,i('hr'),:2])/2
for f in sorted(glob.glob('kya/**/*-E0[34]-*.npz',recursive=True)):
    b=f.split('/')[-1]; s=b.split('-S0')[1][0]; R=load(f[:-4]+'.c3d')
    if len(R)<2 or any(k not in ADULT for k in R): continue
    k=list(R); v=[max(np.nanpercentile(np.linalg.norm(np.gradient(R[w][:,i(l)],axis=0),axis=1)*62.5,99) for l in N[s][1]) for w in k]; a=k[int(np.argmax(v))]; d=k[1-int(np.argmax(v))]; A,D=R[a],R[d]
    h0=float(np.nansum(A[0])); 
    if h0 in seen: continue          # the same recording is filed under both people
    seen.add(h0); L=(leg(A)+leg(D))/1.6; H,_=hits(A,N[s][1])
    for t in H:
        l=max(N[s][1],key=lambda q:np.linalg.norm(np.gradient(A[:,i(q)],axis=0),axis=1)[t]); x=np.linalg.norm(A[:,i(l),:2]-A[:,i('po'),:2],axis=1); c=t+int(np.argmax(x[t:t+16])); r=max(0,c-50); e=min(len(A)-1,c+62); F=hip(D)[r]-hip(A)[r]; g=np.linalg.norm(F); F=F/g
        if c-50<0: continue
        Q[N[s][0]][a].append((g/L,np.linalg.norm(hip(D)[c]-hip(A)[c])/L,(hip(A)[c]-hip(A)[r])@F/L,(hip(D)[c]-hip(D)[r])@F/L,(hip(A)[e]-hip(A)[c])@F/L,np.linalg.norm(hip(D)[e]-hip(A)[e])/L))
print('blow | attackers, blows | gap ready | gap when it lands | attacker goes in | defender goes back | attacker after 1 s | gap after 1 s')
for n,q in Q.items(): m=np.median([np.median(x,0) for x in q.values()],0); print(n,'|',len(q),sum(map(len,q.values())),'|',' | '.join(f'{x:.2f}' for x in m))
