import wave,numpy as np,os
os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
w=wave.open('a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2); print('HEARD:',' '.join(s.text.strip() for s in m.transcribe(a,language='en')[0]))
