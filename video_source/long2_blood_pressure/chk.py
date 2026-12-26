# python3 chk.py file [start] [dur]: any still picture, black frame, or dead stretch?
import subprocess,sys,numpy as np
f=sys.argv[1]; a0=float(sys.argv[2]) if len(sys.argv)>2 else 0; du=['-t',sys.argv[3]] if len(sys.argv)>3 else []
r=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(a0),*du,'-i',f,'-vf','crop=1920:940:0:0,scale=320:156,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,156,320).astype(np.float32); d=np.abs(np.diff(a,axis=0)).mean((1,2)); run=0;best=[]
for i,x in enumerate(d):
    if x<.10: run+=1
    else:
        if run>=5: best.append((round(a0+(i-run)/24,2),run))
        run=0
if run>=5: best.append((round(a0+(len(d)-run)/24,2),run))
print(f'{a0}: frames {len(a)} min {d.min():.2f} median {np.median(d):.2f} dark {int((a.mean((1,2))<8).sum())} still runs (s, frames): {best}')
w=[d[i:i+48].mean() for i in range(0,len(d)-48,24)]; print('   calmest 2s windows:',[(round(a0+j,1),round(float(w[j]),2)) for j in np.argsort(w)[:5]])
