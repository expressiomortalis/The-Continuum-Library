# unesco.py ID... : prints the start of the English text of UNESCO World Heritage pages
import sys,re,html,subprocess
from concurrent.futures import ThreadPoolExecutor as T
def f(i):
    r=subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0 Chrome/120',f'https://whc.unesco.org/en/list/{i}/'],capture_output=True).stdout.decode('utf8','replace')
    t=re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',r);t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
    k=t.find('Brief synthesis');n=(re.search(r'<title>(.*?)</title>',r,re.S) or [0,'?'])[1].strip()[:50]
    j=t.find(' English French');
    return f'## {i} {n}: '+(t[k+15:k+15+int(N)] if k>0 else t[t.find('Description is available')-600:][:700])
N=950
with T(6) as p:
    for r in p.map(f,sys.argv[1:]): print(r)
