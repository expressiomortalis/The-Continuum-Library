# merge_links.py NN ... [--write] : read and add links from links_L_NN.json
import json,sys,re
go='--write' in sys.argv; F=json.load(open('state.json')); G=json.load(open('check/gone.json')); at={e['id']:(k,e) for k in F if k!='links' for e in F[k]}
sg=lambda e:{'Billion years ago':-1e9,'Million years ago':-1e6,'Thousand years ago':-1e3,'BCE':-1,'CE':1}[e['scale']]*float(e['year'])
have={(l['from'],l['to']) for l in F['links']}; drop=set(json.load(open('cards/links_drop.json'))) if __import__('os').path.exists('cards/links_drop.json') else set(); n=ev=0
for s in [a for a in sys.argv[1:] if a!='--write']:
    d=json.load(open(f'cards/links_L_{s}.json')); print('####',s,len(d),'events,',sum(bool(x['links']) for x in d),'with links')
    for x in d:
        for l in x['links']:
            a,b,w=l['from'],l['to'],l['why'].strip().rstrip('.')+'.'
            if a not in at or b not in at or a==b: print('  BAD ID',l); continue
            if (a,b) in have or (b,a) in have: continue
            if sg(at[a][1])>sg(at[b][1]): print('  BACKWARDS',l); continue
            if f'{a}>{b}' in drop or f'{a}>{b}' in G: continue
            fl=[]; 
            if len(w.split())>16: fl.append('LONG')
            if re.search(r'\bmay\b|\bmight\b|perhaps|possibly|probably|similar|same (time|topic|field)|also',w): fl.append('WEAK?')
            if re.search(r'wikipedia\.|newworldenc',l.get('source','')): fl.append('SRC')
            if not go: print(f"{a}>{b} | {at[a][1]['title']} ({at[a][1]['year']}) -> {at[b][1]['title']} ({at[b][1]['year']}) : {w} {' '.join(fl)}")
            have.add((a,b)); F['links'].append({'from':a,'to':b,'why':w,**({'broad':True} if l.get('s')=='broad' else {}),**({'source':l['source'].strip()} if l.get('source','').startswith('http') and 'SRC' not in fl else {})}); n+=1
print('new links',n,'| links',len(F['links']),'| without links',len(set(at)-{q for l in F['links'] for q in (l['from'],l['to'])}))
if go: json.dump(F,open('state.json','w'),ensure_ascii=False)
