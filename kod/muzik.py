# Müziği filmin sahnelerine göre yeniden kurgular (Mixkit 159, 114.02 BPM, Mixkit Stock Music Free License) -> cikti/muzik.wav
import numpy as np, soundfile as sf, librosa, numba as nb
from scipy.signal import fftconvolve, butter, sosfilt
SR=48000; BAR=4*60/114.02; F0=.075; N=int(4481/60*SR); S=lambda t:int(round(t*SR))
@nb.njit(cache=True)
def svf(x,fc,q,tur):
    o=np.empty_like(x)
    for c in range(x.shape[1]):
        a=b=0.
        for i in range(x.shape[0]):
            g=np.tan(np.pi*min(fc[i],21000.)/48000.);k=1./q;h=1./(1.+g*(g+k));v3=x[i,c]-b;v1=h*(a+g*v3);v2=b+g*v1;a=2*v1-a;b=2*v2-b;o[i,c]=v2 if tur==0 else x[i,c]-k*v1-v2
    return o
def log(n,P): p=np.array(P,'f8'); return np.exp(np.interp(np.arange(n)/SR,p[:,0],np.log(p[:,1])))
def dogru(n,P): p=np.array(P,'f8'); return np.interp(np.arange(n)/SR,p[:,0],p[:,1])[:,None]
y,sr=librosa.load('../varlik/muzik/159.mp3',sr=SR,mono=False); y=y.T.astype('f8'); y=np.r_[y,np.zeros((SR,2))]
o=np.zeros((N+4*SR,2)); X=S(.010); ON=S(.006)
def koy(t0,t1,olcu,db=0,alcak=None,yuksek=None,zarf=None):
    a,b=S(t0),S(t1); s=S(F0+olcu*BAR)-ON; p=y[max(s,0):max(s,0)+b-a+X].copy()*10**(db/20); n=len(p)
    if alcak: p=svf(p,log(n,alcak),.75,0)
    if yuksek: p=svf(p,log(n,yuksek),.75,1)
    if zarf: p*=dogru(n,zarf)
    w=np.ones(n); w[:X]=np.sin(np.linspace(0,np.pi/2,X)); w[-X:]=np.cos(np.linspace(0,np.pi/2,X)); a=max(a-ON,0); o[a:a+n]+=p*w[:,None]
r=np.random.default_rng(1); T=np.arange(int(3.2*SR))/SR; ir=np.stack([r.normal(0,1,len(T))*np.exp(-T*2.1) for _ in(0,1)],1); ir=sosfilt(butter(2,[200,5200],'band',fs=SR,output='sos'),ir,axis=0); ir[:S(.012)]*=np.linspace(0,1,S(.012))[:,None]; ir/=np.sqrt((ir**2).sum(0))
yan=lambda p:np.stack([fftconvolve(p[:,c],ir[:,c]) for c in(0,1)],1)
def yanki(t,uz=.6,db=-7,sus=2.6):   # t anında kesilen müziğin yankısı
    a=S(t); p=o[a-S(uz):a].copy()*np.linspace(0,1,S(uz))[:,None]; e=yan(p)[S(uz):]*10**(db/20); n=min(len(e),S(sus),len(o)-a); e=e[:n]*np.cos(np.linspace(0,np.pi/2,n))[:,None]; return a,e
A,B1,C,D,E,G,H=4.43,12.17,39.54,44.75,64.62,68.17,72.38
koy(0,A,0,db=2,alcak=[(0,500),(2.2,2600),(4.3,9000)],zarf=[(0,0),(.5,.7),(4.3,1)])
koy(A,B1-.10,4,db=1,alcak=[(0,16000),(.5,9000),(1.6,1300),(3.4,700),(5.2,420),(6.8,900),(7.6,7000)],zarf=[(0,1),(2,.95),(5.3,.75),(7.4,1),(7.6,.9)])
koy(B1,C,8)
koy(C,D-.09,20,db=-1,alcak=[(0,6000),(.35,700),(2.6,330),(4.2,700),(5.05,9000)],zarf=[(0,1),(.5,.95),(3,.85),(4.9,1.05),(5.1,.9)])
koy(D,E,24)
koy(E,G-.10,41,db=2.5,alcak=[(0,9000),(1.2,3500),(2.4,6000),(3.4,16000)],yuksek=[(0,30),(1.8,120),(3.4,420)],zarf=[(0,1),(3.4,1.1)])
koy(G,H,28,db=.6)
koy(H,74.68,46,db=2.5,zarf=[(0,1),(1.2,.75),(2.3,0)])
for t,db in((B1-.10,-9),(C,-10),(D-.09,-9),(E,-8),(G-.10,-9),(H,-3)):
    a,e=yanki(t,db=db); o[a:a+len(e)]+=e
# son vuruş: davulun ilk vuruşu + uzun yankı
s=S(F0+36*BAR)-ON; h=y[s:s+S(.9)].copy(); h*=np.interp(np.arange(len(h)),[0,S(.35),len(h)],[1,.7,0])[:,None]; a=S(H)-ON; o[a:a+len(h)]+=h*.9
o=o[:N]; o[-S(.35):]*=np.cos(np.linspace(0,np.pi/2,S(.35)))[:,None]; o*=.89/np.abs(o).max(); sf.write('../cikti/muzik.wav',o.astype('f4'),SR,subtype='FLOAT')
f=lambda a,b:20*np.log10(np.sqrt((o[S(a):S(b)]**2).mean())+1e-9); print('saniye saniye:',*[f'{f(t,t+1):.0f}' for t in range(74)])
lo=sosfilt(butter(4,130,'low',fs=SR,output='sos'),o.mean(1))
for t in(A,B1,C,D,G,H):
    w=np.convolve(np.abs(lo[S(t)-4800:S(t)+7200]),np.ones(300)/300,'same'); print(t,'giris',round((np.argmax(np.diff(w))-4800)/48),'ms',end=' | ')
