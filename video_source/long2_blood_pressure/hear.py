import wave,numpy as np,os,sys,re,difflib
os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
from script import S
f=sys.argv[1]; w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2); h=' '.join(s.text.strip() for s in m.transcribe(a,language='en',vad_filter=True)[0]); open(f+'.txt','w').write(h); print('DONE')
