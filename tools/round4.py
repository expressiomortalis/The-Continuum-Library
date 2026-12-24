# sets for round 4 (web allowed): 601-603 events with no link; 604.. events with one link, by branch, for three runs
import json,collections
S=json.load(open('state.json')); K=[k for k in S if k!='links']; at={e['id']:(k,e) for k in K for e in S[k]}
c=collections.Counter(x for l in S['links'] for x in (l['from'],l['to'])); P=json.load(open('/tmp/pages_all.json'))
B=['medicine','history','trunk','economics','engineering','literature','art','architecture','psychology','biology','chemistry','computing','music','sport','mathematics','astronomy','education','earth','physics','politics','religion','language','geography','philosophy','media']
z=[i for k in K for i in (e['id'] for e in S[k]) if not c[i]]; one=[e['id'] for k in B for e in S[k] if c[e['id']]==1]
sets=[z[n:n+25] for n in range(0,len(z),25)]+[one[n:n+25] for n in range(0,len(one),25)]
T={i:e['title'] for i,(k,e) in at.items()}
for n,ch in enumerate(sets):
    out=[]
    for i in ch:
        k,e=at[i]; ok=any(P.get(u.strip(),['',''])[0]=='200' and len(P[u.strip()][1])>1500 for u in e['source'].split(';'))
        h=[f"{l['from']}>{l['to']} ({T[l['to'] if l['from']==i else l['from']]})" for l in S['links'] if i in (l['from'],l['to'])]
        out.append(f"=== {i} | {e['title']} | {e['figures']} | {e['year']} {e['scale']} | {k}{'' if ok else ' | NO SAVED PAGE'}\nNOTE: {e['note']}\nSOURCE: {e['source']}\nHAS: {'; '.join(h) or 'no link'}\n")
    json.dump([{'id':i} for i in ch],open(f'cards/todo_L_{601+n}.json','w')); open(f'cards/leads_{601+n}.txt','w').write('\n'.join(out))
print(len(z),len(one),'sets 601 to',600+len(sets))
open('cards/all_events.txt','w').write('\n'.join(f"{e['id']} | {e['title']} | {e['figures']} | {e['year']} {e['scale']}" for k in K for e in S[k]))
