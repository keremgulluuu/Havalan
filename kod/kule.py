# blender -b -P kule.py -- <çıkış klasörü> <genişlik> <örnek> <kareler a-b/adım ...>   : altın rüzgâr gülü (8. sahne)
import bpy,sys,math,json,os
import numpy as np
a=sys.argv[sys.argv.index('--')+1:]; OUT,RW,SMP=os.path.abspath(a[0]),int(a[1]),int(a[2]); KA=[]
for s in a[3:]:
    if '-' in s: x,_,st=s.partition('/'); p,q=map(int,x.split('-')); KA+=list(range(p,q+1,int(st or 1)))
    else: KA.append(int(s))
J=json.load(open('../ref/olcum/kam8.json')); F0=J['M'][9]*100; Y=json.load(open('../ref/olcum/kam8yol.json')); KM={k['f']:k for k in Y['k']}
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def egik(P): # baş izleyiciye eğik
    P=P.copy(); q=np.clip(P[...,2]+.10,0,None); P[...,1]-=.22*q*q/(q+.08)+.33*q**1.6; return P
def ag(ad,V,ku,kv,mat,kapU=False,kapV=False,duz=True,kes=None):
    # V: (nu,nv,3)
    nu,nv=V.shape[:2]; I=np.arange(nu*nv).reshape(nu,nv); A=I if not kapU else np.vstack([I,I[:1]]); A=A if not kapV else np.hstack([A,A[:,:1]])
    Fq=np.stack([A[:-1,:-1],A[1:,:-1],A[1:,1:],A[:-1,1:]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(ad); me.vertices.add(nu*nv); me.vertices.foreach_set('co',V.reshape(-1).astype('f4')); n=len(Fq); me.loops.add(n*4); me.loops.foreach_set('vertex_index',Fq.reshape(-1).astype('i4')); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype='i4')); me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    o=bpy.data.objects.new(ad,me); sc.collection.objects.link(o); me.materials.append(mat)
    if kes: 
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); 
        for e in bm.edges:
            if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(kes): e.smooth=False
        bm.to_mesh(me); bm.free()
    return o
