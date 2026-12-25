# get.py ID : downloads the pictures of media/ID.final.json (field "commons") politely, one after the other
import subprocess,time,urllib.parse,hashlib,sys,json,os
UA='ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)'; M='/home/claude/data/r2/media/'
for im in json.load(open(M+sys.argv[1]+'.final.json'))['images']:
    n=im['commons'].replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();q=urllib.parse.quote(n);out=M+'raw/'+n.replace('/','_')
    if os.path.exists(out): print('have',n);continue
    w=im.get('w',9999);big=next((x for x in (1920,1280,960) if x<w),0) if w>960 else 0
    u='https://commons.wikimedia.org/wiki/Special:FilePath/'+q+(f'?width={big}' if big else '')
    for t in range(60):
        if t==4 and '?width' in u: u=u.split('?')[0]
        c=subprocess.run(['curl','-sS','-L','-m','60','-A',UA,'-o',out+'.part','-w','%{http_code}',u],capture_output=True,text=True).stdout
        if c=='200' or (c not in('429','400') ):break
        time.sleep(9)
    print(n,c,'after',t+1,flush=True)
    if c=='200': os.rename(out+'.part',out)
    time.sleep(3)
