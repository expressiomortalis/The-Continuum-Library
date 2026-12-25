# play.py host ID:start:end ... : really plays each video inside our site and says whether it runs (pictures in /tmp/play_ID.png)
import asyncio,sys
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch()
    for a in sys.argv[2:]:
      v,s,e=(a.split(':')+['0','0'])[:3]
      cx=await b.new_context(viewport=dict(width=700,height=420));g=await cx.new_page()
      await g.goto('https://expressiomortalis.github.io/The-Continuum-Library/',timeout=40000);await g.wait_for_timeout(1000)
      await g.evaluate("""([h,v,s,e])=>{document.body.innerHTML='';const f=document.createElement('iframe');f.width=640;f.height=360;f.allow='autoplay';f.referrerPolicy='strict-origin-when-cross-origin';f.src='https://'+h+'/embed/'+v+'?autoplay=1&mute=1&enablejsapi=1&playsinline=1&rel=0&start='+s+(+e?'&end='+e:'');document.body.append(f)}""",[sys.argv[1],v,s,e])
      r='nothing'
      for k in range(9):
        await g.wait_for_timeout(1500)
        for f in g.frames[1:]:
          try:
            r=await f.evaluate("(()=>{const v=document.querySelector('video');return v&&v.currentTime?'PLAYS at '+v.currentTime.toFixed(1)+' of '+v.duration.toFixed(0):'- '+document.body.innerText.slice(0,90).replace(/\\n/g,' / ')})()")
          except Exception as x:r='? '+str(x)[:50]
        if r.startswith('PLAYS') : break
      await g.screenshot(path=f'/tmp/play_{v}.png');print(sys.argv[1],v,r,flush=True);await cx.close()
    await b.close()
asyncio.run(main())
