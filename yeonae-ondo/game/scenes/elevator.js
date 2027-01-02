ICE=new THREE.Color('#2c8a68');
// 무대: 에메랄드빛 아르데코 호텔 로비. 엘리베이터 칸이 위아래로 지나가다 층 표시선에 딱 맞으면 문이 열리고 인연이 나온다
R.localClippingEnabled=true;
const FL=5.85,CH=4.7,TOP=12.05,clip=[new THREE.Plane(new THREE.Vector3(0,-1,0),TOP+.1)];
const fl=M('#f3e3c0',.5);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#ff7f8f',.45),0,.3,5,.1),box(15,1.2,2.6,M('#ff9fb0',.45),0,.6,2.4,.1));
const go=M('#ffc93c',.12,{roughness:.28}),wall=M('#3fbf93',.35),wall2=M('#2f9f7a',.35),cream=M('#fff4df',.4),dk=M('#1d4a3c',.2),red=M('#e8425a',.2),wd=M('#a8643a',.35);
// 층 바닥(전광판 받침)
S.add(box(13,5.5,.95,wall2,0,2.75,.45,.1),box(13.2,.34,1.15,go,0,FL-.17,.5,.08));
for(const s of[-1,1])S.add(box(3.9,.34,4,cream,s*4.6,FL-.17,-1.5,.05));
const L1=lcd(9,1.3,1350,195);L1.m.position.set(0,4.55,1.13);S.add(box(9.4,1.68,.3,go,0,4.55,.95,.12),L1.m);
// 벽: 양옆 + 위 머리판
const hearts=[];const hm=new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.16});
for(const s of[-1,1]){S.add(box(4.4,TOP-FL+.2,.6,wall,s*4.95,(TOP+FL)/2,-1.6,.06));
 for(let i=0;i<9;i++){const h=new THREE.Mesh(new THREE.ShapeGeometry(sh,20),hm);h.scale.setScalar(.24);h.position.set(s*(3.5+(i%3)*1.25),11.2-Math.floor(i/3)*1.45-(i%3==1?.7:0),-1.27);S.add(h)}
 S.add(box(.5,TOP-FL,.7,go,s*2.72,(TOP+FL)/2,-.05,.1),box(.16,TOP-FL,.1,cream,s*2.72,(TOP+FL)/2,.34,.03));
 S.add(box(.7,TOP-FL,.9,cream,s*6.35,(TOP+FL)/2,-1,.12),box(1,.4,1.2,go,s*6.35,TOP-.25,-1,.08),box(1,.4,1.2,go,s*6.35,FL+.2,-1,.08));}
