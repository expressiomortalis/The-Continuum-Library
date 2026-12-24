# ver_draft.py READOUT.json : does the Draft sheet's Main tab say exactly what the site says?
import json,re,sys
R=json.load(open(sys.argv[1]))['values']; F=json.load(open('/home/claude/data/r2/state.json')); K=[k for k in F if k!='links']; E={e['id']:(k,e) for k in K for e in F[k]}
ids=lambda s:set(re.findall(r'[A-Z]+-\d{4}',s)); d=[]; fw=set(); bw=set()
for r in R:
    r=[str(x) for x in r]+['']*(20-len(r)); i=r[1]
    if i not in E: d.append((i,'not on the site')); continue
    k,e=E[i]; note=re.split(r'\n?(?:Built on|Led to) [A-Z]+-\d|\n?(?:Card|Image|Video): ',r[17])[0].strip()
    bad=[n for n,a,b in (('title',e['title'],r[2]),('figures',e['figures'],r[3]),('year',str(e['year'])+e['scale'],r[4]+r[5]),('note',e['note'],note),('source',e['source'],r[11])) if a.strip()!=b.strip()]
    if ('Card: done' in r[17])!=bool(e['note'] and e['source']): bad.append('card')
    if bad: d.append((i,bad))
    bw|={(x,i) for x in ids(r[7])|ids(r[9])}; fw|={(i,x) for x in ids(r[8])|ids(r[10])}
S={(l['from'],l['to']) for l in F['links']}
print('rows',len(R),'of',len(E),'| different rows',len(d),d[:5],'| links on the site',len(S),'in "Led to"',len(fw),'in "Built on"',len(bw),'| all the same',fw==S==bw,'| cards done',sum('Card: done' in str(r[17]) for r in R if len(r)>17))
