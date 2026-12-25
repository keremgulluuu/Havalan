// node yakala.mjs <çıkış klasörü> <dpr> <jpg|png> <kare|a-b|a-b/adım> ...
import {spawn} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import http from 'node:http';import os from 'node:os';
const [,,out,dprS,tip,...L]=process.argv;const dpr=+dprS;const K=path.resolve(import.meta.dirname,'..');
const F=[];for(const x of L){const m=x.match(/^(\d+)(?:-(\d+)(?:\/(\d+))?)?$/);for(let i=+m[1];i<=+(m[2]||m[1]);i+=+(m[3]||1))F.push(i);}
const mt={'.js':'text/javascript','.html':'text/html;charset=utf-8','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.woff2':'font/woff2','.webp':'image/webp'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);const f=path.join(K,/^.(varlik|cikti)/.test(p)?p:'kod/film'+(p==='/'?'/index.html':p));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return;}r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream','cache-control':'max-age=600'});r.end(d);});});
await new Promise(r=>srv.listen(0,'127.0.0.1',r));const port=srv.address().port;
const exe=[os.homedir()+'/AppData/Local/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-win64/chrome-headless-shell.exe','C:/Program Files/Google/Chrome/Application/chrome.exe'].find(fs.existsSync);
const ud=fs.mkdtempSync(os.tmpdir()+'/hv-');const ch=spawn(exe,['--headless','--remote-debugging-port=0','--user-data-dir='+ud,'--hide-scrollbars','--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--force-color-profile=srgb','--disable-lcd-text','--font-render-hinting=none','--no-first-run',`--window-size=1920,1080`,'about:blank'],{stdio:['ignore','ignore','pipe']});
const wsu=await new Promise((r,j)=>{let b='';ch.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/\S+/);if(m)r(m[0]);});setTimeout(()=>j(Error('chrome açılmadı '+b)),20000);});
const hp=wsu.match(/ws:\/\/([^/]+)/)[1];const tb=(await(await fetch(`http://${hp}/json`)).json()).find(t=>t.type==='page');
const ws=new WebSocket(tb.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const P=new Map();let hata=0;
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){const p=P.get(m.id);P.delete(m.id);m.error?p[1](Error(m.error.message)):p[0](m.result);}else if(m.method==='Runtime.exceptionThrown'){hata++;if(hata<8)console.log('HATA',m.params.exceptionDetails.exception?.description?.slice(0,400));}else if(m.method==='Runtime.consoleAPICalled')console.log('>',...m.params.args.map(a=>a.value??a.description));};
const cd=(m,p={})=>new Promise((r,j)=>{P.set(++id,[r,j]);ws.send(JSON.stringify({id,method:m,params:p}));});
await cd('Runtime.enable');await cd('Page.enable');await cd('Emulation.setDeviceMetricsOverride',{width:1920,height:1080,deviceScaleFactor:dpr,mobile:false});
const ld=new Promise(r=>{const o=ws.onmessage;ws.onmessage=e=>{o(e);if(e.data.includes('Page.loadEventFired'))r();};});
await cd('Page.navigate',{url:`http://127.0.0.1:${port}/?dpr=${dpr}`});await ld;fs.mkdirSync(out,{recursive:true});const t0=Date.now();
for(const f of F){const o=path.join(out,String(f).padStart(5,'0')+'.'+tip);
 const r=await cd('Runtime.evaluate',{expression:`seek(${f})`,awaitPromise:true});if(r.exceptionDetails){console.log('HATA kare',f,r.exceptionDetails.exception?.description?.slice(0,600));hata++;if(hata>5)break;}
 if(process.env.CIFT){await cd('Page.captureScreenshot',{format:'jpeg',quality:10});}const s=await cd('Page.captureScreenshot',{format:tip==='png'?'png':'jpeg',...(tip==='png'?{optimizeForSpeed:true}:{quality:process.env.KAL?+process.env.KAL:92})});fs.writeFileSync(o,Buffer.from(s.data,'base64'));}
console.log(F.length,'kare',((Date.now()-t0)/F.length).toFixed(0),'ms/kare');ws.close();ch.kill();srv.close();setTimeout(()=>{try{fs.rmSync(ud,{recursive:true,force:true});}catch{}process.exit(hata?1:0);},400);
