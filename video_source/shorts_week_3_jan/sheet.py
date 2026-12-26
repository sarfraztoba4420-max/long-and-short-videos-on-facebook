import sys,glob
from PIL import Image
f=sys.argv[2:]; n=len(f); c=min(int(8),n); w,h=360,640; g=Image.new('RGB',(w*c,h*((n+c-1)//c)))
for i,p in enumerate(f): g.paste(Image.open(p).convert('RGB').resize((w,h)),(w*(i%c),h*(i//c)))
g.save(sys.argv[1])
