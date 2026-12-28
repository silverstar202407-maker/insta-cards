ICE=new THREE.Color('#a8536a');
// 무대: 노을빛 방송국 퀴즈쇼 (와인색). 원판은 방사형 무늬가 되지 않게 단색 원반 + 둥근 칸으로만 만든다
const fl=M('#ff9a6b',.35);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#ffd07a',.35),0,.3,5,.1),box(15,1.2,2.6,M('#ff8fa8',.35),0,.6,2.4,.1));
const pc=M('#c93f6c',.35),cr=M('#fff3e2',.35),go=M('#ffc93c',.25),mint=M('#35cfae',.25);
S.add(box(12.4,6.2,4.2,pc,0,3.1,-1.9,.2),box(13,.5,4.8,cr,0,6.25,-1.8,.14));
const L1=lcd(8.6,1.45,1290,218);L1.m.position.set(0,5.42,.72);S.add(box(9.1,1.85,.3,go,0,5.42,.54,.12),L1.m);
// 옆 커튼·전구 기둥
for(const s of[-1,1]){for(let i=0;i<4;i++)S.add(cyl(.62,30,i%2?M('#e0486f',.35):M('#c22f5a',.35),s*(6.75+i*1.05),12,-5.2-i*.1));S.add(box(.5,8,.5,cr,s*6.05,10.2,-3.4,.1))}
const bA=new THREE.MeshBasicMaterial({color:'#ffd23f'}),bB=new THREE.MeshBasicMaterial({color:'#ffd23f'}),bg0=new THREE.SphereGeometry(.17,14,10);
for(const s of[-1,1])for(let i=0;i<9;i++){const b=new THREE.Mesh(bg0,i%2?bA:bB);b.position.set(s*6.05,6.9+i*.85,-3.05);S.add(b)}
// 말풍선
const dk=M('#4a2740',.2);
function bubble(w,h,m,flip,dot=1){const G=new THREE.Group();G.add(box(w,h,.3,m,0,0,0,.22));const t=box(w*.24,w*.24,.26,m,(flip?1:-1)*w*.24,-h*.5,0,.04);t.rotation.z=Math.PI/4;G.add(t);if(dot)for(const i of[-1,0,1]){const c=cyl(w*.075,.12,dk,i*w*.24,0,.18,16);c.rotation.x=Math.PI/2;G.add(c)}return G}
const fb=[];[[-4.3,19.6,2.6],[4.6,20.2,2.9],[.4,21.2,1.9]].forEach((q,i)=>{const b=bubble(q[2],q[2]*.66,M(PAL[(i*2+1)%6],.35),i%2);b.position.set(q[0],q[1],-9);b.userData=q;S.add(b);fb.push(b)});
// 원판
const CY=9.52,WR=2.92,PR=1.96,wh=new THREE.Group();wh.position.set(0,CY,.1);S.add(wh);
const disc=cyl(WR,.6,M('#5a5cf0',.2),0,0,0,72);disc.rotation.x=Math.PI/2;wh.add(disc);
const rim=new THREE.Mesh(new THREE.TorusGeometry(WR,.24,16,72),go);rim.position.z=.2;rim.castShadow=true;wh.add(rim);
const rb=[];for(let i=0;i<16;i++){const a=(i+.5)/16*6.2832,b=new THREE.Mesh(new THREE.SphereGeometry(.11,12,10),i%2?bA:bB);b.position.set(Math.sin(a)*WR,Math.cos(a)*WR,.46);wh.add(b)}
const hub=cyl(.78,.5,go,0,0,.35,40);hub.rotation.x=Math.PI/2;S.add(box(1.2,1.6,.8,cr,0,6.9,-.5,.1));wh.add(hub);
const hubB=bubble(.86,.6,cr,0);hubB.position.set(0,.05,.72);
const cols=['','#ff8a3d','#ffd23f','#3ddcb0','#45b7ff','#c79bff','#ff8fb8','#ffe9a8'],pk=[];
for(let i=0;i<8;i++){const a=i/8*6.2832,x=Math.sin(a)*PR,y=Math.cos(a)*PR,p=cyl(i?.7:.86,.16,i?M('#3c36b8',.15):cr,x,y,.32,40);p.rotation.x=Math.PI/2;wh.add(p);if(i){const b=bubble(.98,.68,M(cols[i],.22),i%2);b.position.set(x,y+.05,.55);wh.add(b);pk.push(b)}}
wh.add(hubB);pk.push(hubB);
const hm=new THREE.MeshStandardMaterial({color:'#ff3f78',emissive:'#ff2d63',emissiveIntensity:.3,roughness:.28}),ht=new THREE.Mesh(hg,hm);ht.castShadow=true;wh.add(ht);
// 화살표와 맞춤 표시
const am=new THREE.MeshStandardMaterial({color:'#ffc93c',roughness:.3,emissive:'#ffb020',emissiveIntensity:.3}),ag=new THREE.ExtrudeGeometry(new THREE.Shape([new THREE.Vector2(-.62,.5),new THREE.Vector2(.62,.5),new THREE.Vector2(0,-.62)]),{depth:.35,bevelEnabled:true,bevelSize:.1,bevelThickness:.1,bevelSegments:4}),arr=new THREE.Mesh(ag,am);arr.castShadow=true;arr.position.set(0,CY+WR+.14,.75);arr.scale.setScalar(.86);S.add(arr);
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'}),cp=[];for(let i=0;i<48;i++)cp.push([Math.cos(i/48*6.2832)*1.06,Math.sin(i/48*6.2832)*1.06]);const out=dots(cp,24,om,1.15,.15);out.position.y=CY+PR;S.add(out);
FRONT.concat(MID,[{x:-3,z:2.3,y:.5,s:.6,type:'curl',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:.5,s:.6,type:'bun',hair:'#ffd98a',skin:K[3],top:'#45b7ff'},{x:0,z:2.3,y:.5,s:.6,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,s:o.s*.9}));const FR=av.slice();
avatar({x:-4.6,z:.1,s:.66,type:'long',hair:'#5a3426',skin:K[3],top:'#ffd23f',pants:'#fff',heart:1});avatar({x:4.6,z:.1,s:.66,type:'spike',hair:'#2f2a55',skin:K[0],top:'#35cfae',pants:'#2f3550',heart:1});
const me=av[av.length-2],you=av[av.length-1];
[me,you].forEach(a=>{const P=new THREE.Group();P.add(box(.72,1.15,.16,M('#2f3550',.2),0,0,0,.1));const sc=new THREE.Mesh(new THREE.PlaneGeometry(.56,.95),new THREE.MeshBasicMaterial({color:'#bfe9ff'}));sc.position.z=-.09;sc.rotation.y=Math.PI;P.add(sc);const h=new THREE.Mesh(hg,M('#ff8fb8',.2));h.scale.set(.13,.13,.08);h.position.z=.1;P.add(h);a.body.add(P);a.P=P});
// 제목, 한 줄, 하늘색1, 하늘색2, 전광판
const RES=[['지금 볼래?','벌써 신발 신고 있대','#ff4b7a','#ffb3c8','0.1초 만에 답장'],['ㅋㅋㅋㅋㅋ','할 말 고르다 이것만 보냈대','#ff8a2e','#ffd48a','지웠다 쓰기 7번'],['이제 봤어!','알림 뜨자마자 본 거 다 알아','#2f8dff','#a6dcff','3시간 뒤 답장'],['밥 먹었어?','같이 먹자는 말을 돌려 했대','#19b98c','#a5f0d4','배고플 때 답장'],['응','한 글자에 30분 고민했대','#9b5cff','#d9bcff','30분 만에 답장'],['내 꿈 꿔!','보내 놓고 이불 차는 중이래','#1fa9e0','#aeeaff','새벽 1시 답장'],['네 생각 했어','심호흡하고 보낸 진심이래','#e8489e','#ffb7e0','용기 내서 답장'],['전화해도 돼?','글로는 마음이 다 안 담긴대','#e8343f','#ffb0a0','답장 대신 전화']];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8];tint(win,near);
 const u=d/BEAT*6.2832,th=cover?-.42:-(u+.55*Math.sin(u)),hx=Math.sin(-th)*PR;
 hemi.color.set(win?'#fff':'#ffc9b4');hemi.groundColor.set(win?'#ffe6c8':'#5a1230');hemi.intensity=win?1:.85;sun.color.set(win?'#fff3dd':'#ffd6c0');sun.intensity=win?1.7:1.35;S.environmentIntensity=win?1:.5;glow.color.set('#ffb35a');glow.intensity=win?4:4+near*18;
 sky(win?[r[2],r[3],'#ffffff']:['#26061a','#6d1636','#d8693f']);rays.visible=win;out.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.5);hm.emissiveIntensity=.25+near*.3;am.emissiveIntensity=.2+near*.5;
 const bl=Math.floor(f/6.5)%2;bA.color.set(win||bl?'#ffe66b':'#8a4a3a');bB.color.set(win||!bl?'#ffe66b':'#8a4a3a');
 fb.forEach((b,i)=>b.position.y=b.userData[1]+.18*Math.sin(ph+i*1.7));
 wh.rotation.z=th;pk.forEach(b=>b.rotation.z=-th);ht.rotation.z=-th;ht.position.set(0,PR+(win?.05:.02),win?1.0:.62);ht.scale.setScalar(win?.74:.43);
 crowd(FR,win,near,hx*1.6,ph);
 [me,you].forEach((a,i)=>{const s=i?1:-1;face(a,win,win?0:Math.max(.2,near),-s*3+a.o.x+hx);a.G.position.set(s*(win?4.42:4.55),6.5,.1);a.G.rotation.set(0,win?-s*.12:-s*.38,0);a.body.position.set(0,win?.3:near*.1,0);a.body.rotation.set(0,0,win?s*.05:0);a.h.rotation.set(win?-.08:.08,0,win?s*.08:0);
  a.arms.forEach((m,j)=>{const q=j?1:-1;if(win)m.rotation.set(-.2,0,q*(q==s?3.0:2.6));else m.rotation.set(-1.25,0,-q*.42)});
  if(win){a.P.position.set(s*1.62,5.3,.45);a.P.rotation.set(0,0,-s*.12)}else{a.P.position.set(0,3.05,1.95);a.P.rotation.set(-.35,0,0)}});
 burst(win,k,(px,py)=>py>530&&py<1270&&px>90&&px<990);
 const G=L1.g;G.fillStyle=win?'#fff8ea':'#2a0a1e';G.fillRect(0,0,1290,218);G.textAlign='center';G.textBaseline='middle';G.font='128px BHS';G.fillStyle=win?r[2]:'#ffb36b';G.fillText(win?r[4]:'답장 쓰는 중',win?645:590,116);
 if(!win)for(let i=0;i<3;i++){G.beginPath();G.arc(985+i*48,140-(Math.floor(f/6.5)%4==i?22:0),14,0,7);G.fill()}L1.t.needsUpdate=true;
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#7a4be8');duo('답장 ','룰렛',396,156,'#fff','#ffd84a')}
 else if(win){pill('그 사람의 답장',235,r[2]);txt(r[0]=='ㅋㅋㅋㅋㅋ'?r[0]:'"'+r[0]+'"',392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('답장 룰렛',235,'#7a4be8');duo('하트에 맞을 때 ','멈춰!',366,108,'#fff','#ffd84a');txt('멈춘 화면이 그 사람의 답장!',450,50,'#ffeadb','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
