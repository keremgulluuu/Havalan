import cv2,numpy as np,sys
F=[int(x) for x in sys.argv[2:]]; o=[cv2.resize(cv2.imread('../cikti/on/%05d.jpg'%f),(1280,720),interpolation=3) for f in F]
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
