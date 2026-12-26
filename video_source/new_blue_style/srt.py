import json
T=json.load(open('timeline.json')); f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for v,n in(('fat',7),('sugar',8)):
    I=json.load(open(v+'/info.json')); st=T['starts'][v]; W=[(w.replace('*',''),st[i]+a,st[i]+b) for i,l in enumerate(I) for w,a,b in l['words']]
    C=[];c=[]
    for w in W:
        c.append(w); L=len(' '.join(x[0] for x in c))
        if w[0][-1] in '.?!' or L>62 or (w[0][-1]==',' and L>34): C.append(c);c=[]
    if c: C.append(c)
    o=[]
    for i,c in enumerate(C):
        e=c[-1][2]+.35; 
        if i+1<len(C): e=min(e,C[i+1][0][1]-.02)
        s=' '.join(x[0] for x in c)
        if len(s)>42: m=min((k for k,ch in enumerate(s) if ch==' '),key=lambda k:abs(k-len(s)/2)); s=s[:m]+'\n'+s[m+1:]
        o.append(f'{i+1}\n{f(c[0][1])} --> {f(e)}\n{s}\n')
    open(f'/home/user/YouTube_Pilot/LongForm/{n}_Subtitles.srt','w').write('\n'.join(o)); print(v,len(o),o[0],o[-1])
P=json.load(open('posts.json')); G=json.load(open('tags.json')); PIN=json.load(open('pins.json')); g={k.split(':')[0]:x for k,x in G.items()}
def card(p,h): return f"# {h}: {p['n']} ({p['dn'] if isinstance(p['dn'],str) else p['day']})\n\n## YouTube title\n\n{p['title']}\n\n## YouTube tags\n\n{g[h]}\n\n## YouTube description\n\n{p['yt']}\n\n## Pinned comment\n\n{PIN[p['key']]}\n\n## Instagram and Facebook caption\n\n{p['ig']}\n\n## TikTok caption\n\n{p['tt']}\n"
Y='/home/user/YouTube_Pilot/'
print([ (p['day'],p['dn']) for p in P])
open(Y+'Shorts_3D/Week_of_17_Jan_Captions.md','w').write('\n---\n\n'.join(card(p,f'Short {16+i}') for i,p in enumerate(P[:5])))
for p,n in zip(P[5:],(7,8)): open(Y+f'LongForm/{p["n"] and p["file"]}.md','w').write(card(p,f'Long {n}'))
