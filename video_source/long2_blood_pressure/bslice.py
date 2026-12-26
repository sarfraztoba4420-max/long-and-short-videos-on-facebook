import sys; sys.argv=['x','none','0:1:1']
src=open('/tmp/claude-0/s/403302907423/scratchpad/bp/organs.py').read().split("P_=float")[0]; exec(src)
from PIL import Image,ImageDraw,ImageFont
B=load('v2.0/models/3d-vh-m-allen-brain.glb'); Y=[-.019,-.012]; im=Image.new('RGB',(2000,1000),(20,20,30)); d=ImageDraw.Draw(im)
for k,y0 in enumerate(Y):
    S=62; ox,oy=500+1000*k,560; tf=lambda p:(ox+p[0]*100*S,oy-(p[2]-.83)*100*S)
    for n,(V,F) in B.items():
        if not(V[:,1].min()<y0<V[:,1].max()): continue
        V,F=weld(V,F); s=V[:,1]-y0; seg=[]
        for f in F:
            c=[]
            for i in range(len(f)):
                a,b=f[i-1],f[i]
                if (s[a]<0)!=(s[b]<0): c.append(V[a]+(V[b]-V[a])*(s[a]/(s[a]-s[b])))
            if len(c)==2: seg.append(c)
        col=(230,120,90) if 'putamen' in n else (200,220,90) if 'pallidus' in n else (120,200,255) if 'caud' in n else (200,120,255) if 'thal' in n else (90,255,160) if 'insul' in n else (255,90,200) if 'ventric' in n or 'callos' in n else (150,150,160)
        for a,b in seg: d.line([tf(a),tf(b)],fill=col,width=2)
        if seg:
            m=np.mean([x for s_ in seg for x in s_],0)
            if m[0]<.004: d.text(tf(m),n[:26].replace('_L',''),fill=(255,255,255))
    for g in range(-6,7): d.text((ox+g*S,985),str(g),fill=(255,255,0)); d.text((ox-490,oy-g*S),str(g),fill=(255,255,0))
im.save('bslice.png')
