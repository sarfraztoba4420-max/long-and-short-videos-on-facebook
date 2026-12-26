# word times for long video 1: whisper word times matched to the real script
import os,re,json,wave,numpy as np,difflib
os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
S='/tmp/claude-0/s/403302907423/scratchpad/'
w=wave.open(S+'tt/a1.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
H=[(x.word.strip(),x.start,x.end) for s in m.transcribe(a,language='en',beam_size=3,word_timestamps=True)[0] for x in s.words]
md=open('/home/user/YouTube_Pilot/LongForm/1_Heart_Attack_Full_Story.md').read(); body=md.split('## Script')[1].split('## Description')[0]; W=[]
for blk in re.split(r'\n### ',body)[1:]:
    t,_,txt=blk.partition('\n'); txt=txt.split('*This video')[0].strip()
    for s in [s for s in re.split(r'(?<=[.?!])\s+',txt) if s]: W+=[(x,k==0) for k,x in enumerate(s.split())]
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
A=[n(x) for x,_ in W]; B=[n(x) for x,_,_ in H]; q=difflib.SequenceMatcher(None,A,B,autojunk=False); T=[None]*len(A)
for o,i,j,k,l in q.get_opcodes():
    if o=='equal':
        for d in range(j-i): T[i+d]=(H[k+d][1],H[k+d][2])
    elif o=='replace':
        t0,t1=H[k][1],H[l-1][2]; L=[max(2,len(A[i+d])) for d in range(j-i)]; c=np.cumsum([0]+L)/sum(L)
        for d in range(j-i): T[i+d]=(t0+(t1-t0)*c[d],t0+(t1-t0)*c[d+1])
        print('script:',' '.join(x for x,_ in W[i:j]),'| heard:',' '.join(x[0] for x in H[k:l]),round(t0,2))
    else: print(o,[x for x,_ in W[i:j]],[x[0] for x in H[k:l]])
for i in range(len(T)):
    if T[i] is None:
        p=next(T[x] for x in range(i-1,-1,-1) if T[x]); f=next(T[x] for x in range(i+1,len(T)) if T[x]); T[i]=(p[1],max(p[1]+.05,f[0]))
json.dump([[x,round(a_,3),round(b_,3)] for (x,_),(a_,b_) in zip(W,T)],open('w1.json','w')); print('match',round(q.ratio(),3),len(W)); print([ (x,t) for (x,_),t in zip(W,T)][-14:])
