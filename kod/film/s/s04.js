// S04 logo + ışın kesiği + cam karolar + ikon satırı; S05 3B logo bulutu (723-1185)
const S4T=[{r:'pembe',i:'compass',t:'Pusula<br>akıllı dağıtım',x:353,y:297,w:304,rz:6,kx:579,kp:112},{r:'sari',i:'users',t:'Sana<br>özel ekip',x:1572,y:283,w:276,rz:-5,kx:1149,kp:110},{r:'lime',i:'calendar',t:'24 saatte<br>ödeme',x:294,y:786,w:318,rz:-5,kx:768,kp:120},{r:'mavi',i:'shield-check',t:'İptal ve itiraz<br>kalkanı',x:1623,y:793,w:314,rz:6,kx:1341,kp:115},{r:'gok',i:'scale',t:'Adil<br>kapora',x:959,y:905,w:248,rz:0,rx:24,kx:960,kp:106}];
const S4K=orn({795:0,796:.03,798:.17,802:.318,808:.527,814:.70,822:.845,832:.945,842:.99,850:1});
const S4I=[orn({864:[377,309],868:[394,342],872:[425,376],876:[449,411],880:[473,456],884:[497,497],888:[517,533],892:[533,566],896:[549,592],900:[561,614],906:[573,637],912:[579,648]}),
 orn({864:[1500,300],868:[1470,322],872:[1434,360],876:[1389,401],880:[1346,442],884:[1307,481],888:[1269,523],892:[1236,563],896:[1207,590],900:[1183,612],906:[1160,638],912:[1149,648]}),
 orn({864:[372,722],868:[404,716],872:[442,710],876:[490,703],880:[538,693],884:[586,684],888:[628,677],892:[668,669],896:[703,662],900:[728,656],906:[758,651],912:[768,648]}),
 orn({864:[1594,728],868:[1566,720],872:[1536,712],876:[1506,703],880:[1478,692],884:[1450,683],888:[1424,676],892:[1400,668],896:[1379,660],900:[1361,655],906:[1347,650],912:[1341,648]}),
 orn({864:[960,842],868:[960,824],872:[960,803],876:[960,782],880:[960,760],884:[960,738],888:[960,717],892:[960,697],896:[960,681],900:[960,667],906:[960,655],912:[960,648]})];
