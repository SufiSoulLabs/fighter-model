"""Look at pieces of GrappleMap by number, four pictures each: python fighters/measure/ground-look.py FOLDER OUT.png 1476 1449 ...   Names lie (a "running escape" that never stands up): look before you list one in ground.txt."""
import sys, pathlib, runpy, io, contextlib, numpy as np,cv2
ids=list(map(int,sys.argv[3:]));out=sys.argv[2];sys.argv=['g',sys.argv[1]]
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(str(pathlib.Path(__file__).with_name('ground.py')))
D=g['D'];L=g['L'];J=D.JOINTS;b=lambda a,c:(J.index(a),J.index(c))
B=[b('core','neck'),b('neck','head'),b('shoulder_l','shoulder_r'),b('hip_l','hip_r')]
for s in 'lr': B+=[b('toe_'+s,'heel_'+s),b('ankle_'+s,'knee_'+s),b('knee_'+s,'hip_'+s),b('hip_'+s,'core'),b('shoulder_'+s,'elbow_'+s),b('elbow_'+s,'wrist_'+s),b('shoulder_'+s,'neck')]
W,H=210,190;rows=[]
for i in ids:
    P=D.smooth(L[i][2]);n=len(P);a=P[0].reshape(-1,3);c=a.mean(0);q=(a-c)[:,[0,2]];_,_,v=np.linalg.svd(q);v=v[0];im=np.full((H,W*4,3),255,np.uint8)
    for k,t in enumerate((0,n//3,2*n//3,n-1)):
        r=g['rules'](L[i][2][[0,-1][k==3]],g['G'][g['where'](L[i][2][[0,-1][k==3]])]) if k in(0,3) else None
        for w,col in ((0,(40,60,220)),(1,(200,110,20))):
            p=P[t,w]-[c[0],0,c[2]];u=p[:,0]*v[0]+p[:,2]*v[1];d=-p[:,0]*v[1]+p[:,2]*v[0];xy=np.stack([W*k+W/2+u*92,H-16-p[:,1]*92-d*22],1).astype(int)
            for x,y in B: cv2.line(im,tuple(map(int,xy[x])),tuple(map(int,xy[y])),col,3,cv2.LINE_AA)
            cv2.circle(im,tuple(map(int,xy[J.index('head')])),8,col,-1,cv2.LINE_AA)
    cv2.putText(im,f'{i} {L[i][0][:30]}',(4,12),0,.42,(0,0,0),1,cv2.LINE_AA);rows.append(im)
if len(rows)%2: rows.append(rows[-1]*0+255)
cv2.imwrite(out,np.vstack([np.hstack([rows[i],rows[i+1]]) for i in range(0,len(rows),2)]))
