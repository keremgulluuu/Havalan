"""python yerel.py <poz> <kare> x,y x,y ...  -> ekran pikselini düzlem koordinatına çevirir"""
import json,sys,numpy as np
def R(rx,ry,rz):
    rx,ry,rz=map(np.radians,(rx,ry,rz)); cx,sx,cy,sy,cz,sz=np.cos(rx),np.sin(rx),np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz)
    return np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
def Hm(P,p):
    r=R(*p[:3]); M=np.column_stack([r[:,0],r[:,1],p[3:]]); # nokta=(X,Y,1)
    K=np.array([[P,0,0],[0,P,0],[0,0,-1.]]) ; A=K@M; A[2]+= [0,0,P]; return A
def yerel(ad,f,pts):
    d=json.load(open(f'../ref/olcum/poz_{ad}.json')); H=np.linalg.inv(Hm(d['P'],d['f'][str(f)])); o=[]
    for x,y in pts: q=H@np.array([x-960,y-540,1.]); o.append((q[0]/q[2],q[1]/q[2]))
    return o
if __name__=='__main__':
    d=json.load(open(f'../ref/olcum/poz_{sys.argv[1]}.json')); print('P',round(d['P'],1))
    for a,(u,v) in zip(sys.argv[3:],yerel(sys.argv[1],int(sys.argv[2]),[tuple(map(float,a.split(','))) for a in sys.argv[3:]])): print(a,'->',round(u,1),round(v,1))
