ICE=new THREE.Color('#8791a3');
// 무대: 비밀 연구소 (흑연 회색·호박색 경고등·톱니바퀴·파이프). 하트 타이머의 바늘이 0에 오면 금 간 하트가 붙고 웃는다
const fl=M('#59c3c9',.45);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#ffd23f',.4),0,.3,5,.1),box(15,1.2,2.6,M('#7fe0d0',.4),0,.6,2.4,.1));
const pc=M('#2fa6b5',.45),cr=M('#fff6e6',.4),go=M('#ffc93c',.15),gy=M('#dfe6f2',.4),dk=M('#3a3f55',.3);
S.add(box(12.4,6.2,4.2,pc,0,3.1,-1.9,.2),box(13,.5,4.8,cr,0,6.25,-1.8,.14));
const L1=lcd(8.6,1.45,1290,218);L1.m.position.set(0,5.42,.72);S.add(box(9.1,1.85,.3,go,0,5.42,.54,.12),L1.m);
// 톱니바퀴
const gears=[];function gear(r,n,m,x,y,z,sp){const G=new THREE.Group(),c=cyl(r,.7,m,0,0,0,40);c.rotation.x=Math.PI/2;G.add(c);const h=cyl(r*.42,.9,dk,0,0,0,28);h.rotation.x=Math.PI/2;G.add(h);for(let i=0;i<n;i++){const a=i/n*6.2832,t=box(r*.42,r*.42,.66,m,Math.sin(a)*r*1.06,Math.cos(a)*r*1.06,0,.1);t.rotation.z=-a;G.add(t)}G.position.set(x,y,z);G.userData={sp:sp*6.2832/n*2};S.add(G);gears.push(G)}
gear(1.7,8,M('#ff8a3d',.35),-6.3,12.2,-5,1);gear(1.15,8,M('#ffd23f',.35),-7.1,9.1,-5,-1);gear(1.5,8,M('#a477ff',.35),6.5,12.5,-5,-1);gear(1.2,8,M('#3ddcb0',.35),7.1,9.5,-5,1);
// 천장 파이프와 경고등
const pp=M('#ff7b9c',.4),pb=M('#5fb8ff',.4);for(const[y,m]of[[20.6,pp],[21.7,pb]]){const c=cyl(.42,30,m,0,y,-7);c.rotation.z=Math.PI/2;S.add(c);for(const x of[-6,0,6]){const q=cyl(.6,.5,gy,x+(m==pb?1.6:0),y,-7);q.rotation.z=Math.PI/2;S.add(q)}}
const lampA=new THREE.MeshBasicMaterial(),lampB=new THREE.MeshBasicMaterial();for(const s of[-1,1]){S.add(cyl(.62,.4,dk,s*4.9,19.9,-6.4));const b=new THREE.Mesh(new THREE.SphereGeometry(.55,24,16),s<0?lampA:lampB);b.position.set(s*4.9,19.5,-6.4);S.add(b)}
// 하트 타이머
const CY=9.98,HS=1.98,dev=new THREE.Group();dev.position.set(0,CY,-.3);S.add(dev);
const bm=new THREE.MeshStandardMaterial({color:'#ff4f86',emissive:'#ff2d63',emissiveIntensity:.2,roughness:.3}),bd=new THREE.Mesh(hg,bm);bd.scale.set(HS,HS,1.1);bd.castShadow=bd.receiveShadow=true;dev.add(bd);
S.add(box(3.4,.5,1.8,go,0,6.72,-.3,.14),box(1.5,.7,.9,gy,0,7.1,-1.05,.14));
const DR=1.92,DY=.12,rim=new THREE.Mesh(new THREE.TorusGeometry(DR,.2,16,64),go);rim.position.set(0,DY,.72);rim.castShadow=true;dev.add(rim);
const D=lcd(1,1,768,768);D.m.geometry=new THREE.CircleGeometry(DR,64);D.m.position.set(0,DY,.76);dev.add(D.m);
// 금 (잠김일 때만)
const crack=new THREE.Group(),ck=new THREE.MeshBasicMaterial({color:'#3b1230'});
const cseg=p=>{for(let i=1;i<p.length;i++){const[a,b]=p[i-1],[c,e]=p[i],l=Math.hypot(c-a,e-b),m=box(.17,l+.14,.12,ck,(a+c)/2,(b+e)/2,.82,.05);m.castShadow=false;m.rotation.z=-Math.atan2(c-a,e-b);crack.add(m)}};
cseg([[-2.0,2.35],[-1.75,1.95],[-2.1,1.7],[-1.8,1.35]]);cseg([[2.55,1.5],[2.2,1.25],[2.5,.9],[2.12,.65]]);dev.add(crack);
// 붙인 자리 (성공)
const patch=new THREE.Group(),pw=M('#fff3d6',0),pd=M('#ffb86b',0);for(const[x,y,a]of[[-2.05,1.75,.7],[2.3,1.05,-.8]]){const G=new THREE.Group();G.add(box(1.25,.5,.16,pw,0,0,0,.2),box(.42,.42,.2,pd,0,0,0,.06));G.position.set(x,y,.86);G.rotation.z=a;patch.add(G)}dev.add(patch);
// 0 표시판
const Z=lcd(.82,.82,256,256);{const q=Z.g;q.fillStyle='#ffc93c';q.fillRect(0,0,256,256);q.fillStyle='#3a1a2e';q.font='250px BHS';q.textAlign='center';q.textBaseline='middle';q.fillText('0',128,142);Z.t.needsUpdate=true}
Z.m.position.set(0,2.72,1.02);dev.add(box(1.25,1.15,.5,go,0,2.72,.72,.2),Z.m);
// 바늘
const hand=new THREE.Group();hand.position.set(0,DY,1.0);dev.add(hand);hand.add(box(.3,1.5,.2,dk,0,.5,0,.08));const hubc=cyl(.36,.34,go,0,0,.05,32);hubc.rotation.x=Math.PI/2;hand.add(hubc);
const HR=1.32,hm=new THREE.MeshStandardMaterial({color:'#ff2f6e',emissive:'#ff2d63',emissiveIntensity:.3,roughness:.28}),tip=new THREE.Mesh(hg,hm);tip.castShadow=true;tip.position.set(0,HR,.1);hand.add(tip);
const om=new THREE.MeshBasicMaterial({color:'#6a2be0'}),op=[];for(let i=0;i<60;i++){const p=hp(i/60*6.2832);op.push([p[0]*.5,(p[1]+.15)*.5])}const out=dots(op,24,om,1.35,.12);out.position.y=DY+HR;dev.add(out);
// 색색 전선
const wires=[];[['#ffd23f',-1,.6,3.0],['#3ddcb0',-1,-.7,2.3],['#45b7ff',1,.6,3.0],['#a477ff',1,-.7,2.3]].forEach(([c,s,y,x],i)=>{const q=new THREE.CatmullRomCurve3([new THREE.Vector3(s*(x-.5),CY+y,-.5),new THREE.Vector3(s*(x+.7),CY+y-.1,-.6),new THREE.Vector3(s*(x+.55),CY-1.9,-.7),new THREE.Vector3(s*(x+(i%2?.1:.35)),6.5,-.9)]),t=new THREE.Mesh(new THREE.TubeGeometry(q,40,.13,10),M(c,.2));t.castShadow=true;S.add(t);S.add(box(.5,.4,.5,dk,s*(x+(i%2?.1:.35)),6.65,-.9,.08))});
FRONT.concat(MID,[{x:-3,z:2.3,y:.5,s:.6,type:'curl',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:.5,s:.6,type:'bun',hair:'#ffd98a',skin:K[3],top:'#45b7ff'},{x:0,z:2.3,y:.5,s:.6,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,s:o.s*.9}));const FR=av.slice();
avatar({x:-4.75,z:.4,s:.64,type:'bun',hair:'#7a3b22',skin:K[0],top:'#ffffff',pants:'#ff7bac',acc:'#ff4f86',heart:0});avatar({x:4.75,z:.4,s:.64,type:'spike',hair:'#2f2a55',skin:K[1],top:'#ffffff',pants:'#3f6fff'});
const me=av[av.length-2],pal=av[av.length-1];
// 고글·연구원 단추·도구
[me,pal].forEach((a,i)=>{const gl=M('#7fe3ff',.1),bt=M(i?'#3f8cff':'#ff4f86',.2);for(const s of[-1,1]){const c=cyl(.42,.3,go,s*.48,1.72,1.12,24);c.rotation.x=Math.PI/2;const e=cyl(.3,.34,gl,s*.48,1.72,1.14,24);e.rotation.x=Math.PI/2;a.h.add(c,e)}a.h.add(box(2.42,.24,2.2,dk,0,1.72,-.04,.08));for(const y of[3.1,2.6,2.1])a.body.add(box(.2,.2,.1,bt,0,y,.55,.04));
 const T=new THREE.Group();if(!i){T.add(box(.32,1.7,.28,M('#ff5d5d',.2),0,0,0,.1),box(.95,.4,.34,gy,0,.95,0,.1),box(.3,.6,.34,gy,-.34,1.3,0,.08),box(.3,.6,.34,gy,.34,1.3,0,.08))}else{const t=new THREE.Mesh(new THREE.TorusGeometry(.62,.14,12,36),go);t.position.y=1.35;t.castShadow=true;const e=cyl(.56,.08,gl,0,1.35,0,32);e.rotation.x=Math.PI/2;T.add(box(.26,1.3,.26,M('#7a4be8',.2),0,.1,0,.1),t,e)}a.body.add(T);a.T=T});
