# page.py ID word [word ...] : what do the saved source pages of an event say about a word?   page.py find "words" : which saved source pages mention it?
import json,re,sys
S=json.load(open('/home/claude/data/r2/state.json')); at={e['id']:e for k in S if k!='links' for e in S[k]}; P=json.load(open('/tmp/pages_all.json'))
def show(u,t,w,n):
    for m in list(re.finditer(re.escape(w),t,re.I))[:n]: print(f"  [{w}] …{t[max(0,m.start()-220):m.end()+260]}…")
if sys.argv[1]=='find':
    w=' '.join(sys.argv[2:]); c=0
    for i,e in at.items():
        for u in e['source'].split(';'):
            c_t=P.get(u.strip(),['',''])
            if c_t[0]=='200' and re.search(re.escape(w),c_t[1],re.I) and c<12: c+=1; print(i,e['title'],e['year'],e['scale'],u.strip()); show(u,c_t[1],w,1)
else:
    e=at[sys.argv[1]]; print(e['title'],e['year'],e['scale'])
    for u in e['source'].split(';'):
        c,t=P.get(u.strip(),['','']); print(u.strip(),c,len(t))
        if c=='200':
            for w in sys.argv[2:]: show(u,t,w,3)
