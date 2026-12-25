"""python plaka.py <s01|s03|s23|...> <genişlik> <kareler a-b/adım ...>  -> cikti/plaka/<ad>_<w>/%05d.jpg"""
import sys,re,os,glob
from bulut import *
from math import *
B0=os.path.dirname(os.path.abspath(__file__)); BD=B0+'/../varlik/balon/'
def bez(x1,y1,x2,y2):
    def f(t):
        if t<=0: return 0.
        if t>=1: return 1.
        lo,hi=0,1
        for _ in range(40):
            u=(lo+hi)/2; x=3*x1*u*(1-u)**2+3*x2*u*u*(1-u)+u**3
            if x<t: lo=u
            else: hi=u
        return 3*y1*u*(1-u)**2+3*y2*u*u*(1-u)+u**3
    return f
def kf(f,K):
    if f<=K[0][0]: return K[0][1]
    for a,b in zip(K,K[1:]):
        if f<b[0]:
            e=bez(*(b[2] if len(b)>2 else (.4,0,.2,1))); return a[1]+(b[1]-a[1])*e((f-a[0])/(b[0]-a[0]))
    return K[-1][1]
def pcl(f,X,Y):
    from scipy.interpolate import PchipInterpolator
    return float(PchipInterpolator(X,Y)(np.clip(f,X[0],X[-1])))
_c={}
def tex(v,p):
    k=(v,p)
    if k not in _c:
        a=cv2.imread(f'{BD}{v}_{p:03d}.png',-1).astype('f4')/255; a=a[...,[2,1,0,3]]; a[...,:3]*=a[...,3:]; _c[k]=a
        if len(_c)>40: _c.pop(next(iter(_c)))
    return _c[k]
def poz(v,x): # ara poz
    n=len(glob.glob(f'{BD}{v}_*.png')); x=min(max(x,0),n-1.001); i=int(x); t=x-i; return tex(v,i)*(1-t)+tex(v,i+1)*t
CY,PT,FV=3.6,-.055,1.02
def dunya(px,py,D,pitch=PT,cy=CY,cx=0.):
    # ekran pikseli (1920x1080) -> balon düzleminde (z=D) dünya konumu
    sx=(px-960)/1080*FV; sy=(540-py)/1080*FV; c,s=cos(pitch),sin(pitch); y=sy*c+s; z=-sy*s+c; return cx+sx/z*D, cy+y/z*D, 1080*z/FV/D   # x,y, px/birim
def puflar(f,f0,x,z,y0,buyu,sd=3):
    r=np.random.default_rng(sd); P=[]
    for i in range(22):
        th=2*pi*i/22+r.uniform(-.2,.2); d=r.uniform(.55,1.12); t0=r.uniform(0,14); a=max(0,f-f0-t0); g=1-exp(-a/34); R=(.12+buyu*g*d); w=(.13+.62*buyu*.42*g*r.uniform(.7,1.25)); P.append((x+R*cos(th),y0+w*.38+.32*g*buyu*r.uniform(0,.8)*(1 if d<.9 else .5),z+R*sin(th)*.85,w if a>0 else .001))
    P+= [(x,-9,z,.001)]*(24-len(P)); return np.array(P,'f4')
def s01(f):
    D=11.; zt=(f-28)/60*.6; OF=3.7
    ust=pcl(f,[128,166,180,200,220,240,248,252,256,260,264,267],[800,712,664,603,512,413,356,310,248,178,98,20])
    bw=5.6; x,yt,pb=dunya(960,ust,D); w=bw; y=yt-w/2*.975; gl=pcl(f,[118,128,150,200,240,256,267],[0,.35,1.3,1.7,1.8,2.1,2.4])*(1+.06*sin(f*1.9)+.04*sin(f*3.1+1))
    e=.012*sin(f/38.)
    u=dict(zaman=zt,ofs=OF,cam=(0,CY,(f-28)*.0016),dark=0.,oran=.75,nB=1 if f>=118 else 0,B=np.array([(x,y,D+(f-28)*.0016*0,w)]+[(0,0,0,1)]*23,'f4'),Bi=np.array([(e,gl,0,1)]+[(0,0,0,0)]*23,'f4'))
    if f>=168:
        u.update(nP=22,puf=puflar(f,168,x,D,.55,pcl(f,[168,200,240,267],[.75,1.15,1.6,1.95])),pufk=(x,D,3.9,min(1,(f-168)/20)))
    return u,(poz('ana',(f-118)/7.) if f>=118 else None)
