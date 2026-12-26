#!/bin/bash
# go.sh ID : publish the site, write the CSV for Draft and push it. Prints the commit and the rows for the sheet.
(cd /home/claude/data/r2 && python3 write_site.py >/dev/null)
/home/claude/data/publish.sh "Pictures and videos: $1" 14 | tail -1
cd /home/claude/data/r2 && python3 sync_csv.py >/dev/null
python3 - $1 <<'P'
import csv,json,sys
R=list(csv.reader(open('/home/claude/data/sheetsync/draft.csv')));n=[i for i,r in enumerate(R) if r[1]==sys.argv[1]][0];w=json.load(open('/home/claude/data/r2/sync_where.json'))
k=[k for k,(a,c) in w.items() if a<=n<a+c][0];print('sync row index',n,'| tab',k,'row index',n-w[k][0]+2)
P
python3 split.py; cp split.py ../sheetsync/tools/; cp state.json ../sheetsync/tools/; mkdir -p ../sheetsync/tools/media; cp media/*.py media/*.sh media/BRIEF.md media/*.final.json ../sheetsync/tools/media/
cd ../sheetsync; git add -A; git -c user.name="$(git log -1 --format=%an)" -c user.email="$(git log -1 --format=%ae)" commit -qm "Pictures and videos: $1"; git push -q origin HEAD:sheet-sync; git rev-parse HEAD
