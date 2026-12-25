# ölçülen küre dönüşü -> film/kure4.js : kare 960..1190 için dönüş matrisi (1108 pozuna göre) ve ölçek
import numpy as np,json
from scipy.spatial.transform import Rotation as Ro
a5=np.load('../ref/olcum/logo_fit5.npz'); a3=np.load('../ref/olcum/logo_fit3.npz'); A0=int(a5['A0']); w5,l5=a5['w'],a5['l']
ax=-a3['a']; FR=a3['FR']; th=np.interp(np.arange(1036,1109),FR[::-1],a3['th'][::-1]); W={}
for f in range(1040,1108): W[f]=ax*(th[f-1036]-th[f-1035])
for f in range(A0,1040): W[f]=w5[f-A0]
for f in range(1034,1046): q=(f-1033)/13; W[f]=(1-q)*w5[f-A0]+q*ax*(th[f-1036] -th[f-1035] if f>=1036 else np.linalg.norm(w5[f-A0]))
u=w5[0]/np.linalg.norm(w5[0])
for f in range(960,A0): W[f]=u*np.interp(f,[960,970,979,988,A0],[.028,.045,.060,.080,.0941])
v0=np.linalg.norm(W[1106])
for f in range(1108,1191): W[f]=ax*max(.0006,v0*np.exp(-(f-1107)/9))
F=list(range(960,1191)); V=np.array([W.get(f,W[max(W)]) for f in F]); k=np.exp(-np.linspace(-2,2,9)**2); k/=k.sum(); V=np.stack([np.convolve(np.pad(V[:,i],4,'edge'),k,'valid') for i in range(3)],1)
M={1108:np.eye(3)}
for f in range(1108,1190): M[f+1]=Ro.from_rotvec(V[f-960]).as_matrix()@M[f]
for f in range(1107,959,-1): M[f]=Ro.from_rotvec(V[f-960]).as_matrix().T@M[f+1]
ls=np.exp(np.interp(F,[960,975,985,992,996,1000,1004,1008,1012,1016,1024,1036]+list(FR[::-1][8:]),np.r_[np.log([.80,.95,1.2,1.33,1.22,1.08,.985,.925,.895,.880,.872,.872]),a3['ls'][::-1][8:]])); ls=np.convolve(np.pad(ls,4,'edge'),k,'valid')
open('film/kure4.js','w').write('const KR4='+json.dumps(dict(a=960,M=[[round(float(x),5) for x in M[f].ravel()] for f in F],s=[round(float(x),4) for x in ls]),separators=(',',':'))+';')
print(np.linalg.norm(V,axis=1)[::12].round(4),ls[::12].round(3))
