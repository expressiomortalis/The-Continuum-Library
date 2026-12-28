# python3 merge_sets.py 01 02 ... : check the sources of finished sets, then add them to the site's data.
# IDs are NOT renumbered here (helpers are still using them); that happens once at the end.
import json,re,subprocess,html,sys,os
from concurrent.futures import ThreadPoolExecutor
S='state.json'
if not os.path.exists(S): json.dump(json.load(open('final3.json')),open(S,'w'),ensure_ascii=False)
F=json.load(open(S)); K={k:F[k] for k in F if k!='links'}; at={e['id']:e for k in K for e in K[k]}
PC='/tmp/pages_all.json'; pages=json.load(open(PC)) if os.path.exists(PC) else {}
def g(u):
    r=subprocess.run(['curl','-sL','--compressed','-m','20','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','ignore')
    b,c=r.rsplit('\n',1); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'(?s)<(script|style).*?</\1>|<[^>]+>',' ',b)))
    return u,c,t[:400000]
D=[]
for n in sys.argv[1:]:
    todo={x['id'] for x in json.load(open(f'cards/todo_3_{n}.json'))}; d=json.load(open(f'cards/done_3_{n}.json'))
    miss=todo-{x['id'] for x in d}
    if miss: print('set',n,'missing',miss)
    D+=[x for x in d if x['id'] in todo]
U=sorted(({s for x in D for s in x['sources']}|{l.get('source') for x in D for l in x['links'] if l.get('source')})-set(pages))
with ThreadPoolExecutor(16) as p:
    for u,c,t in p.map(g,U): pages[u]=[c,t]
json.dump(pages,open(PC,'w'))
links=[]; prob=[]; noyear=[]; skipped=[]
for x in D:
    e=at[x['id']]; ch=[]
    if x['verdict']=='problem' : prob.append((x['id'],e['title'],x['comment'])); continue
    src=[s for s in dict.fromkeys(x['sources']) if pages.get(s,['200'])[0] not in('404','410') and 'wikipedia.' not in s and 'newworldencyclopedia' not in s]
    if not src: skipped.append((x['id'],x['title'],x['sources'])); continue
    if not any(str(x['year']) in pages[s][1] for s in src): noyear.append((x['id'],x['year'],x['scale'],x['title'],'opened' if any(pages[s][0]=='200' and len(pages[s][1])>800 for s in src) else 'blocked',x['comment'][:90]))
    if x['title']!=e['title']: ch.append(f"{e['title']} -> {x['title']}")
    if (str(x['year']),x['scale'])!=(e['year'],e['scale']): ch.append(f"{e['year']} {e['scale']} -> {x['year']} {x['scale']}")
    if ch: print(x['id'],'; '.join(ch))
    if not 2<=len(x['title'].split())<=9 or re.search(r'\b1[0-9]{3}\b',x['title']): print('  title?',x['id'],x['title'])
    if len(x['note'].split())>45: print('  long note',x['id'],len(x['note'].split()))
    e.update(title=x['title'].strip(),figures=x['figures'].strip(),year=str(x['year']),scale=x['scale'],note=x['note'].strip(),source='; '.join(src))
    links+=[(l['from'],l['to'],l['why'].strip().rstrip('.')+'.') for l in x['links']]
sg=lambda e:{'Billion years ago':-1e9,'Million years ago':-1e6,'Thousand years ago':-1e3,'BCE':-1,'CE':1}[e['scale']]*float(e['year'])
seen={(l['from'],l['to']) for l in F['links']}; n=0
for a,b,w in links:
    if (a,b) in seen or a not in at or b not in at or a==b: continue
    if sg(at[a])>sg(at[b]): print('  backwards link dropped',a,b,w); continue
    seen.add((a,b)); F['links'].append({'from':a,'to':b,'why':w}); n+=1
for k in K:
    if k!='trunk': K[k].sort(key=sg)
json.dump(F,open(S,'w'),ensure_ascii=False)
hdr=''.join(open('/home/claude/site/data/events.js').readlines()[:2])
open('/home/claude/site/data/events.js','w').write(hdr+'const LIBRARY = {\n'+',\n'.join(f'"{k}": [\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in F[k])+'\n]' for k in F)+'\n};\n')
print('added',len(D)-len(prob)-len(skipped),'cards,',n,'links | left',sum(not e['note'] for e in at.values()))
print('PROBLEMS',prob); print('NO WORKING SOURCE',skipped); q=[z for z in noyear if z[4]=='opened']; print('year not on an opened page:',q,'| pages my script could not open:',len(noyear)-len(q))
