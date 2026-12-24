# how rough is a recording? share of loudness flutter at 15-90 Hz (heard as buzz), bass share, what lies above 1500 Hz
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,hilbert,welch
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); r=24000; x=x[r:]
    e=np.sqrt((x**2).mean()); 
    F,Pxx=welch(x,r,nperseg=r); tot=Pxx.sum(); band=lambda a,b:10*np.log10(Pxx[(F>=a)&(F<b)].sum()/tot+1e-12)
    env=np.abs(hilbert(x)); s=butter(4,[15,90],'bandpass',fs=r,output='sos'); m=sosfiltfilt(s,env); w=r//2; q=[np.sqrt((m[i:i+w]**2).mean())/(env[i:i+w].mean()+1e-6) for i in range(0,len(x)-w,w) if env[i:i+w].mean()>e*0.2]
    print(f.split('/')[-1],'sec',len(x)//r,'peak %.3f rms %.4f'%(abs(x).max(),e),'| flutter 15-90 Hz: mean %.3f worst %.3f'%(np.mean(q),max(q)),'| dB of total: <120Hz %.1f, 120-800 %.1f, 800-1500 %.1f, 1500-4000 %.1f, >4000 %.1f'%(band(0,120),band(120,800),band(800,1500),band(1500,4000),band(4000,12000)))
