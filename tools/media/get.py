# get.py ID : downloads the pictures of media/ID.final.json (field "commons") politely, one after the other
import subprocess,time,urllib.parse,hashlib,sys,json,os
UA='ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)'; M='/home/claude/data/r2/media/'
for im in json.load(open(M+sys.argv[1]+'.final.json'))['images']:
    n=im['commons'].replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();q=urllib.parse.quote(n);out=M+'raw/'+n.replace('/','_')
    if os.path.exists(out): print('have',n);continue
    w=im.get('w',9999);big=next((x for x in (1920,1280,960) if x<w),0) if w>960 else 0
    end=urllib.parse.quote('.png') if n.lower().endswith('.svg') else ('.jpg' if n.lower().endswith(('.tif','.tiff')) else '')
    pre='lossy-page1-' if end=='.jpg' else ''
    u='https://upload.wikimedia.org/wikipedia/commons/'+(f'thumb/{h[0]}/{h[:2]}/{q}/{pre}{big}px-{q}{end}' if big else f'{h[0]}/{h[:2]}/{q}')
    for t in range(60):
        c=subprocess.run(['curl','-sS','-L','-m','60','-A',UA,'-o',out+'.part','-w','%{http_code}',u],capture_output=True,text=True).stdout
        if c!='429':break
        time.sleep(12)
    print(n,c,'after',t+1,flush=True)
    if c=='200': os.rename(out+'.part',out)
    time.sleep(3)
