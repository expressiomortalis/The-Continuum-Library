import asyncio,sys,re,base64,numpy as np
from scipy.signal import butter,sosfiltfilt,hilbert
from playwright.async_api import async_playwright as P
src=open('/home/claude/site/sound.js').read()
async def main():
  async with P() as p:
    b=await p.chromium.launch(); g=await b.new_page(); await g.goto('about:blank')
    for tag,sub in [('now',lambda s:s)]+[(a,eval(a)) for a in sys.argv[1:]]:
        s=sub(src).replace('  return {\n    prepare,','  return {\n    makeTune, prepare, bellsNow: () => bells,',1)
        d=await g.evaluate("async (s)=>{const make=new Function(s+';return makeWebSound')();const w=make();const t0=performance.now();await w.prepare();const ms=performance.now()-t0;const t=await w.makeTune();const pack=(b,i)=>{const u=new Uint8Array(b.getChannelData(i).buffer);let r='';for(let k=0;k<u.length;k+=8192)r+=String.fromCharCode(...u.subarray(k,k+8192));return btoa(r)};return [ms,t.sampleRate,pack(t,0),w.bellsNow().map(b=>pack(b,0))]}",s)
        r=d[1]; x=np.frombuffer(base64.b64decode(d[2]),np.float32).astype(float); np.save('/tmp/tune.npy',x)
        xx=np.concatenate([x,x[:r*4]]); env=np.abs(hilbert(xx)); m=sosfiltfilt(butter(4,[15,80],'bandpass',fs=r,output='sos'),env)
        fl=[np.sqrt((m[i*r:(i+1)*r]**2).mean())/env[i*r:(i+1)*r].mean() for i in range(len(x)//r)]; lv=[np.sqrt((x[i*r:(i+1)*r]**2).mean()) for i in range(len(x)//r)]
        print(tag[:70],'| made in %d ms, %d s, peak %.3f, rms %.4f'%(d[0],len(x)/r,abs(x).max(),np.sqrt((x**2).mean())),'| step at the loop %.5f'%abs(x[0]-x[-1]))
        print('  flutter mean %.3f worst %.3f  '%(np.mean(fl),max(fl)),' '.join('%02d'%(100*f) for f in fl)); print('  loudness ',' '.join('%02d'%(1000*v) for v in lv))
        print('  bells peak',[round(float(abs(np.frombuffer(base64.b64decode(q),np.float32)).max()),3) for q in d[3]])
    await b.close()
asyncio.run(main())
