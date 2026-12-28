# cma.py : stdin lines of search words -> Cleveland Museum of Art records (descriptions, licence); V&A too
import sys,json,urllib.parse,urllib.request,re
def g(u):
    try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25))
    except Exception as e: return {}
n=int(sys.argv[1]) if len(sys.argv)>1 else 4
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    print('==',l)
    r=g('https://openaccess-api.clevelandart.org/api/artworks/?q=%s&limit=%d&fields=id,accession_number,title,creation_date,description,did_you_know,share_license_status,url,wall_description'%(urllib.parse.quote(l),n))
    for a in r.get('data',[]): print(' C',a['url'].split('/')[-1],a['share_license_status'],'|',(a['title'] or '')[:80],'|',a['creation_date'],'|',re.sub('<[^>]+>','',((a.get('description') or '')+' ## '+(a.get('did_you_know') or '')))[:420])
