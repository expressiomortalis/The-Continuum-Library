import subprocess,re,html,sys
g=lambda u:subprocess.run(['curl','-sS','-L','-m','30',u],capture_output=True,text=True).stdout
x=g('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=xml&id='+sys.argv[1])
for a in x.split('<PubmedArticle>')[1:]:
    f=lambda t:html.unescape(re.sub('<[^>]+>','',(re.search(f'<{t}[ >].*?</{t}>',a,re.S) or [''])[0]))
    print(re.search(r'<PMID[^>]*>(\d+)',a)[1],f('ArticleTitle')[:90],'|',re.sub(r'\s+',' ',f('Abstract'))[:1300],'\n')