# ---- malzeme
def altin(ad,ro,bump=0,sc_=3.,det=4,koyu=1.):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; N=t.nodes; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(.98*koyu,.60*koyu,.22*koyu,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=ro
    tc=N.new('ShaderNodeTexCoord')
    if bump:
        w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=sc_; w.inputs['Detail'].default_value=det; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.22); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=1; bu.inputs['Distance'].default_value=bump; t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],w.inputs['Vector']); t.links.new(w.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal'])
    # çukurlar koyu
    ao=N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.05; ao.samples=6; r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.25; r.inputs[2].default_value=.95; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; co=[i for i in mx.inputs if i.type=='RGBA']; co[0].default_value=(.34*koyu,.13*koyu,.03*koyu,1); co[1].default_value=(.99*koyu,.68*koyu,.31*koyu,1); t.links.new(ao.outputs['AO'],r.inputs[0]); t.links.new(r.outputs[0],mx.inputs[0]); t.links.new([o for o in mx.outputs if o.type=='RGBA'][0],b.inputs['Base Color'])
    return m
MD=altin('direk',.20,.018,2.6,3); MP=altin('parlak',.15,.006,3.2,2); MK=altin('koyu',.26,.010,3,3,.72); MO=altin('oyma',.24,.0022,38,3)
TH=lambda n:np.linspace(0,2*np.pi,n,endpoint=False)
def aci(th): return (th+np.pi/2+np.pi)%(2*np.pi)-np.pi   # ön (−y) = 0
# ---- direk
def Rz(z): return np.interp(z,[-40,-1.62,-1.40,-1.25,-.55,-.25,-.12],[.474,.474,.452,.432,.385,.352,.345])
def direk():
    z=np.r_[np.linspace(-26,-4,120),np.linspace(-3.95,-.10,900)]; n=1800; u=np.linspace(0,1,n,endpoint=False)
    # öne doğru sık örnekleme
    th=(u-.5)*2*np.pi; th=th-.86*np.sin(th); th=th-np.pi/2; T,Z=np.meshgrid(th,z); A=np.degrees(aci(T)); R=Rz(Z).copy(); aa=np.abs(A)
    def kemer(zu,zk): return ss(zk,zu,Z)**2.0
    for (zu,zk) in ((-.235,-.62),(-1.44,-1.95)): pass
    alt=np.where(Z<-1.42,ss(-1.95,-1.50,Z)**2.,ss(-.62,-.27,Z)**2.) ; ust=np.where((Z>-1.42)&(Z<-1.2),1.,0.)
    son=np.where(Z<-1.42,1-ss(-1.70,-1.60,Z),1-ss(-.43,-.36,Z))
    g=4.7; oy=(1-ss(g-.35,g+.25,aa))*son; R-=.050*oy
    def cizgi(ac,gen,yuk): return yuk*np.exp(-((aa-ac)/gen)**2)
    a1=7.3+alt*13; a2=12.5+alt*27; R+=cizgi(a1,.42,.0045)+cizgi(a2,.42,.0035)-cizgi(a2+1.2,.6,.003)
    # iki çizgi arası hafif bombe, dışta geniş oluklar
    R+=.004*np.exp(-((aa-10-alt*20)/3.2)**2); k=np.clip((aa-a2-2)/70,0,1); R+=.020*np.sin(np.pi*k)*(1-.6*alt)
    for q in (62,96,130,164): R-=.018*np.exp(-((aa-q)/2.2)**2)
    V=np.stack([R*np.cos(T),R*np.sin(T),Z],-1); return ag('direk',egik(V),0,0,MD,kapV=True)
direk()
# ---- dönel parçalar
def desen(U,W,tek):  # U tekrar koordinatı, W 0..1 yükseklik : kabartma 0..1
    u=(U%1)-.5; v=W-.5; el=np.clip(1-(np.abs(u)*2.3+np.abs(v)*2.05),0,1)              # piramit elmas
    u2=((U+.5)%1)-.5; yap=np.clip(1-np.abs(np.hypot(u2*1.7,(v+.32)*1.25)-.44)/.12,0,1)**.7   # kemerli yaprak
    dam=np.clip(1-(np.abs(u2)*7+np.abs(v+.12)*2.4),0,1); y2=np.clip(1-np.abs(np.hypot(u2*2.6,(v-.40)*1.6)-.34)/.10,0,1)**.8
    kr=.5+.5*np.sin(u*46+np.sin(v*17)*2.2)*np.sin(v*31+u*20)
    return np.maximum.reduce([el*1.25,yap*.62,dam*.75,y2*.5])+.10*kr*(1-np.clip(el*3,0,1))
def donel(ad,prof,bant,mat,n=2880,m=300,eg=True):
    prof=np.array(prof,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(prof,axis=0).T))]; s=np.unique(np.r_[np.linspace(0,L[-1],m),L]); z=np.interp(s,L,prof[:,0]); r=np.interp(s,L,prof[:,1]); T,Z=np.meshgrid(TH(n)-np.pi/2,z); R=np.repeat(r[:,None],n,1)
    for z0,z1,tek,yk in bant:
        W=(Z-z0)/(z1-z0); ic=(W>0)&(W<1); D=desen((aci(T)/(2*np.pi)+.5)*tek+.5,W,tek)*np.clip(np.minimum(W,1-W)*9,0,1); R=np.where(ic,R+yk*D,R)
    if eg: # bilezik önde yukarı kalkar, yanlara doğru sarkar ve genişler
        on=np.clip(-np.sin(T),0,1)**2; ust=ss(-.20,.02,Z); R=R*(1+.13*ust*(1-.35*on)); Z=Z+.075*on*(1-ss(-.05,.25,Z))-.045*(1-on)*(1-ss(.2,.5,Z))
    V=np.stack([R*np.cos(T),R*np.sin(T),Z],-1); return ag(ad,egik(V) if eg else V,0,0,mat,kapV=True)
