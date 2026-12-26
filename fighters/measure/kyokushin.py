# python measure/kyokushin.py FOLDER   (C3D files out of Karate.zip, doi.org/10.6084/m9.figshare.12315629, CC0; needs: pip install c3d). The last .2 s before the first fast blow; only people who had taken a stance count
import sys,glob,c3d,numpy as np,warnings; warnings.filterwarnings('ignore'); np.set_printoptions(precision=2,suppress=True,linewidth=170)
J=dict(hl='LFEP',hr='RFEP',kl='LFEO',kr='RFEO',al='LTIO',ar='RTIO',sl='LHUP',sr='RHUP',el='LHUO',er='RHUO',wl='LRAO',wr='RRAO',po='PELO',pa='PELA',hd='HEDO')
def load(f):
    r=c3d.Reader(open(f,'rb')); lab=[l.strip() for l in r.point_labels]; ix=[lab.index(J[k]) for k in J]; P=np.array([p[ix,:4] for _,p,_ in r.read_frames(copy=True)]); X=P[:,:,:3]/1000; X[(P[:,:,3]<0)|(np.abs(P[:,:,:3]).sum(2)==0)]=np.nan
    return {k:X[:,i] for i,k in enumerate(J)},r.header.frame_rate
def nums(p,F):   # p: joint->xyz, F: facing unit (xy)
    n=np.linalg.norm; L=np.mean([n(p['h'+s]-p['k'+s])+n(p['k'+s]-p['a'+s]) for s in 'lr']); s=.8/L; x=lambda v:v[:2]@F; M=np.array([-F[1],F[0]]); hip=(p['hl']+p['hr'])/2; sh=(p['sl']+p['sr'])/2; fr,bk=('l','r') if x(p['al'])>x(p['ar']) else ('r','l'); an=min(p['al'][2],p['ar'][2])
    kn=lambda q:180-np.degrees(np.arccos(np.clip((p['h'+q]-p['k'+q])@(p['a'+q]-p['k'+q])/n(p['h'+q]-p['k'+q])/n(p['a'+q]-p['k'+q]),-1,1)))
    return [.84-(hip[2]-an)*s,np.degrees(np.arctan2(x(sh-hip),sh[2]-hip[2])),x(p['a'+fr]-hip)*s,x(hip-p['a'+bk])*s,abs((p['al']-p['ar'])[:2]@M)*s,x(p['w'+fr]-sh)*s,(p['w'+fr]-sh)[2]*s-.05,x(p['w'+bk]-sh)*s,(p['w'+bk]-sh)[2]*s-.05,kn(fr),kn(bk),L]
if __name__=='__main__':
    out=[]; print('drop lean front back side handF(x y) handB(x y) kneeF kneeB leg')
    for f in sorted(glob.glob(sys.argv[1]+'/**/*.c3d',recursive=True)):
        try: p,fs=load(f)
        except ValueError: continue
        d=lambda k:np.linalg.norm(np.gradient(p[k],axis=0),axis=1)*fs
        v=np.nanmax([d('wl'),d('wr'),d('al'),d('ar')],0); hot=np.where(v>4)[0]
        if not len(hot): print('no blow',f); continue
        a=hot[0]; 
        while a>0 and not v[a]<.5: a-=1
        w=slice(max(0,a-50),a+1); m={k:np.nanmedian(q[w],0) for k,q in p.items()}
        S=slice(hot[0],hot[0]+75); k=max(['wl','wr'],key=lambda k:np.nanmax(d(k)[S])); F=m['pa'][:2]-m['po'][:2]; feet=m['al'][:2]-m['ar'][:2]; F=F/np.linalg.norm(F)
        i=hot[0]+np.nanargmax(np.linalg.norm(p[k][S][:,:2]-m['po'][:2],axis=1)); G=p[k][i][:2]-m['po'][:2]; G=G/np.linalg.norm(G); r=nums(m,G); out.append(r); print(f[-28:-4],len(v)/fs,round(a/fs,1),np.array(r))
    print('median',np.nanmedian(out,0)); print('q1    ',np.nanpercentile(out,25,0)); print('q3    ',np.nanpercentile(out,75,0))
