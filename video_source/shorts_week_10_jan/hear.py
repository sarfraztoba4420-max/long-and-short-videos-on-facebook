import subprocess,numpy as np,os,sys,json,re
os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3); n2w={'0':'zero','1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten','13':'thirteen','16':'sixteen','26':'twentysix','30':'thirty','58':'fiftyeight','60':'sixty','400':'fourhundred','300':'threehundred','4x':'four','4pm':'fourpm'}
def norm(s):
    s=s.lower().replace('%',' percent').replace('one-way','one way').replace('p.m.','pm').replace('mg','milligrams'); s=re.sub(r"[^a-z0-9' ]",' ',s); w=[n2w.get(x,x) for x in s.split()]; s=' '.join(w)
    for a,b in(('twenty six','twentysix'),('fifty eight','fiftyeight'),('four hundred','fourhundred'),('three hundred','threehundred')): s=s.replace(a,b)
    return s.split()
exec(open('scripts.py').read().split('if __name__')[0]) if os.path.exists('scripts.py') else None
import difflib
for v in sys.argv[1:]:
    src=f'aud/{v}.wav' if not v.endswith('.mp4') else v; r=subprocess.run(['ffmpeg','-v','error','-i',src,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True).stdout; a=np.frombuffer(r,np.int16).astype(np.float32)/32768; t=' '.join(s.text.strip() for s in m.transcribe(a,language='en',beam_size=3)[0]); k=v if not v.endswith('.mp4') else sys.argv[-1]
    I=json.load(open(f"{re.sub('.*/|[.]mp4','',v) if not v.endswith('.mp4') else os.environ.get('K')}/info.json")); ref=' '.join(x.replace('*','') for l in I for x,_,_ in l['words']); A,B=norm(ref),norm(t); q=difflib.SequenceMatcher(None,A,B,autojunk=False); print(v,'match',round(q.ratio(),3),[(' '.join(A[i:j]),' '.join(B[k_:l])) for o,i,j,k_,l in q.get_opcodes() if o!='equal'])