def torus(z0,r0,k,n=10): t=np.linspace(-np.pi/2,np.pi/2,n); return [(z0+k*np.sin(q),r0+k*np.cos(q)) for q in t]
donel('bilezik',[(-.215,.33)]+torus(-.192,.350,.014)+torus(-.158,.360,.018)+[(-.138,.352),(-.038,.372)]+torus(-.018,.380,.016)+torus(.012,.386,.013)+[(.026,.380),(.135,.392)]+torus(.156,.398,.018)+[(.176,.392),(.232,.372)]+torus(.246,.368,.013)+[(.262,.355),(.40,.262)]+torus(.415,.252,.010)+[(.43,.235),(.50,.17)],[(-.136,-.040,26,.017),(.028,.133,22,.020),(.178,.230,34,.011),(.268,.392,14,.020)],MO,m=420)
donel('kilicbilezik',[(-1.47,.445)]+torus(-1.445,.462,.017)+[(-1.427,.465),(-1.40,.474)]+torus(-1.365,.480,.034,14)+[(-1.33,.470),(-1.30,.462)]+torus(-1.285,.452,.015)+[(-1.265,.435)],[],MP,m=160,eg=False)
# küçük elmas süsler (bileziğin alt ön ucu)
def elmas(c,w,hh,d,mat):
    V=[(-w,0,0),(0,0,hh),(w,0,0),(0,0,-hh),(0,-d,0)]; V=[tuple(np.array(c)+v) for v in V]; me=bpy.data.meshes.new('e'); me.from_pydata(V,[],[(0,4,1),(1,4,2),(2,4,3),(3,4,0)]); me.materials.append(mat); o=bpy.data.objects.new('e',me); sc.collection.objects.link(o)
elmas((0,-.342,-.245),.042,.100,.034,MP); e_=egik(np.array([(0,-.405,.215)]))[0]; elmas(tuple(e_),.085,.085,.05,MK); elmas((0,-.446,-1.545),.034,.085,.030,MP)
sys.path.insert(0,os.getcwd()); import kol; from kol import geri,crom,kok,nb as nn,D3,I3,BO,M,DKA,DKI
def govde(ad,DIS,IC,n,H,mat,k=.32,nt=34,oyuk=None,NO=None): # iki kenar arası şişkin, kırıklı kesit
    m=len(DIS); t=np.r_[np.r_[np.linspace(0,k-.06,7),np.linspace(k-.05,k,6)],k+(1-k)*(1-np.cos(np.linspace(0,np.pi/2,nt)))[1:]] ; t=np.r_[np.r_[np.linspace(0,k-.06,7),np.linspace(k-.05,k,6)],np.linspace(k+.01,k+.05,5),k+.055+(1-k-.055)*np.sin(np.linspace(0,np.pi/2,nt))]
    h=np.where(t<k,(t/k)**.9,np.sqrt(np.clip(1-((t-k)/(1-k))**2,0,1)))+.07*np.exp(-((t-k)/.022)**2); V=[]
    NO=kol.normal(DIS,IC,n) if NO is None else NO
    for i in range(m):
        n=NO[i]; w=np.linalg.norm(DIS[i]-IC[i]); hh=H[i]*w; B=IC[i]+(DIS[i]-IC[i])*t[:,None]; on=B+n*(h*hh)[:,None]; 
        if oyuk is not None: on=on-n*(oyuk(i/(m-1),t)*w)[:,None]
        ar=B-n*(h*hh*.9)[:,None]; V.append(np.vstack([on,ar[1:-1][::-1]]))
    if ad=='kol': # ucu sivri kapat
        c1=V[-1].mean(0); c0=V[-4].mean(0); d_=(c1-c0)/np.linalg.norm(c1-c0); rr=np.linalg.norm(V[-1]-c1,axis=1).max(); V+=[c1+(V[-1]-c1)*(1-q)+d_*rr*2.6*q for q in (.25,.5,.75,.92,1.)]
    return ag(ad,np.array(V),0,0,mat,kapV=True,kes=32)
def ayna(P): P=P.copy(); P[...,0]*=-1; return P
def carv(s,t): 
    q=np.exp(-((t-.72)/.10)**2)*np.clip(np.sin((s-.50)*2*np.pi*15),0,1)**.6*float(ss(.60,.64,s)*(1-ss(.76,.80,s))); return .045*q
def cok(ad,P,yuk,n,mat): # çokgen + ön/arka sırt
    P=np.array(P); c=P.mean(0); V=[*P,c+n*yuk,c-n*yuk]; k=len(P); F=[(i,(i+1)%k,k) for i in range(k)]+[((i+1)%k,i,k+1) for i in range(k)]; me=bpy.data.meshes.new(ad); me.from_pydata([tuple(v) for v in V],[],F); me.materials.append(mat); o=bpy.data.objects.new(ad,me); sc.collection.objects.link(o); bv=o.modifiers.new('b','BEVEL'); bv.width=.004; bv.segments=3; return o
