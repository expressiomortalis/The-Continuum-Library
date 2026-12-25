# fi.py FILE : Commons file names, one per line -> licence, author, description; fills lic.json {name:{l,a,w,h,d}}
import sys,re,html,json,os,time,urllib.parse
from cs import g
P='/home/claude/data/r2/media/lic.json';D=json.load(open(P)) if os.path.exists(P) else {}
c=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<style.*?</style>|<[^>]+>',' ',s,flags=re.S))).strip()
for n in open(sys.argv[1]).read().splitlines():
    n=n.strip()
    if not n or n in D: 
        if n: print(n,'|',D[n]['l'],'|',D[n]['a'],'|',D[n]['d'][:160])
        continue
    r=g('https://en.wikipedia.org/wiki/File:'+urllib.parse.quote(n.replace(' ','_'))).replace('&#95;','_')
    f=lambda k:(lambda m:c(m[1]) if m else '')(re.search(k,r,re.S))
    R={c(x):c(y) for x,y in re.findall(r'fileinfo-paramfield[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>',r,re.S)}
    a=R.get('Author') or R.get('Artist') or R.get('Photographer') or '';d=R.get('Description','') or R.get('Title','')
    L=sorted(set(c(x) for x in re.findall(r'class="licensetpl_short"[^>]*>(.*?)</span>',r,re.S)));at=f(r'class="licensetpl_attr"[^>]*>(.*?)</span>')
    s=[[int(x.replace(',','')) for x in p] for p in re.findall(r'([\d,]+) × ([\d,]+) pixels',r)];w,h=max(s) if s else (0,0)
    D[n]=dict(l=' / '.join(L),a=(at or a)[:90],w=w,h=h,d=d[:400]);print(n,'|',D[n]['l'],'|',D[n]['a'],'|',D[n]['d'][:160],flush=True);json.dump(D,open(P,'w'),ensure_ascii=False);time.sleep(.5)
