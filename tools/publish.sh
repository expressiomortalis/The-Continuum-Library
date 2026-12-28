#!/bin/bash
# publish.sh "message": stamp the script files with their version, commit, push, wait until live
cd /home/claude/site || exit 1
git fetch -q; [ "$(git rev-list HEAD..origin/main --count)" = 0 ] || git pull -q --rebase --autostash || { echo "another chat changed the same lines: look first"; exit 1; }
for b in $(grep -o 'PICTURE_REPOS = \[[^]]*' index.html | grep -o '"[a-z]*"' | tr -d '"'); do
  [ -n "$(ls branches/$b/images 2>/dev/null)" ] && { echo "STOP: the pictures of $b belong in their own repo: see tools/pics/move.py"; exit 1; }
done
for f in web.js sound.js search.js branches/links.js branches/*/events.js branches/*/subs.js; do node --check "$f" || exit 1; done
for f in web.js sound.js search.js branches/links.js branches/*/events.js branches/*/subs.js; do
  v=$(sha1sum "$f" | cut -c1-8)
  sed -i -E "s#(<script src=\"$f)(\?v=[0-9a-f]+)?\"#\1?v=$v\"#" index.html
done
grep -c 'script src=' index.html
git add -A && git -c user.name="$(git log -1 --format=%an)" -c user.email="$(git log -1 --format=%ae)" commit -qm "$1" && git push -q origin HEAD:main 2>&1 | tail -1
git status -sb | head -1
want=$(sha1sum index.html | cut -d' ' -f1)
for i in $(seq 1 "${2:-8}"); do
  [ "$(curl -s "https://expressiomortalis.github.io/The-Continuum-Library/?$RANDOM" | sha1sum | cut -d' ' -f1)" = "$want" ] && echo LIVE && break; sleep 10
done
