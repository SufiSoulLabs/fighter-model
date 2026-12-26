# 1. python measure/kyokushin-fetch.py B0371,B0372,B0391,B0392,B0398,B0399,B0404,B0405 S01,S02,S03,S04,S05   (into kya/, needs remotezip)
# 2. python measure/kyokushin-moves.py   -> kumite.json, goes to fighters/own/. Only adults: ADULT in kyokushin_read.py. The attacker is a man of 22 (1st kyu), the defender a man of 25 (1st dan)
from kyokushin_bones import *
out={}; note={}
def strike(name,att,limbs,which,before,key,extra=0):
    A,D=scene(name,att); H,v=hits(A,limbs); t=H[which]; F=aim(A,D,t); k=max(limbs,key=lambda k:np.linalg.norm(np.gradient(A[:,i(k)],axis=0),axis=1)[t]); x=(A[:,i(k),:2]-A[:,i('po'),:2])@F; c=t+int(np.argmax(x[t:t+16]))+extra; left=k[1]=='l'
    P=bones(A,F,not left)                               # the leg or hand behind is always the left one here
    T=[c-before*62.5*(1-f/3) if f<=3 else c+62.5*((f-3)*.012 if f<=5 else .024+(f-5)/24) for f in range(21)]; out[key]=pack(at(P,T)); j=B22.index({'a':'foot','w':'hand'}[k[0]]+'_l'); p=P[c][j]; note[key]=(k,'hit at',round(c/62.5,2),'reach',round(p[0]),'height',round(p[1]),'gap of hips',round(float(np.linalg.norm(D[c,i('po'),:2]-A[c,i('po'),:2])),2))
def guard(name,att,who,a,secs):
    A,D=scene(name,att); X,O=(D,A) if who=='d' else (A,D); a=int(a*62.5); F=aim(X,O,a+25); left_front=(X[a,i('al'),:2]-X[a,i('ar'),:2])@F>0; P=bones(X,F,left_front); n=round(secs*24); o=[]
    for f in range(n+1):
        q=f/n; p=at(P,[a+secs*62.5*q])[0]; w=max(0,q-.6)/.4; w=w*w*(3-2*w); p=p*(1-w)+at(P,[a+secs*62.5*(q-1)])[0]*w; o.append(p)
    return pack(np.array(o)),left_front
def defend(name,att,which,before,key,limbs=('al','ar'),how='foot'):
    A,D=scene(name,att); H,_=hits(A,limbs); t=H[which]; F=aim(D,A,t); lf=(D[t-40,i('al'),:2]-D[t-40,i('ar'),:2])@F>0; P=bones(D,F,lf); s=slice(t-12,t+22)
    c=t-12+int({'foot':lambda:np.argmax(np.maximum(P[s,B22.index('calf_l'),1],P[s,B22.index('calf_r'),1])),'lean':lambda:np.argmin(P[s,B22.index('neck_01'),0]),'arm':lambda:18}[how]())
    T=[c-before*62.5*(1-f/3) if f<=3 else c+(f-3)/24*62.5 for f in range(13)]; out[key]=pack(at(P,T)); note[key]=('at',round(c/62.5,2),'blow',round(t/62.5,2),'left was in front',bool(lf))
w=int(sys.argv[1]) if len(sys.argv)>1 else 1
strike('B0372-S01-E04-T01','B0371',('wl','wr'),w,.2,'cross')
strike('B0372-S02-E04-T01','B0371',('al','ar'),0,.24,'boot')
strike('B0372-S03-E04-T01','B0371',('al','ar'),w,.24,'legkick')
strike('B0372-S04-E04-T01','B0371',('al','ar'),w,.24,'round')
strike('B0372-S05-E04-T01','B0371',('al','ar'),0,.34,'spun')
defend('B0372-S04-E04-T01','B0371',w,.2,'block',how='arm'); defend('B0372-S01-E04-T01','B0371',w,.2,'block-cross',('wl','wr'),'arm'); defend('B0372-S02-E04-T01','B0371',0,.2,'block-boot',how='arm'); defend('B0372-S03-E04-T01','B0371',w,.2,'shin')
# standing ready in front of the other one: a woman of 29, 2nd dan, the highest grade recorded with an opponent; feet apart, both hands up, for 1.5 s (measure/kyokushin-guard.py finds such stretches)
out['guard'],_=guard('B0404-S03-E04-T01','B0405','d',4.86,1.5)
out['body']=out['straight']=out['cross']; out['block-body']=out['block-straight']=out['block-cross']
for k,v in note.items(): print(k,v)
json.dump(out,open('kumite.json','w'),separators=(',',':'))
W=np.full((len(out)*190,13*120,3),255,np.uint8); S_=[('spine_03','neck_01'),('pelvis','spine_03'),('neck_01','Head')]+[(a+s,b+s) for s in ('_l','_r') for a,b in (('clavicle','upperarm'),('upperarm','lowerarm'),('lowerarm','hand'),('thigh','calf'),('calf','foot'),('foot','ball'))]+[('thigh_l','thigh_r')]
for r,(k,P) in enumerate(out.items()):
    P=np.array(P).reshape(-1,22,3); 
    for n in range(13):
        p=P[min(len(P)-1,n if len(P)<22 or n<6 else n+(n-6))]
        for a,b in S_: a_,b_=p[B22.index(a)],p[B22.index(b)]; cv2.line(W,(int(n*120+50+a_[0]*.8),int(r*190+170-a_[1]*.85)),(int(n*120+50+b_[0]*.8),int(r*190+170-b_[1]*.85)),(60,60,210) if a.endswith('_l') else (0,0,0),3,cv2.LINE_AA)
    cv2.putText(W,k,(4,r*190+186),0,.45,(150,0,0),1)
cv2.imwrite('own.png',W)
