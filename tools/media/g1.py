# g1.py "File.jpg" width ... : downloads single Commons pictures into raw/ (to look at first)
import json,subprocess,sys,os
os.chdir('/home/claude/data/r2/media');json.dump({'images':[{'commons':x,'w':9999} for x in sys.argv[1:]]},open('LOOK.final.json','w'));subprocess.run(['python3','get.py','LOOK'])
