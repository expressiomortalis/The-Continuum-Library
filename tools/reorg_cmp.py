import json,csv,sys
R=json.load(open(sys.argv[1]))['values'];C=list(csv.reader(open('/home/claude/data/sheetsync/draft.csv')))
D={r[1]:[str(x) for x in r]+['']*(20-len(r)) for r in R if len(r)>1 and '-' in str(r[1])};print('header',R[1]);print(len(D),len(C))
n=0
for c in C:
  c=[x.replace('⏎','\n') for x in c];d=D.pop(c[1],None)
  if d is None: print('missing',c[1]);n+=1;continue
  if True: d[4]=d[4].replace(',','')
  for i in range(17):
    if d[i].strip()!=c[i].strip() and i not in(0,6): 
      n+=1; 
      if n<25:print(c[1],i,repr(d[i][:90]),'|',repr(c[i][:90]))
  if d[17].strip() or d[18].strip(): print('extra',c[1],d[17:19])
print('diffs',n,'left',list(D))
