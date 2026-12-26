import sys,subprocess,json,re,time,urllib.parse,html
g=lambda u:subprocess.run(['curl','-sS','-L','-m','30',u],capture_output=True,text=True).stdout
B='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
for q in sys.stdin.read().splitlines():
    if not q.strip(): continue
    try: ids=json.loads(g(B+'esearch.fcgi?db=pubmed&retmode=json&retmax=3&sort=relevance&term='+urllib.parse.quote(q)))['esearchresult']['idlist']
    except Exception as e: print('##',q,'ERR',e);continue
    print('##',q)
    time.sleep(.4)
    if ids:
        x=g(B+'efetch.fcgi?db=pubmed&rettype=abstract&retmode=xml&id='+','.join(ids))
        for a in x.split('<PubmedArticle>')[1:]:
            f=lambda t:html.unescape(re.sub('<[^>]+>','',(re.search(f'<{t}[ >].*?</{t}>',a,re.S) or [''])[0]))
            pid=re.search(r'<PMID[^>]*>(\d+)',a)[1];y=(re.search(r'<PubDate>.*?(\d{4})',a,re.S) or ['','?'])[1]
            print(' ',pid,y,f('ArticleTitle')[:110],'|',f('Abstract').strip().replace('\n',' ')[:420])
    time.sleep(.4)
