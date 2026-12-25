import json,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
R=json.load(open('../ref/olcum/logo_iz.json')); K=list(R); T={k:{p[0]:p[1:4] for p in R[k]} for k in K}
FR=list(range(1108,1018,-3)); obs=[(FR.index(f),i,*T[k][f]) for i,k in enumerate(K) for f in FR if f in T[k]]; O=np.array(obs); fi,li=O[:,0].astype(int),O[:,1].astype(int); n,m=len(FR),len(K)
F=1500.
def ac(p):
    P=p[:3*m].reshape(m,3); rv=np.r_[np.zeros((1,3)),p[3*m:3*m+3*(n-1)].reshape(-1,3)]; ls=np.r_[0,p[3*m+3*(n-1):3*m+4*(n-1)]]; D,cy=p[-2],p[-1]; return P,rv,ls,D,cy
def proj(p):
    P,rv,ls,D,cy=ac(p); M=Ro.from_rotvec(rv).as_matrix(); q=np.einsum('nij,nj->ni',M[fi],P[li]); z=D*np.exp(-ls[fi])-q[:,2]; s=F/z; z0=(D-P[:,2])[li]; return 960+q[:,0]*s,cy+q[:,1]*s,z0/z
def res(p):
    x,y,s=proj(p); P,rv,ls,D,cy=ac(p); return np.r_[(x-O[:,2])/4,(y-O[:,3])/4,(s-O[:,4])/.02,np.diff(rv,2,axis=0).ravel()*30,np.diff(ls,2)*30,(D-1500)/800]
rng=np.random.default_rng(0); best=None
for dn in range(4):
    P0=np.zeros((m,3)); 
    for i,k in enumerate(K): x,y,_=T[k][1108]; z=rng.uniform(-100,400); P0[i]=((x-960)*(1500-z)/F,(y-540)*(1500-z)/F,z)
    ang=np.linspace(0,1.2,n)[1:]**1.6; rv0=np.c_[ang*0,ang*(1 if dn%2 else -1)*-1,ang*0]; p0=np.r_[P0.ravel(),rv0.ravel(),np.zeros(n-1),1500,540]
    q=least_squares(res,p0,loss='soft_l1',max_nfev=250); print(dn,q.cost)
    if best is None or q.cost<best.cost: best=q
p=best.x; P,rv,ls,D,cy=ac(p); x,y,s=proj(p); e=np.hypot(x-O[:,2],y-O[:,3]); print('medyan hata px',np.median(e),'90%',np.percentile(e,90),'D',D,'cy',cy)
for i,k in enumerate(K): print(k,P[i].round(),'r',round(np.linalg.norm(P[i])),'hata',round(np.median(e[li==i]),1))
for i,f in enumerate(FR): print(f,rv[i].round(4),round(float(np.linalg.norm(rv[i])),4),round(float(np.exp(ls[i])),3))
np.savez('../ref/olcum/logo_fit.npz',P=P,rv=rv,ls=ls,D=D,cy=cy,FR=FR)
