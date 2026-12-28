# review.py NN ... : compact reading list of finished sets, with simple checks
import json,re,sys
S=json.load(open('state.json')); at={e['id']:e for k in S if k!='links' for e in S[k]}
for n in sys.argv[1:]:
    d=json.load(open(f'cards/done_3_{n}.json')); print('######',n,len(d),'of',len(json.load(open(f'cards/todo_3_{n}.json'))))
    for x in d:
        o=at[x['id']]; w=len(x['note'].split()); ch=[f"{q}: {o[q]!r}->{x[q]!r}" for q in('title','figures') if str(o[q]).strip()!=str(x[q]).strip()]+([f"{o['year']} {o['scale']}->{x['year']} {x['scale']}"] if (str(o['year']),o['scale'])!=(str(x['year']),x['scale']) else [])
        fl=[f for f,t in (('LEN%d'%w,not 15<=w<=45),('NWE',any('newworldenc' in s or 'wikipedia' in s for s in x['sources'])),('NOSRC',not x['sources']),('APPROX LOST','pprox' in o['note'] and 'pprox' not in x['note'] and 'about' not in x['note'].lower())) if t]
        print(f"{x['id']} {x['title']} | {x['year']} | {x['note']}"+(' ##'+x['verdict'].upper()+' '+'; '.join(ch) if ch or x['verdict']!='ok' else '')+(' !!'+','.join(fl) if fl else '')+(' //'+x['comment'][:200] if x['comment'] else ''))
        for l in x['links']: print('     L',at.get(l['from'],{}).get('title'),'->',at.get(l['to'],{}).get('title'),':',l['why'])