SOL=[]
for s in (1,-1):
    _o=set(o.name for o in sc.objects)
    A=(lambda P:P) if s>0 else ayna; n_=nn if s>0 else nn*np.array([-1,1,1])
    H=np.interp(np.linspace(0,1,len(D3)),[0,.2,.5,.8,1],[.46,.44,.40,.34,.40]); kc=int(len(D3)*.40); NT=kol.normal(A(D3),A(I3),n_); govde('kolkok',A(D3)[:kc+1],A(I3)[:kc+1],n_,H[:kc+1],MP,NO=NT[:kc+1]); govde('kol',A(D3)[kc:],A(I3)[kc:],n_,H[kc:],MP,oyuk=lambda s,t:carv(.4+.6*s,t),NO=NT[kc:])
    govde('dik',A(DKA),A(DKI),n_,np.linspace(.20,.28,len(DKA)),MP,k=.5)
    # omuz boynuzu: kıvrık koni
    t_,b1,b2=A(BO); c=(b1+b2)/2; n_=np.cross(t_-c,b1-b2); n_/=np.linalg.norm(n_); w=np.linalg.norm(b1-b2)/2; e=(b1-b2)/np.linalg.norm(b1-b2); d=t_-c; V=[]
    for q in np.linspace(0,1,40): 
        ct=c+d*q+e*(-.030*np.sin(np.pi*q)); rr=w*(.86*(1-q)**2.1+.14*(1-q)); th=TH(48); V.append([ct+e*rr*np.cos(x)+n_*rr*.62*(np.abs(np.sin(x))**1.0*np.sign(np.sin(x))) for x in th])
    ag('boynuz',np.array(V),0,0,MP,kapV=True,kes=40)
SOL=[o.name for o in sc.objects if o.name not in _o]
# ---- kılıç kollar
KP=np.array([0,0,M[1]]); kn=np.array([0,-.12,-1.]); kn/=np.linalg.norm(kn)
ku=geri(1598,[(262,117),(300,118),(328,121),(353,130),(375.5,143)],KP,kn); ka=geri(1598,[(262,153),(300,146),(328,142),(353,141.5),(375.5,143.2)],KP,kn); 
for s in (1,-1):
    A=(lambda P:P) if s>0 else ayna; n_=kn if s>0 else kn*np.array([-1,1,1]); U3,A3=crom(ku,40),crom(ka,40); govde('kilic',A(U3),A(A3),n_,np.full(len(U3),.30),MP,k=.45)
# ---- orta ok
def ok():
    zz=[.20,.30,.42,.56,.74,.905]; w=[.40,.345,.27,.175,.118,.104]; z=np.linspace(.2,.965,64); W=np.interp(z,zz,w); W=np.convolve(np.pad(W,4,'edge'),np.ones(9)/9,'valid'); V=[]
    for a_,b_ in zip(z,W): V.append([(-b_,0,a_),(0,-b_*.80,a_),(b_,0,a_),(0,b_*.5,a_)])
    V=np.array(V); V[:,:,1]-=0; ag('ok',egik(V),0,0,MK,kapV=True,kes=25)
    T=egik(np.array([(0,0,1.105)]))[0]; b=.205; zz=.945; P=[(-b,-.01,zz-.035),(-.115,-.0,zz+.045),(0,-.115,zz-.045),(.115,-.0,zz+.045),(b,-.01,zz-.035),(0,.09,zz)]; P=egik(np.array(P)); V=[T,*P,egik(np.array([(0,0,zz+.06)]))[0]]; me=bpy.data.meshes.new('okb'); me.from_pydata([tuple(v) for v in V],[],[(0,1,3),(0,3,5),(0,5,6),(0,6,1),(1,2,3),(3,4,5),(2,7,3),(3,7,4),(1,6,2),(5,4,6),(2,6,7),(4,7,6)]); me.materials.append(MK); o=bpy.data.objects.new('okb',me); sc.collection.objects.link(o); bv=o.modifiers.new('b','BEVEL'); bv.width=.003; bv.segments=2
