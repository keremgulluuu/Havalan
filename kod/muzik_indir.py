import sys,os,time,urllib.request,concurrent.futures as cf
UA={'User-Agent':'Mozilla/5.0'}; K='../varlik/muzik/'
def al(i):
    y=f'{K}{i}.mp3'
    if os.path.exists(y) and os.path.getsize(y)>1e5: return i,'var'
    try: d=urllib.request.urlopen(urllib.request.Request(f'https://assets.mixkit.co/music/{i}/{i}.mp3',headers=UA),timeout=60).read(); open(y,'wb').write(d); time.sleep(.3); return i,f'{len(d)/1e6:.1f}'
    except Exception as e: return i,str(e)
L=[l.split('|')[0].split('/')[0] for l in open('../varlik/muzik/liste.txt',encoding='utf8') if '|' in l]
with cf.ThreadPoolExecutor(3) as h: r=list(h.map(al,L))
print(len(r),'hata:',[x for x in r if 'rror' in x[1] or 'timed' in x[1]][:10])
