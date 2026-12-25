import sys
from bulut8 import *
b=Bulut(800,450)
X=[.02,.12,.24,.36,.50,.66,.85]; C=np.array([(.33,.27,.47),(.45,.35,.56),(.62,.44,.62),(.82,.57,.66),(.96,.71,.70),(1,.85,.77),(1,.95,.88)])
def renk(a):
    A=a[...,3:]; c=a[...,:3]/np.maximum(A,.02); l=c@np.array([.4,.35,.25]); return np.stack([np.interp(l,X,C[:,k]) for k in range(3)],-1),A
v=np.linspace(0,1,450)[:,None,None]; sky=np.array([.50,.49,.73])*(1-v)+np.array([.93,.72,.75])*np.minimum(1,v*1.6); sky=np.repeat(sky,800,1)
g0,A0=renk(b.kare(zaman=3.,cam=(0,3.7,0),yk=2.5,tav=7.,pitch=-.005,ofs=3.7,SUNd=(.75,.42,.35),sisk=.7,ayr=.06))
r=[]
for k in range(12):
    of=2.1+k*5.9; d=dict(cam=(0,1.6,0),yk=2.6,tav=7.,pitch=.27,ofs=of,SUNd=(-.6,.30,.6),sisk=.5,altT=.02,taban=0.,ayr=-.02,fov=.95)
    g,A=renk(b.kare(zaman=3.,**d)[::-1]); q=sky*(1-A)+g*A; q=q*(1-A0)+g0*A0; r.append((np.clip(q[...,::-1],0,1)*255).astype('u1')); cv2.putText(r[-1],str(round(of,1)),(6,20),0,.6,(0,255,0),2)
cv2.imwrite('../cikti/t.jpg',np.vstack([np.hstack(r[i:i+3]) for i in (0,3,6,9)]))
