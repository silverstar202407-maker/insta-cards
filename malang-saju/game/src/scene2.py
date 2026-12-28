import bpy,math,numpy as np,sys,random
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;COL=sc.collection
V=lambda x,y,z:Vector((x,-z,y))
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return np.array([v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c])
def L4(h):return (*lin(h),1)
def mixc(a,b,t):return lin(a)*(1-t)+lin(b)*t
_m={}
def mat(h,rough=.45,sss=.35,sheen=.3,metal=0,coat=.0,emit=0,key=None,vcol=False):
    k=(h,rough,sss,sheen,metal,coat,emit,vcol)
    if k in _m:return _m[k]
    m=bpy.data.materials.new('m');m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');I=b.inputs
    I['Base Color'].default_value=L4(h);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal
    I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(1,.45,.3);I['Subsurface Scale'].default_value=.22
    I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.4;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    if emit:I['Emission Color'].default_value=L4(h);I['Emission Strength'].default_value=emit
    if vcol:
        a=m.node_tree.nodes.new('ShaderNodeAttribute');a.attribute_name='col';m.node_tree.links.new(a.outputs['Color'],I['Base Color'])
    _m[k]=m;return m
def mk(name,me,m,par=None,smooth=True):
    o=bpy.data.objects.new(name,me);COL.objects.link(o)
    if m:
        me.materials.clear() if len(me.materials) and me.users>1 and False else None
        if not len(me.materials):me.materials.append(m)
        else:o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    if par:o.parent=par
    return o
def sphere_mesh(u=48,v=32):
    import bmesh
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=1);me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
SM=sphere_mesh();SM.materials.append(None)
def ball(sx,sy,sz,m,x,y,z,par=None,rz=0,rx=0):
    o=bpy.data.objects.new('b',SM);COL.objects.link(o);o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    o.location=V(x,y,z);o.scale=(sx,sz,sy);o.rotation_euler=(rx,-rz,0)
    if par:o.parent=par
    return o
def empty(par=None,loc=(0,0,0)):
    o=bpy.data.objects.new('e',None);COL.objects.link(o);o.location=V(*loc);o.parent=par;return o
def tube(pts,r,m,par=None,cyc=False,rad=None):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('NURBS' if not cyc else 'POLY');s.points.add(len(pts)-1)
    for i,p in enumerate(pts):s.points[i].co=(*V(*p),1);s.points[i].radius=rad[i] if rad else 1
    s.use_cyclic_u=cyc
    if not cyc:s.use_endpoint_u=True;s.order_u=4
    s.use_smooth=True
    o=bpy.data.objects.new('t',c);COL.objects.link(o);c.materials.append(m)
    if par:o.parent=par
    return o
def arc(r,th,a0,a1,m,x,y,z,par,rz=0):
    return tube([(x+math.cos(a0+(a1-a0)*i/10)*r,y+math.sin(a0+(a1-a0)*i/10)*r,z) for i in range(11)],th,m,par)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
ORANGE,CREAM,CK='#F0913A','#FFFAEE','#4a2a1c'
def face_col(x,y):
    bl=sm(.05,-.05,np.abs(x)-.2*sm(.66,.12,y)+.12*sm(.5,.72,y));up=sm(.08,.3,y+.42*sm(.35,.85,np.abs(x)));t=(up*(1-bl))[:,None]
    c=lin(CREAM)*(1-t)+lin(ORANGE)*t
    d=np.exp(-(((np.abs(x)-.6)/.17)**2+((y+.1)/.12)**2))[:,None]*.75
    return c*(1-d)+lin('#FF8F8A')*d
