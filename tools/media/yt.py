# yt.py "words" ... : YouTube's search page: id | length | channel | title ; yt.py -o ID ... : may it be embedded, title, channel
import sys,re,json,subprocess,urllib.parse
g=lambda u:subprocess.run(['curl','-sS','-L','-m','25','-A','Mozilla/5.0','-H','Accept-Language: en',u],capture_output=True,text=True).stdout
if sys.argv[1]=='-o':
    for v in sys.argv[2:]:
        r=g('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+v)
        try:j=json.loads(r);print(v,'embed ok |',j['author_name'],'|',j['title'])
        except Exception:print(v,'NOT:',r[:60])
else:
  for q in sys.argv[1:]:
    print('##',q);m=re.search(r'var ytInitialData = (\{.*?\});</script>',g('https://www.youtube.com/results?search_query='+urllib.parse.quote(q)),re.S)
    if not m: print('no answer');continue
    def w(x):
        if isinstance(x,dict):
            if 'videoRenderer' in x:
                v=x['videoRenderer'];print(v['videoId'],'|',v.get('lengthText',{}).get('simpleText'),'|',v.get('ownerText',{}).get('runs',[{}])[0].get('text'),'|',''.join(r['text'] for r in v.get('title',{}).get('runs',[])));return
            for y in x.values():w(y)
        elif isinstance(x,list):
            for y in x:w(y)
    w(json.loads(m[1]))
