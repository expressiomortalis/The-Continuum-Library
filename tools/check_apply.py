# check_apply.py [--write] : apply check/done_NN.json to the links; the catch-all events lose broad links that the other event can spare
import json,glob,collections,sys,re
S=json.load(open('state.json')); K=[k for k in S if k!='links']; T={e['id']:e for k in K for e in S[k]}
D={}
for f in sorted(glob.glob('check/done_*.json')): D.update(json.load(open(f)))
KEEP=set('''TR-3310>MEDIA-1120 EARTH-1180>BIO-1660 PHY-2170>BIO-2830 PHY-2290>PHY-3370 HIST-4300>HIST-4780 HIST-4000>LIT-2410 HIST-3190>LANG-1510 TR-2950>TR-3220
TR-2800>PHIL-1240 COMP-3190>COMP-3640 TR-3070>TR-3310 TR-3070>TR-3190 BIO-2020>MED-2710 TR-0280>TR-1060 BIO-1150>BIO-1180 TR-3310>GEO-1570'''.split())   # read by hand: real links
key=lambda l:l['from']+'>'+l['to']; miss=[key(l) for l in S['links'] if key(l) not in D]; print('checked',len(D),'missing',len(miss),miss[:5])
deg=collections.Counter(x for l in S['links'] for x in (l['from'],l['to'])); full=collections.Counter(deg); gone={}; kept=[]
def drop(l,why):
    if key(l) in KEEP: return
    gone[key(l)]=why; deg[l['from']]-=1; deg[l['to']]-=1
for l in S['links']:
    if D.get(key(l),{}).get('ok')=='no': drop(l,'no')
for l in S['links']:
    v=D.get(key(l),{})
    if key(l) not in gone and v.get('ok')=='unsure' and v['s']=='broad' and min(deg[l['from']],deg[l['to']])>1: drop(l,'broad, no support')
big=[i for i,n in deg.most_common() if n>=8]
for h in big:
    for l in S['links']:
        v=D.get(key(l),{})
        if h not in (l['from'],l['to']) or key(l) in gone or v.get('s')!='broad': continue
        o=l['to'] if l['from']==h else l['from']
        if deg[h]<=6: break
        if deg[o]>1: drop(l,'catch-all '+h)
out=[]
for l in S['links']:
    if key(l) in gone: continue
    v=D.get(key(l),{}); n={'from':l['from'],'to':l['to'],'why':(v.get('why') or l['why']).strip().rstrip('.')+'.'}
    if v.get('s')=='broad': n['broad']=True
    if v.get('ok')=='yes' and v.get('url','').startswith('http') and not re.search(r'wikipedia\.|newworldenc',v['url']): n['source']=v['url'].strip()
    out.append(n)
print(collections.Counter(x.split(' HIST')[0].split(' TR')[0] if not x.startswith('catch') else 'catch-all' for x in gone.values()),'| links',len(out),'broad',sum('broad' in l for l in out),'with source',sum('source' in l for l in out),'sentences changed',sum(l['why']!=o['why'] for o in S['links'] for l in out if key(l)==key(o)))
print('events without links',sum(deg[i]==0 for i in T),'before',sum(full[i]==0 for i in T))
for h in big: print(h,T[h]['title'],full[h],'->',deg[h])
json.dump({k:{'why':w,'link':next(l['why'] for l in S['links'] if key(l)==k)} for k,w in gone.items()},open('check/gone.json','w'),ensure_ascii=False)
bad=[l for l in out if len(l['why'].split())>17 or re.search(r'wikipedia\.|newworldenc',l.get('source',''))]; print('to look at',len(bad),bad[:8])
if '--write' in sys.argv:
    json.dump(S,open('state_before_check.json','w'),ensure_ascii=False); S['links']=out; json.dump(S,open('state.json','w'),ensure_ascii=False)
