# blender -b -P brulor.py -- <çıkış> <gecis: sicak|alev|buz|zaman> <w> <h> <örnek>
import bpy,sys,math,random
from mathutils import Vector,noise
a=sys.argv[sys.argv.index('--')+1:]; OUT,G,RW,RH,SMP=a[0],a[1],int(a[2]),int(a[3]),int(a[4]); BUZ=G in('buz','zaman')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R=math.radians; random.seed(5)
def srgb(h): c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return [((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in c]+[1]
def pbr(n): m=bpy.data.materials.new(n); m.use_nodes=True; return m,next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),m.node_tree
def metal(n,col,ro,kir=.25,bump=.03,sc_=6,heat=None):
    m,b,t=pbr(n); N=t.nodes; L=t.links; tc=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=sc_; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.68; L.new(tc.outputs['Object'],no.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[1].position=.68; d=[c*(1-kir*2.4) if i<3 else 1 for i,c in enumerate(col)]; e[0].color=[max(.004,x) for x in d[:3]]+[1]; e[1].color=col; L.new(no.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=ro+.22; mr.inputs[4].default_value=max(.05,ro-.12); L.new(no.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],b.inputs['Roughness']); b.inputs['Metallic'].default_value=1
    bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=bump; L.new(no.outputs[0],bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal']); return m
celik=metal('celik',(.72,.68,.68,1),.26); koyu=metal('koyu',(.21,.165,.16,1),.38,.3); bakir=metal('bakir',(.80,.40,.22,1),.27,.28); pirinc=metal('pirinc',(.86,.62,.28,1),.24,.2); parlak=metal('parlak',(.90,.88,.90,1),.12,.06,.004)
siyah,b,_=pbr('siyah'); b.inputs['Base Color'].default_value=(.022,.017,.02,1); b.inputs['Roughness'].default_value=.48
kirmizi,b,_=pbr('kirmizi'); b.inputs['Base Color'].default_value=srgb('E0128A'); b.inputs['Roughness'].default_value=.3
deri,b,t=pbr('deri'); b.inputs['Roughness'].default_value=.5; b.inputs['Base Color'].default_value=srgb('7A2F2B')
OB=[]
def al(o,m): 
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    OB.append(o); return o
def sil(p,r,d,m,v=48,rot=None,bev=.02):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,vertices=v,location=p,rotation=rot or (0,0,0)); o=bpy.context.object
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=4; q.limit_method='ANGLE'
    return al(o,m)
def tor(p,R1,r,m,rot=None): bpy.ops.mesh.primitive_torus_add(major_radius=R1,minor_radius=r,major_segments=96,minor_segments=20,location=p,rotation=rot or (0,0,0)); return al(bpy.context.object,m)
def boru(P,r,m,res=10):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=res; s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.order_u=4; s.use_endpoint_u=True
    for q,p in zip(s.points,P): q.co=(*p,1)
    o=bpy.data.objects.new('b',c); sc.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.select_set(False); return al(o,m)
def somun(p,r,h,m,rot=None): return sil(p,r,h,m,6,rot,.012)
def tel(p,q,r,m): d=Vector(q)-Vector(p); o=sil((Vector(p)+Vector(q))/2,r,d.length,m,16,None,0); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
# --- brülör: üstü açık koni bobin
def brulor(x,y,s=1.,don=0):
    n=11
    for i in range(n): # sarmal bobin
        u=i/(n-1); r=(.60+.24*u)*s; z=(-.10+1.16*u)*s; tor((x,y,z),r,.064*s,bakir if i in(n-1,n-2) else koyu if i%4==3 else bakir if x==0 and i<2 else celik,(R(1.6),0,R(33*i)))
    for th in range(6): # dikey tutucu
        q=2*math.pi*th/6+don; c,sn=math.cos(q),math.sin(q); tel((x+.64*s*c,y+.64*s*sn,-.22*s),(x+.895*s*c,y+.895*s*sn,1.14*s),.030*s,parlak); somun((x+.90*s*c,y+.90*s*sn,1.10*s),.052*s,.05*s,pirinc,(R(90),0,q+R(90)))
    sil((x,y,-.26*s),.60*s,.12*s,koyu); tor((x,y,-.20*s),.60*s,.035*s,parlak); sil((x,y,-.40*s),.40*s,.20*s,celik); 
    for th in range(12): q=2*math.pi*th/12; somun((x+.50*s*math.cos(q),y+.50*s*math.sin(q),-.335*s),.034*s,.05*s,pirinc)
    for th in range(16): q=2*math.pi*th/16; sil((x+.33*s*math.cos(q),y+.33*s*math.sin(q),.02),.028*s,.20*s,pirinc,16)
    tor((x,y,-.08*s),.33*s,.045*s,pirinc)
    sil((x,y,-.62*s),.20*s,.30*s,pirinc,40); somun((x,y,-.56*s),.27*s,.10*s,celik); somun((x,y,-.80*s),.24*s,.10*s,celik); tor((x,y,-.68*s),.205*s,.022*s,koyu)
    # yan vana + kol
    sil((x+.02,y-.36*s,-.62*s),.088*s,.42*s,pirinc,32,(R(90),0,0)); somun((x+.02,y-.52*s,-.62*s),.125*s,.09*s,celik,(R(90),0,0)); sil((x+.02,y-.64*s,-.62*s),.16*s,.055*s,kirmizi,40,(R(90),0,0)); sil((x+.02,y-.69*s,-.62*s),.05*s,.07*s,parlak,20,(R(90),0,0))
    for th in range(8): q=2*math.pi*th/8; sil((x+.02+.145*s*math.cos(q),y-.64*s,-.62*s+.145*s*math.sin(q)),.028*s,.06*s,kirmizi,12,(R(90),0,0))
    # ince yakıt boruları
    for k in(-1,1): boru([(x+k*.12,y-.12,-.75),(x+k*.42,y-.35,-.70),(x+k*.74*s,y-.42,-.36),(x+k*.80*s,y-.44,.10),(x+k*.74*s,y-.42,.42)],.026,bakir)
    sil((x+.34*s,y-.50*s,-.50*s),.13*s,.06*s,parlak,40,(R(90),0,R(8))); tor((x+.34*s,y-.535*s,-.50*s),.13*s,.018*s,koyu,(R(90),0,R(8)))
brulor(-2.18,.12,1.0,.2); brulor(0,-.32,1.10,.5); brulor(2.18,.12,1.0,.8)
# --- taşıyıcı çerçeve
Z=-.98
for y in(-.95,1.05): boru([(-3.9,y,Z),(-2,y,Z),(0,y,Z),(2,y,Z),(3.9,y,Z)],.095,parlak); 
for x in(-3.2,-1.09,1.09,3.2): tel((x,-.95,Z),(x,1.05,Z),.07,celik)
for x in(-3.2,-1.09,1.09,3.2):
    for y in(-.95,): somun((x,y,Z),.15,.16,koyu,(0,R(90),0)); tor((x-.1,y,Z),.11,.022,pirinc,(0,R(90),0)); tor((x+.1,y,Z),.11,.022,pirinc,(0,R(90),0))
for sx in(-1,1):
    boru([(sx*3.55,-.95,Z),(sx*3.50,-.98,-2.0),(sx*3.36,-1.0,-3.2),(sx*3.3,-1.0,-4.4)],.105,siyah)
    for i in range(4): tor((sx*(3.50-.03*i),-.985,-1.6-.13*i),.112,.02,parlak,(R(90) if 0 else 0,0,0))
    # halat ve karabina
    for y in(-.95,1.05): tel((sx*3.75,y,Z+.05),(sx*3.0,y*.9,3.25),.026,parlak); tor((sx*3.76,y,Z+.12),.12,.03,parlak,(R(90),0,0))
# hortumlar
for x,k in((-2.18,-1),(0,1),(0,-1),(2.18,1)):
    boru([(x+k*.10,-.38 if x==0 else .06,-.86),(x+k*.16,-.4,-1.35),(x+k*.75,-.75,-1.62),(x+k*1.15,-.9,-2.2),(x+k*1.05,-.9,-3.6)],.075,siyah,16)
    somun((x+k*.10,-.38 if x==0 else .06,-.95),.115,.12,pirinc)
# balon ağzı (üstte, alevle aydınlanan kumaş)
kum,b,t=pbr('kum'); b.inputs['Roughness'].default_value=.6; N=t.nodes; tr=N.new('ShaderNodeBsdfTranslucent'); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.5; ou=next(x for x in N if x.type=='OUTPUT_MATERIAL'); at=N.new('ShaderNodeVertexColor'); at.layer_name='renk'
for q in(b.inputs['Base Color'],tr.inputs[0]): t.links.new(at.outputs[0],q)
t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
V=[];F=[];C=[]; n1,n2=576,160; ck=[srgb('F0189E')[:3],srgb('FFF2F8')[:3],srgb('C4F23A')[:3]]
for i in range(n2+1):
    u=i/n2
    for j in range(n1):
        q=2*math.pi*j/n1; g=(j%24)/24; r=(3.9+2.9*u**1.1)*(1+.028*math.sqrt(math.sin(math.pi*g)))+.03*math.sin(u*9+j//24); z=2.98+3.4*u+.05*math.cos(q*12)*(1-u); V.append((r*math.cos(q),r*math.sin(q),z)); C.append(ck[2] if u<.05 else ck[1] if u<.075 else ck[0])
for i in range(n2):
    for j in range(n1): k=(j+1)%n1; F.append((i*n1+j,i*n1+k,(i+1)*n1+k,(i+1)*n1+j))
me=bpy.data.meshes.new('agiz'); me.from_pydata(V,[],F); me.update(); ca_=me.color_attributes.new('renk','FLOAT_COLOR','POINT'); ca_.data.foreach_set('color',[x for c in C for x in(*c,1)]); ag=bpy.data.objects.new('agiz',me); sc.collection.objects.link(ag); al(ag,kum); OB.remove(ag)
# --- buz
if BUZ:
    def buzmat(ad='kar',ort=.50,ust=.42):
        m,b,t=pbr(ad); N=t.nodes; L=t.links; tc=N.new('ShaderNodeTexCoord'); g=N.new('ShaderNodeNewGeometry')
        met=N.new('ShaderNodeBsdfPrincipled'); met.inputs['Metallic'].default_value=1; met.inputs['Base Color'].default_value=(.20,.21,.29,1); met.inputs['Roughness'].default_value=.30
        b.inputs['Roughness'].default_value=.42; b.inputs['Subsurface Weight'].default_value=.55; b.inputs['Subsurface Radius'].default_value=(.10,.14,.24); b.inputs['Subsurface Scale'].default_value=.22; b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.12
        def no(sc_,d,r=.7,src='Object'):
            n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=r
            L.new(g.outputs['Position'],n.inputs['Vector']); return n
        n1=no(2.3,12,.72); n2=no(26,8,.8); n3=no(95,3,.6); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.50,.60,.86,1); e[1].position=.55; e[1].color=(.96,.97,1,1); L.new(n2.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
        bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=1.; bu.inputs['Distance'].default_value=.022; ad_=N.new('ShaderNodeMath'); ad_.operation='ADD'; L.new(n2.outputs[0],ad_.inputs[0]); L.new(n3.outputs[0],ad_.inputs[1]); L.new(ad_.outputs[0],bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal']); L.new(bu.outputs[0],met.inputs['Normal'])
        sx=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],sx.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=ust*.5; L.new(sx.outputs[2],mu.inputs[0]); L.new(n1.outputs[0],mu.inputs[2]); m3=N.new('ShaderNodeMath'); m3.operation='MULTIPLY_ADD'; m3.inputs[1].default_value=.30; L.new(n2.outputs[0],m3.inputs[0]); L.new(mu.outputs[0],m3.inputs[2])
        mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=ort; mr.inputs[2].default_value=ort+.17; L.new(m3.outputs[0],mr.inputs[0]); mx=N.new('ShaderNodeMixShader'); L.new(mr.outputs[0],mx.inputs[0]); L.new(met.outputs[0],mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); ou=next(x for x in N if x.type=='OUTPUT_MATERIAL'); L.new(mx.outputs[0],ou.inputs[0]); return m
    kar=buzmat(); kar2=buzmat('kar2',.1,.4); ice,b,t=pbr('ice'); b.inputs['Transmission Weight'].default_value=.62; b.inputs['IOR'].default_value=1.31; b.inputs['Roughness'].default_value=.10; b.inputs['Base Color'].default_value=(.93,.96,1,1); no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=6; no.inputs['Detail'].default_value=6; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.6; bu.inputs['Distance'].default_value=.05; t.links.new(no.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal'])
    tx=bpy.data.textures.new('d','CLOUDS'); tx.noise_scale=.16; tx.noise_depth=5; tx2=bpy.data.textures.new('d2','CLOUDS'); tx2.noise_scale=.035; tx2.noise_depth=3
    for o in list(OB):
        o.data.materials.clear(); o.data.materials.append(kar); 
        for md in list(o.modifiers): o.modifiers.remove(md)
        sd=o.modifiers.new('r','SUBSURF'); sd.subdivision_type='SIMPLE'; sd.levels=sd.render_levels=(3 if len(o.data.vertices)<200 else 2 if len(o.data.vertices)<900 else 1)
        for tt,s,m_ in((tx,.034,.35),(tx2,.022,.45)): q=o.modifiers.new('k','DISPLACE'); q.texture=tt; q.texture_coords='GLOBAL'; q.strength=s; q.mid_level=m_
    def sarkit(p,L,r,k):
        n=22; V=[];F=[]; S=10; ph=random.random()*9
        for i in range(n+1):
            u=i/n; rr=r*((1-u)**.95)*(1+.22*noise.noise(Vector((ph,u*9,k)))+.05*math.sin(u*31+ph))+.0015; ox=.012*noise.noise(Vector((ph+5,u*3,0)))*L; oy=.012*noise.noise(Vector((ph+9,u*3,0)))*L
            for j in range(S): q=2*math.pi*j/S; V.append((p[0]+ox+rr*math.cos(q),p[1]+oy+rr*math.sin(q),p[2]-L*u))
        for i in range(n):
            for j in range(S): F.append((i*S+j,(i+1)*S+j,(i+1)*S+(j+1)%S,i*S+(j+1)%S))
        me=bpy.data.meshes.new('s'); me.from_pydata(V,[],F); vc=me.color_attributes.new('t','FLOAT_COLOR','POINT'); vc.data.foreach_set('color',[x for i in range(n+1) for _ in range(S) for x in(.30+.62*(i/n),)*3+(1,)]); o=bpy.data.objects.new('sark',me); sc.collection.objects.link(o); al(o,ice); return o
    SK=[]
    for x,y,s in((-2.18,.12,1.),(0,-.32,1.1),(2.18,.12,1.)): # bobin altı
        for i in range(26):
            q=random.uniform(math.pi*.98,2.02*math.pi); SK.append(sarkit((x+.60*s*math.cos(q),y+.60*s*math.sin(q),-.26*s),random.choice((.18,.25,.35,.5,.8,1.05))*random.uniform(.7,1.25),random.uniform(.022,.055),i))
        for i in range(16): q=random.uniform(math.pi,2*math.pi); SK.append(sarkit((x+.88*s*math.cos(q),y+.88*s*math.sin(q),1.0*s),random.uniform(.10,.42),random.uniform(.012,.03),i))
    for i in range(95): x=random.uniform(-3.8,3.8); SK.append(sarkit((x,-.95+random.uniform(-.04,.04),Z-.05),random.choice((.12,.2,.3,.45,.7,1.1,1.5))*random.uniform(.7,1.2),random.uniform(.02,.055),i))
    # kabuk kar yığını
    for i in range(620):
        x=random.uniform(-3.8,3.8); r=random.uniform(.02,.062); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(x,-.95+random.uniform(-.09,.09),Z+.085+random.uniform(0,.03))); o=al(bpy.context.object,kar2); q=o.modifiers.new('k','DISPLACE'); q.texture=tx2; q.texture_coords='GLOBAL'; q.strength=.06
# --- ışık
def gun(rot,e,c,ac): l=bpy.data.lights.new('g','SUN'); l.energy=e; l.color=c; l.angle=ac; o=bpy.data.objects.new('g',l); o.rotation_euler=rot; sc.collection.objects.link(o)
def alan(p,hed,e,c,w): l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=c; l.size=w; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(hed)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
wo=bpy.data.worlds.new('w'); sc.world=wo; wo.use_nodes=True; t=wo.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND')
if G=='alev':
    bg.inputs[1].default_value=0
    for x,y in((-2.18,.12),(0,-.32),(2.18,.12)):
        for z,e in((.55,60),(1.7,420),(3.2,700)):
            l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=(1,.62,.38); l.shadow_soft_size=.32; o=bpy.data.objects.new('p',l); o.location=(x,y,z); sc.collection.objects.link(o)
    alan((0,-5.5,5.5),(0,0,0),260,(1,.62,.45),5)
else:
    tc=t.nodes.new('ShaderNodeTexCoord'); se=t.nodes.new('ShaderNodeSeparateXYZ'); ra=t.nodes.new('ShaderNodeValToRGB'); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1; e=ra.color_ramp.elements
    if BUZ: e[0].color=(.13,.13,.24,1); e[1].color=(.55,.46,.66,1); x=e.new(.46); x.color=(.24,.20,.33,1); x=e.new(.55); x.color=(1.,.60,.62,1)
    else: e[0].color=(.13,.09,.16,1); e[1].color=(.60,.38,.50,1); x=e.new(.46); x.color=(.26,.15,.22,1); x=e.new(.55); x.color=(1.05,.56,.44,1)
    t.links.new(tc.outputs['Generated'],se.inputs[0]); t.links.new(se.outputs[2],mr.inputs[0]); t.links.new(mr.outputs[0],ra.inputs[0]); t.links.new(ra.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.75 if not BUZ else .85
    gun((R(74),0,R(62)),2.6 if not BUZ else 3.6,(1,.62,.48),.09); gun((R(62),0,R(-48)),1.1 if not BUZ else 2.4,(.86,.72,.98),.4); alan((-6,-6,3),(0,0,0),160,(.95,.75,.95),4)
if G=='zaman':
    m=bpy.data.materials.new('z'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes; tc=N.new('ShaderNodeTexCoord'); g=N.new('ShaderNodeNewGeometry'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.1; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.62; t.links.new(g.outputs['Position'],no.inputs['Vector']); em=N.new('ShaderNodeEmission'); ou=N.new('ShaderNodeOutputMaterial'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.30; mr.inputs[2].default_value=.70; mr.inputs[3].default_value=.02; mr.inputs[4].default_value=.80; t.links.new(no.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],em.inputs[0]); t.links.new(em.outputs[0],ou.inputs[0])
    m2=bpy.data.materials.new('z2'); m2.use_nodes=True; t=m2.node_tree; t.nodes.clear(); N=t.nodes; em=N.new('ShaderNodeEmission'); ou=N.new('ShaderNodeOutputMaterial'); at=N.new('ShaderNodeVertexColor'); at.layer_name='t'; t.links.new(at.outputs[0],em.inputs[0]); t.links.new(em.outputs[0],ou.inputs[0])
    for o in OB: i=o.data.materials[0].name; o.data.materials.clear(); o.data.materials.append(m2 if i=='ice' else m)
    ag.hide_render=True; bg.inputs[1].default_value=0
ca=bpy.data.cameras.new('c'); ca.lens=62*1920/2048; ca.sensor_width=36; co=bpy.data.objects.new('c',ca); sc.collection.objects.link(co); sc.camera=co; co.location=(0,-14.2,-.75); co.rotation_euler=(R(92.6),0,0)
sc.render.engine='CYCLES'; sc.cycles.samples=SMP; sc.cycles.use_denoising=G!='zaman'; sc.cycles.max_bounces=7; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; sc.cycles.device='GPU'
sc.render.film_transparent=True; sc.render.resolution_x=RW; sc.render.resolution_y=RH; f=sc.render.image_settings; f.file_format='PNG'; f.color_mode='RGBA'; f.color_depth='16' if G=='zaman' else '8'; sc.view_settings.view_transform='Raw' if G=='zaman' else 'Standard'
sc.render.filepath=f'{OUT}/{G}.png'; bpy.ops.render.render(write_still=True)
