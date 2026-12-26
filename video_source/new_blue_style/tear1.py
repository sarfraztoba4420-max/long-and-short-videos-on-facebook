# tear1.py <shot> : prints the a:b:2 ranges of in-between frames that would look torn and need a real render
import sys,json,os,subprocess
n=sys.argv[1]; q=json.load(open('shots.json'))[n]
if q['step']!=2: sys.exit()
v=[s['video'] for s in json.load(open('timeline.json'))['shots'] if s['name']==n][0]
import tearlib; al=tearlib.score(n); lim=.62 if q['py'] in('n_vessel.py','w_body.py','s_route.py','x_crowd.py','s_cut.py') else .30
bad=[k for k,x in al if x>lim]; json.dump(dict(all=al,bad=bad),open(f'tear/{n}.json','w'))
if q['py'] not in('n_vessel.py',): bad=sorted(set(bad)|{k for k in range(min(bad),max(bad)+1,2) if k-2 in bad and k+2 in bad}) if bad else bad
r=[]
for k in bad:
    if r and k-r[-1][1]<=4: r[-1][1]=k
    else: r.append([k,k])
print(' '.join(f'{a}:{b+1}:2' for a,b in r))
