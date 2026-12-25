"""Hacimsel bulut denizi (moderngl, ekran dışı). sahne fonksiyonları kare no -> uniform sözlüğü."""
import moderngl,numpy as np,cv2,time,os
ctx=None
VS="#version 430\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}"
NOISE="""#version 430
layout(local_size_x=8,local_size_y=8,local_size_z=8) in; layout(rgba8,binding=0) uniform image3D o; uniform int N; uniform int mode;
vec3 h3(ivec3 q,int m){q=(q%m+m)%m; uvec3 v=uvec3(q)*uvec3(1597334673u,3812015801u,2798796415u); uint n=(v.x^v.y^v.z)*1597334673u; uvec3 r=n*uvec3(1597334673u,3812015801u,2798796415u); return vec3(r)/float(0xffffffffu);}
float wor(vec3 p,int f){p*=float(f); ivec3 i=ivec3(floor(p)); vec3 u=fract(p); float d=1e9; for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){ivec3 g=ivec3(x,y,z); vec3 r=vec3(g)+h3(i+g,f)-u; d=min(d,dot(r,r));} return 1.-clamp(sqrt(d),0.,1.);}
float per(vec3 p,int f){p*=float(f); ivec3 i=ivec3(floor(p)); vec3 u=fract(p),w=u*u*u*(u*(u*6.-15.)+10.); float s=0.; for(int k=0;k<8;k++){ivec3 g=ivec3(k&1,(k>>1)&1,k>>2); vec3 r=h3(i+g,f)*2.-1.; vec3 a=mix(1.-w,w,vec3(g)); s+=a.x*a.y*a.z*dot(normalize(r),u-vec3(g));} return s;}
float wf(vec3 p,int f){return wor(p,f)*.625+wor(p,f*2)*.25+wor(p,f*4)*.125;}
float pf(vec3 p,int f){float a=.5,s=0.; for(int i=0;i<6;i++){s+=a*per(p,f);f*=2;a*=.55;} return s;}
void main(){vec3 p=(vec3(gl_GlobalInvocationID)+.5)/float(N); vec4 c;
 if(mode==0){float n=clamp(pf(p,4)*1.1+.55,0.,1.); float w=wf(p,4); c=vec4(clamp(n+w*(1.-n)*.75-.12,0.,1.),wf(p,6),wf(p,12),wor(p,3));}
 else c=vec4(wf(p,4),wf(p,8),pf(p,5)+.5,pf(p,9)+.5);
 imageStore(o,ivec3(gl_GlobalInvocationID),c);}"""
FS=open(os.path.join(os.path.dirname(__file__),'bulut.glsl'),encoding='utf8').read()
class Bulut:
    def __init__(s,W=1920,H=1080):
        s.c=c=moderngl.create_standalone_context(require=430); s.W,s.H=W,H
        s.t=[]
        for m,N in ((0,128),(1,64)):
            f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','varlik',f'gurultu{m}.npy')
            if not os.path.exists(f):
                cs=c.compute_shader(NOISE); t=c.texture3d((N,N,N),4,bytes(N**3*4)); t.bind_to_image(0,read=False,write=True); cs['N']=N; cs['mode']=m; cs.run(N//8,N//8,N//8); c.finish(); np.save(f,np.frombuffer(t.read(),'u1').reshape(N,N,N,4))
            t=c.texture3d((N,N,N),4,np.load(f).tobytes()); t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); s.t.append(t)
        s.p=c.program(vertex_shader=VS,fragment_shader=FS); s.v=c.vertex_array(s.p,[(c.buffer(np.array([-1,-1,1,-1,-1,1,1,1],'f4').tobytes()),'2f','p')])
        s.vars={k:s.p[k].value for k in s.p if isinstance(s.p[k],moderngl.Uniform) and k not in ('B','Bi')}; s.tex=c.texture((W,H),4,dtype='f2'); s.fb=c.framebuffer([s.tex]); s.bal=c.texture((8,8),4,bytes(256)); s.bal_key=None
    def balon(s,img,key):
        if s.bal_key==key: return
        s.bal_key=key; s.bal.release(); s.bal=s.c.texture((img.shape[1],img.shape[0]),4,img[::-1].tobytes(),dtype='f1' if img.dtype==np.uint8 else 'f2'); s.bal.build_mipmaps(); s.bal.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); s.bal.repeat_x=s.bal.repeat_y=False
    def kare(s,**u):
        s.t[0].use(0); s.t[1].use(1); s.bal.use(2)
        for k,v in dict(dict(s.vars,tN=0,tD=1,tB=2,res=(s.W,s.H)),**u).items():
            if k in s.p: 
                if isinstance(v,(np.ndarray,list)) : s.p[k].write(np.array(v,'f4').tobytes())
                else: s.p[k].value=v
        s.fb.use(); T=6
        for i in range(T):
            for j in range(T//2):
                s.fb.scissor=(j*s.W//(T//2),i*s.H//T,s.W//(T//2)+1,s.H//T+1); s.v.render(moderngl.TRIANGLE_STRIP); s.c.finish()
        s.fb.scissor=None
        a=np.frombuffer(s.tex.read(),'f2').reshape(s.H,s.W,4)[::-1,:,:].astype('f4'); return a
def yaz(a,yol,rng=np.random.default_rng(1)):
    b=np.clip(a[...,:3]*255+rng.random(a.shape[:2])[...,None]-.5,0,255).astype('u1')[...,::-1]; cv2.imwrite(yol,b,[cv2.IMWRITE_JPEG_QUALITY,96])
