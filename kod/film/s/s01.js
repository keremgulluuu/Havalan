// S01: yıldız parlaması -> dört uçlu iris -> bulut ufku -> "Yükseliyor musun?" -> duman
const OLC=orn({0:3.75,1:3.14,3:1.61,5:.815,7:-.25,9:-1.39,13:-2.8,18:-5});
sahne({ad:'s01',a:1,b:266,z:1,
kur(k){const o={};k.style.background='#0a0612';o.pl=h('img.tam',k);
 o.cv=h('canvas.tam',k);o.gl=new GL(o.cv,`
uniform float kap,R,K,A,fr,isik,bg,ray,rw,rl,cek;
float h1(float n){return fract(sin(n*127.1)*43758.5453);}
float nz(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
float S(vec2 p){p=abs(p)+.0001;return pow(pow(p.x,K)+pow(p.y,K),1./K);}
void main(){vec2 p=(gl_FragCoord.xy-.5*res)*(1920./res.x);float c=cos(A),s=sin(A);vec2 q=mat2(c,s,-s,c)*p;
 float r=length(p);float e=max(.6,R*.004);float v=S(q);vec2 g=vec2(S(q+vec2(e,0))-v,S(q+vec2(0,e))-v)/e;float d=(v-R)/clamp(length(g),1.,12.);
 float ds=max(d,0.);vec3 dark=vec3(.040,.024,.072);
 vec3 sal=vec3(.80,.415,.395),kah=vec3(.36,.215,.20),krem=vec3(1.,.86,.70);
 vec3 col=bg<.5?mix(dark,kah,bg*2.):mix(kah,sal,bg*2.-1.);
 // parıltı çekirdeği
 col+=isik*(vec3(1.,.70,.36)*1.1*exp(-pow(r/(cek*1.9),1.05))+vec3(1.,.95,.86)*2.2*exp(-pow(r/(cek*.42),2.))+vec3(.50,.27,.15)*.60*exp(-r/(cek*8.)));
 float gw=max(R*.55,3.);col=mix(col,sal*1.14,.86*min(1.,kap*1.3)*exp(-ds/(gw*1.55))*step(1.,R));col=mix(col,krem,.88*kap*exp(-ds/(gw*.55))*step(1.,R)*(1.-.55*smoothstep(500.,1500.,R)));
 col*=1.-.34*kap*smoothstep(200.,1150.,r)*step(1.,R);
 // ince ışın demeti
 float a=atan(q.y,q.x);float st=pow(nz(a*13.+4.),3.)*.6+pow(nz(a*31.+9.),4.)*.5;col+=vec3(1.,.62,.36)*st*.17*isik*exp(-r/(260.+R*2.2))*smoothstep(0.,40.+R*.4,r);
 // dört ana kol
 vec2 u=abs(q);for(int i=0;i<2;i++){float t=i==0?u.y:u.x,l=i==0?u.x:u.y;float w=rw*(.55+.45*smoothstep(0.,900.,l));float m=.85*exp(-pow(t/(w*1.25),2.))+.40*exp(-t/(w*3.2));float f=exp(-pow(l/rl,2.2));vec3 rc=mix(vec3(1.,.93,.70),vec3(.98,.62,.27),smoothstep(0.,rw*1.1,t+l*.012));col=mix(col,rc,clamp(m*f*ray*.92,0.,1.));}
 float px=1920./res.x;float al=R<1.?1.:smoothstep(-px*.8,px*.8,d);
 col=mix(col,vec3(.90,.20,.72),(exp(-pow(ds/(2.2+R*.0035),2.))*.9)*step(1.,R)*smoothstep(3.,30.,R));
 col+=(h1(dot(gl_FragCoord.xy,vec2(.0131,.7171))+fr*.01)-.5)/255.;
 O=vec4(clamp(col,0.,1.)*al,al);}`);
 o.svg=h('div.a',k,`<svg width="0" height="0"><filter id="dum" x="-60%" y="-120%" width="220%" height="340%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".011 .017" numOctaves="4" seed="7" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="0" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="0" result="b"/><feTurbulence type="fractalNoise" baseFrequency=".02 .03" numOctaves="3" seed="21"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  2.6 0 0 0 0" result="m"/><feComposite in="b" in2="m" operator="in" result="ince"/><feMerge><feMergeNode in="ince"/></feMerge></filter></svg>`);
 o.f=[o.svg.querySelector('feDisplacementMap'),o.svg.querySelector('feGaussianBlur'),o.svg.querySelector('feTurbulence'),o.svg.querySelector('feColorMatrix')];
 o.yz=h('div.tam',k);const FS=116;const sp='-.045em';
 const mk=(t,x)=>{const w=h('div.a.nw',o.yz,'',{left:x+'px',top:'464px',fontSize:FS+'px',lineHeight:'144px',fontWeight:700,letterSpacing:sp,color:'#fff'});w._h=harf(w,t);const g=h('div.a.nw',o.yz,t,{left:x+'px',top:'464px',fontSize:FS+'px',lineHeight:'144px',fontWeight:700,letterSpacing:sp,color:'transparent',webkitBackgroundClip:'text',backgroundImage:'linear-gradient(152deg,#F03CFF 0%,#F03CFF 22%,#FFA6DC 40%,#FFF9B4 56%,#fff 68%,#fff 100%)',backgroundSize:'340% 160%'});w._g=g;return w;};
 o.w1=mk('Yükseliyor',0);o.w2=mk('musun?',0);const a=o.w1.offsetWidth,b=o.w2.offsetWidth,bo=30,x0=960-(a+b+bo)/2;o.w1.style.left=o.w1._g.style.left=x0+'px';o.w2.style.left=o.w2._g.style.left=x0+a+bo+'px';o.w=[a,b];
 for(const w of [o.w1,o.w2])for(const s of w._h){s._x=s.offsetLeft+s.offsetWidth/2;}
 return o;},
ciz(f,o){
 if(f>=28)resim(o.pl,plaka('s01',f));O(o.pl,f>=28?1:0);
 const iv=f<=74;O(o.cv,iv?1:0);
 if(iv){const R=f<28?kf(f,[[27,0],[28,7,E.lin]]):orn({28:7,34:50,40:146,46:350,52:700,58:1400,66:2150,74:3400})(f);
  o.gl.ciz({R,K:kf(f,[[28,.62],[46,.52,E.lin],[52,.57,E.lin],[66,.62,E.lin]]),A:Math.PI/180*orn({8:-11,16:-7,28:0,34:9,40:24,46:46,52:80,58:103,66:117,74:124})(f),fr:f,
   isik:kf(f,[[2,0],[8,.16,E.sin],[20,.75,E.sin],[28,1.1,E.lin],[40,.85],[52,0]]),bg:orn({14:0,28:.07,34:.16,40:.32,43:.52,46:.76,52:1})(f),kap:kf(f,[[46,1],[60,.25]]),ray:kf(f,[[6,0],[20,.55,E.sin],[28,.9,E.lin],[34,1,E.lin],[52,1],[60,0]]),rw:kf(f,[[8,1],[20,2.3,E.lin],[28,5,E.lin],[34,9,E.lin],[40,13,E.lin],[46,16,E.lin],[52,22,E.lin]]),rl:kf(f,[[8,30],[20,430,[.5,0,.7,.6]],[28,1500],[34,2600]]),cek:kf(f,[[4,3],[8,7,E.lin],[20,21,E.lin],[28,34,E.lin],[34,50,E.lin],[46,120]])});}
 // yazı
 const yv=f>=152&&f<246;O(o.yz,yv?1:0);if(!yv)return;
 const dev=(w,t,ax,ay)=>{const s=1+Math.exp(OLC(t)),e=w._g;const bit=t>18;e.style.transformOrigin=`${ax}px ${ay}px`;const g=kl(1-t/15);
  e.style.backgroundPosition=`${n4((1-Math.pow(g,1.15))*100)}% 50%`;T(e,{s,o:t>=0&&!bit?1:0});O(w,bit?1:0);};
 dev(o.w1,f-153,o.w[0]*.97,82);dev(o.w2,f-163,o.w[1]*.16,82);
 // ayrılma + yay: balon kelimeleri iter
 const a=kf(f,[[197,0],[217,1,[.45,.05,.55,.95]],[246,1.75,[.35,.75,.6,1]]]);
 const yay=(w,yon)=>{const L=yon<0?o.w[0]:o.w[1];for(const s of w._h){const u=yon<0?s._x/L:1-s._x/L;// u=1 merkeze yakın uç
   const g=Math.pow(u,1.25);const rot=yon*(9+21*Math.sin(Math.PI*Math.min(1,.18+u*.72)))*a;T(s,{x:n4(yon*(62*a+46*a*g)),y:n4(-a*(150*g-14*(1-u))-a*a*18),rz:rot});}};
 if(a>0||o._y){yay(o.w1,-1);yay(o.w2,1);o._y=a>0;}
 const d=kf(f,[[210,0],[226,.8,[.4,0,.7,.7]],[246,1.5,E.lin]]);
 if(d>0){o.f[0].setAttribute('scale',n4(6+d*190));o.f[1].setAttribute('stdDeviation',n4(d*5.4));o.f[2].setAttribute('baseFrequency',`${n4(.013-.004*d)} ${n4(.02-.006*d)}`);o.f[3].setAttribute('values',`0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  ${n4(2.2)} 0 0 0 ${n4(.35-.95*d)}`);o.yz.style.filter='url(#dum)';T(o.yz,{x:-d*18,y:-d*40-d*18,o:1-Math.pow(kl((f-219)/26),1.3)});}else{o.yz.style.filter='none';T(o.yz,{});}
}});
