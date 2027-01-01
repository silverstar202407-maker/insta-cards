ICE=new THREE.Color('#8a5a3c');
// 무대: 보물섬 해변 (초콜릿 갈색·구릿빛). 앵무새가 나르는 열쇠가 하트 자물쇠의 열쇠 모양 홈을 지나갈 때 딱 맞으면 고리가 열린다
const fl=M('#ffd98f',.45);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#4fd6d0',.4),0,.3,5,.1),box(15,1.2,2.6,M('#58b4ff',.4),0,.6,2.4,.1));
const wd=M('#b8713a',.35),wd2=M('#8f5228',.35),go=M('#ffc93c',.12,{roughness:.3}),sv=M('#e4ebf5',.3,{roughness:.3}),dk=M('#3a2340',.2),wh=M('#ffffff',.4),lf=M('#35c46a',.4),lf2=M('#1fa85e',.4),tk=M('#c98a4e',.4);
// 보물 상자(전광판 받침)
S.add(box(12.2,5.4,4.2,wd,0,2.7,-1.9,.2),box(12.9,.6,4.8,wd2,0,5.5,-1.8,.16));
for(const y of[1.3,2.5,3.7])S.add(box(12.3,.1,4.3,wd2,0,y,-1.9,.03));
for(const s of[-1,1]){S.add(box(.8,5.5,4.5,go,s*5.35,2.75,-1.85,.12),box(.95,.75,4.95,go,s*5.35,5.5,-1.8,.14))}
const L1=lcd(9,1.3,1350,195);L1.m.position.set(0,4.62,.92);S.add(box(9.4,1.68,.5,go,0,4.62,.64,.12),L1.m);
// 금화 더미와 보석
const coinG=new THREE.CylinderGeometry(.36,.36,.14,22);const coin=(x,y,z,a,b)=>{const o=new THREE.Mesh(coinG,go);o.position.set(x,y,z);o.rotation.set(a,0,b);o.castShadow=o.receiveShadow=true;S.add(o);return o};
for(let i=0;i<46;i++){const s=i%2?1:-1,t=rnd(),r=(1-t)*1.5;coin(s*2.55+(rnd()-.5)*2*r,5.95+t*.75,-1.9+rnd()*1.7,(rnd()-.5)*1.3,(rnd()-.5)*1.3)}
[['#ff5fa0',-2.9,6.5,.1],['#45b7ff',3.0,6.45,.1],['#a477ff',-1.9,6.25,.3],['#3ddcb0',1.9,6.25,.3]].forEach(([c,x,y,z],i)=>{const o=new THREE.Mesh(new THREE.OctahedronGeometry(.36),M(c,.1,{roughness:.15}));o.position.set(x,y,z);o.rotation.set(.3,i,.2);o.castShadow=true;S.add(o)});
// 야자수
const palms=[];function palm(x,z,h,s,m){const G=new THREE.Group();G.position.set(x,0,z);const n=9;let px=0;for(let i=0;i<n;i++){const t=i/(n-1);px=-s*t*t*1.5;const b=box(.95-.25*t,h/n+.08,.95-.25*t,i%2?tk:wd,px,h*(i+.5)/n,0,.12);b.rotation.z=s*t*.2;G.add(b)}const T=new THREE.Group();T.position.set(px,h,0);for(let i=0;i<7;i++){const a=i/7*6.2832,L=new THREE.Group();L.rotation.y=a;const q=[[.8,.15,-.05],[1.9,-.05,-.3],[2.85,-.6,-.75]];q.forEach(([u,v,r],j)=>{const b=box(1.25,.22,.95-.2*j,i%2?m:lf,u,v,0,.1);b.rotation.z=r;L.add(b)});T.add(L)}for(const u of[-.4,.4]){const c=new THREE.Mesh(new THREE.SphereGeometry(.36,18,14),wd2);c.position.set(u,-.4,.55);T.add(c)}G.add(T);S.add(G);palms.push(T)}
palm(-7.1,-6,11.6,-.35,lf2);palm(7.3,-6.5,12.7,.35,lf2);
// 바다와 수평선
const sea=M('#3ab7e8',.4);S.add(box(44,1,10,sea,0,4.6,-16,.1));

