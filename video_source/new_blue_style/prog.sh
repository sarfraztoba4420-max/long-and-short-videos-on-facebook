cd /tmp/claude-0/s/403302907423/scratchpad/wk4; python3 - <<'P'
import json,glob,time
Q=json.load(open('shots.json')); o=[]
for v in 'sock stand cut vein skip fat sugar'.split():
    n=sum(len(range(0,int(q['dur']*24+.5),q['step'])) for k,q in Q.items() if k[:-2]==v); h=sum(len(glob.glob(f'f/{k}/[0-9]*.png')) for k in Q if k[:-2]==v); o.append(f'{v} {h}/{n}')
print(time.strftime('%H:%M'),' '.join(o))
P
