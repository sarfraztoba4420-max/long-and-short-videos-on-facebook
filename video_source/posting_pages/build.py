import json,html,subprocess,os,cv2,sys
S='/tmp/claude-0/s/403302907423/scratchpad/'; Y='/home/user/YouTube_Pilot/'; O=S+'pack/site/'
B='https://buffer-media-uploads.s3.amazonaws.com/6b2a3f778fd5b4f04b540958/'
calls=json.load(open(S+'pack/calls.json'))
C={'6b2a3fd201be4a856cae65a1':'yt','6b2a43c501be4a856cae8ee5':'ig','6b2a427101be4a856cae823a':'tt'}
post={}
for o in calls:
    if o['ts'].startswith('2026-12-22T09:18') or not o.get('text'): continue
    a=o['assets']; a=json.loads(a) if isinstance(a,str) else a
    aid=a[0]['video']['id']; m=o.get('metadata') or {}; m=json.loads(m) if isinstance(m,str) else m
    k=C.get(o.get('channelId'),'yt'); p=post.setdefault(aid,{}); p[k]=o['text']
    if k=='yt': p['title']=m['youtube']['title']
def rep(s,a,b):
    assert s.count(a)==1,(a,s[:60]); return s.replace(a,b)
h=post['6b2a44ded1e5d300ba7e2385']
h['yt']=rep(h['yt'],"⚠️ Holiday warning: the American Heart Association reports that more cardiac deaths occur in the U.S. on December 25 than on any other day of the year. Don't ignore symptoms because it's a holiday.\n\n","")
h['yt']=rep(h['yt'],"someone you love this holiday season.","someone you love.")
h['tt']=rep(h['tt'],"warning signs this holiday:","warning signs:")
g=post['6b2a8ce1a2a05f3451a042f5']
g['yt']=rep(rep(g['yt'],"who's quitting this New Year,","who's quitting,")," #newyear","")
g['ig']=rep(rep(g['ig'],"who's quitting this New Year,","who's quitting,")," #newyearsresolution"," #quitsmokingtips")
g['tt']=rep(rep(g['tt'],"who's quitting this New Year,","who's quitting,")," #newyear","")
for f in('wk2/posts.json','wk3/posts.json'):
    for p in json.load(open(S+f)): post[p['key']]=p
import re
def md(n):
    t=open(Y+'LongForm/'+n).read(); f=re.findall(r'```\n(.*?)\n```',t,re.S); return re.search(r'\*\*Title:\*\* (.*)',t).group(1),f[0],f[1]
tk=re.findall(r'```\n(.*?)\n```',open(Y+'TikTok_Long/TikTok_Captions.md').read(),re.S)
tk[2]=rep(tk[2],"Tomorrow we go inside a blocked heart artery and watch doctors open it. Follow now so you don't miss it.","Soon we go inside a blocked heart artery and watch doctors open it. Follow now so you don't miss it.")
W='Week1/';T='Shorts_3D/'
shorts=[('6b2a44ded1e5d300ba7e2385',0,W+'1_Heart_Attack',9),('6b2a4c60fee2bae9934ac5cd',0,W+'2_Blood_Pressure',3),('6b2a4c614279cbbcb37b0e5c',0,W+'3_Prediabetes',8),('6b2a4c614279cbbcb37b0e5e',0,W+'4_Cholesterol_2026',4),('6b2a4c622881e65749577106',0,W+'5_Stroke_BE_FAST',12),
('6b2a8ce1a2a05f3451a042f5',0,T+'1_Last_Cigarette',0),('6b2b2dee39293001c1633b62','sleep',T+'2_Four_Hours_Of_Sleep',0),('6b2ae734234d431c30c7023c','energy',T+'3_Energy_Drink_60_Minutes',0),('6b2b3c61a5ba76874b6a8010','sit',T+'4_Sitting_8_Hours',0),('6b2b2f02a5ba76874b6a71d9','soda',T+'5_One_Can_Of_Soda',0),
('6b2c0d364a809622045a28a1','stent',T+'1_Heart_Stent',0),('6b2c0df1921620a60c2f3b02','clot',T+'2_Stroke_Clot_Removal',0),('6b2c18c420003d1894208773','hole',T+'3_Hole_In_The_Heart',0),('6b2c2ac8a058d7495b459690','valve',T+'4_New_Heart_Valve',0),('6b2c33ebe38776fb6ffcbc24','pace',T+'5_Tiny_Pacemaker',0)]
names=['Heart attack','Blood pressure 180/120','Prediabetes','Cholesterol test','Stroke: BE FAST','Your last cigarette','4 hours of sleep','Energy drink, 60 minutes','Sitting 8 hours','One can of soda','Blocked artery and stent','Clot pulled from the brain','Hole in the heart','New heart valve','Tiny pacemaker']
def dur(f):
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])); return '%d:%02d'%divmod(round(d),60)
def mb(f): return '%d MB'%round(os.path.getsize(f)/1e6)
items=[]
for i,((aid,key,f,sec),n) in enumerate(zip(shorts,names),1):
    p=post[key or aid]; mp=Y+f+'.mp4'; cov=Y+f+'_Cover.png'; full=None
    if os.path.exists(cov):
        im=cv2.imread(cov); full=f'img/{i:02d}_{os.path.basename(f)}_cover.jpg'; cv2.imwrite(O+full,im,[1,93])
    else:
        c=cv2.VideoCapture(mp); c.set(0,sec*1000); im=c.read()[1]
    cv2.imwrite(O+f't/s{i}.jpg',cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA),[1,84])
    items.append(dict(id=f's{i}',n=i,name=n,dur=dur(mp),dl=[('Download video',B+aid,mb(mp))],img=full,sub=None,title=p['title'],yt=p['yt'],ig=p['ig'],tt=p['tt'],pin=None))
