import asyncio,base64
from playwright.async_api import async_playwright as P
async def main():
  async with P() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'],headless=False); c=await b.new_context(viewport=dict(width=1440,height=800)); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    await g.add_init_script("""(()=>{const m=window.AudioContext;window.AudioContext=class extends m{constructor(...a){super(...a);window.__ctx=this;const c=AudioNode.prototype.connect,self=this;if(!window.__p){window.__p=1;AudioNode.prototype.connect=function(d,...r){if(d===self.destination){const an=self.createAnalyser();an.fftSize=2048;c.call(this,an);window.__an=an;const ms=self.createMediaStreamDestination();c.call(this,ms);const rec=new MediaRecorder(ms.stream);window.__chunks=[];rec.ondataavailable=e=>window.__chunks.push(e.data);rec.start(1000);window.__rec=rec}return c.call(this,d,...r)}}}}})()""")
    await g.route('**/*youtube*/**',lambda r:r.abort()); await g.goto('http://localhost:8123/#web'); await g.wait_for_timeout(1000)
    await g.click('#web-play'); await g.evaluate("""()=>{window.__m=[];const a=new Float32Array(2048);setInterval(()=>{if(!window.__an)return;window.__an.getFloatTimeDomainData(a);let p=0,r=0;for(const v of a){p=Math.max(p,Math.abs(v));r+=v*v}window.__m.push([+p.toFixed(3),+Math.sqrt(r/2048).toFixed(3)])},100)}""")
    F="(()=>{const m=window.__m.splice(0);const q=m.map(x=>x[0]),r=m.map(x=>x[1]);return 'loudest '+Math.max(...q)+' average '+(r.reduce((a,b)=>a+b,0)/r.length).toFixed(3)})()"
    for t in range(4): await g.wait_for_timeout(5000); print(await g.evaluate("document.getElementById('web-year').textContent"),await g.evaluate(F))
    H="(v=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>v});document.dispatchEvent(new Event('visibilitychange'))})"
    Y="document.getElementById('web-year').textContent+' / '+document.getElementById('web-time').value"
    await g.evaluate(H+"(true)"); a=await g.evaluate(Y); await g.evaluate(F); await g.wait_for_timeout(9000); print('other tab: picture',a,'->',await g.evaluate(Y),'| tune',await g.evaluate(F)); await g.evaluate(H+"(false)"); await g.wait_for_timeout(1500); print('back: picture',await g.evaluate(Y),'| tune',await g.evaluate(F))
    await g.mouse.move(600,300); await g.click('.web-sound.film'); await g.wait_for_timeout(700); await g.evaluate(F); await g.wait_for_timeout(800); print('sound off:',await g.evaluate(F)); await g.click('.web-sound.film'); await g.wait_for_timeout(1200); print('sound on:',await g.evaluate(F))
    await g.keyboard.press('Space'); await g.wait_for_timeout(1500); await g.evaluate(F); await g.wait_for_timeout(500); print('paused:',await g.evaluate(F),await g.evaluate("window.__ctx.state"),er)
    d=await g.evaluate("(async()=>{window.__rec.stop();await new Promise(r=>setTimeout(r,300));const b=new Blob(window.__chunks);const u=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)})()"); open('/tmp/film.webm','wb').write(base64.b64decode(d)); await b.close()
asyncio.run(main())
