// S02: brülör yakın plan, cam kartlar, donma, hata kartları (267-582)
const S2K=[{x:226,y:352,w:539,h:172,t0:270,ad:'Aylık ciro',v:248930,p:'₺',yz:212,t1:443,ik:'pause',m:'Ödemeler durdu'},
 {x:1205,y:342,w:538,h:172,t0:314,ad:'Aktif misafir',v:2640,p:'',yz:38,t1:479,ik:'x',m:'Hesap kapatıldı'},
 {x:715,y:604,w:490,h:155,t0:330,ad:'Bugünkü rezervasyon',v:168,p:'',yz:64,t1:515,ik:'lock',m:'Kapora bloke'}];
sahne({ad:'s02',a:267,b:582,z:2,
async kur(k){const o={};o.cv=h('canvas.tam',k);
 const g=o.gl=new GL(o.cv,`
uniform sampler2D tS,tA,tB,tZ,tG,tC;uniform float f,sn,ale,don,kay,olc,kyx,isi,buh;uniform vec4 K0,K1,K2,D0,D1,D2,E0,E1,E2;
float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float nz(vec2 p){vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);return mix(mix(h1(i),h1(i+vec2(1,0)),u.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),u.x),u.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*nz(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
vec3 scr(vec3 a,vec3 b){return 1.-(1.-clamp(a,0.,1.))*(1.-clamp(b,0.,1.));}
vec2 u2(vec2 p){// ekran px -> doku uv (2048x1152 birim)
 vec2 q=(p-vec2(960.,540.)-vec2(kyx,kay))/olc;return vec2((q.x+1024.)/2048.,1.-(q.y+576.)/1152.);}
vec3 sahne_(vec2 p,float ld){
 // arka plan
 vec2 bu=(p-vec2(960,540))*.92/vec2(1920,1080)+.5+vec2(.0,.02)+vec2(f*.00009,-(kay)*.00006);vec3 c=textureLod(tG,vec2(bu.x,1.-bu.y),0.).rgb;c=mix(c,c*vec3(.95,.90,1.08)+vec3(.0,.02,.05),.5*don);
 vec2 q=(p-vec2(960.,540.)-vec2(kyx,kay))/olc;
 vec3 al=vec3(0.);float gl=0.;float ab=0.;
 for(int i=0;i<3;i++){float bx=i==0?-499.:i==1?0.:499.;float by=i==1?-346.:-306.;float s=i==1?1.12:1.;
  float hh=(by+34.-q.y)/s;float x=(q.x-bx)/s;float wv=(fb(vec2(x*.004+float(i)*7.,hh*.0035-sn*3.2))-.5)*(20.+hh*.09)*step(0.,hh);x+=wv;
  float w=(188.+hh*.10)*(.80+.20*ale);float e=abs(x)/w;float kes=smoothstep(-30.,40.,hh);
  float st=fb(vec2(x*.030+float(i)*13.,hh*.0036-sn*4.6));float st2=fb(vec2(x*.075-float(i)*5.,hh*.007-sn*7.5));
  float govde=smoothstep(1.02,.45,e+(st-.5)*.42)*kes;float dl=smoothstep(1.55,.55,e+(st2-.5)*.55)*kes;
  float ku=ale;float sicak=govde*(.72+.75*st)*ku;
  al+=vec3(1.,.42,.34)*dl*.62*ku*ku+vec3(1.,.66,.52)*govde*.60*ku+vec3(1.,.93,.86)*pow(clamp(sicak,0.,1.4),1.6)*.95;
  al+=vec3(.45,.30,1.)*exp(-pow((hh-24.)/34.,2.))*smoothstep(1.,.4,abs(q.x-bx)/(168.*s))*.65*ku; // mavi-mor kök
  gl+=exp(-pow(length(vec2((q.x-bx)/250.,(q.y-by+190.)/360.)),1.5))*ku;
  // sönerken buhar
  float vz=fb(vec2(x*.009+float(i)*3.,hh*.006-sn*.9));ab+=smoothstep(1.5,.2,e)*kes*smoothstep(.36,.78,vz)*exp(-hh*.0016);
 }
 c=scr(c,vec3(1.,.55,.42)*gl*.42);c=scr(c,al);c=mix(c,vec3(.93,.86,.94),clamp(ab,0.,1.)*buh*.55);
 vec2 uv=u2(p);float L_=ld+log2(max(1.,float(textureSize(tS,0).x)/2048./(res.x/1920.)));vec4 s=textureLod(tS,uv,L_),a=textureLod(tA,uv,L_);
 vec3 li=pow(a.rgb,vec3(1.12))*isi;li=li/(1.+li*.28)*1.10;
 vec3 met=scr(s.rgb/max(s.a,.004),li);float ma=s.a;
 vec4 bz=textureLod(tB,uv,L_);float zt=textureLod(tZ,uv,L_).r;
 float n=zt*.86+.10*h1(floor(p*.8))*.4+.05;float gr=smoothstep(n-.03,n+.10,don*1.16);
 vec3 bc=bz.rgb/max(bz.a,.001);float lu=dot(bc,vec3(.3,.5,.2));bc=mix(vec3(lu),bc,.45)*vec3(.88,.95,1.12);bc=pow(max(bc,0.),vec3(1.42))*1.18;
 bc+=pow(h1(floor(p*1.0)+3.),60.)*.55*smoothstep(.35,.7,lu)*(.5+.5*sin(f*.21+h1(floor(p*1.0))*60.));
 // kumaş buzdan etkilenmesin
 c=mix(c,met,ma);float ba=bz.a*gr;c=mix(c,bc,ba);
 // kabaran sis (kesmenin ilk kareleri)
 return c;}
float rr(vec2 p,vec2 b,float r){vec2 d=abs(p)-b+r;return length(max(d,0.))+min(max(d.x,d.y),0.)-r;}
vec3 kart(vec3 c,vec2 p,vec4 K,vec4 D,vec4 E){ // K x y w h, D opaklık, don, darbe(0-1), kırmızı; E ikon merkez x,y , ölçek
 if(D.x<=.001)return c;vec2 m=K.xy+K.zw*.5;vec2 hb=K.zw*.5;vec2 q=(p-m)/E.z;float d=rr(q,hb,43.);
 float go=exp(-max(d,0.)*.045)*step(0.,d);c*=1.-go*.10*D.x;
 vec2 iq=p-E.xy;float ir=length(iq);
 c=scr(c,vec3(.95,.02,.16)*exp(-max(rr(iq,vec2(44.),24.),0.)/34.)*D.w*.85*step(0.,d));
 if(d>1.)return c;
 float ic=clamp(-d,0.,60.);float k=1.-ic/44.;k=clamp(k,0.,1.);vec2 e=vec2(.6,0.);vec2 nn=vec2(rr(q+e.xy,hb,43.)-d,rr(q+e.yx,hb,43.)-d);nn/=max(length(nn),.001);
 float kir=pow(k,2.2)*62.;vec2 pp=p-nn*kir;
 vec2 bu=vec2((p.x-K.x)/2048.*1.9+min(K.x*.0007,.51),1.-((p.y-K.y)/1024.*1.9+K.y*.0009));vec4 bt=texture(tC,bu);
 // donma: köşeden çapraz ilerler; darbede ikon etrafında temizlenir, ışınsal çatlak
 float yol=(q.x/hb.x*.5+.5)*.55+(q.y/hb.y*.5+.5)*.25+bt.r*.30;float fr=smoothstep(yol-.05,yol+.16,D.y*1.32);
 float tem=smoothstep(30.,K.z*.46,ir+bt.r*70.);float fr2=fr*mix(1.,tem,D.z);
 pp+=(bt.gb-.5)*34.*fr2;
 float lb=(log2(res.x/1920.))+mix(3.1,1.2,k);vec3 s=(sahne_(pp+vec2(5.,2.),lb)+sahne_(pp+vec2(-4.,5.),lb)+sahne_(pp+vec2(-2.,-6.),lb))/3.;
 s=mix(s,s*vec3(.62,.42,.50),(1.-fr2)*.62*(1.-k*.6));s=mix(s,vec3(1.,.90,.94),.10);
 s=mix(s,vec3(.80,.87,.95),fr2*(.26+.62*bt.r));s+=fr2*pow(bt.r,3.)*.30;
 // ışınsal çatlaklar
 float an=atan(iq.y,iq.x);float t=an*17.;float id=floor(t);float jr=h1(vec2(id,K.x));float ck=smoothstep(.10,.0,abs(fract(t)-.5-(jr-.5)*.5)*(.25+ir*.006))*step(ir,(70.+jr*170.)*min(1.,D.z*1.4));
 float t2=an*41.;float jr2=h1(vec2(floor(t2),K.y));ck+=.5*smoothstep(.12,0.,abs(fract(t2)-.5)*(.2+ir*.004))*step(ir,(50.+jr2*95.)*min(1.,D.z*1.6));
 s+=ck*D.z*.34*smoothstep(260.,40.,ir)*step(.001,D.y);
 s=mix(s,vec3(.98,.30,.40),D.w*.55*exp(-ir/105.));
 float px=1920./res.x;float ken=smoothstep(2.6,1.0,abs(d+1.7));float ust=.55+.45*dot(nn,normalize(vec2(-.5,-1.)));
 s+=ken*(.30+.42*ust);s+=pow(k,5.)*.16*(.4+ust);
 float al=smoothstep(px*.7,-px*.7,d);return mix(c,s,al*D.x);}
void main(){vec2 p=vec2(gl_FragCoord.x,res.y-gl_FragCoord.y)*(1920./res.x);
 vec3 c=sahne_(p,0.);float hma=texture(tS,u2(p)).a;
 float sis=smoothstep(326.,268.,f);if(sis>0.){float n=fb(vec2(p.x*.0022+f*.004,p.y*.0030+f*.012));float n2=fb(vec2(p.x*.006-f*.006,p.y*.007+f*.022));float ya=smoothstep(300.,1080.,p.y+abs(p.x-960.)*.35);float m=clamp(ya*1.35+n*.9+n2*.35-.95+sis*.5,0.,1.)*sis;m*=1.-.80*hma;c=mix(c,mix(vec3(1.,.78,.70),vec3(1.,.95,.89),n),m*.92);}
 c=kart(c,p,K0,D0,E0);c=kart(c,p,K1,D1,E1);c=kart(c,p,K2,D2,E2);
 vec2 v=p/vec2(1920,1080)-.5;c*=1.-dot(v,v)*.22;c+=(h1(gl_FragCoord.xy+f)-.5)/255.;O=vec4(c,1.);}`);
 const yk=async s=>{const i=new Image();i.src=s;await i.decode();return i;};const B='/varlik/brulor/tam/';
 const [s,a,b,z,c]=await Promise.all([B+'sicak.png',B+'alev.png',B+'buz.png',B+'zaman.png','/varlik/buzdoku.png'].map(yk));
 const gg=g.g;gg.pixelStorei(gg.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
 const kuc=(im,fil)=>{const w=DPR>=1.5?4096:2048,c2=document.createElement('canvas');c2.width=w;c2.height=w*im.height/im.width;const x=c2.getContext('2d');if(fil)x.filter=fil;x.drawImage(im,0,0,c2.width,c2.height);return c2;};
 g.tex('tS',kuc(s),1,1);g.tex('tA',kuc(a),1);g.tex('tB',kuc(b),1,1);g.tex('tZ',kuc(z),1);g.tex('tC',c,1);
 const p=await yk('/varlik/arka_brulor.jpg');g.tex('tG',p,0);
 // yazılar
 o.k=S2K.map((q,i)=>{const e=h('div.a',k,'',{left:q.x+'px',top:q.y+'px',width:q.w+'px',height:q.h+'px',color:'#fff',textShadow:'0 2px 10px rgba(60,10,40,.28)'});const ks=i==2?.9:1;
  const iy=h('div.a',e,'',{inset:0});h('div.a.nw',iy,q.ad,{left:33*ks+'px',top:35*ks+'px',fontSize:25.5*ks+'px',lineHeight:'30px',fontWeight:500,letterSpacing:'-.01em'});
  const s=h('div.a.nw.num',iy,'',{left:32*ks+'px',top:67*ks+'px',fontSize:72*ks+'px',lineHeight:84*ks+'px',fontWeight:700,letterSpacing:'-.045em'});
  const r=h('div.a.nw.num',iy,'',{right:32*ks+'px',top:29*ks+'px',height:36*ks+'px',padding:`0 ${14*ks}px`,borderRadius:'30px',background:'#B9F42C',color:'#17240A',fontSize:20.5*ks+'px',lineHeight:36*ks+'px',fontWeight:700,textShadow:'none'});
  const ho=h('div.a',e,'',{inset:0});const ib=81*ks;const ic=h('div.a',ho,q.ik=='pause'?`<svg width="${ib*.5}" height="${ib*.5}" viewBox="0 0 24 24"><path d="M7.4 4v16M16.6 4v16" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/></svg>`:ik(q.ik,ib*.56,2.9,'#fff'),{left:57*ks+'px',top:q.h/2-ib/2+'px',width:ib+'px',height:ib+'px',borderRadius:22*ks+'px',background:'linear-gradient(180deg,#FF5A72 0%,#EA1440 48%,#CE0733 100%)',display:'grid',placeItems:'center',boxShadow:'inset 0 2px 1px rgba(255,255,255,.45),inset 0 -3px 6px rgba(120,0,30,.45),0 6px 16px rgba(190,0,50,.35)'});
  const mt=h('div.a.nw',ho,'',{left:(57*ks+ib+18)+'px',top:q.h/2-34+'px',fontSize:(i==0?37:43*ks)+'px',lineHeight:'66px',fontWeight:600,letterSpacing:'-.035em',textShadow:'0 2px 8px rgba(30,20,60,.45)'});harf(mt,q.m);
  return{e,iy,s,r,ho,ic,mt,cx:q.x+57*ks+ib/2,cy:q.y+q.h/2,ib};});
 return o;},
ciz(f,o){
 const kf0=kf(f,[[267,0],[318,1,[.18,.62,.32,1]]]);const el=f-267;
 const ale=kf(f,[[343,1],[362,.72,E.sin],[384,.34,E.sin],[418,0,E.sin]])*(1+.05*Math.sin(f*.9)+.035*Math.sin(f*2.3+1));
 const don=kf(f,[[340,0],[365,.30,E.lin],[388,.50,E.lin],[408,.72,E.lin],[432,1,[.3,.3,.5,1]]]);
 const u={f,sn:f/60,ale:Math.max(0,ale),don,isi:Math.max(0,ale)*(.62+.05*Math.sin(f*1.7)),buh:kf(f,[[360,0],[405,1,E.sin],[440,.9],[520,.12,E.sin],[582,0]]),
  kay:118+170*(1-kf0)-el*.035,kyx:sal(f,420,3),olc:.86+.14*kf0+el*.00010};
 S2K.forEach((q,i)=>{const e=o.k[i],g=pr(f,q.t0,q.t0+17,[.2,.7,.3,1]),g2=pr(f,q.t0,q.t0+34);const ol=.90+.10*g2;const dy=26*(1-g2)-(f-267)*.012;
  const s=pr(f,q.t0+1,q.t0+(i==0?26:22),[.22,.55,.3,1]);
  const hd=f-q.t1;const dn=kf(f,[[[352,372,366][i],0],[[418,428,414][i],1,E.sin]]);
  const da=kf(f,[[q.t1-1,0],[q.t1+3,1,E.lin]]);const par=[0,1,2].reduce((a,_,j)=>a,0);
  // hata ikonunun kalp atışı: her yeni darbe diğerlerini de yakar
  let kr=0;for(const t of [q.t1,...S2K.map(z=>z.t1).filter(t=>t>q.t1)]){const d=f-t;if(d>=0)kr=Math.max(kr,kf(d,[[0,t==q.t1?.75:0],[8,t==q.t1?.45:.3],[24,1,E.sin],[46,.42,E.sin],[80,.30,E.sin]]));}
  u['K'+i]=[q.x,q.y+dy,q.w,q.h];u['D'+i]=[g,dn,da,kr];const cy=e.cy+dy;u['E'+i]=[e.cx,cy,ol,0];
  T(e.e,{y:dy,s:ol,o:g});
  e.s.textContent=q.p+Math.round(q.v*s).toLocaleString('tr-TR');e.r.textContent='+%'+Math.round(q.yz*pr(f,q.t0+6,q.t0+30,[.3,.4,.35,1]));T(e.r,{s:.6+.4*pr(f,q.t0+4,q.t0+24,[.2,1.3,.4,1])});
  O(e.iy,kf(f,[[q.t1-5,1],[q.t1,0,E.lin]]));O(e.ho,f>=q.t1?1:0);
  const vs=kf(hd,[[0,2.1],[5,.93,[.3,0,.6,1]],[13,1.03,E.sin],[22,1,E.sin]]);T(e.ic,{s:vs*(1+.035*Math.max(0,(kr-.45))),o:kf(hd,[[0,.0],[3,1,E.lin]])});
  [...e.mt.children].forEach((c,j)=>{const g3=pr(hd,4+j*.55,16+j*.55,[.2,.7,.3,1]);T(c,{x:-14*(1-g3),o:g3,b:5*(1-g3)});});
 });
 o.gl.ciz(u);
}});
