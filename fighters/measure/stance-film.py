# python -I measure/stance-film.py POSE.task OUT.npz FILM START END STEP [x0,y0,x1,y1 as parts of the picture [left|right]]   How two people stand, from any film that shows them from the side
# python -I measure/stance-film.py show SHEET.jpg OUT.npz[@left|right[@from-to]]...   the numbers of stances.txt, and a sheet with the bones drawn on the pictures: LOOK AT IT before you believe the numbers
# POSE.task: storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_heavy/float16/latest/pose_landmarker_heavy.task (Apache 2.0). Needs mediapipe and opencv
# A moment counts only if two people are seen, as big as each other, on the same floor line, apart from each other: then the camera looks from the side and the picture can be measured with a ruler. Legs .80 m is the ruler, the straighter leg gives it. Good to about 5 cm; how far the feet are apart sideways cannot be seen from the side
# With left or right at the end one man alone counts, who looks that way: only for a cut-out you have looked at yourself
import sys,numpy as np,cv2
L=[(11,12),(11,23),(12,24),(23,24),(11,13),(13,15),(12,14),(14,16),(23,25),(25,27),(24,26),(26,28),(27,31),(28,32)]
def measure(p,d):      # p: 33 points in pixels, d: +1 if he looks to the right
    q=p*[d,-1]; m=lambda a,b:(q[a]+q[b])/2; H,N=m(23,24),m(11,12); leg=[np.linalg.norm(q[a]-q[b])+np.linalg.norm(q[b]-q[c]) for a,b,c in((23,25,27),(24,26,28))]; s=.8/max(leg); q=q*s; H,N=H*s,N*s
    f,b=(27,28) if q[27,0]>q[28,0] else (28,27); hf=f-12; hb=b-12; fl=min(q[27,1],q[28,1])
    # the ankle joint is .08 above the floor and the hip of a man standing straight .80 above the ankle; the hand is counted from the neck, .03 above the shoulders
    return [.80-(H[1]-(q[27,1]+q[28,1])/2), np.degrees(np.arctan2(N[0]-H[0],N[1]-H[1])), q[f,0]-H[0], H[0]-q[b,0], q[hf,0]-N[0], q[hf,1]-N[1]-.03, q[hb,0]-N[0], q[hb,1]-N[1]-.03]
if sys.argv[1]!='show':
    import mediapipe as mp; from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as V
    task,out,film,a,b,step=sys.argv[1:7]; a,b,step=float(a),float(b),float(step); box=[float(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else [0,0,1,1]; alone={'left':-1,'right':1}.get(sys.argv[8]) if len(sys.argv)>8 else None
    det=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=P.BaseOptions(model_asset_path=task),num_poses=1 if alone else 3,min_pose_detection_confidence=.4)); c=cv2.VideoCapture(film); R=[]; fps=c.get(5); c.set(cv2.CAP_PROP_POS_MSEC,a*1000); n=0; every=max(1,round(step*fps)); seen=0
    while a+n/fps<b:
        if not c.grab(): break
        n+=1
        if (n-1)%every: continue
        im=c.retrieve()[1]; h,w=im.shape[:2]; im=im[int(box[1]*h):int(box[3]*h),int(box[0]*w):int(box[2]*w)].copy(); h,w=im.shape[:2]; seen+=1
        r=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(im,cv2.COLOR_BGR2RGB))).pose_landmarks
        G=[(np.array([[q.x*w,q.y*h] for q in g]),np.array([q.visibility for q in g])) for g in r]; G=[(p,v) for p,v in G if v[[23,24,25,26,27,28]].min()>.35 and p[27:29].max(0)[1]<h and p[:,0].min()>-5 and p[:,0].max()<w+5]
        for i in range(len(G)):
            for j in range(len(G)):
                if i==j and not alone: continue
                p,q=G[i][0],G[j][0]; tall=lambda p:p[27:29,1].mean()-p[0,1]; A,B=tall(p),tall(q); gap=(q[23:25,0].mean()-p[23:25,0].mean())
                if not alone and (A<.2*h or B<.2*h or not .82<A/B<1.22 or abs(p[27:29,1].mean()-q[27:29,1].mean())>.13*A or not .35*A<abs(gap)<1.6*A): continue
                d=alone or np.sign(gap); R.append((a+(n-1)/fps,d,p,measure(p,d),im[max(0,int(p[:,1].min()-.15*A)):int(p[:,1].max()+.08*A),max(0,int(p[:,0].min()-.15*A)):int(p[:,0].max()+.15*A)],[max(0,int(p[:,0].min()-.15*A)),max(0,int(p[:,1].min()-.15*A))]))
    np.savez(out,t=[r[0] for r in R],d=[r[1] for r in R],p=np.array([r[2] for r in R]),m=np.array([r[3] for r in R]),im=np.array([r[4] for r in R]+[None],object),o=np.array([r[5] for r in R])); print(film.split('/')[-1],a,b,'looked at',seen,'men from the side',len(R))
else:
    def load(a):       # only those who look one way, only between two seconds: to leave out the one who holds the pads
        f,way,span=(a.split('@')+['',''])[:3]; z=np.load(f,allow_pickle=True); k=np.ones(len(z['t']),bool)
        if way: k&=z['d']==(1 if way=='right' else -1)
        if span: lo,hi=map(float,span.split('-')); k&=(z['t']>=lo)&(z['t']<=hi)
        k=np.where(k)[0]; return {**{q:z[q][k] for q in 'tdpmo' if q!='o'},'o':z['o'][k] if len(k) else [],'im':[z['im'][i] for i in k]}
    Z=[load(f) for f in sys.argv[3:]]; Z=[z for z in Z if len(z['t'])]; M=np.concatenate([z['m'] for z in Z]); I=[im for z in Z for im in z['im']]; O=np.concatenate([z['o'] for z in Z]); Q=np.concatenate([z['p'] for z in Z]); T=np.concatenate([z['t'] for z in Z])
    # standing ready: both feet well apart one behind the other, both hands in front and neither out in a blow, trunk not folded
    ok=(M[:,2]>0)&(M[:,3]>0)&(M[:,2]+M[:,3]>.25)&(M[:,2]+M[:,3]<1.1)&(M[:,4]<.45)&(M[:,6]<.42)&(M[:,4]>0)&(M[:,6]>-.05)&(M[:,5]>-.33)&(M[:,7]>-.33)&(M[:,0]>-.03)
    np.set_printoptions(precision=2,suppress=True,linewidth=160); K=np.where(ok)[0]; print('men seen',len(M),'standing ready',len(K)); print('lower lean front back | front hand x y | back hand x y'); print('middle',np.median(M[K],0)); print('a quarter below',np.percentile(M[K],25,0)); print('a quarter above',np.percentile(M[K],75,0)); C=[]
    for k in K[np.linspace(0,len(K)-1,min(36,len(K))).astype(int)]:
        im=I[k].copy(); p=Q[k]-O[k]
        for i,j in L: cv2.line(im,tuple(map(int,p[i])),tuple(map(int,p[j])),(0,255,0) if i%2 else (0,140,255),1 if im.shape[0]<400 else 3,cv2.LINE_AA)
        s=min(196/im.shape[1],250/im.shape[0]); im=cv2.resize(im,None,fx=s,fy=s); c=np.zeros((250,196,3),np.uint8); c[:im.shape[0],:im.shape[1]]=im; cv2.putText(c,'%.1f'%T[k],(3,244),0,.5,(0,255,255),1); C.append(c)
    while len(C)%9: C.append(np.zeros((250,196,3),np.uint8))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(C[i:i+9]) for i in range(0,len(C),9)]))
