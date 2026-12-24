# media key: page route (keydown) and browser route (MPRIS over dbus, as the operating system does it)
import asyncio,subprocess,re
from playwright.async_api import async_playwright as P
def names():
    o=subprocess.run(['gdbus','call','--session','--dest','org.freedesktop.DBus','--object-path','/org/freedesktop/DBus','--method','org.freedesktop.DBus.ListNames'],capture_output=True,text=True).stdout
    return re.findall(r"org\.mpris\.MediaPlayer2\.[\w.]+",o)
def osKey():
    n=names()
    if not n: return 'no media session'
    r=subprocess.run(['gdbus','call','--session','--dest',n[0],'--object-path','/org/mpris/MediaPlayer2','--method','org.mpris.MediaPlayer2.Player.PlayPause'],capture_output=True,text=True); return (r.stdout+r.stderr).strip()
YT="""window.YT={PlayerState:{ENDED:0,PLAYING:1,PAUSED:2,BUFFERING:3},Player:class{constructor(el,o){this.s=5;this.e=o.events;window.__yt=this;window.__log=[];setTimeout(()=>this.e.onReady({}),50)}getPlayerState(){return this.s}set(v){this.s=v;window.__log.push(v);this.e.onStateChange({data:v})}playVideo(){if(this.s!==1)setTimeout(()=>this.set(1),30)}pauseVideo(){if(this.s===1)setTimeout(()=>this.set(2),30)}stopVideo(){this.set(5)}mute(){}unMute(){}setVolume(){}}};onYouTubeIframeAPIReady();"""
async def main():
  async with P() as p:
    b=await p.chromium.launch(headless=False,ignore_default_args=['--disable-component-extensions-with-background-pages','--mute-audio'],args=['--enable-features=HardwareMediaKeyHandling,MediaSessionService','--autoplay-policy=no-user-gesture-required']); c=await b.new_context(viewport=dict(width=1440,height=800)); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    await g.route('**/*youtube*/**',lambda r:r.fulfill(content_type='text/javascript',body=YT) if 'iframe_api' in r.request.url else r.fulfill(content_type='text/html',body='<p>video'))
    K="document.activeElement.dispatchEvent(new KeyboardEvent('keydown',{key:'MediaPlayPause',bubbles:true}))"
    await g.goto('http://localhost:8123/'); await g.evaluate("sessionStorage.setItem('splashSeen','yes')"); await g.reload(); await g.wait_for_timeout(2500)
    st="window.__yt?.s"
    print('video at start',await g.evaluate(st)); 
    for i in range(3): await g.evaluate(K); await g.wait_for_timeout(700); print(' key -> video',await g.evaluate(st), await g.evaluate('scrollY'))
    # the browser already did it: no second change
    n=await g.evaluate("__log.length"); await g.evaluate("__yt.set(__yt.s===1?2:1);"+K); await g.wait_for_timeout(700); print('done by the browser before the key: changes',await g.evaluate("__log.length")-n)
    n=await g.evaluate("__log.length"); await g.evaluate(K+";setTimeout(()=>__yt.set(__yt.s===1?2:1),120)"); await g.wait_for_timeout(700); print('done by the browser after the key: changes',await g.evaluate("__log.length")-n)
    await g.evaluate("__yt.set(2);scrollTo(0,0)"); await g.wait_for_timeout(900); y=await g.evaluate('scrollY'); await g.evaluate(K); await g.wait_for_timeout(700); print('video off screen: state',await g.evaluate(st),'page moved',await g.evaluate('scrollY')-y)
    # whole web
    await g.click('#web-open'); await g.wait_for_timeout(900); W="[document.getElementById('web-play').classList.contains('on'),document.getElementById('web-year').textContent,navigator.mediaSession.playbackState]"
    print('web open',await g.evaluate(W),'session',names())
    await g.evaluate(K); await g.wait_for_timeout(1500); print(' key',await g.evaluate(W),'session',names())
    for i in range(4): print('  system key',osKey()); await g.wait_for_timeout(900); print('   ->',await g.evaluate(W))
    t=await c.new_page(); await t.goto('about:blank'); await t.bring_to_front(); await g.wait_for_timeout(600); print(' other tab in front, playing',await g.evaluate(W)); print('  system key',osKey()); await t.wait_for_timeout(900); print('   ->',await g.evaluate(W)); await t.close(); await g.bring_to_front()
    await g.keyboard.press('Space'); await g.wait_for_timeout(700); print(' space',await g.evaluate(W)); await g.keyboard.press('Space'); await g.wait_for_timeout(700); print(' space',await g.evaluate(W))
    # path
    await g.mouse.move(700,300); await g.click('#web-path-open'); 
    for i,q in (('from','upright walking'),('to','World Wide Web')):
        await g.fill('#web-'+i,q); await g.wait_for_timeout(400); await g.locator('#web-'+i+'-list li').first.click(); await g.wait_for_timeout(900)
    PW="[document.getElementById('path-play').classList.contains('on'),navigator.mediaSession.playbackState]"
    print('path',await g.evaluate(PW)); await g.evaluate(K); await g.wait_for_timeout(1200); print(' key',await g.evaluate(PW)); print('  system key',osKey()); await g.wait_for_timeout(700); print('   ->',await g.evaluate(PW)); print('  system key',osKey()); await g.wait_for_timeout(700); print('   ->',await g.evaluate(PW))
    await g.evaluate("document.getElementById('web').close()"); await g.wait_for_timeout(1000); print('web closed, session',names(),await g.evaluate("navigator.mediaSession.playbackState")); print('errors',er); await b.close()
asyncio.run(main())