Z=dict(rat='#8f95a6',ox='#b98252',tiger='#f09026',rabbit='#fff4ee',dragon='#46b184',snake='#8cc044',horse='#9a5a2c',sheep='#fff6e6',monkey='#80502f',rooster='#ffeec0',dog='#e6b572',pig='#ff9dab')
hams={}
def fuzz(me,colf,n,ln,par,seed,mask=None,w=.0065):
    rg=np.random.default_rng(seed);me.calc_loop_triangles();tv=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('vertices',tv);tv=tv.reshape(-1,3)
    co=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);nr=np.empty(len(me.vertices)*3);me.vertices.foreach_get('normal',nr);nr=nr.reshape(-1,3)
    a,b,c=co[tv[:,0]],co[tv[:,1]],co[tv[:,2]];ar=np.linalg.norm(np.cross(b-a,c-a),axis=1);t=rg.choice(len(tv),n,p=ar/ar.sum());r1,r2=np.sqrt(rg.random(n)),rg.random(n);w0,w1,w2=1-r1,r1*(1-r2),r1*r2
    P=co[tv[t,0]]*w0[:,None]+co[tv[t,1]]*w1[:,None]+co[tv[t,2]]*w2[:,None];Nn=nr[tv[t,0]]*w0[:,None]+nr[tv[t,1]]*w1[:,None]+nr[tv[t,2]]*w2[:,None];Nn/=np.linalg.norm(Nn,axis=1)[:,None]
    if mask is not None:
        k=mask(P,rg);P,Nn=P[k],Nn[k]
    n=len(P);C=colf(P[:,0],P[:,2],-P[:,1])
    down=np.array([0,0,-1.]);tg=down-Nn*(Nn@down)[:,None];L=ln*(.7+.6*rg.random(n))[:,None];j=rg.normal(0,.35,(n,3))
    p1=P+Nn*L*.55+(tg*.25+j*.3)*L;p2=P+Nn*L*.85+(tg*.75+j*.8)*L
    h=bpy.data.hair_curves.new('h');h.add_curves([3]*n);pts=np.stack([P-Nn*.004,p1,p2],1).reshape(-1)
    h.attributes['position'].data.foreach_set('vector',pts.astype(np.float32))
    ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile([w,w*.8,w*.25],n).astype(np.float32))
    ca=h.attributes.new('col','FLOAT_COLOR','CURVE');C=C*(.88+.24*rg.random((n,1)));ca.data.foreach_set('color',np.c_[np.clip(C,0,1),np.ones(n)].reshape(-1).astype(np.float32))
    h.materials.append(HAIRM);o=bpy.data.objects.new('hair',h);COL.objects.link(o);o.parent=par;return o
