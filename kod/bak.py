import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1],-1).astype('f4'); h,w=a.shape[:2]; s=900/h; a=cv2.resize(a,(int(w*s),900),interpolation=3); w=a.shape[1]
bg=cv2.resize(cv2.imread('../cikti/t1.jpg'),(1600,900))[:,100:100+w].astype('f4') if w<1500 else cv2.resize(cv2.imread('../cikti/t1.jpg'),(w,900)).astype('f4'); al=a[...,3:]/255; cv2.imwrite('../cikti/k.jpg',(a[...,:3]*al+bg*(1-al)).astype('u1'))
