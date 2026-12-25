#!/bin/bash
# finish.sh ID : apply, test the card at both sizes, make a sheet of all slides to look at. Then: go.sh ID "title"
cd /home/claude/data/r2/media || exit 1
python3 apply.py $1 && python3 ../write_site.py && cd /home/claude/site && for f in branches/*.js branches/*/events.js; do node --check $f || exit 1; done
pgrep -f "http.server 8123" >/dev/null || (setsid nohup python3 -m http.server 8123 >/dev/null 2>&1 &)
sleep 1; python3 /home/claude/data/r2/media/look.py $1
