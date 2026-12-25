import json,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
R=json.load(open('../ref/olcum/logo_iz.json')); K=list(R); T={k:{p[0]:p[1:4] for p in R[k]} for k in K}; d=np.load('../ref/olcum/logo_fit.npz')
FR=list(range(1108,1018,-2)); O=np.array([(FR.index(f),i,*T[k][f]) for i,k in enumerate(K) for f in FR if f in T[k]]); fi,li=O[:,0].astype(int),O[:,1].astype(int); n,m=len(FR),len(K); F=1500.
def ac(p): a=p[3*m:3*m+3]; a=a/np.linalg.norm(a); return p[:3*m].reshape(m,3),a,np.r_[0,p[3*m+3:3*m+2+n]],np.r_[0,p[3*m+2+n:3*m+1+2*n]],p[-3],p[-2],p[-1]
def proj(p):
    P,a,th,ls,D,cx,cy=ac(p); M=Ro.from_rotvec(a*th[:,None]).as_matrix(); q=np.einsum('nij,nj->ni',M[fi],P[li]); z=D*np.exp(-ls[fi])-q[:,2]; s=F/z; return cx+q[:,0]*s,cy+q[:,1]*s,(D-P[:,2])[li]/z
def res(p):
    x,y,s=proj(p); P,a,th,ls,D,cx,cy=ac(p); return np.r_[(x-O[:,2])/4,(y-O[:,3])/4,(s-O[:,4])/.02,np.diff(th,2)*60,np.diff(ls,2)*60,(D-1100)/500,(cx-960)/10,(cy-545)/20]
t0=np.interp(1108-np.array(FR),[0,12,24,36,48,60,72,89],[0,.038,.136,.3075,.574,.952,1.45,2.3])[1:]
p0=np.r_[d['P'].ravel(),[-.22,.65,-.73],t0,np.interp(1108-np.array(FR),[0,48,60,89],[0,-.115,-.103,-.1])[1:],1078,960,560]
q=least_squares(res,p0,loss='soft_l1',max_nfev=600); p=q.x; P,a,th,ls,D,cx,cy=ac(p); x,y,s=proj(p); e=np.hypot(x-O[:,2],y-O[:,3]); print('maliyet',q.cost,'medyan',np.median(e),'90%',np.percentile(e,90)); print('eksen',a.round(3),'D',D,'merkez',cx,cy)
for i,k in enumerate(K): print(k,P[i].round().tolist(),'r',round(np.linalg.norm(P[i])),'ilk olcek',round(F/(D-P[i][2]),2),'hata',round(np.median(e[li==i]),1),end=' ; ')
print(); print('aci',{f:round(float(t),4) for f,t in zip(FR,th)}); print('olcek',{f:round(float(np.exp(t)),3) for f,t in zip(FR,ls)})
np.savez('../ref/olcum/logo_fit2.npz',P=P,a=a,th=th,ls=ls,D=D,c=[cx,cy],FR=FR)
