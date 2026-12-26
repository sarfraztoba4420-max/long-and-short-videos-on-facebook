import os,sys,re,json,subprocess,math,wave
import numpy as np, cairo, soundfile as sf
H0='/tmp/claude-0/s/403302907423/scratchpad'; D=H0+'/long'; W,Hh,FPS=1920,1080,24
md=open('/home/user/YouTube_Pilot/LongForm/1_Heart_Attack_Full_Story.md').read()
body=md.split('## Script')[1].split('## Description')[0]
secs=[]
for blk in re.split(r'\n### ',body)[1:]:
    t,_,txt=blk.partition('\n'); txt=txt.split('*This video')[0].strip()
    secs.append((t.strip(),[s for s in re.split(r'(?<=[.?!])\s+',txt) if s]))
# per section: [(first sentence, shot)], [(sentence, item)]
PLAN={
'Hook':([(0,'turn')],[]),
'Your heart needs its own blood supply':([(0,'turn'),(3,'cor')],[(3,'Coronary arteries'),(6,'Block one: that muscle suffers')]),
'How plaque builds up':([(0,'healthy'),(1,'grow')],[(1,'BP, smoking, sugar, LDL'),(2,'LDL enters the wall'),(3,'Immune cells react'),(5,'Plaque = atherosclerosis'),(7,'Usually silent')]),
'The moment it happens':([(0,'grow'),(2,'rupture')],[(2,'Plaque cap breaks'),(4,'Platelets stick'),(5,'Clot forms'),(6,'Artery blocked')]),
'Minute by minute':([(0,'block')],[(1,'At once: squeeze weakens'),(2,'20 to 40 min: cells start dying'),(4,'Hours: damage spreads'),(5,'Lost muscle becomes scar'),(8,'Time is muscle')]),
'The warning signs':([(0,'turn')],[(1,'Chest pressure or pain'),(3,'Arm, back, neck, jaw, stomach'),(4,'Short of breath'),(5,'Cold sweat, nausea, lightheaded'),(6,'Women: also tiredness, back/jaw pain'),(7,'Elderly, diabetes: may be mild')]),
'What to do':([(0,'turn')],[(0,'Call 911'),(1,"Don't drive yourself"),(4,'Aspirin only if dispatcher advises'),(6,'Sit or rest, unlock the door'),(7,'Note the time')]),
'What happens at the hospital':([(0,'turn'),(2,'stent')],[(0,'ECG'),(1,'Troponin blood test'),(2,'Catheter from wrist or groin'),(3,'Balloon + stent'),(4,'Goal: about 90 minutes'),(5,'Or clot-dissolving medicine'),(6,'Sometimes bypass surgery')]),
'Heart attack or cardiac arrest?':([(0,'turn')],[(1,'ATTACK: blood flow problem'),(2,'Usually awake, breathing'),(3,'ARREST: electrical problem'),(5,'Collapses, not breathing normally'),(7,'Call 911, push 100-120/min, use AED'),(9,'"Cough CPR": not recommended')]),
'After a heart attack':([(0,'healthy')],[(1,'Cardiac rehabilitation'),(3,"Don't stop medicines on your own")]),
'Lowering your risk':([(0,'healthy')],[(1,'Eat well'),(2,'150+ min activity a week'),(3,'No nicotine'),(4,'7 to 9 hours of sleep'),(5,'Healthy weight'),(6,'Cholesterol, sugar, blood pressure')]),
'Close':([(0,'turn')],[(1,'Plaque is silent'),(2,'Minutes matter'),(3,'Call 911')]),
}
# ---------- voice (same American voice as the Shorts) ----------
from kokoro_onnx import Kokoro
os.makedirs(D+'/vo',exist_ok=True); k=Kokoro(H0+'/yt/kok/kokoro.onnx',H0+'/yt/kok/voices.bin')
SR=24000; audio=[np.zeros(int(.3*SR))]; cur=.3; timeline=[]
for si,(t,sents) in enumerate(secs):
    st={'title':t,'start':cur,'sent':[]}
    for i,s in enumerate(sents):
        p=f'{D}/vo/{si}_{i}.wav'
        if not os.path.exists(p):
            a,sr=k.create(s.replace('911','nine one one'),voice='am_michael',speed=1.0,lang='en-us'); sf.write(p,a,sr,subtype='PCM_16')
        a,sr=sf.read(p); st['sent'].append((cur,cur+len(a)/sr,s)); gap=0.28
        audio+= [a,np.zeros(int(gap*SR))]; cur+=len(a)/sr+gap
    audio.append(np.zeros(int(.7*SR))); cur+=.7; st['end']=cur; timeline.append(st)
