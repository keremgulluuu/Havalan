// Kare tabanlı motor. f: referansla aynı numaralama (1..4481)
const W=1920,H=1080;
const SON=4481;
function bezf(x1,y1,x2,y2){const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
 return t=>{if(t<=0)return 0;if(t>=1)return 1;let lo=0,hi=1,u=t;for(let i=0;i<30;i++){const x=((ax*u+bx)*u+cx)*u;if(Math.abs(x-t)<1e-7)break;if(x<t)lo=u;else hi=u;const d=(3*ax*u+2*bx)*u+cx;let n=d>1e-6?u-(x-t)/d:(lo+hi)/2;u=(n<=lo||n>=hi)?(lo+hi)/2:n;}return((ay*u+by)*u+cy)*u;};}
const _bc=new Map();function bz(a){const k=a.join();let f=_bc.get(k);if(!f){f=bezf(...a);_bc.set(k,f);}return f;}
const E={gir:[.15,.8,.34,1],git:[.35,.05,.35,.85],cik:[.65,.05,.8,.2],yum:[.4,0,.2,1],sin:[.37,0,.63,1],lin:[.33,.33,.67,.67],dis:[.2,.6,.35,1],yay:[.3,1.45,.5,1],hiz:[.7,0,.84,.1],bas:[.5,0,.75,.4]};
const mix=(a,b,t)=>Array.isArray(a)?a.map((v,i)=>v+(b[i]-v)*t):a+(b-a)*t;
// anahtarlar: [kare,değer,eğri(bu kareye gelen bölüm)]
function kf(f,K){if(f<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++){const b=K[i];if(f<b[0]){const a=K[i-1],e=b[2]||E.yum;if(e==='tut')return a[1];return mix(a[1],b[1],bz(typeof e==='string'?E[e]:e)((f-a[0])/(b[0]-a[0])));}}return K[K.length-1][1];}
const pr=(f,a,b,e)=>kf(f,[[a,0],[b,1,e||E.gir]]);
const kl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const ss=(a,b,x)=>{x=kl((x-a)/(b-a));return x*x*(3-2*x);};
// örneklenmiş veri: {kare:değer|dizi} -> ara değer
function orn(D){const X=Object.keys(D).map(Number).sort((a,b)=>a-b),n=X.length;const dizi=Array.isArray(D[X[0]]);const K=dizi?D[X[0]].length:1;const Y=X.map(x=>dizi?D[x]:[D[x]]);const M=X.map(()=>Array(K).fill(0));
 for(let k=0;k<K;k++){const d=[];for(let i=0;i<n-1;i++)d.push((Y[i+1][k]-Y[i][k])/(X[i+1]-X[i]));for(let i=0;i<n;i++){if(i===0)M[i][k]=d[0]||0;else if(i===n-1)M[i][k]=d[n-2]||0;else{const a=d[i-1],b=d[i];if(a*b<=0)M[i][k]=0;else{const h0=X[i]-X[i-1],h1=X[i+1]-X[i],w1=2*h1+h0,w2=h1+2*h0;M[i][k]=(w1+w2)/(w1/a+w2/b);}}}}
 return f=>{let r;if(f<=X[0])r=Y[0];else if(f>=X[n-1])r=Y[n-1];else{let i=0;while(X[i+1]<f)i++;const H=X[i+1]-X[i],t=(f-X[i])/H,t2=t*t,t3=t2*t;r=Y[i].map((y,k)=>(2*t3-3*t2+1)*y+(t3-2*t2+t)*H*M[i][k]+(-2*t3+3*t2)*Y[i+1][k]+(t3-t2)*H*M[i+1][k]);}return dizi?r:r[0];};}
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
// yavaş, dikişsiz salınım (kamera asla donmasın)
const sal=(f,p,a,faz=0)=>a*Math.sin(f/p*Math.PI*2+faz);
function h(sel,par,html,st){const m=sel.split('.');const e=document.createElement(m[0]||'div');if(m.length>1)e.className=m.slice(1).join(' ');if(html!=null)e.innerHTML=html;if(st)Object.assign(e.style,st);if(par)par.appendChild(e);return e;}
const n4=v=>Math.abs(v)<1e-5?0:+v.toFixed(5);
// konum: x,y,z px; rx ry rz derece; s ölçek
function T(e,o){const {x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1,sx=1,sy=1,kx=0}=o;let t='';if(x||y||z)t+=`translate3d(${n4(x)}px,${n4(y)}px,${n4(z)}px) `;if(rx)t+=`rotateX(${n4(rx)}deg) `;if(ry)t+=`rotateY(${n4(ry)}deg) `;if(rz)t+=`rotateZ(${n4(rz)}deg) `;if(kx)t+=`skewX(${n4(kx)}deg) `;if(s!==1||sx!==1||sy!==1)t+=`scale(${n4(s*sx)},${n4(s*sy)})`;e.style.transform=t||'none';if('o'in o)O(e,o.o);if('b'in o)B(e,o.b);}
function O(e,v){v=kl(v);e.style.opacity=n4(v);e.style.visibility=v<=.0005?'hidden':'visible';}
function B(e,v,ek=''){e.style.filter=(v>.05?`blur(${n4(v)}px) `:'')+ek||'none';}
function C(e,o){for(const k in o)e.style.setProperty(k,o[k]);}
// ikon (lucide)
let LU={};function ik(ad,px=24,w=2,renk='currentColor',ek=''){const d=LU[ad];if(!d)throw Error('ikon yok '+ad);return `<svg class="ik" viewBox="0 0 24 24" width="${px}" height="${px}" fill="none" stroke="${renk}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${ek}>${d.map(([t,a])=>`<${t} ${Object.entries(a).filter(([k])=>k!=='key').map(([k,v])=>`${k}="${v}"`).join(' ')}/>`).join('')}</svg>`;}
const tl=(v,k=0)=>'₺'+v.toLocaleString('tr-TR',{minimumFractionDigits:k,maximumFractionDigits:k});
// yazıyı harf/kelime parçalarına böl
function harf(e,t){e.innerHTML='';return[...t].map(c=>{const s=document.createElement('span');s.className='hf';s.textContent=c===' '?'\u00a0':c;e.appendChild(s);return s;});}
// görsel kare akışı
const bekle=[];function resim(img,src){if(img._s===src)return;img._s=src;img.src=src;bekle.push(img.decode().catch(e=>{console.error('görsel',src)}));}
// tam ekran shader
class GL{constructor(cv,fs){this.cv=cv;const g=this.g=cv.getContext('webgl2',{premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false});const mk=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(o));return o;};const p=this.p=g.createProgram();g.attachShader(p,mk(g.VERTEX_SHADER,'#version 300 es\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'));g.attachShader(p,mk(g.FRAGMENT_SHADER,'#version 300 es\nprecision highp float;in vec2 uv;out vec4 O;uniform vec2 res;\n'+fs));g.linkProgram(p);g.useProgram(p);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'p');g.vertexAttribPointer(g.getAttribLocation(p,'p'),2,g.FLOAT,false,0,0);this.t={};this.n=0;}
 tex(ad,src,mip,pm){const g=this.g;let t=this.t[ad];if(!t){t=this.t[ad]={i:this.n++,o:g.createTexture()};}g.activeTexture(g.TEXTURE0+t.i);g.bindTexture(g.TEXTURE_2D,t.o);g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,true);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!!pm);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,src);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,mip?g.LINEAR_MIPMAP_LINEAR:g.LINEAR);if(mip)g.generateMipmap(g.TEXTURE_2D);g.uniform1i(g.getUniformLocation(this.p,ad),t.i);}
 ciz(u){const g=this.g,cv=this.cv;const w=Math.round((cv._w||W)*DPR),hh=Math.round((cv._h||H)*DPR);if(cv.width!==w||cv.height!==hh){cv.width=w;cv.height=hh;}g.viewport(0,0,w,hh);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.uniform2f(g.getUniformLocation(this.p,'res'),w,hh);for(const k in u){const l=g.getUniformLocation(this.p,k),v=u[k];if(l==null)continue;if(typeof v==='number')g.uniform1f(l,v);else if(v.length===2)g.uniform2f(l,...v);else if(v.length===3)g.uniform3f(l,...v);else if(v.length===4)g.uniform4f(l,...v);else g.uniform4fv(l,new Float32Array(v));}g.drawArrays(g.TRIANGLE_STRIP,0,4);g.finish();}}
