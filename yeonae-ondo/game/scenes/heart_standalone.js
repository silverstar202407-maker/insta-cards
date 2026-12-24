// A안(하트 끼우기). common.js 없이 단독으로 도는 원본. 참고용
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const W=1080,H=1920,BEAT=26,A=.37,PY=22.6,L=11,cv=document.getElementById('c'),g=cv.getContext('2d');
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NoToneMapping;
const S=new THREE.Scene(),cam=new THREE.PerspectiveCamera(34,W/H,1,200);cam.position.set(0,11.5,35);cam.lookAt(0,8.3,0);
S.environment=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
const hemi=new THREE.HemisphereLight('#fff','#88a',1),sun=new THREE.DirectionalLight('#fff',2);sun.position.set(-9,26,22);sun.target.position.set(0,3,0);S.add(hemi,sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-16,right:16,top:20,bottom:-16,near:1,far:70});sun.shadow.bias=-.0006;sun.shadow.normalBias=.04;sun.shadow.radius=4;
const glow=new THREE.PointLight('#ff6fa5',0,30,1.2);glow.position.set(0,8.6,3.5);S.add(glow);
const mats=[];function M(col,ice=.55,o={}){const m=new THREE.MeshStandardMaterial({color:col,roughness:.42,metalness:0,envMapIntensity:.55,...o});m.userData={a:new THREE.Color(col),ice};mats.push(m);return m}
const box=(w,h,d,m,x=0,y=0,z=0,r=.1)=>{const o=new THREE.Mesh(new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01)),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const cyl=(r,h,m,x,y,z,n=24)=>{const o=new THREE.Mesh(new THREE.CylinderGeometry(r,r,h,n),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const studG=new THREE.CylinderGeometry(.3,.3,.18,18);
function studs(p,w,d,y,m,cx=0,cz=0){const nx=Math.floor(w),nz=Math.floor(d),I=new THREE.InstancedMesh(studG,m,nx*nz),q=new THREE.Matrix4();let k=0;for(let i=0;i<nx;i++)for(let j=0;j<nz;j++)I.setMatrixAt(k++,q.makeTranslation(cx-nx/2+.5+i,y+.08,cz-nz/2+.5+j));I.castShadow=I.receiveShadow=true;p.add(I)}
let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
// 땅
const grass=M('#59c96b',.75);S.add(box(26,1,30,grass,0,-.5,2));studs(S,26,30,0,grass,0,2);
const path=M('#ffd9e6',.6);S.add(box(7,.24,16,path,0,.06,8,.05));studs(S,7,16,.18,path,0,8);
// 옆 블록 탑과 나무
const PAL=['#ff8a3d','#ffd23f','#45b7ff','#a477ff','#ff6b9d','#3ddcb0'];
for(const s of[-1,1]){for(let i=0;i<5;i++){const h=2+i*1.7,m=M(PAL[(i+(s>0?3:0))%6],.6);const o=box(3,h,3,m,s*(6.2+i*.9),h/2,-5-i*2.6);S.add(o);studs(S,3,3,h,m,o.position.x,o.position.z)}
 const t=new THREE.Group();t.add(box(.8,3,.8,M('#9a6037'),0,1.5,0));const lf=M('#ff9ec4',.75);t.add(box(3,1.6,3,lf,0,3.4,0,.18),box(2.1,1.3,2.1,lf,0,4.75,0,.18),box(1.1,.8,1.1,lf,0,5.75,0,.15));t.position.set(s*6.6,0,-1.5);S.add(t)}
// 구름
const cl=new THREE.MeshBasicMaterial({color:'#fff'});for(const q of[[-6,19.5,-14,1.3],[7,17.6,-16,1.5],[-8.6,13.2,-18,1.1],[8.8,12.2,-15,1]]){const c=new THREE.Group();[[0,0,3,1.2],[1.6,-.2,2,.9],[-1.6,-.1,2,.8],[.2,.7,1.7,1]].forEach(b=>c.add(new THREE.Mesh(new RoundedBoxGeometry(b[2],b[3],1.4,2,.2),cl).translateX(b[0]).translateY(b[1])));c.position.set(q[0],q[1],q[2]);c.scale.setScalar(q[3]);S.add(c)}
// 기계
const mach=new THREE.Group();S.add(mach);mach.position.set(0,1.25,-2.2);S.add(box(8.2,1.25,4,M('#ffc93c',.6),0,.62,-2,.12));const mb=M('#ff5d8f',.6),mw=M('#fff4f7',.5),my=M('#ffc93c',.6);
mach.add(box(6.6,7,2.6,mb,0,3.5,0,.22),box(7.3,.7,3,mw,0,7.2,0,.15),box(7.3,.7,3,mw,0,.35,0,.15),box(5.9,2.5,.3,my,0,5.35,1.32,.12));
const pc=document.createElement('canvas');pc.width=1100;pc.height=430;const pg=pc.getContext('2d'),pt=new THREE.CanvasTexture(pc);pt.colorSpace=THREE.SRGBColorSpace;pt.anisotropy=8;
const pm=new THREE.Mesh(new THREE.PlaneGeometry(5.45,2.13),new THREE.MeshBasicMaterial({map:pt}));pm.position.set(0,5.35,1.485);mach.add(pm);
for(const s of[-1,1])for(let i=0;i<3;i++)mach.add(cyl(.2,.3,my,s*2.95,1.4+i*1.1,1.3).rotateX(Math.PI/2));
// 하트 받침
mach.add(box(1.6,.8,1.4,my,0,7.9,.3,.12));
// 온도계
const therm=[];for(const s of[-1,1]){const t=new THREE.Group();t.position.set(s*4.75,0,-1.4);const wh=M('#ffffff',.5);t.add(box(1.7,10.2,1.1,wh,0,6.6,0,.5));const lm=new THREE.MeshBasicMaterial({color:'#5cc8ff'});const bg=new THREE.MeshBasicMaterial({color:'#2b3558'});
 t.add(new THREE.Mesh(new RoundedBoxGeometry(.8,8.2,.2,3,.09),bg).translateY(7.1).translateZ(.52));const lq=new THREE.Mesh(new THREE.BoxGeometry(.56,1,.2),lm);lq.position.z=.6;t.add(lq);
 const b=new THREE.Mesh(new THREE.SphereGeometry(1.25,32,20),wh);b.position.y=1.75;b.castShadow=true;t.add(b);const b2=new THREE.Mesh(new THREE.SphereGeometry(.95,32,20),lm);b2.position.set(0,1.75,.52);t.add(b2);
 for(let i=0;i<8;i++)t.add(new THREE.Mesh(new THREE.BoxGeometry(i%2?.22:.36,.08,.1),bg).translateX(s*-.62).translateY(3.8+i*.93).translateZ(.56));S.add(t);therm.push({lq,lm})}
// 하트
const hp=t=>[.16*Math.pow(Math.sin(t),3)*10,(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t))*.1];
const sh=new THREE.Shape();for(let i=0;i<=80;i++){const p=hp(i/80*6.2832);i?sh.lineTo(...p):sh.moveTo(...p)}
const hg=new THREE.ExtrudeGeometry(sh,{depth:.5,bevelEnabled:true,bevelSize:.14,bevelThickness:.2,bevelSegments:5});hg.translate(0,.15,-.25);
const HY=11.55,HZ=0,heart=new THREE.Group(),hm=new THREE.MeshStandardMaterial({color:'#ff3f6e',roughness:.25,envMapIntensity:.9,emissive:'#ff2d63',emissiveIntensity:.25});heart.position.set(0,PY,HZ);S.add(heart);
const hmesh=new THREE.Mesh(hg,hm);hmesh.position.y=-L;hmesh.castShadow=true;heart.add(hmesh);
const rm=new THREE.MeshStandardMaterial({color:'#f3e3ff',roughness:.5});heart.add(cyl(.09,L-1.2,rm,0,-(L-1.2)/2,0),box(.7,.42,.7,new THREE.MeshStandardMaterial({color:'#ffc93c',roughness:.3}),0,-L+1.1,0,.1));
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'}),out=new THREE.Group();out.position.set(0,HY+.15,HZ);S.add(out);
{const pts=[];let ac=0,pv=null;for(let i=0;i<=2000;i++){const p=hp(i/2000*6.2832).map(v=>v*1.17);if(pv)ac+=Math.hypot(p[0]-pv[0],p[1]-pv[1]);pts.push([...p,ac]);pv=p}const n=38;for(let k=0;k<n;k++){const p=pts.find(q=>q[2]>=ac*k/n);const c=new THREE.Mesh(new RoundedBoxGeometry(.17,.17,.17,2,.04),om);c.position.set(p[0],p[1],0);out.add(c)}}
// 블록 캐릭터
const av=[];function avatar(o){const G=new THREE.Group(),sk=M(o.skin,.45),st=M(o.top,.45),pn=M(o.pants||'#39446b',.45),hr=M(o.hair,.4),ac=M(o.acc||'#ffc93c',.45);
 const body=new THREE.Group();G.add(body);body.add(box(1.9,1.9,1.05,st,0,2.55,0,.12));for(const s of[-1,1]){body.add(box(.9,1.65,.98,pn,s*.48,.82,0,.1),box(.94,.4,1.2,M('#ffffff',.5),s*.48,.2,.08,.1))}
 if(o.heart){const m=new THREE.Mesh(hg,M('#fff',.4));m.scale.set(.27,.27,.1);m.position.set(0,2.6,.55);body.add(m)}
 const arms=[-1,1].map(s=>{const a=new THREE.Group();a.position.set(s*1.4,3.3,0);a.add(box(.82,1.25,.92,st,0,-.45,0,.12),box(.8,.75,.88,sk,0,-1.4,0,.14));body.add(a);return a});
 const h=new THREE.Group();h.position.y=3.55;body.add(h);h.add(box(2.15,1.95,1.9,sk,0,1,0,.42));
 const fc=document.createElement('canvas');fc.width=fc.height=320;const ft=new THREE.CanvasTexture(fc);ft.colorSpace=THREE.SRGBColorSpace;const f=new THREE.Mesh(new THREE.PlaneGeometry(1.9,1.9),new THREE.MeshBasicMaterial({map:ft,transparent:true}));f.position.set(0,.95,.965);h.add(f);
 const cap=()=>h.add(box(2.35,.7,2.1,hr,0,1.85,-.04,.25),box(2.35,1.35,.75,hr,0,1.2,-.72,.2)),bang=()=>[-.72,-.05,.62].forEach((x,i)=>h.add(box(.72,.42+.12*(i%2),.3,hr,x,1.62,.95,.1)));
 const T=o.type;if(T!='beanie'&&T!='cap'){cap();bang()}
 if(T=='pig')for(const s of[-1,1])h.add(box(.5,.35,.5,ac,s*1.25,1.55,-.2),box(.72,1.7,.72,hr,s*1.5,.75,-.2,.22));
 if(T=='long')for(const s of[-1,1])h.add(box(.42,2.3,1.2,hr,s*1.12,.55,-.35,.15));if(T=='long')h.add(box(2.3,2.6,.5,hr,0,.4,-.95,.15));
 if(T=='bun')h.add(box(1.05,.95,1.05,hr,0,2.55,-.1,.35),box(.75,.22,.75,ac,0,2.12,-.1));
 if(T=='spike')[-.75,0,.75].forEach((x,i)=>{const b=box(.7,.9,.8,hr,x,2.25+.15*(i==1),0,.1);b.rotation.z=-x*.45;h.add(b)});
 if(T=='curl')for(let i=0;i<9;i++)h.add(box(.85,.8,.85,hr,(i%3-1)*.82,2.05+(i%2)*.18,(Math.floor(i/3)-1)*.7,.3));
 if(T=='beanie')h.add(box(2.36,.95,2.12,ac,0,1.95,0,.35),box(2.45,.42,2.22,M('#fff',.5),0,1.55,0,.15),box(.6,.6,.6,M('#fff',.5),0,2.65,0,.25));
 if(T=='cap')h.add(box(2.33,.8,2.1,ac,0,1.9,0,.3),box(1.9,.2,1,ac,0,1.6,1.35,.1));
 if(T=='cat')for(const s of[-1,1]){const c=new THREE.Mesh(new THREE.ConeGeometry(.5,.85,4),ac);c.position.set(s*.72,2.55,0);c.rotation.y=Math.PI/4;c.castShadow=true;h.add(c)}
 if(o.phones){for(const s of[-1,1])h.add(box(.4,.95,.95,ac,s*1.2,1,0,.18));h.add(box(2.6,.24,.5,ac,0,2.32,0,.1))}
 G.position.set(o.x,o.y||0,o.z);G.scale.setScalar(o.s||1);G.rotation.y=-o.x*.045;S.add(G);av.push({G,body,arms,h,fc,ft,o,ph:rnd()*6.28,j:.5+rnd()*1.1});}
const K=['#ffd9b8','#f2bd92','#c98a5e','#ffe2cc','#8f5c3e'];
[{x:0,z:9,s:.84,type:'pig',hair:'#6b3b2a',skin:K[0],top:'#ff4f7d',pants:'#4a5fd0',heart:1,acc:'#ffd23f'},
{x:-2.95,z:7.8,s:.76,type:'beanie',hair:'#333',skin:K[1],top:'#3f8cff',pants:'#2f3550',acc:'#ffa62b'},{x:2.95,z:7.8,s:.76,type:'cat',hair:'#7b5be0',skin:K[3],top:'#ffd23f',pants:'#ff7bac',acc:'#ff7bac'},
{x:-1.6,z:5,y:.6,s:.68,type:'spike',hair:'#ffb52e',skin:K[3],top:'#27c08a'},{x:1.6,z:5,y:.6,s:.68,type:'curl',hair:'#3a2420',skin:K[4],top:'#ff8a3d',phones:1,acc:'#45d0ff'},{x:-4.3,z:5,y:.6,s:.68,type:'long',hair:'#c9482f',skin:K[0],top:'#a477ff'},{x:4.3,z:5,y:.6,s:.68,type:'cap',hair:'#222',skin:K[2],top:'#ff5d5d',acc:'#38b6ff'},
{x:-3,z:2.3,y:1.2,s:.62,type:'bun',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:1.2,s:.62,type:'long',hair:'#ffd98a',skin:K[3],top:'#3ddcb0'},{x:0,z:2.3,y:1.2,s:.62,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'},{x:-5.5,z:2.3,y:1.2,s:.62,type:'curl',hair:'#e0703a',skin:K[3],top:'#45b7ff'},{x:5.5,z:2.3,y:1.2,s:.62,type:'spike',hair:'#4a6cff',skin:K[1],top:'#ffd23f'}].forEach(avatar);
S.add(box(15,.6,2.6,M('#7fd4ff',.6),0,.3,5,.1),box(15,1.2,2.6,M('#b79bff',.6),0,.6,2.4,.1));
// 눈/꽃가루
const snowM=new THREE.MeshBasicMaterial({color:'#fff'}),snow=[];for(let i=0;i<90;i++){const o=new THREE.Mesh(new THREE.BoxGeometry(.13,.13,.13),snowM);o.userData=[rnd()*16-8,rnd()*21,rnd()*18-6,rnd()*6];S.add(o);snow.push(o)}
const conf=[];for(let i=0;i<130;i++){const o=new THREE.Mesh(i%4==0?hg:new RoundedBoxGeometry(.34,.34,.34,2,.06),new THREE.MeshStandardMaterial({color:PAL[i%6],roughness:.4}));if(i%4==0){o.scale.setScalar(.17);o.material.color.set('#ff4f86')}S.add(o);conf.push(o)}
const rays=new THREE.Group();[[-7.5,17,2.1],[6.8,18.5,2.6],[-2.5,20.5,1.3],[2.6,16.2,1.1],[-8.8,10.5,2.7],[8.6,11.8,2.2],[-4.6,13.2,1.2],[4.9,14.2,1.5],[-6.2,6.4,1.6],[6.4,6.8,1.9],[0,13,1.7],[-9.4,3,1.4],[9.6,3.6,1.3]].forEach((q,i)=>{const m=new THREE.Mesh(new THREE.ShapeGeometry(sh,24),new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:i%2?.42:.28,depthWrite:false}));m.scale.setScalar(q[2]*.75);m.position.set(q[0]*1.15,q[1],-20-i*.1);m.rotation.z=(i%5-2)*.14;rays.add(m)});S.add(rays);
const RES=[['99°C','불꽃 직진형','좋아하면 절대 못 숨겨요',1,'#ff4b3a','#ff9d6c'],['36.5°C','포근 안정형','옆에 있으면 마음이 놓여요',.5,'#ff9a2e','#ffd07a'],['-10°C','철벽 방어형','마음 여는 데 오래 걸려요',.1,'#2f8dff','#8fd6ff'],['80°C','올인 헌신형','다 퍼줘도 아깝지 않아요',.84,'#ff3f7f','#ff9cc0'],['20°C','썸 장인형','사귀기 직전이 제일 설레요',.36,'#19b98c','#93ecc9'],['50°C','밀당 고수형','다가갔다가 슬쩍 멀어져요',.62,'#9b5cff','#cfaeff'],['0°C','급속 냉각형','가까워지면 도망가고 싶어요',.17,'#1fa9e0','#a5ecff'],['70°C','은근 집착형','답장 시간까지 다 기억해요',.76,'#e8489e','#ffa9dc']];
const skc=document.createElement('canvas');skc.width=4;skc.height=512;const sg=skc.getContext('2d'),skt=new THREE.CanvasTexture(skc);skt.colorSpace=THREE.SRGBColorSpace;S.background=skt;
const ICE=new THREE.Color('#5d79b8');
function face(a,win,near,hx){const c=a.fc.getContext('2d'),dk='#2a1a2e';c.clearRect(0,0,320,320);c.lineCap='round';c.fillStyle=win?'#ff6f8f99':'#7fb4ff66';for(const s of[-1,1]){c.beginPath();c.ellipse(160+s*108,200,26,16,0,0,7);c.fill()}
 for(const s of[-1,1]){const x=160+s*62;if(win){c.strokeStyle=dk;c.lineWidth=17;c.beginPath();c.arc(x,160,29,Math.PI*1.1,Math.PI*1.9);c.stroke()}
 else{const r=34+near*9;c.fillStyle='#fff';c.beginPath();c.ellipse(x,148,r,r+6,0,0,7);c.fill();c.lineWidth=7;c.strokeStyle=dk;c.stroke();const lx=Math.max(-1,Math.min(1,(hx-a.o.x)/4));c.fillStyle=dk;c.beginPath();c.arc(x+lx*14,148-14,17,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x+lx*14+5,128,6,0,7);c.fill();
  c.lineWidth=12;c.beginPath();c.moveTo(x-s*26,88-near*8);c.lineTo(x+s*26,102-near*8);c.stroke()}}
 if(win){c.fillStyle='#8d1636';c.beginPath();c.moveTo(108,200);c.quadraticCurveTo(160,214,212,200);c.quadraticCurveTo(206,274,160,274);c.quadraticCurveTo(114,274,108,200);c.fill();c.fillStyle='#ff8a9d';c.beginPath();c.ellipse(160,256,26,13,0,0,7);c.fill()}
 else if(near>.12){c.fillStyle='#5b1a35';c.beginPath();c.ellipse(160,232,15+near*13,10+near*28,0,0,7);c.fill()}
 else{c.strokeStyle=dk;c.lineWidth=11;c.beginPath();for(let i=0;i<=6;i++)c[i?'lineTo':'moveTo'](118+i*14,226+(i%2?9:-9));c.lineJoin='round';c.stroke()}a.ft.needsUpdate=true}
function txt(s,y,sz,col,f,sw,x=540,k='#2a1546'){g.font=`${sz}px ${f}`;g.textAlign='center';g.textBaseline='alphabetic';g.lineJoin='round';g.lineWidth=sw;g.strokeStyle=k;g.strokeText(s,x,y+sw*.22);g.strokeText(s,x,y);g.fillStyle=col;g.fillText(s,x,y)}
function duo(a,b,y,sz,ca,cb){g.font=sz+'px BHS';const wa=g.measureText(a).width,wb=g.measureText(b).width,x=540-(wa+wb)/2;txt(a,y,sz,ca,'BHS',24,x+wa/2);txt(b,y,sz,cb,'BHS',24,x+wa+wb/2)}
function pill(s,y,bg){g.font='38px JUA';const w=g.measureText(s).width+64;g.fillStyle='#2a1546';g.beginPath();g.roundRect(540-w/2-6,y-46,w+12,80,28);g.fill();g.fillStyle=bg;g.beginPath();g.roundRect(540-w/2,y-46,w,66,24);g.fill();g.fillStyle='#fff';g.textAlign='center';g.fillText(s,540,y)}
window.draw=(f,cover)=>{const k=Math.floor(f/BEAT),d=f-(k*BEAT+13),win=!cover&&d===0,ang=cover?.2:A*Math.sin(d/BEAT*Math.PI)*(k%2?1:-1);let near=cover?.95:d<0?Math.max(0,1+d/7):Math.exp(-d/3.2);if(near<.03)near=0;const r=RES[k%8],ph=f/52*6.2832;
 for(const m of mats){m.color.copy(m.userData.a);if(!win){const l=.3*m.color.r+.59*m.color.g+.11*m.color.b;m.color.lerp(new THREE.Color(ICE).multiplyScalar(.45+l*1.15),m.userData.ice*(1-near*.18))}}
 hemi.color.set(win?'#fff':'#9db8ff');hemi.groundColor.set(win?'#ffc4d8':'#27346b');hemi.intensity=win?1:.8;sun.color.set(win?'#fff3dd':'#a9c0ff');sun.intensity=win?1.75:1.3;S.environmentIntensity=win?1:.45;for(const m of mats)m.envMapIntensity=win?.55:.25;glow.intensity=win?14:near*32;
 const q=sg.createLinearGradient(0,0,0,512);if(win){q.addColorStop(0,r[4]);q.addColorStop(.75,r[5]);q.addColorStop(1,'#fff')}else{q.addColorStop(0,'#141a4a');q.addColorStop(.6,'#35509c');q.addColorStop(1,'#7fa4dc')}sg.fillStyle=q;sg.fillRect(0,0,4,512);skt.needsUpdate=true;
 rays.visible=win;cl.color.set(win?'#ffffff':'#5a74b8');heart.rotation.z=ang;hm.emissiveIntensity=win?.75:.25+near*.2;out.visible=!win;om.color.set('#ffd86b').lerp(new THREE.Color('#fff'),near*.5);const os=1+near*.03;out.scale.set(os,os,1);
 for(const t of therm){const lv=win?r[3]:.06+.03*near;t.lq.scale.y=.6+lv*7.4;t.lq.position.y=2.9+(.6+lv*7.4)/2;t.lm.color.set(win?r[4]:'#5cc8ff')}
 pg.fillStyle=win?'#fff8ea':'#0c1230';pg.fillRect(0,0,1100,430);pg.textAlign='center';pg.textBaseline='middle';if(win){pg.fillStyle=r[4];pg.font='300px BHS';pg.fillText(r[0],550,232)}else{pg.fillStyle='#6fd0ff';pg.font='185px BHS';pg.fillText('측정 불가',550,170);pg.fillStyle='#ff6f9c';pg.font='82px JUA';pg.fillText('하트를 끼워 주세요',550,335)}pt.needsUpdate=true;
 const hx=Math.sin(ang)*L;av.forEach((a,i)=>{const sv=Math.sin(ph*13+a.ph)*.035*(1-near);face(a,win,near,hx);a.body.position.set(win?0:sv,win?a.j:near*.12,0);a.body.rotation.z=win?(i%2?.09:-.09):0;a.h.rotation.set(win?-.12:-.1-near*.08,win?0:Math.max(-.35,Math.min(.35,(hx-a.o.x)*.05)),win?(i%2?-.1:.1):sv);
  a.arms.forEach((m,j)=>{const s=j?1:-1;if(win)m.rotation.set(-.15,0,s*(2.65+.2*Math.sin(a.ph)));else m.rotation.set(-1.75-near*.55,0,-s*(.42-near*.2))})});
 snow.forEach(o=>{const u=o.userData;o.visible=!win;o.position.set(u[0]+Math.sin(ph+u[3])*.4,((u[1]-f/52*21)%21+21)%21,u[2]);o.rotation.set(ph+u[3],ph,0)});
 sd=991+k*77;conf.forEach(o=>{o.visible=win;const a=rnd()*6.283,q=3.4+rnd()*8;let x=Math.cos(a)*q*.75,y=11+Math.sin(a)*q,z=rnd()*9-1;const v=o.position.set(x,y,z).clone().project(cam);const px=(v.x+1)*540,py=(1-v.y)*960;if((py<520&&py>150&&px>90&&px<990)||(py>860&&py<1230&&px>220&&px<860)||py>1250)o.visible=false;o.rotation.set(rnd()*6,rnd()*6,rnd()*6)});
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff4f86');duo('내 ','연애온도는?',385,140,'#fff','#ffd84a')}
 else if(win){pill('내 연애온도는 '+r[0],235,r[4]);txt(r[1],392,138,'#fff','BHS',26);txt(r[2],474,52,'#fff3b0','JUA',16)}
 else{pill('연애온도 측정 게임',235,'#ff4f86');duo('하트가 맞을 때 ','멈춰!',365,108,'#fff','#ffd84a');txt('멈춘 화면이 내 연애 유형!',447,50,'#dff1ff','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
