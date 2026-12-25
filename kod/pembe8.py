# kılıç ucundan sonraki savrulma + buluta dalış (1699-1757): ölçülen kamera yolu (pan8.py) + fotoğraf katmanları
import cv2,numpy as np,json
from deniz8 import kaynak,kucuk,ss
_P=json.load(open('../ref/olcum/pan8.json')); _t=np.arange(1690,1766,.1); _a=np.array(_P)
def _yol(k):
    x=np.interp(_t,_a[:,0]-.35,_a[:,k]); e=_a[-1,k]+(_t-_a[-1,0])*(-62. if k==2 else 0); x=np.where(_t>_a[-1,0]-.35,e,x); g=np.exp(-(np.arange(-40,41)/13.)**2); g/=g.sum(); return np.convolve(np.pad(x,40,'edge'),g,'valid')
_X,_Y=_yol(1),_yol(2); _X-=np.interp(1722,_t,_X); _Y-=np.interp(1722,_t,_Y)
PX=lambda f:float(np.interp(f,_t,_X)); PY=lambda f:float(np.interp(f,_t,_Y))
P_=(.93,.73,.80); M_=(.74,.54,.67)
# ad, kırpım, ayna, cx, üst y, genişlik, _, renk, pus, alt erime   (1722. karenin ekran koordinatı)
K=[
 ('kumep',(.24,.14,1,.80),False,2130,70,2100,0,(1,.96,.98),(P_,.14),.45),
 ('uzakp',(0,.10,1,.80),True ,-900,380,2600,0,(1,.96,.98),(P_,.22),.40),
 ('uzakp',(0,.12,1,.80),False,980,500,2500,0,(1,.97,.98),(P_,.14),.40),
 ('tepep',(0,.05,.2785,.86),False,-60,640,1000,0,(1,.96,.97),(P_,.10),.40),
 ('uzakp',(0,.12,1,.85),True ,1750,680,2500,0,(.99,.93,.96),(P_,.08),.40),
 ('kumep',(.24,.14,1,.80),True ,250,900,2300,0,(.97,.90,.94),(P_,.05),.35),
 ('uzakp',(0,.12,1,1),False,1350,1130,3000,0,(.93,.85,.90),(M_,.08),.35),
 ('kumep',(.24,.14,1,.80),False,1250,1420,2700,0,(.89,.80,.87),(M_,.15),.35),
 ('uzakp',(0,.12,1,1),True ,700,1700,3400,0,(.82,.72,.81),(M_,.22),.10),
]
PX_=[0,.14,.28,.42,.56,.70,.84,1]; PC_=np.array([(.55,.38,.52),(.66,.45,.58),(.765,.53,.645),(.85,.615,.705),(.915,.705,.765),(.96,.79,.825),(.99,.885,.885),(1,.97,.945)])
ISIK={}
def isikli(ad,kr,ay,alt):
    k=(ad,kr,ay,alt)
    if k in ISIK: return ISIK[k]
    a=kaynak(ad,kr,ay,0,alt); w=2400; h=a.shape[0]*w//a.shape[1]; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC)
    al=np.clip(a[...,3],0,1); l=(a[...,:3]@np.array([.45,.4,.15],'f4')); g=lambda q,s:cv2.resize(cv2.GaussianBlur(cv2.resize(q,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),s/4),(w,h),interpolation=cv2.INTER_CUBIC)
    l0=l/np.maximum(al,.04); n=lambda s:g(l,s)/(g(al,s)+.02); d=(l0-n(150))*al; ince=(l0-n(26))*al
    # yukarıdan gelen ışık: her sütunda bulut tepesinden uzaklık + orta ölçek kabartı
    der=np.cumsum(al,0)/h; der=g(der.astype('f4'),30); kab=n(34); kab=(np.roll(kab,-46,0)-np.roll(kab,30,0)); 
    v=.70-.62*ss(.0,.36,der)+d*1.5+ince*.8-np.clip(kab,-.25,.25)*.35
    al2=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3)),iterations=2),(0,0),5)
    kenar=np.clip(1-g(al,40),0,1); v=v+kenar*.30
    rgb=np.stack([np.interp(v,PX_,PC_[:,q]) for q in range(3)],-1); r=np.dstack([rgb*al2[...,None],al2]).astype('f4'); ISIK[k]=r; return r
KUC={}
def isikliK(*k):
    if k not in KUC: a=isikli(*k); KUC[k]=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
    return KUC[k]
def kare(f,W,gok,n=None):
    H=W*9//16; Q=W/1920; v=np.hypot(PX(f+.5)-PX(f-.5),PY(f+.5)-PY(f-.5)); n=n or int(np.clip(v/7,1,17)); T=0
    for j in range(n):
        e=f+((j+.5)/n-.5)*(.62 if n>1 else 0); x,y=PX(e),PY(e); r=gok(x,y,2 if W>2600 and n>3 else 1); z=1.0
        for ad,kr,ay,cx,uy,gen,_,cr,(pr,po),alt in K:
            k0=gen*Q; X0=(cx+x)*Q-k0/2; yk=(uy+y)/1080; cr=np.array(cr,'f4')*(1-.10*np.clip(yk,0,1.2)); 
            if X0>W or X0+k0<0: continue
            Y0=(uy+y)*Q
            if Y0>H: continue
            a=isikli(ad,kr,ay,alt); k=k0/a.shape[1]
            if Y0+a.shape[0]*k<0: continue
            if k<.6: a=isikliK(ad,kr,ay,alt); k=k0/a.shape[1]
            L=cv2.warpAffine(a,np.float32([[k,0,X0],[0,k,Y0]]),(W,H),flags=cv2.INTER_LINEAR if n>1 or k<1 else cv2.INTER_CUBIC); A=np.clip(L[...,3:],0,1); r=r*(1-A)+(L[...,:3]*np.array(cr,'f4'))*(1-po)+np.array(pr,'f4')*po*A
        T=T+r
    return np.clip((T/n).astype('f4'),0,1)

# sis içi: aynı bulutlar, çok yakın ve netsiz; dalış yavaşlarken yukarı akar
_st=np.arange(1744,1812,.1); _sv=np.interp(_st,[1744,1752,1757,1763,1770,1780,1812],[86,74,58,38,24,15,9]); _sy=np.cumsum(_sv)*.1
def sis(f,W,r,yum):
    H=W*9//16; Q=W/1920; y=-float(np.interp(f,_st,_sy)); r=np.asarray(r,'f4')
    for (ad,kr,ay,cx,uy,gen,hz,bl,koy,sv) in (('uzakp',(0,.12,1,.85),False,700,980,3600,.62,15,.62,.62),('kumep',(.24,.14,1,.80),True,1250,1150,3000,.86,20,.70,.55),('uzakp',(0,.12,1,.85),True,1150,2150,3900,.90,26,.55,.62),('kumep',(.24,.14,1,.80),False,820,2500,3300,1.1,30,.50,.5)):
        a=isikliK(ad,kr,ay,.45); k=gen*Q/a.shape[1]; L=cv2.warpAffine(a,np.float32([[k,0,cx*Q-gen*Q/2],[0,k,(uy+y*hz)*Q]]),(W,H),flags=cv2.INTER_LINEAR); L=yum(L,bl*Q); A=np.clip(L[...,3:],0,1)*sv; c=L[...,:3]/np.maximum(L[...,3:],1e-3); m=np.clip((c.mean(-1,keepdims=True)-.55)*1.75,0,1)
        c=np.array([.37,.25,.375],'f4')*(1-m)+np.array([.86,.56,.68],'f4')*m*(.55+koy*.6); r=r*(1-A)+c*A
    return r
