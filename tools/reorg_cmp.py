import json,csv,sys
R=json.load(open(sys.argv[1]))['values'];C=list(csv.reader(open('/home/claude/data/sheetsync/draft.csv')))
D={r[1]:[str(x) for x in r]+['']*(20-len(r)) for r in R if len(r)>1 and '-' in str(r[1])};print('header',R[1]);print(len(D),len(C))
n=0
for c in C:
  c[17]=c[17].replace('⏎','\n');d=D.pop(c[1],None)
  if d is None: print('missing',c[1]);n+=1;continue
  for i in range(18):
    if d[i].strip()!=c[i].strip() and not(i==0): 
      n+=1; 
      if n<25:print(c[1],i,repr(d[i][:90]),'|',repr(c[i][:90]))
  if d[18].strip() or d[19].strip(): print('extra',c[1],d[18:20])
print('diffs',n,'left',list(D))
