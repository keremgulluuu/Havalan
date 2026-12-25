import time,sys; from bulut import *
b=Bulut(1920,1080); t=time.time()
for i,k in enumerate([dict(),dict(ofs=61.9,dark=1.),dict(ofs=7.7),dict(ofs=88.3)]):
    a=b.kare(zaman=0.,**k); yaz(a,f'../cikti/t{i+1}.jpg')
print('sn',time.time()-t)
im=[cv2.imread(f'../cikti/t{i}.jpg') for i in (1,2,3,4)]
cv2.imwrite('../cikti/k.jpg',np.vstack([im[0],im[1]]+[np.hstack([cv2.resize(im[i],(960,540),interpolation=3) for i in (2,3)])]))
