import sys
GM=sys.argv[sys.argv.index('--g')+1]
src=open('/home/claude/hq/scene2.py').read()
src=src.replace("mn=kind=='main'","mn=kind in('main','love');PC='#F7A3AE' if kind=='love' else '#F7B46C'").replace("c=mixin(c,'#F7B46C'","c=mixin(c,PC").replace("S(H if not mn else '#F7B46C')","S(H if not mn else PC)").replace("P2=dict(main=","P2=dict(love='#FFF4E4',main=")
CUT=src.index("if __name__=='__main__':");exec(src[:CUT]);base=setf
def heart(s_,m,par=None):
    me=sphere_mesh(96,48);n=len(me.vertices);co=np.empty(n*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    q=np.sqrt(np.clip(1-co[:,2]**2,0,1));t=np.arctan2(co[:,0],co[:,1]);hx=np.sin(t)**3;hy=(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)+2.5)/16
    e=q**.8;me.vertices.foreach_set('co',np.c_[s_*hx*e,-s_*.42*co[:,2],s_*(hy*e)].reshape(-1));me.update()
    o=mk('h',me,m,par);md=o.modifiers.new('r','REMESH');md.mode='VOXEL';md.voxel_size=s_*.035;md.use_smooth_shade=True;md=o.modifiers.new('s','SMOOTH');md.factor=.5;md.iterations=8;return o
hpt=lambda t,s:(s*math.sin(t)**3,s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)+2.5)/16)
sl=lambda h:mat(h,.42,.5,.12,coat=.15)
def tm(f):
    k=f//26;d=f-(k*26+13);return k,d,d==0,(1 if k%2 else -1),f/52*6.28318
for c in po.children:pass
if GM=='tteok':
    def slab(m,par,y):
        o=tier(2.35,.95,m,y,0,.36);o.parent=par;return o
    st=empty(None,(0,3.9,-.4));cols=('#F7B3BC','#FFF6E6','#BFE0AE')
    for i,h in enumerate(cols):slab(sl(h),st,i*.95)
    for j,h in enumerate(cols):
        for i in range(9):a=math.pi*(i+.5)/9;ball(.1,.1,.06,mat('#C0594F' if j!=2 else '#FFF6E6',.4,.3,.1),math.cos(a)*2.33,j*.95+.47,math.sin(a)*2.33*.72,st)
    mv=empty();top=slab(sl('#FFD98C'),mv,0)
    for i in range(9):a=math.pi*(i+.5)/9;ball(.1,.1,.06,mat('#C0594F',.4,.3,.1),math.cos(a)*2.33,.47,math.sin(a)*2.33*.72,mv)
    M['G'].scale=(1.5,)*3
    for i,o in enumerate(beads):a=i/30*6.28318;o.location=V(math.cos(a)*2.55,6.95,-.4+math.sin(a)*2.55*.72)
    def setf(f):
        base(f);k,d,win,dr,ph=tm(f);vis(coin,False);near=max(0,1-abs(d)/7);x=0 if win else 4.0*math.sin(d/26*math.pi)*dr;y=6.72 if win else 7.05+.08*math.sin(ph*4)
        mv.location=V(x,y,-.4);mv.scale=(1.06,1.06,.88) if win else (1,1,1);M['G'].location=V(x,y+(1.15 if win else .9),-.4)
        pose(M,'win' if win else 'gasp' if near>.12 else 'idle',.12 if win else .05*math.sin(ph*4)-near*.1,0 if win else -.12*math.cos(d/26*math.pi)*dr,-x/4)
        go.location=V(x,y+1,4)
