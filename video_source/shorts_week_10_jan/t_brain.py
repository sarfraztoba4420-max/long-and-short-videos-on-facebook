exec(open('/tmp/claude-0/s/403302907423/scratchpad/wk3/base.py').read()); import re; K=10.0
src=open(BPD+'organs.py').read(); exec(src[src.index('def load('):src.index('def weld(')])
B=load('v2.0/models/3d-vh-m-allen-brain.glb',lambda n:('gyr' in n or 'cereb' in n or 'pons' in n or 'lobule' in n or 'cune' in n or 'pole' in n or 'operc' in n or 'medulla' in n))
MCA=re.compile('inferior_frontal|precentral|postcentral|supramarginal|angular|superior_temporal|middle_temporal|insul|operc|middle_frontal|lateral_orbital|transverse_temporal'); ACA=re.compile('superior_frontal|paracentral|cingul|rectus|medial_orbital|precuneus|superior_parietal')
cols={0:(.75,.6,.5),1:(.9,.2,.15),2:(.2,.4,.9)}; ms={k:mat(f'm{k}',c,.5,.2) for k,c in cols.items()}
print(sorted(n for n in B if n.endswith('_R')))
for n,(v,f) in B.items(): k=1 if MCA.search(n) else 2 if ACA.search(n) else 0; mesh(n,v*K,f,ms[k])
light((9,-4,14),900,5,(1,.95,.9),(0,0,8.3)); light((6,8,6),300,5,(.8,.9,1),(0,0,8.3)); BG.inputs['Color'].default_value=(.02,.03,.05,1)
sc.render.resolution_x,sc.render.resolution_y=900,760; cam.sensor_fit='HORIZONTAL'; aim((6.2,0.1,8.4),(0,.1,8.3),50); cam.type='ORTHO'; cam.ortho_scale=2.1
sc.render.filepath=HERE+'out/br.png'; bpy.ops.render.render(write_still=True)
