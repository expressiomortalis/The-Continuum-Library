# check_prep.py: for every link, the passages in saved pages that best speak about both events -> check/set_NN.txt
import json,re,collections,glob,math,subprocess,html
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('state.json')); K=[k for k in S if k!='links']; at={e['id']:(k,e) for k in K for e in S[k]}; PC='/tmp/pages_all.json'; P=json.load(open(PC))
src={}
for f in sorted(glob.glob('cards/links_L_*.json')):
    for r in json.load(open(f)):
        for l in r['links']: src[f"{l['from']}>{l['to']}"]=l.get('source','').strip()
def g(u):
    r=subprocess.run(['curl','-sL','--compressed','-m','20','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','ignore')
    b,c=r.rsplit('\n',1); return u,c,re.sub(r'\s+',' ',html.unescape(re.sub(r'(?s)<(script|style).*?</\1>|<[^>]+>',' ',b)))[:400000]
U=sorted({u for u in src.values() if u.startswith('http')}-set(P)); print('fetch',len(U))
with ThreadPoolExecutor(16) as p:
    for u,c,t in p.map(g,U): P[u]=[c,t]
json.dump(P,open(PC,'w'))
ok=lambda u:P.get(u,['',''])[0]=='200' and len(P[u][1])>1500 and not P[u][1].lstrip().startswith('%PDF')
SW=set('the a an of and in to for by with from on as at was were is are it its that this which who had has have be been first made into their his her he she they one two new used more most than after before when where also but not no or other such could would'.split())
words=lambda s:{w[:7].lower() for w in re.findall(r"[A-Za-zÀ-ž][\w’'-]{3,}",s)}-{x[:7] for x in SW}
lowc={}
def low(u):
    if u not in lowc: lowc[u]=P[u][1][:200000]
    return lowc[u]
df=collections.Counter()
for u in P:
    if ok(u):
        for w in words(P[u][1][:200000]): df[w]+=1
N=sum(ok(u) for u in P); idf=lambda w:math.log(N/(1+df[w]))
def best(u,A,B,W):
    t=low(u); score=[]
    for m in re.finditer(r"[A-Za-zÀ-ž][\w’'-]{3,}",t):
        w=m[0][:7].lower()
        if w in A or w in B or w in W: score.append((m.start(),w))
    top=(0,0); j=0
    for i in range(len(score)):
        while score[i][0]-score[j][0]>420: j+=1
        s={w for _,w in score[j:i+1]}
        v=sum(idf(w) for w in s&A)+sum(idf(w) for w in s&B)+0.8*sum(idf(w) for w in s&W); v*=1.0 if (s&A and s&B) else 0.6
        if v>top[0]: top=(v,score[j][0])
    return top
out=[]; stat=collections.Counter()
for l in S['links']:
    a,b=at[l['from']][1],at[l['to']][1]; k=f"{a['id']}>{b['id']}"; A=words(a['title']+' '+a['figures']); B=words(b['title']+' '+b['figures']); W=words(l['why'])-A-B
    c=[]
    for u in dict.fromkeys([src.get(k,'')]+[x.strip() for e in (b,a) for x in e['source'].split(';')]):
        if u and ok(u):
            v,p=best(u,A,B,W)
            if v: c.append((v*(1.3 if u==src.get(k) else 1),u,low(u)[max(0,p-80):p+500]))
    c.sort(reverse=True); stat[min(len(c),2)]+=1
    s=f"=== {k} | {a['title']} ({a['year']} {a['scale']}) -> {b['title']} ({b['year']} {b['scale']})\nWHY: {l['why']}"
    if src.get(k) and not ok(src[k]): s+=f"\nFOUND ON (page not saved): {src[k]}"
    for v,u,t in c[:2]: s+=f"\n * {u}\n   …{t}…"
    out.append((k,s))
print('links with passages',stat); order=[x for x in out]; Z=60; n=0
for i in range(0,len(order),Z):
    n+=1; open(f'check/set_{n:02d}.txt','w').write('\n\n'.join(s for _,s in order[i:i+Z])); json.dump([k for k,_ in order[i:i+Z]],open(f'check/keys_{n:02d}.json','w'))
import os; print('sets',n,'KB',sum(os.path.getsize(f) for f in glob.glob('check/set_*.txt'))//1024)
