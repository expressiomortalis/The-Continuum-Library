# pmc.py PMCID : figures of an open-licence paper: number, caption, picture address. pmc.py -g PMCID n name : saves figure n as raw/name
import sys,re,html,subprocess
def get(u,o=None):
    r=subprocess.run(['curl','-sSL','-m','40','-A','ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)',u]+(['-o',o] if o else []),capture_output=True); return r.stdout.decode('utf8','ignore')
g=sys.argv[1]=='-g'; pid=sys.argv[2 if g else 1]
x=get(f'https://pmc.ncbi.nlm.nih.gov/articles/{pid}/'); F=[]
for f in re.findall(r'<figure.*?</figure>',x,re.S):
    m=re.search(r'https://cdn[^"\s]*pmc/blobs/[^"\s]*?\.(?:jpg|png|gif)',f)
    if m: F.append((m[0],re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',f))).strip()))
if g: get(F[int(sys.argv[3])-1][0],'/home/claude/data/r2/media/raw/'+sys.argv[4]); print('saved',F[int(sys.argv[3])-1])
else:
    print(len(x)); [print(n,u.rsplit('/',1)[1],'|',c[:260]) for n,(u,c) in enumerate(F,1)]
