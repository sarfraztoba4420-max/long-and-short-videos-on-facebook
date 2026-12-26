const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),cr=require('crypto');(async()=>{
const D=process.argv[2],I=process.argv[3].split(',').map(Number);const t=fs.readFileSync(D+'/index.html','utf8'),P=JSON.parse(fs.readFileSync('parts.json')),sz={};
// map blob urls back to local parts in button order
const map={};const items=JSON.parse(fs.readFileSync('items.json'));const byKey={};for(const[o,s]of P){const n=o.slice(6),k=n.replace(/_\d+\.mp4$/,'');(byKey[k]??=[]).push(o)}
const btn=[...t.matchAll(/data-v="([^"]+)" data-n="(\d+)" data-f="([^"]+)"/g)];const keys=items.flatMap(x=>D=='site'?[x.id[0]=='l'?x.id+'w':x.id]:x.id[0]=='l'?[x.id+'t']:[]);btn.forEach((m,i)=>m[1].split(' ').forEach((u,j)=>map['/'+u.replace(/^\//,'')]=byKey[keys[i]][j]));
let fail=1;const s=http.createServer((q,r)=>{if(q.url.includes('s13_1')&&fail-->0){r.statusCode=500;return r.end()}const f=map[q.url]||D+(q.url==='/'?'/index.html':q.url);try{r.end(fs.readFileSync(f))}catch{r.statusCode=404;r.end()}}).listen(D=='site'?8124:8125);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{window.S=[];let d=1;window.claude={use:async n=>n==='downloads'?{save:async({filename,data})=>{if(d-->0)throw{code:'declined'};const h=await crypto.subtle.digest('SHA-256',await data.arrayBuffer());S.push([filename,data.size,[...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,'0')).join('')])}}:null}});
await p.goto('http://localhost:'+(D=='site'?8124:8125)+'/');const F=p.locator('[data-v]');console.log('buttons',await F.count());
const src=i=>cr.createHash('sha256').update(Buffer.concat(byKey[keys[i]].map(o=>fs.readFileSync(o)))).digest('hex');
for(const i of I){const x=F.nth(i);await x.click();await p.waitForFunction(e=>!e.disabled,await x.elementHandle(),{timeout:60000});if(i==I[0]){console.log('declined ->',await x.innerText());await x.click();await p.waitForTimeout(500)}const r=await p.evaluate(()=>S.at(-1));console.log(r[0],r[1],r[2]===src(i)?'MATCH':'DIFF',await x.innerText())}
await p.evaluate(()=>{scrollTo(0,document.querySelector('#l3').offsetTop-60)});await p.waitForTimeout(300);await p.screenshot({path:D+'.png'});console.log(await p.evaluate(()=>document.documentElement.scrollWidth));
await b.close();s.close()})()
