# subtest.py BRANCH : opens the branch and each sub-branch at desktop and phone size; /tmp/sb_*.png
import asyncio,json,sys
from playwright.async_api import async_playwright as P
B=sys.argv[1];S=json.load(open('/home/claude/data/r2/state.json'));U=json.load(open('/home/claude/data/r2/subs.json'))[B]
async def main():
  async with P() as p:
    b=await p.chromium.launch();er=[]
    for w,h,m in ((1440,800,False),(390,844,True)):
        g=await (await b.new_context(viewport=dict(width=w,height=h),is_mobile=m,has_touch=m)).new_page()
        g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(r.url) if r.status>=400 and 'localhost' in r.url else None);await g.route('**/*youtube*/**',lambda r:r.abort())
        await g.goto('http://localhost:8123/');await g.evaluate("sessionStorage.setItem('splashSeen','yes')");await g.reload();await g.wait_for_timeout(1500)
        n=0
        for u in U:
            ids=[e['id'] for e in S[B] if e.get('sub')==u['name']]
            for i in (ids[0],ids[-1]):
                await g.evaluate(f"goToEvent('{i}')");await g.evaluate(f"showCard('{i}',null)");await g.wait_for_timeout(1350)
                r=await g.evaluate("(i)=>{const c=document.querySelector('#card');const r=document.getElementById(i).getBoundingClientRect();return [c.open,c.querySelector('.where').textContent,document.getElementById('to-trunk').textContent,Math.round((r.top+r.bottom)/2-innerHeight/2),Math.round(r.left),Math.round(r.right)]}",i)
                n+=1
                if not r[0] or u['name'] not in r[1] or not r[2].startswith('Back to') or 'Trunk' in r[2] or abs(r[3])>130 or r[4]<-30 or r[5]>w+30: print('CHECK',w,i,r)
                await g.keyboard.press('Escape');await g.wait_for_timeout(120)
            if u is U[0] or u is U[-1]: await g.wait_for_timeout(500);await g.screenshot(path=f'/tmp/sb_{B}_{w}_{0 if u is U[0] else 1}.png')
        await g.click('#to-trunk');await g.wait_for_timeout(1200)
        for k in range(2): await g.keyboard.press('ArrowLeft');await g.wait_for_timeout(500)
        await g.screenshot(path=f'/tmp/sb_{B}_{w}_2.png')
        await g.click('#to-trunk');await g.wait_for_timeout(1000);print(w,'jumps',n,await g.evaluate("document.documentElement.className"))
    print('errors',er);await b.close()
asyncio.run(main())
