# wi.py FILE [n]: lines "ID | Article ; Article" -> the Commons pictures used in those English encyclopedia articles, with their captions (only to FIND pictures, never as a source)
import sys,re,html,urllib.parse,time
from cs import g
c=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<style.*?</style>|<[^>]+>',' ',s,flags=re.S))).strip()
N=int(sys.argv[2]) if len(sys.argv)>2 else 7
for l in open(sys.argv[1]).read().splitlines():
    if '|' not in l: continue
    i,q=l.split('|',1)
    for a in q.split(';'):
        r=g('https://en.wikipedia.org/wiki/'+urllib.parse.quote(a.strip().replace(' ','_')));o=[];seen=set()
        for m in re.finditer(r'<img[^>]*?resource="[^"]*File:([^"]+)"[^>]*>',r):
            x=m[0];f=html.unescape(urllib.parse.unquote(m[1])).replace('_',' ');k0=lambda a:(re.search(a+r'="([^"]*)"',x) or [0,''])[1]
            w,h=int(k0('data-file-width') or 0),int(k0('data-file-height') or 0)
            if f in seen or '/commons/' not in k0(' src') or f.lower().endswith(('.svg','.gif','.ogv','.webm','.ogg','.pdf')): continue
            if w and max(w,h)<420: continue
            seen.add(f);t=r[m.end():m.end()+2500];k=re.search(r'<figcaption>(.*?)</figcaption>|class="infobox-caption"[^>]*>(.*?)</div>|class="thumbcaption"[^>]*>(.*?)</div>|class="gallerytext"[^>]*>(.*?)</div>',t,re.S)
            o.append(f"{f} [{w}x{h}] {c(next(x for x in k.groups() if x))[:90] if k and any(k.groups()) else ''}")
        print(i.strip(),'~',a.strip()+':',' ;; '.join(o[:N]) or f'- ({len(r)})',flush=True);time.sleep(.6)
