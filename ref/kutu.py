"""Maskeye göre kutu ölçümü. kullanım: içe aktar"""
import cv2,numpy as np
def rd(a,b,step=1,w=1920):
    c=cv2.VideoCapture('ref_4k.mp4'); c.set(cv2.CAP_PROP_POS_FRAMES,a-1)
    for i in range(a,b+1):
        ok,f=c.read()
        if not ok: return
        if (i-a)%step==0: yield i,cv2.resize(f,(w,w*9//16),interpolation=cv2.INTER_AREA)
def M(f,k):
    f=f.astype(int); B,G,R=f[...,0],f[...,1],f[...,2]
    return {'pink':(R-G>90)&(R>150)&(B>90),'dark':(f.max(2)<110),'white':(f.min(2)>235),'ink':(f.min(2)<200),
     'purple':(B-G>60)&(B-R>20)&(B>200),'lime':(G-B>90)&(G>180),'red':(R-G>120)&(R>180)&(B<120),'pinkw':((R-G>60)&(B>140))|(f.min(2)>235)}[k]
def bb(m,minc=2,roi=None):
    o=(0,0)
    if roi: x0,y0,x1,y1=roi; m=m[y0:y1,x0:x1]; o=(x0,y0)
    x=np.where(m.sum(0)>=minc)[0]; y=np.where(m.sum(1)>=minc)[0]
    return None if len(x)==0 or len(y)==0 else (x[0]+o[0],y[0]+o[1],x[-1]+o[0]+1,y[-1]+o[1]+1)
def run(name,a,b,key,step=2,roi=None,minc=3):
    print('##',name,key,roi); r=[]
    for i,f in rd(a,b,step):
        q=bb(M(f,key),minc,roi); r.append(f"{i}:"+('-' if q is None else f"{q[0]},{q[1]},{q[2]-q[0]}x{q[3]-q[1]}"))
    print(' '.join(r))
