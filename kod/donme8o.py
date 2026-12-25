# kule başı: gökyüzünün tepe noktası etrafında dönüşü (ardışık kareler, kutupsal eşleme)
import cv2,numpy as np,sys,subprocess
A,B=1555,1606; g={}
for f in range(A,B):
    a=cv2.imread(f'../cikti/on/{f:05d}.jpg')
    if a is None: subprocess.run(f'python hi.py '+' '.join(map(str,range(A,B))),shell=True,stdout=subprocess.DEVNULL); a=cv2.imread(f'../cikti/on/{f:05d}.jpg')
    g[f]=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(a,(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY),(0,0),1.5).astype('f4')
NA=1440
def pol(a,cx,cy):
    th=np.arange(NA)/NA*2*np.pi; r=np.arange(120,470,2.); T,R=np.meshgrid(th,r); X=cx+R*np.sin(T); Y=cy-R*np.cos(T); p=cv2.remap(a,X.astype('f4'),Y.astype('f4'),cv2.INTER_LINEAR); m=((X>4)&(X<955)&(Y>4)&(Y<535)&(np.abs(X-cx)>(Y-cy)*.95+60)).astype('f4'); return p,m
def ncc(p,mp,q,mq):
    m=mp*mq; s=m.sum()+1e-6; a=p-(p*m).sum()/s; b=q-(q*m).sum()/s; return (a*b*m).sum()/np.sqrt((a*a*m).sum()*(b*b*m).sum()+1e-6)
tot=0; o=[]
for f in range(A,B-1):
    best=None
    for cy in (150,200,240,280):
        p,mp=pol(g[f],480,cy); q,mq=pol(g[f+1],480,cy)
        v=[ncc(np.roll(p,k,1),np.roll(mp,k,1),q,mq) for k in range(-60,61)]; k=int(np.argmax(v))
        d=0
        if 0<k<120: d=.5*(v[k-1]-v[k+1])/(v[k-1]-2*v[k]+v[k+1])
        if best is None or v[k]>best[0]: best=(v[k],cy*2,(k-60+d)/NA*2*np.pi)
    df=np.abs(g[f+1]-g[f]).mean(); tot+=best[2]; print(f,'fark %.1f ncc %.3f cy %d don %.4f top %.3f'%(df,best[0],best[1],best[2],tot))
