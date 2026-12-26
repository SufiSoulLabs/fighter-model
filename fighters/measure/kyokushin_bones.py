import sys,glob,json; from kyokushin_read import *
B22="pelvis spine_01 spine_02 spine_03 neck_01 Head clavicle_l upperarm_l lowerarm_l hand_l clavicle_r upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l ball_l thigh_r calf_r foot_r ball_r".split(); i=K.index
def bones(X,F,flip):
    """joints of one person (frames x K x 3, metres) -> forward, up, side in cm from the hips, on legs .80 long; F: where the other one is; flip: swaps left and right"""
    n=np.linalg.norm; L=np.nanmedian([n(X[:,i('h'+s)]-X[:,i('k'+s)],axis=1)+n(X[:,i('k'+s)]-X[:,i('a'+s)],axis=1) for s in 'lr']); fl=np.nanpercentile(np.minimum(X[:,i('al'),2],X[:,i('ar'),2]),5); M=np.array([-F[1],F[0]])*(-1 if flip else 1)
    hip=(X[:,i('hl')]+X[:,i('hr')])/2; g=lambda k:np.stack([(X[:,i(k),:2]-hip[:,:2])@F,X[:,i(k),2]-fl+.08*L/.8,(X[:,i(k),:2]-hip[:,:2])@M],1)*.8/L*100
    H=(g('hl')+g('hr'))/2; N=(g('c7')+g('cl'))/2; h=g('hd')-N; h/=n(h,axis=1,keepdims=True); o={'pelvis':H-[0,2,0],'neck_01':N,'Head':N+h*9}
    for b,f in (('spine_01',.21),('spine_02',.4),('spine_03',.63)): o[b]=H+(N-H)*f
    for s in 'lr':
        d='rl'['lr'.index(s)] if flip else s; q={'upperarm':'s','lowerarm':'e','hand':'w','thigh':'h','calf':'k','foot':'a'}
        for b,k in q.items(): o[f'{b}_{s}']=g(k+d)
        t=g('t'+d); t[:,1]-=3; o['ball_'+s]=t; o['clavicle_'+s]=N*.7+o['upperarm_'+s]*.3-[0,2,0]
    return np.stack([o[b] for b in B22],1)
def at(P,t): t=np.clip(np.asarray(t),0,len(P)-1); a=t.astype(int); b=np.minimum(a+1,len(P)-1); w=(t-a)[:,None,None]; return P[a]*(1-w)+P[b]*w
def pack(P): return np.round(P).astype(int).reshape(len(P),-1).tolist()
def scene(name,att):
    R=load(glob.glob(f'kya/**/*{name}.c3d',recursive=True)[0]); de=[k for k in R if k!=att]; return R[att],(R[de[0]] if de else None)
def hits(A,limbs,n=6):
    v=np.nanmax([np.linalg.norm(np.gradient(A[:,i(k)],axis=0),axis=1)*62.5 for k in limbs],0); h=[]
    for t in np.argsort(-np.nan_to_num(v)):
        if v[t]<4 or len(h)>=n: break
        if all(abs(t-x)>50 for x in h): h.append(int(t))
    return sorted(h),v
def aim(A,D,t): f=D[max(0,t-25),i('po'),:2]-A[max(0,t-25),i('po'),:2]; return f/np.linalg.norm(f)
