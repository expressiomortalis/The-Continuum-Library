# Run once all cards are in: number every branch again from 1000 in steps of 30, in time order,
# and point every link at the new numbers. The trunk keeps its numbers.
import json,re,sys,shutil
S='/home/claude/data/r2/state.json'; go='--write' in sys.argv
F=json.load(open(S)); K=[k for k in F if k!='links']
sg=lambda e:{'Billion years ago':-1e9,'Million years ago':-1e6,'Thousand years ago':-1e3,'BCE':-1,'CE':1}[e['scale']]*float(e['year'])
new={}
for k in K:
    F[k].sort(key=sg)
    for i,e in enumerate(F[k]): new[e['id']]=e['id'] if k=='trunk' else f"{e['id'].split('-')[0]}-{1000+30*i}"
assert len(set(new.values()))==len(new)
before=[(l['from'],l['to'],l['why']) for l in F['links']]; title={e['id']:e['title'] for k in K for e in F[k]}
for k in K:
    for e in F[k]: e['id']=new[e['id']]
for l in F['links']: l['from'],l['to']=new[l['from']],new[l['to']]
t2={e['id']:e['title'] for k in K for e in F[k]}
assert all(title[a]==t2[l['from']] and title[b]==t2[l['to']] for (a,b,_),l in zip(before,F['links']))
yr={e['id']:sg(e) for k in K for e in F[k]}; back=[l for l in F['links'] if yr[l['from']]>yr[l['to']]]
ids=[(e['id'],w) for k in K for e in F[k] for w in re.findall(r'\b[A-Z]{2,5}-\d{4}\b',e['note']+e['title'])]
print('changed ids',sum(a!=b for a,b in new.items()),'of',len(new),'| links',len(F['links']),'| backwards',back,'| ids inside notes',ids)
print('trunk in order',all(sg(a)<=sg(b) for a,b in zip(F['trunk'],F['trunk'][1:])))
if go:
    shutil.copy(S,S.replace('.json','_before_renumber.json')); json.dump(F,open(S,'w'),ensure_ascii=False); json.dump(new,open('/home/claude/data/r2/idmap.json','w'))
    p='/home/claude/site/data/events.js'; hdr=''.join(open(p).readlines()[:2])
    open(p,'w').write(hdr+'const LIBRARY = {\n'+',\n'.join(f'"{k}": [\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in F[k])+'\n]' for k in F)+'\n};\n'); print('written')
