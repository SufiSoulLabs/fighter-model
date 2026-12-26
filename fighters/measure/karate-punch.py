# python measure/karate-punch.py FOLDER   (FOLDER/kds as in karate-stances.py; Karate Stances Dataset, University of Porto, doi.org/10.6084/m9.figshare.32288943, CC0)
# The back-hand punch (gyaku-zuki) and the stance before it, as recorded -> own/zenkutsu.json (Shotokan) and own/neko.json (Goju-ryu). Of each style the person of the highest grade, both 3rd dan; the middle one of the five tries
import sys,json,pathlib,numpy as np
S=pathlib.Path(sys.argv[1])/'kds/Kinematic Timeseries'; own=pathlib.Path(__file__).parent.parent/'own'; HZ=180
B22="pelvis spine_01 spine_02 spine_03 neck_01 Head clavicle_l upperarm_l lowerarm_l hand_l clavicle_r upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l ball_l thigh_r calf_r foot_r ball_r".split()
norm=np.linalg.norm
def read(f):
    h=open(f).readline().strip().split(','); a=np.genfromtxt(f,delimiter=',',skip_header=1); C={n:k for k,n in enumerate(h)}
    return lambda s:a[:,[C[s+'_x'],C[s+'_y'],C[s+'_z']]]
def bones(g):   # they face +y with the left foot in front; in our files the hand behind is the left one, so left and right change places
    L=np.median([norm(g(s+'_thigh')-g(s+'_shank'),axis=1)+norm(g(s+'_shank')-g(s+'_foot'),axis=1) for s in 'lr']); hip=(g('l_thigh')+g('r_thigh'))/2; fl=np.percentile(np.minimum(g('l_foot')[:,2],g('r_foot')[:,2]),5)
    q=lambda s:np.stack([g(s)[:,1]-hip[:,1],g(s)[:,2]-fl+.08*L/.8,g(s)[:,0]-hip[:,0]],1)*80/L
    H=(q('l_thigh')+q('r_thigh'))/2; N=(q('l_uarm')+q('r_uarm'))/2+[0,3,0]; h=q('head')-N; h/=norm(h,axis=1,keepdims=True); o={'pelvis':H-[0,2,0],'neck_01':N,'Head':N+h*9}
    for b,f in (('spine_01',.21),('spine_02',.4),('spine_03',.63)): o[b]=H+(N-H)*f
    for s,d in ('lr','rl'):
        for b,k in dict(upperarm='uarm',lowerarm='larm',hand='hand',thigh='thigh',calf='shank',foot='foot').items(): o[f'{b}_{s}']=q(f'{d}_{k}')
        t=q(d+'_toes'); t[:,1]=np.minimum(t[:,1],o['foot_'+s][:,1]-3); o['ball_'+s]=t; o['clavicle_'+s]=N*.7+o['upperarm_'+s]*.3-[0,2,0]
    return np.stack([o[b] for b in B22],1)
def at(P,t): t=np.clip(np.asarray(t,float),0,len(P)-1); a=t.astype(int); b=np.minimum(a+1,len(P)-1); w=(t-a)[:,None,None]; return P[a]*(1-w)+P[b]*w
pack=lambda P:np.round(P).astype(int).reshape(len(P),-1).tolist()
def hit(P):     # begins to move, arrives: from the forward way of the punching fist
    x=P[:,B22.index('hand_l'),0]; v=np.gradient(x)*HZ/100; m=360+int(np.argmax(v[360:1300])); a=m
    while v[a]>.4: a-=1
    c=m
    while v[c]>.4: c+=1
    return a,c,v[m]
for style,who,base in (('zenkutsu','ID012','ZEN'),('neko','ID003','KOK')):
    T=[bones(read(S/f'{who}_{base}_T{k}_kinematics.csv')) for k in range(1,6)]; H=[hit(P) for P in T]; k=int(np.argsort([(c-a) for a,c,_ in H])[2]); P,(a,c,v)=T[k],H[k]; b=(c-a)/HZ
    # They were asked to hold the punch out, for show. So it ends a tenth of a second after it arrives and he goes back to his guard; nothing is added
    punch=at(P,[c-(c-a)*(1-f/3) if f<=3 else c+HZ*((f-3)*.012 if f<=5 else .024+(f-5)/24) for f in range(8)])
    g0=a-int(1.6*HZ); n=36; G=[]
    for f in range(n+1):
        q=f/n; p=at(P,[g0+1.5*HZ*q])[0]; w=max(0,q-.6)/.4; w=w*w*(3-2*w); G.append(p*(1-w)+at(P,[g0+1.5*HZ*(q-1)])[0]*w)
    (own/f'{style}.json').write_text(json.dumps({'guard':pack(np.array(G)),'cross':pack(punch)},separators=(',',':')))
    f=punch[3]; print(style,who,'try',k+1,'out in %.2f s, top speed of the fist beside the hips %.1f m/s, reach %d, height %d, neck %d'%(b,v,f[B22.index('hand_l'),0],f[B22.index('hand_l'),1],f[4,1]),'feet',f[B22.index('foot_l'),0].round(),f[B22.index('foot_r'),0].round(),'all five',[round((c-a)/HZ,2) for a,c,_ in H])
