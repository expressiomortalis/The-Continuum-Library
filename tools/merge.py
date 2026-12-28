import json,re,sys,glob,os
L=json.load(open('live.json')); old={e['id']:json.dumps(e,sort_keys=True) for k in L if k!='links' for e in L[k]}
CODE={'economics':'ECON','engineering':'ENG','earth':'EARTH','politics':'POL','religion':'REL','art':'ART','architecture':'ARCH','literature':'LIT','music':'MUS','language':'LANG','geography':'GEO','sport':'SPORT','media':'MEDIA','education':'EDU'}
M={'mathematics':'MATH','biology':'BIO','physics':'PHY','chemistry':'CHEM','history':'HIST','philosophy':'PHIL','computing':'COMP','psychology':'PSY','astronomy':'AST','medicine':'MED'}
def yr(e): return -int(e['year']) if e['scale']=='BCE' else int(e['year'])
def load(f):
    out=[]
    for l in open(f):
        l=l.strip()
        if not l: continue
        p=l.split('|'); assert len(p)==3,(f,l)
        y=int(p[2]); out.append({'id':'','title':p[0].strip(),'figures':p[1].strip(),'year':str(abs(y)),'scale':'BCE' if y<0 else 'CE','source':'','note':''})
    return sorted(out,key=yr)
N={'trunk':L['trunk']}
for k in L:
    if k in ('trunk','links'): continue
    cur=L[k]; new=load(f'more/{k}.txt'); c=M[k]
    slots={i:[] for i in range(len(cur)+1)}
    for e in new:
        i=sum(1 for x in cur if yr(x)<=yr(e)); slots[i].append(e)
    res=[]
    for i in range(len(cur)+1):
        s=slots[i]; n=len(s)
        if i==0: lo=int(cur[0]['id'].split('-')[1]); ids=[lo-60*(n-j) for j in range(n)]
        elif i==len(cur): hi=int(cur[-1]['id'].split('-')[1]); ids=[hi+60*(j+1) for j in range(n)]
        else:
            a,b=(int(cur[t]['id'].split('-')[1]) for t in (i-1,i)); ids=[a+round((b-a)*(j+1)/(n+1)) for j in range(n)]
        for e,d in zip(s,ids): e['id']=f'{c}-{d:04d}'; res.append(e)
        if i<len(cur): res.append(cur[i])
    N[k]=res
for k,c in CODE.items():
    ev=load(k+'.txt')
    for j,e in enumerate(ev): e['id']=f'{c}-{1000+60*j}'
    N[k]=ev
N['links']=L['links']
# checks
allv=[e for k in N if k!='links' for e in N[k]]
ids=[e['id'] for e in allv]; assert len(ids)==len(set(ids))
now={e['id']:json.dumps(e,sort_keys=True) for e in allv}
assert all(now[i]==old[i] for i in old),'live event changed'
for k in N:
    if k in('links','trunk'): continue
    n=[int(e['id'].split('-')[1]) for e in N[k]]; assert n==sorted(n),k
    y=[yr(e) for e in N[k]]
    for a,b in zip(N[k],N[k][1:]):
        if yr(a)>yr(b) and (a['id'] not in old or b['id'] not in old): print('order',k,a['id'],a['year'],b['id'],b['year'])
    print(k,len(N[k]),'min gap',min(b-a for a,b in zip(n,n[1:])))
from collections import defaultdict
t=defaultdict(list)
for e in allv:
    t[re.sub(r'\W+',' ',e['title'].lower())].append(e['id'])
    w=len(e['title'].split())
    if e['id'] not in old and (w<2 or w>8 or re.search(r'\d',e['title'])): print('title',w,e['id'],e['title'])
print('same title',[v for v in t.values() if len(v)>1])
new=[e for e in allv if e['id'] not in old]; print(len(allv),len(new))
for e in new:
    s=set(e['title'].split())
    for f in filter(None,e['figures'].split(', ')):
        last=f.split()[-1]
        if last in s and len(last)>3: print('name in title:',e['id'],e['title'],'|',f)
json.dump(N,open('merged.json','w'),ensure_ascii=False,indent=0)
hdr=''.join(open('/home/claude/site/data/events.js').readlines()[:2])
src=hdr+'const LIBRARY = {\n'+',\n'.join(f'"{k}": [\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in N[k])+'\n]' for k in N)+'\n};\n'
open('events.new.js','w').write(src)
