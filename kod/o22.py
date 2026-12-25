import cv2,numpy as np
from o21 import blob
print('--- yazi')
for f in list(range(3876,3900,2))+list(range(3900,3952,4)):
    a=cv2.imread('../ref/hi/%05d.jpg'%f).astype(int); mx,mn=a.max(2),a.min(2)
    m=(mx<225)&(mx-mn<30); m[:230]=0; m[600:]=0; m[:,:700]=0; m[:,1210:]=0
    if f>=3899: m&=(mn>110); m[int(425-(f-3900)*1.5):]=0 if f>3912 else m[int(425-(f-3900)*1.5):]
    if f in(3900,3904,3908): m[:]=m; m[480:]=0; m[:,:790]=0
    b=sorted(blob(m,40,9)); print(f,' '.join('%d-%d/%d-%d'%x[:1]+'' if 0 else '%d-%d/%d-%d'%(x[0],x[2],x[1],x[3]) for x in b))
print('--- kure')
for f in range(3958,4090,4):
    a=cv2.imread('../ref/hi/%05d.jpg'%f).astype(int); B,G,R=a[...,0],a[...,1],a[...,2]; p=(R-G)
    # yatay ve dikey uçlar: ince parlak halka
    def uc(s):
        k=np.where(s>95)[0]; return k
    r=[]
    for y in (560,580,600):
        k=uc(p[y,380:1540])+380; r.append((k.min(),k.max()) if len(k) else None)
    k=uc(p[:,930:990].mean(1)); print(f,r,(k.min(),k.max()) if len(k) else None)
