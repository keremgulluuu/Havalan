import json,numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator as Pc
from scipy.signal import savgol_filter as sg
from yerel import Hm,yerel
P=2786.0
dT=json.load(open('../ref/olcum/poz_takvim.json'));dF=json.load(open('../ref/olcum/poz_fis.json'))
def iz(H,p): z=H@np.array([*p,1.]); return np.array([z[0]/z[2]+960,z[1]/z[2]+540])
L=[(-310.8,-140),(357.7,-124.9),(-309.7,-38.5),(358.7,-27.7),(-308.7,63.4),(358.5,70.3),(-307.7,163.4),(358.2,167.8)]
fr=sorted(int(k) for k in dF['f'] if int(k)>=3797)[::5]; S={f:np.array([iz(Hm(dF['P'],dF['f'][str(f)]),p) for p in L]) for f in fr}
# sabit: geniÅŸlik W; bilinmeyen: xL,y0,aralÄ±k + pozlar

XL,Y0=-310.,-118.
def coz(W,D):
    v=np.array([14,5,-.3,-6,14,0.]);V=[];C=0
    for f in fr:
        def art(p,on=v.copy()):
            H=Hm(P,p); return np.concatenate([(iz(H,(XL+(j%2)*W,Y0+(j//2)*D))-q) for j,q in enumerate(S[f])]+[(p-on)*np.array([.05,.05,.3,.002,.002,.0005])])
        s=least_squares(art,v,max_nfev=200); v=s.x; V.append(v); C+=s.cost
    return C,np.array(V)

def poz(pts,scr,v):
    def art(p,on=np.array(v)):
        H=Hm(P,p); return np.concatenate([iz(H,a)-b for a,b in zip(pts,scr)]+[(p-on)*np.array([.15,.15,.4,.01,.01,.003])])
    s=least_squares(art,v); return s.x,s.cost
G0=yerel('takvim',3745,[(750,652),(746,776),(742,902),(739,1033),(1169,652),(1172,776),(1176,902),(1180,1033)])
C,V=coz(625,90); print(round(C)); 
g,c=poz(G0,[(760,662),(759,790),(758,921),(757,1055),(1173,663),(1176,787),(1180,916),(1184,1048)],[20,2.5,-.6,-5,16,-20]); print('3778',g.round(2),c)
K={f:np.array(dT['f'][str(f)]) for f in range(3690,3773)}
F=np.array(list(range(3690,3773))); A=np.array([K[f] for f in F])
A=np.column_stack([sg(A[:,i],11,2) for i in range(6)])
A[:,3]=np.where(A[:,3]>-20,A[:,3],A[:,3])
ff=np.array(fr); VV=V
kf=np.concatenate([F[:80:4],[3769,3778],ff]); Y=np.vstack([A[:80:4],A[79],g,VV]); 
from scipy.interpolate import CubicSpline,UnivariateSpline
T=np.arange(3690,3874); O=np.column_stack([Pc(kf,Y[:,i],extrapolate=True)(T) for i in range(6)])
O=np.column_stack([sg(O[:,i],9,2) for i in range(6)])
# 3690 öncesi: Oct sağ ucu ve sütunlardan (elle ölçüm)
pre=[]; loc=yerel('takvim',3745,[(550,480),(546,561),(753,561)])
o0=O[2]
for f,xr,yo in ((3676,200,960),(3680,239,840),(3684,281,723),(3688,333,612)):
    def art(p):
        H=Hm(P,[*rr,-10,p[0],p[1]]); z=iz(H,loc[0]); return z-np.array([xr,yo])
    t=(f-3690)/14.; rr=[7.4+7.5*t if f<3688 else 7.4,-.8,.1]; s=least_squares(art,[150,1000]); pre.append([*rr,-10,*s.x]); print(f,np.round(pre[-1],1),s.cost)
KK=np.array([3676,3680,3684,3688,*range(3692,3700,2)]); YY=np.vstack([np.array(pre),O[[2,4,6,8]]])
Q=np.column_stack([Pc(KK,YY[:,i])(np.arange(3676,3692)) for i in range(6)])
O=np.vstack([Q,O[2:]]); O=np.column_stack([sg(O[:,i],7,2) for i in range(6)])
for f in range(3676,3874,8): print(f,O[f-3676].round(1))
json.dump(dict(P=P,a=3676,v=O.round(3).tolist()),open('../ref/olcum/tak2.json','w'))
# yerel içerik noktaları
def ye(f,pts):
    H=np.linalg.inv(Hm(P,O[f-3676])); return ' | '.join('%d,%d>%.0f,%.0f'%(x,y,*(lambda q:(q[0]/q[2],q[1]/q[2]))(H@np.array([x-960,y-540,1.]))) for x,y in pts)
print('takvim 3745',ye(3745,[(313,478),(550,478),(1445,474),(1676,474),(338,561),(1580,561),(330,652),(1589,652),(750,652),(653,651),(847,651),(749,599),(749,703),(960,640),(891,684),(1029,684),(960,669),(960,699),(990,508),(873,503),(1108,513),(818,648),(1087,652),(952,571),(963,729),(296,1032),(319,776),(1244,378),(250,367),(1670,367),(170,480),(1748,480)]))
print('3700',ye(3700,[(326,460),(1680,457),(996,497),(710,675),(960,664),(871,596)]))
print('fis 3842',ye(3842,[(671,257),(765,263),(718,208),(718,305),(789,253),(1051,276),(789,300),(1087,326),(670,401),(786,404),(1253,444),(670,440),(1255,485),(670,488),(1258,525),(670,711),(1268,736),(670,848),(1059,855),(703,848),(732,850),(860,812),(860,886),(610,540),(1311,540),(584,540),(1319,540),(950,177),(950,167),(950,947),(950,978)]))
print('3800',ye(3800,[(663,262),(760,262),(711,214),(711,310),(783,254),(1057,264),(659,451),(1272,465),(589,540),(1337,540),(566,540),(1350,540),(960,170),(960,160),(960,942),(960,970)]))

# kart kutusu (dış sol,üst,sağ,alt ekran) -> yerel
for f,l,t,r,b in ((3774,(440,300),(960,(100)*3.17),(1645,300),(960,1300)),(3776,(310,500),(940,(431-341)*3.17),(1610,500),(960,1200)),(3778,(378,600),(960,257),(1540,600),(960,1130)),(3780,(425,600),(960,(413-341)*3.17),(1500,600),(960,1082)),(3782,(458,600),(960,(748.5-681)*3.17),(1465,600),(960,1062)),(3784,(484,600),(960,(743.500-681)*3.17),(1435,600),(960,1043)),(3786,(498,600),(960,(741-681)*3.17),(1415,600),(960,1030)),(3789,(519,600),(960,(1078-1022)*3.17),(1392,600),(960,1002)),(3792,(540,600),(960,(1076-1022)*3.17),(1374,600),(960,986)),(3795,(550,600),(960,(1074.500-1022)*3.17),(1361,600),(960,973)),(3799,(564,600),(960,(1413-1363)*3.17),(1352,600),(960,967)),(3804,(571,600),(960,(1412-1363)*3.17),(1343,600),(960,966))):
    print('kutu',f,ye(f,[l,t,r,b]))
for f,x,y in ((3766,977,496),(3770,941,468),(3772,905,434),(3774,855,393),(3776,813,353),(3778,783,329),(3780,763,311),(3782,748,298),(3784,738,288),(3786,731,282),(3789,720,271),(3792,715,268),(3795,711,265),(3800,711,262)): print('ikon',f,ye(f,[(x,y)]))
