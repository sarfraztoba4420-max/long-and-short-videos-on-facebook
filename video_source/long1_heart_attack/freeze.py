import subprocess,numpy as np
r=subprocess.run(['ffmpeg','-v','error','-i','/home/user/YouTube_Pilot/LongForm/1_Heart_Attack_3D.mp4','-vf','fps=4,crop=1920:700:0:180,scale=192:70,format=gray','-f','rawvideo','-'],capture_output=True).stdout
f=np.frombuffer(r,np.uint8).reshape(-1,70,192).astype(float); d=np.abs(np.diff(f,axis=0)).mean((1,2)); start=None; n=0
for i,x in enumerate(list(d<0.35)+[False]):
    if x and start is None: start=i
    elif not x and start is not None:
        if i-start>=8: print('frozen',start/4,'-',i/4); n+=1
        start=None
print('frozen stretches:',n,'mean motion',d.mean())
