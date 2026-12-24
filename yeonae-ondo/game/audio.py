# python3 audio.py out.wav B|C seed "43:67,71,74,79;48:67,72,76,79;40:67,71,76,79;50:66,69,74,78"
# 6.933초 루프. 성공 프레임(13+26k)/30초마다 킥+벨. 코드 4개(베이스:화음 4음 MIDI)를 두 번 돈다. B=통통 튀는 마림바, C=오락실 아르페지오
import sys,wave,numpy as np
name,style,seed,prog=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
ch=[(int(a.split(':')[0]),[int(v) for v in a.split(':')[1].split(',')]) for a in prog.split(';')]*2
assert len(ch)==8 and all(len(c)==4 for _,c in ch)
lead=[[0,None,2,1,None,3,2,None],[3,None,2,None,1,2,0,None]] if style=='B' else [[0,1,2,3,2,1,2,3],[3,2,1,0,1,2,3,2]]
R=48000;n=int(R*208/30);b=26/30;T=lambda d:np.arange(int(R*d))/R;m=lambda k:440*2**((k-69)/12)
o=np.zeros((n,2));rg=np.random.default_rng(seed)
def add(t,x,v,p=0):
    i=(int(round(t*R))+np.arange(len(x)))%n
    np.add.at(o[:,0],i,x*v*(1-p*.5));np.add.at(o[:,1],i,x*v*(1+p*.5))
def kick():
    t=T(.32);return np.sin(2*np.pi*(48*t+7*(1-np.exp(-t*32))))*np.exp(-t*9)
def clap():
    t=T(.16);x=rg.standard_normal(len(t));return (x-np.roll(x,2))*np.exp(-t*28)
def hat():
    t=T(.06);return np.diff(rg.standard_normal(len(t)+1))*np.exp(-t*90)
def tone(f,d,dec,h):
    t=T(d);return sum(np.sin(2*np.pi*f*k*t)*a for k,a in h)*np.exp(-t*dec)*np.minimum(1,t*500)*np.minimum(1,(d-t)*200)
def bell(f):
    t=T(.5);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*14))*np.exp(-t*8)
def sweep(a,z,d):
    t=T(d);f=a+(z-a)*(t/d)**.6;return np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/d)
sqh=[(k,1/k) for k in(1,3,5,7)];mar=[(1,1),(4,.35),(9,.1)]
for k,(ba,c) in enumerate(ch):
    t=(13+26*k)/30;add(t,kick(),1);add(t+b/2,clap(),.3)
    for q in range(8):add(t+b*q/8,hat(),.12 if q%2==0 else .05,(-1)**q*.5)
    if style=='B':
        add(t+b/2,sweep(170,640,.24),.34,.5 if k%2 else -.5);add(t+b/2,kick(),.5)
        for q in(0,1,2.5,3):add(t+b*q/4,tone(m(ba),.17,7,sqh),.2)
        for q,j in enumerate(lead[k%2]):
            if j is not None:add(t+b*q/8,tone(m(c[j]),.25,13,mar),.24,(-1)**q*.5)
    else:
        add(t+b*.75,kick(),.45)
        for q in range(4):add(t+b*(q+.5)/4,tone(m(ba+(12 if q%2 else 0)),.14,8,sqh),.19)
        for q in range(8):add(t+b*q/8,tone(m(c[lead[k%2][q]]),.1,20,sqh),.09,(-1)**q*.7)
        add(t-.2,sweep(300,900,.19),.1)
    for j,z in enumerate(c+[c[0]+24]):add(t+.035*j,bell(m(z+12)),.13,(j-2)*.3)
o=np.tanh(o);o*=.84/abs(o).max()
w=wave.open(name,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
