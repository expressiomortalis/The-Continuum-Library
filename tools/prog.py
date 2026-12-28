import json,glob
r={}
for p in sorted(glob.glob('/home/claude/data/r2/cards/done_3_*.json')):
    try: r[p[-7:-5]]=len(json.load(open(p)))
    except Exception: r[p[-7:-5]]=0
print('saved',sum(r.values()),'| full',[k for k,v in r.items() if v>=20 or (k=='45' and v>=2)],'| part',{k:v for k,v in r.items() if v<20})
