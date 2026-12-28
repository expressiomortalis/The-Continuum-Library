# write_site.py : writes each branch's events from state.json to branches/BRANCH/events.js, and the links to branches/links.js
import json,os
F=json.load(open('/home/claude/data/r2/state.json'));S='/home/claude/site/branches/'
rows=lambda L:'[\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in L)+'\n];\n'
for k in F:
    if k=='links': continue
    os.makedirs(S+k,exist_ok=True)
    open(S+k+'/events.js','w').write(f'// The events of "{k}", oldest first. Copied from the Draft sheet.\nLIBRARY["{k}"] = '+rows([{a:b for a,b in e.items() if a not in('sub','myth')} for e in F[k]]))
# sub-branches (subs.json: name and the event each one leaves after); each starts with its mythology
for k,L in json.load(open('/home/claude/data/r2/subs.json')).items():
    I=lambda n:[e['id'] for e in F[k] if e.get('sub')==n and e.get('myth')]+[e['id'] for e in F[k] if e.get('sub')==n and not e.get('myth')]
    open(S+k+'/subs.js','w').write(f'// Sub-branches of "{k}": each leaves the branch just after the event "after". Its mythology comes first, then its other events.\n(LIBRARY.subs ??= {{}})["{k}"] = '+rows([{**s,'events':I(s['name'])} for s in L]))
open(S+'links.js','w').write('// The links between events, each with its reason and source. Copied from the Draft sheet.\nLIBRARY["links"] = '+rows(F['links']))
