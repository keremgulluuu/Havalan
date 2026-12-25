"""python dizi.py çıktı w sütun kareler.. [x0,y0,x1,y1 (0-1) kırpma: K=]"""
import sys,cv2,numpy as np,re,os
B=os.path.dirname(os.path.abspath(__file__)); o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[]
K=tuple(map(float,os.environ.get('K','0,0,1,1').split(','))); D=os.environ.get('D',B+'/../ref/f960')
for x in sys.argv[4:]:
    m=re.match(r'(\d+)(?:-(\d+)(?:/(\d+))?)?$',x); L+=range(int(m[1]),int(m[2] or m[1])+1,int(m[3] or 1))
R=[]
for f in L:
    a=cv2.imread(f'{D}/{f:05d}.jpg'); H,W=a.shape[:2]; a=a[int(K[1]*H):int(K[3]*H),int(K[0]*W):int(K[2]*W)]; a=cv2.resize(a,(w,int(w*a.shape[0]/a.shape[1])),interpolation=3); cv2.putText(a,str(f),(6,20),0,.6,(0,0,0),4); cv2.putText(a,str(f),(6,20),0,.6,(0,255,0),2); R.append(a)
while len(R)%c: R.append(R[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
