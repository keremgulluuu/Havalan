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
# ---- A: kule gökyüzü (kameranın dönüşüyle)
def renkA(r,al=None): # pastel pembe bulut, lavanta boşluk
    l=r.mean(-1); l=.765+(l-.765)*1.32; X_=[.52,.66,.75,.84,.93,1.03]; C_=[(.715,.575,.725),(.785,.625,.755),(.865,.69,.785),(.935,.775,.835),(.985,.885,.905),(1,.965,.955)]; c=np.stack([np.interp(l,X_,[q[k] for q in C_]) for k in range(3)],-1)
    if al is not None: m=np.stack([np.interp(l,[.55,.72,.9,1.02],[q[k] for q in [(.69,.625,.80),(.775,.695,.845),(.885,.80,.89),(1,.95,.95)]]) for k in range(3)],-1); c=m*(1-al)+c*al
    return c.astype('f4')
@lru_cache(None)
def gokA():
    TH=int(SH*2.37)+2; R_=np.zeros((TH,SW,4),'f4'); ys=np.arange(TH)[:,None,None]
    for i,(fr,fl,y0) in enumerate(((196,False,1.36),(100,True,.68),(58,False,0.))):
        a=der(fr,'l'); a=a[:,::-1] if fl else a; y=int(y0*SH); f_=np.ones((SH,1,1),'f4'); w=int(SH*.36)
        if i>0: f_[-w:]=1-ss(0,1,np.arange(w)/w)[:,None,None]
        R_[y:y+SH]=(R_[y:y+SH]*(1-f_)+a*f_)[:TH-y]
    b=der(130,'l')[::-1]; b=cv2.resize(b,(SW,TH)); al=b[...,3:]*.55*ss(.25,.8,np.abs(np.linspace(-1,1,SW)))[None,:,None]; rgb=R_[...,:3]*(1-al)+b[...,:3]*al; A_=np.maximum(R_[...,3:],al)
    l=cv2.GaussianBlur(rgb,(0,0),SW/900); r=renkA(l,A_); return np.hstack([r,r[:,::-1]]).astype('f4')
