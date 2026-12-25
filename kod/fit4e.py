import json,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
R1=json.load(open('../ref/olcum/logo_iz.json')); R2=json.load(open('../ref/olcum/logo_iz2.json')); T={}
for k,v in R1.items(): T['a_'+k]={p[0]:p[1:4] for p in v}
for k,v in R2.items():
    if len(v)>=13: T['b_'+k]={p[0]:p[1:4] for p in v}
K=list(T); d=np.load('../ref/olcum/logo_fit3.npz'); FR=list(range(1108,989,-1)); n,m=len(FR),len(K)
O=np.array([(1108-f,i,*T[k][f]) for i,k in enumerate(K) for f in FR if f in T[k] and (f%2==0 or f<1040)]); fi,li=O[:,0].astype(int),O[:,1].astype(int); ref=np.array([1108 if k[0]=='a' else 1009 for k in K]); D=2616.4
def ac(p): a=p[3*m:3*m+3]; a=a/np.linalg.norm(a); return p[:3*m].reshape(m,3),a,np.r_[0,p[3*m+3:3*m+2+n]],np.r_[0,p[3*m+2+n:3*m+1+2*n]],p[-2],p[-1]
def tek(P,a,th,ls,cx,cy,fi,li):
    q=np.einsum('nij,nj->ni',Ro.from_rotvec(a*th[fi][:,None]).as_matrix(),P[li]); s=D/(D*np.exp(-ls[fi])-q[:,2]); return 960+(q[:,0]+cx)*s,540+(q[:,1]+cy)*s,s
def res(p):
    A=ac(p); x,y,s=tek(*A,fi,li); P,a,th,ls,cx,cy=A; _,_,s0=tek(*A,(1108-ref),np.arange(m)); return np.r_[(x-O[:,2])/4,(y-O[:,3])/4,(s/s0[li]-O[:,4])/.03,np.diff(th,2)*200,np.diff(ls,2)*300,cx/60,cy/60,(np.linalg.norm(P,axis=1)-950)/250]
FE=d['FR'][::-1]; best=None
for w0 in(.045,.06,.075):
    t=np.interp(FR,FE,d['th'][::-1]); i0=1108-1036; 
    for i in range(i0+1,n): t[i]=t[i-1]+np.interp(FR[i],[990,1010,1036],[w0*.9,w0,.049])
    l=np.interp(FR,FE,d['ls'][::-1]); l[i0:]=l[i0]; a=d['a']; P0=np.zeros((m,3)); 
    for i,k in enumerate(K):
        if k[0]=='a': P0[i]=d['P'][i]; continue
        # iki derinlik adayı: küre üzerinde ön/arka; ilk hatası küçük olan
        x,y,_=T[k][1009]; sec=[]
        for z in(850,500,0,-500,-850):
            s=D/(D*np.exp(-l[99])-z); q=np.array([(x-960)/s+23,(y-540)/s-5,z]); p=Ro.from_rotvec(a*t[99]).inv().apply(q); fs=[f for f in T[k] if 1108-f<n]; X,Y,_=tek(np.array([p]),a,t,l,-23.2,5.,np.array([1108-f for f in fs]),np.zeros(len(fs),int)); sec.append((np.median(np.hypot(X-[T[k][f][0] for f in fs],Y-[T[k][f][1] for f in fs])),p))
        P0[i]=min(sec,key=lambda c:c[0])[1]
    p0=np.r_[P0.ravel(),a,t[1:],l[1:],-23.2,5.]; q=least_squares(res,p0,loss='soft_l1',max_nfev=200); print(w0,q.cost)
    if best is None or q.cost<best.cost: best=q
A=ac(best.x); P,a,th,ls,cx,cy=A; x,y,s=tek(*A,fi,li); e=np.hypot(x-O[:,2],y-O[:,3]); print('medyan',np.median(e),'eksen',a,cx,cy)
for i,k in enumerate(K): print(k,'r',round(np.linalg.norm(P[i])),'hata',round(np.median(e[li==i]),1),end=' ; ')
print(); print('hiz',{FR[i]:round(float(th[i+1]-th[i]),4) for i in range(0,n-1,6)}); print('aci',{FR[i]:round(float(th[i]),3) for i in range(0,n,6)}); print('olcek',{FR[i]:round(float(np.exp(ls[i])),3) for i in range(0,n,6)})
np.savez('../ref/olcum/logo_fit4.npz',P=P,a=a,th=th,ls=ls,c=[cx,cy],FR=FR)
