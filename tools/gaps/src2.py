# src.py : lines "URL | word,word" on stdin -> the sentences of each page that hold those words (short). Checks sources cheaply.
import sys,re,html,subprocess
from concurrent.futures import ThreadPoolExecutor as T
def f(l):
    u,_,w=l.partition(' | ');u=u.strip();w=[x.strip().lower() for x in w.split(',') if x.strip()]
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0 (X11; Linux x86_64) Chrome/120','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','replace');c=r[-3:]
    t=re.sub(r'(?is)<(script|style|nav|footer|header)\b.*?</\1>',' ',r[:-4]);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
    if 'nobelprize' in u and 'facts' in u:
        i=t.find('Work ');t=t[t.find('Prize motivation'):][:1500] if i<0 else t[i:i+620].split(' Go to the top')[0];return f'## {c} {u}\n'+t
    S=[s for s in re.split(r'(?<=[.!?]) ',t) if any(x in s.lower() for x in w)] if w else [t[:500]]
    return f'## {c} {u}\n'+' … '.join(x[:330] for x in S[:7])
L=[l for l in sys.stdin.read().splitlines() if l.strip()]
with T(8) as p:
    for r in p.map(f,L): print(r[:1700])
