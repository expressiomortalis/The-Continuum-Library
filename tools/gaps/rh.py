import json
json.dump({'events':[["mathematics","MATH-3730","Riemann hypothesis proof made with AI","Levent Alpöge","2026","CE","https://www.quantamagazine.org/updates/transformation/a-claimed-proof-of-the-riemann-hypothesis/; https://www.nature.com/articles/d41586-026-03812-7; https://www.snexplores.org/article/ai-solved-riemann-proof-math-mystery","Alpöge, who works at the AI company Anthropic, announced a proof found with its AI, Claude. Computer checks accepted it within a day. It is about 17 million lines of code, and mathematicians are still working to understand it."]],
'links':[["MATH-2530","MATH-3730","It is a proof of the claim that Riemann made in 1859.","https://www.nature.com/articles/d41586-026-03812-7"],["MATH-3505","MATH-3730","The Riemann hypothesis was one of the seven prize problems.","https://www.claymath.org/millennium-problems/"]]},open('rh.json','w'))
P='/home/claude/data/r2/state.json';raw=open(P).read();d=json.loads(raw)
e=[e for e in d['mathematics'] if e['id']=='MATH-2530'][0];assert 'This is still unproved.' in e['note'];e['note']=e['note'].replace('This is still unproved.','A proof checked by computer was announced in 2026.')
if 'quantamagazine' not in e['source']: e['source']+='; https://www.quantamagazine.org/updates/transformation/a-claimed-proof-of-the-riemann-hypothesis/'
ind=None if '\n' not in raw.strip() else len(raw.split('\n')[1])-len(raw.split('\n')[1].lstrip())
json.dump(d,open(P,'w'),ensure_ascii='\\u' in raw[:200000],indent=ind)
