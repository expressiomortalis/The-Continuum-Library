# yq.py FILE : one search per line, trusted channels only, up to 5 each
import sys,subprocess
for q in open(sys.argv[1]).read().splitlines():
    if q.strip():
        o=subprocess.run(['python3','ytt.py',q],capture_output=True,text=True).stdout.splitlines();print(o[0] if o else q);[print('',x[:125]) for x in o[1:6]]