ok()
# ---- ortam ışığı (kendi ürettiğimiz küre görüntü)
TO=3; W_,H_=1024,512; az,el=np.meshgrid(np.linspace(-np.pi,np.pi,W_,endpoint=False),np.linspace(-np.pi/2,np.pi/2,H_)); X=np.cos(el)*np.sin(az); YY=np.cos(el)*np.cos(az); Zz=np.sin(el) # az 0 = +y
def gur(fr,to=0):
    k=0; rs=np.random.RandomState(int(fr*7)+to)
    for i in range(14): d=rs.normal(size=3); d/=np.linalg.norm(d); k=k+np.sin((X*d[0]+YY*d[1]+Zz*d[2])*fr*(1+.6*rs.rand())+rs.rand()*6.28)
    return k/3.7
im=np.zeros((H_,W_,3)); y_=ss(-.35,.75,Zz)[...,None]; im+=np.array([.15,.066,.026])*(1-y_)*(.6+.7*np.clip(gur(6),-.6,1.4)[...,None])+np.array([.52,.37,.29])*y_*(.55+.45*np.clip(gur(5),-1,1)[...,None])
YM=np.clip(gur(13,TO)*1.0+.62,.05,1.7)   # vuran ışığı kümelere böler
def kutu(az0,el0,sa,se,g,c,ym=1):
    global im
    d=(az-az0+np.pi)%(2*np.pi)-np.pi; m=np.exp(-(np.abs(d)/sa)**3-(np.abs(el-el0)/se)**4)*(YM if ym else 1); im+= (m*g)[...,None]*np.array(c)
