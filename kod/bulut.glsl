#version 430
in vec2 uv; out vec4 O;
uniform sampler3D tN,tD; uniform sampler2D tB; uniform vec2 res;
uniform float zaman=0., pitch=-.055, yaw=0., fov=1.02, dark=0., expo=1.;
uniform vec3 cam=vec3(0,3.6,0);
uniform int adim=110;
uniform int nB=0; uniform vec4 B[24]; // xyz konum, w yükseklik
uniform vec4 Bi[24]; // x eğim, y parlama, z atlas kare, w opaklık
uniform vec2 atlas=vec2(1,1); uniform float oran=1.; // atlas ızgarası, w/h
const vec3 SUN=normalize(vec3(.62,.085,1.));
float hash(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z);}
float fb2(vec2 p){float s=0.,a=.5; for(int i=0;i<6;i++){s+=a*textureLod(tD,vec3(p,.13+.17*float(i)),0.).z; p=p*2.03+vec2(.13,.37); a*=.5;} return s;}
vec3 sky(vec3 d){
 float h=max(d.y,0.); float az=dot(normalize(d.xz),normalize(SUN.xz));
 vec3 c=mix(vec3(.96,.55,.42),vec3(.93,.44,.45),smoothstep(0.,.14,h)); c=mix(c,vec3(.80,.44,.52),smoothstep(.12,.36,h)); c=mix(c,vec3(.62,.44,.56),smoothstep(.30,.62,h));
 c+=vec3(1.,.66,.34)*exp(-h*13.)*pow(max(az,0.),12.)*.46*smoothstep(-.02,.05,h); c+=vec3(.95,.40,.25)*exp(-h*6.)*pow(max(az,0.),4.)*.12;
 vec2 p=d.xz/(d.y+.13); p=p*vec2(.050,.085)+vec2(zaman*.0006,0.); p+=.13*(vec2(fb2(p*1.3),fb2(p*1.3+3.1))-.5);
 float n=fb2(p*vec2(.9,1.6)); float m=smoothstep(.44,.58,n); float n2=fb2(p*vec2(3.1,5.2)+1.7); float str=smoothstep(.44,.62,n2); float n3=fb2(p*vec2(7.,13.)+4.2);
 vec3 lit=mix(vec3(1.,.60,.50),vec3(.96,.58,.60),smoothstep(.05,.45,h)), shd=mix(vec3(.74,.34,.42),vec3(.50,.37,.50),smoothstep(.04,.40,h));
 float v=smoothstep(0.02,.12,h); c=mix(c,shd,m*(.55+.45*smoothstep(.4,.6,n3))*.85*v); c=mix(c,lit,str*(.30+.55*(1.-m))*(.6+.6*smoothstep(.42,.6,n3))*v*.8);
 c=mix(c,vec3(1.,.76,.52),smoothstep(.47,.60,fb2(p*vec2(1.5,7.)+5.))*exp(-h*7.5)*.75*v*pow(max(az,0.),3.));
 float lu=dot(c,vec3(.35,.45,.2)); c=mix(vec3(lu)*vec3(1.02,.96,1.06),c,.90); c+=(fb2(p*vec2(2.2,4.4)+9.)-.5)*.34*v*vec3(1.,.8,.85); return c;}
