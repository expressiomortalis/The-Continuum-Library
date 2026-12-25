import csv,json,sys
# cmp.py trunk_read.json [sync_read.json] : what differs between Draft Trunk and draft.csv
R=list(csv.reader(open('/home/claude/data/sheetsync/draft.csv')))
T=json.load(open(sys.argv[1]))['values'][2:]
if len(sys.argv)>2:
    S=json.load(open(sys.argv[2]))['values'];print('sync rows ok',all([x.strip() for x in (s+['']*13)[:13]]==[x.strip() for x in (R[i][1:14]+['']*13)[:13]] or print(i,s,R[i][1:14]) for i,s in enumerate(S)))
n=0
for i,t in enumerate(T):
    t=(t+['']*18)[:18]; r=[c.replace('⏎','\n') for c in (R[i]+['']*18)[:18]]
    d=[c for c in range(18) if c!=6 and t[c].strip()!=r[c].strip()]
    if d: n+=1; print(i,t[1],r[1],'cols',d, [ (t[c][:60],r[c][:60]) for c in d if c<12])
print('rows',len(T),'different',n)
