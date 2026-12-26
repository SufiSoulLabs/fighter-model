# python measure/karate-stances.py FOLDER   (FOLDER/kds holds the unpacked KDS_kinematic_timeseries.zip, doi.org/10.6084/m9.figshare.32288943, CC0). Middle value of the quiet second before the punch
import sys,glob,numpy as np,collections
S=sys.argv[1]; R=collections.defaultdict(list)
go={3,4}
for f in sorted(glob.glob(S+'/kds/Kinematic Timeseries/*_T*_kinematics.csv')):
    i,b,t=f.split('/')[-1].split('_')[:3]
    h=open(f).readline().strip().split(','); a=np.genfromtxt(f,delimiter=',',skip_header=1); w=(a[:,1]>1)&(a[:,1]<2.6); C={n:k for k,n in enumerate(h)}
    g=lambda s:np.nanmedian(a[w][:,[C[s+'_x'],C[s+'_y'],C[s+'_z']]],0)
    p={s:g(s) for s in 'pelvis l_thigh l_shank l_foot r_thigh r_shank r_foot l_uarm r_uarm l_larm r_larm l_hand r_hand head'.split()}
    F,M=(0,1) if b=='KIB' else (1,0)
    L=np.mean([np.linalg.norm(p[s+'_thigh']-p[s+'_shank'])+np.linalg.norm(p[s+'_shank']-p[s+'_foot']) for s in 'lr']); s=.8/L
    toe=np.nanmedian(a[w][:,C['l_toes_x']+F]-a[w][:,C['l_foot_x']+F]); sg=1
    hip=(p['l_thigh']+p['r_thigh'])/2; sh=(p['l_uarm']+p['r_uarm'])/2
    fr,bk=('l','r') if p['l_foot'][F]>p['r_foot'][F] else ('r','l')
    an=min(p['l_foot'][2],p['r_foot'][2]); ang=lambda q:180-np.degrees(np.arccos(np.clip(np.dot(p[q+'_thigh']-p[q+'_shank'],p[q+'_foot']-p[q+'_shank'])/np.linalg.norm(p[q+'_thigh']-p[q+'_shank'])/np.linalg.norm(p[q+'_foot']-p[q+'_shank']),-1,1)))
    R[b,i].append([.84-(hip[2]-an)*s, np.degrees(np.arctan2(sh[F]-hip[F],sh[2]-hip[2])), (p[fr+'_foot'][F]-hip[F])*s,(hip[F]-p[bk+'_foot'][F])*s, abs(p['l_foot'][M]-p['r_foot'][M])*s, (p[fr+'_hand'][F]-sh[F])*s,(p[fr+'_hand'][2]-sh[2])*s-.05,(p[bk+'_hand'][F]-sh[F])*s,(p[bk+'_hand'][2]-sh[2])*s-.05, ang(fr),ang(bk)])
np.set_printoptions(precision=2,suppress=True,linewidth=160)
print('drop lean front back side handF(x y) handB(x y) kneeF kneeB')
Q={k:np.median(v,0) for k,v in R.items()}
for b in 'ZEN KOK KIB'.split():
    for k in Q:
        if k[0]==b: print(b,k[1],Q[k])
sho=['ID004','ID005','ID009','ID010','ID011','ID012','ID013']; goj=['ID003','ID006','ID007','ID008','ID014']
for n,b,w in (('shotokan front','ZEN',sho),('shotokan back','KOK',sho),('goju cat','KOK',goj),('goju front','ZEN',goj),('shiko','KIB',goj),('kiba','KIB',sho)): print(n,np.median([Q[b,i] for i in w],0))
