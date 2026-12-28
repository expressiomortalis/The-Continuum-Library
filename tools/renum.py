# Renumber every branch in even steps of 30 (allowed until launch). Trunk keeps its IDs.
import json,re
N=json.load(open('merged.json')); new={}
for k in N:
    if k in('trunk','links'): continue
    c=N[k][0]['id'].split('-')[0]
    y=lambda e:(-1 if e['scale']=='BCE' else 1)*int(e['year'])
    N[k].sort(key=y)      # stable: same-year events keep their order
    for i,e in enumerate(N[k]):
        n=f'{c}-{1000+30*i:04d}'; new[e['id']]=n
    for e in N[k]: e['id']=new[e['id']]
assert len(set(new.values()))==len(new)
for l in N['links']:
    for x in('from','to'): l[x]=new.get(l[x],l[x])
ids={e['id'] for k in N if k!='links' for e in N[k]}
assert all(l['from'] in ids and l['to'] in ids for l in N['links'])
print('IDs in notes:',[e['id'] for k in N if k!='links' for e in N[k] if re.search(r'\b[A-Z]{2,5}-\d{4}',e['note'])])
json.dump(new,open('idmap.json','w')); json.dump(N,open('final.json','w'),ensure_ascii=False,indent=0)
hdr=''.join(open('/home/claude/site/data/events.js').readlines()[:2])
open('/home/claude/data/r2/events.final.js','w').write(hdr+'const LIBRARY = {\n'+',\n'.join(f'"{k}": [\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in N[k])+'\n]' for k in N)+'\n};\n')
print(len(ids),len(N['links']),{k:N[k][-1]['id'] for k in N if k!='links'})
