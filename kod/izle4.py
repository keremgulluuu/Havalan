# logo bulutu: 1108. karedeki kartları geriye doğru izle
import cv2,numpy as np,json
g=lambda f:cv2.cvtColor(cv2.imread(f'../ref/hi/{f:05d}.jpg'),cv2.COLOR_BGR2GRAY)
F0=1108; a=g(F0)
ad={'kurv':(920,240,1090,345),'payarc':(1395,510,1640,615),'paynote':(445,685,690,755),'signapay':(300,510,520,570),'corepay':(1305,820,1450,880),'maverick':(1180,750,1310,805),'kort_sag':(1540,320,1660,365),'adyen_alt':(1010,890,1130,940),'mentom':(440,360,600,410),'paysafe':(635,925,785,975),'priority':(1530,960,1670,1010),'syspay':(300,790,450,840),'authorize':(870,970,1010,1020),'kort_ust':(330,80,490,150),'kurv_ust':(690,60,820,115),'signa_ust':(915,115,1060,165)}
R={}
for k,(x0,y0,x1,y1) in ad.items():
    x0,y0,x1,y1=x0,y0,x1,y1; t0=a[y0:y1,x0:x1]; cx,cy,s=(x0+x1)/2,(y0+y1)/2,1.; vx=vy=0; P=[(F0,cx,cy,1.,1.)]; t=t0
    for f in range(F0-1,975,-1):
        b=g(f); best=None
        for q in np.linspace(.965,1.035,8) if f%2 else [1.]:
            w,h=int((x1-x0)*s*q),int((y1-y0)*s*q)
            if w<24 or h<10: continue
            tt=cv2.resize(t0,(w,h),interpolation=cv2.INTER_AREA); m=26; X0,Y0=int(cx+vx-w/2-m),int(cy+vy-h/2-m); X1,Y1=X0+w+2*m,Y0+h+2*m
            if X0<0 or Y0<0 or X1>1920 or Y1>1080: continue
            r=cv2.matchTemplate(b[Y0:Y1,X0:X1],tt,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
            if best is None or v>best[0]: best=(v,X0+l[0]+w/2,Y0+l[1]+h/2,s*q)
        if best is None or best[0]<.55: break
        nx,ny=best[1],best[2]; vx=.5*vx+.5*(nx-cx); vy=.5*vy+.5*(ny-cy); cx,cy,s=nx,ny,best[3]; P.append((f,round(cx,1),round(cy,1),round(s,3),round(best[0],2)))
    R[k]=P; print(k,len(P),'son',P[-1],'|',*[f'{p[0]}:{p[1]:.0f},{p[2]:.0f},{p[3]:.2f}' for p in P[::12]])
json.dump(R,open('../ref/olcum/logo_iz.json','w'))
