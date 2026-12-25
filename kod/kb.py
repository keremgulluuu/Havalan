import cv2,numpy as np,sys,subprocess
# python kb.py <klasör desen> <genişlik> <sütun> kareler
P,W,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); H=W*9//16; FR=list(map(int,sys.argv[4:])); subprocess.run([sys.executable,'hi.py',*map(str,FR)],capture_output=True); R=[]
for f in FR:
    a=cv2.resize(cv2.imread(f'../ref/hi/{f:05d}.jpg'),(W,H),interpolation=3); b=cv2.resize(cv2.imread(P%f),(W,H),interpolation=3); cv2.putText(a,str(f),(4,18),0,.6,(0,255,0),2); R.append(np.hstack([a,b]))
while len(R)%C: R.append(R[0]*0)
cv2.imwrite('../cikti/k.jpg',np.vstack([np.hstack(R[i:i+C]) for i in range(0,len(R),C)]))
