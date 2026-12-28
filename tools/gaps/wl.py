# wl.py BOOK : chapter list of a wisdomlib book (URL | title) -> hin/BOOK.txt
import sys,re,html,subprocess
b=sys.argv[1];u='https://www.wisdomlib.org/hinduism/book/'+b
t=subprocess.run(['curl','-sL','-m','40','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout
L=re.findall(r'<a[^>]+href="([^"]*?/hinduism/book/[^"]*?/d/doc[^"]*)"[^>]*>(.*?)</a>',t,re.S)
S=[];[S.append(x) for x in ((a if a.startswith('http') else 'https://www.wisdomlib.org'+a,html.unescape(re.sub('<[^>]+>','',c)).strip()) for a,c in L) if x not in S and x[1]]
open('/home/claude/data/r2/gaps/hin/'+b+'.txt','w').write('\n'.join(a+' | '+c for a,c in S));print(b,len(t),len(S))
