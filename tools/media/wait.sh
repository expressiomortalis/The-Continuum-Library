#!/bin/bash
# wait.sh ID : until both helpers have written their files (at most 105 s)
cd /home/claude/data/r2/media; for i in $(seq 1 21); do [ -s $1.pictures.json ] && [ -s $1.videos.json ] && { sleep 4; cat $1.pictures.json $1.videos.json; exit; }; sleep 5; done; echo "not yet: $(ls $1.*)"
