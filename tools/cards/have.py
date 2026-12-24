# have.py ID [ID ...] : the links these events already have
import json,sys
S=json.load(open('/home/claude/data/r2/state.json')); T={e['id']:e['title'] for k in S if k!='links' for e in S[k]}
for i in sys.argv[1:]: print(i,T[i],'|',[f"{l['from']}>{l['to']} ({T[l['to']] if l['from']==i else T[l['from']]})" for l in S['links'] if i in (l['from'],l['to'])])
