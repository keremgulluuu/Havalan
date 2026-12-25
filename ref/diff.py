import cv2,numpy as np,json
from concurrent.futures import ThreadPoolExecutor
def L(i): return cv2.resize(cv2.imread(f'f960/{i:05d}.jpg'),(320,180),interpolation=cv2.INTER_AREA).astype(np.int16)
with ThreadPoolExecutor(8) as p: F=list(p.map(L,range(1,4482)))
d=[0]+[float(np.abs(F[i]-F[i-1]).mean()) for i in range(1,len(F))]
json.dump(d,open('diff.json','w'))
print('dup',sum(x<0.02 for x in d))
print('cuts',[(i+1,round(d[i],1)) for i in range(1,len(d)-1) if d[i]>12 and d[i]>2.5*max(d[i-1],d[i+1])])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,a=plt.subplots(5,1,figsize=(20,15))
for k in range(5):
    a[k].plot(range(k*900+1,min(4481,k*900+900)+1),d[k*900:k*900+900],lw=.8); a[k].set_ylim(0,15); a[k].grid(); a[k].set_xticks(range(k*900,k*900+901,30)); a[k].tick_params(labelsize=7)
plt.tight_layout(); plt.savefig('sheets/diff.png',dpi=70)
