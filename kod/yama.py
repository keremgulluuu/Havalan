s=open('deniz8.py',encoding='utf8').read(); i=s.index("# ad, kırpım, ayna"); j=s.index("HOR=470"); 
s=s[:i]+"""# ad, kırpım, ayna, cx, üst y, genişlik, derinlik, renk çarpanı, pus(renk,oran), alt erime
P_=(.93,.70,.78)
K=[('tepe',(.28,.0,1,.80),False,1660,-330,1180,0,(.97,.93,.98),(P_,.12),.45),
 ('tepe',(0,.05,.30,.86),False,215,-150,560,0,(1,.95,.95),(P_,.10),.45),
 ('uzak',(0,.10,1,.80),True ,1180,190,2700,0,(.95,.88,.95),(P_,.30),.35)]
"""+s[j:]
a=s.index("    p=np.exp(-((yy-dy-HOR)/110)"); b=s.index("    for ad,kr,ay,cx"); s=s[:a]+s[b:]
s=s.replace("    return np.clip(r.astype('f4'),0,1)\ndef kucuk","""    # deniz: ufuktan aşağı inen düzlem; alçaldıkça dikeyde sıkışır
    D,Dl=_deniz(); h_,w_=Dl.shape; kx=1920*1.10/w_*z; e_=(1+al); Yb=540+(HOR-540)*z+dy; ky=kx*e_; M=np.float32([[kx*Q,0,(960-w_*kx/2)*Q+g*.06*Q],[0,ky*Q,(Yb-_UF*w_*ky)*Q]])
    if kx*Q<.55: D=_dk(); M=M@np.float32([[2,0,0],[0,2,0],[0,0,1]]) if 0 else np.float32([[M[0,0]*2,0,M[0,2]],[0,M[1,1]*2,M[1,2]]])
    L=cv2.warpAffine(D,M,(W,H),flags=cv2.INTER_LINEAR if kx*Q<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); A=np.clip(L[...,3:],0,1); r=r*(1-A)+L[...,:3]
    p=(np.exp(-((yy-Yb-12)/60)**2)*.42)[...,None]; r=r*(1-p)+np.array([1,.78,.75])*p
    return np.clip(r.astype('f4'),0,1)
def kucuk""")
s=s.replace("HOR=470\n","""HOR=470; _UF=16/1280   # kaynakta ufuk satırı / genişlik
import os
@lru_cache(None)
def _deniz():
    p='../varlik/gok/deniz_x4.png'; p=p if os.path.exists(p) else '../varlik/gok/deniz_gec.png'; a=cv2.imread(p).astype('f4')/255; H,W=a.shape[:2]; l=a[...,2]*.45+a[...,1]*.40+a[...,0]*.15
    kb=lambda q,s:cv2.resize(cv2.GaussianBlur(cv2.resize(q,(640,244),interpolation=cv2.INTER_AREA),(0,0),s),(W,H),interpolation=cv2.INTER_CUBIC)
    m=kb(l,46); m2=kb(l,9); n=l/(m**.80*.42+.022); n=n+(l-m2)/(m+.05)*.55; q=np.percentile(n,[1,99.3]); n=np.clip((n-q[0])/(q[1]-q[0]),0,1.1)
    y=(np.mgrid[0:H,0:W][0]/W-_UF)*1920; u=np.clip(y/640,0,1); X=[0,.10,.24,.38,.52,.68,.85,1.0]; C=np.array([(.33,.265,.47),(.41,.32,.54),(.54,.40,.60),(.72,.50,.64),(.90,.63,.66),(.985,.76,.70),(1,.87,.79),(1,.95,.88)])
    n=n*.92+.05; rgb=np.stack([np.interp(n,X,C[:,k]) for k in range(3)],-1); pu=(np.exp(-u*5.5)*.62)[...,None]; rgb=rgb*(1-pu)+np.array([.90,.66,.74])*pu
    al=np.clip((y+4)/16,0,1); return np.dstack([rgb*al[...,None],al]).astype('f4'),l
@lru_cache(None)
def _dk(): D=_deniz()[0]; return cv2.resize(D,(D.shape[1]//2,D.shape[0]//2),interpolation=cv2.INTER_AREA)
""")
open('deniz8.py','w',encoding='utf8').write(s)
