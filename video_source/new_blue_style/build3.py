# page 3 of the posting pack: week of 17 January.  python3 build3.py  -> site3/ (videos cut in parts of 33.5 MB in site3/v)
import json,html,os,re,cv2,subprocess,shutil
S='/tmp/claude-0/s/403302907423/scratchpad/'; Y='/home/user/YouTube_Pilot/'; O=S+'wk4/site3/'; e=html.escape
shutil.rmtree(O,ignore_errors=True); [os.makedirs(O+d) for d in('t','img','sub','v')]
P=json.load(open(S+'wk4/posts.json')); D=Y+'Shorts_3D/Week_17_Jan/'
VID={p['key']:[('Download video',D+p['file']+'.mp4')] for p in P[:5]}
VID['fat']=[('Download wide, for YouTube',Y+'LongForm/7_Where_Belly_Fat_Goes_1080p.mp4'),('Download tall, for TikTok and Instagram',Y+'TikTok_Long/7_Where_Belly_Fat_Goes_TikTok.mp4')]
VID['sugar']=[('Download wide, for YouTube',Y+'LongForm/8_High_Blood_Sugar_1080p.mp4'),('Download tall, for TikTok and Instagram',Y+'TikTok_Long/8_High_Blood_Sugar_TikTok.mp4')]
TAG={(k[0].lower()+re.search(r"\d+",k)[0]):v for k,v in json.load(open(S+"wk4/tags.json")).items()}; PIN=json.load(open(S+'wk4/pins.json')); N=33500000; tot=0
def dur(f): d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])); return '%d:%02d'%divmod(round(d),60)
def cut(f,k):
    global tot
    s=open(f,'rb'); r=[]; i=0
    while(d:=s.read(N)): n=f'v/{k}_{i}.mp4'; open(O+n,'wb').write(d); r.append(n); tot+=len(d); i+=1
    return r
cards=[];strip=[]
for i,p in enumerate(P):
    lg=p['key'] in('fat','sugar'); k=('l' if lg else 's')+str(7+i-5 if lg else 16+i); num=7+i-5 if lg else 16+i
    cov=Y+(f'LongForm/{num}_Thumbnail.png' if lg else f'Shorts_3D/Week_17_Jan/{p["file"]}_Cover.png'); im=cv2.imread(cov)
    big=f'img/{"long%d_thumbnail"%num if lg else "%d_%s_cover"%(num,p["file"][2:])}.jpg'; cv2.imwrite(O+big,im,[1,93]); cv2.imwrite(O+f't/{k}.jpg',cv2.resize(im,(640,360) if lg else (270,480),interpolation=cv2.INTER_AREA),[1,84])
    b=''
    for j,(lab,f) in enumerate(VID[p['key']]):
        w=['wide','tall'][j] if lg else ''; pr=cut(f,k+w[:1]); sz=os.path.getsize(f); fn=(f'Long {num} {p["n"]} {w}' if lg else f'{num} {p["n"]}')+'.mp4'
        b+=f'<button class="btn" data-v="{" ".join(pr)}" data-n="{sz}" data-f="{e(fn)}"><span>{lab}</span> <small>{round(sz/1e6)} MB</small></button>'
    b+=f'<button class="btn alt" data-save="{big}">Save {"thumbnail" if lg else "cover image"}</button>'
    if lg: sb=f'sub/long{num}_subtitles.txt'; shutil.copy(Y+f'LongForm/{num}_Subtitles.srt',O+sb); b+=f'<button class="btn alt" data-save="{sb}">Save subtitles</button>'
    box=lambda l,t,q:f'<div class="f"><div class="fh"><b>{l}</b><button class="cp" data-c="{k}-{q}">Copy</button></div><pre id="{k}-{q}" tabindex="0">{e(t)}</pre></div>'
    tabs=''.join(f'<button role="tab" id="{k}-t-{q}" aria-controls="{k}-p-{q}" data-p="{q}" aria-selected="{"true" if q=="yt" else "false"}">{n}</button>' for q,n in(('yt','YouTube'),('ig','Instagram, Facebook'),('tt','TikTok')))
    pn=f'<div role="tabpanel" id="{k}-p-yt" data-k="yt">{box("Title",p["title"],"ti")}{box("Tags",TAG[k],"tags")}{box("Description",p["yt"],"yt")}{box("Pinned comment",PIN[p["key"]],"pin")}</div><div role="tabpanel" id="{k}-p-ig" data-k="ig" hidden>{box("Caption",p["ig"],"ig")}</div><div role="tabpanel" id="{k}-p-tt" data-k="tt" hidden>{box("Caption",p["tt"],"tt")}</div>'
    cards.append((lg,f'<article id="{k}" class="{"lg" if lg else "sh"}"><img src="t/{k}.jpg" alt="Cover of {e(p["n"])}" loading="lazy"><div class="h"><h3>{num}. {e(p["n"])}</h3><p>{dur(VID[p["key"]][0][1])} long</p><div class="bs">{b}</div><label class="done"><input type="checkbox" id="d-{k}"> Posted</label></div><div class="c"><div class="tabs" role="tablist">{tabs}</div>{pn}</div></article>'))
    if not lg: strip.append(f'<a href="#{k}"><img src="t/{k}.jpg" alt="{e(p["n"])}"></a>')
