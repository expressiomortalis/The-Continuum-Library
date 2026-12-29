# mksub.py BRANCH [--write] : reads subs_in/BRANCH.txt (lines: Name | event it leaves after | its events, numbers only), checks it, sets "sub" in state.json, fills subs.json, adds the script line to index.html
import json,sys,re
b=sys.argv[1];s=json.load(open('state.json'));E={e['id']:e for e in s[b]};pre=s[b][0]['id'].split('-')[0]
T=lambda e:(-1 if 'BCE' in e['scale'] else 1)*float(e['year'].replace(',',''))*(1e6 if 'illion' in e['scale'] else 1e9 if 'Billion' in e['scale'] else 1)*(-1 if 'ago' in e['scale'] else 1)
L=[];seen={};bad=0
for l in open(f'subs_in/{b}.txt'):
    if not l.strip() or l[0]=='#': continue
    n,a,i=[x.strip() for x in l.split('|')];ids=[f'{pre}-{x}' for x in i.split()];a=f'{pre}-{a}'
    for x in ids+[a]:
        if x not in E: print('NO EVENT',x);bad=1
    for x in ids:
        if x in seen: print('TWICE',x,seen[x],n);bad=1
        seen[x]=n
    L.append((n,a,[x for x in E if x in ids]))
for n,a,ids in L:
    if a in seen: print('ROOT IN SUB',n,a,seen[a]);bad=1
    if T(E[a])>T(E[ids[0]]): print('later root',n,a,E[a]['year'],ids[0],E[ids[0]]['year'])
order=list(E);L.sort(key=lambda x:order.index(x[1]))
for n,a,ids in L: print(f'{n} ({len(ids)}) after {a[-4:]} {E[a]["title"]}: first {E[ids[0]]["title"]}')
m=[e for e in E if e not in seen];print('main',len(m),'in subs',len(seen));print('MAIN: '+' ; '.join(e[-4:]+' '+E[e]['title'] for e in m))
if '--write' in sys.argv and not bad:
    for e in s[b]:
        e.pop('sub',None)
        if e['id'] in seen: e['sub']=seen[e['id']]
    json.dump(s,open('state.json','w'),ensure_ascii=False)
    S=json.load(open('subs.json'));S[b]=[{'name':n,'after':a} for n,a,_ in L];json.dump(S,open('subs.json','w'),indent=1,ensure_ascii=False)
    p='/home/claude/site/index.html';t=open(p).read()
    if f'branches/{b}/subs.js' not in t:
        t=re.sub(rf'(  <script src="branches/{b}/events\.js[^\n]*\n)',lambda m:m[1]+f'  <script src="branches/{b}/subs.js"></script>\n',t);open(p,'w').write(t)
    print('written')
