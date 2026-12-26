# plan.py : every shot, text and sound of the seven videos, tied to the spoken words. writes timeline.json (editing) and shots.json (rendering)
import json,sys,os; W='/tmp/claude-0/s/403302907423/scratchpad/wk4/'; sys.path.insert(0,W); from bodyb import KB,BD; import math
GAP=dict(s=.16,l=.20); TLN=dict(shots=[],starts={},total={},ov={},fx={},mus={}); Q={}; q24=lambda t:round(t*24)/24
class Vid:
    def __init__(s,v,gap,extra={},wide=0,tail=.30,first=.10):
        s.v=v; s.I=json.load(open(W+v+'/info.json')); s.st=[]; t=first; s.wide=wide; s.sh=[]; s.ov=[]; s.fx=[]; s.mus=[]
        for i,l in enumerate(s.I):
            if i: t+=gap+extra.get(i,0)
            s.st.append(round(t,3)); t+=l['dur']
        s.T=q24(t+tail)
    def w(s,l,k=None,j=0):
        if k is None: return s.st[l]
        h=[a for x,a,b in s.I[l]['words'] if x.lower().replace('*','').strip('.,?!').startswith(k.lower())]; assert len(h)>j,(s.v,l,k,j,[x for x,_,_ in s.I[l]['words']]); return s.st[l]+h[j]
    def cut(s,l,k=None,j=0,off=-.10): s.t0=0. if not s.sh else q24(s.w(l,k,j)+off); s.sh.append(dict(name=f'{s.v}{len(s.sh):02d}',video=s.v,t0=s.t0)); return s
    def R(s,l,k=None,j=0): return round(s.w(l,k,j)-s.t0,3)
    def go(s,py,cam=None,step=2,tr='zoom',**o): s.sh[-1].update(py=py,cam=cam,step=step,tr=tr,o=o); return s
    def big(s,txt,a,b=None,col='Y',y=None,x=None,sz=None,row=0): s.ov.append(dict(k='big',s=txt,a=round(a,3),b=b,col=col,y=y,x=x,sz=sz,row=row,n=len(s.sh)-1)); return s
    def tag(s,key,txt,a,b=None,dx=0,dy=0,col='W'): s.ov.append(dict(k='tag',key=key,s=txt,a=round(a,3),b=b,dx=dx,dy=dy,col=col,n=len(s.sh)-1)); return s
    def arr(s,key,a,b=None,ang=90,dx=0,dy=0): s.ov.append(dict(k='arr',key=key,a=round(a,3),b=b,ang=ang,dx=dx,dy=dy,n=len(s.sh)-1)); return s
    def misc(s,k,a,b=None,**o): s.ov.append(dict(k=k,a=round(a,3),b=b,n=len(s.sh)-1,**o)); return s
    def f(s,name,a,g=.5,**o): s.fx.append(dict(s=name,t=round(a,3),g=g,**o)); return s
    def m(s,a,kind): s.mus.append([round(a,3),kind]); return s
    def done(s):
        for a,b in zip(s.sh,s.sh[1:]+[dict(t0=s.T)]): a['dur']=round(b['t0']-a['t0'],5); assert a['dur']>.4,(a['name'],a['dur'])
        for i,a in enumerate(s.sh):
            n=a['name']; D=round((round(a['dur']*24)+3)/24,5); o=a.pop('o'); cam=a.pop('cam'); ev=dict(o.pop('ev',{})); py=a.pop('py'); st=a.pop('step'); st=(st+1 if s.wide else st) if py!='n_btn.py' else (2 if s.wide else 1); st=max(st,2) if py in('s_heart.py','n_spark.py','n_person.py','n_objs.py','x_crowd.py') else st
            old=py in('w_body.py','x_crowd.py','x_person.py','x_liver.py')
            if cam:
                m=len(cam); ts=[c[0] if (isinstance(c[0],(list,tuple)) is False and len(c)==(6 if old else 5)) else None for c in cam]; ts=[t if t is not None else D*j/(m-1 or 1) for j,t in enumerate(ts)]; cs=[c[1:] if len(c)==(6 if old else 5) else c for c in cam]
                ev['cam']=[[round(t,3),*c] for t,c in zip(ts,cs)] if old else [[round(t,3),list(c)] for t,c in zip(ts,cs)]
            Q[n]=dict(v=s.v,py=py,dur=D,ev=ev,step=st,res='1024x576' if s.wide else '576x1024',base=o.pop('base',n),**o)
        for x in s.ov: x['b']=x['b'] if x['b'] is not None else round(s.sh[x['n']]['t0']+s.sh[x['n']]['dur']-.04,3)
        TLN['shots']+=s.sh; TLN['starts'][s.v]=s.st; TLN['total'][s.v]=s.T; TLN['ov'][s.v]=s.ov; TLN['fx'][s.v]=s.fx; TLN['mus'][s.v]=s.mus
BODY=lambda bpm=72,**k:dict(base='full',ev=dict(bpm=bpm,still=.12,amp=0,SHOTCODE=KB+BD,**k))
DOCSUB=[["shoes03","shoes04"],["    light((-1.9,-2.0,2.4)","    [setattr(o,'hide_render',True) for o in sc.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('wl','wn','cb','crs')]; cam.dof.use_dof=False\n    light((-1.9,-2.0,2.4)"],["cam.dof.use_dof=True; cam.dof.aperture_fstop=2.2","keyl((0,0,1.2),.55,.5)"]]
HS=[["BE={'e1'","an0_=EV.get('cam'); BE={'e1'"],["get(S,[.28+.80*i for i in range(9)])","get(S,EV.get('be') or [.28+.80*i for i in range(12)])"],["amp=.058","amp=EV.get('amp',.058)"],["    r=math.radians(an); aim(","    if 'cam' in EV: an,d,z=[float(smk(t,[(a,b[i]) for a,b in EV['cam']])) for i in range(3)]; tg=A3([0,0,.1])\n    r=math.radians(an); aim("]]
heart=lambda **k:dict(base='a13',sub=HS,ev=k)
exec(open(W+'plan_s.py').read()); exec(open(W+'plan_l.py').read()) if os.path.exists(W+'plan_l.py') else None
if os.path.exists(W+'plan_r.py'): exec(open(W+'plan_r.py').read())
if os.path.exists(W+'plan_j.py'): exec(open(W+'plan_j.py').read())
if os.path.exists(W+'plan_p.py'): exec(open(W+'plan_p.py').read())
json.dump(TLN,open(W+'timeline.json','w'),indent=0); json.dump(Q,open(W+'shots.json','w'),indent=0)
if __name__=='__main__':
    for v in TLN['total']: L=[x for x in TLN['shots'] if x['video']==v]; print(v,TLN['total'][v],len(L),' '.join(f"{x['name'][len(v):]}:{x['dur']:.1f}" for x in L),'renders',sum(int(x['dur']*24/Q[x['name']]['step']) for x in L))
