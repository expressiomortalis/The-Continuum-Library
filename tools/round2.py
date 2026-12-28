import json,collections
S=json.load(open('state.json')); P=json.load(open('/tmp/pages_all.json')); K=[k for k in S if k!='links']; L={x for l in S['links'] for x in (l['from'],l['to'])}
new=set(json.load(open('newmap.json')).values())
un=[(k,e) for k in K for e in S[k] if e['id'] not in L]
ok=lambda e:any(P.get(u.strip(),['',''])[0]=='200' and len(P[u.strip()][1])>1500 for u in e['source'].split(';'))
a=[(k,e) for k,e in un if not ok(e) or e['id'] in new]; b=[(k,e) for k,e in un if not(not ok(e) or e['id'] in new)]
print('unlinked',len(un),'| without a saved page',len(a),collections.Counter(k for k,e in a),'| with',len(b))
o=a+b; n=0
for i in range(0,len(o),24):
    n+=1; m=400+n; json.dump([{'id':e['id']} for k,e in o[i:i+24]],open(f'cards/todo_L_{m}.json','w'))
    open(f'cards/leads_{m}.txt','w').write('\n'.join(f"=== {e['id']} | {e['title']} | {e['figures']} | {e['year']} {e['scale']} | {k}{'' if ok(e) else ' | NO SAVED PAGE'}\nNOTE: {e['note']}\nSOURCE: {e['source']}\n" for k,e in o[i:i+24]))
print('sets 401 to',400+n)
json.dump({e['id']:1 for k,e in un},open('cards/unlinked.json','w'))
open('cards/all_events.txt','w').write('\n'.join(f"{e['id']} | {e['title']} | {e['figures']} | {e['year']} {e['scale']}" for k in K for e in S[k]))
