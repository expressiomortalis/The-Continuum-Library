# desc.py ID ... : channel text from the video page, if YouTube gives it
import sys,re,subprocess
for v in sys.argv[1:]:
    t=subprocess.run(['curl','-sS','-L','-m','25','-A','Mozilla/5.0','-H','Accept-Language: en','https://www.youtube.com/watch?v='+v],capture_output=True,text=True).stdout
    g=lambda r:(re.search(r,t) or [0,''])[1]
    print('##',v,g(r'"playabilityStatus":\{"status":"(\w+)"'),'embed',g(r'"playableInEmbed":(\w+)'),g(r'"lengthSeconds":"(\d+)"'),'s | speech:',re.findall(r'"kind":"asr","languageCode":"?|"languageCode":"(\w+)"',t)[:4],'\n  ',g(r'"shortDescription":"((?:[^"\\]|\\.)*)"')[:700])
