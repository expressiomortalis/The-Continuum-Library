import json,sys
f=json.load(open('final.json')); L=json.load(open('live.json')); m=json.load(open('idmap.json'))
o={m.get(e['id'],e['id']) for k in L if k!='links' for e in L[k]}
for k in sys.argv[1:]:
    r=[e for e in f[k] if e['id'] not in o]
    print('##',k,len(r)); print('\n'.join('|'.join((e['title'],e['figures'],e['year'],e['scale'])) for e in r))
