# 1646-1700: kol üstündeki kamera; model kenarlarının izdüşümü ölçülen kenarlara oturtulur
import numpy as np,json
from scipy.optimize import least_squares
from kam8 import R,pr
J=json.load(open('../ref/olcum/kam8.json')); M=J['M']; F=M[9]*100; C=dict(zip(J['fr'],np.array(J['C'])))
sag=np.array([M[2],M[3],0.]); uc=np.array([M[4],M[5],M[6]]); kok=np.array([.30,-.10,.02]); nn=np.cross(sag-kok,uc-kok); nn/=np.linalg.norm(nn); nn=nn if nn[1]<0 else -nn
def prv(c,L):
    r,u,f=R(*c[3:]); d=np.asarray(L)-c[:3]; z=np.maximum(d@f,.02); return np.stack([227.5+F*(d@r)/z,128-F*(d@u)/z],1)
def geri(c,pts,P0,n):
    r,u,f=R(*c[3:]); o=[]
    for x,y in pts: d=f*F+r*(x-227.5)-u*(y-128); o.append(c[:3]+d*(((P0-c[:3])@n)/(d@n)))
    return np.array(o)
def crom(P,n=14):
    P=np.array(P); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
c0=C[1638]
PD1=[(272,166),(296,154),(325,142),(350,136),(375,129),(398,117),(413,100)]; PD2=[(422,86),(405,59),(384,41),(360,28),(340,21),(302,13)]; PIC=[(300,97),(325,93),(343,91),(355,85),(364,76),(367,67),(364,59),(357,52),(347,47),(337,43)]
def ht(P): L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(P,float),axis=0),axis=1))]; return L/L[-1]
uD1=ht(PD1)*.5; uD2=.5+ht(PD2)*.5; uIC=.08+.80*ht(PIC)
KU=np.array([0,.25,.5,.75,1.]); ND=len(KU)+2   # derinlik: gövde boyunca 5 + kanca dibi + boynuz
from scipy.interpolate import CubicSpline
def model(g):
    S=CubicSpline(KU,g[:5]); f=lambda P,u:c0[:3]+(geri(c0,P,kok,nn)-c0[:3])*(1+S(np.asarray(u)))[:,None]
    T=f([(302,13)],[1.])[0]; B=c0[:3]+(geri(c0,[(322,54)],kok,nn)[0]-c0[:3])*(1+g[5]); H=c0[:3]+(geri(c0,[(436,117)],kok,nn)[0]-c0[:3])*(1+g[6])
    return crom(f(PD1,uD1)),crom(f(PD2,uD2)),crom(f(PIC,uIC)),T,B,H,np.array([B+(T-B)*t for t in np.linspace(0,1,30)])