s=open(S+'pack/site/index.html').read()
def rep(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
s=re.sub(r'<article id=.*?</article>','',s,flags=re.S); s=re.sub(r'<div class="strip">.*?</div></header>',lambda m:'<div class="strip">'+''.join(strip)+'</div></header>',s,flags=re.S)
rep('<h2 id="shorts">Shorts</h2>','<h2 id="shorts">Shorts</h2>'+''.join(c for g,c in cards if not g)); rep('<h2 id="long">Long videos</h2>','<h2 id="long">Long videos</h2>'+''.join(c for g,c in cards if g))
rep('<title>Video posting pack</title>','<title>Posting pack, page 3</title>')
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A download page for 7 new 3D health videos: 5 Shorts and 2 long videos about sock marks, dizziness, paper cuts, varicose veins, skipped heartbeats, belly fat and blood sugar. Each has a download button, a title, captions with copy buttons, and a box to tick once posted. Red and white, one card per video. Page 3 of a video posting pack, also called a content library.">',s)
rep('<h1>21 videos, ready to post</h1><p>15 Shorts and 6 long videos. Download one, copy its text, post it, then tick it off.</p>','<h1>7 new videos, ready to post</h1><p>5 Shorts and 2 long videos in the new blue 3D style. Download one, copy its text, post it, then tick it off.</p>')
rep('0 of 21<i>','0 of 7<i>'); rep("K='posted-v1'","K='posted-week4-v1'")
rep('<a href="#shorts">Shorts</a>','<a href="https://claude.ai/artifact/SAEDFSLJbR9rz6ZN2iGuZC" target="_blank" rel="noopener">Page 1</a><a href="#shorts">Shorts</a>')
i=s.index('<li><b>Tall long videos'); s=s[:i]+s[s.index('</li>',i)+6:]
i=s.index('<li><b>File names</b>'); s=s[:i]+'<li><b>File names</b> match the numbers here, such as "16 Sock marks.mp4".</li>'+s[s.index('</li>',i)+5:]
i=s.index('<li><b>Keep the order</b>'); s=s[:i]+'<li><b>Keep the order</b> for the two long videos. Belly fat ends by promising the blood sugar video, so post it first.</li>'+s[s.index('</li>',i)+5:]
open(O+'index.html','w').write(s); print('cards',s.count('<article id'),'buttons',s.count('data-v='),'video MB',round(tot/1e6),'files',len(os.listdir(O+'v')))
