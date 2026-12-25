# gün batımı bulut denizi: fotoğraf katmanları (CC0) + ölçülen kamera. kare(f,W) -> rgb float
import cv2,numpy as np
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
pcv=lambda f,X,Y:PchipInterpolator(X,Y)(np.clip(f,X[0],X[-1]))
_F=np.arange(1757,1939); _V=pcv(_F,[1757,1790,1800,1812,1824,1836,1846,1856,1866,1876,1884,1938],[8.2,8.8,8.8,8.1,7.1,6.0,5.1,3.6,1.8,.55,.06,.05]); _Y=np.cumsum(_V); _Y=_Y-_Y[1884-1757]
DY=lambda f:float(np.interp(f,_F,_Y))
_L=pcv(_F,[1757,1788,1803,1812,1824,1836,1848,1860,1872,1938],[.026,.026,.026,.019,.0145,.0065,.0028,.0008,0,0]); _L=np.cumsum(_L[::-1])[::-1]
AL=lambda f:float(np.exp(np.interp(f,_F,_L))-1)   # 0 = son yükseklik
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
KAT={}
def kaynak(ad,kr,ay,yum,alt):
    k=(ad,kr,ay,yum,alt)
    if k in KAT: return KAT[k]
    if ad not in KAT: KAT[ad]=cv2.imread(f'../varlik/gok/katman_{ad}.png',-1)
    a=KAT[ad]; H,W=a.shape[:2]; a=a[int(kr[1]*H):int(kr[3]*H),int(kr[0]*W):int(kr[2]*W)][:,:,[2,1,0,3]].astype('f4')/255
    if ay: a=a[:,::-1].copy()
    h,w=a.shape[:2]; y=np.linspace(0,1,h)[:,None]; x=np.linspace(0,1,w)[None]; al=a[...,3]*(1-ss(1-alt,1,y)); 
    e=.15 if ad[-1]=='p' else .07 if kr[2]==.2785 else .012; n=cv2.resize(np.random.RandomState(int(kr[0]*1e3)+7).rand(9,9).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*(.13 if ad[-1]=='p' else .05 if kr[2]==.2785 else 0)-(.13 if ad[-1]=='p' else .05 if kr[2]==.2785 else 0)
    if kr[0]>0.001 or 1: al=al*(1 if ad=='kumep' and not ay else ss(0,e,(x if not ay else 1-x)+n if kr[0]>.001 or ad[-1]=='p' else np.ones_like(x)+0*n))*(1 if ad=='kumep' and ay else ss(0,e,(1-x if not ay else x)+n if kr[2]<.999 or ad[-1]=='p' else np.ones_like(x)+0*n))
    if yum: a=cv2.GaussianBlur(a,(0,0),yum)
    al=al.astype('f4'); KAT[k]=np.dstack([a[...,:3]*al[...,None],al]); return KAT[k]
# ad, kırpım, ayna, cx, üst y, genişlik, derinlik, renk çarpanı, pus(renk,oran), alt erime
P_=(.93,.70,.78)
K=[('tepe',(.28,.0,1,.80),False,1690,-300,1240,0,(.95,.86,.93),((.86,.56,.68),.10),.55),
 ('tepe',(0,.05,.2785,.86),False,250,-130,680,0,(1,.90,.92),((.90,.58,.66),.08),.55),
 ('uzak',(0,.10,1,.80),True ,1120,150,2700,0,(.88,.73,.84),(P_,.06),.35)]
HOR=470; _UF=78/1280   # kaynakta ufuk satırı / genişlik
import os
@lru_cache(None)
def _deniz():
    p='../varlik/gok/deniz_x4.png'; p=p if os.path.exists(p) else '../varlik/gok/deniz_gec.png'; a=cv2.imread(p).astype('f4')/255; H,W=a.shape[:2]; l=a[...,2]*.45+a[...,1]*.40+a[...,0]*.15
    xx=np.linspace(0,1,W)[None]; o=ss(.13,.27,xx+.035*np.sin(np.linspace(0,9,H))[:,None]); lb=lambda q:cv2.resize(cv2.GaussianBlur(cv2.resize(q,(640,244),interpolation=cv2.INTER_AREA),(0,0),40),(W,H)); l=l/(lb(l)+.02); l=(l*o+np.roll(l[:,::-1],-int(.11*W),1)*(1-o)).astype('f4')*.25
    kb=lambda q,s:cv2.resize(cv2.GaussianBlur(cv2.resize(q,(640,244),interpolation=cv2.INTER_AREA),(0,0),s),(W,H),interpolation=cv2.INTER_CUBIC)
    m=kb(l,46); m2=kb(l,9); n=l/(m**.80*.42+.022); n=n+(l-m2)/(m+.05)*.55; q=np.percentile(n,[1,99.3]); n=np.clip((n-q[0])/(q[1]-q[0]),0,1.1)
    y=(np.mgrid[0:H,0:W][0]/W-_UF)*1920; u=np.clip(y/640,0,1); X=[0,.10,.24,.38,.52,.68,.85,1.0]; C=np.array([(.44,.35,.54),(.52,.40,.60),(.64,.47,.65),(.80,.56,.67),(.94,.68,.69),(.99,.79,.72),(1,.88,.80),(1,.95,.88)])
    n=n*.98+.085; rgb=np.stack([np.interp(n,X,C[:,k]) for k in range(3)],-1); pu=(np.exp(-u*6.5)*.55)[...,None]; rgb=rgb*(1-pu)+np.array([.90,.66,.74])*pu
    al=np.clip((y+6)/34,0,1); return np.dstack([rgb*al[...,None],al]).astype('f4'),l
@lru_cache(None)
def _dk(): D=_deniz()[0]; return cv2.resize(D,(D.shape[1]//2,D.shape[0]//2),interpolation=cv2.INTER_AREA)
@lru_cache(None)
def _ince(W): a=cv2.imread('../varlik/gok/s/4MT2FRBJ88.jpg').astype('f4')/255; w=min(a.shape[1],int(W*1.6)); a=cv2.resize(a,(w,w*2//3),interpolation=cv2.INTER_AREA).mean(-1); a=cv2.GaussianBlur(a,(0,0),w/1500); return (a-cv2.GaussianBlur(a,(0,0),w/8))
def kare(f,W):
    H=W*9//16; Q=W/1920; g=f-1760; dy=DY(f); al=AL(f); yy=np.mgrid[0:H,0:W][0].astype('f4')/Q; z=1+.00010*(f-1884)
    v=ss(-60,470,yy-dy)[...,None]; r=np.array([.52,.49,.74],'f4')*(1-v)+np.array([.84,.66,.76],'f4')*v
    I=_ince(W); h_,w_=I.shape; k=2300*Q/w_
    l=cv2.warpAffine(I,np.float32([[k,0,-150*Q+g*.05*Q],[0,k*.62,(dy-420)*Q]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); r=r+l[...,None]*np.array([1.7,1.25,.95],'f4')
    for ad,kr,ay,cx,uy,gen,w,cr,(pr,po),alt in K:
        a=kaynak(ad,kr,ay,0,alt); h_,w_=a.shape[:2]; k=gen*Q/w_*z*(1+.05*w*al); sy=k*(1+.10*w*al); ox=(960+(cx-960)*z*(1+.05*w*al)+g*(.02+.07*w))*Q-w_*k/2; oy=(540+(uy-540)*z+dy+(uy+130-HOR)*al*.95*(w>0))*Q
        if oy>H or oy+h_*sy<0: continue
        L=cv2.warpAffine(a,np.float32([[k,0,ox],[0,sy,oy]]),(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT) if k>=.5 else cv2.warpAffine(kucuk(ad,kr,ay,alt),np.float32([[k*2,0,ox],[0,sy*2,oy]]),(W,H),flags=cv2.INTER_LINEAR)
        A=np.clip(L[...,3:],0,1); c=L[...,:3]*np.array(cr,'f4'); c=c*(1-po)+np.array(pr,'f4')*po*A; r=r*(1-A)+c
    # deniz: ufuktan aşağı inen düzlem; alçaldıkça dikeyde sıkışır
    D,Dl=_deniz(); h_,w_=Dl.shape; kx0=1920*1.34/w_*z; kx=kx0*(1+.07*al); e_=(1+.45*al); Yb=540+(HOR-540)*z+dy; ky=kx0*e_; M=np.float32([[kx*Q,0,(960-w_*kx/2)*Q+g*.06*Q],[0,ky*Q,(Yb-_UF*w_*ky)*Q]])
    if kx*Q<.55: D=_dk(); M=M@np.float32([[2,0,0],[0,2,0],[0,0,1]]) if 0 else np.float32([[M[0,0]*2,0,M[0,2]],[0,M[1,1]*2,M[1,2]]])
    L=cv2.warpAffine(D,M,(W,H),flags=cv2.INTER_LINEAR if kx*Q<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); A=np.clip(L[...,3:],0,1); r=r*(1-A)+L[...,:3]
    d_=yy-Yb-8; p=(np.where(d_<0,np.exp(-np.abs(d_/95)**1.4),np.exp(-(d_/60)**2))*.34)[...,None]; r=r*(1-p)+np.array([1,.78,.75])*p
    return np.clip(r.astype('f4'),0,1)
def kucuk(ad,kr,ay,alt):
    k=('k',ad,kr,ay,alt)
    if k not in KAT: a=kaynak(ad,kr,ay,0,alt); KAT[k]=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
    return KAT[k]
if __name__=='__main__':
    import sys,time,os; W=int(sys.argv[1]); os.makedirs('../cikti/dz',exist_ok=True); t=time.time()
    for f in map(int,sys.argv[2:]): cv2.imwrite(f'../cikti/dz/{f:05d}.jpg',(kare(f,W)[...,::-1]*255).astype('u1'))
    print(time.time()-t)
