# 8. sahne için hacimsel bulut: saydam katman verir (r,g,b ham, alfa)
import bulut
from bulut import *
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bulut.glsl'),encoding='utf8').read()
src=src.replace("const vec3 SUN=normalize(vec3(.62,.085,1.));","uniform vec3 SUNd=vec3(.62,.085,1.);\n#define SUN normalize(SUNd)\nuniform float yk=1.,tav=2.6,ayr=0.,sisk=1.,taban=1.,uzk=300.,altT=.42;")
src=src.replace("return .42+2.6*smoothstep(.42,.90,a)*(.25+1.0*b*b); }","return altT+yk*2.6*smoothstep(.42-ayr,.90-ayr,a)*(.25+1.0*b*b); }")
src=src.replace("2.6-cam.y","tav-cam.y").replace("cam.y>2.6","cam.y>tav").replace("cam.y<2.6","cam.y<tav").replace("p.y>2.6","p.y>tav").replace("t1=300.","t1=uzk").replace("pow(t*.0125,1.35)","pow(t*.0125*sisk,1.35)").replace("float d0=(.06-p.y)*1.6;","float d0=(.06-p.y)*1.6-(1.-taban)*9.;")
src=src.replace("uniform float zaman=0.","uniform mat3 Mk=mat3(1.); uniform int mk=0; uniform float yak=0.;\nuniform float zaman=0.").replace(" vec3 bg=sky(rd);"," if(mk>0) rd=normalize(Mk*vec3(s,1.)); vec3 bg=vec3(0);").replace("float h=p.y/T;","if(taban<.5&&T<altT+.16) return 0.; float h=p.y/T;").replace("if(t0<t1){","t0=max(t0,yak); if(t0<t1){").replace("float a=1.-exp(-d*st*sig);","float a=1.-exp(-d*st*sig*(taban<.5?1.-smoothstep(uzk*.45,uzk,t):1.));")
i=src.index(" if(rd.y<0.2){vec3 hz"); src=src[:i]+" O=vec4(col,1.-T);}\n"
bulut.FS=src
