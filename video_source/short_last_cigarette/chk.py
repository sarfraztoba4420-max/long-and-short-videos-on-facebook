import subprocess,numpy as np
O='/home/user/YouTube_Pilot/Shorts_3D/1_Last_Cigarette.mp4'
r=subprocess.run(['ffmpeg','-v','error','-i',O,'-vf','scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,480,270).astype(float); d=np.abs(np.diff(a,axis=0)).mean((1,2)); run=best=0
for x in d: run=run+1 if x<.12 else 0; best=max(best,run)
print('frames',len(a),'longest still run (frames)',best,'min/median motion',d.min().round(2),np.median(d).round(2)); print('loop seam last->first',np.abs(a[-1]-a[0]).mean().round(2)); s=np.sort(np.argsort(d)[-10:]); print('biggest jumps at s',(s/24).round(2),d[s].round(0))
