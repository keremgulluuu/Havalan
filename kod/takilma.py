import numpy as np
a=np.load('../cikti/da.npy'); b=np.load('../cikti/db.npy'); o=[]
for i in range(3,len(a)-3):
    k=np.sort(np.r_[a[i-3:i],a[i+1:i+4]]); m=np.median(k)
    if m>.35 and a[i]<.45*m and a[i]<.6*k[1]: o.append((i+1,round(float(a[i]),2),round(float(m),2),round(float(b[i]),2)))
print(len(o),o)
