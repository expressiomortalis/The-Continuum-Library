# many.py FILE.py : FILE.py holds M={ID:([images],[videos])}; image=(file,caption,credit[,extra dict]), video=(id,title,channel[,start,end]) -> ID.final.json and apply.py for each
import sys,json,subprocess
g={};exec(open(sys.argv[1]).read(),g);only=sys.argv[2:]
for i,(I,V) in g['M'].items():
    if only and i not in only: continue
    im=[dict(commons=a[0],w=9999,caption=a[1],credit=a[2],**(a[3] if len(a)>3 else {})) for a in I]
    vi=[]
    for v in V:
        t=v[3];st=v[4] if len(v)>4 else 0;v=(*v[:3],st,sum(int(x)*60**k for k,x in enumerate(reversed(t.split(':')))))  # 4th value: the end as 'm:ss' (full length), 5th: start in seconds
        vi.append(dict(id=v[0],title=v[1],credit=v[2]+' on YouTube',start=v[3],end=v[4]))
    json.dump(dict(images=im,videos=vi),open(i+'.final.json','w'),ensure_ascii=False,indent=1)
    r=subprocess.run(['python3','apply.py',i],capture_output=True,text=True);print(i,r.stdout.replace('\n',' '),r.stderr[-300:],[v['end'] for v in vi])
