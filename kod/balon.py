# blender -b -P balon.py -- <çıkış> <varyant> <kare sayısı> <w> <h> <örnek> [bas-son]
import bpy,sys,math,random
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; OUT,VAR,NF,RW,RH,SMP=a[0],a[1],int(a[2]),int(a[3]),int(a[4]),int(a[5])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def srgb(h): c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return [((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in c]+[1]
PAL={'ana':('F0189E','FF5CB8','C4F23A','FFF4FA'),'lime':('C4F23A','DDF97E','F0189E','FFFFFF'),'krem':('FFF1E6','FFFFFF','F0189E','C4F23A'),'mor':('7B3FF2','A67BFF','FFB347','FFF4FA'),'turuncu':('FF7A3D','FFB36B','F0189E','FFF4FA')}[VAR]
def mat(n,col,ro=.5,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=col; b.inputs['Roughness'].default_value=ro
    for q,v in k.items(): b.inputs[q].default_value=v
    return m,b
def kumas(n,hx,glow=True):
    m,b=mat(n,srgb(hx),.55); b.inputs['Transmission Weight'].default_value=0.; b.inputs['Sheen Weight'].default_value=.35; b.inputs['Subsurface Weight'].default_value=.0
    t=m.node_tree; N=t.nodes; g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=6.6; r.inputs[2].default_value=.6; r.inputs[3].default_value=0; r.inputs[4].default_value=1; r.interpolation_type='SMOOTHERSTEP'
    p=N.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=1.7; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.85; mu.name='isik'; c=N.new('ShaderNodeMix'); c.data_type='RGBA'; c.blend_type='MULTIPLY'; c.inputs[0].default_value=.55; 
    co=[i for i in c.inputs if i.type=='RGBA']; co[0].default_value=(1,.62,.28,1); co[1].default_value=srgb(hx)
    # ince kumaş dokusu
    w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=2.2; w.inputs['Detail'].default_value=5; bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.16; bu.inputs['Distance'].default_value=.22; tc=N.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],w.inputs['Vector']); t.links.new(w.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal'])
    ti=N.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load(OUT+'/desen_'+VAR+'.png'); t.links.new(ti.outputs[0],b.inputs['Base Color']); t.links.new(ti.outputs[0],co[1])
    t.links.new(g.outputs['Position'],s.inputs[0]); t.links.new(s.outputs[2],r.inputs[0]); t.links.new(r.outputs[0],p.inputs[0]); t.links.new(p.outputs[0],mu.inputs[0]); t.links.new([o for o in c.outputs if o.type=='RGBA'][0],b.inputs['Emission Color']); t.links.new(mu.outputs[0],b.inputs['Emission Strength'])
    return m
M=[kumas('k',PAL[0])]
# zarf: profil (z, yarıçap), dilimler arası şişkinlik
def prof(u): # u 0 alt ağız -> 1 tepe
    P=[(0,.62,0),(.10,1.05,.62),(.25,1.95,1.75),(.42,2.83,3.05),(.58,3.22,4.35),(.72,3.05,5.45),(.85,2.35,6.40),(.94,1.35,6.95),(1,.02,7.12)]
    for i in range(len(P)-1):
        if u<=P[i+1][0]:
            p0=P[max(0,i-1)];p1=P[i];p2=P[i+1];p3=P[min(len(P)-1,i+2)]; t=(u-p1[0])/(p2[0]-p1[0]); f=lambda a,b,c,d:.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
            return max(.01,f(p0[1],p1[1],p2[1],p3[1])),f(p0[2],p1[2],p2[2],p3[2])
    return P[-1][1],P[-1][2]
G,SB,NU=24,12,180; V=[];F=[];MI=[]
for i in range(NU+1):
    r,z=prof(i/NU)
    for j in range(G*SB):
        g=(j%SB)/SB; q=math.sin(math.pi*g); bl=1+.052*math.sqrt(q)*math.sin(math.pi*min(1,i/NU*1.05+.02)) ; th=2*math.pi*j/(G*SB); sag=.0045*math.sin(i*1.05+(j//SB)*2.1)*q; V.append((r*(bl+sag)*math.cos(th),r*(bl+sag)*math.sin(th),z))
for i in range(NU):
    for j in range(G*SB):
        k=(j+1)%(G*SB); F.append((i*G*SB+j,i*G*SB+k,(i+1)*G*SB+k,(i+1)*G*SB+j)); g=j//SB; u=i/NU
        MI.append((j/(G*SB),u,(j+1)/(G*SB),(i+1)/NU))
me=bpy.data.meshes.new('zarf'); me.from_pydata(V,[],F); me.update(); 
for m in M: me.materials.append(m)
uv=me.uv_layers.new(name='UV'); uv.data.foreach_set('uv',[x for q in MI for x in (q[0],q[1],q[2],q[1],q[2],q[3],q[0],q[3])]); me.polygons.foreach_set('use_smooth',[True]*len(F))
grp=bpy.data.objects.new('kok',None); sc.collection.objects.link(grp)
zo=bpy.data.objects.new('zarf',me); sc.collection.objects.link(zo); zo.parent=grp; zo.location.z=1.9
def ek(o,m): 
    o.data.materials.clear(); o.data.materials.append(m); o.parent=grp; [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
def tel(p,q,r,m):
    d=Vector(q)-Vector(p); bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,vertices=8,location=(Vector(p)+Vector(q))/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return ek(o,m)
celik,_=mat('celik',(.75,.72,.74,1),.25,Metallic=1.); ip,_=mat('ip',(.10,.06,.07,1),.7); deri,_=mat('deri',srgb('6B2A2E'),.45)
hasir,b=mat('hasir',srgb('B9743C'),.75); t=hasir.node_tree; N=t.nodes; w=N.new('ShaderNodeTexBrick'); w.inputs['Scale'].default_value=17; w.inputs['Color1'].default_value=srgb('D08A4C'); w.inputs['Color2'].default_value=srgb('A8622F'); w.inputs['Mortar'].default_value=srgb('4A2413'); w.inputs['Mortar Size'].default_value=.035; tc=N.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['UV'],w.inputs['Vector']); t.links.new(w.outputs[0],b.inputs['Base Color']); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.6; bu.inputs['Distance'].default_value=.05; t.links.new(w.outputs[1],bu.inputs['Height']); bu.invert=True; t.links.new(bu.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-.05)); o=bpy.context.object; o.scale=(1.02,1.02,.86); bpy.ops.object.transform_apply(scale=True); bm=o.modifiers.new('b','BEVEL'); bm.width=.13; bm.segments=6; ek(o,hasir)
for z,r in ((.40,.075),(-.46,.055)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,z)); o=bpy.context.object; o.scale=(1.13,1.13,r*2); bpy.ops.object.transform_apply(scale=True); bm=o.modifiers.new('b','BEVEL'); bm.width=r*.95; bm.segments=6; ek(o,deri)
for sx in(-1,1):
    for sy in(-1,1):
        tel((sx*.46,sy*.46,.42),(sx*.34,sy*.34,1.28),.032,celik)
for j in range(12):
    th=2*math.pi*j/12+.13; sx=.36*(1 if math.cos(th)>0 else -1); sy=.36*(1 if math.sin(th)>0 else -1); tel((sx,sy,1.25),(.62*math.cos(th),.62*math.sin(th),1.93),.010,ip)
for sx in(-1,1):
    tel((sx*.34,-.34,1.27),(sx*.34,.34,1.27),.022,celik); tel((-.34,sx*.34,1.27),(.34,sx*.34,1.27),.022,celik)
for x in(-.13,.13):
    bpy.ops.mesh.primitive_cylinder_add(radius=.10,depth=.30,location=(x,0,1.30)); ek(bpy.context.object,celik); bpy.ops.mesh.primitive_torus_add(major_radius=.10,minor_radius=.018,location=(x,0,1.45)); ek(bpy.context.object,celik)
# alev
al=bpy.data.materials.new('alev'); al.use_nodes=True; t=al.node_tree; t.nodes.clear(); em=t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.55,.18,1); em.inputs[1].default_value=22; ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(em.outputs[0],ou.inputs[0])
for x in(-.13,.13):
    bpy.ops.mesh.primitive_cone_add(radius1=.085,radius2=.0,depth=.95,vertices=20,location=(x,0,1.93)); o=bpy.context.object; ek(o,al); 
pl=bpy.data.lights.new('alevi','POINT'); pl.energy=260; pl.color=(1,.55,.22); pl.shadow_soft_size=.25; po=bpy.data.objects.new('alevi',pl); po.location=(0,0,2.5); sc.collection.objects.link(po)
pl2=bpy.data.lights.new('alt','POINT'); pl2.energy=40; pl2.color=(1,.55,.25); po=bpy.data.objects.new('alt',pl2); po.location=(0,0,.95); sc.collection.objects.link(po)
def gun(rot,e,c,ac):
    l=bpy.data.lights.new('g','SUN'); l.energy=e; l.color=c; l.angle=ac; o=bpy.data.objects.new('g',l); o.rotation_euler=rot; sc.collection.objects.link(o)
R=math.radians
gun((R(80),0,R(68)),5.2,(1,.60,.44),.06)     # sağdan arkadan güneş (kamera -Y'de)
gun((R(72),0,R(140)),3.5,(1,.50,.40),.10)
gun((R(48),0,R(-38)),.38,(.80,.62,.95),.8)
wo=bpy.data.worlds.new('w'); sc.world=wo; wo.use_nodes=True; t=wo.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); tc=t.nodes.new('ShaderNodeTexCoord'); se=t.nodes.new('ShaderNodeSeparateXYZ'); ra=t.nodes.new('ShaderNodeValToRGB'); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1
e=ra.color_ramp.elements; e[0].color=(.12,.09,.17,1); e[1].color=(.62,.36,.48,1); x=e.new(.47); x.color=(.30,.17,.24,1); x=e.new(.54); x.color=(1.0,.50,.36,1)
t.links.new(tc.outputs['Generated'],se.inputs[0]); t.links.new(se.outputs[2],mr.inputs[0]); t.links.new(mr.outputs[0],ra.inputs[0]); t.links.new(ra.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.62
ca=bpy.data.cameras.new('c'); ca.type='PERSP'; ca.lens=135; co=bpy.data.objects.new('c',ca); sc.collection.objects.link(co); sc.camera=co; ca.sensor_fit='VERTICAL'; ca.sensor_height=24
H=10.2; D=H/2/math.tan(ca.angle_y/2); co.location=(0,-D,4.22); co.rotation_euler=(R(90),0,0)
sc.render.engine='CYCLES'; sc.cycles.samples=SMP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5
p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; sc.cycles.device='GPU'
sc.render.film_transparent=True; sc.render.resolution_x=RW; sc.render.resolution_y=RH; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'
sc.render.use_persistent_data=True
s,e=(map(int,a[6].split('-')) if len(a)>6 else (0,NF-1))
for i in range(s,e+1):
    grp.rotation_euler=(0,0,R(8+30*(i/max(1,NF-1)))); sc.render.filepath=f'{OUT}/{VAR}_{i:03d}.png'; bpy.ops.render.render(write_still=True)
