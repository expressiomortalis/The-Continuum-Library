import json
F=json.load(open('/home/claude/data/r2/state.json')); p='/home/claude/site/data/events.js'; hdr=''.join(open(p).readlines()[:2])
open(p,'w').write(hdr+'const LIBRARY = {\n'+',\n'.join(f'"{k}": [\n'+',\n'.join('  '+json.dumps(e,ensure_ascii=False) for e in F[k])+'\n]' for k in F)+'\n};\n')