if GM=='hug':
    N=hamster('love');N['G'].scale=(1.72,)*3;M['G'].scale=(1.72,)*3
    ht=heart(1.7,mat('#F2707C',.25,.5,.1,coat=.6));ht.location=V(0,10.3,.6)
    hs=[heart(r*1.25,mat('#FF9CA6',.3,.4,.1,coat=.4)) for r in(.45,.36,.3,.4)]
    for o,p in zip(hs,((-2.4,10.9),(2.5,11.4),(-2.9,9.3),(3.0,9.5))):o.location=V(p[0],p[1],.2)
    for i,o in enumerate(beads):x,y=hpt(i/30*6.28318,1.55);o.location=V(x,10.3+y,.6)
    CP=[]
    for sg in(-1,1):
        g=empty();cloud([(0,0,0,1.75,.72,1.2),(-1.25,-.08,.1,1.0,.6,.9),(1.25,-.08,.1,1.0,.6,.9),(-.6,-.15,.75,.95,.6,.7),(.65,-.12,.75,.95,.6,.7)],g,(0,0,0),.07);CP.append(g)
    def setf(f):
        base(f);k,d,win,dr,ph=tm(f);vis(coin,False);vis(po,False);near=max(0,1-abs(d)/6);s=1.98 if win else 2.12+1.55*abs(math.sin(d/26*math.pi))
        ht.hide_render=not win
        for o in hs:o.hide_render=not win
        for h,sg in((M,-1),(N,1)):
            yy=4.75+(.2 if win else .1*math.sin(ph*4));h['G'].location=V(sg*s,yy,-.1);CP[0 if sg<0 else 1].location=V(sg*s,yy-.42,-.1);h['G'].rotation_euler=(0,0,sg*-.28 if win else sg*-.2)
            pose(h,'win' if win else 'gasp' if near>.3 else 'idle',.03 if win else .05*math.sin(ph*4)-near*.05,(-sg*.1) if win else -sg*.03,-sg*.9)
        go.location=V(0,9.6,4)
if GM=='gwiin':
    BC=['#D9574C','#F0A23C','#7DAF6B'];PB=[]
    def pouch(h):
        g=empty();m=mat(h,.5,.35,.4);ball(1,.92,.85,m,0,.9,0,g);ball(.62,.24,.52,m,0,1.86,0,g);tube([(math.cos(i/40*6.283)*.5,1.68,math.sin(i/40*6.283)*.42) for i in range(40)],.085,gd,g,True)
        for i in range(11):a=i/11*6.283;ball(.15,.22,.13,m,math.cos(a)*.55,2.02,math.sin(a)*.44,g)
        for i in range(5):ball(.17,.17,.08,mat('#fff6ee',.5,.4,.3),math.cos(i*1.2566+.3)*.21,.86+math.sin(i*1.2566+.3)*.21,.83,g)
        ball(.11,.11,.1,gd,0,.86,.9,g);return g
    for i in range(12):PB.append(pouch(BC[i%3]))
    for i,o in enumerate(beads):a=i/30*6.28318;o.location=V(math.cos(a)*1.5,.95,6.6+math.sin(a)*1.15)
    KS=['rat','ox','tiger','rabbit','dragon','snake','horse','sheep','monkey','rooster','dog','pig']
    M['G'].scale=(2.2,)*3
    def setf(f,z=None):
        base(f);k,d,win,dr,ph=tm(f);vis(coin,False);vis(po,False);near=max(0,1-abs(d)/6);z=k if z is None else z
        e=(f-13)/26
        for o,X,Y,Zz,p,rr in bub:q=.12*math.sin(ph*4+p);o.location=V(X+math.sin(ph*2+p)*.25,Y+math.sin(ph*2+p*2)*.35,Zz);o.scale=(rr*(1+q),rr*(1+q),rr*(1-q))
        for i,g in enumerate(PB):
            t=(i-e)*math.pi/6;x=math.sin(t)*5.0;zz=-.4+math.cos(t)*7.0;bp=ph*4+t*3;bob=.12*abs(math.sin(bp));fr=math.cos(t)
            g.location=V(x,.95+bob+(1-fr)*.1,zz);g.rotation_euler=(0,.06*math.sin(bp),0);s=.92;g.scale=(s*(1-.04*math.sin(bp)),)*2+(s*(1+.05*math.sin(bp)),)
        for h in CH:h['G'].location=V(0,-30,0)
        if win:
            j=k%12;PB[j].location=V(0,.8,6.7);PB[j].scale=(1.25,1.25,.95);h=hams[KS[z%12]];h['G'].location=V(0,2.25,6.9);h['G'].scale=(1.3,)*3;pose(h,'win',.08,0,0)
        pose(M,'win' if win else 'gasp' if near>.3 else 'idle',.1 if win else .05*math.sin(ph*4)-near*.1,0,0);go.location=V(0,5 if win else 3.4,11)
if __name__=='__main__':
    src2=src[CUT:];exec(src2.replace("setf(f);","setf(f);bpy.context.view_layer.update();"))
