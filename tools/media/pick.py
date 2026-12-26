# pick.py BRANCHFILE get|make : BRANCHFILE has lines  I|ID|Commons file name|caption|crop(optional l,t,r,b)   and   V|ID|video|title|channel|m:ss|start(optional)
# get: fetch licences (lic.json) and queue the downloads; make: write ID.final.json, run apply.py; credits come from the licence.
import sys,json,os,subprocess,re
def clean(a):
    a=re.split(r' You are free| Alternative names|, working under|, Civilian',a)[0]
    a=re.sub(r'\s*\((?:\d{4}|–|c\.)[^)]*\)','',a);a=re.sub(r'\s*\[ ?\d+ ?\]','',a);a=re.sub(r' at (?:the )?English Wikipedia','',a);a=re.sub(r'^I, ','',a)
    a=re.sub(r'(Unknown author) Unknown author','\\1',a);return a.strip(' ,;')
M='/home/claude/data/r2/media/';I={};V={}
for l in open(sys.argv[1]).read().splitlines():
    p=[x.strip() for x in l.split('|')]
    if p[0]=='I': I.setdefault(p[1],[]).append(p[2:])
    elif p[0]=='V': V.setdefault(p[1],[]).append(p[2:])
F=[a[0] for v in I.values() for a in v]
L=lambda: json.load(open(M+'lic.json'))
if sys.argv[2]=='get':
    open('/tmp/fi.txt','w').write('\n'.join(F));subprocess.run(['python3','fi.py','/tmp/fi.txt'],capture_output=True);D=L();w=json.load(open(M+'widths.json'))
    for f in F:
        d=D.get(f) or {}
        if d.get('w'): w[f]=d['w']
        ok=re.search(r'public domain|PD|CC0|CC BY|Free Art|OGL|KOGL|Attribution',d.get('l',''),re.I) and not re.search(r'NC|ND\b',d.get('l',''))
        if not ok or not d.get('a'): print('CHECK',f,'|',d.get('l'),'|',d.get('a'),'|',d.get('d','')[:100])
    json.dump(w,open(M+'widths.json','w'),ensure_ascii=False);open(M+'queue.txt','a').write('\n'+'\n'.join(F)+'\n')
    if subprocess.run(['pgrep','-f','python3 bulk.py'],capture_output=True).returncode: subprocess.Popen('setsid nohup python3 bulk.py >/tmp/bulk.log 2>&1 &',shell=True)
else:
    D=L();ex=json.load(open(M+'credit.json')) if os.path.exists(M+'credit.json') else {};S=lambda t:sum(int(x)*60**k for k,x in enumerate(reversed(t.split(':'))))
    for i in sorted(set(I)|set(V)):
        im=[]
        for a in I.get(i,[]):
            if not os.path.exists(M+'raw/'+a[0].replace(' ','_').replace('/','_')): print('missing',i,a[0]);continue
            d=D[a[0]];l=d['l'];l='CC0' if 'CC0' in l else next((x for x in l.split(' / ') if x.startswith('CC BY')),None) or ('public domain' if re.search('public domain|PD',l,re.I) else l)
            au=ex.get(a[0]) or d['a'] or 'Unknown author';au=re.sub(r'^(Unknown ?(author|artist|photographer)?)( .*)?$','Unknown author',au);au=clean(au);au=re.sub(r'\s*\(\s*talk.*?\)|^User:|\bUploaded by.*','',au).strip()
            x=dict(commons=a[0],w=9999,caption=a[1],credit=f'{au[:70].strip(" ,;")}, Wikimedia Commons, {l}')
            if len(a)>2 and a[2]: x['crop']=[float(q) for q in a[2].split(',')]
            x['credit']=x['credit'].replace(', Attribution',', free use with credit').replace(', Copyrighted free use',', free use').replace(', No restrictions',', no known restrictions');im.append(x)
        vi=[dict(id=v[0],title=v[1],credit=v[2]+' on YouTube',start=int(v[4]) if len(v)>4 and v[4] else 0,end=S(v[3])) for v in V.get(i,[])]
        if not im and not vi: continue
        json.dump(dict(images=im,videos=vi),open(M+i+'.final.json','w'),ensure_ascii=False,indent=1)
        r=subprocess.run(['python3','apply.py',i],capture_output=True,text=True)
        if r.returncode: print(i,r.stderr[-300:])
    print('made',len(set(I)|set(V)))
