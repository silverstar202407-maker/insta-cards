ICE=new THREE.Color('#6d4fae');
const lavaM=new THREE.MeshBasicMaterial({color:'#ff6a1f'}),lavaT=new THREE.MeshBasicMaterial({color:'#ffb02e'}),lava=[];
for(let i=0;i<14;i++)for(let j=0;j<11;j++){const o=new THREE.Mesh(new RoundedBoxGeometry(1.24,1,1.24,2,.12),(i*7+j*5)%6?lavaM:lavaT);o.userData=[rnd()*6.28,1+Math.floor(rnd()*2)];o.position.set((i-6.5)*1.3,-.6,(j-6)*1.3-1);S.add(o);lava.push(o)}
const lg=new THREE.PointLight('#ff6a1f',60,26,1.3);lg.position.set(0,1.5,1);S.add(lg);
const st=M('#8e7bd6',.35);S.add(box(12,1.4,2.6,st,0,.7,8.3,.12));studs(S,12,2,1.4,st,0,8.3);S.add(box(13,1.7,2.2,M('#6fd0ff',.35),0,.85,5,.12));
// 배경 장애물 코스
for(let i=0;i<8;i++){const s=i%2?1:-1,m=M(PAL[i%6],.3);const x=s*(3.9+((i*37)%10)/6),y=3.2+i*1.25,z=-7-i*.5;S.add(box(2.4,.6,2,m,x,y,z,.12));studs(S,2,2,y+.3,m,x,z);if(i%4==1){S.add(box(.14,1.9,.14,M('#fff',.3),x,y+1.2,z),box(1,.65,.1,M('#ff4f7d',.2),x+.55,y+1.8,z,.04))}if(i%4==2)for(const u of[-.6,0,.6]){const c=new THREE.Mesh(new THREE.ConeGeometry(.26,.8,4),M('#ff5252',.2));c.position.set(x+u,y+.75,z);S.add(c)}}
const spin=new THREE.Group();spin.position.set(-4.7,8.2,-5);spin.add(cyl(.35,1.4,M('#fff',.4),0,0,0),box(4,.4,.4,M('#ff4040',.2),0,.3,0,.15));S.add(spin);
const spin2=spin.clone();spin2.position.set(4.9,10.4,-5.5);S.add(spin2);
// 발판
const PT=6.75,pf=new THREE.Group();S.add(pf);const pk=M('#ff5d8f',.25),wt=M('#fff4f7',.35);pf.add(box(5,.75,2.4,pk,0,PT-.375,-.7,.16),box(5.3,.3,2.7,wt,0,PT-.82,-.7,.1),box(3,.5,1.6,pk,0,PT-1.2,-.7,.12));
for(const x of[-1.7,0,1.7]){const h=new THREE.Mesh(hg,M('#fff',.2));h.scale.set(.2,.2,.12);h.position.set(x,PT-.4,.52);pf.add(h)}
const step=new THREE.Group();step.add(box(2.7,.6,1.5,M('#ffd23f',.25),0,9.85,-3.4,.14));S.add(step);
// 트램펄린
const tr=[-1,1].map(s=>{const G=new THREE.Group();G.position.set(s*4.35,0,.9);G.add(box(2.5,.45,1.9,M('#2f3550',.3),0,3.0,0,.14));for(const a of[-.95,.95])G.add(box(.26,4,.3,M('#cfd6ea',.4),a,.9,0));const pad=box(2.1,.32,1.6,M('#3ddcb0',.12),0,3.37,0,.12);G.add(pad);S.add(G);return{G,pad}});
FRONT.concat(MID.filter((_,i)=>i>=0)).forEach((o,i)=>avatar({...o,y:i<3?1.4:1.7,s:o.s*.74,z:i<3?8.3:5}));const FR=av.slice();
avatar({x:0,z:.9,s:.62,type:'spike',hair:'#3a2a6b',skin:K[0],top:'#2f8dff',pants:'#2f3550',heart:1});avatar({x:0,y:10.15,z:-3.4,s:.56,type:'long',hair:'#8a4a2c',skin:K[3],top:'#ff7bb0',pants:'#fff',heart:1});
const hero=av[av.length-2],crush=av[av.length-1];hero.o.x=crush.o.x=0;
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'}),out=dots([[-.68,0],[.68,0],[.68,1.0],[1.36,1.0],[1.36,2.24],[.8,2.24],[.8,3.62],[-.8,3.62],[-.8,2.24],[-1.36,2.24],[-1.36,1.0],[-.68,1.0]],46,om,.9,.14);out.position.y=PT-.1;S.add(out);
const big=new THREE.Mesh(hg,new THREE.MeshStandardMaterial({color:'#ff4f86',emissive:'#ff2d63',emissiveIntensity:.4,roughness:.3}));big.scale.set(2.35,2.1,1);big.position.set(0,9.3,-4.6);S.add(big);
const RES=[['나도 좋아해!','먼저 말해 줘서 고마워','#ff4b7a','#ffb3c8'],['오늘부터 1일!','이제 우리 사귀는 거야','#ff8a2e','#ffd48a'],['기다렸잖아!','언제 말하나 했어','#2f8dff','#a6dcff'],['손 잡을래?','이 손 절대 놓지 마','#9b5cff','#d9bcff'],['내가 먼저였어!','첫눈에 반한 건 나거든','#19b98c','#a5f0d4'],['같이 걸을래?','오늘은 천천히 가자','#1fa9e0','#aeeaff'],['네가 이상형!','찾았다, 내 이상형','#e8489e','#ffb7e0'],['크리스마스 콜?','그날 시간 비워 뒀어','#e23b3b','#ffb59c']];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8],dd=cover?-3.2:d;tint(win,near);
 hemi.color.set(win?'#fff':'#c9b4ff');hemi.groundColor.set(win?'#ffd0e0':'#7a2a3a');hemi.intensity=win?1:.85;sun.color.set(win?'#fff3dd':'#d5c4ff');sun.intensity=win?1.7:1.35;S.environmentIntensity=win?1:.5;glow.intensity=win?8:near*14;lg.color.set(win?'#ff8fc0':'#ff6a1f');lg.intensity=win?20:75;
 sky(win?[r[2],r[3],'#ffffff']:['#1b0f3f','#54298a','#d1527a']);rays.visible=win;lavaM.color.set(win?'#ff9cc6':'#f4511e');lavaT.color.set(win?'#fff':'#ffb02e');lava.forEach(o=>o.position.y=-.75+.28*Math.sin(ph*o.userData[1]+o.userData[0]));
 spin.rotation.y=ph;spin2.rotation.y=-ph;out.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.5);big.visible=win;step.visible=!win;
 const x=dir*dd/13*4.35,y=PT-.1-(PT-3.55)*(dd/13)**2;tr.forEach((t,i)=>{const s=i?1:-1,hit=!win&&Math.sign(x)==s?Math.max(0,1-(13-Math.abs(dd))/3):0;t.pad.position.y=3.37-hit*.3});
 crowd(FR,win,near,x,ph);face(hero,win,win?0:.9,x+dir*3);face(crush,win,Math.max(near,.0),x*1.5);
 crush.G.scale.setScalar(win?.62:.56);if(win){hero.G.position.set(-1.12,PT,-.5);crush.G.position.set(1.12,PT,-.5);hero.G.rotation.set(0,.28,0);crush.G.rotation.set(0,-.28,0);hero.arms[1].rotation.set(-.3,0,2.45);crush.arms[0].rotation.set(-.3,0,-2.45);hero.arms[0].rotation.set(0,0,-2.3);crush.arms[1].rotation.set(0,0,2.3);hero.h.rotation.set(0,.1,-.08);crush.h.rotation.set(0,-.1,.08)}
 else{hero.G.position.set(x,y,.9);hero.G.rotation.set(0,dir*.25,-dir*.95*Math.sin(dd/13*Math.PI)+(cover?.0:0));const w=Math.sin(ph*6)*.35;hero.arms[0].rotation.set(0,0,-2.1-w);hero.arms[1].rotation.set(0,0,2.1-w);hero.h.rotation.set(-.1,0,0);
  crush.G.position.set(0,10.15,-3.4);crush.G.rotation.set(0,0,0);crush.arms[0].rotation.set(-1.9,0,.5);crush.arms[1].rotation.set(-1.9,0,-.5);crush.h.rotation.set(.12,x*.06,0)}
 burst(win,k,(px,py)=>py>560&&py<1200&&px>200&&px<880);
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff4f86');duo('고백 ','점프맵',385,160,'#fff','#ffd84a')}
 else if(win){pill('고백 성공!',235,r[2]);txt(r[0],392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('고백 점프맵',235,'#ff4f86');duo('착지할 때 ','멈춰!',368,124,'#fff','#ffd84a');txt('멈춘 화면이 그 사람의 대답!',450,50,'#ffe3f0','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