HAIRM=mat('#ffffff',.6,0,.35,vcol=True)
P2=dict(main='#FFF4E4',rat='#C9CEDB',ox='#E3BD96',tiger='#FFC27A',rabbit='#FFFFFF',dragon='#A9DDBE',snake='#CDE59A',horse='#C99873',sheep='#FFF6E6',monkey='#C79A78',rooster='#FFF3C9',dog='#F3D3A2',pig='#FFC2C9')
def hamster(kind,nh=0,blobres=(224,160)):
    G=empty();B=empty(G,(0,.9,0));ears=empty(B);H=P2[kind];mn=kind=='main'
    me=sphere_mesh(*(blobres if mn else(144,104)));n=len(me.vertices);co=np.empty(n*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);x,y,z=co[:,0].copy(),co[:,2].copy(),-co[:,1].copy()
    w=1+.13*sm(.45,-.6,y);x*=1.1*w;z*=.96*w;y=np.where(y<-.6,-.6-(-.6-y)*.45,y)*.97
    me.vertices.foreach_set('co',np.c_[x,-z,y].reshape(-1));me.update()
    base=lin(H);c=np.tile(base,(n,1));f=sm(.1,.4,z)
    def mixin(c,col,t):t=np.clip(t,0,1)[:,None];return c*(1-t)+lin(col)*t
    if mn:
        d=np.sqrt(((np.abs(x)-.66)/.44)**2+((y-.66)/.46)**2+((z-.1)/.95)**2*.5);c=mixin(c,'#F7B46C',sm(1.1,.9,d))
    elif kind not in('rabbit','sheep','rooster'):
        e=(x/.52)**2+((y+.42)/.36)**2;c=mixin(c,'#FFF8EC',sm(1.12,.86,e)*f*.85)
    if kind=='tiger':
        for px,yy,hw,hh in((0,.62,.055,.17),(-.22,.62,.05,.12),(.22,.62,.05,.12)):c=mixin(c,'#9A5B34',sm(1.2,.8,((x-px)/hw)**2+((y-yy)/hh)**2)*f)
        for yy in(.12,-.1):c=mixin(c,'#9A5B34',sm(1.2,.8,((np.abs(x)-1.02)/.17)**2+((y-yy)/.05)**2)*(z>0))
    c=mixin(c,'#FF9E9C',np.exp(-(((np.abs(x)-.56)/.13)**2+((y+.13)/.085)**2)**1.5)*f*.8)
    ca=me.color_attributes.new('col','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.c_[c,np.ones(n)].reshape(-1).astype(np.float32))
    SK=dict(rough=.42,sss=.45,sheen=.12,coat=.12);mk('body',me,mat('#ffffff',.42,.45,.12,coat=.12,vcol=True),B);bv=BVHTree.FromPolygons([v.co[:] for v in me.vertices],[p.vertices[:] for p in me.polygons])
    def at(x,y):
        h=bv.ray_cast(Vector((x,-5,y)),Vector((0,1,0)));return -h[0].y if h[0] else 0
    S=lambda h:mat(h,.42,.45,.12,coat=.12);hm=S(H if not mn else '#F7B46C');pk=S('#FFB3B0');dk=mat('#3b2620',.12,0,0,coat=1);ln=mat('#6b4334',.4,0,0)
    def E(sx,sy,sz,m,x,y,z,rz=0):return ball(sx,sy,sz,m,x,y,z,ears,rz)
    two=(-1,1);ear=lambda x,y,r,m=None,inn=True:[(E(r,r,r*.55,m or hm,s*x,y,0),inn and E(r*.62,r*.62,r*.3,pk,s*x,y-r*.06,r*.42)) for s in two]
    if mn:
        ear(.6,.82,.23);gr=mat('#8CC56A',.35,.45,.05,coat=.4);tube([(0,.9,0),(.015,1.05,0),(0,1.2,0)],.035,gr,ears)
        for s in two:E(.21,.1,.13,gr,s*.19,1.27,0,s*.5)
    if kind=='rat':ear(.68,.86,.33)
    if kind=='ox':
        for s in two:E(.2,.11,.1,hm,s*.98,.6,0,-s*.25);tube([(s*.42,.84,0),(s*.52,1.02,0),(s*.5,1.17,0)],.085,S('#FFF3DC'),ears,rad=[1.1,.9,.55])
    if kind=='tiger':ear(.62,.82,.22)
    if kind=='rabbit':
        for s in two:E(.165,.5,.12,hm,s*.33,1.28,0,-s*.12);E(.085,.34,.06,pk,s*.335,1.28,.085,-s*.12)
    if kind=='dragon':
        gd=S('#FFD479')
        for s in two:tube([(s*.36,.85,0),(s*.44,1.06,0),(s*.56,1.2,0)],.07,gd,ears,rad=[1.1,.9,.6]);E(.17,.1,.07,gd,s*1.02,.5,0,s*.5)
        E(.09,.13,.1,gd,0,1.0,0)
    if kind=='snake':
        gd=S('#A7CB68')
        for a,b in((0,.93),(-.27,.86),(.27,.86)):E(.1,.055,.1,gd,a,b,.22)
    if kind=='horse':
        for s in two:E(.12,.23,.1,hm,s*.48,.98,0,-s*.25)
        mm=S('#8A5F47')
        for q in((0,1.0,.1,.19),(-.13,.93,.3,.14),(.12,.92,.31,.14)):E(q[3],q[3],q[3],mm,*q[:3])
    if kind=='sheep':
        wl=S('#FFFFFF')
        for q in((0,.98,.1,.27),(-.33,.9,.1,.24),(.33,.9,.1,.24),(-.17,.84,.36,.2),(.17,.84,.36,.2)):E(q[3],q[3],q[3],wl,*q[:3])
        for s in two:E(.21,.11,.1,S('#F6D9BC'),s*.96,.45,.05,s*.35)
    if kind=='monkey':
        for s in two:E(.3,.3,.13,hm,s*1.0,.5,.05);E(.19,.19,.08,S('#FFDDBF'),s*1.02,.5,.14)
    if kind=='rooster':
        rd=S('#F0776C')
        for q in((-.14,.97,.115),(0,1.05,.15),(.14,.97,.115)):E(q[2],q[2],q[2]*.75,rd,q[0],q[1],0)
    if kind=='dog':
        for s in two:E(.17,.33,.11,S('#B98A62'),s*.92,.45,.08,s*.3)
    if kind=='pig':
        for s in two:E(.17,.19,.1,hm,s*.55,.87,0,-s*.55)
    F={k:empty(B) for k in('open','happy','mO','mW','mS')};pup=[];gl=mat('#ffffff',.3,0,0,emit=1.3);ex,ey,er=(.38 if mn else .36),.03,(.1 if mn else .095)
    for s in two:
        zz=at(s*ex,ey);e=empty(F['open'],(s*ex,ey,zz));ball(er,er*1.12,.045,dk,0,0,0,e);ball(er*.32,er*.34,.012,gl,-er*.32,er*.42,.04,e);pup.append(e)
        arc(.115 if mn else .105,.026,math.pi*.95,math.pi*.05,dk,s*ex,ey-.05,zz+.03,F['happy'])
    zm=at(0,-.1)
    if kind=='pig':ball(.135,.095,.07,S('#FF9FAB'),0,-.06,zm,B);[ball(.02,.032,.015,S('#D9707E'),s*.045,-.06,zm+.066,B) for s in two];my=-.2
    elif kind=='rooster':ball(.09,.065,.1,S('#FFB347'),0,-.05,zm,B);my=-.16
    else:ball(.042,.03,.03,S('#F08E8C'),0,-.045,zm+.01,B);my=-.1
    for s in two:arc(.05,.0135,math.pi,2*math.pi,ln,s*.05,my,at(.05,my)+.012,F['mW'])
    ball(.035,.042,.018,S('#C9605E'),0,my-.04,at(0,my)+.008,F['mO'])
    pts=[(-.085,0),(.085,0)]+[(math.cos(-a)*.085,math.sin(-a)*.1) for a in np.linspace(.15,math.pi-.15,14)]
    ball(.05,.058,.02,S('#E8756F'),0,my-.075,at(0,my-.07)+.0,F['mS'])
    am=S('#FFF4E4') if mn else S(H);arms=[ball(.135,.12,.13,am,s*.5,-.33,.9,B) for s in two];
    for s in two:ball(.17,.1,.17,pk if mn else S(H),s*.38,-.74,.72,B)
    o=dict(G=G,B=B,ears=ears,F=F,arms=arms,pup=pup,ph=len(hams)*1.7,ex=ex);hams[kind]=o;return o
def vis(e,on):
    for c in e.children_recursive:c.hide_render=not on
def pose(h,st,sq=0,lean=0,look=0):
    B=h['B'];q=1/math.sqrt(1+sq);B.scale=(q,q,1+sq);B.location=V(0,.9*(1+sq)-.02,0);B.rotation_euler=(0,-lean,0);h['ears'].scale=(1+sq*.25,1,1-sq*.4);h['ears'].location=V(0,0,0)
    F=h['F'];vis(F['open'],st!='win');vis(F['happy'],st=='win');vis(F['mS'],st=='win');vis(F['mO'],st=='gasp');vis(F['mW'],st!='gasp')
    for i,e in enumerate(h['pup']):s=(-1,1)[i];e.location.x=s*h['ex']+look*.025;k=1.08 if st=='gasp' else 1;e.scale=(k,1,k)
    for i,a in enumerate(h['arms']):s=(-1,1)[i];a.location=V(*((s*.98,.22,.5) if st=='win' else (s*.42,-.3,.97) if st=='gasp' else (s*.4,-.42,1.0)))
# ---------- 무대
def mochi(*a,**k):return ball(*a,**k)
gm=mat('#c4e3b0',.7,.3,.5);ball(15,2.6,12,gm,0,-2.45,-1)
hills=['#f4b99c','#f0c860','#e09aa0','#b7d3a0','#eec3a8']
for i in range(9):s=1 if i%2 else -1;ball(2.6+i%3*.7,2.3+(i*37%5)*.42,2.2,mat(hills[i%5],.6,.45,.4),s*(3.4+i*.55),-.2,-8-i*.4)
pinkm=mat('#e58a92',.4,.5,.2,coat=.25);crm=mat('#fff0dc',.45,.5,.2,coat=.2)

def tier(r_,h_,m,y_,z_,bv_):
    import bmesh
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=128,radius1=r_,radius2=r_,depth=h_);me=bpy.data.meshes.new('t');bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=mk('t',me,m);o.location=V(0,y_+h_/2,z_);o.scale=(1,.72,1);b=o.modifiers.new('b','BEVEL');b.width=bv_;b.segments=10;b.limit_method='ANGLE';b.angle_limit=.6;return o
tier(4.2,2.7,mat('#ffe3d3',.45,.45,.15,coat=.15),.2,-.4,.4)
tier(4.32,.42,mat('#f3a7a6',.45,.5,.15,coat=.2),2.5,-.4,.2)
ball(3.6,.6,2.6,pinkm,0,3.1,-.2);ball(3.2,.45,2.3,crm,0,3.52,-.2)
random.seed(4)
for i in range(26):
    t=math.pi*(i+.5)/26;ball(.11,.085,.11,mat(['#f3c455','#ffffff','#8fc27c','#fff0dc'][i%4],.3,.4,.0,coat=.4),math.cos(t)*3.5,3.22+.05*(i%2),-.2+math.sin(t)*2.52)
