# kırpılmış dizi: python dizik.py out x0 y0 x1 y1 sut olc kareler...
import cv2,numpy as np,sys,subprocess
o,x0,y0,x1,y1,c=sys.argv[1],*map(int,sys.argv[2:7]); z=float(sys.argv[7]); F=list(map(int,sys.argv[8:]))
subprocess.run('python hi.py '+' '.join(map(str,F)),shell=True,stdout=subprocess.DEVNULL)
r=[]
for f in F:
    a=cv2.imread('../ref/hi/%05d.jpg'%f)[y0:y1,x0:x1]; a=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); cv2.putText(a,str(f),(4,16),0,.5,(0,0,255),1); r.append(a)
while len(r)%c: r.append(r[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
