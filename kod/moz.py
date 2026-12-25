import cv2,numpy as np,sys  # moz.py kalıp cols w kareler
p,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); r=[]
for f in map(int,sys.argv[4:]): a=cv2.resize(cv2.imread(p%f),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(a,str(f),(5,18),0,.55,(0,255,0),2); r.append(a)
while len(r)%c: r.append(r[0]*0)
cv2.imwrite('../cikti/k.jpg',np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
