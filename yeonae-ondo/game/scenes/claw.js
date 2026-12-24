ICE=new THREE.Color('#5a3fa8');
const fl=M('#7b4fe0',.3);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#7fd4ff',.35),0,.3,5,.1),box(15,1.2,2.6,M('#b79bff',.35),0,.6,2.4,.1));
// 뽑기 기계
const neon=new THREE.MeshBasicMaterial({color:'#ff4fd8'}),neon2=new THREE.MeshBasicMaterial({color:'#3fe0ff'}),mb=M('#ff5d8f',.35),mw=M('#fff4f7',.4),my=M('#ffc93c',.35);
S.add(box(11,6.7,4.6,mb,0,3.35,-2.6,.25),box(11.5,.5,5,mw,0,6.85,-2.6,.14),box(11.5,1.2,5,mb,0,14.1,-2.6,.2),box(11.7,.3,5.1,mw,0,13.4,-2.6,.1));
for(const s of[-1,1]){S.add(box(.75,6.6,.8,mw,s*5.25,10.2,-.6,.15),box(.6,6.6,.7,mb,s*5.1,10.2,-4.6,.15));const n=new THREE.Mesh(new RoundedBoxGeometry(.2,6.1,.16,2,.06),s<0?neon:neon2);n.position.set(s*5.25,10.2,-.16);S.add(n)}
const nb=new THREE.Mesh(new RoundedBoxGeometry(10.6,.16,.16,2,.06),neon);nb.position.set(0,6.85,-.05);S.add(nb);
const L1=lcd(6.4,1.75,1280,350);L1.m.position.set(0,5.55,-.12);S.add(box(6.9,2.1,.3,my,0,5.55,-.3,.12),L1.m);
const bulbs=[];for(let i=0;i<14;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.15,14,10),new THREE.MeshBasicMaterial());b.position.set((i-6.5)*.8,4.15,-.2);S.add(b);bulbs.push(b)}
// 네온 배경 도형
for(let i=0;i<9;i++){const h=new THREE.Mesh(i%2?hg:new RoundedBoxGeometry(1.7,1.7,.3,2,.1),i%3?neon:neon2);h.scale.setScalar(.38);h.position.set(((i*53)%19)/19*13-6.5,18.2+((i*31)%7)*.42,-9);h.rotation.z=i;S.add(h)}
// 캡슐
const half=new THREE.SphereGeometry(1,28,14,0,6.2832,0,Math.PI/2),capW=M('#ffffff',.3);
function capsule(r,m){const G=new THREE.Group(),a=new THREE.Mesh(half,m),b=new THREE.Mesh(half,capW);b.rotation.x=Math.PI;a.castShadow=b.castShadow=a.receiveShadow=b.receiveShadow=true;const band=new THREE.Mesh(new THREE.CylinderGeometry(1.03,1.03,.14,28),my);G.add(a,b,band);G.scale.setScalar(r);G.userData={a,b,band};return G}
const cm=PAL.map(p=>M(p,.3));for(let j=0;j<5;j++)for(let i=0;i<9;i++)for(let l=0;l<2;l++){const x=(i-4)*1.12+(l%2)*.5+(rnd()-.5)*.2;if(Math.abs(x)>4.7)continue;const y=7.6+l*.72+(Math.abs(x)>3?.25:0)-(Math.abs(x)<1.5&&l?.5:0);const c=capsule(.56,cm[Math.floor(rnd()*6)]);c.position.set(x,y,-4.4+j*.85);c.rotation.set(rnd()*6,rnd()*6,rnd()*6);S.add(c)}
const CY=9.75,CZ=.1,tm=new THREE.MeshStandardMaterial({color:'#ff3f7f',roughness:.25,emissive:'#ff2d63',emissiveIntensity:.3}),tc=capsule(.92,tm);tc.position.set(0,CY,CZ);S.add(tc);
S.add(cyl(.75,.35,my,0,8.55,CZ),cyl(.45,1.6,mw,0,7.7,CZ));
const ih=new THREE.Mesh(hg,new THREE.MeshStandardMaterial({color:'#ff3f6e',emissive:'#ff2d63',emissiveIntensity:.6,roughness:.3}));ih.scale.setScalar(.72);S.add(ih);
// 집게
const claw=new THREE.Group();S.add(claw);const met=M('#dfe6f5',.25,{roughness:.25}),fin=[];const HUB=12.05;claw.add(box(1.7,.55,1.3,my,0,13.0,0,.12),cyl(.1,.9,met,0,12.6,0),box(1.35,.62,1.1,met,0,HUB,0,.2),cyl(.4,.3,neon2,0,HUB-.36,0));
for(const s of[-1,1]){const F=new THREE.Group();F.position.set(s*.5,HUB-.15,0);F.add(box(.3,1.35,.42,met,s*.42,-.42,0,.1).rotateZ(s*.72),box(.3,1.35,.42,met,s*.78,-1.36,0,.1).rotateZ(-s*.12),box(.3,.62,.42,my,s*.62,-2.08,0,.1).rotateZ(-s*.75));claw.add(F);fin.push(F)}
claw.position.z=CZ;const rail=box(10.4,.26,.4,met,0,13.25,CZ-.7,.08);S.add(rail);
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'});const cp=[];for(let i=0;i<60;i++)cp.push([Math.cos(i/60*6.2832)*1.32,Math.sin(i/60*6.2832)*1.32]);const out=dots(cp,30,om,CZ+.6,.16);out.position.y=CY;S.add(out);
FRONT.concat(MID,[{x:-3,z:2.3,y:1.2,s:.62,type:'bun',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:1.2,s:.62,type:'long',hair:'#ffd98a',skin:K[3],top:'#3ddcb0'},{x:0,z:2.3,y:1.2,s:.62,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,s:o.s*.92}));
const RES=[['보고 싶어','먼저 연락할까 고민 중이야','#ff4b7a','#ffb3c8'],['신경 쓰여','자꾸 네 쪽을 보게 돼','#ff8a2e','#ffd48a'],['서운했어','티는 안 냈지만 기다렸어','#2f8dff','#a6dcff'],['고마웠어','말로는 못 했던 진심이야','#19b98c','#a5f0d4'],['질투 났어','아닌 척했는데 들켰네','#9b5cff','#d9bcff'],['미안했어','그날은 내가 심했어','#1fa9e0','#aeeaff'],['설렜어','네 답장 보고 혼자 웃었어','#e8489e','#ffb7e0'],['좋아해','사실 꽤 오래됐어','#e8343f','#ffb0a0']];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8];tint(win,near);const x=cover?1.75:3.55*Math.sin(d/BEAT*Math.PI)*dir;
 hemi.color.set(win?'#fff':'#b9a4ff');hemi.groundColor.set(win?'#ffd0e0':'#3a1a6a');hemi.intensity=win?1:.8;sun.color.set(win?'#fff3dd':'#c9b8ff');sun.intensity=win?1.7:1.25;S.environmentIntensity=win?1:.5;glow.color.set('#ff4fd8');glow.intensity=win?6:12+near*22;
 sky(win?[r[2],r[3],'#ffffff']:['#12072e','#2f1266','#5b2a9c']);rays.visible=win;out.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.5);tm.emissiveIntensity=.25+near*.35;
 bulbs.forEach((b,i)=>b.material.color.set(win?(i%2?'#fff3b0':'#ffd23f'):((i+Math.floor(f/6.5))%2?'#ffd23f':'#6a4a2a')));
 claw.position.set(x,win?-.12:0,CZ);claw.rotation.z=0;fin.forEach((F,i)=>{const s=i?1:-1;F.rotation.z=win?s*.16:s*(.12)});
 const u=tc.userData;u.a.position.y=0;ih.visible=win;tc.position.y=CY;if(win){u.a.visible=u.band.visible=false;u.b.position.y=-.35;ih.position.set(0,CY+.42,CZ+.45)}else{u.a.visible=u.band.visible=true;u.b.position.y=0}
 const G=L1.g;G.fillStyle=win?'#fff8ea':'#0d0a2a';G.fillRect(0,0,1280,350);G.textAlign='center';G.textBaseline='middle';G.font='175px BHS';G.fillStyle=win?r[2]:'#ff6fd0';G.fillText(win?'속마음 공개!':'속마음 잠김',640,185);L1.t.needsUpdate=true;
 crowd(av,win,near,x,ph);burst(win,k,(px,py)=>(py>500&&py<1000&&px>330&&px<750)||(py>1020&&py<1260&&px>180&&px<900));
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff4f86');duo('속마음 ','뽑기',385,160,'#fff','#ffd84a')}
 else if(win){pill('그 사람의 속마음',235,r[2]);txt('"'+r[0]+'"',392,142,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('속마음 뽑기',235,'#ff4f86');duo('집게가 맞을 때 ','멈춰!',365,108,'#fff','#ffd84a');txt('캡슐 속 속마음이 나와요!',447,50,'#ffe3ff','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
