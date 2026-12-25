"""Bulut çekimini pembe/lila gün batımı rengine çevirir. python gok.py dene"""
import cv2,numpy as np,sys
V='../varlik/mixkit/26108.mp4'
def egri(x,X,Y): return np.stack([np.interp(x,X,[y[c] for y in Y]) for c in range(3)],-1)
def bolum(a):
    a=a.astype('f4')/255; b,g,r=a[...,0],a[...,1],a[...,2]; lum=.3*r+.55*g+.15*b
    m=np.clip((b-r)*1.0,0,1); bul=np.clip(1-(b-r)/.42,0,1); return lum,cv2.GaussianBlur(bul,(0,0),1.2)
def lila(a):
    l,c=bolum(a); H,W=l.shape; y=np.linspace(0,1,H)[:,None]
    sky=np.stack([.735+.10*y+0*l,.66+.055*y+0*l,.835-.0*y+0*l],-1)+(l[...,None]-.28)*.55
    cl=egri(l,[.18,.40,.55,.70,.86,1],[(.66,.48,.66),(.76,.55,.71),(.85,.63,.76),(.93,.74,.83),(.985,.875,.92),(1,.97,.975)])
    c=np.clip(c*1.05,0,1)[...,None]**.8; return np.clip(sky*(1-c)+cl*c,0,1)
def gunbati(a):
    l,c=bolum(a); H,W=l.shape; y=np.linspace(0,1,H)[:,None]; x=np.linspace(0,1,W)[None]
    sky=np.stack([.50+.20*y+0*l,.42+.12*y+0*l,.60+.02*y+0*l],-1)+(l[...,None]-.28)*.7
    cl=egri(l,[.18,.36,.50,.64,.80,.93,1],[(.36,.27,.43),(.50,.36,.52),(.69,.45,.56),(.87,.58,.58),(.98,.76,.66),(1,.90,.79),(1,.97,.90)])
    c=np.clip(c*1.05,0,1)[...,None]**.8; return np.clip(sky*(1-c)+cl*c,0,1)
if __name__=='__main__':
    c=cv2.VideoCapture(V); R=[]
    for f in (0,60,120,200):
        c.set(1,f); a=cv2.resize(c.read()[1],(960,540),interpolation=3)
        R.append(np.hstack([lila(a),gunbati(a)]))
    cv2.imwrite('../cikti/g.jpg',(np.vstack(R)[...,::-1]*255).astype('u1'))
