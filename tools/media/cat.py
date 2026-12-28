# cat.py FILE : lines = Commons category names -> their files (with subcategory names), slowly and with respect for "retry-after"
import sys,re,html,subprocess,time,urllib.parse
UA='ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)'
for c in open(sys.argv[1]).read().splitlines():
    c=c.strip()
    if not c: continue
    u='https://commons.wikimedia.org/wiki/Category:'+urllib.parse.quote(c.replace(' ','_'))
    for k in range(8):
        r=subprocess.run(['curl','-sL','-m','40','-A',UA,'-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','replace');s=r[-3:]
        if s in('200','404'): break
        time.sleep(45)
    f=list(dict.fromkeys(html.unescape(x) for x in re.findall(r'title="File:([^"]+)"',r)));sub=list(dict.fromkeys(html.unescape(x) for x in re.findall(r'title="Category:([^"]+)"',r)))
    print('##',c,s,len(f),'| SUB:',' ; '.join(x for x in sub if x!=c)[:700]);print('   ',' ;; '.join(f[:140]),flush=True);time.sleep(9)
