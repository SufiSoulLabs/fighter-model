from kyokushin_bones import *
C=[]
for f in glob.glob('kya/**/*-E0[34]-*.npz',recursive=True):
    R=load(f[:-4]+'.c3d')
    if any(k not in ADULT for k in R) or len(R)<2: continue
    for who in R:
        X=R[who]; O=R[[k for k in R if k!=who][0]]; F=O[:,i('po'),:2]-X[:,i('po'),:2]; F/=np.linalg.norm(F,axis=1,keepdims=True); ft=np.abs(((X[:,i('al'),:2]-X[:,i('ar'),:2])*F).sum(1)); hz=np.minimum(X[:,i('wl'),2],X[:,i('wr'),2])-(X[:,i('sl'),2]+X[:,i('sr'),2])/2; hx=np.minimum(((X[:,i('wl'),:2]-X[:,i('sl'),:2])*F).sum(1),((X[:,i('wr'),:2]-X[:,i('sr'),:2])*F).sum(1)); v=np.nanmax([np.linalg.norm(np.gradient(X[:,i(k)],axis=0),axis=1)*62.5 for k in ('al','ar','wl','wr')],0); L=94
        for a in range(0,len(X)-L,8):
            s=slice(a,a+L)
            if ft[s].min()>.28 and hz[s].min()>-.28 and hx[s].min()>.02: C.append((round(float(v[s].max()),2),who,f.split('/')[-1][:-4],round(a/62.5,2),round(float(ft[s].mean()),2)))
C.sort(); seen=set()
for c in C:
    if (c[1],c[2]) in seen: continue
    seen.add((c[1],c[2])); print(c)
    if len(seen)>13: break
print(len(C))
