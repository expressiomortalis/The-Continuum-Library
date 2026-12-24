import json,re,collections,subprocess,html
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('state.json')); K=[k for k in S if k!='links']; at={e['id']:(k,e) for k in K for e in S[k]}
PC='/tmp/pages_all.json'; P=json.load(open(PC))
def g(u):
    r=subprocess.run(['curl','-sL','--compressed','-m','20','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','ignore')
    b,c=r.rsplit('\n',1); return u,c,re.sub(r'\s+',' ',html.unescape(re.sub(r'(?s)<(script|style).*?</\1>|<[^>]+>',' ',b)))[:400000]
U=sorted({u.strip() for k in K for e in S[k] for u in e['source'].split(';') if u.strip()}-set(P)); print('pages to fetch',len(U))
with ThreadPoolExecutor(12) as p:
    for u,c,t in p.map(g,U): P[u]=[c,t]
json.dump(P,open(PC,'w'))
linked={x for l in S['links'] for x in (l['from'],l['to'])}
un=[i for i in at if i not in linked]; print('without links',len(un),collections.Counter(at[i][0] for i in un))
sg=lambda e:{'Billion years ago':-1e9,'Million years ago':-1e6,'Thousand years ago':-1e3,'BCE':-1,'CE':1}[e['scale']]*float(e['year'])
txt={}
for i,(k,e) in at.items():
    t=[(u.strip(),P[u.strip()][1]) for u in e['source'].split(';') if P.get(u.strip(),['',''])[0]=='200' and len(P[u.strip()][1])>1500]
    if t: txt[i]=t
print('events with text',len(txt),'| unlinked with text',sum(i in txt for i in un))
# what to look for: full names of people, and telling names from the title
names={}
for i,(k,e) in at.items():
    n=[x.strip() for x in e['figures'].split(',') if len(x.split())>1 and len(x.strip())>7]
    n+=[w for w in re.findall(r'\b[A-Z][\w’\'-]+(?: [A-Z][\w’\'-]+)+\b',e['title']) if len(w)>8]           # Magna Carta, World Cup ...
    n+=[w for w in re.findall(r'(?<!^)\b[A-Z][a-zA-Z-]{6,}\b',e['title'])]                                       # Esperanto, Sputnik ...
    names[i]=list(dict.fromkeys(n))
where=collections.defaultdict(set)
low={i:[(u,t) for u,t in v] for i,v in txt.items()}
allnames=collections.defaultdict(set)
for i,n in names.items():
    for x in n: allnames[x].add(i)
hit=collections.defaultdict(list)   # event -> (other event, name, snippet, whose page)
for j,v in low.items():
    for u,t in v:
        for x,own in allnames.items():
            p=t.find(x)
            if p<0: continue
            for i in own:
                if i==j: continue
                s=t[max(0,p-130):p+170]
                hit[(i,j)].append((x,s,u))
freq=collections.Counter(x for h in hit.values() for x,_,_ in h)
def leads(i):
    r=[]
    for (a,b),h in hit.items():
        if i not in(a,b): continue
        o=b if a==i else a; x,s,u=min(h,key=lambda z:freq[z[0]]); r.append((freq[x],o,x,s,u))
    r.sort(key=lambda z:z[0]); return r[:6]
order=[i for k in K for i in un if at[i][0]==k]; N=5; sets=[order[n::1] for n in range(1)]
size=-(-len(order)//20); chunks=[order[n:n+25] for n in range(0,len(order),25)]; tot=0
for c,ch in enumerate(chunks):
    out=[]
    for i in ch:
        k,e=at[i]; L=leads(i); tot+=bool(L)
        out.append(f"=== {i} | {e['title']} | {e['figures']} | {e['year']} {e['scale']} | {k}\nNOTE: {e['note']}\nSOURCE: {e['source']}")
        for f,o,x,s,u in L: out.append(f"  LEAD {o} | {at[o][1]['title']} | {at[o][1]['year']} {at[o][1]['scale']} | \"{x}\" on {u}\n     …{s}…")
        out.append('')
    m=201+c; json.dump([{'id':i} for i in ch],open(f'cards/todo_L_{m}.json','w')); open(f'cards/leads_{m}.txt','w').write('\n'.join(out))
import os; print('sets',len(chunks),'201 to',200+len(chunks),'| events with leads',tot,'| KB',[os.path.getsize(f'cards/leads_{201+c}.txt')//1024 for c in range(len(chunks))])
