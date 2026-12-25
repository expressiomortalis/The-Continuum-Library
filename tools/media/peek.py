# peek.py ID sec sec ... : jumps to those seconds in our player; prints the subtitles for about 7 s and saves a picture sheet /tmp/peek.png
import asyncio,sys
from playwright.async_api import async_playwright as P
from PIL import Image
v=sys.argv[1];T=[int(x) for x in sys.argv[2:]]
async def main():
  async with P() as p:
    b=await p.chromium.launch();g=await (await b.new_context(viewport=dict(width=650,height=366))).new_page();shots=[]
    await g.goto('https://expressiomortalis.github.io/The-Continuum-Library/',timeout=40000);await g.wait_for_timeout(800)
    for s in T:
      await g.evaluate("""([v,s])=>{document.body.innerHTML='';document.body.style.margin=0;const f=document.createElement('iframe');f.width=640;f.height=360;f.allow='autoplay';f.referrerPolicy='strict-origin-when-cross-origin';f.src='https://www.youtube-nocookie.com/embed/'+v+'?autoplay=1&mute=1&cc_load_policy=1&cc_lang_pref=en&hl=en&start='+s;document.body.append(f)}""",[v,s])
      said=[];t=0
      for k in range(16):
        await g.wait_for_timeout(700)
        for f in g.frames[1:]:
          try:
            c,t,d=await f.evaluate("(()=>{const v=document.querySelector('video');return [[...document.querySelectorAll('.ytp-caption-segment')].map(x=>x.innerText).join(' '),v?v.currentTime:0,v?v.duration:0]})()")
            if c and (not said or said[-1]!=c): said.append(c)
          except Exception: pass
        if t>s+6: break
      n=f'/tmp/peek_{s}.png';await g.screenshot(path=n);shots.append(n);print(s,'->',round(t,1),'of',d,'|',' // '.join(said)[-420:],flush=True)
    await b.close();I=[Image.open(x).convert('RGB') for x in shots];c=Image.new('RGB',(3*655,-(-len(I)//3)*370))
    for n,i in enumerate(I):c.paste(i,(n%3*655,n//3*370))
    c.save('/tmp/peek.png')
asyncio.run(main())
