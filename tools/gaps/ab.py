# ab.py "query" ... : Europe PMC: title, year, journal, licence, DOI and abstract of the best match(es)
import sys,json,urllib.request,urllib.parse,re,time
n=1
for q in sys.argv[1:]:
    if q.startswith('-n'): n=int(q[2:]);continue
    u='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urllib.parse.urlencode(dict(query=q,format='json',resultType='core',pageSize=n))
    try: R=json.load(urllib.request.urlopen(u,timeout=20))['resultList']['result']
    except Exception as e: print('##',q,e);continue
    print('##',q)
    for r in R:
        a=re.sub('<[^>]+>','',r.get('abstractText',''))
        print(' *',r.get('title'),'|',r.get('pubYear'),(r.get('journalInfo') or {}).get('journal',{}).get('title'),'|',r.get('license'),r.get('pmcid'),'| https://doi.org/'+str(r.get('doi')),'\n  ',a[-1100:])
    time.sleep(.3)
