import sys; sys.argv=['x','640']+sys.argv[1:]; T=sys.argv[2]; sys.argv=sys.argv[:2]
from plaka8 import *
r=[]
def ek(q,ad): q=(np.clip(q[...,::-1],0,1)*255).astype('u1').copy(); cv2.putText(q,ad,(5,16),0,.5,(0,255,0),1); r.append(q)
if T=='b':
    v=ss(-.35,.75,YY/1080)[...,None]; c=np.array([.76,.66,.83])*(1-v)+np.array([.94,.72,.79])*v
    for of in (3.7,8.0,12.3,25.2,31.,38.1,45.,52.,59.):
        N_=hac(PEM,False,pitch=-.02,fov=.60,cam=(0,3.0,0),zaman=3,yk=3.4,tav=9.,ofs=of,ayr=.04,SUNd=(-.75,.30,.25),sisk=1.6); ek(ust(c,N_),str(of))
if T=='d':
    v=ss(0,470,YY)[...,None]; c=np.array([.47,.47,.71])*(1-v)+np.array([.95,.73,.76])*v
    for of,ot in ((3.7,8.),(12.3,25.7),(25.2,67.),(38.1,19.8),(45.,49.3),(52.,43.4),(59.,55.2),(66.,31.6),(73.,2.1)):
        L=hac(GUN,True,pitch=.30,cam=(0,1.6,0),zaman=4,yk=2.8,tav=8.,ofs=ot,ayr=-.02,altT=.02,taban=0.,uzk=26.,SUNd=(-.7,.22,.5),sisk=.35,fov=.80); q=ust(c,L)
        N_=hac(GUN,False,pitch=.0,cam=(0,3.3,0),zaman=4,yk=3.2,tav=8.5,ofs=of,ayr=.06,SUNd=(.75,.24,.40),sisk=1.2,fov=.72); ek(ust(q,N_),f'{of} {ot}')
if T=='a':
    for ay,cy,sg,yk in ((-.02,4.6,9,1.25),(-.05,4.6,14,1.6),(-.08,5.5,14,2.),(0,6.5,14,2.),(-.04,6.5,20,2.6),(-.08,6.5,20,3.),(-.02,8,14,2.6),(-.06,8,20,3.4),(-.1,8,24,4.)):
        M=donus(1600); v=ss(0,1080,YY)[...,None]; c=np.array([.70,.64,.84])*(1-v)+np.array([.93,.72,.81])*v; tl=.16; Rt=np.array([[1,0,0],[0,np.cos(tl),np.sin(tl)],[0,-np.sin(tl),np.cos(tl)]]); K_=Rt@np.stack([M[:,0],-M[:,2],M[:,1]],0)
        L=hac(LIL,Mk=K_.T.reshape(-1).astype('f4'),mk=1,fov=H/FO,cam=(0,cy,0),zaman=2,yk=yk,tav=yk*2.4,ofs=17.3,ayr=ay,altT=.02,taban=0.,uzk=60.,SUNd=(-.6,.35,.5),sisk=.2,sig=sg); ek(ust(c,L,.94),f'{ay} {cy} {sg} {yk}')
cv2.imwrite('../cikti/t.jpg',np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]))
