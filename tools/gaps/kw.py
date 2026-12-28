# kw.py FILE : stdin regex lines -> up to 2 hits with context
import sys,re
t=re.sub(r'\s+',' ',open(sys.argv[1]).read());w=int(sys.argv[2]) if len(sys.argv)>2 else 190
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    m=list(re.finditer(l,t));print('##',l,len(m))
    for x in m[:2]: print('   ',t[max(0,x.start()-w):x.end()+w])
