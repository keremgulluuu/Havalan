# Mixkit ses efekti sayfalarindan ad, numara, sure listeler. python ses_ara.py KLASOR kategori...
import sys, re, html, time, os, urllib.request, concurrent.futures as cf
kl = sys.argv[1]; UA = {'User-Agent': 'Mozilla/5.0'}
def al(k):
    y = f'{kl}/{k}.html'
    if not os.path.exists(y):
        try: d = urllib.request.urlopen(urllib.request.Request(f'https://mixkit.co/free-sound-effects/{k}/', headers=UA), timeout=20).read()
        except Exception as e: return k, str(e), []
        open(y, 'wb').write(d)
    t = open(y, encoding='utf8', errors='replace').read(); L = []
    for m in re.finditer(r'active_storage/sfx/(\d+)/', t):
        i = m.group(1)
        if i in {q[0] for q in L}: continue
        b = t[max(0, m.start() - 2500):m.start() + 2500]; ad = re.findall(r'item-grid-card__title[^>]*>\s*([^<]+)<', b) or re.findall(r'<h2[^>]*>\s*(?:<[^>]+>)?\s*([^<]+)<', b); s = re.findall(r'(\d+:\d\d)', b); L.append((i, html.unescape(ad[-1]).strip() if ad else '?', s[-1] if s else ''))
    return k, 'tamam', L
with cf.ThreadPoolExecutor(3) as h:
    for k, d, L in h.map(al, sys.argv[2:]): print(f'## {k} ({d}, {len(L)})\n', '; '.join(f'{i} {a} {s}' for i, a, s in L))
