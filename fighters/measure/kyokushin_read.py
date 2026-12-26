"""all recordings of a person: joints kept as npz; two people sheet"""
import sys,glob,os,numpy as np,cv2,c3d,warnings; warnings.filterwarnings('ignore')
J=dict(hl='LFEP',hr='RFEP',kl='LFEO',kr='RFEO',al='LTIO',ar='RTIO',tl='LTOE',tr='RTOE',sl='LHUP',sr='RHUP',el='LHUO',er='RHUO',wl='LRAO',wr='RRAO',fl='LFIN',fr='RFIN',po='PELO',pa='PELA',hd='HEDO',c7='C7',cl='CLAV'); K=list(J)
ADULT=set('B0367 B0368 B0369 B0370 B0371 B0372 B0382 B0391 B0392 B0398 B0399 B0404 B0405'.split())
def load(f):
    'who -> frames x joints x 3, 62.5 a second'
    o=f[:-4]+'.npz'
    if os.path.exists(o): z=np.load(o); return {k:z[k] for k in z.files}
    r=c3d.Reader(open(f,'rb')); lab=[l.strip() for l in r.point_labels]; own=f.split('/')[-3]; pre=sorted({l.split(':')[0]+':' if ':' in l else '' for l in lab if l.split(':')[-1]=='LFEP'}); ix={p:[lab.index(p+J[k]) if p+J[k] in lab else -1 for k in K] for p in pre}
    A=np.array([p[:,:4].astype('f4') for i,(_,p,_) in enumerate(r.read_frames(copy=True)) if i%4==0]); out={}
    for p,x in ix.items():
        P=A[:,x]; X=P[:,:,:3]/1000; X[(P[:,:,3]<0)|(np.abs(P[:,:,:3]).sum(2)==0)|(np.array(x)<0)[None]]=np.nan
        h=A[:,[lab.index(p+m) for m in ('LFHD','RFHD','LBHD','RBHD')]]; X[:,K.index('hd')]=np.where((h[:,:,3:]<0).any(1),np.nan,h[:,:,:3].mean(1)/1000); out[p[:-1] or own]=X     # the head: the middle of its four markers. HEDO lies some 10 cm behind it
    np.savez_compressed(o,**out); return out
B=[('sl','el'),('el','wl'),('sr','er'),('er','wr'),('sl','sr'),('hl','hr'),('sl','hl'),('sr','hr'),('hl','kl'),('kl','al'),('al','tl'),('hr','kr'),('kr','ar'),('ar','tr'),('hd','cl')]
def draw(W,x,O,ax,X,Y,s,cols):
    i=lambda a:K.index(a)
    for a,b in B:
        p,q=x[i(a)],x[i(b)]
        if np.isnan(p).any() or np.isnan(q).any(): continue
        cv2.line(W,(int(X+(p[:2]-O)@ax*s),int(Y-p[2]*s)),(int(X+(q[:2]-O)@ax*s),int(Y-q[2]*s)),cols[1] if a[1]=='l' and b[1]=='l' else cols[0],2,cv2.LINE_AA)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as E
    F=sorted(glob.glob(sys.argv[1]+'/**/*.c3d',recursive=True))
    with E(3) as e: R=list(e.map(load,F))
    for f,x in zip(F,R): print(f[-28:-4],{k:(len(v),float(np.isnan(v).mean().round(3)),'' if k in ADULT else 'CHILD') for k,v in x.items()})
