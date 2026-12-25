# cm.py "words" ... : search Commons; cm.py -d "File name" ... : details; cm.py -s "File name" ... : small previews in /tmp/cm.png
import sys,subprocess,json,re,time,html
from PIL import Image,ImageDraw
UA='ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)'
def get(u,out=None,**p):
    a=['curl','-sS','-L','-m','40','-A',UA,'-w','\n%{http_code}']+(['-o',out] if out else [])+['-G',u]
    for k,v in p.items(): a+=['--data-urlencode',f'{k}={v}']
    for t in range(7):
        r=subprocess.run(a,capture_output=True,text=True).stdout.rsplit('\n',1)
        if r[-1]!='429': return r[0]
        time.sleep(12)
    return ''
def api(**p):
    r=get('https://commons.wikimedia.org/w/api.php',format='json',action='query',**p)
    try:return sorted(json.loads(r)['query']['pages'].values(),key=lambda x:x.get('index',0))
    except Exception:print('no answer',r[:80]);return []
st=lambda x,n:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x or ''))).strip()[:n]
A=sys.argv[1:]
if A[0]=='-d':
    for f in A[1:]:
        for p in api(titles='File:'+f,prop='imageinfo|categories',cllimit=60,iiprop='size|extmetadata'):
            if 'imageinfo' not in p: print('MISSING',f);continue
            i=p['imageinfo'][0];m=i['extmetadata'];print('##',p['title'][5:],i['width'],'x',i['height'])
            for k,n in (('LicenseShortName',40),('Artist',140),('Credit',220),('DateTimeOriginal',60),('ImageDescription',600)):print('  ',k+':',st(m.get(k,{}).get('value'),n))
            print('   flags:',[c['title'][9:] for c in p.get('categories',[]) if re.search('delet|missing|permission|review|no source|dubious',c['title'],re.I)])
        time.sleep(1)
elif A[0]=='-s':
    T=[]
    for n,f in enumerate(A[1:]):
        ps=api(titles='File:'+f,prop='imageinfo',iiprop='url',iiurlwidth=500)
        if ps and 'imageinfo' in ps[0]:
            o=f'/tmp/cm_{n}';get(ps[0]['imageinfo'][0]['thumburl'],o)
            try:im=Image.open(o).convert('RGB');im.thumbnail((480,400));T.append((n+1,im))
            except Exception:print('no picture',f)
        time.sleep(1.5)
    s=Image.new('RGB',(4*490,max(1,-(-len(T)//4))*430),(70,70,70));d=ImageDraw.Draw(s)
    for k,(n,im) in enumerate(T):s.paste(im,(k%4*490,k//4*430+18));d.text((k%4*490+4,k//4*430+2),str(n),fill='white')
    s.save('/tmp/cm.png');print('previews',len(T))
else:
    for q in A:
        print('##',q)
        for p in api(generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=12,prop='imageinfo',iiprop='size|extmetadata'):
            i=p['imageinfo'][0];m=i['extmetadata'];print(' ',p['title'][5:],'|',f"{i['width']}x{i['height']}",'|',st(m.get('LicenseShortName',{}).get('value'),18),'|',st(m.get('Artist',{}).get('value'),24))
        time.sleep(1.5)
