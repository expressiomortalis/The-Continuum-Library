# leads for a third round of links: only what the saved source pages say, no web. Events with no link or one link.
import json,re,collections,glob,html
S=json.load(open('state.json')); K=[k for k in S if k!='links']; at={e['id']:(k,e) for k in K for e in S[k]}; P=json.load(open('/tmp/pages_all.json'))
D={tuple(x.split('>')) for x in json.load(open('cards/links_drop.json'))}; have={frozenset((l['from'],l['to'])) for l in S['links']}|{frozenset(x) for x in D}
cnt=collections.Counter(x for l in S['links'] for x in (l['from'],l['to'])); seen=set()
for f in glob.glob('cards/leads_2*.txt'):
    for l in open(f):
        m=re.match(r'=== (\S+)',l)
        if m: cur=m[1]; continue
        m=re.match(r'\s+LEAD (\S+)',l)
        if m: seen.add(frozenset((cur,m[1])))
sg=lambda e:{'Billion years ago':-1e9,'Million years ago':-1e6,'Thousand years ago':-1e3,'BCE':-1,'CE':1}[e['scale']]*float(e['year'])
txt={i:[(u.strip(),P[u.strip()][1]) for u in e['source'].split(';') if P.get(u.strip(),['',''])[0]=='200' and len(P[u.strip()][1])>1500] for i,(k,e) in at.items()}
STOP=set('First Early Great World Modern Large General Study Structure Discovery Invention Development National International University Theory System Method Machine Women Children Human Animal Ancient Built Written Published Founded Opened India China Europe Britain England France Germany America American British Indian Chinese European French German Russian Japanese Greek Roman Africa African London Paris Black White Church State States United'.split())
names={}
for i,(k,e) in at.items():
    n=[]
    for x in e['figures'].split(','):
        x=re.sub(r'\(.*?\)','',x).strip(); w=x.split()
        if len(w)>1 and len(x)>7: n.append(x)
        if len(w)>1 and len(w[-1])>5 and w[-1][0].isupper(): n.append(w[-1])              # surnames too
    n+=[w for w in re.findall(r'\b[A-Z][\w’\'-]+(?: [A-Z][\w’\'-]+)+\b',e['title']) if len(w)>8]
    n+=[w for w in re.findall(r'(?<!^)\b[A-Z][a-zA-Z-]{6,}\b',e['title']) if w not in STOP]
    t=[w for w in re.findall(r'[a-z][a-z-]{4,}(?: [a-z][a-z-]{3,}){1,2}',e['title'])]; n+=t   # "natural selection", "electric light bulb"
    names[i]=list(dict.fromkeys(n))
own=collections.defaultdict(set)
for i,n in names.items():
    for x in n: own[x].add(i)
own={x:v for x,v in own.items() if len(v)<=3}
import ahocorasick
A=ahocorasick.Automaton()
for x in own: A.add_word(x,x)
A.make_automaton()
hit=collections.defaultdict(list); df=collections.Counter()
for j,v in txt.items():
    got={}
    for u,t in v:
        q=t[:250000]
        for end,x in A.iter(q):
            p=end-len(x)+1
            if (p and q[p-1].isalnum()) or (end+1<len(q) and q[end+1].isalnum()): continue
            got.setdefault(x,[]).append((p,u,t))
    for x,h in got.items():
        df[x]+=1
        for i in own[x]:
            if i!=j:
                h=[z for z in h if ' m read' not in z[2][max(0,z[0]-400):z[0]+400]]
                if not h: continue
                p,u,t=h[0]; hit[(i,j)].append((x,len(h),t[max(0,p-170):p+230],u))
lead=collections.defaultdict(list)
for (i,j),h in hit.items():
    f=frozenset((i,j))
    if f in have or f in seen: continue
    h=[z for z in h if df[z[0]]<=25]
    if not h: continue
    x=min(h,key=lambda z:df[z[0]]); score=df[x[0]]-2*min(x[1],5)-3*(len(h)-1)
    for a,b in ((i,j),(j,i)): lead[a].append((score,b,x))
few=[i for i in at if cnt[i]<=1]; print('events with 0 or 1 link',len(few),'| with leads',sum(bool(lead[i]) for i in few),'| leads',sum(min(5,len(lead[i])) for i in few))
done=set(); todo=[]
for i in sorted(few,key=lambda i:(cnt[i],K.index(at[i][0]))):
    L=[]
    for sc,o,x in sorted(lead[i],key=lambda z:z[0]):
        f=frozenset((i,o))
        if f in done or o in {l[1] for l in L}: continue
        L.append((sc,o,x)); done.add(f)
        if len(L)==4: break
    if L: todo.append((i,L))
print('events to do',len(todo),'pairs',len(done),collections.Counter(cnt[i] for i,_ in todo))
json.dump([(i,[(o,x) for _,o,x in L]) for i,L in todo],open('cards/round3.json','w'))
N=30; print('sets',N)
order=sorted(todo,key=lambda z:(cnt[z[0]],K.index(at[z[0]][0]))); size=-(-len(order)//N)
for c in range(N):
    ch=order[c*size:(c+1)*size]; out=[]
    for i,L in ch:
        k,e=at[i]; out.append(f"=== {i} | {e['title']} | {e['figures']} | {e['year']} {e['scale']}\n{e['note'][:260]}")
        for sc,o,x in L:
            f=at[o][1]; out.append(f"  * {o} | {f['title']} | {f['year']} {f['scale']} | {x[3]}\n    …{x[2]}…")
        out.append('')
    m=501+c; json.dump([{'id':i} for i,_ in ch],open(f'cards/todo_L_{m}.json','w')); open(f'cards/leads_{m}.txt','w').write('\n'.join(out))
import os; print('KB per set',[os.path.getsize(f'cards/leads_{501+c}.txt')//1024 for c in range(N)])
