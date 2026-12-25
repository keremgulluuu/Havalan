# Mixkit müzik sayfalarından ad, sanatçı, numara, süre
import re,html,urllib.request,time,sys
UA={'User-Agent':'Mozilla/5.0'}; G={}
for k in sys.argv[1:]:
    for s in range(1,4):
        try: t=urllib.request.urlopen(urllib.request.Request(f'https://mixkit.co/free-stock-music/{k}/'+(f'?page={s}' if s>1 else ''),headers=UA),timeout=20).read().decode('utf8','replace')
        except Exception as e: print(k,s,e); break
        n=0
        for m in re.finditer(r'assets\.mixkit\.co/music/(?:preview/)?([\w\-/]+?)\.mp3',t):
            if m.group(1) in G: continue
            b=t[max(0,m.start()-3000):m.start()+3000]; ad=re.findall(r'item-grid-card__title[^>]*>\s*(?:<[^>]+>\s*)?([^<]+)<',b); su=re.findall(r'\b(\d:\d\d)\b',b)
            G[m.group(1)]=(html.unescape(ad[0]).strip() if ad else '?',su[0] if su else '',k); n+=1
        time.sleep(.4)
        if not n: break
print(len(G))
for a,v in G.items(): print(a,*v,sep='|')
