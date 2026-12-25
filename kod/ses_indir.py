# Secilen gercek ses kayitlarini Mixkit'ten indirir (Mixkit Sound Effects Free License) -> kaynak/ses/NUMARA.wav
import sys, os, urllib.request, concurrent.futures as cf, soundfile as sf
UA = {'User-Agent': 'Mozilla/5.0'}; KL = '../varlik/sfx/'
def al(i):
    y = f'{KL}{i}.wav'
    if os.path.exists(y) and os.path.getsize(y) > 2000: return i, 'var'
    for u, s in ((f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}.wav', '.wav'), (f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3', '.mp3')):
        try: d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read(); break
        except Exception as e: h = str(e); d = None
    if d is None: return i, h
    g = f'{KL}{i}{s}'; open(g, 'wb').write(d)
    if s == '.mp3': os.system(f'ffmpeg -y -v error -i {g} {y}'); os.remove(g)
    return i, f'{sf.info(y).duration:.2f}'
with cf.ThreadPoolExecutor(3) as h: print(' '.join(f'{i}:{d}' for i, d in h.map(al, sys.argv[1:])))
