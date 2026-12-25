# 8. sahnenin gökyüzü: python plaka8.py <genişlik> <a-b/adım ...> -> cikti/plaka/s08_<w>/
import cv2,numpy as np,json,sys,os,time
from functools import lru_cache
from plaka import kf,pcl
import gok
from bulut8 import Bulut
cv2.setNumThreads(6)
W=int(sys.argv[1]); H=W*9//16; Q=W/1920; OUT=f'../cikti/plaka/s08_{W}'; os.makedirs(OUT,exist_ok=True)
Y=json.load(open('../ref/olcum/kam8yol.json')); KM={k['f']:k for k in Y['k']}; FO=Y['F']/455*W
CAP=cv2.VideoCapture(gok.V); SW=min(3840,int(W*1.5))//2*2; SH=SW*9//16
@lru_cache(None)
def ham(i): CAP.set(1,int(i)); a=CAP.read()[1]; return cv2.resize(a,(SW,SH),interpolation=cv2.INTER_AREA)
@lru_cache(26)
def der(i,tur): # (r,g,b,alfa) 0..1
    a=ham(i); l,c=gok.bolum(a); rgb=(gok.lila if tur=='l' else gok.gunbati)(a); al=np.clip((c-.30)/.42,0,1); al=al*al*(3-2*al); return np.dstack([rgb,al]).astype('f4')
def ara(t,tur):
    i=int(t); q=t-i; A=der(i,tur); return A if q<.02 else A*(1-q)+der(i+1,tur)*q
def kat(t,tur,cx,cy,s,ayna=False,bord=cv2.BORDER_REFLECT): # kaynağın merkezi (cx,cy 0..1) ekran ortasına; s: kaynak genişliği = s*ekran
    A=ara(t,tur); k=s*W/SW; sx=-k if ayna else k; M=np.float32([[sx,0,W/2-sx*cx*SW],[0,k,H/2-k*cy*SH]]); return cv2.warpAffine(A,M,(W,H),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA,borderMode=bord)
