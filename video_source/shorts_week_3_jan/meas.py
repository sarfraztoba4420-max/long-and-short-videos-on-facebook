import bpy,sys; sys.path.insert(0,'/tmp/claude-0/s/403302907423/scratchpad/wk2'); from bpgeo import *; import time
t=time.time(); V,F=outer(); print('outer skin',len(F),V.min(0).round(1),V.max(0).round(1),round(time.time()-t,1))
P={k:part(v)[0] for k,v in dict(tib='FMA24478',fib='FMA24481',sol='FMA22559',gm='FMA45958',gl='FMA45961',tp='FMA65019',fem='FMA24475',ach='FMA264844',pop='FMA22592').items()}
for z in(6,8,10,14,18,22,26,30,34,37,40,44,48,54):
    r=[]
    for k,v in list(P.items())+[('skin',V[(V[:,0]>1)&(V[:,0]<17)])]:
        s=v[np.abs(v[:,2]-z)<.6]
        if len(s)>3: r.append(f"{k} x{s[:,0].min():.1f}..{s[:,0].max():.1f} y{s[:,1].min():.1f}..{s[:,1].max():.1f}")
    print(z,' | '.join(r))
for n in('FMA7131','FMA7148','FMA7206','FMA7207','FMA7208','FMA7197','FMA7198nsn','FMA14332'):
    v,f=part(n); print(n,'n',len(v)); 
    if n in('FMA7148','FMA7206'):
        for x in np.linspace(v[:,0].min()+.5,v[:,0].max()-.5,8): s=v[np.abs(v[:,0]-x)<.5]; print('   x%.1f y %.1f..%.1f z %.1f..%.1f'%(x,s[:,1].min(),s[:,1].max(),s[:,2].min(),s[:,2].max()))
