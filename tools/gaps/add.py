# add.py FILE.json : adds new events (branch, id, title, figures, year, scale, source, note) and links to state.json, in ID order
import json,sys
P='/home/claude/data/r2/state.json';raw=open(P).read();d=json.loads(raw);N=json.load(open(sys.argv[1]))
ids={e['id'] for k in d if k!='links' for e in d[k]};T={e['title'].lower() for k in d if k!='links' for e in d[k]}
def t(e): y=float(e['year']);return {'Billion years ago':-y*1e9,'Million years ago':-y*1e6,'Thousand years ago':-y*1e3,'BCE':-y,'CE':y}[e['scale']]
for b,*r in N['events']:
    e=dict(zip(('id','title','figures','year','scale','source','note'),r))
    assert e['id'] not in ids,e['id'];assert e['title'].lower() not in T,e['title'];assert 3<=len(e['title'].split())<=9,e['title'];assert len(e['note'])<=260,(e['id'],len(e['note']))
    ids.add(e['id']);d[b].append(e)
for b in {x[0] for x in N['events']}:
    d[b].sort(key=lambda e:int(e['id'].split('-')[1]))
    for x,y in zip(d[b],d[b][1:]):
        if t(x)>t(y) and (x['id'] in {q[1] for q in N['events']} or y['id'] in {q[1] for q in N['events']}): print('ORDER',x['id'],x['year'],x['scale'],y['id'],y['year'],y['scale'])
have={(l['from'],l['to']) for l in d['links']}
at={e['id']:e for k in d if k!='links' for e in d[k]}
for l in N['links']:
    f,to,why,src,*broad=l;assert f in at and to in at,(f,to);assert (f,to) not in have and (to,f) not in have,(f,to);assert t(at[f])<=t(at[to]),('time',f,to)
    x={'from':f,'to':to,'why':why};
    if broad: x['broad']=True
    x['source']=src;d['links'].append(x);have.add((f,to))
ind=None if '\n' not in raw.strip() else len(raw.split('\n')[1])-len(raw.split('\n')[1].lstrip())
if '--write' in sys.argv: json.dump(d,open(P,'w'),ensure_ascii='\\u' in raw[:200000],indent=ind)
print('ok',len(N['events']),'events',len(N['links']),'links')
