import asyncio
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch()
    for w,h,m in ((1440,800,False),(390,844,True)):
        g=await (await b.new_context(viewport=dict(width=w,height=h),is_mobile=m,has_touch=m)).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.route('**/*youtube*/**',lambda r:r.abort())
        await g.goto('http://localhost:8123/'); await g.evaluate("sessionStorage.setItem('splashSeen','yes')"); await g.reload(); await g.wait_for_timeout(1500)
        print(w,await g.evaluate("[LIBRARY.links.length,LIBRARY.links.filter(l=>l.broad).length,LIBRARY.links.filter(l=>l.source).length]"))
        await g.evaluate("location.hash='#TR-3310'"); await g.wait_for_timeout(1300)
        for s in await g.query_selector_all('#card summary'): await s.click()
        await g.wait_for_timeout(600); await g.evaluate("document.querySelectorAll('#card .part')[1].scrollIntoView()"); await g.wait_for_timeout(400)
        await g.screenshot(path=f'/tmp/five_{w}.png'); print(' source links',await g.evaluate("document.querySelectorAll('#card .from a').length"),'broad',await g.evaluate("document.querySelectorAll('#card .broad').length"))
        await g.keyboard.press('Escape'); await g.wait_for_timeout(500)
        await g.click('#web-open'); await g.wait_for_timeout(1800); await g.screenshot(path=f'/tmp/fiveweb_{w}.png')
        await g.click('#web-path-open'); await g.wait_for_timeout(500)
        for a,c in (('Movable-type printing','Artificial'),('Discovery of X-rays','Protein structures'),('Laws of motion','First humans walk')):
            await g.fill('#web-from',a); await g.wait_for_timeout(200); await g.press('#web-from','Enter'); await g.fill('#web-to',c); await g.wait_for_timeout(200); await g.press('#web-to','Enter'); await g.wait_for_timeout(700)
            print('  ',(await g.evaluate("document.getElementById('web-answer').innerText")).replace('\n',' | ')[:700])
        await g.screenshot(path=f'/tmp/fivepath_{w}.png'); print('  errors',er)
    await b.close()
asyncio.run(main())
