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
# (spoken, shown)
LINES=[
("This is your last cigarette.","This is your *last* *cigarette.*"),
("Watch what happens inside you.","Watch what happens *inside* you."),
("Right now, nicotine is squeezing this artery.","Right now, *nicotine* is *squeezing* this artery."),
("And carbon monoxide is stealing some of oxygen's seats.","And *carbon* *monoxide* is *stealing* some of oxygen's seats."),
("Minutes after you quit, your heart rate drops.","*Minutes* after you quit, your *heart* *rate* *drops.*"),
("Twenty four hours. The nicotine in your blood hits zero.","*24* *hours.* The nicotine in your blood hits *zero.*"),
("A few days. Carbon monoxide falls to a nonsmoker's level. Oxygen gets its seats back.","A few *days.* Carbon monoxide falls to a nonsmoker's level. *Oxygen* gets its seats *back.*"),
("But look further down.","But look *further* *down.*"),
("Smoking helped build this plaque. And quitting won't just make it vanish.","Smoking helped build *this* *plaque.* And quitting won't just make it *vanish.*"),
("So, is it too late?","So, is it *too* *late?*"),
("No. One to two years in, your heart attack risk drops sharply.","*No.* 1 to 2 *years* in, your heart attack risk *drops* *sharply.*"),
("Fifteen years in, your risk of heart disease is close to a nonsmoker's.","*15* *years* in, your risk of heart disease is *close* to a *nonsmoker's.*"),
("And that clock starts the moment you decide...","And that *clock* starts the moment you *decide...*"),
]
out=[]
for i,(sp,sh) in enumerate(LINES):
    a,sr=k.create(sp,voice='am_michael',speed=1.06,lang='en-us')
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-int(.03*sr)):nz[-1]+int(.08*sr)]
    sf.write(f'l{i}.wav',a,sr,subtype='PCM_16')
    disp=sh.replace('*','')
    t,m=align(a,sr,disp); t=t[0] if isinstance(t,tuple) and len(t)==2 and not isinstance(t[0],(int,float)) else t
    out.append(dict(dur=len(a)/sr,words=[[w,float(x[0]),float(x[1])] for w,x in zip(sh.split(),t)],match=m)); print(i,round(len(a)/sr,2),round(m,2),flush=True)
json.dump(out,open('info.json','w')); print('total',sum(o['dur'] for o in out))
