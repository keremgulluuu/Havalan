import cv2,numpy as np,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
W,H=480,270
def oku(f): return cv2.cvtColor(cv2.imread('../cikti/tam/%05d.jpg'%f,cv2.IMREAD_REDUCED_COLOR_4),6)
with T(8) as p: A=np.stack([cv2.resize(x,(W,H),interpolation=3) for x in p.map(oku,range(1,4482))])
np.save('../cikti/a480.npy',A)
r=subprocess.run(['ffmpeg','-v','error','-i','../ref/ref_4k.mp4','-vf',f'scale={W}:{H}:flags=area','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
B=np.frombuffer(r,'u1').reshape(-1,H,W); print(A.shape,B.shape)
d=lambda X:np.array([np.abs(X[i+1].astype('i2')-X[i]).mean() for i in range(len(X)-1)])
a,b=d(A),d(B); np.save('../cikti/da.npy',a); np.save('../cikti/db.npy',b)
def s(x,i): k=np.r_[x[max(0,i-4):i],x[i+1:i+5]]; return x[i]-np.max(np.sort(k)[:-1])
o=[]
for i in range(5,len(a)-5):
    q=s(a,i); m=max(s(b,j) for j in range(max(0,i-2),min(len(b),i+3)) if 5<=j<len(b)-5)
    if q>.3 and q>.25*a[i] and q>2*max(m,0): o.append((i+1,round(a[i],1),round(float(q),2),round(float(m),2)))
print(o); z=[i+1 for i in range(len(a)) if a[i]<.004]; print('donuk',len(z),z[:20])
