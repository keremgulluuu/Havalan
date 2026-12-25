import cv2,numpy as np,json
from yerel import *
P=2955.3; rx=np.radians(3.8); X,Y=-574.25,-304.0
yy,zz=Y*np.cos(rx),Y*np.sin(rx); D={}
for f in range(3438,3601):
    im=cv2.imread(f'../ref/f960/{f:05d}.jpg')[:,:560,::-1].astype(int); r,g,b=im[...,0],im[...,1],im[...,2]
    m=((r>190)&(g<100)&(b>90)&(b<205)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)))
    n,l,s,c=cv2.connectedComponentsWithStats(m); q=[i for i in range(1,n) if 130<s[i,0]<186 and 48<s[i,2]<66 and 40<s[i,3]<66]
    if not q: continue
    x,y,w,h=s[q[0]][:4]; 
    if y<=1 or y+h>=539: continue
    # alt-piksel: kenar ortalamaları
    cx,cy=(x+w/2)*2,(y+h/2)*2; S=(960-cx)/576; D[f]=(cy-540+382*S,S)
F=np.array(sorted(D)); A=np.array([D[f] for f in F]); print(len(F),F[0],F[-1])

i=np.linspace(0,len(F)-1,40).astype(int)
print(' '.join('%d:%.0f/%.3f'%(F[j],*A[j]) for j in i))
from scipy.signal import savgol_filter as sg
G=np.arange(F[0],F[-1]+1); y=np.interp(G,F,A[:,0]); S=np.interp(G,F,A[:,1]); y=sg(y,7,3); S=sg(S,25,2)
q=json.load(open('../ref/olcum/kasa2.json')) if 0 else 0
c=np.polyfit(G[-16:],y[-16:],2); print('uc',[round(np.polyval(c,f)) for f in (3595,3600,3603,3605,3607)],'S',S[-1])
o={}
for f in range(F[0],F[-1]+1,3): o[f]=[round(float(y[f-F[0]]),2),round(float(S[f-F[0]]),4)]
print(json.dumps(o).replace('"','').replace(' ',''))
