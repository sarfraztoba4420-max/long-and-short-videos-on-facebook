import glob,os,sys
from PIL import Image,ImageDraw
B='/tmp/claude-0/s/403302907423/scratchpad/bp/'+sys.argv[1]+'/'; S=[s for s in sys.argv[3:] if os.path.isdir(B+s)]; g=Image.new('RGB',(400*6,225*((len(S)+1)//2)))
for i,s in enumerate(S):
    P=sorted(glob.glob(B+s+'/*.png')); P=[P[round(k*(len(P)-1)/2)] for k in range(3)] if len(P)>3 else P
    for j,p in enumerate(P): im=Image.open(p).convert('RGB').resize((400,225)); ImageDraw.Draw(im).text((6,4),f'{s} {os.path.basename(p)[:4]}',fill=(255,255,0)); g.paste(im,((i%2*3+j)*400,(i//2)*225))
g.save(sys.argv[2])