u8=(xx-W/2+.5)/FO; v8=-(yy-H/2+.5)/FO
def A(f):
    r=0; n=1 if f<1640 else 9
    for j in range(n):
        g=f+(j/n-.4)*(.0 if n==1 else .8); i=int(np.floor(g)); q=g-i;  i=min(max(i,1555),1709); a,b=KM[i],KM[min(i+1,1710)]; M=np.array(a['M'])*(1-q)+np.array(b['M'])*q; M/=np.linalg.norm(M,axis=1)[:,None]
        k=.50; M0=np.array(KM[1640]['M'])
        d=u8[...,None]*M[0]+v8[...,None]*M[1]+M[2]; d/=np.linalg.norm(d,axis=-1,keepdims=True); den=1+d[...,2]; z=1-.00055*(g-1555); px=2*d[...,0]/den*z; py=2*d[...,1]/den*z
        s=SW*.60; mx=(px*s+SW*.56+ (g-1555)*.00010*SW)%(2*SW); my=np.clip(-py*s+SH*1.52+(g-1555)*.00022*SW,0,SH*2.36-2); r=r+cv2.remap(gokA(),mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    r=r/n; r=yum(r,(1.1 if n==1 else 2.4)*Q); return np.clip(r,0,1)
# ---- B: pembe küme bulutları
def B(f):
    dy=kf(f,[[1700,640],[1718,0,(.12,.7,.3,1)]])*-1 if f<1718 else 0
    dy=pcl(f,[1700,1703,1706,1709,1712,1716,1722,1735,1740,1745,1747,1750,1754,1760],[-760,-560,-330,-150,-60,-16,0,6,70,330,460,690,1050,1700]); s=pcl(f,[1700,1722,1735,1740,1745,1750,1760],[1.0,1.0,1.012,1.05,1.16,1.34,1.7]); t=(f-1700)*.10
    h=abs(pcl(f+.5,[1700,1703,1706,1709,1712,1716,1722,1735,1740,1745,1747,1750,1754,1760],[-760,-560,-330,-150,-60,-16,0,6,70,330,460,690,1050,1700])-pcl(f-.5,[1700,1703,1706,1709,1712,1716,1722,1735,1740,1745,1747,1750,1754,1760],[-760,-560,-330,-150,-60,-16,0,6,70,330,460,690,1050,1700]))
    def K(t,cx,cy,sc,p,ay=False): # p derinlik çarpanı
        q=1+(s-1)*p; return kat(t,'l',cx,cy+dy*p/1080/(sc*q)*1.0,sc*q,ay)
    r=K(28+t*.5,.45,.30,1.25,.55)[...,:3]*.62+.38*np.array([.90,.70,.80]); r=ust(r,K(92+t*.6,.52,.34,1.15,.7,True),.75)
    g1=K(2+t,.62,.36,1.45,.9); m=ss(.32,.62,(X-900)/1500+(YY-300)/1300)[...,None]; r=ust(r,g1,m)
    L=K(196+t,.62,.62,1.35,1.); alt=ss(560,760,YY+dy*0+90*np.sin(X/300)+ -dy*.0+ (dy if dy>0 else 0)*.8)[...,None]; r=ust(r,np.dstack([L[...,:3],np.maximum(L[...,3],alt[...,0]*.96)]),ss(430,600,YY+max(dy,0))[...,None])
    N=K(150+t,.30,.86,1.75,1.25,True); r=ust(r,N,ss(760,980,YY+max(dy,0)*1.1)[...,None])
    r=renkA(r)*np.array([1.01,.985,.985]); r=yum(r.astype('f4'),1.3*Q+ (0 if f>1718 else 0))
    if h>14: k=max(3,int(h*.62*Q)|1); r=cv2.blur(r,(1,k)); r=cv2.blur(r,(1,max(3,k//2|1)))
    return np.clip(r,0,1)
# ---- C: sis
def sis(f):
    a=0
    for (t,cx,cy,sc,ay,hz) in ((70,.4,.4,1.5,False,9.),(140,.6,.5,2.2,True,14.)):
        L=kat(t,'l',cx,cy+(f-1760)*hz/1080/sc,sc,ay); a=a+yum(L[...,:3],34*Q if sc<2 else 20*Q)
    a=a/2; l=a.mean(-1,keepdims=True); k=np.clip((l-.72)*3.4+.42,0,1); r=np.array([.33,.225,.35])*(1-k)+np.array([.70,.46,.585])*k; return r
# ---- D: gün batımı bulut denizi
DEN=cv2.VideoCapture('../varlik/mixkit/16944.mp4')
@lru_cache(None)
def denh(i): # komşu karelerin ortalaması: gürültüsüz
    a=0
    for k in range(-2,3): DEN.set(1,int(i)+k*2); a=a+DEN.read()[1].astype('f4')
    a=a/5/255; a=a[330:720,170:1280]; a=cv2.resize(a,(W+W//8,int((W+W//8)*390/1110)),interpolation=cv2.INTER_CUBIC); k=cv2.GaussianBlur(a,(0,0),5*Q); a=np.clip(a+(a-k)*.9,0,1); return a.mean(-1)*.35+a[...,2]*.65
def egr(l,X,YR): return np.stack([np.interp(l,X,[q[c] for q in YR]) for c in range(3)],-1)
def D(f):
    t=(f-1760)*.085; g=(f-1760); z=1+.00016*g
    r=np.array([.60,.49,.67])*(1-ss(0,560,YY)[...,None])+np.array([.86,.63,.66])*ss(0,560,YY)[...,None]
    L=kat(6+t,'g',.60,.40,1.10*z); r=ust(r,L,.96*(1-ss(380,560,YY))[...,None]); L=kat(70+t,'g',.42,.62,1.55*z); r=ust(r,L,(.85*ss(860,500,X+YY*.6) if False else .85*(1-ss(420,900,X))*(1-ss(330,520,YY)))[...,None])
    pus=np.exp(-((YY-430)/130)**2)[...,None]*.42; r=r*(1-pus)+np.array([.97,.74,.70])*pus
    # bulut denizi
    q=120+g*.9; i=int(q); u=q-i; l=denh(i)*(1-u)+denh(i+1)*u; k=z; h0=W+W//8; ty=(392-.05*g)*Q; M=np.float32([[k,0,W/2-k*h0/2],[0,k*1.02,ty]]); l=cv2.warpAffine(l.astype('f4'),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    d=(YY-392)/690; n=l/np.interp(d,[0,.12,.3,.6,1],[.42,.30,.36,.40,.36]); n=np.clip(n,0,1.6)
    c=egr(n,[.10,.38,.62,.85,1.10,1.45],[(.42,.34,.52),(.55,.42,.59),(.68,.48,.60),(.87,.61,.63),(.985,.78,.70),(1,.93,.84)]); c=c*(1-.16*np.exp(-(d/.16)**2))[...,None]+np.array([.97,.74,.70])*(.16*np.exp(-(d/.16)**2))[...,None]
    a=ss(395,470,YY+18*np.sin(X/170))[...,None]; r=r*(1-a)+c*a
    N=kat(196+t,'g',.60,.80,1.5*z); a=(N[...,3]*ss(800,1000,YY+70*np.sin(X/300+1.2)))[...,None]*.0; r=r*(1-a)+N[...,:3]*a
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
