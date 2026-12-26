import sys,json,re,numpy as np,soundfile as sf,os
os.environ['HF_HUB_DISABLE_XET']='1'
src=open('/tmp/claude-0/s/403302907423/scratchpad/yt/v2/voice.py').read()
HERE='/tmp/claude-0/s/403302907423/scratchpad/yt/v2'
import difflib
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
k=Kokoro(f'{HERE}/../kok/kokoro.onnx',f'{HERE}/../kok/voices.bin'); wm=WhisperModel('small',device='cpu',compute_type='int8')
norm=lambda w: re.sub(r'[^a-z0-9]','',w.lower())
exec(src[src.index('def align'):src.index('names=')])
import sys; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/walk'); from scriptsW import S; NM=sys.argv[1]; os.chdir('/tmp/claude-0/s/403302907423/scratchpad/walk/'+NM); LINES=S[NM]
out=[]
for i,(sp,sh) in enumerate(LINES):
    a,sr=k.create(sp,voice='am_michael',speed=1.06,lang='en-us')
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-int(.03*sr)):nz[-1]+int(.08*sr)]
    sf.write(f'l{i}.wav',a,sr,subtype='PCM_16')
    disp=sh.replace('*','')
    t,m=align(a,sr,disp); t=t[0] if isinstance(t,tuple) and len(t)==2 and not isinstance(t[0],(int,float)) else t
    out.append(dict(dur=len(a)/sr,words=[[w,float(x[0]),float(x[1])] for w,x in zip(sh.split(),t)],match=m)); print(i,round(len(a)/sr,2),round(m,2),flush=True)
json.dump(out,open('info.json','w')); print('total',sum(o['dur'] for o in out))
