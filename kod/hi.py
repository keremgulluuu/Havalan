"""python hi.py kareler.. -> ref/hi/%05d.jpg (4K kaynaktan 1920)"""
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor as T
def g(f):
    o=f'../ref/hi/{f:05d}.jpg'
    if not os.path.exists(o): subprocess.run(['ffmpeg','-v','error','-ss',f'{(f-1)/60-0.004:.4f}','-i','../ref/ref_4k.mp4','-frames:v','1','-vf','scale=1920:-2','-q:v','2','-y',o])
with T(3) as t: list(t.map(g,map(int,sys.argv[1:])))
