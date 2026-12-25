import numpy as np,cv2
a=np.load('../cikti/da.npy');b=np.load('../cikti/db.npy'); N=len(a); R=10; W=2400; H=230; n=N//R+1
im=np.full((R*H,W,3),255,'u1')
def med(x): return np.array([np.median(x[max(0,i-1):i+2]) for i in range(len(x))])
for r in range(R):
    s=r*n; e=min(N,s+n); f=lambda v:np.sqrt(np.minimum(v,64))/8
    for x,c,t in ((med(b),(170,170,170),3),(a,(60,20,220),1)):
        p=[(int((i-s)*W/n),int((r+1)*H-6-f(x[i])*(H-20))) for i in range(s,e)]; cv2.polylines(im,[np.int32(p)],False,c,t,cv2.LINE_AA)
    for k in range((s//50+1)*50,e,50): X=int((k-s)*W/n); cv2.line(im,(X,r*H),(X,(r+1)*H),(235,235,235),1); cv2.putText(im,str(k),(X+2,r*H+14),0,.42,(0,120,0),1,cv2.LINE_AA)
    cv2.line(im,(0,(r+1)*H-1),(W,(r+1)*H-1),(0,0,0),1)
cv2.imwrite('../cikti/k.jpg',im)