const RES=[['눈물의 치킨파','울면서도 다리는 양보 못 해','#ff4b7a','#ffb3c8','눈물 반 양념 반'],['새벽 대청소형','추억까지 싹 분리수거 중','#ff8a2e','#ffd48a','방이 모델하우스 됨'],['헬스장 출석왕','화나서 갔다가 신나서 다녀','#2f8dff','#a6dcff','관장님이 이름 외움'],['노래방 앙코르','이별 노래만 골라 3시간째','#19b98c','#a5f0d4','목소리 실종 신고'],['쿨한 척 장인','괜찮다면서 프로필은 확인','#9b5cff','#d9bcff','안 봤어 (3번 봄)'],['훌쩍 여행파','정신 차려 보니 바다 앞','#1fa9e0','#aeeaff','파도야 다 가져가'],['친구 소환술사','단톡방에 비상벨부터 울려','#e8489e','#ffb7e0','10분 만에 전원 집합'],['해체 대성공!','이제 내가 제일 소중해','#e8343f','#ffb0a0','남은 미련 0%']];
function dial(win){const q=D.g;q.fillStyle='#fffaf0';q.fillRect(0,0,768,768);q.textAlign='center';q.textBaseline='middle';
 if(win){q.lineCap='round';q.strokeStyle='#3a1a2e';q.lineWidth=30;for(const s of[-1,1]){q.beginPath();q.arc(384+s*170,400,58,Math.PI*1.1,Math.PI*1.9);q.stroke();q.fillStyle='#ff9db8';q.beginPath();q.ellipse(384+s*262,470,48,30,0,0,7);q.fill()}q.fillStyle='#8d1636';q.beginPath();q.moveTo(264,506);q.quadraticCurveTo(384,532,504,506);q.quadraticCurveTo(494,664,384,664);q.quadraticCurveTo(274,664,264,506);q.fill();q.fillStyle='#ff8a9d';q.beginPath();q.ellipse(384,626,58,28,0,0,7);q.fill()}
 else for(let i=1;i<12;i++){const a=i/12*6.2832,x=384+Math.sin(a)*296,y=384-Math.cos(a)*296;if(i%3){q.fillStyle=PAL[i%6];q.beginPath();q.arc(x,y,20,0,7);q.fill()}else{q.fillStyle='#4a3350';q.font='118px BHS';q.fillText(i,x,y+6)}}D.t.needsUpdate=true}
