import json,re,subprocess,html
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('state.json')); K=[k for k in S if k!='links']; at={e['id']:(k,e) for k in K for e in S[k]}
bad=lambda e:any(b in e['source'] for b in('newworldencyclopedia','wikipedia.'))
T=[(k,e) for k in K for e in S[k] if len(e['note'].split())<=12 or bad(e)]
PC='/tmp/pages_all.json'; P=json.load(open(PC))
def g(u):
    r=subprocess.run(['curl','-sL','--compressed','-m','20','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','ignore')
    b,c=r.rsplit('\n',1); return u,c,re.sub(r'\s+',' ',html.unescape(re.sub(r'(?s)<(script|style).*?</\1>|<[^>]+>',' ',b)))[:400000]
U=sorted({u.strip() for k,e in T for u in e['source'].split(';')}-set(P)); print('events',len(T),'pages to fetch',len(U))
with ThreadPoolExecutor(12) as p:
    for u,c,t in p.map(g,U): P[u]=[c,t]
json.dump(P,open(PC,'w'))
stop=set('with that from into first their this have over under made using shown found makes used against between about after before'.split())
def cut(t,e):
    # the passages that mention the people, the year or the words of the title
    keys=[(n.split()[-1],3) for n in e['figures'].split(',') if n.strip()]+[(e['year'],2)]+[(w,1) for w in re.findall(r'[A-Za-z]{4,}',e['title']) if w.lower() not in stop]
    parts=[t[i:i+350] for i in range(0,min(len(t),200000),300)]; sc=[]
    for i,p in enumerate(parts):
        s=sum(v for w,v in keys if re.search(re.escape(w[:7]) if len(w)>7 else r'\b'+re.escape(w),p,re.I)); sc.append((s,-i))
    best=sorted(-i for s,i in sorted(sc,reverse=True)[:5] if s>=2); return ' … '.join(parts[i].strip() for i in best)
links={}
for l in S['links']:
    links.setdefault(l['from'],[]).append(f"led to {l['to']} {at[l['to']][1]['title']}: {l['why']}"); links.setdefault(l['to'],[]).append(f"built on {l['from']} {at[l['from']][1]['title']}: {l['why']}")
sets=[]; 
for i in range(0,len(T),20): sets.append(T[i:i+20])
have=0
for n,s in enumerate(sets):
    out=[];todo=[]
    for k,e in s:
        x=[]
        for u in e['source'].split(';'):
            u=u.strip(); c,t=P.get(u,['',''])
            if c=='200' and len(t)>1500 and 'newworldenc' not in u and 'wikipedia' not in u:
                q=cut(t,e)
                if len(q)>300: x.append(f'  FROM {u}\n  {q[:1700]}')
        have+=bool(x)
        out.append(f"=== {e['id']} | {e['title']} | {e['figures']} | {e['year']} {e['scale']} | branch {k}\nOLD NOTE: {e['note']}\nOLD SOURCE: {e['source']}{'   <-- NOT ALLOWED, find another' if bad(e) else ''}\nLINKS IT HAS: {' / '.join(links.get(e['id'],[])) or 'none'}\n"+('\n'.join(x) or '  (no saved text: open the page, or another one)')+'\n')
        todo.append({q:e[q] for q in('id','title','figures','year','scale')})
    m=101+n; json.dump(todo,open(f'cards/todo_3_{m}.json','w'),ensure_ascii=False,indent=1); open(f'cards/text_{m}.txt','w').write('\n'.join(out))
print('sets',len(sets),'101 to',100+len(sets),'| events with saved text',have)
import os; print([os.path.getsize(f'cards/text_{101+n}.txt')//1024 for n in range(len(sets))])