D1,D2,IC,T,B,H,UB=model(np.zeros(ND))
O={1650:dict(B=(325,45),H=(453,120),I=[(310,86),(345,91),(365,80),(372,60),(355,47)],A=[(310,165),(350,150),(380,143),(410,125)],U=[(440,85),(425,62),(395,40),(360,20)]),
1655:dict(B=(318,42),H=(455,118),I=[(300,88),(340,95),(358,82),(363,65),(350,48)],A=[(300,170),(340,155),(380,145),(410,125)],U=[(445,90),(420,55),(380,28)]),
1660:dict(B=(308,43),H=(452,138),I=[(275,92),(320,103),(345,88),(353,70),(340,50)],A=[(265,195),(310,175),(350,165),(390,145)],U=[(435,95),(400,50),(360,22)]),
1665:dict(B=(290,43),H=(435,153),I=[(235,90),(270,110),(300,113),(330,92),(341,70),(330,52)],A=[(225,215),(270,185),(320,175),(360,155)],U=[(425,115),(395,62),(350,28)]),
1670:dict(B=(265,45),H=(405,174),I=[(165,95),(200,112),(240,114),(290,98),(315,72),(305,52)],A=[(150,235),(200,210),(270,200),(320,180)],U=[(405,130),(385,75),(330,28)]),
1675:dict(B=(235,50),H=(360,207),I=[(100,108),(150,130),(200,133),(260,112),(288,80),(275,53)],A=[(100,255),(170,243),(250,220),(310,182)],U=[(376,130),(350,72),(310,27)]),
1680:dict(B=(205,62),H=(311,255),I=[(20,133),(70,160),(115,166),(180,155),(235,120),(258,85),(245,60)],A=[(185,250),(240,245),(290,222)],U=[(350,140),(325,70),(300,30)]),
1685:dict(B=(178,85),I=[(50,243),(100,225),(150,190),(200,150),(230,115),(236,90)],A=[],U=[(334,160),(320,70),(310,30)]),
1690:dict(T=(371,10),B=(30,175),I=[(125,180),(100,205),(50,238)],A=[],U=[(250,250),(290,185),(325,110),(355,45)],K=[(100,145),(200,92),(300,43)]),
1693:dict(T=(380,18),B=(-25,195),I=[],A=[],U=[(240,250),(285,170),(330,100)],K=[(0,180),(100,135),(250,75)]),
1696:dict(T=(365,48),I=[],A=[],U=[(145,250),(230,180),(310,100)],K=[(0,200),(150,137),(300,73)]),1700:dict(T=(150,198),I=[],A=[],U=[(100,235)],K=[(50,238)])}
FR=[1638,1646]+list(O); TOPE={1646:149,1650:147,1655:146,1660:143,1665:139,1670:136,1675:134,1680:133,1685:132,1690:131,1693:131,1696:130,1700:133}
OLD=json.load(open('../ref/olcum/kam8.json'))
from kam8 import O as O0
def art(v,say=0):
    g=v[:ND]; D1,D2,IC,T,B,H,UB=model(g); X=np.vstack([C[1638],C[1646],v[ND:].reshape(-1,6)]); e=list(g*np.array([30,12,12,12,12,12,12]))+list(np.diff(g[:5],2)*20)
    for fr in (1602,1610,1622,1630,1646):
        c=C[fr]; x,y=pr(c,T,F); e+=[(x-O0[fr]['tR'][0])*.8,(y-O0[fr]['tR'][1])*.8]; x,y=pr(c,H,F); e+=[(x-O0[fr]['sR'][0])*.8,(y-O0[fr]['sR'][1])*.8]
    for c,fr in zip(X[2:],FR[2:]):
        o=O[fr]; b=[]
        for k,P in (('T',T),('B',B),('H',H)):
            if k in o: x,y=pr(c,P,F); b+=[(x-o[k][0]),(y-o[k][1])]
        for k,L in (('I',IC),('A',D1),('U',D2),('K',UB)):
            if k in o and len(o[k]):
                xy=prv(c,L)
                for q in o[k]:
                    d=xy-np.array(q); i=int(np.argmin((d**2).sum(1))); i=min(max(i,1),len(L)-2); t=xy[i+1]-xy[i-1]; t=t/(np.hypot(*t)+1e-6); b.append(d[i]@np.array([-t[1],t[0]])); b.append(max(0,abs(d[i]@t)-3)*.5)
        if say: print(fr,'ort',round(float(np.mean(np.abs(b))),1),'enb',round(float(np.max(np.abs(b))),1),c[:3].round(2),np.degrees(c[3:]).round(1))
        e+=list(np.clip(b,-90,90))
    f=np.array(FR); V=np.diff(X,axis=0)/np.diff(f)[:,None]; e+=list((np.diff(V,axis=0)*np.array([90,90,90,40,40,40])).ravel())
    return np.array(e)
best=None; P0=np.array(json.load(open('../ref/olcum/kam8d.json'))['C']).ravel()
for tr in range(10):
    rs=np.random.RandomState(tr); g0=np.zeros(ND) if tr==0 else rs.normal(size=ND)*.18; g0[0]=0
    s=least_squares(art,np.r_[g0,P0+rs.normal(size=len(P0))*.03*(tr>0)],x_scale='jac',max_nfev=70); print(tr,round(s.cost,1),s.x[:ND].round(3),flush=True)
    if best is None or s.cost<best.cost: best=s
s=least_squares(art,best.x,x_scale='jac',max_nfev=200); print(s.cost); art(s.x,1)
json.dump(dict(fr=list(O),C=s.x[ND:].reshape(-1,6).tolist(),g=s.x[:ND].tolist()),open('../ref/olcum/kam8f.json','w'))
