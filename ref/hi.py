import sys,subprocess
from concurrent.futures import ThreadPoolExecutor
import os
os.makedirs('hi',exist_ok=True)
def g(f):
    o=f'hi/{f:05d}.jpg'
    if not os.path.exists(o): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{(f-1)/60:.5f}','-i','ref_4k.mp4','-frames:v','1','-vf','scale=1920:-2:flags=area','-q:v','2',o])
with ThreadPoolExecutor(4) as p: list(p.map(g,map(int,sys.argv[1:])))
