# check.py BRANCH.. : does every picture load from its own repo, with the right size?
import os,sys,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
L=[(b,n,os.path.getsize(f'/home/claude/data/pics/{b}/{n}')) for b in sys.argv[1:] for n in os.listdir(f'/home/claude/data/pics/{b}') if n.endswith('.webp')]
def ok(x):
    b,n,s=x
    try:
        r=urllib.request.urlopen(urllib.request.Request(f'https://expressiomortalis.github.io/continuum-images-{b}/{n}',method='HEAD'),timeout=30); return r.headers.get('Content-Type')=='image/webp' and int(r.headers.get('Content-Length',0))==s
    except Exception as e: return False
for t in range(8):
    with ThreadPoolExecutor(12) as p: R=list(p.map(ok,L))
    L2=[x for x,r in zip(L,R) if not r]; print('checked',len(L),'not ok',len(L2),sorted({x[0] for x in L2})[:20],flush=True)
    L=L2
    if not L: break
    time.sleep(25)
print('left',L[:5])
