# How ONE man stands in a film, where the camera is near, or two men hold each other. Prints every moment seen, and a sheet to look at:
# you choose the moments in which he really stands ready, from the side, with the bones on his body. Then take the middle.
# python -I measure/stance-one.py POSE.task FILM START END STEP SHEET.jpg [x0,x1 = only this part of the width, 0 to 1] . The columns are those of stance-film.py
import cv2,re,sys,os,numpy as np,mediapipe as mp
from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as V
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'stance-film.py')).read(); exec("import numpy as np\n"+re.search(r"def measure.*?(?=\nif sys)",src,re.S).group(0)); np.set_printoptions(precision=2,suppress=True,linewidth=150)
LL=[(11,12),(11,23),(12,24),(23,24),(11,13),(13,15),(12,14),(14,16),(23,25),(25,27),(24,26),(26,28)]
task,f,a,b,step,out=*sys.argv[1:3],*map(float,sys.argv[3:6]),sys.argv[6]; cut=[float(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else (0,1)
det=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=P.BaseOptions(model_asset_path=task),num_poses=3,min_pose_detection_confidence=.3))
c=cv2.VideoCapture(f); C=[]; t=a
while t<b:
    c.set(0,t*1000); ok,im=c.read()
    if not ok: break
    im=im[:,int(cut[0]*im.shape[1]):int(cut[1]*im.shape[1])]; h,w=im.shape[:2]
    if max(h,w)>1400: s=1400/max(h,w); im=cv2.resize(im,None,fx=s,fy=s); h,w=im.shape[:2]
    for g in det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(im,cv2.COLOR_BGR2RGB))).pose_landmarks:
        p=np.array([[k.x*w,k.y*h] for k in g]); v=min(g[i].visibility for i in (23,24,25,26,27,28))
        n=np.ptp(p[:,1])
        if v<.5 or n<.25*h or p[:,1].max()>h: continue
        x0,y0=np.maximum(p.min(0)-.12*n,0).astype(int); x1,y1=(p.max(0)+.12*n).astype(int); d=1 if p[0,0]>p[[7,8],0].mean() else -1; q=im.copy()
        for x,y in LL: cv2.line(q,tuple(map(int,p[x])),tuple(map(int,p[y])),(0,255,0) if x%2 else (0,140,255),3)
        q=q[y0:y1,x0:x1]; s=min(218/q.shape[1],235/q.shape[0]); q=cv2.resize(q,None,fx=s,fy=s); z=np.zeros((255,220,3),np.uint8); z[:q.shape[0],:q.shape[1]]=q; i=len(C); cv2.putText(z,f'{i} {">" if d>0 else "<"} {t:.1f}',(3,250),0,.55,(0,255,255),2); C.append(z); print(i,round(t,1),d,np.array(measure(p,d)))
    t+=step
while len(C)%8: C.append(np.zeros((255,220,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(C[i:i+8]) for i in range(0,len(C),8)]))
