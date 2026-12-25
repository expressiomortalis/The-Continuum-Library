import json,sys
d=json.load(open('/home/claude/data/r2/state.json'));w=[x.lower() for x in sys.argv[1:]]
for k in d:
    if k=='links':continue
    for e in d[k]:
        if any(x in (e['title']+' '+e['note']).lower() for x in w): print(e['id'],e['title'],e['year'],e['scale'][:3],'|',e['note'][:110])
