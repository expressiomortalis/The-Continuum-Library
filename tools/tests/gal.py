import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch()
    for w,h,m,ip in ((1440,900,False,0),(390,844,True,0),(390,844,True,1)):
      cx=await b.new_context(viewport=dict(width=w,height=h),is_mobile=m,has_touch=m);g=await cx.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(r.url) if r.status>=400 else None)
      async def th(r): await r.fulfill(path='/tmp/th.jpg',content_type='image/jpeg')
      async def yt(r): await r.fulfill(body="<body style='background:#345'><script>onmessage=e=>parent.postMessage('GOT','*')</script>",content_type='text/html')
      await g.route('**/*youtube*/**',lambda r:r.abort());await g.route('**/i.ytimg.com/**',th);await g.route('**/embed/XOi*',yt);await g.route('**/embed/UKE*',yt)
      if ip: await g.add_init_script("Element.prototype.requestFullscreen=undefined")
      await g.goto('http://localhost:8123/');await g.evaluate("sessionStorage.setItem('splashSeen','yes')");await g.reload();await g.wait_for_timeout(1500)
      E=g.evaluate;W=lambda t=900:g.wait_for_timeout(t);tag=f'{w}{"i" if ip else ""}'
      at=lambda:E("[...document.querySelectorAll('#card .spot')].findIndex(d=>d.getAttribute('aria-current')==='true')+'/'+Math.round(document.querySelector('#card .slides').scrollLeft/document.querySelector('#card .slides').clientWidth*100)/100")
      s=await cx.new_cdp_session(g)
      async def swipe(d):
        bx=await g.locator('#card .slides').bounding_box();y=bx['y']+60;a,c=(330,70) if d>0 else (70,330)
        await s.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=a,y=y)]))
        for i in range(1,13): await s.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=a+(c-a)*i/12,y=y)]));await W(16)
        await s.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]));await W(1100)
      await E("location.hash='#BIO-1660'");await W(1300);await E("window.got=0;addEventListener('message',e=>got+=e.data==='GOT')")
      print('==',tag,await E("[...document.querySelectorAll('#card .slides figure')].map(f=>f.className).join()"),await at())
      await g.locator('#card').screenshot(path=f'/tmp/h{tag}_card.png')
      await g.keyboard.press('ArrowRight');await W();print('key right',await at());await g.keyboard.press('ArrowLeft');await W();print('key left',await at());await g.keyboard.press('ArrowLeft');await W(300);print('key left at start',await at())
      await g.click('#card .after');await W();print('> ',await at())
      await g.click('#card .full');await W();print('FULL',await E("[document.fullscreenElement?.className,document.querySelector('.gallery').className].join()"),await at());await g.screenshot(path=f'/tmp/h{tag}_full.png')
      if m: await swipe(1)
      else: await g.keyboard.press('ArrowRight')
      await W();print('next in full',await at());
      if m: await swipe(-1);print('swipe back',await at());await swipe(1)
      await g.click('#card .after');await W();print('video',await at());await g.click('#card figure:not([inert]) .play');await W(400);await g.screenshot(path=f'/tmp/h{tag}_fullvid.png')
      await g.click('#card .after');await W();print('last',await at(),'paused',await E('got'),'> hidden',await E("document.querySelector('#card .after').hidden"));await g.keyboard.press('ArrowLeft');await W();print('key after last',await at())
      await g.click('#card .full');await W();print('left full',await E("[!!document.fullscreenElement,document.querySelector('.gallery').className,document.getElementById('card').open,document.querySelector('#card .full').hidden].join()"),await at());await g.locator('#card').screenshot(path=f'/tmp/h{tag}_back.png')
      await g.click('#card-close');await W(300);print('closed',await E("document.querySelectorAll('#card iframe').length"));await g.keyboard.press('ArrowRight')
      await E("location.hash='#PHY-2560'");await W(500);await g.keyboard.press('ArrowRight');print('plain card ok',er)
    await b.close()
asyncio.run(main())
