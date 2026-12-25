# ızgara akışı: akis.py a b adim  (ref ve biz) px/kare
import cv2,numpy as np,sys,subprocess
F=[tuple(map(int,x.split(','))) for x in sys.argv[1:]]; L=sorted({f for p in F for f in p}); subprocess.run('python hi.py '+' '.join(map(str,L)),shell=True,stdout=subprocess.DEVNULL)
for n,p in(('ref','../ref/hi/%05d.jpg'),('biz','../cikti/on/%05d.jpg')):
    for a,b in F:
        A,B=[cv2.cvtColor(cv2.resize(cv2.imread(p%f),(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for f in(a,b)]
        fl=cv2.DISOpticalFlow_create(2).calc(A,B,None)*2/(b-a); print(n,a,b); 
        for y in range(0,540,108): print('   ',' '.join(f'{np.median(fl[y:y+108,x:x+160,0]):+5.1f},{np.median(fl[y:y+108,x:x+160,1]):+5.1f}' for x in range(0,960,160)))
