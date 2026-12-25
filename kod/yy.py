# hazır kareleri yan yana: yy.py out sut w kareler (ref | cikti/on)
import cv2,numpy as np,sys,subprocess
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=list(map(int,sys.argv[4:])); subprocess.run('python hi.py '+' '.join(map(str,F)),shell=True,stdout=subprocess.DEVNULL); r=[]
for f in F:
    a=[cv2.resize(cv2.imread(p%f),(w,w*9//16),interpolation=cv2.INTER_AREA) for p in('../ref/hi/%05d.jpg','../cikti/on/%05d.jpg')]; cv2.putText(a[0],str(f),(4,18),0,.55,(0,200,0),2); r.append(np.hstack(a+[np.zeros((w*9//16,4,3),'u1')]))
while len(r)%c: r.append(r[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
