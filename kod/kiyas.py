"""python kiyas.py <çıktı.jpg> <sütun çift> <genişlik> kareler... : solda referans, sağda bizimki (kod yakala ile üretir)"""
import sys,subprocess,cv2,numpy as np,os,re
B=os.path.dirname(os.path.abspath(__file__)); os.chdir(B)
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[]
for x in sys.argv[4:]:
    m=re.match(r'(\d+)(?:-(\d+)/(\d+))?$',x); L+=range(int(m[1]),int(m[2] or m[1])+1,int(m[3] or 1))
r=subprocess.run(['node','yakala.mjs','../cikti/onz','1','jpg',*map(str,L)],capture_output=True,text=True,encoding='utf8'); print(r.stdout[-200:]); e=[x for x in (r.stdout+r.stderr).splitlines() if 'HATA' in x or 'rror' in x]; e and (print(chr(10).join(e[:3])), sys.exit(1))
R=[]
for f in L:
    a=cv2.resize(cv2.imread(f'../ref/f960/{f:05d}.jpg'),(w,w*9//16),interpolation=3); b=cv2.resize(cv2.imread(f'../cikti/onz/{f:05d}.jpg'),(w,w*9//16),interpolation=3)
    cv2.putText(a,str(f),(8,22),0,.7,(0,0,0),4); cv2.putText(a,str(f),(8,22),0,.7,(0,255,0),2); R.append(cv2.copyMakeBorder(np.hstack([a,b]),0,3,0,6,cv2.BORDER_CONSTANT,value=(0,0,0)))
while len(R)%c: R.append(R[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