const stM=new THREE.MeshBasicMaterial({color:'#ffe2a8'}),stars=[];[[-3.2,21],[1.4,21.6],[4.6,20.8],[-6.4,20.2],[7.4,20.4],[-8.2,17.4],[8.3,17.2],[-4.4,13.6],[4.5,13.8]].forEach((q,i)=>{const o=new THREE.Mesh(new RoundedBoxGeometry(.3,.3,.1,2,.04),stM);o.position.set(q[0],q[1],-11);o.rotation.z=Math.PI/4;o.userData=[i*1.7,1+i%2,.6+.3*(i%3)];S.add(o);stars.push(o)});
// 하트 자물쇠
const CY=9.0,HS=1.66,lockG=new THREE.Group();lockG.position.set(0,CY,-.5);S.add(lockG);
const bm=new THREE.MeshStandardMaterial({color:'#ff4f86',emissive:'#ff2d63',emissiveIntensity:.2,roughness:.3}),bd=new THREE.Mesh(hg,bm);bd.scale.set(HS,HS,1.5);bd.castShadow=bd.receiveShadow=true;lockG.add(bd);
const gr=new THREE.Mesh(hg,go);gr.scale.set(HS*1.09,HS*1.09,1.1);gr.position.set(0,-.02,-.3);gr.castShadow=true;lockG.add(gr);
const shk=new THREE.Group();lockG.add(shk);{const p=new THREE.CurvePath();const SX=1.28;p.add(new THREE.LineCurve3(new THREE.Vector3(-SX,0,0),new THREE.Vector3(-SX,1.2,0)));p.add(new THREE.CatmullRomCurve3(Array.from({length:13},(_,i)=>{const a=Math.PI-i/12*Math.PI;return new THREE.Vector3(Math.cos(a)*SX,1.2+Math.sin(a)*1.15,0)})));p.add(new THREE.LineCurve3(new THREE.Vector3(SX,1.2,0),new THREE.Vector3(SX,0,0)));const t=new THREE.Mesh(new THREE.TubeGeometry(p,90,.3,16),sv);t.castShadow=true;shk.add(t)}
// 열쇠: 하트 손잡이 + 몸통 + 이 두 개
const KB=.47,KY=.22;function key(mt,g0,z){const G=new THREE.Group(),b=new THREE.Mesh(hg,mt);b.scale.set(KB*g0,KB*g0,.55*z);b.position.y=KY+.02;b.castShadow=z>.5;G.add(b);
 const p=.07*(g0>1?1:0);for(const[w,h,x,y]of[[.38,1.75,0,-.98],[.72,.2,0,-.52],[.62,.27,.36,-1.18],[.5,.27,.3,-1.66]]){const q=box(w+p*2,h+p*2,.42*z,mt,x,y,0,.07);q.castShadow=z>.5;G.add(q)}return G}
