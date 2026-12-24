# add_events.py NN ... : put checked new events (done_N_NN.json) on their branches, with a free number between their neighbours, and add their links
import json,sys,re,subprocess
F=json.load(open('state.json')); sg=lambda e:{'Billion years ago':-1e9,'Million years ago':-1e6,'Thousand years ago':-1e3,'BCE':-1,'CE':1}[e['scale']]*float(e['year'])
pre={k:F[k][0]['id'].split('-')[0] for k in F if k!='links'}; M=json.load(open('newmap.json')) if __import__('os').path.exists('newmap.json') else {}; D=[x for n in sys.argv[1:] for x in json.load(open(f'cards/done_N_{n}.json'))]; L=[]
for x in D:
    if x['verdict']=='problem' or x['id'] in M: print('skipped',x['id'],x['title'],x.get('comment','')[:120]); continue
    k=x['branch']; e={**{q:'' for q in F[k][0]},'title':x['title'],'figures':x['figures'],'year':str(x['year']),'scale':x['scale'],'source':'; '.join(x['sources']),'note':x['note']}
    B=F[k]; i=sum(sg(b)<=sg(e) for b in B); num=lambda j:int(B[j]['id'].split('-')[1])
    if i==len(B): n=num(-1)+30
    elif i==0: n=num(0)-30
    else: n=(num(i-1)+num(i))//2; assert num(i-1)<n<num(i),(x['title'],num(i-1),num(i))
    e['id']=f'{pre[k]}-{n:04d}'; B.insert(i,e); M[x['id']]=e['id']; L+=x['links']; print(e['id'],e['year'],e['scale'],e['title'])
at={e['id']:e for k in F if k!='links' for e in F[k]}; have={(l['from'],l['to']) for l in F['links']}; rest=[]
for l in L:
    a,b=M.get(l['from'],l['from']),M.get(l['to'],l['to'])
    if a.startswith('NEW') or b.startswith('NEW'): rest.append(l); print('  later',l['from'],l['to']); continue
    if a not in at or b not in at or sg(at[a])>sg(at[b]): print('  BAD',l); continue
    if (a,b) in have or (b,a) in have: continue
    have.add((a,b)); F['links'].append({'from':a,'to':b,'why':l['why'].strip().rstrip('.')+'.'}); print('  L',at[a]['title'],'->',at[b]['title'],':',l['why'])
json.dump(rest,open('cards/links_later.json','w')); json.dump(M,open('newmap.json','w')); json.dump(F,open('state.json','w'),ensure_ascii=False)
print('events',len(at),'links',len(F['links']))
