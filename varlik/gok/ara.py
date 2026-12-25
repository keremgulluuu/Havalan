import urllib.request,urllib.parse,json,os,cv2,numpy as np
UA={'User-Agent':'Mozilla/5.0 (cloud photo search)'}
def al(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
R=[]
for q in ('above clouds sunset','sea of clouds sunset','clouds aerial sunset pink','cumulus clouds sunset from airplane','sunset clouds from plane window','pink clouds aerial','dramatic cumulus sunset sky','cloudscape sunrise above'):
    try:
        for s in range(0,30,30):
            u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=30,gsroffset=s,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=400,iiextmetadatafilter='LicenseShortName|Artist'))
            for p in json.loads(al(u)).get('query',{}).get('pages',{}).values():
                i=p['imageinfo'][0]; L=i['extmetadata'].get('LicenseShortName',{}).get('value','')
                if i['width']>=3500 and i['width']>i['height'] and (L.startswith('CC0') or 'ublic domain' in L or L.startswith('CC BY 4') or L.startswith('CC BY 2') or L.startswith('CC BY 3')): R.append(dict(ad=p['title'],u=i['url'],t=i['thumburl'],w=i['width'],h=i['height'],L=L,k='wm'))
    except Exception as e: print(q,e)
    try:
        for x in json.loads(al('https://api.openverse.org/v1/images/?'+urllib.parse.urlencode(dict(q=q,license='cc0,pdm',size='large',page_size=20))))['results']:
            if (x.get('width') or 0)>=3000 and x['width']>x['height']: R.append(dict(ad=x['title'],u=x['url'],t=x['thumbnail'],w=x['width'],h=x['height'],L=x['license'],k='ov'))
    except Exception as e: print('ov',q,e)
g=set(); S=[x for x in R if not (x['u'] in g or g.add(x['u']))]; json.dump(S,open('../varlik/gok/ara/liste.json','w')); print(len(S)); T=[]
import time
for n,x in enumerate(S):
    try: a=cv2.imdecode(np.frombuffer(al(x['t']),'u1'),1); a=cv2.resize(a,(310,200)); cv2.putText(a,str(n)+' '+x['L'][:8],(4,16),0,.5,(0,255,0),1); T.append(a)
    except Exception as e: pass
    time.sleep(.15)
while len(T)%8: T.append(T[0]*0)
for i in range(0,len(T),56): cv2.imwrite(f'../cikti/g{i//56}.jpg',np.vstack([np.hstack(T[j:j+8]) for j in range(i,min(i+56,len(T)),8)]))
