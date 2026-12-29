import asyncio
from playwright.async_api import async_playwright as P
async def main(I):
  async with P() as p:
    b=await p.chromium.launch();g=await b.new_page(viewport=dict(width=1200,height=900));er=[];g.on('pageerror',lambda e:er.append(str(e)))
    await g.goto('http://localhost:8123/#'+I+'');await g.wait_for_timeout(5000)
    print(await g.evaluate("[document.querySelector('#card').innerText.slice(0,500),[...document.querySelectorAll('#card img')].map(i=>[i.src.split('/').pop(),i.naturalWidth])]"),er)
    await b.close()
import sys
for i in sys.argv[1:]: asyncio.run(main(i))