vo=np.concatenate(audio)
# quiet pad under the voice
tt=np.arange(len(vo))/SR; pad=np.zeros(len(vo))
for f in (110,164.8,220,277.2): pad+=np.sin(2*np.pi*f*tt+f)*(0.6+0.4*np.sin(2*np.pi*tt/(7+f/100)))
pad*=0.006*np.minimum(1,np.minimum(tt/2,(tt[-1]-tt)/2))
sf.write(D+'/mix.wav',vo+pad,SR,subtype='PCM_16')
print('audio seconds',len(vo)/SR,flush=True)
if '--audio' in sys.argv: sys.exit()
# ---------- 3D shots -> smooth 24 fps frames ----------
RATE={'blockturn':8,'plaqueflow':12,'stentflow':12,'turn':8,'cor':8,'healthy':12,'grow':6,'rupture':6,'block':6,'stent':5}
CLIP={}
def clip(n):
    if n not in CLIP:
        r=subprocess.run(['ffmpeg','-v','error','-framerate',str(RATE[n]),'-i',f'{D}/shots/{n}/%03d.png','-vf',
            f'minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1','-f','rawvideo','-pix_fmt','bgra','-'],capture_output=True,check=True).stdout
        CLIP[n]=np.frombuffer(r,np.uint8).reshape(-1,540,960,4)
    return CLIP[n]
def shotframe(n,t):
    c=clip(n); L=len(c); i=int(t*FPS)
    if n in('turn','cor','blockturn'): i%=2*L-2; i=i if i<L else 2*L-2-i; return c[i]
    if n=='block' and i>=L: return shotframe('blockturn',t-L/FPS)
    if n in('grow','stent') and i>=L: return shotframe(n+'flow' if n=='stent' else 'plaqueflow',t-L/FPS)
    if n in('healthy','plaqueflow','stentflow'):
        X=24; P=L-X; j=i%P
        if i>=P and j<X: a=j/X; return (c[j]*a+c[j+P]*(1-a)).astype(np.uint8)
        return c[j]
    return c[min(i,L-1)]
def surf(a):
    b=a.copy(); return cairo.ImageSurface.create_for_data(memoryview(b),cairo.FORMAT_ARGB32,960,540,3840),b
