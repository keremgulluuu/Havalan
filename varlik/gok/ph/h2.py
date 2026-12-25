# RGBE .hdr satır satır: yalnız üst yarı, ton eşlenmiş 8 bit
import numpy as np,cv2
EXP=.62
f=open('g16.hdr','rb'); 
while f.readline().strip(): pass
b=f.readline().split(); H,W=int(b[1]),int(b[3]); N=int(H*.62); print(W,H); out=np.zeros((N,W,3),'u1'); d=np.frombuffer(f.read(),'u1'); p=0; E=[]
S=np.zeros((4,W),'u1')
for y in range(N):
    assert d[p]==2 and d[p+1]==2; p+=4
    for c in range(4):
        x=0; row=S[c]
        while x<W:
            n=int(d[p]); p+=1
            if n>128: n-=128; row[x:x+n]=d[p]; p+=1
            else: row[x:x+n]=d[p:p+n]; p+=n
            x+=n
    s=np.ldexp(1.,S[3].astype(int)-136)[:,None]; v=S[:3].T*s; 
    out[y]=np.clip(255*(1-np.exp(-v*EXP))**(1/2.2),0,255) if 'EXP' in globals() else 0
    if y==0: pass
    if y%400==0: E.append(np.percentile(v.mean(1),[50,95]).round(3).tolist())
print(E)
if 'EXP' in globals(): cv2.imwrite('g16.png',out[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,2])