const KW=orn({722:9000,728:5250,732:3390,738:1664,746:1087,754:892,762:812,770:762,778:747,790:762,800:790,814:826,832:858,850:867,860:857,872:826,884:798,896:768,906:738,920:706,940:680,960:667,975:660,1000:596,1036:543,1060:566,1093:616,1130:645,1160:657,1168:645,1176:598,1184:505,1188:440});
const KY=orn({722:1420,728:1085,732:826,738:606,746:547,754:529,762:521,850:514,860:512,872:497,884:480,896:460,906:446,920:430,940:416,962:411,985:462,1010:514,1036:541,1080:545,1185:540});
const CK=1.24;// Havalan, referans logodan daha uzun
const S5L=['airbnb','expedia','booking','tripadvisor','agoda','hotels','trivago','vrbo','skyscanner','kayak','getyourguide','klook','viator','hostelworld','tripcom','priceline','hopper','etstur','jollytur','enuygun','tatilsepeti','obilet'];
sahne({ad:'s04',a:723,b:1184,z:4,
kur(k){const o={};o.z=zemin(k);
 o.kr=h('div.a',k,'',{overflow:'hidden'});o.im=h('img.a',o.kr,'',{objectFit:'cover',width:'100%',height:'100%'});
 // logo bulutu (logonun arkası ve önü)
 o.ark=h('div.tam',k);o.lg=h('div.tam',k);o.L=new Logo(o.lg);o.sat=h('div.tam',k);o.isin=h('div.a',k,'',{height:'10px',transformOrigin:'100% 50%',right:0,top:0});o.kart=h('div.a',k,'',{left:0,top:0,width:'0px',height:'0px',perspective:'2600px',perspectiveOrigin:'0 0'});o.on=h('div.tam',k);o.ark.style.isolation=o.on.style.isolation='isolate';o.ark.style.zIndex=0;k.appendChild(o.sat);
 // ışın
 o.isin.style.cssText+=`;left:0;width:1600px;background:linear-gradient(90deg,rgba(240,40,255,0),#EE2BFF 6%,#F65BFF 50%,#EE2BFF 100%);border-radius:9px;box-shadow:0 0 6px #F03CFF,0 0 22px rgba(240,60,255,.8),0 0 60px rgba(240,60,255,.4)`;
 // cam banka kartı
 const w=372,hh=234;o.kc=h('div.a.d3',o.kart,'',{width:w+'px',height:hh+'px',left:-w/2+'px',top:-hh/2+'px'});const yuz=(ic,ry)=>{const e=h('div.a',o.kc,ic,{inset:0,borderRadius:'24px',background:'linear-gradient(120deg,rgba(255,214,240,.50),rgba(226,140,214,.34) 45%,rgba(255,226,240,.46))',boxShadow:'inset 0 0 0 2px rgba(255,255,255,.72),inset 0 0 30px rgba(255,170,240,.45),0 24px 50px rgba(120,20,90,.28)',backfaceVisibility:'hidden',transform:`rotateX(${ry}deg)`});return e;};
 yuz(`<div class="a" style="left:28px;top:52px;width:58px;height:44px;border-radius:10px;background:linear-gradient(135deg,#FFE9A3,#E8AE3A 55%,#FFF0BE);box-shadow:inset 0 0 0 1.5px rgba(140,90,10,.35)"><div class="a" style="left:19px;top:0;width:20px;height:44px;border:solid rgba(140,90,10,.4);border-width:0 1.5px"></div><div class="a" style="left:0;top:14px;width:58px;height:16px;border:solid rgba(140,90,10,.4);border-width:1.5px 0"></div></div><div class="a nw" style="left:28px;top:124px;font-size:30px;font-weight:700;color:#fff;letter-spacing:.08em;text-shadow:0 1px 4px rgba(120,20,90,.4)">•••• •••• •••• 4242</div><div class="a" style="right:26px;bottom:24px;color:#fff;font-weight:800;font-size:34px;font-style:italic;letter-spacing:-.04em">VISA</div>`,0);
 yuz(`<div class="a" style="left:0;right:0;top:32px;height:44px;background:rgba(70,20,60,.55)"></div><div class="a" style="left:28px;top:106px;width:210px;height:36px;border-radius:6px;background:rgba(255,255,255,.66)"></div><div class="a nw" style="left:252px;top:104px;font-size:28px;font-weight:700;color:#fff">4242</div>`,180);
 // karolar
 o.t=S4T.map((t,i)=>{const e=h('div.a',o.on);const c=cam(e,t.w,t.w,t.w*.27,{kenar:t.w*.30,guc:t.w*.62});c.style.left=c.style.top=-t.w/2+'px';c._g.style.boxShadow='0 14px 24px rgba(90,20,70,.17)';
  const y=h('div.a',e,t.t,{left:-t.w/2+'px',width:t.w+'px',top:t.w*.10+'px',textAlign:'center',color:'#fff',fontSize:t.w*.0985+'px',lineHeight:1.2,fontWeight:600,letterSpacing:'-.02em',textShadow:'0 1px 6px rgba(50,0,40,.30)'});
  const kw=h('div.a',o.sat);const ku=kutu(kw,t.r,t.i,t.kp);return{e,c,y,kw,ku};});
 // cümle
 const fs=71;o.cu=h('div.a.nw',k,'',{left:0,top:'770px',width:'1920px',textAlign:'center',fontSize:fs+'px',lineHeight:'92px',fontWeight:700,letterSpacing:'-.045em'});
 o.kl=['Yükselmen','için','gereken','her','şey','burada.'].map((t,i)=>{const s=h('span.kl',o.cu,t,{marginRight:'.22em'});if(i>=4)s.style.color='#D4048E';return s;});
 // --- S05 bulut
 const r=rng(12);const N=112;o.b=[];const kart=(ad,W2)=>{const e=h('div.a',o.ark,'',{width:'330px',height:'148px',left:'-165px',top:'-74px',borderRadius:'36px',background:'linear-gradient(180deg,#fff,#FFFBFE)',boxShadow:'0 10px 26px rgba(190,60,150,.10),0 2px 5px rgba(190,60,150,.07),inset 0 0 0 1.5px rgba(255,255,255,.9)'});logoIc(e,ad);return e;};
 // seçilen üç kart: sabit son konum (ekran), derinlik 1 civarı
 const F=1500;o.F=F;const SEC=[{ad:'airbnb',x:1003,y:262,s:.90,t:1086},{ad:'expedia',x:1588,y:588,s:1.0,t:1113},{ad:'booking',x:432,y:748,s:.98,t:1140}];
 // logolar 970 birim yarıçaplı kürede; yerler 1108. karenin pozunda verilir (ölçüm: kure4.py)
 const KD=2616.4,KY4=970,ek=(x,y,z)=>{const q=KD/(KD-z);return[960+x*q,540+y*q,q];};o.KD=KD;
 for(const s of SEC){let z=850;let X,Y;for(let i=0;i<30;i++){const q=KD/(KD-z);X=(s.x-960)/q;Y=(s.y-540)/q;z=Math.sqrt(Math.max(0,KY4*KY4-X*X-Y*Y));}o.b.push({e:kart(s.ad),P:[X,Y,z],sec:s});}
 let ix=3;const NK=74,al=Math.PI*(3-Math.sqrt(5));for(let i=0;i<NK;i++){const y=1-(i+.5)*2/NK,t=i*al,rr=Math.sqrt(1-y*y);const j=()=> (r()-.5)*.20;let p=[rr*Math.cos(t)+j(),y+j(),rr*Math.sin(t)+j()];const n=Math.hypot(...p);p=p.map(v=>v/n*KY4*(.97+.06*r()));
  const[sx,sy,q]=ek(...p);if(p[2]>0&&Math.abs(sx-960)<520&&Math.abs(sy-545)<215)continue;if(o.b.some(b=>Math.hypot(b.P[0]-p[0],b.P[1]-p[1],b.P[2]-p[2])<(b.sec?300:190)))continue;
  if(p[2]>0&&SEC.some(s=>Math.abs(s.x-sx)<290&&Math.abs(s.y-sy)<125))continue;o.b.push({e:kart(S5L[ix++%S5L.length]),P:p});}
 o.b.forEach(b=>{b.f=r()*6.28;if(b.sec){b.nk=h('div.a',b.e,'',{right:'16px',top:'14px',width:'26px',height:'26px',borderRadius:'50%',background:'radial-gradient(circle,#E9FF5A 0,#C9F51E 42%,rgba(200,245,40,.0) 100%)',boxShadow:'0 0 18px 8px rgba(205,250,40,.65)'});}});
 return o;},
ciz(f,o){zeminCiz(o.z,f);
 // sahne kartı
 const w=f<730?2100:kf(f,[[727,2130],[729.4,2008,E.lin],[784.6,1317.3,[.20,.56,.38,1.0]]]);let kw=f<=770?w:kf(f,[[769.5,1331],[846,1681.5,[.57,-.05,.30,.90]]]);kw=f>852?kf(f,[[852.5,1682],[868.8,1212,[.55,.1,.75,.55]],[884,430,[.3,.3,.7,.72]],[892,154,E.lin],[898,20,E.lin]]):kw;
 const kv=f<898;O(o.kr,kv?kf(f,[[879,1],[896,0,E.lin]]):0);if(kv){const hh=kw*.5625;const R=kf(f,[[727,0],[733,92,E.lin],[784,72],[846,92],[868,44,E.lin],[884,24,E.lin]]);Object.assign(o.kr.style,{left:960-kw/2+'px',top:540-hh/2+'px',width:kw+'px',height:hh+'px',borderRadius:R+'px'});{const iw=kw>1920?1920:kw;Object.assign(o.im.style,kw>1920?{inset:'auto',left:(kw-iw)/2+'px',top:(kw-iw)*.28125+'px',width:'1920px',height:'1080px'}:{inset:'0',left:'0px',top:'0px',width:'100%',height:'100%'});}resim(o.im,plaka('s03',Math.min(f,904)));}
 // logo
 const lw=KW(f)*(f<764?kf(f,[[734,1],[764,CK,E.sin]]):CK);const lx=960+(f>962?sal(f-962,900,6):0);o.L.koy(lx,KY(f),lw,f<728?kf(f,[[722,0],[725.7,1,E.sin]]):1,kf(f,[[722,150],[725.5,62,E.lin],[728,26,E.lin],[733,8,E.lin],[739,0,E.lin]]));
 if(f<766){const p=kf(f,[[727,-.30],[732,.16,E.lin],[738,.55,E.lin],[746,.93,E.lin],[752,1.2,E.lin],[759,1.6,E.lin]]);const q=v=>1-(p-v);// gradyan sola doğru beyaza döner
   o.L.renk([[kl(.10-p*.0+(-p*.62+.45)),'#F23CFF'],[kl(.42-p*.62+.36),'#FF9BE4'],[kl(.60-p*.62+.36),'#FFF6B0'],[kl(.74-p*.62+.36),'#fff']],0,-757,2700,420);}
 else if(f<864)o.L.renk([[0,'#fff'],[1,'#fff']]);
 else if(f<926){// beyaz -> pembe, sağdan sola
   const p=kf(f,[[862,-.2],[868,.10,E.lin],[880,.72,E.lin],[894,1.2,E.sin]]);const c=kf(f,[[886,[242,60,255]],[912,[241,26,178],E.sin]]).map(Math.round);const op=kf(f,[[872,1],[888,1]]);o.L.renk([[kl(1-p-.18),'#fff'],[kl(1-p+.02),'#FBD0F4'],[kl(1-p+.26),`rgb(${c})`],[1,`rgb(${c})`]],0,-600,3500,-160);}
 else o.L.renk(PEMBE_L);
 o.lg.style.filter=f>=900?'drop-shadow(0 10px 9px rgba(214,20,150,.20))':'none';
 o.L.kesik(f<777?0:kf(f,[[777,.12],[785,1,E.sin]]));
 // ışın (46.8 derece)
 const iv=f>=767&&f<793;O(o.isin,iv?kf(f,[[782,1],[792,0,E.sin]]):0);if(iv){const A=46.8*Math.PI/180;const bas=[1455,0];const boy=kf(f,[[767,60],[770,250,E.lin],[774,850,E.lin],[778,1180,E.lin],[782,1376,E.lin],[786,1500,E.lin]])*1.02;o.isin.style.width=boy+'px';o.isin.style.transformOrigin='100% 50%';T(o.isin,{x:bas[0]-boy+28,y:bas[1]-34,rz:-46.8,sy:kf(f,[[782,1],[792,.25,E.lin]])});}
 // banka kartı
 const cv=f>=764&&f<799;O(o.kart,cv?1:0);if(cv){const p=orn({763:[1660,-190],766:[1500,20],770:[1206,300],774:[1088,440],778:[1014,520],782:[985,549],786:[968,570],790:[888,648],794:[726,786],797:[540,960],800:[330,1170]})(f);T(o.kart,{x:p[0],y:p[1]});T(o.kc,{});const kd={rx:kf(f,[[764,-48],[771,-58,E.lin],[776,-112,E.lin],[783,-122,[.3,.6,.7,.5]],[788,-302,[.6,0,.4,1]],[798,-318,E.lin]]),ry:kf(f,[[764,18],[782,-6,E.sin],[798,-22,E.sin]]),s:kf(f,[[764,1.12],[778,.90,E.sin],[798,1.18,E.sin]])};o.kc.style.transform=`rotateZ(-46.8deg) rotateX(${n4(kd.rx)}deg) rotateY(${n4(kd.ry)}deg) scale(${n4(kd.s)})`;B(o.kart,Math.max(kf(f,[[765,9],[771,2.5,E.lin],[775,0,E.lin]]),kf(f,[[788,0],[792,2,E.lin],[798,10,E.lin]])));}
 // karolar + ikonlar
 S4T.forEach((t,i)=>{const q=o.t[i];const g=S4K(f);const v=f>=796;const cik=kf(f,[[871,1],[882,0,E.sin]]);
  const sx=960+(t.x-960)*g,sy=540+(t.y-540)*g;const ip=S4I[i](f);const dr=f>=858?kf(f,[[858,0],[874,1,E.sin]]):0;const kx0=sx,ky0=sy-t.w*.165*g;const px=f<864?mix(kx0,ip[0],kf(f,[[850,0],[864,1,E.sin]])):ip[0],py=f<864?mix(ky0,ip[1],kf(f,[[850,0],[864,1,E.sin]])):ip[1];
  const tx=f<850?sx:px,ty=f<850?sy:py+t.w*.165;const dz=t.rz*(.55+.45*g)+sal(f,260,.8,i);
  const son=kf(f,[[884,0],[900,1,E.sin]]);
  if(f<884){T(q.e,{x:tx,y:ty+sal(f,220,3,i*1.7),s:Math.max(.001,g),rz:dz,rx:0,o:v?1:0});O(q.c._g,cik);O(q.c._k,cik);O(q.y,kf(f,[[866,1],[878,0,E.sin]]));q.c._g.style.background=`rgba(255,250,254,${n4(.05+.55*kf(f,[[867,0],[877,1]]))})`;}else O(q.e,0);
  // ikon: karodayken karo boyuna oranlı
  const s0=t.w*.335/t.kp*g;const s=f<864?s0:mix(t.w*.335/t.kp,1,kf(f,[[868,0],[908,1,E.sin]]));const iv=f>=796;
  const ck=[960,961,962,964,966][[0,3,1,4,2][i]]+[0,3,1,4,2][i]*1.5;const cs=kf(f,[[ck,1],[ck+13,0,[.5,0,.8,.55]]]);
  T(q.kw,{x:px,y:py+(1-dr)*sal(f,220,3,i*1.7),rz:dz*(1-son),s:Math.max(.0001,s*cs),o:iv&&cs>.002?Math.min(1,(f-795)/3):0});});
 // kelimeler
 const wt=[870,881,890,898,904,917];O(o.cu,f>=870&&f<1000?1:0);if(f>=870&&f<1000)o.kl.forEach((s,i)=>{const g=pr(f,wt[i],wt[i]+27,[.3,.3,.45,1]),y=26*(1-pr(f,wt[i],wt[i]+24,[.2,.55,.35,1]));const dal=-11*Math.sin(Math.PI*kl((f-944-(5-i)*3.2)/30))*(f<985?1:0);const ce=964+(5-i)*3.8;const c=kf(f,[[ce,0],[ce+11,1,[.4,0,.8,.7]]]);T(s,{y:y+dal+c*46,o:g*(1-c)});});
 // --- logo bulutu
 const bv=f>=960;O(o.ark,bv?1:0);if(!bv)return;
 const fi=Math.round(kl(f-KR4.a,0,KR4.M.length-1)),M=KR4.M[fi],kz=f>1160?Math.pow(KW(f)/KW(1160),1.15):1,Dz=o.KD/KR4.s[fi]/kz;const dn=kf(f,[[1036,0],[1064,1,E.sin]]);
 if(!o.dog){const G=orn({0:957,.07:963,.15:972,.24:981,.38:988,.62:996,.85:1003,1:1009});const pu=b=>{let v=((Math.sin(b.f*91.7+b.P[0])*4375.5)%1+1)%1;if(b.sec)v+=.5;if(b.P[2]>300)v=.45+.55*v;return v;};[...o.b].sort((a,c)=>pu(a)-pu(c)).forEach((b,i,L)=>b.dg=G(i/(L.length-1)));o.dog=1;}
 for(const b of o.b){const dg=f>=1024?1:kl((f-b.dg)/8);const p=b.P,qx=M[0]*p[0]+M[1]*p[1]+M[2]*p[2],qy=M[3]*p[0]+M[4]*p[1]+M[5]*p[2],qz=M[6]*p[0]+M[7]*p[1]+M[8]*p[2];const dz=Dz-qz;if(dg<=0||dz<420){O(b.e,0);continue;}
  const ps=o.KD/dz,s=ps*.665*(.72+.28*dg);const x=960+qx*ps+sal(f,520,3,b.f),y=540+qy*ps+sal(f,430,3,b.f*2);if(Math.abs(x-960)>1000+190*s||Math.abs(y-540)>580+90*s){O(b.e,0);continue;}
  let bl=0;if(b.sec)bl=0;else{const ds=Math.abs(1/s-1.25);const kn=Math.hypot((x-960)/960,(y-540)/540);bl=dn*Math.max(0,(ds*2.2+Math.pow(kn,2.2)*6.2-2.2))*(.7+.3*s)*Math.min(1,s*1.5);bl+=kl((1.9-1/s*0-s*0-1.9)*0);if(s>2.1)bl+=(s-2.1)*2;}
  let sc=s,ek=0;if(b.sec){const t=b.sec.t;ek=pr(f,t,t+18,[.25,.6,.3,1]);sc=s*(1+.055*kf(f,[[t,0],[t+9,1.25,[.3,0,.4,1]],[t+24,1,E.sin]]));const al=kf(f,[[t+2,0],[t+20,1,E.sin]])*(1+.12*Math.sin((f-t)*.11));b.e.style.boxShadow=`0 10px 26px rgba(190,60,150,.10),inset 0 0 0 ${n4(1.5+1.7*al)}px rgba(${al>.05?'246,66,180':'255,255,255'},${n4(.35+.6*al)}),0 0 ${n4(34*al)}px ${n4(5*al)}px rgba(243,40,170,${n4(.52*al)})`;T(b.nk,{s:kf(f,[[t+1,0],[t+12,1.25,[.2,.6,.4,1]],[t+22,1,E.sin]])});}
  const on=qz>0,kb=on?o.on:o.ark;if(b._p!==kb){kb.appendChild(b.e);b._p=kb;}
  b.e.style.zIndex=Math.round(s*1000);T(b.e,{x,y,s:sc,o:dg*(b.sec?1:1-.42*dn*kl(bl/7))});B(b.e,bl/ sc);}
}});
