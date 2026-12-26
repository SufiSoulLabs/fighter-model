# needs GrappleMap.txt in gm/ (tools/drawn-look.py fetches it); run from the folder that holds gm: how low, how bent, where feet and hands are
import sys; from pathlib import Path; H=Path(__file__).resolve().parent; sys.path[:0]=[str(H.parents[1]/'moves'),str(H)]; import drawn as D,numpy as np; from kyokushin import nums
L=D.read(open('gm/GrappleMap.txt').read()); J=D.JOINTS; np.set_printoptions(precision=2,suppress=True,linewidth=170)
j=lambda p,n:np.array([p[J.index(n)][0],p[J.index(n)][2],p[J.index(n)][1]])
print('drop lean front back side handF handB kneeF kneeB leg')
for i in (11,61,94,401,578):
    v=L[i][2][0]
    for a in (0,1):
        p=v[a]; o=v[1-a]; q={k+s:j(p,n+'_'+f) for k,n in dict(h='hip',k='knee',a='ankle',s='shoulder',e='elbow',w='wrist').items() for s,f in (('l','l'),('r','r'))}
        c=lambda b:(j(b,'hip_l')+j(b,'hip_r'))[:2]/2; F=c(o)-c(p); F=F/np.linalg.norm(F); print(i,L[i][0][:26],a,np.array(nums(q,F)))