const DPR=+(new URLSearchParams(location.search).get('dpr')||window.devicePixelRatio||1);
const S=[];// {ad,a,b,kur(kok),ciz(f,kok),z}
function sahne(o){S.push(o);}
const SAHNE=ad=>S.find(x=>x.ad===ad);
let hazir=null;
async function basla(){LU=await(await fetch('/varlik/lucide.json')).json();const A=await Promise.all(['pjs','rb'].map(()=>0));await document.fonts.ready;for(const w of [400,500,600,700,800]){await document.fonts.load(w+' 40px PJS','Havalan ığşçöüİ₺');await document.fonts.load(w+' 40px RB','ığş');}
 S.sort((a,b)=>(a.z||0)-(b.z||0));for(const s of S){s.kok=h('.sahne.'+s.ad,document.getElementById('film'));s.kok.style.display='none';}
}
async function kurs(s){if(s.k)return;s.kok.style.display='block';s.k=(await s.kur(s.kok))||{};await Promise.all([...s.kok.querySelectorAll('img')].map(i=>i.decode().catch(()=>console.error('img',i.src))));}
async function seek(f){hazir=hazir||basla();await hazir;bekle.length=0;for(const s of S){const ic=f>=s.a&&f<=s.b;if(ic){await kurs(s);s.kok.style.display='block';s.ciz(f,s.k,s.kok);}else if(s.kok.style.display!=='none')s.kok.style.display='none';}
 if(bekle.length)await Promise.all(bekle);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return true;}
