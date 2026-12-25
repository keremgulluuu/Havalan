# "Havalan" logosu: 800 ağırlık harf eğrileri + kesik + rüzgâr kuyruğu -> film/logo.js
from fontTools.ttLib import TTFont; from fontTools.varLib.instancer import instantiateVariableFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen; from fontTools.pens.boundsPen import BoundsPen
import json
f=instantiateVariableFont(TTFont('../varlik/font/pjs.ttf'),{'wght':800}); gs=f.getGlyphSet(); cm=f.getBestCmap(); U=f['head'].unitsPerEm; s=1000/U; tr=-52
x=0; L=[]
for i,c in enumerate('Havalan'):
    g=cm[ord(c)]; b=BoundsPen(gs); gs[g].draw(b); 
    if i==0: x=-b.bounds[0]*s
    p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'); gs[g].draw(TransformPen(p,(s,0,0,-s,x,0))); L.append(dict(c=c,d=p.getCommands(),x0=round(x+b.bounds[0]*s,1),x1=round(x+b.bounds[2]*s,1),y0=round(-b.bounds[3]*s,1))); x+=gs[g].width*s+tr
open('film/logo.js','w',encoding='utf8').write('const LOGO='+json.dumps(L)+';\n'); print([(l['c'],l['x0'],l['x1'],l['y0']) for l in L])
