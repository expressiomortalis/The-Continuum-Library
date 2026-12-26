# bulk.py : works through queue.txt (one Commons file name per line), one picture at a time.
# Wikimedia asks for thumbnails in its listed sizes (1920, 1280, 960, 500), not originals: so it takes the largest listed size that is smaller than the picture.
import subprocess,time,urllib.parse,os,hashlib
UA='ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)';M='/home/claude/data/r2/media/'
import json
WD=json.load(open(M+'widths.json'))
S=[1920,1280,960,500,330];at={};tries={};idle=0
while idle<720:
    Q=[l.strip() for l in open(M+'queue.txt') if l.strip()]
    todo=[q for q in dict.fromkeys(Q) if not os.path.exists(M+'raw/'+q.replace(' ','_').replace('/','_')) and tries.get(q,0)<15]
    if not todo: idle+=1;time.sleep(5);continue
    idle=0
    for q in todo[:8]:
        n=q.replace(' ','_');out=M+'raw/'+n.replace('/','_')
        L=[x for x in S if x<WD.get(q,9999)] or [330];w=L[at.get(q,0)%len(L)]
        h=hashlib.md5(n.encode()).hexdigest();x=urllib.parse.quote(n)
        u=f'https://thumb.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{x}/{w}px-{x}' if not n.lower().endswith(('.tif','.tiff')) and tries.get(q,0)%4<3 else 'https://commons.wikimedia.org/wiki/Special:FilePath/'+x+f'?width={w}'
        c=subprocess.run(['curl','-sS','-L','-m','60','-A',UA,'-o',out+'.part','-w','%{http_code} %{content_type}',u],capture_output=True,text=True).stdout
        ok=c.startswith('200 image');print(w,q,c,flush=True)
        if ok: os.rename(out+'.part',out)
        else:
            if os.path.exists(out+'.part'): os.remove(out+'.part')
            tries[q]=tries.get(q,0)+1;at[q]=at.get(q,0)+1
        time.sleep(.7 if ok else 4)