uniform float sert=26., ofs=3.7;
uniform vec4 pufk=vec4(0,0,0,0); // x,z,yarıçap,güç
uniform vec4 puf[24]; uniform int nP=0; // x,y,z,r
uniform float yuz=1.15; uniform float det1=.20,det2=.115,det3=.085,sig=22.;
float tops(vec2 p){ p+=ofs; float a=textureLod(tN,vec3(p*.0231+.31,.27),0.).x, b=textureLod(tN,vec3(p*.071+.13,.61),0.).x; return .42+2.6*smoothstep(.42,.90,a)*(.25+1.0*b*b); }
float dens(vec3 p,int det,float lod){
 if(p.y>2.6) return 0.; float T=tops(p.xz); float h=p.y/T; if(h>1.2&&(nP==0||distance(p.xz,pufk.xy)>pufk.z)) return 0.;
 vec3 q=p+vec3(ofs)+vec3(zaman*.012,-zaman*.006,zaman*.004);
 vec4 n=textureLod(tN,q*vec3(.137,.150,.137),lod); float base=n.x*.42+n.y*.38+n.z*.20;
 float d=base-(.12+.68*smoothstep(.05,1.10,h)); 
 float d0=(.06-p.y)*1.6;
 if(nP>0&&distance(p.xz,pufk.xy)<pufk.z){ float m=1e9; for(int i=0;i<nP;i++){ m=min(m,(distance(p,puf[i].xyz)-puf[i].w)/max(puf[i].w,.05)); } vec4 n1=textureLod(tD,p*.55+zaman*.02,0.),n2=textureLod(tD,p*1.35-zaman*.03,0.); m+=(.62-n1.x)*1.25+(.6-n2.x)*.55; d=max(d,min(.30,.16-m*.62)*pufk.w); }
 if(max(d,d0)<=0.) return 0.;
 if(det>0){float k=1.-smoothstep(.05,.42,d);
  vec3 w=q+.16*(textureLod(tD,q*.23,0.).zwz-.5);
  vec4 e=textureLod(tD,w*.43+vec3(0,-zaman*.008,0),lod*.6); float g=1.-e.x; d-=g*g*det1*1.5*k;
  if(det>1){ vec4 e1=textureLod(tD,w*1.07+.4,lod*.7); g=1.-e1.x; d-=g*g*det2*1.5*k; vec4 e2=textureLod(tD,w*2.6+.7,lod); g=1.-e2.x; d-=g*g*det3*1.5*k; }}
 return clamp(max(d,d0)*sert,0.,2.);}
float shad(vec3 p,float lod){float s=0.,t=.018; for(int i=0;i<9;i++){s+=dens(p+SUN*t+vec3(0,.16*t,0),i<5?2:1,lod)*t*.6; t*=1.68;} return s;}
vec4 bal(int i,vec3 ro,vec3 rd,out float t){ vec4 b=B[i],k=Bi[i]; vec3 f=normalize(vec3(sin(yaw),0,cos(yaw))), r=vec3(f.z,0,-f.x); t=dot(b.xyz-ro,f)/dot(rd,f); if(t<0.) return vec4(0);
 vec3 q=ro+rd*t-b.xyz; vec2 s=vec2(dot(q,r),q.y); float c=cos(k.x),n=sin(k.x); s=mat2(c,n,-n,c)*s; vec2 u=vec2(s.x/(b.w*oran),s.y/b.w)+.5; if(any(lessThan(u,vec2(0.002)))||any(greaterThan(u,vec2(.998)))) return vec4(0);
 float id=k.z; vec2 a=vec2(mod(id,atlas.x),atlas.y-1.-floor(id/atlas.x)); vec4 c4=texture(tB,(a+u)/atlas); return c4*k.w;}
