# capt.py : put a remade video's title, texts, length and download link into All_Captions.md.  python3 capt.py <n> <asset> <len> <json-dict-file> <key>
import sys,re,json
P='/home/user/YouTube_Pilot/All_Captions.md'; n,asset,ln,jf,key=sys.argv[1:6]
s=open(P).read(); m=re.search(rf'^# Short {n}: (.*?) \([^)]*\)\n(.*?)(?=^# |\Z)',s,re.S|re.M); b=m.group(2)
b=re.sub(r'(Download video: \S*/)[0-9a-f]{24}',r'\g<1>'+asset,b,1)
if jf!='-':
    J=json.load(open(jf)); d=J[int(key)] if isinstance(J,list) else J[key]
    for head,k in (('YouTube title','title'),('YouTube description','yt'),('Instagram and Facebook caption','ig'),('TikTok caption','tt')):
        b,c=re.subn(rf'(## {head}\n\n```\n).*?(\n```)',lambda q:q.group(1)+d[k]+q.group(2),b,1,re.S); assert c==1,head
s=s[:m.start()]+f'# Short {n}: {m.group(1)} ({ln})\n'+b+s[m.end():]; open(P,'w').write(s); print('ok',n)
