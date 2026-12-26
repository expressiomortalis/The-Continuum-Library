# ebt.py PATH[|word,word] ... on stdin: first 420 characters of each EBSCO Research Starters page (after the summary heading), then sentences holding the words
import sys,re,html,subprocess
from concurrent.futures import ThreadPoolExecutor
def g(l):
    p,_,w=l.partition('|');p=p.strip()
    t=subprocess.run(['curl','-sL','-m','30','https://www.ebsco.com/research-starters/'+p],capture_output=True,text=True).stdout
    t=re.sub(r'(?s)<(script|style).*?</\1>','',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
    i=t.find('RESEARCH STARTER');s=t[i+16:i+470] if i>0 else 'NONE '+t[:80]
    o='## '+p+' '+s;S=re.split(r'(?<=[.!?]) ',t[i+470:])
    for x in w.split(','):
        x=x.strip()
        if x: 
            h=[y for y in S if x.lower() in y.lower()];o+='\n  ['+x+'] '+' … '.join(y[:230] for y in h[:2])
    return o
L=[l.strip() for l in sys.stdin if l.strip()]
with ThreadPoolExecutor(6) as e:
    for r in e.map(g,L): print(r)
