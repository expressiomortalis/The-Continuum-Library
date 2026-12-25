# det.py "File name.jpg" ... : size, licence, author, short description from the Commons API. det.py -s "words" "words" : search, titles only
import sys,json,subprocess,time,urllib.parse,re,html
UA='ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)'
def api(q):
    u='https://commons.wikimedia.org/w/api.php?format=json&formatversion=2&action=query&'+urllib.parse.urlencode(q)
    for t in range(6):
        r=subprocess.run(['curl','-sS','-m','20','-A',UA,u],capture_output=True,text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(10)
    print('no answer:',r[:90]); return {}
c=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
if sys.argv[1]=='-s':
    for w in sys.argv[2:]:
        d=api(dict(list='search',srnamespace=6,srlimit=25,srprop='',srsearch=w)); print('##',w)
        for x in d.get('query',{}).get('search',[]):
            if not x['title'].lower().endswith(('.pdf','.djvu','.wav','.ogg','.oga','.webm','.ogv','.gif')): print('  ',x['title'][5:])
        time.sleep(1)
else:
    d=api(dict(prop='imageinfo',iiprop='size|extmetadata',iiextmetadatafilter='LicenseShortName|Artist|ImageDescription|DateTimeOriginal',titles='|'.join('File:'+x for x in sys.argv[1:])))
    for p in d.get('query',{}).get('pages',[]):
        i=(p.get('imageinfo') or [{}])[0];e={k:c(v['value']) for k,v in i.get('extmetadata',{}).items()}
        print('*',p['title'][5:],'|',i.get('width'),'x',i.get('height'),'|',e.get('LicenseShortName'),'|',e.get('Artist','')[:90],'|',e.get('ImageDescription','')[:260])
