import cv2,numpy as np
D='../varlik/brulor/'; bg=cv2.GaussianBlur(cv2.resize(cv2.imread('../cikti/t1.jpg'),(1600,900)),(0,0),14).astype('f4')
def ov(n): a=cv2.imread(D+n+'.png',-1).astype('f4'); a=cv2.resize(a,(1600,900)); al=a[...,3:]/255; return a[...,:3]*al,al
s,al=ov('sicak'); v,_=ov('alev'); z,az=ov('buz')
o=[bg*(1-al)+s+v,bg*(1-az)+z]; cv2.imwrite('../cikti/k.jpg',np.vstack([np.clip(x,0,255) for x in o]).astype('u1'))