cm=mat('#ffffff',.75,.5,.2)
def cloud(bs,par=None,loc=(0,0,0),vx=.09):
    import bmesh
    bm=bmesh.new()
    for x,y,z,a,b,c in bs:bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=20,radius=1,matrix=Matrix.Translation(V(x,y,z))@Matrix.Diagonal((a,c,b,1)))
    me=bpy.data.meshes.new('cl');bm.to_mesh(me);bm.free();o=mk('cl',me,cm,par);o.location=V(*loc);m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vx;m.use_smooth_shade=True;m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=22;return o
CL=[]
for q in((-5.6,15.6,-10,1.1),(5.8,14.4,-10,1.2),(-6.2,9.8,-11,.95),(6.4,8.6,-11,.95)):
    for b in((0,0,1),(1,-.15,.75),(-1,-.12,.72),(.3,.55,.7),(-.45,.42,.6),(1.6,-.3,.45),(-1.6,-.28,.42)):CL.append((q[0]+b[0]*q[3],q[1]+b[1]*q[3],q[2],b[2]*q[3],b[2]*.85*q[3],b[2]*.8*q[3]))
    cloud(CL[-7:])
ring=empty(None,(0,8.6,-9.5));RB=[]
for i in range(22):a=i/22*6.28318;r=.98 if i%2 else .78;RB.append((math.cos(a)*4.6,math.sin(a)*4.6,0,r,r,r*.7))
cloud(RB,ring)
import bmesh
_b=bmesh.new();bmesh.ops.create_circle(_b,cap_ends=True,segments=96,radius=4.6);dme=bpy.data.meshes.new('d');_b.to_mesh(dme);_b.free();DM=bpy.data.materials.new('disc');DM.use_nodes=True;db=next(n for n in DM.node_tree.nodes if n.type=='BSDF_PRINCIPLED');db.inputs['Roughness'].default_value=.9;disc=mk('disc',dme,DM,ring);disc.rotation_euler=(math.pi/2,0,0)
bub=[]
for i in range(11):
    r=.1+random.random()*.24;o=ball(r,r,r,mat(['#ffb9b2','#ffd977','#b9dba6','#ffffff'][i%4],.3,0,0,coat=.3),0,0,0);bub.append((o,random.random()*13-6.5,random.random()*13+5,-6+random.random()*4,random.random()*6.28,r))