wide=['6b2a72fd13dd7b0da5c36f6a','6b2acf74cc9f4502b48490bc','6b2b6cd639293001c1637ccd','6b2bb1fb8064c05da290f4de','6b2c5c763e3161d50b33dbbb','6b2c7fa7e38776fb6ffd1fab']
tall=['6b2bbf058ba4d97570312995','6b2bbf050c3ad4ba41876dc8','6b2bbfce771c994adc32af72','6b2bbf06d3540aa17ca15876','6b2c5c803e3161d50b33dbc4','6b2c870da8521f015f9ab3fe']
wf=['1_Heart_Attack_FINAL_1080p','2_High_Blood_Pressure_3D_upload','3_24_Hours_Inside_Your_Body_upload','4_Walk_30_Minutes_A_Day_upload','5_30_Days_Without_Alcohol_upload','6_Your_Arteries_At_Every_Age_upload']
tf=['1_Heart_Attack_TikTok_upload','2_Blood_Pressure_TikTok_upload','3_24_Hours_TikTok_upload','4_Walk_30_Minutes_TikTok','5_30_Days_No_Alcohol_TikTok','6_Your_Arteries_TikTok']
ln=['Heart attack, minute by minute','6 blood pressure mistakes','24 hours inside your body','Walk 30 minutes a day','30 days without alcohol','Your arteries at every age']
lp=json.load(open(S+'lng/lposts.json')); m3=md('3_24_Hours_Inside_Your_Body.md'); m4=md('4_Walk_30_Minutes_A_Day.md')
L=[(post[wide[0]]['title'],post[wide[0]]['yt'],None,tk[0]),
(post[wide[1]]['title'],post[wide[1]]['yt'],"How many of the 6 mistakes were you making? Comment 0 to 6. And if your number is still high after fixing them, write down a week of readings and show your doctor.",tk[1]),
(*m3,tk[2]),(*m4,tk[3])]+[(p['title'],p['desc'],p['pin'],p['tik']) for p in lp]
for i,(t,d,pin,ti) in enumerate(L,1):
    a,b=Y+'LongForm/'+wf[i-1]+'.mp4',Y+'TikTok_Long/'+tf[i-1]+'.mp4'
    im=cv2.imread(Y+'LongForm/'+('1_Thumbnail_v2' if i==1 else f'{i}_Thumbnail')+'.png')
    full=f'img/long{i}_thumbnail.jpg'; cv2.imwrite(O+full,cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA) if im.shape[1]!=1280 else im,[1,94])
    cv2.imwrite(O+f't/l{i}.jpg',cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA),[1,84])
    sub=None
    if i>2:
        sub=f'sub/long{i}_subtitles.txt'; open(O+sub,'w').write(open(Y+f'LongForm/{i}_Subtitles.srt').read())
    items.append(dict(id=f'l{i}',n=i,name=ln[i-1],dur=dur(a),dl=[('Download wide, for YouTube',B+wide[i-1],mb(a)),('Download tall, for TikTok and Instagram',B+tall[i-1],mb(b))],img=full,sub=sub,title=t,yt=d,ig=rep(ti,'#learnontiktok','#medicalanimation'),tt=ti,pin=pin))
