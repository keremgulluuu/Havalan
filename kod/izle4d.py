import cv2,numpy as np,json
g=lambda f:cv2.cvtColor(cv2.imread(f'../ref/hi/{f:05d}.jpg'),cv2.COLOR_BGR2GRAY)
F0=1009; a=g(F0); G={f:g(f) for f in range(966,1066)}
L=dict(airwallex=(187,87,64,18),payarc_k=(265,104,32,12),nexio=(502,104,36,12),nuvei=(461,213,32,12),kort=(520,250,40,18),signapay=(157,275,38,12),finix=(270,287,34,14),netevia=(240,320,60,16),priority=(95,219,60,16),priority_k=(80,259,40,12),syspay=(368,256,34,14),nmi=(506,279,34,14),airwallex_k=(585,271,42,12),payarc=(412,328,38,14),mentom=(464,71,70,20),adyen=(192,60,32,12),mentom_k=(356,57,38,14),maverick=(91,93,38,12))
R={}
for k,(x,y,w,h) in L.items():
    x,y,w,h=[v*3.028 for v in(x,y,w,h)]; t0=a[int(y-h/2):int(y+h/2),int(x-w/2):int(x+w/2)]; P=[]
    for yon in(-1,1):
        cx,cy,s,vx,vy=x,y,1.,0,0; vv=[]
        for f in range(F0+(yon>0),966 if yon<0 else 1065,yon):
            b=G[f]; best=None
            for q in np.linspace(.95,1.05,9):
                W,H=int(w*s*q),int(h*s*q)
                if W<22 or H<9: continue
                tt=cv2.resize(t0,(W,H),interpolation=cv2.INTER_AREA); m=70 if abs(f-F0)<3 else 22; X0,Y0=int(cx+vx-W/2-m),int(cy+vy-H/2-m); X1,Y1=X0+W+2*m,Y0+H+2*m
                if X0<0 or Y0<0 or X1>1920 or Y1>1080: continue
                r=cv2.matchTemplate(b[Y0:Y1,X0:X1],tt,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
                if best is None or v>best[0]: best=(v,X0+l[0]+W/2,Y0+l[1]+H/2,s*q)
            if best is None or best[0]<.72: break
            if f!=F0: vx,vy=best[1]-cx,best[2]-cy
            cx,cy,s=best[1],best[2],best[3]; P.append((f,round(cx,1),round(cy,1),round(s,3),round(float(best[0]),2)))
    P.sort(); R[k]=P; print(k,len(P),*[f'{p[0]}:{p[1]:.0f},{p[2]:.0f},{p[3]:.2f}' for p in P[::7]])
json.dump(R,open('../ref/olcum/logo_iz2.json','w'))