const slotM=new THREE.MeshBasicMaterial({color:'#3b0f2c'}),slot=key(slotM,1.12,.12);slot.position.set(0,.33,.7);lockG.add(slot);
const keyM=new THREE.MeshStandardMaterial({color:'#ffcf3a',emissive:'#ff9d00',emissiveIntensity:.35,roughness:.28,metalness:.1}),K1=key(keyM,1,1);S.add(K1);{const h=new THREE.Mesh(hg,new THREE.MeshBasicMaterial({color:'#fff6d8'}));h.scale.set(.2,.2,.1);h.position.set(0,KY+.06,.27);K1.add(h)}
// 맞는 자리 점선
const op=[];for(let i=0;i<=40;i++){const a=Math.PI+.8+i/40*(6.2832-1.6),p=hp(a);op.push([p[0]*KB*1.3,(p[1]+.15)*KB*1.3+KY])}op.push([.34,-.34],[.34,-.95],[.82,-.95],[.82,-1.41],[.7,-1.41],[.7,-2.02],[-.32,-2.02],[-.32,-.34]);
const om=new THREE.MeshBasicMaterial({color:'#ffe27a'}),out=dots(op,42,om,.86,.1);out.position.y=.33;lockG.add(out);
// 웃는 눈 (성공)
const FC=lcd(4.5,2.2,900,440);{const c=FC.g;c.lineCap='round';c.strokeStyle='#4a0f2c';c.lineWidth=30;for(const s of[-1,1]){c.beginPath();c.arc(450+s*285,170,56,Math.PI*1.1,Math.PI*1.9);c.stroke();c.fillStyle='#ffb0c4';c.beginPath();c.ellipse(450+s*300,245,50,28,0,0,7);c.fill()}FC.t.needsUpdate=true}FC.m.material.transparent=true;FC.m.position.set(0,.15,.72);lockG.add(FC.m);
// 앵무새 배달부
const bird=new THREE.Group();S.add(bird);const bg=M('#ff5346',.12),bb=M('#2fa8ff',.12),by=M('#ffd23f',.1);
bird.add(box(1.25,1.15,1.05,bg,0,0,0,.34),box(.82,.62,.2,M('#fff1d6',.2),0,.18,.47,.14),box(.4,.42,.5,by,0,.06,.68,.14),box(.3,.5,.3,by,0,.72,0,.12),box(.26,.38,.26,bb,-.26,.64,0,.1),box(.26,.38,.26,bb,.26,.64,0,.1));
const ek=new THREE.MeshBasicMaterial({color:'#2a1a2e'}),ew=new THREE.MeshBasicMaterial({color:'#fff'});for(const s of[-1,1]){const e=cyl(.13,.06,ek,s*.3,.26,.6,18),w=cyl(.05,.06,ew,s*.3+.04,.31,.64,12);e.rotation.x=w.rotation.x=Math.PI/2;e.castShadow=w.castShadow=false;bird.add(e,w)}
const wings=[-1,1].map(s=>{const w=new THREE.Group();w.position.set(s*.55,.15,-.1);w.add(box(.95,.28,.8,bb,s*.5,0,0,.12),box(.6,.24,.6,by,s*1.1,-.02,0,.1));bird.add(w);return w});
const tail=box(.42,.9,.24,bb,0,-.75,-.3,.1);bird.add(tail);
const rope=box(.1,1,.1,wh,0,0,0,.04);S.add(rope);
FRONT.concat(MID,[{x:-3,z:2.3,y:.2,s:.6,type:'bun',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:.2,s:.6,type:'long',hair:'#ffd98a',skin:K[3],top:'#3ddcb0'},{x:0,z:2.3,y:.2,s:.6,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,y:(o.y||0)-(o.z<7?.35:0),s:o.s*.86}));const FR=av.slice();
avatar({x:-4.75,z:.3,s:.62,type:'long',hair:'#5a2f8a',skin:K[3],top:'#e23b5a',pants:'#3a2f5a'});avatar({x:4.75,z:.3,s:.62,type:'curl',hair:'#8a4a22',skin:K[1],top:'#2fb0a0',pants:'#6b4a2f'});
const A1=av[av.length-2],A2=av[av.length-1];
// 선장 모자 / 탐험가 모자
{const h=A1.h;h.add(box(2.6,.8,2.3,dk,0,2.1,0,.25),box(3.3,.55,.5,dk,0,2.0,1.05,.2),box(2.1,1.1,.45,dk,0,2.5,1.05,.25),box(3.35,.16,.54,go,0,1.76,1.06,.06));const q=new THREE.Mesh(hg,M('#ff7fae',.1));q.scale.set(.3,.3,.15);q.position.set(0,2.5,1.32);h.add(q);A1.body.add(box(1.98,.34,1.14,dk,0,1.72,0,.06),box(.5,.44,.14,go,0,1.72,.58,.06))}
{const h=A2.h,c=M('#e9c27c',.3);h.add(box(3.3,.24,3,c,0,1.95,.1,.12),box(2.3,.95,2.1,c,0,2.45,0,.35),box(2.36,.28,2.16,M('#c2453f',.25),0,2.14,0,.08));A2.body.add(box(1.98,.3,1.14,wd2,0,1.72,0,.06))}
// 제목, 한 줄, 하늘색1, 하늘색2, 전광판
const RES=[['기억해 줄 때','지나가듯 한 말도 안 잊어','#ff4b7a','#ffb3c8','너 이거 좋아한다며?'],['귀가 빨개질 때','나만 보면 티가 다 나','#ff8a2e','#ffd48a','더워서 그래 (영하 3도)'],['같이 빵 터질 때','웃음 버튼이 똑같은 사람','#19b98c','#a5f0d4','눈만 마주쳐도 웃음'],['먼저 사과할 때','자존심보다 네가 중요하대','#2f8dff','#a6dcff','미안해 3초 만에 도착'],['마지막 한 입!','제일 맛있는 건 나 먹으래','#e8489e','#ffb7e0','케이크 딸기 양보함'],['귀 기울일 때','휴대폰 내려놓고 들어 줘','#9b5cff','#d9bcff','알림 37개 무시 중'],['발맞춰 걸을 때','내 걸음에 맞춰 주는 사람','#1fa9e0','#aeeaff','10분 거리 1시간 산책'],['이미 열려 있어','너한테는 잠근 적도 없대','#e8343f','#ffb0a0','비밀번호: 네 이름']];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8];tint(win,near);
 const u=d/BEAT*Math.PI,v=(cover?-.92:(Math.sin(u)+.16*Math.sin(3*u))*dir/.86),x=win?0:v*3.35,sp=Math.cos(u)*dir*(cover?0:1);
 hemi.color.set(win?'#fff':'#ffe2c8');hemi.groundColor.set(win?'#ffe6c8':'#4a2412');hemi.intensity=win?1:.8;sun.color.set(win?'#fff3dd':'#ffd9b0');sun.intensity=win?1.7:1.3;S.environmentIntensity=win?1:.5;glow.color.set('#ffb45a');glow.intensity=win?4:4+near*18;
 sky(win?[r[2],r[3],'#ffffff']:['#1f0d08','#5a2a18','#c9824a']);rays.visible=win;out.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.6);
 stars.forEach(o=>{const q=o.userData;o.visible=!win;o.scale.setScalar(q[2]*(.8+.35*Math.sin(ph*q[1]+q[0])))});
 palms.forEach((T,i)=>T.rotation.z=.05*Math.sin(ph+i*2));
 bm.color.set(win?'#ff4f86':'#d4557c');bm.emissiveIntensity=win?.15:.1+near*.2;keyM.emissiveIntensity=.3+near*.25;FC.m.visible=win;
 lockG.rotation.z=win?0:Math.sin(ph*13)*.01*near;lockG.scale.setScalar(win?1.05:1);
 shk.position.set(0,win?1.5:1.2,-.1);shk.rotation.y=win?-.55:0;shk.rotation.z=win?.16:0;
 const bob=win?0:.1*Math.sin(ph*4),ky=CY+.33;K1.position.set(x,ky+(win?0:bob*.3*(1-near)),win?.62:1.15);K1.rotation.set(0,0,win?0:-sp*.1*Math.min(1,Math.abs(d)/2)+(cover?-.12:0));K1.scale.setScalar(win?1.05:1);
 const bx=win?3.55:x+sp*.12,byy=win?12.35:ky+3.2+bob;bird.position.set(bx,byy,win?.6:1.15);bird.rotation.set(0,win?-.25:sp*.45,win?.12:-sp*.2);bird.scale.setScalar(win?.95:.85);
 const fl2=win?.75:.55*Math.sin(ph*8);wings.forEach((w,i)=>w.rotation.z=(i?1:-1)*fl2);
 rope.visible=!win;const y0=K1.position.y+KY+.62,y1=byy-.5;rope.position.set((x+bx)/2,(y0+y1)/2,1.1);rope.scale.y=y1-y0;rope.rotation.z=-Math.atan2(bx-x,y1-y0);
 [A1,A2].forEach((a,i)=>{const s=i?1:-1;face(a,win,win?0:Math.max(.25,near),a.o.x+(x-a.o.x)*.6);a.G.position.set(s*4.62,5.8,.3);a.G.rotation.set(0,win?-s*.12:-s*.35,0);a.body.position.set(0,win?.5:near*.12,0);a.body.rotation.set(0,0,win?s*.06:0);a.h.rotation.set(win?-.08:-.05,win?0:(x-a.o.x)*.03-(-s)*.14,win?s*.07:0);
  a.arms.forEach((q,j)=>{const e=j?1:-1,inn=e!=s;if(win)q.rotation.set(-.2,0,e*(inn?2.5:2.8));else if(inn)q.rotation.set(-1.5-near*.2,0,-e*-.15);else q.rotation.set(-1.9-near*.5,0,-e*.35)})});
 crowd(FR,win,near,x*1.3,ph);burst(win,k,(px,py)=>py>500&&py<1300&&px>80&&px<1000);
 const G=L1.g;G.fillStyle=win?'#fff8ea':'#2a130c';G.fillRect(0,0,1350,195);G.textAlign='center';G.textBaseline='middle';G.font='124px BHS';G.fillStyle=win?r[2]:'#ffc56b';G.fillText(win?r[4]:'마음 잠겨 있음',win?675:610,103);
 if(!win)for(let i=0;i<3;i++){G.beginPath();G.arc(1060+i*46,126-(Math.floor(f/6.5)%4==i?22:0),14,0,7);G.fill()}L1.t.needsUpdate=true;
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff4f86');duo('마음의 ','자물쇠',390,160,'#fff','#ffd84a')}
 else if(win){pill('내 마음이 열리는 순간',235,r[2]);txt(r[0],392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('마음의 자물쇠',235,'#ff4f86');duo('열쇠가 맞을 때 ','멈춰!',368,120,'#fff','#ffd84a');txt('멈춘 화면이 내 마음이 열리는 순간!',450,50,'#ffecd2','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