# ---------- 햄찌
Q=float(sys.argv[sys.argv.index('--q')+1]) if '--q' in sys.argv else 1
M=hamster('main',int(90000*Q));M['G'].location=V(0,3.4,-.4);M['G'].scale=(2.25,)*3
po=empty(M['B'],(0,-.6,1.1));po.scale=(.62,)*3;rd=mat('#c0342b',.5,.3,.6);gd=mat('#e8ae35',.3,0,0,metal=.9)
ball(.42,.38,.3,rd,0,0,0,po);ball(.3,.12,.24,rd,0,.42,0,po);tube([(math.cos(i/30*6.283)*.23,.32,math.sin(i/30*6.283)*.19) for i in range(30)],.04,gd,po,True)
for i in range(9):a=i/9*6.283;ball(.07,.1,.06,rd,math.cos(a)*.25,.48,math.sin(a)*.19,po)
for i in range(5):ball(.078,.078,.04,mat('#fff6ee',.5,.4,.3),math.cos(i*1.2566+.3)*.1,-.02+math.sin(i*1.2566+.3)*.1,.295,po)
ball(.05,.05,.05,gd,0,-.02,.33,po)
for s in(-1,1):tube([(s*.05,.32,.22),(s*.2,.2,.33),(s*.22,.02,.37)],.022,gd,po);ball(.045,.08,.045,gd,s*.22,-.04,.38,po)
CR=[(k,(i-2.5)*1.66,5.5,.74) for i,k in enumerate(('rat','ox','tiger','rabbit','dragon','snake'))]+[(k,(i-2.5)*1.6,8.3,.72) for i,k in enumerate(('horse','sheep','monkey','rooster','dog','pig'))];CH=[]
for i,(k,x,z,s) in enumerate(CR):
    h=hamster(k,int(34000*Q),(96,64));y=1.35 if i<6 else 1.0;h['G'].location=V(x,y,z);h['G'].scale=(s,)*3;h['G'].rotation_euler=(0,0,-x*.05);h['p']=(x,y,z);CH.append(h)
