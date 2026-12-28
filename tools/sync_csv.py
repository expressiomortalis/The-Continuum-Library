# Writes the whole site as rows for the Draft sheet (columns A-Q, since 27 Dec 2026 with one YouTube and one Pictures column) into one CSV on the branch "sheet-sync",
# from where the sheet reads it. Line breaks are written as ⏎ and turned back in the sheet.
import json,csv,subprocess,os,re
F=json.load(open('/home/claude/data/r2/state.json')); K=[k for k in F if k!='links']
name=dict(re.findall(r'name: "([^"]+)",\s*key: "([^"]+)"',open('/home/claude/site/index.html').read())); name={v:k for k,v in name.items()}
at={e['id']:k for k in K for e in F[k]}
back={};ahead={}
for l in F['links']: back.setdefault(l['to'],[]).append(l); ahead.setdefault(l['from'],[]).append(l)
hms=lambda s:f'{s//3600:02d}:{s//60%60:02d}:{s%60:02d}'
yt=lambda v:'https://www.youtube.com/watch?v='+v['id']
rows=[]; where={}
ORDER=['trunk','biology','mathematics','physics','chemistry','history','philosophy','computing','psychology','astronomy','medicine','economics','engineering','earth','politics','religion','art','architecture','literature','music','language','geography','sport','media','education']   # as the tabs stand in the sheet
assert sorted(ORDER)==sorted(K)
for k in ORDER:
    myth=[e for e in F[k] if e.get('myth')]; rest=[e for e in F[k] if not e.get('myth')]   # mythology events stand in their own table at the top of the tab
    if myth: where[k+'-myth']=[len(rows),len(myth)]
    where[k]=[len(rows)+len(myth),len(rest)]
    for e in myth+rest:
        b,a=back.get(e['id'],[]),ahead.get(e['id'],[])
        same=lambda ls,end:', '.join(l[end] for l in ls if at[l[end]]==k); other=lambda ls,end:', '.join(l[end] for l in ls if at[l[end]]!=k)
        media=e.get('media',[]); one=lambda t:' '.join(str(t).split())
        films='⏎'.join(f"{yt(m)} ({hms(m['start'])} to {hms(m['end'])})" for m in media if m['type']=='video')   # YouTube: one video per line, link (start to end)
        pics='⏎'.join(f"{one(m['caption'])} | {one(m['credit'])} | {m['link']}" for m in media if m['type']=='image')   # Pictures: one per line, caption | credit | link
        note=[e['note']] if e['note'] else []
        note+=[f"Built on {l['from']}: {l['why']}" for l in b]+[f"Led to {l['to']}: {l['why']}" for l in a]+['Card: '+('done' if e['note'] and e['source'] else 'to do')]
        rows.append(['24/12/2026',e['id'],e['title'],e['figures'],e['year'],e['scale'],e['sub'] if e.get('myth') else name.get(k,'Trunk'),same(b,'from'),same(a,'to'),other(b,'from'),other(a,'to'),e['source'],films,pics,'Chirag J.','Draft','⏎'.join(note)])
W='/home/claude/data/sheetsync'
if not os.path.exists(W): subprocess.run(['git','-C','/home/claude/site','worktree','add','--orphan','-b','sheet-sync',W],check=True)
csv.writer(open(W+'/draft.csv','w',encoding='utf-8',newline='')).writerows(rows)
json.dump(where,open('/home/claude/data/r2/sync_where.json','w'))
print(len(rows),'rows',os.path.getsize(W+'/draft.csv')//1024,'KB',where)
