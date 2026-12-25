# cs.py FILE : lines "ID | words ; other words" -> up to 7 Commons pictures for each search (name, size), from the normal search page, slowly.
import sys,re,html,subprocess,time,urllib.parse
UA='ContinuumLibrary/1.0 (https://expressiomortalis.github.io/The-Continuum-Library/)'
def g(u):
    for t in range(10):
        r=subprocess.run(['curl','-s','-m','40','-A',UA,'-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','replace')
        if r[-3:] in('200','404') and 'currently too busy' not in r: return r
        time.sleep(12)
    return ''
if __name__=='__main__':
  for l in open(sys.argv[1]).read().splitlines():
    if '|' not in l: continue
    i,q=l.split('|',1)
    for w in q.split(';'):
        r=g('https://commons.wikimedia.org/w/index.php?ns6=1&limit=20&fulltext=1&search='+urllib.parse.quote(w.strip()+' filetype:bitmap'));o=[]
        for m in re.finditer(r'<li class="mw-search-result.*?</li>',r,re.S):
            b=m[0];n=re.search(r'title="File:([^"]*)"',b);s=re.search(r'([\d,]+) × ([\d,]+)',b)
            if n and s:
                x=[int(v.replace(',','')) for v in s.groups()]
                if max(x)>=450: o.append(html.unescape(n[1])+f' [{x[0]}x{x[1]}]')
        print(i.strip(),'~',w.strip(),':',' ;; '.join(o[:7]) or '-',flush=True);time.sleep(5)