S.add(box(13.4,.95,1.5,wall2,0,TOP+.45,-.7,.12),box(13.7,.2,1.7,go,0,TOP+.95,-.7,.06),box(13.7,.16,1.7,go,0,TOP+.02,-.7,.05));
// 위 층 표시등
const L2=lcd(2.5,.66,500,132);L2.m.position.set(0,TOP+.47,.24);S.add(box(2.8,.86,.3,go,0,TOP+.47,.06,.1),L2.m);
// 벽 램프
const bulb=new THREE.MeshBasicMaterial({color:'#ffe9a8'});for(const s of[-1,1]){const b=new THREE.Mesh(new RoundedBoxGeometry(.5,.8,.4,3,.16),bulb);b.position.set(s*3.55,10.95,-.95);S.add(b,box(.62,.16,.5,go,s*3.55,10.5,-.95,.05),box(.62,.16,.5,go,s*3.55,11.4,-.95,.05))}
// 승강로
const shaftM=new THREE.MeshBasicMaterial({color:'#08251d'});{const o=new THREE.Mesh(new THREE.PlaneGeometry(5.6,8),shaftM);o.position.set(0,9,-4.2);S.add(o)}
for(const x of[-1.7,1.7])S.add(box(.14,7,.14,dk,x,9,-4,.03));
// 칸
const cab=new THREE.Group();S.add(cab);const C=(c,i,o)=>M(c,i,{clippingPlanes:clip,...o}),cb=C('#ff6f91',.12),cg=C('#ffd23f',.06,{roughness:.28}),cw=C('#fff1dc',.15),door=C('#ffb9c9',.14,{roughness:.3}),inn=new THREE.MeshBasicMaterial({color:'#fff',clippingPlanes:clip});
const CW=4.5;cab.add(box(CW,.42,3,cb,0,CH-.21,-1.75,.08),box(CW,.34,3,cb,0,.17,-1.75,.08),box(CW+.06,.14,.14,cg,0,CH-.42,-.24,.04),box(CW+.06,.14,.14,cg,0,.34,-.24,.04));
for(const s of[-1,1])cab.add(box(.26,CH,3,cb,s*(CW/2-.13),CH/2,-1.75,.06));
{const o=new THREE.Mesh(new THREE.PlaneGeometry(CW-.3,CH-.4),inn);o.position.set(0,CH/2,-3.15);cab.add(o)}
const lampC=box(2,.14,.9,new THREE.MeshBasicMaterial({color:'#fffbe0',clippingPlanes:clip}),0,CH-.5,-1.6,.05);cab.add(lampC);
const D=[-1,1].map(s=>{const G=new THREE.Group();G.add(box(1.98,3.9,.2,door,s*1,2.33,-.48,.05),box(.1,3.6,.06,cg,s*1.78,2.33,-.37,.02),box(.1,3.6,.06,cg,s*.1,2.33,-.37,.02));for(const y of[.72,3.94])G.add(box(1.7,.1,.06,cg,s*.94,y,-.37,.02));cab.add(G);return G});
const qh=new THREE.Mesh(hg,new THREE.MeshStandardMaterial({color:'#ff4f86',emissive:'#ff2d63',emissiveIntensity:.35,roughness:.3,clippingPlanes:clip}));qh.scale.set(.9,.9,.4);qh.position.set(0,2.3,-.28);cab.add(qh);
const Q=lcd(1.5,1.5,300,300);{const c=Q.g;c.font='250px BHS';c.textAlign='center';c.textBaseline='middle';c.fillStyle='#fff';c.fillText('?',150,165);Q.t.needsUpdate=true}Q.m.material.transparent=true;Q.m.material.clippingPlanes=clip;Q.m.position.set(0,2.45,-.02);cab.add(Q.m);
// 층 표시: 바닥선 + 마주 보는 화살표
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'}),am=new THREE.MeshBasicMaterial({color:'#ff5d8f'});
const tri=(s,m,r=.42)=>{const o=new THREE.Mesh(new THREE.ConeGeometry(r,r*1.5,3),m);o.rotation.z=s*Math.PI/2;o.scale.z=.35;return o};
const marks=new THREE.Group();S.add(marks);for(const s of[-1,1]){const t=tri(s,om,.48);t.position.set(s*2.78,FL+CH/2,.55);marks.add(t);}
const out=dots([[-2.25,0],[2.25,0],[2.25,CH],[-2.25,CH]],52,om,.3,.15);out.position.y=FL+.06;marks.add(out);
const cabT=[-1,1].map(s=>{const t=tri(-s,new THREE.MeshBasicMaterial({color:'#fff',clippingPlanes:clip}),.34);t.position.set(s*1.92,CH/2,-.1);cab.add(t);return t});
// 짐수레와 화분
{const G=new THREE.Group();G.position.set(-3.25,FL,-.55);S.add(G);G.add(box(.95,.7,.5,M('#45b7ff',.25),0,.38,0,.1),box(.75,.55,.5,M('#ffd23f',.25),0,1.0,0,.1),box(.3,.1,.12,wd,0,1.32,0,.03))}
{const G=new THREE.Group();G.position.set(3.3,FL,-.55);S.add(G);G.add(box(.8,.7,.7,cream,0,.35,0,.1));for(let i=0;i<7;i++){const b=box(.26,1.5,.18,M(i%2?'#2fbf6a':'#49d98a',.2),Math.sin(i*2.1)*.22,1.15,Math.cos(i*2.1)*.15,.08);b.rotation.z=-Math.sin(i*2.1)*.55;G.add(b)}}
FRONT.concat(MID,[{x:-3,z:2.3,y:.2,s:.6,type:'bun',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:.2,s:.6,type:'long',hair:'#ffd98a',skin:K[3],top:'#3ddcb0'},{x:0,z:2.3,y:.2,s:.6,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,y:(o.y||0)-(o.z<7?.35:0),s:o.s*.86}));const FR=av.slice();
const mk=o=>{avatar({x:0,z:0,...o});return av[av.length-1]};
// 벨보이 / 기다리는 손님
const A1=mk({x:-4.75,z:.2,s:.62,type:'none2',hair:'#4a2c20',skin:K[0],top:'#e8425a',pants:'#3a2f4a'}),A2=mk({x:4.75,z:.2,s:.62,type:'bun',hair:'#c9743a',skin:K[3],top:'#8a6bff',pants:'#fff',acc:'#ffd23f',heart:1});
A1.h.add(box(1.5,.75,1.4,red,0,2.5,0,.16),box(1.56,.2,1.46,go,0,2.25,0,.05));for(const y of[2.1,2.6,3.1])for(const s of[-1,1])A1.body.add(box(.2,.2,.1,go,s*.35,y,.55,.05));
// 문이 열리면 나오는 인연들
const gift=(a,...m)=>{const G=new THREE.Group();G.add(...m);G.position.set(0,2.35,1.25);a.body.add(G);return a};const Hm=(c,s,x,y,z)=>{const o=new THREE.Mesh(hg,M(c,.1));o.scale.set(s,s,s*.5);o.position.set(x,y,z);return o};
const g0=gift(mk({s:.64,type:'long',hair:'#3a2420',skin:K[3],top:'#fff',pants:'#39446b'}),box(2.1,1.45,.14,M('#ffe08a',.1),0,.05,.35,.05),Hm('#ff3f70',.36,0,.05,.46));g0.body.add(box(.5,.9,.12,M('#39446b',.2),0,3.0,.55,.05));
const g1=gift(mk({s:.64,type:'curl',hair:'#6b3b2a',skin:K[1],top:'#ffb84a',pants:'#8ea2c8'}),box(1.1,.8,.8,M('#e2703f',.2),0,-.25,0,.12),...[-.35,0,.35].map((x,i)=>{const b=box(.34,1.05,.2,M(i==1?'#49d98a':'#2fbf6a',.2),x,.6,0,.1);b.rotation.z=-x*1.1;return b}));
const pz=new THREE.Group();{const c=cyl(1.0,.14,M('#ffcf5a',.1),0,0,0,40),r=new THREE.Mesh(new THREE.TorusGeometry(1.0,.15,12,40),M('#d98a3a',.1));c.rotation.x=Math.PI/2;pz.add(box(2.5,2.5,.16,M('#fff8ec',.2),0,0,-.16,.06),c,r);[[0,.1],[.5,.45],[-.5,.45],[.5,-.4],[-.45,-.45],[0,-.72],[0,.74]].forEach(([x,y])=>{const p=cyl(.19,.1,M('#e2413a',.1),x,y,.08);p.rotation.x=Math.PI/2;pz.add(p)})}
const g2=gift(mk({s:.64,type:'cap',hair:'#333',skin:K[2],top:'#ff5d5d',acc:'#ff5d5d',pants:'#39446b'}),pz);g2.body.children[g2.body.children.length-1].position.set(0,1.75,1.3);
const g4=gift(mk({s:.64,type:'spike',hair:'#2b2230',skin:K[0],top:'#4a5a8f',pants:'#2f3550'}),...[['#ff5f8f',-.45,.35],['#ffd23f',.05,.6],['#ff8ac0',.5,.35],['#fff',-.2,.05],['#ff5f8f',.3,.02]].map(([c,x,y])=>box(.56,.56,.45,M(c,.1),x,y,.1,.2)),(()=>{const o=new THREE.Mesh(new THREE.ConeGeometry(.72,1.5,20),M('#a5f0d4',.2));o.rotation.z=Math.PI;o.position.y=-.7;return o})());g4.body.add(box(.5,.34,.16,red,-.28,3.32,.58,.08),box(.5,.34,.16,red,.28,3.32,.58,.08));
const ball=new THREE.Mesh(new THREE.SphereGeometry(.72,28,20),M('#ff8a3d',.1));const g5=gift(mk({s:.64,type:'spike',hair:'#b5562c',skin:K[3],top:'#27c08a',pants:'#2f3550',phones:1,acc:'#ffd23f'}),ball,...[0,1].map(i=>{const t=new THREE.Mesh(new THREE.TorusGeometry(.73,.035,8,40),M('#5a2a1a',.1));t.rotation.y=i*Math.PI/2;if(i)t.rotation.set(Math.PI/2.4,0,0);return t}));
const g6=[[-.98,-2.3,.5,'bun','#8a4a2c','#ff8ac0',K[3]],[1.0,-2.3,.5,'cat','#5b3fbe','#ffd23f',K[0]],[-.62,-1.0,.5,'beanie','#333','#45b7ff',K[1]],[.68,-1.0,.5,'curl','#2a1a1a','#ff8a3d',K[4]]].map(([x,z,s,type,hair,top,skin],i)=>{const a=mk({s,type,hair,top,skin,heart:1,acc:PAL[i+1]});a.gx=x;a.gz=z;a.gy=i<2?1.0:0;return a});
const g7=mk({s:.64,type:'long',hair:'#ffcf6a',skin:K[0],top:'#ff6f9f',pants:'#fff',heart:1});{const t=new THREE.Mesh(new THREE.TorusGeometry(.75,.12,12,36),new THREE.MeshBasicMaterial({color:'#ffe066'}));t.rotation.x=1.25;t.position.y=2.65;g7.h.add(t);for(const s of[-1,1])for(let i=0;i<3;i++){const b=box(2.1-.4*i,.62,.2,M('#fff',.1),s*(2.0-.15*i),4.75-i*.62,-.75,.2);b.rotation.z=s*(.6-.2*i);g7.body.add(b)}}
// 고양이
const cat=new THREE.Group();S.add(cat);{const o=M('#ffa94d',.1),w=M('#fff6e8',.1),p=M('#ff8fa8',.1);cat.add(box(1.9,1.7,1.4,o,0,.95,0,.4),box(1.1,1.1,.3,w,0,.8,.62,.14),box(2.5,1.9,1.7,o,0,2.45,.1,.5));
 for(const s of[-1,1]){const e=new THREE.Mesh(new THREE.ConeGeometry(.48,.85,4),o),e2=new THREE.Mesh(new THREE.ConeGeometry(.26,.5,4),p);e.position.set(s*.8,3.6,.1);e2.position.set(s*.8,3.55,.35);e.rotation.y=e2.rotation.y=Math.PI/4;cat.add(e,e2,box(.55,.4,.7,w,s*.5,.2,.6,.16))}
 const t=box(.4,1.7,.4,o,1.25,1.3,-.3,.18);t.rotation.z=-.4;cat.add(t,box(1.5,.24,1.3,M('#ff4f7d',.1),0,1.6,.1,.1),box(.34,.34,.3,go,0,1.5,.82,.14));
 const F=lcd(2.3,1.7,460,340),c=F.g;c.lineCap='round';c.lineJoin='round';c.strokeStyle='#3a1a1e';c.lineWidth=17;for(const s of[-1,1]){c.beginPath();c.arc(230+s*95,150,32,Math.PI*1.1,Math.PI*1.9);c.stroke();c.lineWidth=8;for(const y of[195,222]){c.beginPath();c.moveTo(230+s*145,y);c.lineTo(230+s*205,y+(y-208)*.7);c.stroke()}c.lineWidth=17;c.fillStyle='#ff6f8faa';c.beginPath();c.ellipse(230+s*120,200,24,14,0,0,7);c.fill()}
 c.fillStyle='#ff6f8f';c.beginPath();c.ellipse(230,188,18,13,0,0,7);c.fill();c.lineWidth=11;c.beginPath();c.arc(206,208,24,.1,Math.PI*.95);c.stroke();c.beginPath();c.arc(254,208,24,.05*Math.PI,Math.PI*.9);c.stroke();F.t.needsUpdate=true;F.m.material.transparent=true;F.m.position.set(0,2.4,.965);cat.add(F.m);for(const x of[-.35,0,.35])cat.add(box(.16,.45,.3,M('#e0782a',.1),x,3.2,.84,.06))}
