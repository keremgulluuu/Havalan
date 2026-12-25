import json,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
R2=json.load(open('../ref/olcum/logo_iz2.json')); T={k:{p[0]:p[1:4] for p in v} for k,v in R2.items() if len(v)>=13 and k!='priority'}; R1=json.load(open('../ref/olcum/logo_iz.json'))
for k,v in R1.items():
    t={p[0]:p[1:4] for p in v if p[0]<=1046}
    if len(t)>6: T['a_'+k]=t
K=list(T); A0,A1=992,1046; FR=list(range(1010,A1+1))+list(range(1009,A0-1,-1)); ix={f:f-A0 for f in range(A0,A1+1)}; n=A1-A0+1; m=len(K); D=2616.4
O=np.array([(ix[f],i,*T[k][f]) for i,k in enumerate(K) for f in T[k] if f in ix]); fi,li=O[:,0].astype(int),O[:,1].astype(int); print(m,len(O)); C=1010-A0
def poz(w):   # w: n-1 x 3 artış
    M=np.zeros((n,3,3)); M[C]=np.eye(3); r=Ro.from_rotvec(w).as_matrix()
    for i in range(C+1,n): M[i]=r[i-1]@M[i-1]
    for i in range(C-1,-1,-1): M[i]=r[i].T@M[i+1]
    return M
def ac(p): return p[:3*m].reshape(m,3),p[3*m:3*m+3*(n-1)].reshape(-1,3),p[3*m+3*(n-1):3*m+3*(n-1)+n]
def pr(p):
    P,w,l=ac(p); q=np.einsum('nij,nj->ni',poz(w)[fi],P[li]); s=D/(D*np.exp(-l[fi])-q[:,2]); return 960+q[:,0]*s,540+q[:,1]*s,s
rf=np.array([np.median([1 if abs(T[k][f][2]-1)<.004 else 0 for f in T[k]]) for k in K])
def res(p):
    P,w,l=ac(p); x,y,s=pr(p); sc=p[-m:]; return np.r_[(x-O[:,2])/4,(y-O[:,3])/4,(s*np.exp(sc[li])-O[:,4])/.03,np.diff(w,axis=0).ravel()*1500,np.diff(l,2)*400,(l-(-.1))*3,(np.linalg.norm(P,axis=1)-950)/200]
best=None; rng=np.random.default_rng(1); a=np.array([-.206,.61,-.765])
for dn,w0 in enumerate((.05,.06,.07,.08)):
    for isr in(1,):
        w=np.outer(np.linspace(w0*1.15,.045,n-1),a)*-1  # 1108'e göre açı geriye artıyordu -> ileri giderken azalır
        l=np.full(n,-.12); P0=np.zeros((m,3)); M=poz(w)
        for i,k in enumerate(K):
            sec=[]; fs=[f for f in T[k] if f in ix]; f0=fs[len(fs)//2]; x,y,_=T[k][f0]
            for z in(850,600,300,0,-300,-600,-850):
                s=D/(D*np.exp(.12)-z); p=M[ix[f0]].T@np.array([(x-960)/s,(y-540)/s,z]); e=0
                for f in fs: q=M[ix[f]]@p; s=D/(D*np.exp(.12)-q[2]); e+=min(np.hypot(960+q[0]*s-T[k][f][0],540+q[1]*s-T[k][f][1]),300)
                sec.append((e,tuple(p)))
            P0[i]=min(sec)[1]
        q=least_squares(res,np.r_[P0.ravel(),w.ravel(),l,np.zeros(m)],loss='soft_l1',max_nfev=300); print(w0,q.cost)
        if best is None or q.cost<best.cost: best=q
P,w,l=ac(best.x); x,y,s=pr(best.x); e=np.hypot(x-O[:,2],y-O[:,3]); print('medyan',np.median(e))
for i,k in enumerate(K): print(k,round(np.linalg.norm(P[i])),round(np.median(e[li==i]),1),end='; ')
print()
for i in range(0,n-1,4): v=w[i]; print(A0+i,'hiz',round(float(np.linalg.norm(v)),4),'eksen',(v/np.linalg.norm(v)).round(2),'olcek',round(float(np.exp(l[i])),3))
np.savez('../ref/olcum/logo_fit5.npz',w=w,l=l,A0=A0)
