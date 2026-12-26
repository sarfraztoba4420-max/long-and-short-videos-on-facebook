# shared by tl_dry.py and tl_age.py: line starts, cuts tied to words, list of renders
import json,sys,os
RT='/tmp/claude-0/s/403302907423/scratchpad/'; sys.path.insert(0,RT+'day'); os.chdir(RT+'lng'); from words import pick
FPS=24
class TL:
    def __init__(s,v,gap,tail,first=.20,base=.15):
        s.v=v; s.I=json.load(open(v+'/info.json')); s.N=len(s.I); s.S={}; t=first
        for i in range(s.N): s.S[i]=t; t+=s.I[i]['dur']+gap.get(i,base)
        s.T=round((s.S[s.N-1]+s.I[s.N-1]['dur']+tail)*FPS)/FPS; s.R=[]; s.V={}
    def w(s,l,k,j=0): return s.S[l]+pick(s.I[l]['words'],k,j)
    def we(s,l,k,j=0): return s.S[l]+pick(s.I[l]['words'],k,j,True)
    def q(s,t): return round(t*FPS)/FPS
    def A(s,n,t0,src=None,**o): s.R.append(dict(name=n,t0=s.q(t0),src=src or 'x:'+n,**o))
    def P(s,l,a=.10): return s.S[l]-a
    def done(s):      # lengths, joined clips
        for a,b in zip(s.R,s.R[1:]+[dict(t0=s.T)]): a['dur']=s.q(b['t0']-a['t0']); assert a['dur']>.3,(a['name'],a['dur'])
        s.BY={x['name']:x for x in s.R}
        for i,b in enumerate(s.R):
            if b.get('cont'): a=[x for x in s.R[:i] if x['src']==b['src']][-1]; b['off']=round(a.get('off',0)+(b['t0']-a['t0'])*a.get('rate',1),4)
    def B(s,n): return s.BY[n]['t0']
    def need(s,n): return max([x.get('off',0)+max(0,x['dur']*x.get('rate',1)) for x in s.R if x['src']==f'x:{n}' and not x.get('loop')]+[.5])
    def ev(s,n,**k): return {a:round(x-s.B(n),3) for a,x in k.items()}
    def rnd(s,n,py,step,ev=None,**o): s.V[n]=dict(py=py,step=step,ev=ev or {},**o)
    def write(s,cost):
        for n,x in s.V.items(): x['dur']=x.get('dur') or round((round(s.need(n)*FPS)+4)/FPS,5)
        json.dump(dict(shots=s.R,starts=s.S,total=s.T),open(f'{s.v}/timeline.json','w'),indent=0); Q=json.load(open('shots.json')) if os.path.exists('shots.json') else {}; L=[]
        for k in [k for k,x in Q.items() if x.get('v')==s.v]: Q.pop(k)
        miss=[x['src'][2:] for x in s.R if x['src'].startswith('x:') and x['src'][2:] not in s.V]
        for n,x in s.V.items():
            y=dict(v=s.v,py=x['py'],base=x.get('base',n),dur=round(x['dur'],5),ev=x['ev'],step=x['step'],lens=x.get('lens',1.0),sub=x.get('sub',[]))
            for k in('sx','sy','roll','bright','spp','dir'):
                if k in x: y[k]=x[k]
            assert n not in Q,n; Q[n]=y; f=round(x['dur']*FPS)//x['step']+1; L.append((n,x['step'],x.get('res','1024x576'),f,f*cost.get(x['py'],6)))
        json.dump(Q,open('shots.json','w'),indent=0); open(f'{s.v}/q.txt','w').write('\n'.join(f'{n} {k} {r}' for n,k,r,f,c in L)+'\n')
        if len(sys.argv)>1:
            for x in s.R: print(f"{x['t0']:7.2f} {x['dur']:5.2f} {x['name']:6s} {x['src']:9s} off {x.get('off',0):5.2f} rate {x.get('rate',1):5.2f}")
        print(s.v,'total',s.T,'shots',len(s.R),'renders',len(L),'frames',sum(x[3] for x in L),'est. worker minutes',round(sum(x[4] for x in L)/60),'| not made yet:',' '.join(dict.fromkeys(miss)))
