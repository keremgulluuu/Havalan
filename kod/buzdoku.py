import numpy as np,cv2
from scipy.spatial import cKDTree
r=np.random.default_rng(4); W,H=2048,1024; S=2
# çizik / kırık demetleri
L=np.zeros((H*S,W*S),'f4')
for w,n,l0,l1,v in ((1,2600,30,260,.22),(1,700,200,900,.38),(2,150,300,1300,.55),(3,40,250,900,.75)):
    t=np.zeros((H*S,W*S),'u1')
    for _ in range(n):
        c=r.uniform((0,0),(W*S,H*S)); th=r.normal(r.choice([.5,1.2,2.2,2.9]),.28); l=r.uniform(l0,l1); k=r.normal(0,.0006); P=[]
        for s in np.linspace(-.5,.5,9):
            d=s*l; P.append((c[0]+np.cos(th+k*d)*d,c[1]+np.sin(th+k*d)*d))
        cv2.polylines(t,[np.int32(np.array(P)*16)],False,int(r.uniform(90,255)),w,cv2.LINE_AA,4)
    L+=t.astype('f4')/255*v
# kristal plakalar (voronoi)
P=r.uniform((0,0),(W,H),(260,2)).astype('f4'); yy,xx=np.mgrid[0:H,0:W].astype('f4')
def wn(s,g): return cv2.resize(cv2.GaussianBlur(r.normal(size=(H//s+3,W//s+3)).astype('f4'),(0,0),1.2),(W,H),interpolation=cv2.INTER_CUBIC)*g
wx,wy=wn(24,26)+wn(7,7),wn(24,26)+wn(7,7)
d,i=cKDTree(P).query(np.stack([xx+wx,yy+wy],-1),k=2)
e=np.exp(-(d[...,1]-d[...,0])/3.2); ton=r.uniform(0,1,260)[i[...,0]]; gr=r.uniform(0,6.28,260)[i[...,0]]
yol=np.sin((xx*np.cos(gr)+yy*np.sin(gr))*.9+wn(12,3))*.5+.5
f=sum(wn(s,g) for s,g in ((160,.5),(64,.35),(22,.25),(8,.2),(3,.18))); f=(f-f.min())/(f.max()-f.min())
g=.26*ton+.20*yol*ton+.42*e+.50*f+cv2.resize(L,(W,H),interpolation=cv2.INTER_AREA)*.95
g=np.clip((g-.22)*1.05,0,1).astype('f4'); h=cv2.GaussianBlur(g,(0,0),1.0)
nx=cv2.Sobel(h,cv2.CV_32F,1,0)*1.4+.5; ny=cv2.Sobel(h,cv2.CV_32F,0,1)*1.4+.5
# R=buz parlaklığı G=nx B=ny
cv2.imwrite('../varlik/buzdoku.png',(np.clip(np.dstack([ny,nx,g]),0,1)*255).astype('u1'))
cv2.imwrite('../cikti/buzdoku_g.jpg',(g*255).astype('u1'))
