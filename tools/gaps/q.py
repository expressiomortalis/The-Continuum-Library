# q.py URL word word ... : up to 4 short pieces of text around each word (any page, also Nobel press releases)
import sys,re,html,subprocess
u,*W=sys.argv[1:];t=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0',u],capture_output=True).stdout.decode('utf8','replace')
t=re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t);t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)));print('##',u,len(t))
for w in W:
    for m in list(re.finditer(re.escape(w),t,re.I))[:3]: print(' ',w,'>',t[max(0,m.start()-160):m.end()+160])
