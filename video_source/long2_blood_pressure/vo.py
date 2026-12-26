import sys,json,re,numpy as np,soundfile as sf,os
os.environ['HF_HUB_DISABLE_XET']='1'
sys.path.insert(0,'.'); from script import S
H='/tmp/claude-0/s/403302907423/scratchpad/yt/v2'; src=open(H+'/voice.py').read()
import difflib
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
k=Kokoro(H+'/../kok/kokoro.onnx',H+'/../kok/voices.bin'); wm=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
norm=lambda w: re.sub(r'[^a-z0-9]','',w.lower())
exec(src[src.index('def align'):src.index('names=')])
part,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('vo',exist_ok=True); out={}
for j,(id_,sec,sp,sh) in enumerate(S):
    if j%n!=part: continue
    a,sr=k.create(sp,voice='am_michael',speed=1.05,lang='en-us'); nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-int(.03*sr)):nz[-1]+int(.08*sr)]
    sf.write(f'vo/{id_}.wav',a,sr,subtype='PCM_16'); t,m=align(a,sr,sh.replace('*','')); t=t[0] if isinstance(t,tuple) and len(t)==2 and not isinstance(t[0],(int,float)) else t
    out[id_]=dict(dur=len(a)/sr,words=[[w,float(x[0]),float(x[1])] for w,x in zip(sh.split(),t)],match=m)
json.dump(out,open(f'vo/info{part}.json','w'))