vec3 isikk(int b){vec3 l=B[b].xyz-vec3(0,B[b].w*.36,0); l.y=max(l.y,yuz); return l;}
void main(){
 vec2 s=(gl_FragCoord.xy-.5*res)/res.y*fov; float cp=cos(pitch),sp=sin(pitch),cy=cos(yaw),sy=sin(yaw);
 vec3 rd=normalize(vec3(s,1.)); rd=vec3(rd.x,rd.y*cp+rd.z*sp,-rd.y*sp+rd.z*cp); rd=vec3(rd.x*cy+rd.z*sy,rd.y,-rd.x*sy+rd.z*cy);
 vec3 bg=sky(rd); vec3 col=vec3(0); float T=1.;
 // balonları uzaklığa göre sırala
 float bt[24]; vec4 bc[24]; int n=0; for(int i=0;i<nB;i++){float t; vec4 c=bal(i,cam,rd,t); if(c.a>.003){bt[n]=t;bc[n]=c;n++;}}
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(bt[j]<bt[i]){float a=bt[i];bt[i]=bt[j];bt[j]=a;vec4 c=bc[i];bc[i]=bc[j];bc[j]=c;}
 int k=0; float mu=dot(rd,SUN); float ph=.55+.9*pow(max(mu,0.),6.)+.35*pow(max(mu,0.),40.);
 float t0=0.,t1=300.; if(cam.y>2.6){ if(rd.y>=-.0005) t0=1e9; else t0=(2.6-cam.y)/rd.y; } if(rd.y<0.) t1=min(t1,(-.25-cam.y)/rd.y); else if(cam.y<2.6) t1=min(t1,(2.6-cam.y)/max(rd.y,1e-3));
 float j=hash(gl_FragCoord.xy+fract(zaman)*61.);
 if(t0<t1){
  float t=t0; float g=max(.028,(t1-t0)/float(adim)*.35); t+=g*j; float zero=0.;
  for(int i=0;i<900&&t<t1&&T>.012;i++){
   while(k<n&&bt[k]<t){col+=T*bc[k].rgb; T*=1.-bc[k].a; k++;}
   vec3 p=cam+rd*t; float lod=clamp(log2(t*.045),0.,3.); float st=max(.010,t*.0034);
   float d=dens(p,t<50.?2:1,lod);
   if(d>0.){
    float sh=shad(p,lod); float hh=clamp(p.y/1.7,0.,1.); float be=exp(-sh*2.6)*.80+exp(-sh*.55)*.24; float pw=1.-exp(-d*1.1);
    float up=dens(p+vec3(0,.16,0),1,lod)*.16+dens(p+vec3(0,.45,0),1,lod)*.4; float ao=exp(-up*.75);
    vec3 L=vec3(.88,.42,.38)*be*ph*1.05*mix(.7,1.,pw)+mix(vec3(.088,.078,.122),vec3(.345,.275,.355),ao*(.30+.70*hh))*.95;
    L=mix(L,vec3(dot(L,vec3(.35,.45,.2)))*vec3(1.0,.93,1.10),.34);
    L=mix(L,L*vec3(.56,.74,.94)+vec3(.0,.008,.02),dark);
    for(int b=0;b<nB;b++) if(Bi[b].y>.001){ vec3 q=p-isikk(b); float r2=dot(q,q)/(B[b].w*B[b].w); L+=vec3(1.6,.62,.20)*Bi[b].y*(1.2/(1.+r2*60.)*exp(-r2*3.)*(.35+.65*exp(-d*1.2)));}
    float a=1.-exp(-d*st*sig); float fg=(1.-exp(-pow(t*.0125,1.35))); vec3 hz=mix(vec3(.62,.36,.42),vec3(.90,.50,.42),pow(max(dot(normalize(rd.xz),normalize(SUN.xz)),0.),10.)); L=mix(L,hz,fg);
    col+=T*a*L; T*=1.-a; t+=st; }
   else t+=st*1.55;
  }}
 while(k<n){col+=T*bc[k].rgb; T*=1.-bc[k].a; k++;}
 if(rd.y<0.2){vec3 hz=mix(vec3(.62,.36,.42),vec3(.90,.50,.42),pow(max(dot(normalize(rd.xz),normalize(SUN.xz)),0.),10.)); bg=mix(bg,hz,.9*exp(-max(rd.y,0.)*70.)*(1.-.0*rd.x));}
 col+=T*bg*mix(vec3(1),vec3(.84,.86,.99),dark*smoothstep(.0,.5,rd.y+.12)); col*=expo;
 { float lu=dot(col,vec3(.35,.45,.2)); vec3 dk=mix(vec3(lu),col,.80)*mix(vec3(.80,.90,1.02),vec3(1.02,.98,.94),smoothstep(.25,.75,lu)); dk=mix(dk,dk*vec3(.70,.86,1.05),smoothstep(.12,.42,rd.y)); col=mix(col,dk,dark); }
 for(int b=0;b<nB;b++) if(Bi[b].y>.001){ vec3 q=normalize(isikk(b)-cam); float a=acos(clamp(dot(q,rd),-1.,1.))*length(B[b].xyz-cam)/B[b].w; col+=vec3(1.,.52,.2)*Bi[b].y*(.30*exp(-a*a*18.)+.10*exp(-a*3.2)); }
 col=mix(col,smoothstep(0.,1.,col),.28); vec2 v=uv-.5; col*=1.-dot(v,v)*.32;
 O=vec4(col,1.);}