def font(cr,s,bold=True): cr.select_font_face('Inter',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(s)
def wrap(cr,s,w):
    out=[''];
    for wd in s.split():
        n=(out[-1]+' '+wd).strip()
        if cr.text_extents(n).x_advance>w and out[-1]: out.append(wd)
        else: out[-1]=n
    return out
def frame(cr,t):
    st=next((s for s in timeline if t<s['end']),timeline[-1]); shots,items=PLAN[st['title']]
    starts=[(st['start'] if i==0 else st['sent'][min(i,len(st['sent'])-1)][0],n) for i,n in shots]
    k=max(i for i,(s,_) in enumerate(starts) if t>=s-1e-6 or i==0); s0,n=starts[k]
    img=shotframe(n,max(0,t-s0)); heart=n in('turn','cor','block')
    cr.set_source_rgb(*(img[5,5,:3][::-1]/255)); cr.paint()
    fade=min(1,max(0,(t-s0)/0.4))
    sf_,keep=surf(img); cr.save()
    fx,fy,zoom,ring,F_,age=camera(n,st,s0,t); dx=430 if (heart and items) else 0
    k_=1.76 if heart else 2
    if heart:
        zoom=min(zoom,1.3); b=(t*1.15)%1
        zoom*=1-0.016*math.exp(-((b-0.12)/0.07)**2)-0.009*math.exp(-((b-0.42)/0.06)**2)
        if n=='block' and t-s0>8: ring=False
    else:  # never pan past the edge of the render
        fx=min(960-480/zoom,max(480/zoom,fx)); fy=min(540-270/zoom,max(270/zoom,fy))
    cx,cy=W/2+dx,(475 if heart else Hh/2)
    cr.translate(cx,cy); cr.scale(k_*zoom,k_*zoom); cr.translate(-fx,-fy); cr.set_source_surface(sf_,0,0)
    cr.get_source().set_filter(cairo.FILTER_BILINEAR); cr.paint_with_alpha(fade); cr.restore()
    if ring:
        px,py=cx+k_*zoom*(F_[0]-fx),cy+k_*zoom*(F_[1]-fy); pulse=(age*1.3)%1
        cr.new_path(); cr.set_line_width(9); cr.set_source_rgba(1,0.83,0.08,0.95); cr.arc(px,py,72+6*math.sin(age*7),0,7); cr.stroke()
        cr.set_line_width(5); cr.set_source_rgba(1,0.83,0.08,1-pulse); cr.arc(px,py,80+55*pulse,0,7); cr.stroke()
    shown=[(i,x) for i,x in items if t>=st['sent'][min(i,len(st['sent'])-1)][0]]
    if items and heart:
        g=cairo.LinearGradient(0,0,1200,0); g.add_color_stop_rgba(0,0,0.02,0.05,0.93); g.add_color_stop_rgba(0.6,0,0.02,0.05,0.75); g.add_color_stop_rgba(1,0,0.02,0.05,0)
        cr.set_source(g); cr.rectangle(0,0,1200,1080); cr.fill()
    g=cairo.LinearGradient(0,0,0,180); g.add_color_stop_rgba(0,0,0,0,0.75); g.add_color_stop_rgba(1,0,0,0,0)
    cr.set_source(g); cr.rectangle(0,0,W,180); cr.fill()
    title={'Hook':'Heart attack: what happens, and what to do','Close':'Remember these three things'}.get(st['title'],st['title'])
    font(cr,54); cr.set_source_rgb(1,1,1); cr.move_to(70,100); cr.show_text(title)
    cr.set_source_rgb(0.93,0.2,0.2); cr.rectangle(70,122,150,8); cr.fill()
    y=230
    for i,x in (shown if heart else shown[-1:]):
        a=min(1,(t-st['sent'][min(i,len(st['sent'])-1)][0])/0.35); font(cr,38); lines=wrap(cr,x,660)
        if not heart:
            wd=max(cr.text_extents(l).x_advance for l in lines)
            cr.set_source_rgba(0,0,0,0.7*a); cr.rectangle(50,y-55,wd+95,48*len(lines)+32); cr.fill()
        cr.set_source_rgba(0.93,0.25,0.2,a); cr.new_path(); cr.arc(86-30*(1-a),y-13,9,0,7); cr.fill()
        cr.set_source_rgba(1,1,1,a)
        for l in lines: cr.move_to(115-30*(1-a),y); cr.show_text(l); y+=48
        y+=36
    if n=='cor':
        for j,(lab,c) in enumerate((('LAD: left anterior descending',(1,.6,.1)),('LCX: left circumflex',(.3,.75,1)),('RCA: right coronary artery',(.3,.9,.45)))):
            font(cr,30); cr.set_source_rgb(*c); cr.move_to(70,680+j*46); cr.show_text(lab)
    note={'block':'Illustration: blockage in the left anterior descending artery. Affected area is approximate.',
          'grow':'Cutaway. Not to scale: blood cells are enlarged.','healthy':'Cutaway. Not to scale: blood cells are enlarged.',
          'rupture':'Cutaway. Not to scale: cells and platelets are enlarged.','stent':'Simplified. The stent presses plaque into the wall; it does not remove it.'}.get(n)
    if note: font(cr,24,False); cr.set_source_rgba(1,1,1,0.7); e=cr.text_extents(note); cr.move_to(W-e.x_advance-40,880); cr.show_text(note)
    cap=next((x for a,b,x in st['sent'] if a<=t<b+0.28),None)
    if cap:
        font(cr,42); ls=wrap(cr,cap,1560); y=1050-56*(len(ls)-1)
        cr.set_source_rgba(0,0,0,0.68); cr.rectangle(120,y-58,1680,56*len(ls)+32); cr.fill()
        cr.set_source_rgb(1,1,1)
        for l in ls: e=cr.text_extents(l); cr.move_to(W/2-e.x_advance/2,y); cr.show_text(l); y+=56
    if t>cur-6:
        font(cr,22,False); cr.set_source_rgba(1,1,1,0.85); cr.move_to(70,860); cr.show_text('3D heart: HuBMAP Human Reference Atlas (CC BY 4.0), modified. Educational only, not medical advice.')
# (x, y in the 960x540 render, zoom, ring?)
WIDE=(480,270,1.0,False)
FOCUS={'turn':[WIDE,(500,300,1.22,False),(480,240,1.08,False),(530,330,1.3,False)],
 'cor':[WIDE,(500,290,1.25,False),(470,330,1.15,False),(530,260,1.3,False)],
 'block':[WIDE,(508,273,1.45,True),(540,350,1.3,False),(508,273,1.2,True),(540,400,1.45,False)],
 'healthy':[WIDE,(330,300,1.3,False),(600,250,1.15,False),(480,330,1.4,False)],
 'grow':[WIDE,(480,150,1.45,False),(480,290,1.3,False),(330,270,1.2,False),(560,190,1.55,False)],
 'rupture':[WIDE,(440,135,1.6,True),(430,260,1.35,False),(300,270,1.25,False),(430,300,1.6,False),(480,270,1.12,False)],
 'stent':[WIDE,(480,270,1.3,False),(480,110,1.6,False),(600,270,1.35,False)]}
def smooth(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def camera(n,st,s0,t):
    starts=[a for a,b,x in st['sent'] if a>=s0-1e-6] or [s0]
    i=max([j for j,a in enumerate(starts) if t>=a] or [0]); F=FOCUS[n]
    # a moving 3D build-up is shown whole first; after it, every sentence gets its own framing
    cur_=F[i%len(F)]; prv=F[(i-1)%len(F)] if i else F[0]
    a=smooth((t-starts[i])/0.7); fx,fy,z=(prv[k]+(cur_[k]-prv[k])*a for k in range(3))
    z*=1+0.07*min(1,(t-starts[i])/7)
    return fx,fy,z,cur_[3] and a>=1,cur_,t-starts[i]
surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,Hh)
if '--tail' in sys.argv:
    a=math.floor(timeline[-1]['start']*FPS)/FPS
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',D+'/tail.mp4'],stdin=subprocess.PIPE)
    for f in range(round(a*FPS),int(cur*FPS)):
        frame(cairo.Context(surface),f/FPS); surface.flush(); p.stdin.write(bytes(surface.get_data()))
    p.stdin.close(); p.wait(); open(D+'/tail.txt','w').write(repr(a)); sys.exit()
if '--clip' in sys.argv:
    a,b=timeline[2]['start'],timeline[3]['end']; O='/home/user/YouTube_Pilot/LongForm/1_Sample_Plaque_and_Clot.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r',str(FPS),'-i','-','-ss',str(a),'-t',str(b-a),'-i',D+'/mix.wav',
        '-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-2','-ar','48000','-c:a','aac','-b:a','160k','-shortest',O],stdin=subprocess.PIPE)
    for f in range(int((b-a)*FPS)):
        frame(cairo.Context(surface),a+f/FPS); surface.flush(); p.stdin.write(bytes(surface.get_data()))
    p.stdin.close(); p.wait(); print('clip',O,b-a); sys.exit()
prev=[t for t in (float(x) for x in sys.argv[1:] if x[0].isdigit())]
if prev:
    for j,t in enumerate(prev): frame(cairo.Context(surface),t); surface.write_to_png(f'{D}/pv{j}.png')
    print([s['start'] for s in timeline]); sys.exit()
OUT='/home/user/YouTube_Pilot/LongForm/1_Heart_Attack_3D.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r',str(FPS),'-i','-','-i',D+'/mix.wav',
    '-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-2','-ar','48000','-c:a','aac','-b:a','192k','-shortest',OUT],stdin=subprocess.PIPE)
for f in range(int(cur*FPS)):
    frame(cairo.Context(surface),f/FPS); surface.flush(); p.stdin.write(bytes(surface.get_data()))
p.stdin.close(); p.wait(); print('done',OUT,cur)
