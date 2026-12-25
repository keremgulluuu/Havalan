# kolun üç boyutlu biçimi (hem çözüm hem Blender kullanır)
import numpy as np,json
J=json.load(open('../ref/olcum/kam8.json')); M=J['M']; F0=M[9]*100; CJ=dict(zip(J['fr'],[np.array(c) for c in J['C']])); PB={k:np.array(v) for k,v in json.load(open('../ref/olcum/ba8.json'))['P'].items()}
def Rm(p,y,r):
    cp,sp=np.cos(p),np.sin(p); f=np.array([np.sin(y)*cp,np.cos(y)*cp,sp]); r0=np.array([np.cos(y),-np.sin(y),0]); u=np.cross(r0,f); c,s=np.cos(r),np.sin(r); return r0*c+u*s,u*c-r0*s,f
def geri(fr,pts,P0,n,de=0):
    c=CJ[fr]; r,u,f=Rm(*c[3:]); out=[]; de=np.zeros(len(pts))+de
    for (x,y),e in zip(pts,de): d=f*F0+r*(x-227.5)-u*(y-128); t=((P0-c[:3])@n)/(d@n); out.append(c[:3]+d*t*(1+e))
    return np.array(out)
def crom(P,n):
    P=np.array(P); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
sag=np.array([M[2],M[3],0.]); uc=np.array([M[4],M[5],M[6]]); kok=np.array([.30,-.10,.02]); nn=np.cross(sag-kok,uc-kok); nn/=np.linalg.norm(nn); nn=nn if nn[1]<0 else -nn
p=PB; v=lambda *a:np.array(a)
DIS=[v(.05,-.10,.02),v(.22,-.10,.01),v(.35,-.105,.03),p['A0'],v(.675,-.10,.185),p['A2']*.6+v(.835,-.20,.17)*.4,v(.915,-.31,.185),p['R'],p['R2'],v(.888,-.518,.62),v(.822,-.552,.82),v(.735,-.575,1.00),p['T']+v(.012,0,-.012)]
ICS=[v(.05,-.30,.08),v(.22,-.33,.06),v(.34,-.365,.075),p['L0'],p['L1'],v(.692,-.372,.295),p['I4'],v(.774,-.426,.468),p['I3'],p['I2'],p['N']*.5+v(.69,-.476,.665)*.5,v(.628,-.545,.93),p['T']]
def duzelt(P,k=15): Q=np.vstack([P[:1]*2-P[k:0:-1],P,P[-1:]*2-P[-2:-k-2:-1]]); w=np.hanning(2*k+1); w/=w.sum(); return np.column_stack([np.convolve(Q[:,i],w,'valid') for i in range(3)])
D3,I3=duzelt(crom(DIS,30)),duzelt(crom(ICS,30))
def normal(D,I,n):
    c=duzelt((D+I)/2,20); t=np.gradient(c,axis=0); W=D-I; j=np.linalg.norm(W,axis=1)<4e-3; ok=np.where(~j)[0]; W=W.copy(); W[j]=W[ok[-1]]; N=np.cross(t,W); N/=np.linalg.norm(N,axis=1)[:,None]; N*=np.sign(N@n)[:,None]; N=duzelt(N,30); return N/np.linalg.norm(N,axis=1)[:,None]
nb=np.array([0,-.6,-.8])
BAS=np.array([p['T'],p['B'],p['N'],v(.835,-.548,.79)]); BO=np.array([p['H'],v(.70,-.20,.27),v(.955,-.46,.42)])
ss1=np.linspace(0,1,60)[:,None]
Q0,N0=v(.645,-.55,.95),v(.712,-.480,.70); TB=p['B']; DKA=Q0*(1-ss1)+TB*ss1+v(-.02,-.012,.02)*np.sin(np.pi*ss1); DKI=N0*(1-ss1)+TB*ss1+v(.028,0,.060)*np.sin(np.pi*ss1)