const cast=[[g0],[g1],[g2],[],[g4],[g5],g6,[g7]],guests=cast.flat(),hold=[1,1,1,0,1,1,0,0];
// 제목, 한 줄, 하늘색1, 하늘색2, 전광판
const RES=[['첫사랑 재회','하필 오늘 머리 안 감았는데','#ff4b7a','#ffb3c8','이 편지 주인 맞지?'],['옆집 그 사람','인사만 하다가 정들 예정','#ff8a2e','#ffd48a','우리 또 같은 층이네요'],['피자가 먼저!','인연보다 야식이 빨랐어','#2f8dff','#a6dcff','사랑은 식기 전에 도착'],['고양이였어!','오늘부터 네가 내 집사래','#19b98c','#a5f0d4','간택을 축하드립니다'],['소개팅 상대','사진보다 실물이 더 좋대','#9b5cff','#d9bcff','5초 만에 애프터 결정'],['10년 지기 친구','얘가 원래 이렇게 멋졌나?','#1fa9e0','#aeeaff','우정 전선 이상 발생'],['정원 초과!','다 너 보러 온 사람들이야','#e8489e','#ffb7e0','삐- 인기가 너무 많아요'],['운명의 상대','문 열리자마자 종소리 땡!','#e8343f','#ffb0a0','이번 층은 천생 인연']];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8],n=k%8;tint(win,near);
 const u=d/BEAT*Math.PI,v=cover?-.34:(Math.sin(u)+.16*Math.sin(3*u))*dir/.86,y=win?0:v*3.5;
 hemi.color.set(win?'#fff':'#c8ffe6');hemi.groundColor.set(win?'#ffe6d8':'#0f3a2c');hemi.intensity=win?1:.8;sun.color.set(win?'#fff3dd':'#ffe6b8');sun.intensity=win?1.7:1.3;S.environmentIntensity=win?1:.5;glow.color.set(win?'#fff0c0':'#ffc46a');glow.intensity=win?10:4+near*18;
 sky(win?[r[2],r[3],'#ffffff']:['#031a14','#0d4a38','#2f9a74']);rays.visible=win;marks.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.6);
 if(win){wall.color.set(r[3]);wall2.color.set(r[2]);hm.opacity=.5}else hm.opacity=.1;
 bulb.color.set(win?'#fffbe0':'#ffdf8a').lerp(WHITE,near*.5);shaftM.color.set(win?r[2]:'#08251d');inn.color.set(win?r[3]:'#0d2f26');
 cab.position.y=FL+y;D.forEach((q,i)=>{const s=i?1:-1;q.visible=!win});qh.visible=Q.m.visible=!win;qh.material.emissiveIntensity=.3+near*.35;cabT.forEach(t=>t.visible=!win);
 guests.forEach(a=>a.G.visible=false);cat.visible=win&&n==3;cat.position.set(0,FL,0);cat.scale.setScalar(1.06);cat.rotation.z=.04;
 if(win)cast[n].forEach((a,i)=>{const h=hold[n];a.G.visible=true;face(a,true,0,0);a.G.scale.setScalar(n==6?(i<2?.56:.46):[1,4,5].includes(n)?.72:.77);a.G.position.set((a.gx||0)*1.05,FL+(a.gy||0),n==6?(i<2?-1.1:.3):.2);a.G.rotation.set(0,0,0);a.body.position.set(0,0,0);a.h.rotation.set(-.04,0,i%2?-.08:.08);
  a.arms.forEach((m,j)=>{const s=j?1:-1;if(h)m.rotation.set(-1.15,0,-s*.28);else if(n==6)m.rotation.set(-.3,0,i<2?s*2.9:s*.35);else m.rotation.set(-1.3,0,-s*.5)})});
 [A1,A2].forEach((a,i)=>{const s=i?1:-1;face(a,win,win?0:Math.max(.25,near),a.o.x*.0-s*3);a.G.position.set(s*4.72,FL,.25);a.G.rotation.set(0,win?-s*.12:-s*.35,0);a.body.position.set(0,win?.5:near*.12,0);a.body.rotation.set(0,0,win?s*.06:0);a.h.rotation.set(win?-.08:-.05-y*.06,win?0:-s*.25,win?s*.07:0);
  a.arms.forEach((q,j)=>{const e=j?1:-1,inn=e!=s;if(win)q.rotation.set(-.2,0,e*(inn?2.5:2.8));else if(inn)q.rotation.set(-1.5-near*.2,0,e*.15);else q.rotation.set(-1.9-near*.5,0,-e*.35)})});
 crowd(FR,win,near,0,ph);burst(win,k,(px,py)=>py>500&&py<1300&&px>-40&&px<1120);
 let G=L1.g;G.fillStyle=win?'#fff8ea':'#0a2a20';G.fillRect(0,0,1350,195);G.textAlign='center';G.textBaseline='middle';G.font='118px BHS';G.fillStyle=win?r[2]:'#ffd27a';G.fillText(win?r[4]:'인연 오는 중',win?675:625,103);
 if(!win)for(let i=0;i<3;i++){G.beginPath();G.arc(1000+i*46,126-(Math.floor(f/6.5)%4==i?22:0),14,0,7);G.fill()}L1.t.needsUpdate=true;
 G=L2.g;G.fillStyle=win?'#fff8ea':'#0a2a20';G.fillRect(0,0,500,132);G.textAlign='center';G.textBaseline='middle';G.font='92px BHS';G.fillStyle=win?r[2]:'#ffd27a';
 if(win)G.fillText('땡! 도착',250,70);else{const up=dir>0,t=Math.floor(f/6.5)%2;G.fillText('♥ 층',250,70);for(const x of[70,430]){const o=t?8:-8,e=up?-1:1;G.beginPath();G.moveTo(x-34,66-e*26+o*e);G.lineTo(x+34,66-e*26+o*e);G.lineTo(x,66+e*30+o*e);G.fill()}}L2.t.needsUpdate=true;
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff4f86');duo('엘리베이터 ','심쿵',385,136,'#fff','#ffd84a')}
 else if(win){pill('문이 열리면 만날 인연',235,r[2]);txt(r[0],392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('엘리베이터 심쿵',235,'#ff4f86');duo('층이 맞을 때 ','멈춰!',368,122,'#fff','#ffd84a');txt('멈춘 화면이 곧 만날 내 인연!',450,50,'#d8ffec','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
