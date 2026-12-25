"""ölçülen düzlem pozlarını yumuşatıp film/poz.js yazar"""
import json,numpy as np
from scipy.signal import savgol_filter as sg
from scipy.optimize import least_squares
from yerel import Hm
O={}
for n in ('panel','odeme','odemeK','meet','meetA','odemeB','kasa','takvim','fis','telefon'):
    d=json.load(open(f'../ref/olcum/poz_{n}.json')); K=sorted(map(int,d['f'])); A=np.array([d['f'][str(k)] for k in K],float)
    F=np.arange(K[0],K[-1]+1); A=np.column_stack([np.interp(F,K,A[:,i]) for i in range(6)])
    w=min(13,len(F)//2*2-1)
    if w>=5: A=np.column_stack([sg(A[:,i],w,3) for i in range(6)])
    if n=='panel': # giriş: üst kenar iki noktadan çöz
        TL,TR=(-800,-595),(700,-595); out=[]
        for f,l,r in ((1381,(150,1105),(830,905)),(1384,(463,919),(1354,737)),(1388,(410,665),(1380,570)),(1392,(400,490),(1424,439)),(1396,(400,360),(1450,342)),(1400,(402,290),(1470,291))):
            tz=np.interp(f,[1381,1401],[-880,-810]);rx=np.interp(f,[1381,1401],[-10,-8.5])
            ry=float(np.interp(f,[1381,1384,1388,1392,1396,1400],[62,47,32,20,9.5,3.8]))
            def g(v):
                H=Hm(d['P'],[rx,ry,v[0],v[1],v[2],v[3]]); e=[]
                for p,q in ((TL,l),(TR,r)): z=H@np.array([*p,1.]); e+= [z[0]/z[2]+960-q[0],z[1]/z[2]+540-q[1]]
                return e
            s=least_squares(g,[1,20,500,-820]); print(f,ry,s.x.round(1),round(s.cost,1)); out.append([f,rx,ry,*s.x])
        out=np.array(out)
        kk=[*out[:,0],1405]; pre=[]
        from scipy.interpolate import PchipInterpolator as Pc
        Y=np.vstack([out[:,1:],A[4]]); P=Pc(kk,Y); FF=np.arange(1381,1405); A=np.vstack([P(FF),A[4:]]); F=np.arange(1381,F[-1]+1)
    O[n]=dict(P=round(d['P'],1),a=int(F[0]),v=A.round(3).tolist()); print(n,F[0],F[-1],round(d['P']))
O['tak2']=json.load(open('../ref/olcum/tak2.json'))
open('film/poz.js','w').write('const POZ='+json.dumps(O,separators=(',',':'))+';')
