import json,re,collections,sys
T='/tmp/claude-tool-results/fcc4743f-d2b0-5220-8ffc-ddd1513df20e/'
V=json.load(open(T+(sys.argv[1] if len(sys.argv)>1 else 'toolu_0168AQ6Qg6W8bTnEavSNV4cm-64079280.txt')))['content']['sheets']
R=[];allv=[]
for s in V:
    t=s['properties']['title']; rows=s['data'][0].get('rowData',[]) if s.get('data') else []
    st=s['data'][0].get('startRow',0) if s.get('data') else 0
    g=[[c.get('formattedValue','') for c in r.get('values',[])] for r in rows]
    if len(g)>1 and 'Event ID' in g[1]:
        h=g[1]; a,b,i,ti,d=[h.index(x) for x in ('Author','Status','Event ID','Title','Date')]
        for n,r in enumerate(g[2:],3+st):
            r=r+['']*(len(h)+4-len(r))
            if any(x.strip() for x in r): R.append(dict(tab=t,row=n,id=r[i],title=r[ti],author=r[a],status=r[b],date=r[d],cells=r))
        print(t,'rows with something',sum(1 for x in R if x['tab']==t),'| header',len(h))
    else: print('--',t,len(g))
json.dump(R,open('/home/claude/data/r2/syn_rows.json','w'),ensure_ascii=False)
E=[r for r in R if r['tab']!='Main']
print(collections.Counter((r['author'],r['status'],r['tab']) for r in E))
