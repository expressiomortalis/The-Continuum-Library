# move.py BRANCH.. : copy the pictures in branches/BRANCH/images of the site folder into the branch's own repo (continuum-images-BRANCH), write the credits
# into README.md and push. Run write_site.py first. Then check.py BRANCH, then delete branches/BRANCH/images from the site folder, then publish.sh.
# The chat needs access to that repo (add_repo with access push).
import json,os,re,shutil,subprocess,sys
S='/home/claude/site'
def run(*a,**k): return subprocess.run(a,capture_output=True,text=True,**k)
for b in sys.argv[1:]:
    d=f'/home/claude/data/pics/{b}'; u=f'https://github.com/expressiomortalis/continuum-images-{b}'
    if not os.path.isdir(d+'/.git'):
        r=run('git','clone','-q',u,d); 
        if r.returncode: print(b,'clone failed',r.stderr[-300:]); continue
    t=open(f'{S}/branches/{b}/events.js').read(); ev=json.loads(t[t.index('=',t.index('LIBRARY['))+1:].strip().rstrip(';')); src=f'{S}/branches/{b}/images'
    names=sorted(os.listdir(src)) if os.path.isdir(src) else []; rows=[]
    used=set()
    for e in ev:
        for m in e.get('media',[]):
            if m['type']=='image':
                n=os.path.basename(m['file']); used.add(n); rows.append(f"| {n} | {m['caption'].replace('|','/')} | [{m['credit'].replace('|','/')}]({m['link']}) |")
    names_all=set(names)|{n for n in os.listdir(d) if n.endswith('.webp')}
    if names_all!=used: print(b,'files not matching events: extra',sorted(names_all-used)[:5],'missing',sorted(used-names_all)[:5])
    for n in names: shutil.copyfile(f'{src}/{n}',f'{d}/{n}')
    open(d+'/.nojekyll','w').close()
    open(d+'/README.md','w').write(f"# Pictures: {b}\n\nPictures used on the event cards of [The Continuum Library](https://expressiomortalis.github.io/The-Continuum-Library/). Each keeps its own licence, named in its credit.\n\n| File | Picture | Credit and source |\n|---|---|---|\n"+'\n'.join(rows)+'\n')
    who=run('git','-C',S,'log','-1','--format=%an|%ae').stdout.strip().split('|')
    run('git','-C',d,'add','-A'); r=run('git','-C',d,'-c','user.name='+who[0],'-c','user.email='+who[1],'commit','-qm',f'Pictures of the {b} branch')
    run('git','-C',d,'branch','-M','main'); p=run('git','-C',d,'push','-q','origin','main','main:gh-pages')   # GitHub Pages serves the gh-pages branch (physics: main)
    ok=run('git','-C',d,'ls-remote','origin','main').stdout[:7]==run('git','-C',d,'rev-parse','HEAD').stdout[:7]
    print(b,len(names),'pictures, pushed',ok,p.stderr[-300:] if not ok else '')
