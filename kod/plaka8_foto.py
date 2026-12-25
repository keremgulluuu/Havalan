# 8. sahnenin gökyüzü: python plaka8.py <genişlik> <a-b/adım ...> -> cikti/plaka/s08_<w>/
import cv2,numpy as np,json,sys,os,time
from functools import lru_cache
from plaka import kf,pcl
import gok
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
# ---- fotoğraf katmanları (CC0): parlaklık+maske bir kez hazırlanır, renklenmiş 8 bit RGBA olarak tutulur
FW=min(6000,int(W*1.25)); FD='../varlik/gok/s/'
def haritala(l,X_,C_): return np.stack([np.interp(l,X_,[q[k] for q in C_]) for k in range(3)],-1).astype('f4')
PEM=([0,.22,.42,.60,.78,1.],[(.66,.44,.60),(.76,.53,.66),(.87,.64,.73),(.94,.75,.80),(.985,.87,.87),(1,.965,.94)])
GUN=([0,.20,.40,.58,.76,1.],[(.41,.34,.55),(.56,.43,.62),(.75,.53,.65),(.92,.66,.67),(1,.80,.74),(1,.94,.85)])
MAV=([0,.20,.40,.60,.80,1.],[(.44,.40,.64),(.54,.47,.69),(.67,.55,.73),(.82,.66,.74),(.95,.78,.78),(1,.92,.86)])
@lru_cache(None)
def ham_(ad): # parlaklık (yerel karşıtlığı eşitlenmiş), maske
    a=cv2.imread(FD+ad+'.jpg'); w=min(int(FW*(1.9 if ad[0]=='S' and ad[1]=='Q' else 1.25 if ad[0]=='R' else 1)),a.shape[1]); a=cv2.resize(a,(w,round(w*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA); h=a.shape[0]
    if ad=='SSZAG6QA96': # uçağı sil
        m=np.zeros(a.shape[:2],'u1'); cv2.ellipse(m,(int(.499*w),int(.507*h)),(int(.022*w),int(.030*h)),0,0,360,255,-1); k=max(1,w//900); y0,y1,x0,x1=int(.42*h),int(.60*h),int(.43*w),int(.57*w); q=cv2.resize(a[y0:y1,x0:x1],None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA); qm=cv2.resize(m[y0:y1,x0:x1],(q.shape[1],q.shape[0]))
        q=cv2.inpaint(q,(qm>20).astype('u1'),9,cv2.INPAINT_TELEA); q=cv2.resize(q,(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC); mm=cv2.GaussianBlur(m[y0:y1,x0:x1].astype('f4')/255,(0,0),w/700)[...,None]; mm=np.clip(mm*1.6,0,1); a[y0:y1,x0:x1]=(a[y0:y1,x0:x1]*(1-mm)+q*mm).astype('u1')
    f=a.astype('f4')/255; b_,g_,r_=f[...,0],f[...,1],f[...,2]; l=r_*.45+g_*.4+b_*.15
    if ad=='SSZAG6QA96': al=ss(-.20,.16,r_-b_*.86+.02)
    elif ad=='RDQXJTA2HT': al=ss(.36,.60,l)*1.
    elif ad=='SQU9IVSLEI':
        N_=900; q=cv2.resize(l,(N_,600),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),1.2); bl=cv2.resize(r_-b_,(N_,600),interpolation=cv2.INTER_AREA)
        us=np.interp(np.linspace(0,1,N_),[0,.06,.12,.18,.24,.31,.33,.42,.48,.50,.60,.70,.715,.72,.80,.88,.93,1.],[.47,.42,.44,.385,.42,.335,.25,.19,.195,.265,.23,.25,.30,.41,.40,.46,.42,.50])*600
        up=cv2.blur(np.roll(q,5,0),(1,7)); dn=cv2.blur(np.roll(q,-5,0),(1,7)); E_=(dn-up)*6-np.abs(np.arange(600)[:,None]-us[None])/26.; E_=E_.T; C_=E_.copy(); G_=np.zeros(C_.shape,int); ka=range(-7,8)
        for x in range(1,N_):
            K_=np.stack([np.roll(C_[x-1],k)-abs(k)*.045 for k in ka]); b2=K_.argmax(0); G_[x]=b2; C_[x]=E_[x]+K_[b2,np.arange(600)]
        yl=np.zeros(N_); y=int(C_[-1].argmax())
        for x in range(N_-1,-1,-1): yl[x]=y; y=min(max(y-ka[G_[x][y]],0),599)
        globals()['IZ_']=yl; yh=np.interp(np.linspace(0,1,w),np.linspace(0,1,N_),yl)/600*h; Y_=np.arange(h)[:,None]; al=ss(-.004*h,.008*h,Y_-yh[None]+(l-.72)*.02*h)
    elif ad=='W9JMAUN9DM': u=np.linspace(-1,1,w)[None]; v=np.linspace(-1,1,h)[:,None]; al=ss(-.02,.16,r_-b_)*(1-ss(.70,.98,np.abs(v)))*(1-ss(.8,1.,np.abs(u)))
    else: al=np.ones_like(l)
    u=np.linspace(0,1,w)[None]; v=np.linspace(0,1,h)[:,None]; kn=ss(0,.10,u)*ss(0,.10,1-u)*ss(0,.10,1-v)*(ss(0,.10,v) if ad!='SQU9IVSLEI' else 1)
    al=al*(kn if ad!='4MT2FRBJ88' else 1)
    s_=w/6; k=int(s_/6); q=cv2.resize(l*al,(w//k,h//k),interpolation=cv2.INTER_AREA); qa=cv2.resize(al,(w//k,h//k),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),s_/k)/(cv2.GaussianBlur(qa,(0,0),s_/k)+.02); q=cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC)
    n=l-q; sd=float(np.sqrt((n*n*al).sum()/al.sum())); n=.52+n/sd*(.215 if ad!='RDQXJTA2HT' else .235)+(l-cv2.GaussianBlur(l,(0,0),w/700))*1.0
    lb=cv2.GaussianBlur(cv2.resize(l,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),w/4/240); d_=max(1,w//4//110); rl=np.roll(lb,-d_,0)*.7+np.roll(lb,-d_,1)*.3-(np.roll(lb,d_,0)*.7+np.roll(lb,d_,1)*.3); n=n+cv2.resize(rl,(w,h),interpolation=cv2.INTER_CUBIC)*(1.1 if ad!='4MT2FRBJ88' else .3)
    ka2=np.clip(al/np.maximum(kn,.02),0,1); n=n*ka2+(1-ka2)*np.maximum(n,.56); return n.astype('f4'),al.astype('f4')
@lru_cache(None)
def kes(ad,tur,par=0.,mas=True):
    n,al=ham_(ad); c=haritala(np.clip(n+par,0,1),*dict(P=PEM,G=GUN,M=MAV)[tur]); al=al if mas else np.ones_like(al); return (np.dstack([c,al])*255+.5).astype('u1')
AK1=cv2.GaussianBlur(np.random.RandomState(4).rand(34,60,2).astype('f4')-.5,(0,0),2.2); AK1/=AK1.std(); AK1=cv2.resize(AK1,(W,H),interpolation=cv2.INTER_CUBIC)
AK2=cv2.GaussianBlur(np.random.RandomState(9).rand(68,120,2).astype('f4')-.5,(0,0),1.8); AK2/=AK2.std(); AK2=cv2.resize(AK2,(W,H),interpolation=cv2.INTER_CUBIC)
def foto(ad,tur,cx,cy,s,g=0.,par=0.,ayna=False,ak=1.,mas=True,dx=0.,dy=0.,don=0.): # cx,cy kaynağın (0..1) ekran ortasına gelen noktası; s ekran genişliği katı
    A_=kes(ad,tur,par,mas); h,w=A_.shape[:2]; k=w/(s*W); sx=-k if ayna else k; c_,s_=np.cos(don),np.sin(don); X0=xx-W/2-dx*Q; Y0=yy-H/2-dy*Q; X1=X0*c_-Y0*s_; Y1=X0*s_+Y0*c_; am=ak*Q*g
    mx=X1*sx+cx*w+(AK1[...,0]*.040+AK2[...,0]*.016)*am*k; my=Y1*k+cy*h+(AK1[...,1]*.032+AK2[...,1]*.014)*am*k
    if k>1.35: k2=1/k*1.15; q=_kucuk(ad,tur,par,mas,round(k,2)); r=cv2.remap(q,(mx*q.shape[1]/w).astype('f4'),(my*q.shape[0]/h).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    else: r=cv2.remap(A_,mx.astype('f4'),my.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    return r.astype('f4')/255
@lru_cache(24)
def _kucuk(ad,tur,par,mas,k): a=kes(ad,tur,par,mas); return cv2.resize(a,(int(a.shape[1]/k*1.15),int(a.shape[0]/k*1.15)),interpolation=cv2.INTER_AREA)
def maske(L,m): L=L.copy(); L[...,3]*=m; return L
# ---- A: kule gökyüzü (kameranın dönüşüyle)
def renkA(r,al=None): # pastel pembe bulut, lavanta boşluk
    l=r.mean(-1); l=.765+(l-.765)*1.32; X_=[.52,.66,.75,.84,.93,1.03]; C_=[(.715,.575,.725),(.785,.625,.755),(.865,.69,.785),(.935,.775,.835),(.985,.885,.905),(1,.965,.955)]; c=np.stack([np.interp(l,X_,[q[k] for q in C_]) for k in range(3)],-1)
    if al is not None: m=np.stack([np.interp(l,[.55,.72,.9,1.02],[q[k] for q in [(.69,.625,.80),(.775,.695,.845),(.885,.80,.89),(1,.95,.95)]]) for k in range(3)],-1); c=m*(1-al)+c*al
    return c.astype('f4')
@lru_cache(None)
def gokA():
    TH=int(SH*2.37)+2; T_=np.zeros((TH,SW*2,3),'f4'); v=np.linspace(0,1,TH)[:,None,None]; T_[:]=np.array([.735,.655,.825])*(1-v)+np.array([.80,.665,.80])*v
    n=cv2.GaussianBlur(np.random.RandomState(2).rand(24,40,1).astype('f4'),(0,0),2.); n=(n-n.mean())/n.std(); n=cv2.resize(n,(SW*2,TH),interpolation=cv2.INTER_CUBIC)[...,None]; T_+=n*np.array([.030,.018,.012])
    def koy(ad,x0,y0,w,ay,ters,g=1.,par=0.):
        a=kes(ad,'P',par); hh=int(w*a.shape[0]/a.shape[1]); a=cv2.resize(a,(int(w),hh),interpolation=cv2.INTER_AREA if w<a.shape[1] else cv2.INTER_CUBIC).astype('f4')/255; a=a[:,::-1] if ay else a; a=a[::-1] if ters else a
        u=np.linspace(0,1,a.shape[1])[None]; z=np.linspace(0,1,hh)[:,None]; m=ss(0,.12,u)*ss(0,.12,1-u)*ss(0,.12,z)*ss(0,.12,1-z); x0=int(x0); y0=int(y0)
        for ox in (0,-SW*2,SW*2):
            X0,X1=max(0,x0+ox),min(SW*2,x0+ox+a.shape[1]); Y0,Y1=max(0,y0),min(TH,y0+hh)
            if X1<=X0 or Y1<=Y0: continue
            b=a[Y0-y0:Y1-y0,X0-x0-ox:X1-x0-ox]; al=(b[...,3]*m[Y0-y0:Y1-y0,X0-x0-ox:X1-x0-ox]*g)[...,None]; T_[Y0:Y1,X0:X1]=T_[Y0:Y1,X0:X1]*(1-al)+b[...,:3]*al
    S_='SSZAG6QA96'; q=SW*.86
    for r_ in range(5):
        for c_ in range(3): koy(S_,(c_*.68+(.34 if r_%2 else 0)-.2)*SW,(r_*.50-.12)*SH,q*(.86+.16*((r_*7+c_*3)%5)/5),(r_+c_)%2==1,(r_*3+c_)%4==2,.88,.0)
    return np.clip(T_,0,1)
@lru_cache(None)
def gokAy(): return cv2.GaussianBlur(gokA(),(0,0),5*Q)
u8=(xx-W/2+.5)/FO; v8=-(yy-H/2+.5)/FO
def A(f):
    r=0; n=1 if f<1640 else 9 if f<1690 else 15; yay=.8 if f<1690 else .5
    for j in range(n):
        g=f+(j/n-.4)*(.0 if n==1 else yay); i=int(np.floor(g)); q=g-i;  i=min(max(i,1555),1709); a,b=KM[i],KM[min(i+1,1710)]; M=np.array(a['M'])*(1-q)+np.array(b['M'])*q; M/=np.linalg.norm(M,axis=1)[:,None]
        k=.50; M0=np.array(KM[1640]['M'])
        d=u8[...,None]*M[0]+v8[...,None]*M[1]+M[2]; d/=np.linalg.norm(d,axis=-1,keepdims=True); den=1+d[...,2]; z=1-.00055*(g-1555); px=2*d[...,0]/den*z; py=2*d[...,1]/den*z
        s=SW*.60; mx=(px*s+SW*.56+ (g-1555)*.00010*SW)%(2*SW); my=np.clip(-py*s+SH*1.52+(g-1555)*.00022*SW,0,SH*2.36-2); r=r+cv2.remap(gokA() if n<15 else gokAy(),mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    r=r/n; r=yum(r,(.7 if n==1 else 2.2)*Q); p_=ss(300,1080,YY)[...,None]*.20; r=r*(1-p_)+np.array([.965,.715,.80])*p_; return np.clip(r,0,1)
# ---- B: pembe küme bulutları
def B(f):
    dy=kf(f,[[1700,640],[1718,0,(.12,.7,.3,1)]])*-1 if f<1718 else 0
    dy=pcl(f,[1700,1703,1706,1709,1712,1716,1722,1735,1740,1745,1747,1750,1754,1760],[-760,-560,-330,-150,-60,-16,0,6,70,330,460,690,1050,1700]); s=pcl(f,[1700,1722,1735,1740,1745,1750,1760],[1.0,1.0,1.012,1.05,1.16,1.34,1.7]); t=(f-1700)*.10
    h=abs(pcl(f+.5,[1700,1703,1706,1709,1712,1716,1722,1735,1740,1745,1747,1750,1754,1760],[-760,-560,-330,-150,-60,-16,0,6,70,330,460,690,1050,1700])-pcl(f-.5,[1700,1703,1706,1709,1712,1716,1722,1735,1740,1745,1747,1750,1754,1760],[-760,-560,-330,-150,-60,-16,0,6,70,330,460,690,1050,1700]))
    g=f-1700; K=lambda ad,cx,cy,sc,p,par=0.,ay=False,mas=True,don=0.: foto(ad,'P',cx,cy,sc*(1+(s-1)*p),g,par,ay,1.3,mas,0,dy*p,don)
    r=K('4MT2FRBJ88',.50,.30,1.9,.45,-.10,True,False)[...,:3]*.70+.30*np.array([.80,.64,.78]); r=ust(r,foto('SSZAG6QA96','P',.40,.32,1.15*(1+(s-1)*.62),g,.10,False,1.3,True,-330,-330+dy*.62),.92)
    p=ss(200,620,YY-dy*.8)[...,None]*.45; r=r*(1-p)+np.array([.86,.67,.76])*p
    r=ust(r,foto('RDQXJTA2HT','P',.62,.40,1.5*(1+(s-1)*.8),g,.0,False,1.3,True,-430,150+dy*.85),ss(470,640,YY-dy*.85+40*np.sin(X/200))[...,None])
    r=ust(r,foto('SQU9IVSLEI','P',.33,.22,2.3*s,g,.0,False,1.3,True,760,-150+dy,.0))
    r=r.astype('f4')
    if h>14: k=max(3,int(h*.62*Q)|1); r=cv2.blur(r,(1,k)); r=cv2.blur(r,(1,max(3,k//2|1)))
    return np.clip(r,0,1)
# ---- C: sis
def sis(f):
    a=0
    for (t,cx,cy,sc,ay,hz) in ((70,.4,.4,1.5,False,9.),(140,.6,.5,2.2,True,14.)):
        L=kat(t,'l',cx,cy+(f-1760)*hz/1080/sc,sc,ay); a=a+yum(L[...,:3],34*Q if sc<2 else 20*Q)
    a=a/2; l=a.mean(-1,keepdims=True); k=np.clip((l-.72)*3.4+.42,0,1); r=np.array([.33,.225,.35])*(1-k)+np.array([.70,.46,.585])*k; return r
# ---- D: gün batımı bulut denizi
def D(f):
    g=f-1760; z=1+.00016*g; v=ss(0,520,YY)[...,None]
    r=np.array([.47,.46,.70])*(1-v)+np.array([.84,.66,.76])*v; w=foto('4MT2FRBJ88','M',.62,.20,1.35*z,g,-.10,False,1.,False)[...,:3]; r=r*.45+w*.55
    r=ust(r,foto('SSZAG6QA96','G',.60,.40,1.15*z,g,.04,True,1.2,dx=-g*.07,dy=-60),(.85-.85*ss(300,470,YY))[...,None])
    r=ust(r,foto('W9JMAUN9DM','G',.50,.50,.86*z,g,.03,False,1.2,dx=-880+g*.10,dy=-330)); r=ust(r,foto('W9JMAUN9DM','G',.50,.50,.90*z,g,.02,True,1.2,dx=930-g*.12,dy=-370,don=.3))
    p=np.exp(-((YY-440)/95)**2)[...,None]*.55; r=r*(1-p)+np.array([.95,.735,.76])*p
    r=ust(r,foto('SQU9IVSLEI','G',.52,.33,.62*z,g,.03,False,1.,dx=-560+g*.05,dy=-30)); r=ust(r,foto('SQU9IVSLEI','G',.52,.33,.66*z,g,.02,True,1.,dx=610-g*.05,dy=-20))
    p=(np.exp(-((YY-520)/80)**2)*.30)[...,None]; r=r*(1-p)+np.array([.94,.70,.75])*p
    a=foto('RDQXJTA2HT','G',.50,.36,1.16*z,g,.0,False,1.2,False,dx=g*.06,dy=330); r=ust(r,a,ss(455,640,YY+34*np.sin(X/190)+(a[...,0]-.8)*200)[...,None])
    r=ust(r,foto('SQU9IVSLEI','M',.42,.24,1.55*z*(1+.0001*g),g,.02,True,1.4,dx=-480+g*.2,dy=330),.97); r=ust(r,foto('SQU9IVSLEI','M',.60,.26,1.35*z,g,.0,False,1.4,dx=640+g*.16,dy=390),.97)
    return np.clip(r.astype('f4'),0,1)
DY=lambda f:pcl(f,[1758,1766,1775,1786,1800,1900,1915,1930,1937],[-60,-34,-17,-7,0,2,5,16,30])
def kay(r,f): return cv2.warpAffine(r,np.float32([[1.035,0,-.0175*W],[0,1.06,-.03*H+DY(f)*Q]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def isin(r,f): # sis içindeki ışık sütunu
    g=pcl(f,[1745,1749,1753,1757,1762,1768,1774,1780,1784],[0,.35,.9,1,1,.92,.62,.18,0]); 
    if g<=0: return r
    cx=1022; yb=pcl(f,[1745,1750,1755,1760,1765,1770,1775,1784],[700,760,775,720,640,610,540,430]); d=np.hypot((X-cx)/235,(np.maximum(YY-yb*.45,0))/(yb*.62)); e=np.exp(-(d**2.6))[...,None]; h=np.exp(-((X-cx)/500)**2-(np.maximum(YY-yb*.8,0)/(yb*.55))**2)[...,None]
    r=r*(1-.74*h*g)+np.array([.88,.40,.68])*.74*h*g; r=r*(1-.80*e*g)+np.array([.82,.50,.86])*.80*e*g
    yk=pcl(f,[1745,1750,1755,1760,1765,1770,1775,1784],[420,560,560,400,330,280,220,100]); c=np.exp(-((X-cx)/(44*(1-.55*np.clip(YY/yk,0,1)))) **2)*(1-ss(.35,1.05,YY/yk)); c=cv2.GaussianBlur(c.astype('f4'),(0,0),10*Q)[...,None]*g*pcl(f,[1755,1765,1775,1782],[.95,.62,.45,.2]); return r*(1-c)+np.array([.97,.86,.88])*c
def sinir(f): # sisin alt kenarı: 1 = sis
    y=pcl(f,[1758,1762,1766,1770,1775,1780,1786,1792,1798,1805,1812,1820],[1330,1190,1050,900,680,560,430,300,170,60,-70,-260]); n=kat(110,'l',.5,.2+(1790-f)*.004,1.3)[...,3]; n=yum(n,16*Q)
    n2=yum(kat(40,'l',.3,.5+(1790-f)*.006,2.2,True)[...,3],9*Q); Z_=YY+(n-.5)*150+(n2-.5)*230+60*np.sin(X/420+.8); return 1-ss(y-190,y+170,Z_),1-ss(y-60,y+380,Z_)
def kare(f):
    if f<=1699: return A(f if f<=1697 else 1697+(f-1697)*.4)
    if f<1707: q=ss(1699,1706.5,f); return A(1697+(f-1697)*.4)*(1-q)+B(f)*q
    if f<1746: return B(f)
    if f<1757: q=ss(1745,1756,f); r=B(f)*(1-q)+(sis(f)*(.0+pcl(f,[1746,1756],[1.35,1.0])))*q; return isin(r,f)
    S=isin(sis(f),f)
    if f<1758: return S
    if f<1820: m,m2=sinir(f); m=m[...,None]; d=kay(D(f),f); k=(m2[...,None]*(1-m)**.5)*pcl(f,[1758,1775,1785,1795],[.85,.75,.35,0]); d=d*(1-.55*k)+d*np.array([1.05,.42,.80])*.55*k+np.array([.10,0,.03])*k; return d*(1-m)+S*m
    return kay(D(f),f)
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
