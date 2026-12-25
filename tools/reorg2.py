# reorg2.py OLD.json NEW.json [--files] : second round (25 Dec 2026): 27 events to the right branch, one duplicate merged
import json,re,sys,os,subprocess
T={'astronomy':'PHY-1090 PHY-1150 PHY-1180 PHY-1210 PHY-2950 PHY-3520 PHY-3790 PHY-3970 HIST-4900','sport':'HIST-1060','politics':'HIST-1750 HIST-2170 HIST-3880 HIST-4510 HIST-4570',
'religion':'HIST-1990 HIST-2650','geography':'HIST-2620 HIST-2710','engineering':'HIST-3160 HIST-3790 COMP-1270','medicine':'BIO-1420 BIO-1840','media':'COMP-3670 COMP-3700','computing':'MEDIA-1930'}
P=dict(astronomy='AST',sport='SPORT',politics='POL',religion='REL',geography='GEO',engineering='ENG',medicine='MED',media='MEDIA',computing='COMP')
FIRST={'HIST-4510','MEDIA-1930'}  # earlier than another event of the same year
GONE={'PHY-3720':'ENG-2770'}
y=lambda e:float(e['year'].replace(',',''))*({'C':1,'B':-1}[e['scale'][0]] if e['scale'] in('CE','BCE') else {'T':-1e3,'M':-1e6,'B':-1e9}[e['scale'][0]])
num=lambda i:int(i.split('-')[1])
def plan(d):
  E={e['id']:(b,e) for b in d if b!='links' for e in d[b]};M={}
  for b,s in T.items():
    L=[e for e in d[b] if e['id'] not in {i for v in T.values() for i in v.split()}];mv=sorted((E[i][1] for i in s.split()),key=y);gap={}
    for e in mv:
      k=sum((y(x)<y(e)) if e['id'] in FIRST else (y(x)<=y(e)) for x in L);gap.setdefault(k,[]).append(e)
    for k,g in gap.items():
      a=num(L[k-1]['id']);z=num(L[k]['id']) if k<len(L) else a+30*(len(g)+1)
      for n,e in enumerate(g,1):
        v=a+(z-a)*n/(len(g)+1);r=round(v/5)*5;v=r if a<r<z else round(v);M[e['id']]=(b,f'{P[b]}-{v:04d}')
  return M
if __name__=='__main__':
  d=json.load(open(sys.argv[1]));old=json.loads(json.dumps(d));S='/home/claude/site/';M=plan(d);A={**{o:n for o,(b,n) in M.items()},**GONE}
  E=lambda s:{e['id']:e for b in s if b!='links' for e in s[b]};a=E(old);assert len(M)==27 and len(set(A.values()))==28 and not {n for _,n in M.values()}&set(a)
  sub=lambda t:re.sub(r'\b[A-Z]{2,5}-\d{4}\b',lambda m:A.get(m[0],m[0]),t);mvf=[]
  at={e['id']:b for b in d if b!='links' for e in d[b]}
  def ren(e,o,b,n,start=0):
    for m in e.get('media',[]):
      if m['type']=='image':
        f=m['file'];g=f'branches/{b}/images/{n}-{start+int(re.search(r"-(\d+)\.webp$",f)[1])}.webp';m['file']=g;mvf.append((f,g))
  for o,(b,n) in M.items():
    e=E(d)[o];d[at[o]].remove(e);e['id']=n;ren(e,o,b,n);d[b].append(e)
  for o,n in GONE.items():
    e,k=E(d)[o],E(d)[n];print('merge',o,e['source'],'|',n,k['source'],'| media there',len(k.get('media',[])));assert not k.get('media');ren(e,o,at[n],n);k['media']=e.get('media',[]);d[at[o]].remove(e)
  for b in d:
    if b!='links': d[b].sort(key=lambda e:num(e['id']))
    for e in d[b]:
      for k in ('note','why','from','to'):
        if k in e:e[k]=sub(e[k])
  z=E(d);assert len(z)==1901 and len(d['links'])==len(old['links'])==len({(l['from'],l['to']) for l in d['links']})==2191
  assert all(l['from'] in z and l['to'] in z for l in d['links']);assert not [i for i in A if f'"{i}"' in json.dumps(d)]
  for b in d:
    if b!='links': assert all(y(p)<=y(q) for p,q in zip(d[b],d[b][1:])),b
  for i,e in a.items():
    if i in GONE: continue
    n=z[A.get(i,i)];assert all(e.get(k)==n.get(k) for k in('title','figures','year','scale','source'));assert i=='ENG-2770' or len(e.get('media',[]))==len(n.get('media',[]))
  assert len(set(g for _,g in mvf))==len(mvf)
  json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False,indent=1 if '\n ' in open(sys.argv[1]).read(300) else None)
  for o,(b,n) in M.items():
    k=[e['id'] for e in d[b]].index(n);print(o,'->',n,a[o]['title'],a[o]['year'],'| between',*(f"{x['id']} {x['year']}{'' if x['scale']=='CE' else x['scale']}" for x in (d[b][max(k-1,0)],d[b][min(k+1,len(d[b])-1)])))
  print(len(mvf),'pictures',{b:len(d[b]) for b in d if len(d[b])!=len(old[b])})
  if '--files' in sys.argv:
    for f,g in mvf: os.makedirs(S+os.path.dirname(g),exist_ok=True);subprocess.run(['git','mv',f,g],cwd=S,check=True)
