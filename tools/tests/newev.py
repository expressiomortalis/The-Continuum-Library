import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch()
    for w,h,m in ((1440,800,False),(390,844,True)):
        g=await (await b.new_context(viewport=dict(width=w,height=h),is_mobile=m,has_touch=m)).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.route('**/*youtube*/**',lambda r:r.abort())
        await g.goto('http://localhost:8123/'); await g.evaluate("sessionStorage.setItem('splashSeen','yes')"); await g.reload(); await g.wait_for_timeout(1500)
        print(w,await g.evaluate("(()=>{const a=Object.entries(LIBRARY).filter(([k])=>k!=='links').flatMap(([k,v])=>v);return [a.length,a.filter(e=>e.note&&e.source).length,LIBRARY.links.length]})()"))
        for h_ in ('ART-0970','ARCH-0970','GEO-0970'):
            await g.evaluate(f"location.hash='#{h_}'"); await g.wait_for_timeout(1300); print('  ',h_,(await g.evaluate("document.getElementById('card').open+' '+document.getElementById('card').innerText.slice(0,120)")).replace('\n',' | '))
            await g.keyboard.press('Escape'); await g.wait_for_timeout(500)
        await g.screenshot(path=f'/tmp/new_{w}.png')
        if not m:
            await g.click('#web-open'); await g.wait_for_timeout(1500); await g.screenshot(path='/tmp/new_web.png')
        print('  errors',er)
    await b.close()
asyncio.run(main())
