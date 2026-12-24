import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch()
    for w,h,m in ((1440,900,False),(390,844,True)):
      cx=await b.new_context(viewport=dict(width=w,height=h),is_mobile=m,has_touch=m);g=await cx.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(r.url) if r.status>=400 else None)
      async def th(r): await r.fulfill(path='/tmp/th.jpg',content_type='image/jpeg')
      async def yt(r): await r.fulfill(body="<script>onmessage=e=>parent.postMessage('GOT','*')</script>",content_type='text/html')
      await g.route('**/*youtube*/**',lambda r:r.abort());await g.route('**/i.ytimg.com/**',th);await g.route('**/embed/XOi*',yt);await g.route('**/embed/UKE*',yt)
      await g.goto('http://localhost:8123/');await g.evaluate("sessionStorage.setItem('splashSeen','yes')");await g.reload();await g.wait_for_timeout(1500)
      E=g.evaluate;await E("location.hash='#BIO-1660'");await g.wait_for_timeout(1300);await E("window.got=0;addEventListener('message',e=>got+=e.data==='GOT')")
      for i in range(5):
        await g.locator('#card').screenshot(path=f'/tmp/g{w}_{i}.png')
        v=await E("document.querySelectorAll('#card .slides figure')[%d].className"%i)
        if v=='film': await g.locator('#card .slides figure').nth(i).locator('.play').click();await g.wait_for_timeout(300)
        else:
          f=g.locator('#card .slides figure').nth(i).locator('.full');await f.click();await g.wait_for_timeout(400);print(w,i,'full',await E("!!document.fullscreenElement"));await f.click();await g.wait_for_timeout(500)
        if i<4: await g.click('#card .arrow:last-child');await g.wait_for_timeout(900)
        print(w,i,v,'spot',await E("[...document.querySelectorAll('#card .spot')].findIndex(d=>d.getAttribute('aria-current')==='true')"),'paused msgs',await E('got'),'frames',await E("document.querySelectorAll('#card iframe').length"))
      await g.click('#card-close');await g.wait_for_timeout(300);print('closed',await E("document.querySelectorAll('#card iframe').length"),er)
    await b.close()
asyncio.run(main())
