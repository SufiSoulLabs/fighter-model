# both people of each recording, 30 a second, for the book: ky.npz  name -> [two people, frames, 22, 3]; and how the frames were chosen
from kyokushin_bones import *
out={}
for key,name,limbs,which,a,z in (('punch','B0372-S01-E04-T01',('wl','wr'),1,-.75,.75),('low','B0372-S03-E04-T01',('al','ar'),1,-.7,.7),('high','B0372-S04-E04-T01',('al','ar'),1,-.7,.75),('front','B0372-S02-E04-T01',('al','ar'),0,-.7,.7),('spin','B0372-S05-E04-T01',('al','ar'),0,-.9,.9)):
    A,D=scene(name,'B0371'); H,_=hits(A,limbs); t=H[which]; F=aim(A,D,t); PA=bones(A,F,False); PD=bones(D,F,False); go=lambda X:(X[:,i('hl'),:2]+X[:,i('hr'),:2])/2; o=go(A)[t]; M=np.array([-F[1],F[0]])
    for P,X in ((PA,A),(PD,D)): d=(go(X)-o)*102; P[...,0]+=(d@F)[:,None]; P[...,2]+=(d@M)[:,None]
    T=t+np.arange(a,z,1/30)*62.5; T=T[(T>=0)&(T<len(A)-1)]; out[key]=np.stack([at(PA,T),at(PD,T)]).astype('f4')
np.savez_compressed(sys.argv[1],**out); print({k:v.shape for k,v in out.items()})
