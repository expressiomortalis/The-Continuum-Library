# wait until some new sets are full (or the time is up)
import json,glob,time,sys,os,re
merged=set(open('merged.txt').read().split()); need=int(sys.argv[1]); end=time.time()+int(sys.argv[2])
def full():
    r=[]
    for f in glob.glob('cards/done_3_*.json'):
        n=re.search(r'_3_(\d+)\.json',f)[1]
        try: d=json.load(open(f))
        except Exception: continue
        if n not in merged and len({x['id'] for x in d})>=len(json.load(open(f'cards/todo_3_{n}.json'))): r.append(n)
    return sorted(r)
while time.time()<end and len(full())<need: time.sleep(5)
print('ready',full()); os.system('python3 prog.py; date')