# ---------- 엽전
PVY,HY=22.6,10.75;LL=PVY-HY;coin=empty(None,(0,PVY,1.2));cb=empty(coin,(0,-LL,0));gold=mat('#ffc540',.22,0,0,metal=1.0,coat=.3);gold2=mat('#c9780f',.38,0,0,metal=1.0)
def prism(outer,hole,dep,bev,m,par,zc=0):
    c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=dep/2;c.bevel_depth=bev;c.bevel_resolution=5
    for pts in(outer,hole):
        s=c.splines.new('POLY');s.points.add(len(pts)-1);s.use_cyclic_u=True
        for i,p in enumerate(pts):s.points[i].co=(p[0],p[1],0,1)
    o=bpy.data.objects.new('p',c);COL.objects.link(o);c.materials.append(m);o.rotation_euler=(math.pi/2,0,0);o.location=V(0,0,zc);o.parent=par;return o
circ=lambda r,n=120:[(math.cos(i/n*6.28318)*r,math.sin(i/n*6.28318)*r) for i in range(n)]
sq=lambda a:[(-a,-a),(a,-a),(a,a),(-a,a)]
prism(circ(1.16),sq(.36),.12,.07,gold2,cb);prism(circ(1.24),circ(1.0),.22,.06,gold,cb);prism(sq(.45),sq(.33),.22,.045,gold,cb)
fnt=bpy.data.fonts.load('/home/claude/hq/jua.ttf')
for ch,x,y in(('말',0,.7),('랑',0,-.7),('대',.7,0),('박',-.7,0)):
    t=bpy.data.curves.new('x','FONT');t.body=ch;t.font=fnt;t.size=.5;t.align_x='CENTER';t.align_y='CENTER';t.extrude=.05;t.bevel_depth=.012;t.bevel_resolution=2;o=bpy.data.objects.new('x',t);COL.objects.link(o);t.materials.append(gold);o.rotation_euler=(math.pi/2,0,0);o.location=V(x,y,.1);o.parent=cb
