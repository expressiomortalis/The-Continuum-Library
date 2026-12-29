#!/bin/bash
# sub.sh BRANCH... : sorts each branch by subs_in/BRANCH.txt, writes the site files, tests (does not publish)
cd /home/claude/data/r2
for b in "$@"; do echo "=== $b"; python3 mksub.py $b --write || exit 1; done
python3 write_site.py | tail -2
for b in "$@"; do ls /home/claude/site/branches/$b/subs.js || exit 1; timeout 200 python3 subtest.py $b 2>&1 | tail -12; python3 sbimg.py $b; done
