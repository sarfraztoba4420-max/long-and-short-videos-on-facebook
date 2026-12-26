# chk.py <file> : length, size, still stretches, dark frames, loop seam, loudness, peak
import subprocess,numpy as np,sys,re,os
O=sys.argv[1]; r=subprocess.run(['ffmpeg','-v','error','-i',O,'-vf','scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,480,270).astype(np.float32); d=np.abs(np.diff(a,axis=0)).mean((1,2)); run=best=at=0
for i,x in enumerate(d):
    run=run+1 if x<.12 else 0
    if run>best: best,at=run,i
p=subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,r_frame_rate,codec_name,duration:format=size,duration','-of','csv=p=0',O],capture_output=True,text=True).stdout.split(); m=a.mean((1,2))
print(os.path.basename(O),p); print(' frames',len(a),'longest still',best,'frames near',round(at/24,2),'s; min/median motion',d.min().round(2),np.median(d).round(2),'; darkest frame mean',m.min().round(1),'at',round(float(m.argmin())/24,2)); print(' loop seam (last->first)',np.abs(a[-1]-a[0]).mean().round(2))
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',O,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=e[e.rindex('Summary'):]; print(' loudness',re.search(r'I:\s+(-?[\d.]+) LUFS',s)[1],'LUFS; true peak',re.search(r'Peak:\s+(-?[\d.]+) dBFS',s)[1],'dBFS')
