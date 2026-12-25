# reorg.py OLD.json NEW.json [--files] : moves the approved Trunk events to their branches, with new IDs everywhere (25 Dec 2026)
import json,re,sys,os,subprocess
M={'TR-2440':('language','LANG-1036'),'TR-2620':('language','LANG-1042'),'TR-2680':('language','LANG-1046'),'TR-2710':('language','LANG-1050'),'TR-2860':('language','LANG-1055'),
'TR-1300':('architecture','ARCH-0940'),'TR-2200':('architecture','ARCH-1010'),'TR-2230':('architecture','ARCH-1020'),'TR-2050':('history','HIST-0940'),'TR-2320':('history','HIST-0970'),
'TR-2500':('politics','POL-0970'),'TR-2800':('politics','POL-1015'),'TR-2065':('mathematics','MATH-0880'),'TR-2155':('mathematics','MATH-0910'),'TR-2470':('mathematics','MATH-0940'),'TR-2560':('mathematics','MATH-0970'),
'TR-2740':('economics','ECON-1045'),'TR-0850':('art','ART-0910'),'TR-0940':('art','ART-0940'),'TR-3220':('physics','PHY-1045'),'TR-2245':('chemistry','CHEM-0970')}
if __name__=='__main__':
  d=json.load(open(sys.argv[1]));old=json.loads(json.dumps(d));S='/home/claude/site/'
  used={e['id'] for b in d if b!='links' for e in d[b]};assert not used&{n for _,n in M.values()}
  sub=lambda t:re.sub(r'\bTR-\d{4}\b',lambda m:M[m[0]][1] if m[0] in M else m[0],t)
  mv=[]
  for o,(b,n) in M.items():
    e=[x for x in d['trunk'] if x['id']==o][0];d['trunk'].remove(e);e['id']=n
    for m in e.get('media',[]):
      if m['type']=='image':
        f=m['file'];m['file']=f.replace('branches/trunk/images/'+o,f'branches/{b}/images/{n}');assert f!=m['file'];mv.append((f,m['file']))
    d[b].append(e)
  for b in d:
    if b!='links': d[b].sort(key=lambda e:int(e['id'].split('-')[1]))
  txt=[0]
  for b in d:
    for e in d[b]:
      for k in ('note','why','from','to'):
        if k in e and sub(e[k])!=e[k]: txt[0]+=1;e[k]=sub(e[k])
  # checks
  y=lambda e:float(e['year'].replace(',',''))*({'C':1,'B':-1}[e['scale'][0]] if e['scale'] in('CE','BCE') else {'T':-1e3,'M':-1e6,'B':-1e9}[e['scale'][0]])
  E=lambda s:{e['id']:e for b in s if b!='links' for e in s[b]}
  a,z=E(old),E(d);assert len(a)==len(z)==1902 and len(d['links'])==len(old['links'])==2191
  assert all(l['from'] in z and l['to'] in z for l in d['links']);assert not [i for i in M if i in json.dumps(d)]
  for b in d:
    if b!='links': assert all(y(p)<=y(q) for p,q in zip(d[b],d[b][1:])),b
  for i,e in a.items():
    n=z[M[i][1] if i in M else i];assert all(e.get(k)==n.get(k) for k in('title','figures','year','scale','source')) and len(e.get('media',[]))==len(n.get('media',[])),i
  json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False,indent=1 if '\n ' in open(sys.argv[1]).read(300) else None)
  print('ok; id cells changed',txt[0],'pictures',len(mv),{b:len(d[b]) for b in d if len(d[b])!=len(old[b])})
  if '--files' in sys.argv:
    for f,g in mv: os.makedirs(S+os.path.dirname(g),exist_ok=True);subprocess.run(['git','mv',f,g],cwd=S,check=True)
