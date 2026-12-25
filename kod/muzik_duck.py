# müziği anlatımın altında kısar -> cikti/muzik_v.wav
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
m,sr=sf.read('../cikti/muzik.wav'); v,_=sf.read('../cikti/voiceover_tr.wav'); n=len(m); v=np.pad(v,((0,max(0,n-len(v))),(0,0)))[:n]; e=np.abs(v[:,0]); w=480; k=e[:n//w*w].reshape(-1,w).max(1)>.03
k=np.convolve(k,np.ones(41),'same')>0   # cümle içi boşlukları doldur (±0.2 sn)
g=k.astype(float); T=np.arange(len(g)); o=np.zeros_like(g); x=0.
for i in range(len(g)): j=min(i+12,len(g)-1); a=.10 if g[j]>x else .022; x+=(g[j]-x)*a; o[i]=x
o=np.interp(np.arange(n)/w,T+.5,o)[:,None]
b=sosfiltfilt(butter(2,[700,4500],'band',fs=sr,output='sos'),m,axis=0)   # konuşma bandı biraz daha fazla iner
y=(m-b*o*.30)*10**(-5.0*o/20); sf.write('../cikti/muzik_v.wav',y,sr,subtype='PCM_24'); print('konuşma oranı',o.mean().round(2),sr,n/sr)
