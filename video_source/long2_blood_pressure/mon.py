# python3 -I mon.py out.png cols w img img ...
import sys
from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=sys.argv[4:]; h=w*9//16; g=Image.new('RGB',(c*w,h*((len(L)+c-1)//c)))
for i,p in enumerate(L):
    try: g.paste(Image.open(p).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
    except FileNotFoundError: print('missing',p)
g.save(o)
