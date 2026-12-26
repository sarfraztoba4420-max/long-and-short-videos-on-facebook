import json, wave
from piper import PiperVoice
from piper.config import SynthesisConfig
v=PiperVoice.load('voice/en_US-ryan-high.onnx'); d=[]
for i,t in enumerate(json.load(open('lines.json'))):
    with wave.open(f'l{i}.wav','wb') as w: v.synthesize_wav(t, w, syn_config=SynthesisConfig(length_scale=0.95))
    w=wave.open(f'l{i}.wav'); d.append(w.getnframes()/w.getframerate())
json.dump(d,open('dur.json','w')); print([round(x,2) for x in d], round(sum(d),1))
