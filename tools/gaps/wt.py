# wt.py : stdin "URL | regex" -> title + hits with context (wisdomlib and other pages)
import sys,re,html,subprocess
for l in sys.stdin:
    if '|' not in l: continue
    u,k=[x.strip() for x in l.split('|',1)]
    t=subprocess.run(['curl','-sL','-m','40','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout
    T=re.search('<title>(.*?)</title>',t,re.S);t=html.unescape(re.sub('<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',t)));t=re.sub(r'\s+',' ',t)
    print('##',u.split('/')[-1],(html.unescape(T.group(1)) if T else '?')[:90])
    for m in list(re.finditer(k,t))[:3]: print('   ',t[max(0,m.start()-170):m.end()+230])
