# one.py ID : writes the event's card data for the helpers
import json,sys
S=json.load(open('/home/claude/data/r2/state.json'))
for k in S:
    if k!='links':
        for e in S[k]:
            if e['id']==sys.argv[1]: json.dump(e,open(f'/home/claude/data/r2/media/{e["id"]}.card.json','w'),ensure_ascii=False,indent=1); print(e)
