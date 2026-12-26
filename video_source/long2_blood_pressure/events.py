# records the first moment every headline and label appears, so sounds land exactly on the picture
import json,cairo,compose as K
E={}
def big(c,s,x,y,sz,col,t,t0,t1=1e9,*a,**k):
    if t0<=t<=t1: E.setdefault(('big',s,round(t0,2)),(t0,sz))
def tag(c,p,lx,ly,s,t,t0,t1=1e9,*a,**k):
    if p is not None and t0<=t<=t1: E.setdefault(('tag',s,round(t0,2)),(t0,40))
K.big=big; K.tag=tag; sf=cairo.ImageSurface(cairo.FORMAT_RGB24,64,36); c=cairo.Context(sf)
for i in range(0,K.NF,2):
    t=i/K.FPS; s=K.shot(t); K.overlay(c,s['name'],t,round((t-s['start'])*K.FPS),t-s['start'])
L=sorted((round(max(v[0],K.shot(0)['start']),3),k[0],k[1],v[1]) for k,v in E.items()); json.dump(L,open('events.json','w')); print(len(L)); print(' '.join(f'{a:.1f}:{c}' for a,b,c,d in L)[:3500])
