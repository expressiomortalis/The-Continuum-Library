# smart.py FILE : lines "0880 words" -> videos of the Smarthistory channel (art history teachers) for each
import sys,subprocess
from concurrent.futures import ThreadPoolExecutor
def g(l):
    k,q=l.split(' ',1);o=subprocess.run(['python3','yt.py','Smarthistory '+q],capture_output=True,text=True).stdout
    return k+' '+' ;; '.join(x[:95].replace('| Smarthistory ','') for x in o.splitlines() if '| Smarthistory |' in x)[:300]
with ThreadPoolExecutor(3) as e:
    for r in e.map(g,open(sys.argv[1]).read().strip().splitlines()): print(r,flush=True)
