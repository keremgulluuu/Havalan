import numpy as np,json
from scipy.interpolate import PchipInterpolator,UnivariateSpline
P=[(1553,-.19),(1555,0),(1557,.19),(1559,.318),(1561,.519),(1563,.697),(1564,.775),(1565,.842),(1567,.895),(1568,.936),(1569,.959),(1571,.970),(1572,.966),(1573,.944),(1574,.915),(1576,.877),(1577,.835),(1578,.79),(1579,.747),(1581,.704),(1582,.66),(1583,.62),(1585,.588),(1586,.563),(1587,.546),(1588,.534),(1590,.5335),(1592,.534),(1595,.535),(1600,.535)]
x,y=np.array(P).T; s=UnivariateSpline(x-.4,y,k=4,s=len(x)*.011**2); f=np.arange(1554,1601,.25); v=s(f)-.535; w=np.clip((f-1585)/6,0,1); w=w*w*(3-2*w); v=v*(1-w)
json.dump(dict(f=f.tolist(),v=v.round(5).tolist()),open('../ref/olcum/don8.json','w')); print([(int(a),round(float(b),3)) for a,b in zip(f[4::8],v[4::8])])
