# iki filmin kare farkı eğrileri: donma, sıçrama, zamanlama
import subprocess,numpy as np,json
def oku(p,cmd):
    q=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf','scale=320:180:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE); a=np.frombuffer(q.stdout.read(),'u1').reshape(-1,180,320).astype('i2'); return a
A=oku('../ref/ref_4k.mp4',0); B=oku('../cikti/taslak.mp4',0); print(A.shape,B.shape); n=min(len(A),len(B))
da=np.abs(np.diff(A[:n],axis=0)).mean((1,2)); db=np.abs(np.diff(B[:n],axis=0)).mean((1,2)); np.save('../cikti/da.npy',da); np.save('../cikti/db.npy',db)
S=[1,267,583,723,963,1186,1381,1555,1758,1938,2164,2434,2752,2914,3140,3298,3436,3608,3672,3770,3874,3958,4091,4482]
for a,b in zip(S,S[1:]):
    x=np.log(da[a:b-2]+.02); y=np.log(db[a:b-2]+.02); k=np.ones(5)/5; xs,ys=[np.convolve(v,k,'same')-v.mean() for v in(x,y)]; L=range(-12,13); c=[np.corrcoef(xs[max(0,l):len(xs)+min(0,l)],ys[max(0,-l):len(ys)-max(0,l)])[0,1] for l in L]; i=int(np.argmax(c))
    print(f'{a}-{b-1}: iliski {c[12]:.2f} en iyi {c[i]:.2f} @ {-L[i]:+d} kare | ort hareket {da[a:b-2].mean():.2f} / {db[a:b-2].mean():.2f} | donuk kare {int((da[a:b-2]<.012).sum())} / {int((db[a:b-2]<.012).sum())}')
# sıçramalar: komşularına göre ani tepe
from numpy.lib.stride_tricks import sliding_window_view as W
def tepe(d): m=np.median(W(np.pad(d,4,'edge'),9),1); return [int(i+2) for i in np.where(d>4*m+1.2)[0]]
print('ref tepe',tepe(da)); print('biz tepe',tepe(db))