r_=np.radians; sic=(1.,.88,.62)
kutu(r_(180+45),r_(38),.13,.24,9.5,sic); kutu(r_(180-50),r_(41),.17,.25,9.,sic); kutu(r_(180+38),r_(66),.16,.12,1.5,sic); kutu(r_(180-40),r_(68),.2,.12,1.4,sic); kutu(r_(180+88),r_(50),.12,.4,2.2,sic); kutu(r_(180-95),r_(46),.12,.4,2.2,sic); kutu(r_(75),r_(25),.20,.45,3.5,(1,.80,.62)); kutu(r_(-80),r_(30),.24,.4,3.5,(1,.80,.62)); kutu(r_(180+105),r_(-18),.28,.18,1.8,sic); kutu(r_(180-100),r_(-24),.22,.16,1.6,sic); kutu(r_(180),r_(-50),.8,.2,.8,(1,.62,.35)); kutu(r_(5),r_(62),.5,.2,2.,sic)
kutu(r_(180+60),r_(-12),.16,.30,4.2,sic); kutu(r_(180-66),r_(-10),.18,.30,3.8,sic); kutu(r_(180+20),r_(-30),.14,.2,2.4,sic); kutu(r_(180-28),r_(-34),.16,.2,2.4,sic); kutu(r_(40),r_(-15),.2,.25,2.6,sic); kutu(r_(-45),r_(-12),.2,.25,2.6,sic)
d=(az+0*np.pi)%(2*np.pi)-np.pi; im*=(1-.78*np.exp(-(d/.30)**4)*(Zz>-.2))[...,None]   # tam önden bakan yüzler koyu
g=bpy.data.images.new('env',W_,H_,float_buffer=True); g.pixels.foreach_set(np.dstack([im,np.ones((H_,W_))]).astype('f4').reshape(-1)); g.pack()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=g; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); bg.inputs[1].default_value=1.38; t.links.new(e.outputs[0],bg.inputs[0]); tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(-90)); mpw=mp; DN=json.load(open('../ref/olcum/don8.json')); t.links.new(tc.outputs['Generated'],mp.inputs[0]); t.links.new(mp.outputs[0],e.inputs[0])
# ---- pembe ışığın altına vurması
cu=bpy.data.curves.new('iz','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.007; cu.bevel_resolution=2; YP=np.array(Y['yol'])[::3]; sp=cu.splines.new('POLY'); sp.points.add(len(YP)-1); sp.points.foreach_set('co',np.c_[YP,np.ones(len(YP))].reshape(-1)); io=bpy.data.objects.new('iz',cu); sc.collection.objects.link(io); io.visible_camera=False; io.visible_shadow=False
em=bpy.data.materials.new('em'); em.use_nodes=True; t=em.node_tree; t.nodes.clear(); q=t.nodes.new('ShaderNodeEmission'); q.inputs[0].default_value=(1,.03,.62,1); q.inputs[1].default_value=26; q_em=q.inputs[1]; ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(q.outputs[0],ou.inputs[0]); cu.materials.append(em); LY=np.r_[0,np.cumsum(np.linalg.norm(np.diff(YP,axis=0),axis=1))]
# ---- kamera
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; cd.sensor_width=36; cd.lens=36*F0/455; cd.clip_start=.01; cd.dof.use_dof=True; cd.dof.aperture_fstop=1.0; co.rotation_mode='QUATERNION'
from mathutils import Matrix
def poz(f):
    k=KM[f]; R=np.array(k['M']); m=Matrix(np.vstack([np.c_[np.stack([R[0],R[1],-R[2]],1),k['p']],[0,0,0,1]]).tolist()); return m
qo=None
for f in range(min(KM),max(KM)+1):
    m=poz(f); co.location=m.to_translation(); q=m.to_quaternion(); 
    if qo and qo.dot(q)<0: q.negate()
    qo=q; co.rotation_quaternion=q; co.keyframe_insert('location',frame=f); co.keyframe_insert('rotation_quaternion',frame=f)
    k=KM[f]; b=np.array(k['b']); p=np.array(k['p']); kol=np.interp(f,[1555,1606,1620,1655,1690],[1.9,1.05,1.0,.62,.42]); cd.dof.focus_distance=kol; cd.dof.keyframe_insert('focus_distance',frame=f); cd.dof.aperture_fstop=float(np.interp(f,[1555,1598,1606,1618,1630,1650,1690],[14,10,3.5,3.5,9,16,22])); cd.dof.keyframe_insert('aperture_fstop',frame=f)
    mpw.inputs['Rotation'].default_value[2]=math.radians(-90)-float(np.interp(f,DN['f'],DN['v'],right=0.)); mpw.inputs['Rotation'].keyframe_insert('default_value',index=2,frame=f)
    bg.inputs[1].default_value=float(np.interp(f,[1555,1578,1604],[1.02,1.02,1.38])); bg.inputs[1].keyframe_insert('default_value',frame=f)
    q_em.default_value=float(np.interp(f,[1600,1636,1646,1652],[22,18,6,1.5])); q_em.keyframe_insert('default_value',frame=f)
    cd.shift_x=-float(np.interp(f,[1697,1698,1699,1700,1701],[0,-36,-300,-1560,-2300]))/1920; cd.shift_y=float(np.interp(f,[1697,1698,1699,1700,1701],[0,-25,90,700,1100]))/1920; cd.keyframe_insert('shift_x',frame=f); cd.keyframe_insert('shift_y',frame=f)
    i=int(np.argmin(np.linalg.norm(YP-b,axis=1))); cu.bevel_factor_end=max(.0005,i/(len(YP)-1)) if f>=1598 else 0.; cu.keyframe_insert('bevel_factor_end',frame=f)
sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences
try: pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in pr.devices]; sc.cycles.device='GPU'
except Exception as E: print('CPU',E)
sc.cycles.samples=SMP; sc.cycles.use_denoising=True; sc.cycles.adaptive_threshold=.02; sc.cycles.max_bounces=7; sc.cycles.sample_clamp_indirect=6; sc.render.use_persistent_data=True; sc.render.film_transparent=True; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.5
sc.render.resolution_x=RW; sc.render.resolution_y=RW*9//16; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.compression=30; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=.10; sc.view_settings.gamma=.88
import time; t0=time.time(); os.makedirs(OUT,exist_ok=True)
for f in KA:
    sc.frame_set(f)
    for o in sc.objects:
        if o.type=='MESH' and (o.name.split('.')[0] in ('direk','bilezik','kilicbilezik','kilic','e','kolkok') or (o.name in SOL)): o.hide_render=f>=1689
    io.hide_render=f>=1653
    sc.render.filepath=f'{OUT}/{f:05d}.png'; bpy.ops.render.render(write_still=True)
print('Saved kare basina',round((time.time()-t0)/len(KA),2))
