import json,re,html,sys
Y='/home/user/YouTube_Pilot/'; ORG='https://buffer-media-uploads.s3.amazonaws.com/6b2a3f778fd5b4f04b540958/'
M={int(k):v for k,v in json.load(open('m.json')).items()}
OWN={'cig','sod','lpa','sit','pac','key','clo','stk'}; IDS=json.load(open('ids.json'))
STAGE=[['stn','hol','nrg','cig','sod'],['lpa','sit'],['pac','key'],['clo','stk'],['val','slp']]
md=open(Y+'All_Captions.md').read(); tg=open(Y+'YouTube_Tags.md').read()
def build(stage):
    ready=sum(STAGE[:stage],[]); s=open('../live1.html').read()
    def card(n,a):
        m=M[n]; k=m['k']; b=re.search(rf'^# Short {n}: (.*?) \((\d:\d\d)\)\n(.*?)(?=^# |\Z)',md,re.S|re.M); body=b[3]
        new=re.search(r'Download video: (\S+)',body)[1]
        def sub(p,r,a): 
            a,c=re.subn(p,lambda _:r,a,count=1,flags=re.S); assert c==1,(n,p); return a
        oldurl=re.search(r'<a class="play" href="([^"]+)"',a)[1]; assert oldurl!=new
        a=sub(r'<p>\d:\d\d long</p>',f'<p>{b[2]} long</p>',a)
        a=sub(r'data-v="[^"]*" data-n="\d+"',f'data-v="{" ".join("v/"+o[2:] if k in OWN else "/_blob/"+IDS[o[2:]] for o,_ in m["parts"])}" data-n="{m["size"]}"',a)
        a=sub(r'<small>\d+ MB</small>',f'<small>{round(m["size"]/1e6)} MB</small>',a)
        links=f'<a class="play" href="{new}" target="_blank" rel="noopener">Watch in browser</a><a class="play" href="{oldurl}" target="_blank" rel="noopener">Watch the older animation</a>'
        if 'data-save' not in a: links+=f'<button class="btn alt" data-save="{m["cover"]}">Save cover image</button>'
        a=sub(r'<a class="play" href="[^"]+" target="_blank" rel="noopener">Watch in browser</a>',links,a)
        T=dict(re.findall(r'^## (.*?)\n+```\n(.*?)\n```',body,re.S|re.M))
        T={'ti':T['YouTube title'],'yt':T['YouTube description'],'ig':T['Instagram and Facebook caption'],'tt':T['TikTok caption'],'tags':re.search(rf'^## Short {n}: .*?```\n(.*?)\n```',tg,re.S|re.M)[1]}
        for x,t in T.items(): a=sub(rf'(?<=<pre id="s{n}-{x}" tabindex="0">).*?(?=</pre>)',html.escape(t.strip()),a)
        return a
    for n in M:
        if M[n]['k'] in ready:
            s,c=re.subn(rf'<article id="s{n}".*?</article>',lambda m:card(n,m[0]),s,flags=re.S); assert c==1
    a='<li><b>Copy takes the full text,</b>'; assert s.count(a)==1
    s=s.replace(a,'<li><b>Shorts 3 to 15 are the new bright 3D versions.</b> The older animation of each one is still there to watch, for a second post in the daytime.</li>\n'+a)
    return s
if __name__=='__main__':
    st=int(sys.argv[1]); s=build(st); open('index.html','w').write(s); print(st,len(s.encode()),sorted(set(re.findall(r'v/\w+\.mp4',s))))
