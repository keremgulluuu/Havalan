import numpy as np,json
from scipy.interpolate import PchipInterpolator as Pc,CubicSpline
from scipy.signal import savgol_filter as sg
from scipy.spatial.transform import Rotation as Ro
from kam8 import R,pr
J=json.load(open('../ref/olcum/kam8.json')); D=json.load(open('../ref/olcum/ba8.json')); M=J['M']; F=M[9]*100
T=np.arange(1555,1711); fr=list(J['fr'])+[f for f in D['fr']]; C=np.array(J['C']+D['C'])
def q(c): r,u,f=R(*c[3:]); return Ro.from_matrix(np.stack([r,u,-f])).as_quat()
C[:len(J['fr']),0]*=.5; C[:len(J['fr'])-1,4]*=.5; C[:len(J['fr'])-1,5]*=.5
Q=np.array([q(c) for c in C])
for i in range(1,len(Q)):
    if Q[i]@Q[i-1]<0: Q[i]*=-1
X=np.column_stack([C[:,:3],Q]); fr+=[1705,1711]; X=np.vstack([X,X[-1]+(X[-1]-X[-2])*.5,X[-1]+(X[-1]-X[-2])*.9]) # son: aynı hızla sürer
A=np.column_stack([Pc(fr,X[:,i])(T) for i in range(7)]); 
Y=np.column_stack([sg(np.pad(A[:,i],20,'reflect',reflect_type='odd'),21,2)[20:-20] for i in range(7)]); Y=np.column_stack([sg(np.pad(Y[:,i],20,'reflect',reflect_type='odd'),11,2)[20:-20] for i in range(7)])
cam={}
for t,y in zip(T,Y): cam[int(t)]=(y[:3],Ro.from_quat(y[3:]/np.linalg.norm(y[3:])).as_matrix()*np.array([[1],[1],[-1]]))
def ray(f,x,y): p,m=cam[f]; d=m[2]*F+m[0]*(x-227.5)-m[1]*(y-128); return p,d/np.linalg.norm(d)
def yz(z): return -(np.interp(z,[-40,-1.62,-1.40,-1.25,-.55,-.25],[.474,.474,.452,.432,.385,.352])-.026)
def scr(f,P): p,m=cam[f]; d=np.asarray(P)-p; z=np.maximum(d@m[2],1e-3); return np.stack([227.5+F*(d@m[0])/z,128-F*(d@m[1])/z],-1),d@m[2]
TOP={1601:262,1602:252,1606:214,1610:195,1614:188,1618:181,1622:173,1626:169,1630:164,1634:158,1638:154}
B={}
for f,y in TOP.items():
    zz=np.linspace(cam[f][0][2]+.02,-.05,3000); s,_=scr(f,np.stack([0*zz,yz(zz),zz],1)); B[f]=np.array([0,0,zz[np.argmin(abs(s[:,1]-y))]]); B[f][1]=yz(B[f][2])
sag=np.array([M[2],M[3],0.]); uc=np.array([M[4],M[5],M[6]]); kok=np.array([.30,-.10,.02]); nn=np.cross(sag-kok,uc-kok); nn/=np.linalg.norm(nn); nn=nn if nn[1]<0 else -nn
def sil(f,x,y,r0): # eğik bilezik silindiri
    p,d=ray(f,x,y); t=np.linspace(.02,4,8000); P=p+d*t[:,None]; k=np.clip(P[:,2]+.10,0,None); ax=-(.22*k*k/(k+.08)+.33*k**1.6); g=np.hypot(P[:,0],P[:,1]-ax)-r0; i=np.where(g<0)[0]; return P[i[0]] if len(i) else None
def duz(f,x,y,h): p,d=ray(f,x,y); return p+d*(((kok+nn*h-p)@nn)/(d@nn))
B[1642]=sil(1642,229,149.5,.350); B[1646]=sil(1646,229,149,.365); B[1650]=sil(1650,231,147,.40); B[1655]=sil(1655,233,146,.44); 
import kol
N=kol.normal(kol.D3,kol.I3,kol.nb); t=np.linspace(.06,.94,40); kk=.32; h=np.where(t<kk,t/kk,np.sqrt(1-((t-kk)/(1-kk))**2)); w=np.linalg.norm(kol.D3-kol.I3,axis=1)
SU=(kol.I3[:,None]+(kol.D3-kol.I3)[:,None]*t[None,:,None]+N[:,None]*(h*w[:,None]*.44)[...,None]).reshape(-1,3); print(SU.shape)
for f,x,y in ((1660,234,143),(1665,234,139),(1670,234,136),(1675,234,134),(1680,233,133),(1685,233,132),(1690,233,131),(1693,234,131),(1696,234,130)):
    P=SU; s_,z=scr(f,P); d=np.hypot(s_[:,0]-x,s_[:,1]-y); i=np.argmin(d+z*4); B[f]=P[i]; print(f,round(float(d[i]),1),P[i].round(2),round(float(z[i]),2))
a=sil(1660,234,143,.46); print(a)
for f,x,y in ((1700,235,131),(1705,235,127),(1711,234,122)): p,dd=ray(min(f,1710),x,y); B[f]=p+dd*np.linalg.norm(B[1696]-cam[1696][0])
k=sorted(B); BB=np.array([B[i] for i in k]); print(np.c_[k,BB.round(3)])
tb=np.arange(1601,1712); TB=np.column_stack([Pc(k,BB[:,i])(tb) for i in range(3)]); TB[40:]=np.column_stack([sg(TB[:,i],9,2) for i in range(3)])[40:]
HX={1601:222,1622:223,1638:223,1642:226,1646:229,1650:231,1660:234,1690:233,1700:235,1711:235}; HY={**TOP,1642:149.5,1646:148.5,1650:147,1655:145.5,1660:143,1665:139.5,1670:136.5,1675:134.3,1680:133,1685:132,1690:131,1696:130.5,1700:130,1711:123}
hx,hy=Pc(list(HX),list(HX.values())),Pc(list(HY),list(HY.values()))
for i,f in enumerate(tb):
    f=min(int(f),1710); p,m=cam[f]; z=(TB[i]-p)@m[2]; TB[i]=p+(m[2]*F+m[0]*(hx(f)-227.5)-m[1]*(hy(f)-128))*z/F
out=[]
for f in T: b=TB[max(0,f-1601)] if f>=1601 else np.array([0,yz(cam[int(f)][0][2]),cam[int(f)][0][2]-.2]); s,z=scr(int(f),b[None]); out.append(dict(f=int(f),p=cam[int(f)][0].round(5).tolist(),M=cam[int(f)][1].round(6).tolist(),b=b.round(5).tolist(),s=[round(float(s[0,0]),2),round(float(s[0,1]),2)]))
print([ (o['f'],o['s']) for o in out if o['f']%7==0 and o['f']>1600])
yol=np.vstack([[[0,yz(z),z] for z in np.arange(-6,B[1601][2],.02)],TB]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(yol,axis=0),axis=1))]; n=int(L[-1]/.012); yol=np.column_stack([np.interp(np.linspace(0,L[-1],n),L,yol[:,i]) for i in range(3)])
json.dump(dict(F=F,k=out,yol=yol.round(4).tolist()),open('../ref/olcum/kam8yol.json','w'))