function head(a,y){const w=a.map(([s,z])=>{g.font=z+'px BHS';return g.measureText(s).width});let x=540-w.reduce((p,v)=>p+v,0)/2;a.forEach(([s,z,c],i)=>{txt(s,y,z,c,'BHS',24,x+w[i]/2);x+=w[i]})}
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8];tint(win,near);
 const u=d/BEAT*6.2832,th=cover?.62:u+.5*Math.sin(u),hx=Math.sin(th)*2;
 hemi.color.set(win?'#fff':'#dfe6f5');hemi.groundColor.set(win?'#ffe6c8':'#4a3a24');hemi.intensity=win?1:.8;sun.color.set(win?'#fff3dd':'#ffe2b8');sun.intensity=win?1.7:1.3;S.environmentIntensity=win?1:.5;glow.color.set('#ffb03a');glow.intensity=win?4:4+near*16;
 sky(win?[r[2],r[3],'#ffffff']:['#0d0f16','#2a2f3c','#8a6a3c']);rays.visible=win;out.visible=!win;om.color.set('#6a2be0');hm.emissiveIntensity=.25+near*.3;bm.emissiveIntensity=.12+near*.2;bm.color.set(win?'#ff4f86':'#e2557f');
 const bl=Math.floor(f/6.5)%2;lampA.color.set(win||bl?'#ffb02e':'#5a3f22');lampB.color.set(win||!bl?'#ffb02e':'#5a3f22');
 gears.forEach(G=>G.rotation.z=ph*G.userData.sp/6.2832);
 crack.visible=!win;patch.visible=win;dial(win);hand.rotation.z=-th;tip.rotation.z=th;tip.scale.setScalar(win?.6:.4);tip.position.z=win?.35:.1;
 dev.rotation.z=win?0:Math.sin(ph*13)*.012*(1+near);dev.scale.setScalar(win?1.04:1);
 crowd(FR,win,near,hx*1.4,ph);
 [me,pal].forEach((a,i)=>{const s=i?1:-1;face(a,win,win?0:Math.max(.2,near),a.o.x-s*3+hx);a.G.position.set(s*4.75,6.5,.4);a.G.rotation.set(0,win?-s*.12:-s*.4,0);a.body.position.set(0,win?.35:near*.1,0);a.body.rotation.set(0,0,win?s*.05:0);a.h.rotation.set(win?-.08:.05,0,win?s*.08:0);
  a.arms.forEach((m,j)=>{const q=j?1:-1;if(win)m.rotation.set(-.2,0,q*(q==s?2.95:2.55));else m.rotation.set(-1.3,0,-q*.4)});
  if(win){a.T.position.set(s*1.6,5.35,.4);a.T.rotation.set(0,0,-s*.15)}else{a.T.position.set(-s*.5,2.35,1.85);a.T.rotation.set(-.2,0,s*(.75+.08*Math.sin(ph*4)))}});
 burst(win,k,(px,py)=>py>500&&py<1270&&px>90&&px<990);
 const G=L1.g;G.fillStyle=win?'#fff8ea':'#14161f';G.fillRect(0,0,1290,218);G.textAlign='center';G.textBaseline='middle';G.font='128px BHS';G.fillStyle=win?r[2]:'#ffb83f';G.fillText(win?r[4]:'남은 미련 '+(cover?9:Math.min(99,Math.round(Math.abs(d)*7.6)))+'%',645,116);L1.t.needsUpdate=true;
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff7a1f');duo('이별 폭탄 ','해체',392,140,'#fff','#ffd84a')}
 else if(win){pill('내 이별 극복 유형',235,r[2]);txt(r[0],392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('이별 폭탄 해체',235,'#ff7a1f');head([['바늘이 ',112,'#fff'],['0',146,'#ffd84a'],['일 때 ',112,'#fff'],['멈춰!',112,'#ffd84a']],366);txt('멈춘 화면이 내 이별 극복 유형!',450,50,'#fff0d8','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