rope=empty(coin);rm=mat('#c23a30',.6,.1,.4)
for p in(0,math.pi):tube([(math.cos(p+i*.9)*.05,-i*.17,math.sin(p+i*.9)*.05) for i in range(int((LL-1.55)/.17))],.055,rm,rope)
ball(.17,.15,.15,rm,0,-(LL-1.45),0,rope)
for s in(-1,1):arc(.13,.045,0,6.28,rm,s*.19,-(LL-1.45),0,rope)
beads=[];BM=bpy.data.materials.new('bead');BM.use_nodes=True;bb=next(n for n in BM.node_tree.nodes if n.type=='BSDF_PRINCIPLED');bb.inputs['Base Color'].default_value=L4('#ffd98a');bb.inputs['Emission Color'].default_value=L4('#ffc95e')
for i in range(30):a=i/30*6.28318;beads.append(ball(.085,.085,.085,BM,math.cos(a)*1.62,HY+math.sin(a)*1.62,1.2))
conf=[]
for i in range(60):
    c=['#e58a92','#f3c455','#8fc27c','#ffffff','#f0a050','#f7b7bd'][i%6];o=ball(.17,.17,.17,mat(c,.2,.3,0,coat=.8),0,0,0) if i%5 else ball(.2,.2,.05,gold,0,0,0);conf.append(o)
# ---------- 카메라·빛
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);COL.objects.link(cam);sc.camera=cam;cam.location=V(0,11.5,35);cam.rotation_euler=(V(0,8.3,0)-cam.location).to_track_quat('-Z','Y').to_euler();cd.sensor_fit='VERTICAL';cd.angle_y=math.radians(34)
cd.dof.use_dof=True;cd.dof.focus_distance=34;cd.dof.aperture_fstop=.9
def area(loc,tgt,size,name):
    l=bpy.data.lights.new(name,'AREA');l.shape='DISK';l.size=size;o=bpy.data.objects.new(name,l);COL.objects.link(o);o.location=V(*loc);o.rotation_euler=(V(*tgt)-o.location).to_track_quat('-Z','Y').to_euler();return l