e=html.escape
def card(x):
    k=x['id']; lg=k[0]=='l'
    dl=''.join(f'<a class="btn" href="{u}" target="_blank" rel="noopener">{e(t)} <small>{s}</small></a>' for t,u,s in x['dl'])
    ex=f'<button class="btn alt" data-save="{x["img"]}">Save {"thumbnail" if lg else "cover image"}</button>' if x['img'] else ''
    if x['sub']: ex+=f'<button class="btn alt" data-save="{x["sub"]}">Save subtitles</button>'
    def box(l,t,i): return f'<div class="f"><div class="fh"><b>{l}</b><button class="cp" data-c="{k}-{i}">Copy</button></div><pre id="{k}-{i}" tabindex="0">{e(t)}</pre></div>'
    tabs=''.join(f'<button role="tab" id="{k}-t-{p}" aria-controls="{k}-p-{p}" data-p="{p}" aria-selected="{"true" if p=="yt" else "false"}">{n}</button>' for p,n in(('yt','YouTube'),('ig','Instagram, Facebook'),('tt','TikTok')))
    pn=f'<div role="tabpanel" id="{k}-p-yt" data-k="yt">{box("Title",x["title"],"ti")}{box("Description",x["yt"],"yt")}{box("Pinned comment",x["pin"],"pin") if x["pin"] else ""}</div><div role="tabpanel" id="{k}-p-ig" data-k="ig" hidden>{box("Caption",x["ig"],"ig")}</div><div role="tabpanel" id="{k}-p-tt" data-k="tt" hidden>{box("Caption",x["tt"],"tt")}</div>'
    return f'''<article id="{k}" class="{'lg' if lg else 'sh'}"><img src="t/{k}.jpg" alt="Cover of {e(x['name'])}" loading="lazy"><div class="h"><h3>{x['n']}. {e(x['name'])}</h3><p>{x['dur']} long</p><div class="bs">{dl}{ex}</div><label class="done"><input type="checkbox" id="d-{k}"> Posted</label></div><div class="c"><div class="tabs" role="tablist">{tabs}</div>{pn}</div></article>'''
sh=[x for x in items if x['id'][0]=='s']; lo=[x for x in items if x['id'][0]=='l']
t=open(S+'pack/tpl.html').read()
t=t.replace('@@STRIP@@',''.join(f'<a href="#{x["id"]}"><img src="t/{x["id"]}.jpg" alt="{e(x["name"])}"></a>' for x in sh)).replace('@@S@@',''.join(map(card,sh))).replace('@@L@@',''.join(map(card,lo)))
open(O+'index.html','w').write(t); json.dump(items,open(S+'pack/items.json','w'),ensure_ascii=False)
# plain text backup next to the videos
with open(Y+'All_Captions.md','w') as f:
    f.write('# All 21 videos: titles, descriptions, captions\n')
    for x in items:
        f.write(f"\n\n# {'Long video' if x['id'][0]=='l' else 'Short'} {x['n']}: {x['name']} ({x['dur']})\n")
        for a,u,s in x['dl']: f.write(f'\n{a}: {u}\n')
        for l,v in(('YouTube title',x['title']),('YouTube description',x['yt']),('Pinned comment',x['pin']),('Instagram and Facebook caption',x['ig']),('TikTok caption',x['tt'])):
            if v: f.write(f'\n## {l}\n\n```\n{v}\n```\n')
print(len(items),[ (x['id'],x['dur'],len(x['yt']),len(x['ig']),len(x['tt']),len(x['title'])) for x in items])
