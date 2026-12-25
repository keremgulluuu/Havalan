# fotoğraftan bulut katmanı: maske (grabCut + yumuşak kenar) + gün batımı tonu -> katman_*.png (RGBA, 16:9 bağımsız)
import cv2,numpy as np,sys
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
GX=[.03,.15,.29,.42,.55,.70,.88]; GC=np.array([(.35,.29,.50),(.46,.36,.58),(.62,.44,.63),(.82,.57,.67),(.965,.70,.69),(1,.845,.76),(1,.95,.87)])
def ton(l): return np.stack([np.interp(l,GX,GC[:,k]) for k in range(3)],-1)
def yap(src,w,on,ar,cik,lo=2,hi=99.5,gam=1.,kirp=None):
    a=cv2.imread(src); a=a if kirp is None else a[int(kirp[1]*a.shape[0]):int(kirp[3]*a.shape[0]),int(kirp[0]*a.shape[1]):int(kirp[2]*a.shape[1])]
    a=cv2.resize(a,(w,round(w*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA); H,W=a.shape[:2]
    sw=900; sm=cv2.resize(a,(sw,round(sw*H/W)),interpolation=cv2.INTER_AREA); sm=cv2.bilateralFilter(sm,7,25,5); h=sm.shape[0]; m=np.full((h,sw),cv2.GC_PR_BGD,'u1')
    P=lambda L:(np.array(L)*[sw,h]).astype('i4')
    for L in on: cv2.fillPoly(m,[P(L)],cv2.GC_FGD)
    for L in ar: cv2.fillPoly(m,[P(L)],cv2.GC_BGD)
    b=np.zeros((1,65)); f=np.zeros((1,65)); cv2.grabCut(sm,m,None,b,f,8,cv2.GC_INIT_WITH_MASK); al=((m==1)|(m==3)).astype('f4'); n,lb,st,_=cv2.connectedComponentsWithStats((al>.5).astype('u1')); 
    for i in range(1,n):
        if st[i,4]<sw*h*.004: al[lb==i]=0
    al=1-al; n,lb,st,_=cv2.connectedComponentsWithStats((al>.5).astype('u1'))
    for i in range(1,n):
        if st[i,4]<sw*h*.004: al[lb==i]=0
    al=1-al; al=cv2.resize(al,(W,H),interpolation=cv2.INTER_CUBIC); g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype('f4')/255
    # kılavuzlu süzgeç: kenarı görüntüye yapıştırır
    r=int(W/110); bx=lambda q:cv2.boxFilter(q,-1,(r*2+1,)*2); ic_=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3)),iterations=int(W/190)),(0,0),W/500); I=g; mi,mp=bx(I),bx(al); c=bx(I*al)-mi*mp; v=bx(I*I)-mi*mi; A=c/(v+2e-4); B=mp-A*mi; al=np.clip(bx(A)*I+bx(B),0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3)),iterations=int(W/900)),(0,0),W/2600); al=np.maximum(ss(.30,.92,al),np.clip(ic_*1.15,0,1))
    ic=al>.9; q=np.percentile(g[ic],[lo,hi]); g=cv2.bilateralFilter(g,0,.035,W/1400); l=np.clip((g-q[0])/(q[1]-q[0]),0,1.1)**gam; loc=l-cv2.GaussianBlur(l,(0,0),W/14); l=np.clip(l*.86+loc*.45+.03,0,1); rgb=ton(l)
    PX=[.05,.17,.29,.40,.52,.66,.86]; PC=np.array([(.71,.50,.64),(.765,.55,.68),(.825,.61,.725),(.89,.685,.775),(.945,.77,.825),(.98,.855,.885),(1,.94,.94)]); lp=np.clip(l,0,1)**1.18; rp=np.stack([np.interp(lp,PX,PC[:,k]) for k in range(3)],-1)
    cv2.imwrite(f'../varlik/gok/katman_{cik}p.png',(np.dstack([rp[...,::-1],al])*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,3])
    cv2.imwrite(f'../varlik/gok/katman_{cik}.png',(np.dstack([rgb[...,::-1],al])*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,3]); return rgb,al
if __name__=='__main__':
    S='../varlik/gok/s/'
    o=[]
    o.append(yap(S+'SQU9IVSLEI.jpg',4600,[[(0,.60),(.2,.52),(.36,.35),(.45,.26),(.66,.30),(.75,.47),(.95,.52),(1,.6),(1,1),(0,1)]],[[(0,0),(1,0),(1,.40),(.80,.38),(.72,.22),(.55,.17),(.30,.17),(.22,.34),(.0,.40)],[(.462,.262),(.497,.258),(.503,.292),(.462,.296)]],'uzak',gam=1.7))
    o.append(yap(S+'RDQXJTA2HT.jpg',4600,[[(0,.15),(.16,.2),(.25,.6),(.1,.75),(0,.7)],[(.36,.33),(.6,.25),(.9,.3),(.9,.9),(.55,.7),(.45,.55)],[(.5,.05),(1,.02),(1,.2),(.7,.2)]],[[(.27,.16),(.44,.12),(.46,.2),(.30,.24)],[(.30,.45),(.33,.45),(.36,.75),(.30,.80)]],'tepe',gam=1.75))
    o.append(yap(S+'SSZAG6QA96.jpg',4600,[],[[(.45,.45),(.6,.40),(.9,.45),(.8,.6),(.6,.7)]],'parca',gam=1.0) if 0 else o[1])
    U=[(1540,300),(1545,262),(1590,212),(1640,217),(1672,252),(1702,247),(1800,182),(1838,218),(1872,247),(1980,232),(2050,180),(2085,212),(2130,215),(2180,172),(2250,142),(2340,157),(2400,152)]; U=[((x-1200)/1200,y/800) for x,y in U]; k=.022
    ic=[(x+(.012 if i==0 else 0),y+k) for i,(x,y) in enumerate(U)]+[(1,.95),(.62,.80),(.50,.70),(.42,.66),(.37,.55),(.335,.42)]
    ds=[(x,y-k*.8) for x,y in U][1:]; ds=[(.262,0),(.262,.42),(.27,.36),(.274,.30)]+ds+[(1,0)]
    al2=[[(0,0),(.262,0),(.262,.44),(.30,.44),(.345,.60),(.365,.75),(.30,1),(0,1)]]
    o.append(yap(S+'RDQXJTA2HT.jpg',4600,[ic],[ds]+al2,'kume',gam=1.6))
    v=[]
    for rgb,al in (o[0],o[-1]): b=rgb*al[...,None]+np.array([.55,.50,.74])*(1-al[...,None]); v.append(cv2.resize(b[...,::-1].astype('f4'),(1200,800)))
    cv2.imwrite('../cikti/k.jpg',np.hstack(v)*255)
