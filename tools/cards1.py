import json,collections
F=json.load(open('final.json')); pages=json.load(open('/tmp/srcpages.json'))
D=[x for i in range(1,6) for x in json.load(open(f'cards/done_1_{i}.json'))]
K={k:F[k] for k in F if k!='links'}; at={e['id']:e for k in K for e in K[k]}; home={e['id']:k for k in K for e in K[k]}
swap={'https://www.atlantafed.org/research/publications/wp/2006/13':'https://newnetherlandinstitute.org/content/the-amsterdamsche-wisselbank-exchange-bank-of-amsterdam/'}
keepTitle={'ENG-1840'}   # the old title was fine
links=[]
for x in D:
    e=at[x['id']]
    if x['id'] not in keepTitle: e['title']=x['title']
    e['figures']=x['figures']; e['year']=str(x['year']); e['scale']=x['scale']; e['note']=x['note'].strip()
    src=[]
    for s in x['sources']:
        s=swap.get(s,s)
        if s in pages and pages[s][0] in('404','410'): continue
        if s not in src: src.append(s)
    assert src,x['id']; e['source']='; '.join(src)
    links+=[(l['from'],l['to'],l['why'].strip().rstrip('.')+'.') for l in x['links']]
seen={(l['from'],l['to']) for l in F['links']}; add=[]
for a,b,w in links:
    if (a,b) in seen: continue
    seen.add((a,b)); add.append({'from':a,'to':b,'why':w})
F['links']+=add
# back into time order, then number again in steps of 30 (allowed until launch)
sg=lambda e:{'Billion years ago':-1e9,'Million years ago':-1e6,'Thousand years ago':-1e3,'BCE':-1,'CE':1}[e['scale']]*float(e['year'])
mp={}
for k in K:
    if k=='trunk': continue
    c=K[k][0]['id'].split('-')[0]; K[k].sort(key=sg)
    for i,e in enumerate(K[k]): mp[e['id']]=f'{c}-{1000+30*i:04d}'
moved={a:b for a,b in mp.items() if a!=b}
for k in K:
    for e in K[k]: e['id']=mp.get(e['id'],e['id'])
for l in F['links']:
    for z in('from','to'): l[z]=mp.get(l[z],l[z])
at={e['id']:e for k in K for e in K[k]}
back=[(l['from'],l['to'],l['why']) for l in F['links'] if sg(at[l['from']])>sg(at[l['to']])]
print('cards',len(D),'new links',len(add),'IDs moved',moved,'backwards links',back)
json.dump(F,open('final2.json','w'),ensure_ascii=False,indent=0)
hdr=''.join(open('/home/claude/site/data/events.js').readlines()[:2])
open('/home/claude/site/data/events.js','w').write(hdr+'const LIBRARY = {\n'+',\n'.join(f'"{k}": [\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in F[k])+'\n]' for k in F)+'\n};\n')
json.dump(moved,open('moved.json','w'))
