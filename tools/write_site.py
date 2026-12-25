# write_site.py : writes each branch's events from state.json to branches/BRANCH/events.js, and the links to branches/links.js
import json,os
F=json.load(open('/home/claude/data/r2/state.json'));S='/home/claude/site/branches/'
rows=lambda L:'[\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in L)+'\n];\n'
for k in F:
    if k=='links': continue
    os.makedirs(S+k,exist_ok=True)
    open(S+k+'/events.js','w').write(f'// The events of "{k}", oldest first. Copied from the Draft sheet.\nLIBRARY["{k}"] = '+rows(F[k]))
open(S+'links.js','w').write('// The links between events, each with its reason and source. Copied from the Draft sheet.\nLIBRARY["links"] = '+rows(F['links']))
