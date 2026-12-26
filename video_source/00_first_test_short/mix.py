import numpy as np, wave, json
SR=48000; tm=json.load(open('timing.json')); st=tm['starts']; T=tm['total']; N=int(SR*T)
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
    sr=w.getframerate()
    if w.getnchannels()==2: a=a.reshape(-1,2).mean(1)
    if sr!=SR: a=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR, np.arange(len(a)), a)
    return a
voice=np.zeros(N); fx=np.zeros(N); mus=np.zeros(N)
def add(buf,sig,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig)); buf[i:j]+=sig[:j-i]*g
for k,s in enumerate(st): add(voice, rd(f'l{k}.wav'), s+0.05)
voice/=np.abs(voice).max()/0.8
ch=[[220,261.6,329.6],[174.6,220,261.6],[261.6,329.6,392],[196,246.9,293.7]]
for b in range(int(T/4)+1):
    seg=np.arange(int(4.4*SR))/SR; env=np.minimum(1,seg/1.2)*np.minimum(1,(4.4-seg)/1.2)
    add(mus,sum(np.sin(2*np.pi*f*seg)+0.3*np.sin(4*np.pi*f*seg) for f in ch[b%4])*env*0.05,b*4)
for b in np.arange(0,T,60/90):
    s=np.arange(int(0.25*SR))/SR; add(mus,np.sin(2*np.pi*(45+60*np.exp(-25*s))*s)*np.exp(-12*s)*0.25,b)
def thump(g):
    s=np.arange(int(0.18*SR))/SR; return np.sin(2*np.pi*(38+40*np.exp(-30*s))*s)*np.exp(-18*s)*g
for b in np.arange(0,st[1],60/72): add(fx,thump(0.9),b+0.04); add(fx,thump(0.6),b+0.18)
rng=np.random.default_rng(2)
for s0 in st[1:]:
    L=int(0.45*SR); n=np.convolve(rng.standard_normal(L),np.ones(30)/30,'same'); add(fx,n*np.sin(np.pi*np.arange(L)/L)**2*0.5,s0-0.2)
L=int(0.25*SR); s=np.arange(L)/SR
add(fx,rng.standard_normal(L)*np.exp(-25*s)*0.9+np.sin(2*np.pi*90*s)*np.exp(-15*s)*0.6,st[3]+0.9)
for i in range(3):
    s=np.arange(int(0.18*SR))/SR; add(fx,np.sign(np.sin(2*np.pi*880*s))*0.12*np.minimum(1,(0.18-s)*50),st[7]+0.1+i*0.3)
env=np.convolve(np.abs(voice),np.ones(SR//10)/(SR//10),'same')
mix=voice+mus*(1-0.5*np.clip(env*6,0,1))*0.9+fx*0.7
fo=int(0.8*SR); mix[-fo:]*=np.linspace(1,0,fo); mix=np.tanh(mix*1.1)*0.9
w=wave.open('audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.stack([mix,mix],1)*32767).astype(np.int16).tobytes()); w.close()