key=area((-12,24,20),(0,5,0),9,'key');rim=area((13,17,-7),(0,7,1),7,'rim');fill=area((12,8,24),(0,6,0),14,'fill');gl_=bpy.data.lights.new('g','POINT');gl_.shadow_soft_size=.9;go=bpy.data.objects.new('g',gl_);COL.objects.link(go)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;nt=wd.node_tree;bg=next(n for n in nt.nodes if n.type=='BACKGROUND');rp=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');mp=nt.nodes.new('ShaderNodeMapRange');mp.inputs[1].default_value=.18;mp.inputs[2].default_value=.82;nt.links.new(tc.outputs['Window'],sx.inputs[0]);nt.links.new(sx.outputs['Y'],mp.inputs[0]);nt.links.new(mp.outputs[0],rp.inputs[0])
lp=nt.nodes.new('ShaderNodeLightPath');b2=nt.nodes.new('ShaderNodeBackground');mxs=nt.nodes.new('ShaderNodeMixShader');out=next(n for n in nt.nodes if n.type=='OUTPUT_WORLD');nt.links.new(rp.outputs[0],bg.inputs[0]);nt.links.new(lp.outputs['Is Camera Ray'],mxs.inputs[0]);nt.links.new(b2.outputs[0],mxs.inputs[1]);nt.links.new(bg.outputs[0],mxs.inputs[2]);nt.links.new(mxs.outputs[0],out.inputs[0]);rp.color_ramp.elements.new(.5)
WIN=[('#f6b93c','#ffd98c','#ffeec9'),('#ee8088','#fcb7b8','#ffe0da'),('#78b578','#b3d9a6','#e3f2d2'),('#ea8a50','#fbbf94','#ffe4cd'),('#5f9fc4','#a9d1e6','#dff0f5'),('#bd7cb4','#e2b4da','#f7e0f1'),('#b09a62','#dccb98','#f2ead0'),('#ea6d5c','#f9ab96','#ffdccb')]
def setf(f):
    k=f//26;d=f-(k*26+13);win=d==0;dr=1 if k%2 else -1;near=max(0,1+d/7) if d<0 else math.exp(-d/3.2);near=0 if near<.03 else near;ph=f/52*6.28318
    an=.35*math.sin(d/26*math.pi)*dr;coin.rotation_euler=(0,-an,0);x=math.sin(an)*LL
    for o in rope.children:o.hide_render=win
    for o in beads:o.hide_render=win
    bb.inputs['Emission Strength'].default_value=1.6+near*3
    vis(ring,win)
    look=lambda v:max(-1,min(1,v))
    pose(M,'win' if win else 'gasp' if near>.12 else 'idle',.1 if win else .05*math.sin(ph*4)-near*.13,0 if win else x*.012,look(x/3));M['G'].location=V(0,3.8 if win else 3.4,-.4)
    for i,h in enumerate(CH):
        w=math.sin(ph*4+h['ph']);p=h['p'];pose(h,'win' if win else 'gasp' if near>.12 else 'idle',[.14,-.08,.08][i%3] if win else .06*w-near*.1,(.12 if i%2 else -.12) if win else .03*w,look((x-p[0])/4));h['G'].location=V(p[0],p[1]+(((.6,.35)[i%2] if i<6 else (.12,.3)[i%2]) if win else 0),p[2])
    for o,X,Y,Zz,p,r in bub:q=.12*math.sin(ph*2+p);o.location=V(X+math.sin(ph+p)*.25,Y+math.sin(ph+p*2)*.35,Zz);o.scale=(r*(1+q),r*(1+q),r*(1-q))
    rg=random.Random(91+k)
    for o in conf:
        o.hide_render=not win;a=rg.random()*6.283;qv=3.6+rg.random()*8.5;X,Y,Zz=math.cos(a)*qv*.75,10.5+math.sin(a)*qv,rg.random()*8-2;o.location=V(X,Y,Zz);o.rotation_euler=(rg.random()*6,rg.random()*6,rg.random()*6)
        if win and ((abs(X)<4.3 and 13.2<Y) or (abs(X)<4 and Y>4) or Y<4.5):o.hide_render=True
    if win:
        a,b,c=WIN[k%8];cs=(c,'#%02x%02x%02x'%tuple(int((int(b[q:q+2],16)+int(c[q:q+2],16))/2) for q in(1,3,5)),b);db.inputs['Base Color'].default_value=L4(c);amb=('#f4f1ff',.62);key.color=lin('#fff6ea');key.energy=3300;rim.color=lin('#ffe2c0');rim.energy=1500;fill.color=lin('#ffe9e0');fill.energy=700;gl_.energy=260
    else:cs=('#ffd9cf','#cdb4e0','#9a8cc8');amb=('#cfc2ea',.62);key.color=lin('#ffe3dc');key.energy=2700;rim.color=lin('#ff9fc0');rim.energy=2600;fill.color=lin('#a58cff');fill.energy=800;gl_.energy=380+900*near
    for i,h in enumerate(cs):e=rp.color_ramp.elements[i];e.position=(0,.45,1)[i];e.color=L4(h)
    b2.inputs[0].default_value=L4(amb[0]);b2.inputs[1].default_value=amb[1];gl_.color=lin('#ffc667');go.location=V(x if not win else 0,HY-1.1 if not win else HY-1.6,3.6);bg.inputs[1].default_value=1
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;cy.diffuse_bounces=3;cy.glossy_bounces=3;cy.transmission_bounces=2;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=4;sc.render.use_persistent_data=True
sc.render.film_transparent=False;sc.view_settings.view_transform='Khronos PBR Neutral';sc.render.image_settings.file_format='PNG';sc.render.resolution_x,sc.render.resolution_y=1080,1920
if '--v' in sys.argv:sc.render.threads_mode='AUTO'
if __name__=='__main__':
    import time,os
    A=sys.argv;S=int(A[A.index('--s')+1]);sc.render.resolution_percentage=int(A[A.index('--p')+1]);cy.samples=S;outd=A[A.index('--o')+1];os.makedirs(outd,exist_ok=True)
    fr=A[A.index('--f')+1];fr=[int(v) for v in fr.split(',')]
    for f in fr:
        fn=f'{outd}/{f:03d}.png'
        if os.path.exists(fn):continue
        t=time.time();setf(f);sc.render.filepath='/tmp/_%d.png'%os.getpid();bpy.ops.render.render(write_still=True);os.replace(sc.render.filepath,fn);print('FRAME',f,round(time.time()-t,1),'s',flush=True)
