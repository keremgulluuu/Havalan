import sys,cProfile,pstats,time
f=int(sys.argv[1]); sys.argv=['x','3840','1']; t=time.time(); src=open('plaka8.py',encoding='utf8').read().split("if __name__=='__main__':")[0]; exec(compile(src,'p8','exec')); print('yük',time.time()-t); kare(f); print('ilk',time.time()-t)
p=cProfile.Profile(); p.enable(); t=time.time(); kare(f+1); p.disable(); print('ikinci',time.time()-t); pstats.Stats(p).sort_stats('tottime').print_stats(14)
import psutil; print(psutil.Process().memory_info().rss/1e9,'GB',psutil.virtual_memory().available/1e9)