def s03(f):
    D=11.
    ux=pcl(f,[583,600,620,640,660,680,700,722],[985,1006,1024,1044,1060,1062,1062,1062]); uy=pcl(f,[583,600,620,640,660,670,680,690,700,710,722],[128,165,223,306,430,480,517,568,632,705,790])
    a=pcl(f,[583,600,640,680,722],[.15,.19,.29,.38,.44]); w=5.6; X,Y,_=dunya(ux,uy,D); x=X-sin(a)*w*.487; y=Y-cos(a)*w*.487
    u=dict(zaman=6+(f-583)/60*.6,ofs=3.7,cam=(0,CY,(f-583)*.0016+pcl(f,[583,734,746,790,812,838,860,905],[0,0,.35,7.4,10.9,13.6,14.5,15.2])),dark=pcl(f,[583,744,764,905],[1,1,.22,.12]),oran=.75,nB=1 if f<722 else 0,B=np.array([(x,y,D,w)]+[(0,0,0,1)]*23,'f4'),Bi=np.array([(a,0,0,1)]+[(0,0,0,0)]*23,'f4'))
    if f>=632:
        g=pcl(f,[632,660,690,722],[.35,.85,1.05,.9]); u.update(nP=22,puf=puflar(f,632,dunya(1010,540,D)[0],D-.2,.50,g),pufk=(dunya(1010,540,D)[0],D-.2,3.6,min(1,(f-632)/22)))
    t=None
    if f<722:
        t=poz('ana',3+(f-583)/9.).copy(); g=t[...,:3].mean(-1,keepdims=True); t[...,:3]=(t[...,:3]*.62+g*.38)*np.array([.60,.66,.80],'f4')
    return u,t
# kapanış filosu: x(4215,4400,4481), üst y(4215,4400,4481), boy px, renk, çıkış karesi
FILO=[('ana',(1236,1352,1404),None,(285,325,338),4142),('lime',(370,303,264),(445,120,10),(128,140,146),4160),('mor',(1480,1590,1640),(515,205,60),(124,140,148),4170),('turuncu',(665,636,622),(473,255,172),(90,96,99),4164),('krem',(967,968,970),(488,315,240),(80,86,89),4172),('lime',(1070,1076,1080),(528,372,306),(64,68,70),4178),('ana',(641,612,600),(512,383,330),(60,64,66),4180),('mor',(1318,1392,1428),(505,402,352),(58,62,64),4176),('krem',(1702,1748,1770),(520,318,232),(78,84,87),4186),('turuncu',(112,84,70),(538,392,330),(58,62,64),4182),('ana',(1842,1862,1872),(545,430,384),(46,49,50),4192),('turuncu',(924,920,918),(560,398,342),(50,53,54),4214),('mor',(470,464,461),(560,440,402),(32,34,35),4226),('lime',(806,803,801),(565,452,412),(34,36,37),4232),('krem',(1512,1530,1540),(560,458,424),(30,32,33),4228),('ana',(236,224,218),(560,455,422),(28,30,31),4236)]
VAR5=['ana','lime','krem','mor','turuncu']
def atlas(f):
    k=[]
    for i,v in enumerate(VAR5):
        a=poz(v,(f-4091)/390*(22 if v=='ana' else 6.6)+.2); k.append(cv2.resize(a,(540,720),interpolation=cv2.INTER_AREA) if a.shape[0]!=720 else a)
    return np.hstack(k)
