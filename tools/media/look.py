import asyncio,sys,json,urllib.request
from playwright.async_api import async_playwright as P
from PIL import Image
i=sys.argv[1]
async def main():
  async with P() as p:
    b=await p.chromium.launch();shots=[]
    for w,h,m in ((1440,900,False),(390,844,True)):
      g=await (await b.new_context(viewport=dict(width=w,height=h),is_mobile=m,has_touch=m)).new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(r.url) if r.status>=400 else None)
      async def th(r):
        import subprocess;v=r.request.url.split('/vi/')[1].split('/')[0];f=f'/tmp/th_{v}.jpg';subprocess.run(['curl','-sS','-m','20','-o',f,f'https://i.ytimg.com/vi/{v}/hqdefault.jpg']);await r.fulfill(path=f,content_type='image/jpeg')
      await g.route('**/*youtube*/**',lambda r:r.abort());await g.route('**/i.ytimg.com/**',th)
      await g.goto('http://localhost:8123/');await g.evaluate("sessionStorage.setItem('splashSeen','yes')");await g.reload();await g.wait_for_timeout(1200)
      await g.evaluate(f"location.hash='#{i}'");await g.wait_for_timeout(1200);n=await g.evaluate("document.querySelectorAll('#card .slides figure').length")
      for k in range(n):
        if m and k: break
        if k: await g.keyboard.press('ArrowRight');await g.wait_for_timeout(900)
        f=f'/tmp/look{w}_{k}.png';await g.locator('#card').screenshot(path=f);shots.append(f)
      print(w,'slides',n,'errors',er)
    await b.close()
    I=[Image.open(f).convert('RGB') for f in shots];I=[x.crop((0,0,x.width,min(x.height,720))) for x in I];c=Image.new('RGB',(3*650,-(-len(I)//3)*730))
    for n,x in enumerate(I): c.paste(x,(n%3*650,n//3*730))
    c.save('/tmp/look.png')
asyncio.run(main())
