import cv2,numpy as np,sys,subprocess
# python kk.py <genişlik> <sütun> kareler : ref | bizim kule (düz pembe zemin)
W=int(sys.argv[1]); H=W*9//16; C=int(sys.argv[2]); FR=list(map(int,sys.argv[3:])); subprocess.run([sys.executable,'hi.py',*map(str,FR)],capture_output=True); R=[]
for f in FR:
    a=cv2.resize(cv2.imread(f'../ref/hi/{f:05d}.jpg'),(W,H),interpolation=3); b=cv2.resize(cv2.imread(f'../cikti/kule/{f:05d}.png',-1),(W,H),interpolation=3).astype(float); q=b[...,3:]/255; b=(b[...,:3]*q+np.array([215,180,205])*(1-q)).clip(0,255).astype('u1'); cv2.putText(a,str(f),(4,18),0,.6,(0,255,0),2); R.append(np.hstack([a,b]))
while len(R)%C: R.append(R[0]*0)
cv2.imwrite('../cikti/k.jpg',np.vstack([np.hstack(R[i:i+C]) for i in range(0,len(R),C)]))
