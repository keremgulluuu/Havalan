# 1555-1704 kamera + ışın yolu -> ref/olcum/kam8yol.json
import numpy as np,json
from scipy.interpolate import PchipInterpolator as Pc,CubicSpline,make_interp_spline
from scipy.signal import savgol_filter as sg
from scipy.optimize import brentq,least_squares
from kam8 import R,pr
J=json.load(open('../ref/olcum/kam8.json')); F=J['M'][9]*100; FR=np.array(J['fr']); C=np.array(J['C'])
T=np.arange(1555,1711)
cam={}; 
ff=np.arange(1555,1647); CC=np.column_stack([sg(Pc(FR,C[:,i])(ff),13,2) for i in range(6)]); CC[:,0]=CC[:,0]*.4; CC[:,4]*=.5; CC[:,5]*=.4
# ışın topu direk oluğunda
TOP={1601:262,1602:252,1606:214,1610:195,1614:188,1618:181,1622:173,1626:169,1630:164,1634:158,1638:154,1642:149.5}
def yz(z): return -(np.interp(z,[-40,-1.62,-1.40,-1.25,-.55,-.25],[.474,.474,.452,.432,.385,.352])-.030)
Z=[]
for f,y in TOP.items():
    c=CC[f-1555]; g=lambda z: pr(c,(0,yz(z),z),F)[1]-y
    zz=np.linspace(c[2]+.03,c[2]+4,400); v=np.array([g(z) for z in zz]); i=np.where(np.diff(np.sign(v)))[0]; Z.append(zz[i[0]] if len(i) else np.nan)
print('top z',dict(zip(TOP,np.round(Z,3))))
# yol: direkten kola
z1=Z[-1]; YOL=np.array([(0,-.262,z1),(.045,-.285,z1+.10),(.15,-.33,z1+.19),(.285,-.325,z1+.255),(.42,-.215,-.205),(.55,-.165,-.205),(.69,-.135,-.185),(.80,-.09,-.115),(.862,-.055,.0),(.868,-.05,.14),(.832,-.075,.30),(.765,-.125,.47),(.69,-.175,.66),(.62,-.215,.86),(.53,-.27,1.12)])
NRM=np.array([(0,-1,-.35),(.1,-1,-.35),(.3,-.95,-.4),(.45,-.85,-.4),(.2,-.95,-.35),(.05,-1,-.35),(.0,-1,-.3),(-.05,-1,-.2),(-.1,-1,-.1),(-.12,-1,-.05),(-.12,-1,-.05),(-.1,-1,-.05),(-.1,-1,-.05),(-.1,-1,-.05),(-.1,-1,-.05)],float); NRM/=np.linalg.norm(NRM,axis=1)[:,None]
L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(YOL,axis=0),axis=1))]; ys=CubicSpline(L,YOL); ns=Pc(L,NRM)
# zaman -> yol uzunluğu
KS=Pc([1642,1646,1650,1655,1660,1665,1670,1675,1680,1685,1690,1696,1700,1706,1711],[0,.05,.12,.25,.40,.55,.71,.89,1.08,1.29,1.50,1.70,1.83,2.02,2.2]); print('uzunluk',L.round(2))
def top(f):
    if f<=1642: return np.array([0,yz(float(Pc(list(TOP),Z)(f))),float(Pc(list(TOP),Z)(f))])
    s=float(KS(f)); return ys(s) if s<=L[-1] else ys(L[-1])+ys(L[-1],1)*(s-L[-1])
FI=Pc([1650,1655,1660,1665,1670,1675,1680,1685,1690,1696,1704],np.radians([38,25,22,20,15,15,22,40,41,28,27])); DI=Pc([1650,1655,1660,1665,1670,1675,1680,1685,1690,1696,1704],[.36,.42,.48,.55,.62,.62,.56,.50,.43,.36,.36])
def mat(c): r,u,f=R(c[3],c[4],c[5]); return np.array(c[:3]),np.stack([r,u,f])
def bak(f):
    s=float(KS(f)); b=top(f); t=ys(min(s,L[-1]),1); t/=np.linalg.norm(t); n=ns(min(s,L[-1])); n=n-t*(n@t)*.6; n/=np.linalg.norm(n); fd=-n
    # t'yi görüntüde phi açısına getiren eğiklik
    tp=t-fd*(t@fd); tp/=np.linalg.norm(tp); q=np.cross(tp,fd); a=float(FI(f)) # tp = r cos a + u sin a, r x f = ... 
    r=tp*np.cos(a)-q*np.sin(a); u=np.cross(r,fd)
    M=np.stack([r,u,fd]); D=float(DI(f)); px,py=234-227.5,128-float(Pc([1650,1660,1670,1690,1696,1704],[146,142,135,131,130,127])(f))
    pos=b-fd*D-r*px/F*D-u*py/F*D; return pos,M
from scipy.spatial.transform import Rotation as Ro,Slerp
fr=list(range(1555,1643)); P=[];Q=[]
for f in fr: p,M=mat(CC[f-1555]); P.append(p);Q.append(Ro.from_matrix(M*np.array([[1],[1],[-1]])).as_quat())
kk=[1652,1655,1658,1661,1664,1667,1670,1673,1676,1679,1682,1685,1688,1691,1694,1697,1700,1705,1710]
for f in kk: p,M=bak(f); fr.append(f);P.append(p);Q.append(Ro.from_matrix(M*np.array([[1],[1],[-1]])).as_quat())
Q=np.array(Q)
for i in range(1,len(Q)):
    if Q[i]@Q[i-1]<0: Q[i]*=-1
P=np.array(P); A=np.column_stack([Pc(fr,np.column_stack([P,Q])[:,i])(T) for i in range(7)]); A=np.column_stack([sg(A[:,i],11,2) for i in range(7)])
out=[]
for k,f in enumerate(T):
    M=Ro.from_quat(A[k,3:]/np.linalg.norm(A[k,3:])).as_matrix()*np.array([[1],[1],[-1]]); b=top(f); d=b-A[k,:3]; z=d@M[2]; out.append(dict(f=int(f),p=A[k,:3].round(5).tolist(),M=M.round(6).tolist(),b=np.round(b,5).tolist())); 
    if f%5==0 and f>1600: print(f,A[k,:3].round(2),'top ekran',round(227.5+F*(d@M[0])/z),round(128-F*(d@M[1])/z),'uz',round(np.linalg.norm(d),2))
# iz için yol örnekleri
yol=[[0,yz(z),z] for z in np.arange(-6,z1,.02)]+[ys(s).tolist() for s in np.arange(0,L[-1]+.6,.012)]
json.dump(dict(F=F,k=out,yol=np.round(yol,4).tolist()),open('../ref/olcum/kam8yol.json','w'))
