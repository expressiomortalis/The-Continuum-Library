# lsb.py BRANCH : the branch's events, one per line, for sorting into sub-branches
import json,sys
for e in json.load(open('/home/claude/data/r2/state.json'))[sys.argv[1]]:
    print(e['id'][-4:],e['year']+('' if e['scale']=='CE' else ' '+e['scale']),'|',e['title'])