def ust(B,L,m=1.): a=np.clip(L[...,3:]*m,0,1); return B*(1-a)+L[...,:3]*a
yy,xx=np.mgrid[0:H,0:W].astype('f4'); X=xx/Q; YY=yy/Q
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def yum(a,s): 
    if s<=.3: return a
    if s>14*Q: k=max(2,int(s/6)); b=cv2.resize(a,(max(2,W//k),max(2,H//k)),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),s/k); return cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(a,(0,0),s)
# ---- hacimsel katmanlar
def ton(X_,C_): return np.array(X_,'f4'),np.array(C_,'f4')
GUN=ton([.03,.15,.29,.42,.55,.70,.88],[(.35,.29,.50),(.46,.36,.58),(.62,.44,.63),(.82,.57,.67),(.965,.70,.69),(1,.845,.76),(1,.95,.87)])
PEM=ton([.05,.17,.29,.40,.51,.64,.80],[(.55,.34,.50),(.65,.42,.57),(.76,.52,.65),(.87,.63,.73),(.95,.74,.79),(.99,.86,.86),(1,.965,.94)])
LIL=ton([.02,.12,.24,.36,.50,.66,.85],[(.68,.52,.70),(.75,.57,.74),(.84,.65,.78),(.915,.73,.82),(.965,.82,.86),(.995,.91,.91),(1,.97,.95)])
_B=[None]
def hac(tn,ters=False,**u):
    if _B[0] is None: _B[0]=Bulut(W,H)
    a=_B[0].kare(**u); a=a[::-1] if ters else a
    A_=np.clip(a[...,3:],0,1); l=((a[...,0]*.4+a[...,1]*.35+a[...,2]*.25)/np.maximum(A_[...,0],.03)); c=np.stack([np.interp(l,tn[0],tn[1][:,k]) for k in range(3)],-1).astype('f4'); return np.dstack([c,A_])
FOV=1.02; PX=FOV/1080
def ince(g,cx,cy,s,r,guc,ayna=False,dy=0.): # arkadaki ince bulut (fotoğraf 4MT2, CC0)
    A_=_ince(); h,w=A_.shape; k=w/(s*W); sx=-k if ayna else k; l=cv2.warpAffine(A_,np.float32([[1/sx,0,W/2-cx*w/sx+g*.03*Q],[0,1/k,H/2-cy*h/k+dy*Q]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); return r+(l[...,None])*np.array([1.,.86,.72],'f4')*guc
@lru_cache(None)
def _ince(): a=cv2.imread('../varlik/gok/s/4MT2FRBJ88.jpg').astype('f4')/255; w=min(a.shape[1],int(W*1.5)); a=cv2.resize(a,(w,w*2//3),interpolation=cv2.INTER_AREA)[:int(w*.30)].mean(-1); return cv2.GaussianBlur(a-cv2.GaussianBlur(a,(0,0),w/9),(0,0),w/1400)
# ---- A: kule gökyüzü (çözülmüş kameranın dönüşüyle, tavan bulutları)
u8=(xx-W/2+.5)/FO; v8=-(yy-H/2+.5)/FO
_DN=json.load(open('../ref/olcum/don8.json')); TT=lambda g:float(np.interp(g,_DN['f'],_DN['v'],right=0.))  # gökyüzünün tepe etrafında dönüşü (donme8b.py)
def donus(g):
    i=int(np.floor(g)); q=g-i; i=min(max(i,1555),1709); M=np.array(KM[i]['M'])*(1-q)+np.array(KM[min(i+1,1710)]['M'])*q; M=M/np.linalg.norm(M,axis=1)[:,None]; t=TT(g); c_,s_=np.cos(t),np.sin(t); return M@np.array([[c_,-s_,0],[s_,c_,0],[0,0,1]])
def duzlem(n): # bulut tavanının normaline göre eksenler (satır: x, y(=-n), z)
    n=np.array(n,float); n/=np.linalg.norm(n); a=np.array([1.,0,0])-n[0]*n; a/=np.linalg.norm(a); b=np.cross(n,a); return np.stack([a,-n,b])
P1,P2=duzlem([0,-.50,.86]),duzlem([-.80,.35,-.60])
_KR=[None]
def kure(M,P,az,ad=1): # 360 derece gerçek gökyüzü (Poly Haven, CC0; ton: varlik/gok/ph/ton.py)
    if _KR[0] is None: _KR[0]=cv2.imread('../varlik/gok/ph/'+('k16.png' if W>2600 else 'k8.png')); _KR[0]=np.concatenate([_KR[0],_KR[0][:,:64]],1)
    T=_KR[0]; h_,w_=T.shape[0],T.shape[1]-64; R=(P@M.T).astype('f4'); uu,vv=(u8,v8) if ad==1 else (u8[::ad,::ad],v8[::ad,::ad]); d=[uu*R[k,0]+vv*R[k,1]+R[k,2] for k in range(3)]; n=np.sqrt(d[0]**2+d[1]**2+d[2]**2)
    u=((np.arctan2(d[0],d[2])/(2*np.pi)+az)%1.)*w_; v=np.arccos(np.clip(-d[1]/n,-1,1))/np.pi*(w_/2); v=np.where(v>.467*w_/2,.934*w_/2-v,v); v=np.abs(v); return cv2.remap(T,u.astype('f4'),np.minimum(v,h_-2).astype('f4'),cv2.INTER_CUBIC if W>2600 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,::-1].astype('f4')/255
AZ=[.30,.10]
def _p3():
    c=donus(1691.6).T@np.array([0,0,1.]); c/=np.linalg.norm(c); a=np.cross(c,[0.,0,1]); a/=np.linalg.norm(a); r2=np.cross(a,-c); P=np.stack([a,-c,r2]); return P if np.linalg.det(P)*np.linalg.det(P1)>0 else np.stack([-a,-c,r2])
P3=_p3()
def A(f):
    n=(1 if abs(TT(f+.5)-TT(f-.5))<.012 else 5) if f<1640 else 5 if f<1686 else 11; yay=.75 if f<1697 else .4; r=0; y_=ss(1682,1686,f)
    for j in range(n):
        g=f+(j/n-.4)*(0 if n==1 else yay); M=donus(g); c=0
        if y_<1: c=c+kure(M,P1,AZ[0]+(g-1555)*2e-5)*(1-y_)
        if y_>0: c=c+kure(M,P3,AZ[1])*y_
        r=r+c
    r=r/n; r=yum(r.astype('f4'),(.7 if n==1 else 1.6)*Q); r=r*.95+np.array([.95,.76,.83])*.05; p=(ss(250,1080,YY)*.24)[...,None]; r=r*(1-p)+np.array([.955,.71,.80])*p; return np.clip(r,0,1)
# ---- B: savrulma ve dalış (pembe8.py)
import pembe8
G2=np.array([[1.,0,0],[0,-.97,.243],[0,-.243,-.97]])  # 1722 bakışı: sağ, yukarı, ileri ; gök tepesi yukarıda
def gok2(x,y,ad=1): # panorama, ölçülen kayma kadar döner
    a=-x/1500.; b=np.clip(-y/1500.,-.4,.5); ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b); L=np.array([[ca,0,-sa],[0,1,0],[sa,0,ca]]); d=0
    # yerel eksen: x sağ, y yukarı, z ileri; eğim .52 rad yukarı bakış
    e=.50-b; E=np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])@np.eye(3); M=np.stack([np.array([ca,0,-sa]),np.array([-np.sin(e)*sa,np.cos(e),-np.sin(e)*ca]),np.array([np.cos(e)*sa,np.sin(e),np.cos(e)*ca])]); c=kure(M,np.array([[1.,0,0],[0,-1,0],[0,0,1]]),AZ[2],ad); t=ss(200,900,YY[::ad,::ad]-y)[...,None]*.5; c=(c*(1-t)+np.array([.965,.74,.82],'f4')*t).astype('f4'); return c if ad==1 else cv2.resize(c,(W,H),interpolation=cv2.INTER_CUBIC)
AZ.append(.86)
B=lambda f:pembe8.kare(f,W,gok2)
# ---- C: sis
def sis(f):
    a=0
    for (t,cx,cy,sc,ay,hz) in ((70,.4,.4,1.5,False,9.),(140,.6,.5,2.2,True,14.)):
        L=kat(t,'l',cx,cy+(f-1760)*hz/1080/sc,sc,ay); a=a+yum(L[...,:3],34*Q if sc<2 else 20*Q)
    a=a/2; l=a.mean(-1,keepdims=True); k=np.clip((l-.72)*3.4+.42,0,1); r=np.array([.33,.225,.35])*(1-k)+np.array([.70,.46,.585])*k; return pembe8.sis(f,W,r,yum)
# ---- D: gün batımı bulut denizi (deniz8.py)
import deniz8
D=lambda f:deniz8.kare(f,W)
def isin(r,f): # sis içindeki ışık sütunu
    g=pcl(f,[1745,1749,1753,1757,1762,1768,1774,1780,1784],[0,.35,.9,1,1,.92,.62,.18,0]); 
    if g<=0: return r
    cx=1022; yb=pcl(f,[1745,1750,1755,1760,1765,1770,1775,1784],[700,760,775,720,640,610,540,430]); d=np.hypot((X-cx)/270,(np.maximum(YY-yb*.45,0))/(yb*.62)); e=np.exp(-(d**2.6))[...,None]; h=np.exp(-((X-cx)/500)**2-(np.maximum(YY-yb*.8,0)/(yb*.55))**2)[...,None]
    r=r*(1-.74*h*g)+np.array([.88,.40,.68])*.74*h*g; r=r*(1-.80*e*g)+np.array([.82,.50,.86])*.80*e*g
    yk=pcl(f,[1745,1750,1755,1760,1765,1770,1775,1784],[420,560,560,400,330,280,220,100]); c=np.exp(-((X-cx)/(64*(1-.55*np.clip(YY/yk,0,1)))) **2)*(1-ss(.35,1.05,YY/yk)); c=cv2.GaussianBlur(c.astype('f4'),(0,0),10*Q)[...,None]*g*pcl(f,[1755,1765,1775,1782],[.95,.62,.45,.2]); return r*(1-c)+np.array([.97,.86,.88])*c
def sinir(f): # sisin alt kenarı: 1 = sis
    y=pcl(f,[1758,1762,1766,1770,1775,1780,1786,1792,1798,1805,1812,1820],[1330,1190,1050,900,680,560,430,300,170,60,-70,-260]); n=kat(110,'l',.5,.2+(1790-f)*.004,1.3)[...,3]; n=yum(n,16*Q)
    n2=yum(kat(40,'l',.3,.5+(1790-f)*.006,2.2,True)[...,3],9*Q); Z_=YY+(n-.5)*110+(n2-.5)*150-55*np.sin(X/520-.4); return 1-ss(y-150,y+130,Z_),1-ss(y-60,y+380,Z_)
def kare(f):
    if f<=1698: return A(f)
    if f<1703: q=ss(1698,1703,f); return A(1698)*(1-q)+B(f)*q
    if f<1746: return B(f)
    if f<1757: q=ss(1747,1757,f); r=B(f)*(1-q)+(sis(f)*(.0+pcl(f,[1746,1756],[1.35,1.0])))*q; return isin(r,f)
    if f>=1820: return D(f)
    S=isin(sis(f),f)
    if f<1758: return S
    if f<1820: m,m2=sinir(f); m=m[...,None]; d=D(f); k=(m2[...,None]*(1-m)**.5)*pcl(f,[1758,1775,1785,1795],[.85,.75,.35,0]); d=d*(1-.55*k)+d*np.array([1.05,.42,.80])*.55*k+np.array([.10,0,.03])*k; return d*(1-m)+S*m
    return D(f)
if __name__=='__main__':
    KA=[]
    for s in sys.argv[2:]:
        if '-' in s: x,_,st=s.partition('/'); p,q=map(int,x.split('-')); KA+=list(range(p,q+1,int(st or 1)))
        else: KA.append(int(s))
    t0=time.time()
    for f in KA:
        a=np.clip(kare(f),0,1); a=a+(np.random.RandomState(f).rand(H,W,1).astype('f4')-.5)/255*1.2; cv2.imwrite(f'{OUT}/{f:05d}.jpg',(np.clip(a,0,1)[...,::-1]*255+.5).astype('u1'),[1,94])
        if 1758<=f<1820: os.makedirs(f'../cikti/plaka/s08m_{W}',exist_ok=True); cv2.imwrite(f'../cikti/plaka/s08m_{W}/{f:05d}.jpg',cv2.resize((sinir(f)[0]*255).astype('u1'),(960,540),interpolation=cv2.INTER_AREA),[1,95])
    print(len(KA),'kare',round((time.time()-t0)/len(KA),2),'sn/kare')
