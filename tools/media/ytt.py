# ytt.py "words" ... : yt.py, but shows only channels that look trustworthy
import subprocess,sys,re
T=r'Periodic Videos|Periodic Table of Videos|^Reactions|Chemical|Nobel Prize|Fuse ?School|C&EN|Corning|Tom Scott|Professor Dave|Bytesize|Catalyst|Bosch|BASF|BBC|PBS|NOVA|TED|SciShow|Museum|Universit|Universität|National Geographic|Nat Geo|Smithsonian|NASA|ESA|UNESCO|DW|FRANCE 24|ABC News|CBC|NPR|Nature|Science|New Scientist|Royal|Library|Khan Academy|CrashCourse|Institut|Academy|Numberphile|Kurzgesagt|Getty|Met\b|Louvre|History$|HISTORY|Archaeo|Reuters|AP |Associated Press|CNN|CBS|Guardian|Al Jazeera|CGTN|Be Smart|MinuteEarth|AncientCraft|SABC|Veritasium|Computerphile|Vox|Economist|Extra History|British Pathé|WION|Sky News|Euronews|Society|Foundation|Government|Gov|Computer History|IBM|CERN|World History Encyclopedia|Deutsch|Heritage|Trust|Archive|Tasting History|Epic History|Simon Roper|NativLang|Practical Engineering|Primitive Tech|SciNews|Scientific American|NHK|Hebrew|Penn|Field|Harvard|MIT|Oxford|Cambridge|Yale|Stanford'
o=subprocess.run(['python3','yt.py',*sys.argv[1:]],capture_output=True,text=True).stdout
for l in o.splitlines():
    p=l.split(' | ')
    if l.startswith('##') or (len(p)>3 and re.search(T,p[2]) and not re.search('Sleep|Boring',p[2])): print(l[:150])
