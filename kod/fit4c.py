import json,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
R=json.load(open('../ref/olcum/logo_iz.json')); K=list(R); T={k:{p[0]:p[1:4] for p in R[k]} for k in K}; d=np.load('../ref/olcum/logo_fit.npz'); d2=np.load('../ref/olcum/logo_fit2.npz')
FR=list(range(1108,1018,-2)); O=np.array([(FR.index(f),i,*T[k][f]) for i,k in enumerate(K) for f in FR if f in T[k]]); fi,li=O[:,0].astype(int),O[:,1].astype(int); n,m=len(FR),len(K)
# birim: dönme merkezinin düzleminde 1 birim = 1 px (1108). z0=D/(D-z)
def ac(p): a=p[3*m:3*m+3]; a=a/np.linalg.norm(a); return p[:3*m].reshape(m,3),a,np.r_[0,p[3*m+3:3*m+2+n]],np.r_[0,p[3*m+2+n:3*m+1+2*n]],p[-3],p[-2],p[-1]
def proj(p):
    P,a,th,ls,D,cx,cy=ac(p); M=Ro.from_rotvec(a*th[:,None]).as_matrix(); q=np.einsum('nij,nj->ni',M[fi],P[li]); s=D/(D*np.exp(-ls[fi])-q[:,2]); return 960+(q[:,0]+cx)*s,540+(q[:,1]+cy)*s,s/(D/(D-P[:,2]))[li]
def res(p):
    x,y,s=proj(p); P,a,th,ls,D,cx,cy=ac(p); return np.r_[(x-O[:,2])/4,(y-O[:,3])/4,(s-O[:,4])/.02,np.diff(th,2)*60,np.diff(ls,2)*60,cx/60,cy/60,P.mean(0)/400]
en=None
for D0 in(1200,2000,3500):
    P0=[]; 
    for i,k in enumerate(K): z=d['P'][i][2]*D0/1500; x,y,_=T[k][1108]; P0.append(((x-960)*(D0-z)/D0,(y-540)*(D0-z)/D0,z))
    p0=np.r_[np.ravel(P0),[-.22,.65,-.73],d2['th'][1:],d2['ls'][1:],D0,0,0]; q=least_squares(res,p0,loss='soft_l1',max_nfev=500); print(D0,q.cost,q.x[-3:])
    if en is None or q.cost<en.cost: en=q
p=en.x; P,a,th,ls,D,cx,cy=ac(p); x,y,s=proj(p); e=np.hypot(x-O[:,2],y-O[:,3]); print('medyan',np.median(e),'90%',np.percentile(e,90),'eksen',a.round(3),'D',D,cx,cy)
for i,k in enumerate(K): print(k,P[i].round().tolist(),'olcek',round(D/(D-P[i][2]),2),'hata',round(np.median(e[li==i]),1),end=' ; ')
print(); print('aci',{f:round(float(t),4) for f,t in zip(FR,th)}); print('olcek',{f:round(float(np.exp(t)),3) for f,t in zip(FR,ls)})
np.savez('../ref/olcum/logo_fit3.npz',P=P,a=a,th=th,ls=ls,D=D,c=[cx,cy],FR=FR)