def s23(f):
    B=[];Bi=[]; cam=(0,CY,(f-4091)*.0011)
    for i,(v,X,Y,H,f0) in enumerate(FILO):
        x=pcl(f,[4091,4215,4400,4481],[X[0]-(X[1]-X[0])*.5,*X]); h=pcl(f,[4091,4215,4400,4481],[H[0]*.985,*H])
        D=3.05*1080/(FV*h); yz=540+(0-(-.055))*0; ysurf=dunya(x,560,D)[1]
        # bulut yüzeyi (y=.45) ekran y'si
        c,s=cos(PT),sin(PT); dy,dz=.62-CY,D; yy=dy*c-dz*s; zz=dy*s+dz*c; surf=540-yy/zz/FV*1080
        if Y is None: top=pcl(f,[4140,4150,4160,4177,4194,4215,4236,4254,4278,4302,4324,4350,4400,4440,4481],[surf+30,690,636,560,503,443,370,306,238,170,122,84,50,34,22])
        else: top=pcl(f,[f0,4215 if f0<4205 else 4262,4400,4481],[surf+14,Y[0] if f0<4205 else (surf+14)*.45+Y[1]*.55-4,Y[1],Y[2]])
        if f<f0 : continue
        w=3.05; xw,yt,_=dunya(x,top,D); y=yt-w/2*.975; e=.022*sin(f/34.+i*1.7)
        gl=0.
        if i==0: gl=pcl(f,[4142,4152,4180,4240,4320,4481],[0,1.5,1.9,1.5,.9,.7])*(1+.06*sin(f*1.9)+.04*sin(f*3.1+1))
        elif i<5: gl=pcl(f,[f0,f0+14,f0+60,4400],[0,1.3,.9,.45])*(1+.07*sin(f*1.7+i*2))
        fog=1-exp(-(D*.0125)**1.35)
        B.append((xw,y,D,w)); Bi.append((e,gl,VAR5.index(v),1.))
    n=len(B); u=dict(zaman=12+(f-4091)/60*.6,ofs=3.7,cam=cam,dark=.10,oran=.75,atlas=(5.,1.),nB=n)
    if n: u.update(B=np.array(B+[(0,0,0,1)]*(24-n),'f4'),Bi=np.array(Bi+[(0,0,0,0)]*(24-n),'f4'))
    if f>=4146:
        x,_,_=dunya(1212,760,3.05*1080/(FV*285)); D=3.05*1080/(FV*285); u.update(nP=22,puf=puflar(f,4146,x,D,.50,pcl(f,[4146,4180,4260,4481],[.35,.62,.95,1.5])),pufk=(x,D,2.9,min(1,(f-4146)/20)))
    return u,atlas(f)
PL=dict(s01=s01,s03=s03,s23=s23)
if __name__=='__main__':
    ad,W=sys.argv[1],int(sys.argv[2]); L=[]
    for x in sys.argv[3:]:
        m=re.match(r'(\d+)(?:-(\d+)(?:/(\d+))?)?$',x); L+=range(int(m[1]),int(m[2] or m[1])+1,int(m[3] or 1))
    b=Bulut(W,W*9//16); o=f'{B0}/../cikti/plaka/{ad}_{W}'; os.makedirs(o,exist_ok=True); t=time.time()
    for f in L:
        u,tx=PL[ad](f)
        if tx is not None: b.balon(tx.astype('f2'),(ad,f))
        a=b.kare(**u)
        if ad=='s03' and 744<=f<=856: # hızlı uçuşta hareket izi
            c0=u['cam'][2]; v=PL[ad](f+1)[0]['cam'][2]-c0; n=int(min(14,max(1,v/.02)))
            for i in range(1,n): u['cam']=(0,CY,c0+v*2.2*i/n); a=a+b.kare(**u)
            a=a/max(1,n)
        yaz(a,f'{o}/{f:05d}.jpg')
    print(len(L),'kare',round((time.time()-t)/len(L),3),'sn/kare')
