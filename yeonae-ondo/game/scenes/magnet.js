ICE=new THREE.Color('#3f4fd0');
// 무대: 우주 정거장 (짙은 코발트). 우주인 둘이 든 말굽 자석이 위아래로 엇갈리다 딱 마주 보면 고리가 되고 가운데 하트가 튀어나온다
const fl=M('#a9b8ff',.45);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#ff9a62',.4),0,.3,5,.1),box(15,1.2,2.6,M('#ffd25e',.4),0,.6,2.4,.1));
const wh=M('#ffffff',.45),sv=M('#cdd8f0',.4),go=M('#ffc93c',.2),hull=M('#6a78f0',.35),mint=M('#45dcc0',.3),dk=M('#2b2f55',.3);
S.add(box(12.6,5.2,4.2,hull,0,2.6,-1.9,.2),box(13.3,.5,4.8,wh,0,5.4,-1.8,.14));
for(const s of[-1,1])for(const y of[1.6,2.7])S.add(box(.9,.5,.2,mint,s*5.6,y,.25,.1));
const L1=lcd(9,1.3,1350,195);L1.m.position.set(0,4.72,.98);S.add(box(9.4,1.68,.5,go,0,4.72,.7,.12),L1.m);
// 받침 접시(중력 발생기)
S.add(cyl(1.7,.35,sv,0,5.85,-1.4,36),cyl(1.1,.4,mint,0,6.15,-1.4,36));
// 행성·로켓·별
const ball=(r,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.SphereGeometry(r,40,28),m);o.position.set(x,y,z);S.add(o);return o};
const pA=new THREE.Group();pA.scale.setScalar(.72);pA.position.set(-5.9,19.9,-9);S.add(pA);{const b=new THREE.Mesh(new THREE.SphereGeometry(1.75,40,28),M('#ff9f5a',.3));const t=new THREE.Mesh(new THREE.TorusGeometry(2.75,.2,12,64),M('#ffe08a',.2));t.scale.z=.6;t.rotation.x=1.25;pA.add(b,t);pA.rotation.z=.35}
ball(1.5,M('#ff86b8',.3),7.6,8.2,-9);for(const[x,y,r]of[[7.1,8.7,.36],[7.9,7.6,.26],[7.3,7.7,.2]]){const c=cyl(r,.1,M('#e8609a',.3),x,y,-7.5,20);c.rotation.x=Math.PI/2;S.add(c)}
const rk=new THREE.Group();S.add(rk);{const c=(a,b,h,m,y)=>{const o=new THREE.Mesh(new THREE.CylinderGeometry(a,b,h,28),m);o.position.y=y;rk.add(o)};const rd=M('#ff5470',.2);c(.62,.7,1.7,wh,0);c(.03,.62,1,rd,1.35);c(.5,.4,.3,dk,-1);for(const s of[-1,1]){const w=box(.5,.9,.2,rd,s*.8,-.65,0,.08);w.rotation.z=s*.35;rk.add(w)}const q=cyl(.3,.12,mint,0,.35,.66,24);q.rotation.x=Math.PI/2;rk.add(q)}
const fire=new THREE.Mesh(new THREE.ConeGeometry(.36,1.1,16),new THREE.MeshBasicMaterial({color:'#ffc93c'}));fire.rotation.x=Math.PI;fire.position.y=-1.65;rk.add(fire);rk.scale.setScalar(1.05);
const stM=[new THREE.MeshBasicMaterial({color:'#fff'}),new THREE.MeshBasicMaterial({color:'#ffe58a'})],stars=[];[[-1.4,20.6],[2.3,21.4],[5.4,20.3],[7.6,21.6],[-7.9,17.6],[7.9,18.6],[-7.7,14.4],[-3.9,13.1],[3.8,13.0],[-7.9,7.4],[4.6,6.4],[-3.4,6.2]].forEach((q,i)=>{const o=new THREE.Mesh(new RoundedBoxGeometry(.3,.3,.1,2,.04),stM[i%2]);o.position.set(q[0],q[1],-11);o.rotation.z=Math.PI/4;o.userData=[i*1.7,1+i%2,.6+.35*(i%3)];S.add(o);stars.push(o)});
// 말굽 자석: 열린 쪽이 x=0
const CY=9.75,CZ=.3,RO=1.82,RI=.92,AX=1.15,TP=.62;
function magnet(s,col,a,b){const G=new THREE.Group(),ex={depth:.95,bevelEnabled:true,bevelSize:.07,bevelThickness:.09,bevelSegments:4,curveSegments:40};
 const u=new THREE.Shape();u.moveTo(TP,RO);u.lineTo(AX,RO);u.absarc(AX,0,RO,Math.PI/2,-Math.PI/2,true);u.lineTo(TP,-RO);u.lineTo(TP,-RI);u.lineTo(AX,-RI);u.absarc(AX,0,RI,-Math.PI/2,Math.PI/2,false);u.lineTo(TP,RI);u.closePath();
 const m=new THREE.Mesh(new THREE.ExtrudeGeometry(u,ex),M(col,.12,{roughness:.3}));m.position.z=-.48;m.castShadow=m.receiveShadow=true;G.add(m);
 [[1,a],[-1,b]].forEach(([q,t])=>{G.add(box(TP+.02,RO-RI+.16,1.16,wh,TP/2+.02,q*(RO+RI)/2,0,.1));const l=lcd(.5,.6,150,180),c=l.g;c.fillStyle='#fff';c.fillRect(0,0,150,180);c.font='170px BHS';c.textAlign='center';c.textBaseline='middle';c.fillStyle=t=='N'?'#ff3f6e':'#2f6fff';c.save();if(s<0){c.translate(150,0);c.scale(-1,1)}c.fillText(t,75,98);c.restore();l.t.needsUpdate=true;l.m.material.transparent=true;l.m.material.side=THREE.DoubleSide;l.m.position.set(TP/2+.02,q*(RO+RI)/2,.6);G.add(l.m);G.userData[t]=l.m});
 const W=new THREE.Group();G.scale.x=s;W.add(G);S.add(W);W.userData=G.userData;return W}
const mL=magnet(-1,'#ff3f6e','N','S'),mR=magnet(1,'#2f7dff','S','N');
// 맞는 자리 점선
const op=[];for(let i=0;i<=24;i++){const a=Math.PI/2+i/24*Math.PI;op.push([-AX+Math.cos(a)*(RO+.2),Math.sin(a)*(RO+.2)])}for(let i=0;i<=24;i++){const a=-Math.PI/2+i/24*Math.PI;op.push([AX+Math.cos(a)*(RO+.2),Math.sin(a)*(RO+.2)])}
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'}),out=dots(op,46,om,1.25,.15);out.position.y=CY;S.add(out);
// 하트(얼굴 8가지)
const hm=new THREE.MeshStandardMaterial({color:'#ff3f78',emissive:'#ff2d63',emissiveIntensity:.35,roughness:.28}),ht=new THREE.Group(),hb=new THREE.Mesh(hg,hm);hb.castShadow=true;ht.add(hb);S.add(ht);
const HF=lcd(2.75,2.75,460,460);HF.m.material.transparent=true;HF.m.position.set(0,.02,.5);ht.add(HF.m);
const ear=new THREE.Group();for(const s of[-1,1]){const e=box(.62,1.25,.35,M('#a8623a',0),s*1.5,.75,.2,.28);e.rotation.z=s*.35;ear.add(e)}ht.add(ear);
function heartFace(n){const c=HF.g,k='#4a0f2c';c.clearRect(0,0,460,460);c.lineCap=c.lineJoin='round';c.strokeStyle=c.fillStyle=k;c.lineWidth=18;const E=[130,330],y=170;
 const arc=(x,up)=>{c.beginPath();c.arc(x,y+(up?14:-10),32,up?Math.PI*1.1:.1*Math.PI,up?Math.PI*1.9:.9*Math.PI);c.stroke()},dot=x=>{c.fillStyle=k;c.beginPath();c.arc(x,y,24,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x+8,y-9,9,0,7);c.fill();c.fillStyle=k};
 if(n!=4){c.fillStyle='#ffb0c4';for(const x of[78,382]){c.beginPath();c.ellipse(x,232,30,19,0,0,7);c.fill()}c.fillStyle=k}
 const big=()=>{c.fillStyle='#8d1636';c.beginPath();c.moveTo(165,232);c.quadraticCurveTo(230,250,295,232);c.quadraticCurveTo(290,322,230,322);c.quadraticCurveTo(170,322,165,232);c.fill();c.fillStyle='#ff9db0';c.beginPath();c.ellipse(230,300,32,17,0,0,7);c.fill()},sm=(w=40)=>{c.beginPath();c.arc(230,226,w,.15*Math.PI,.85*Math.PI);c.stroke()};
 if(n==0){E.forEach(x=>arc(x,1));big()}
 if(n==1){E.forEach(x=>{dot(x);c.fillStyle='#ff3f78';c.fillRect(x-34,y-34,68,30);c.beginPath();c.moveTo(x-34,y-6);c.lineTo(x+34,y-6);c.stroke()});c.beginPath();c.moveTo(196,258);c.quadraticCurveTo(240,270,268,244);c.stroke()}
 if(n==2){c.lineWidth=11;E.forEach(x=>{c.beginPath();for(let a=0;a<15;a+=.2)c.lineTo(x+Math.cos(a)*a*2.7,y+Math.sin(a)*a*2.7);c.stroke()});c.lineWidth=16;c.beginPath();for(let i=0;i<=6;i++)c.lineTo(170+i*20,256+(i%2?12:-12));c.stroke()}
 if(n==3){E.forEach((x,i)=>{const s=i?-1:1;c.beginPath();c.moveTo(x-s*28,y-28);c.lineTo(x+s*24,y);c.lineTo(x-s*28,y+28);c.stroke()});big()}
 if(n==4){E.forEach(x=>{c.beginPath();c.roundRect(x-66,y-42,132,82,[14,14,40,40]);c.fill();c.fillStyle='#ffffff88';c.beginPath();c.moveTo(x-34,y-26);c.lineTo(x-10,y-26);c.lineTo(x-34,y+14);c.fill();c.fillStyle=k});c.beginPath();c.moveTo(180,y-30);c.lineTo(280,y-30);c.stroke();sm(44)}
 if(n==5){E.forEach(dot);c.lineWidth=12;E.forEach(x=>{c.beginPath();c.arc(x,y,56,0,7);c.stroke()});c.beginPath();c.moveTo(186,y);c.lineTo(274,y);c.stroke();c.lineWidth=18;sm(36)}
 if(n==6){E.forEach(dot);c.beginPath();c.ellipse(230,212,26,18,0,0,7);c.fill();c.fillStyle='#ff9db0';c.beginPath();c.roundRect(208,252,44,66,22);c.fill();c.beginPath();c.arc(198,236,32,.05*Math.PI,.9*Math.PI);c.stroke();c.beginPath();c.arc(262,236,32,.1*Math.PI,.95*Math.PI);c.stroke()}
 if(n==7){c.fillStyle='#fff';E.forEach(x=>{c.beginPath();for(let i=0;i<=40;i++){const p=hp(i/40*6.2832);c.lineTo(x+p[0]*30,y-p[1]*30)}c.fill()});big()}HF.t.needsUpdate=true}
FRONT.concat(MID,[{x:-3,z:2.3,y:.2,s:.6,type:'bun',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:.2,s:.6,type:'long',hair:'#ffd98a',skin:K[3],top:'#3ddcb0'},{x:0,z:2.3,y:.2,s:.6,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,y:(o.y||0)-(o.z<7?.35:0),s:o.s*.86}));const FR=av.slice();
avatar({x:-4.4,z:0,s:.59,type:'long',hair:'#ff8f4a',skin:K[3],top:'#ffffff',pants:'#ffffff'});avatar({x:4.4,z:0,s:.59,type:'spike',hair:'#4b3fae',skin:K[1],top:'#ffffff',pants:'#ffffff'});
const A1=av[av.length-2],A2=av[av.length-1],glass=new THREE.MeshStandardMaterial({color:'#bfeaff',transparent:true,opacity:.2,roughness:.1,depthWrite:false});
[A1,A2].forEach((a,i)=>{const c=M(i?'#2f7dff':'#ff3f6e',.15);const b=new THREE.Mesh(new THREE.SphereGeometry(1.95,36,26),glass);b.scale.set(1,1,.95);b.position.set(0,1.15,0);a.h.add(b);const r=new THREE.Mesh(new THREE.TorusGeometry(1.3,.17,12,40),c);r.rotation.x=Math.PI/2;r.position.y=-.32;a.h.add(r);
 a.h.add(box(.12,.7,.12,sv,0,3.3,0,.04));const t=new THREE.Mesh(new THREE.SphereGeometry(.24,16,12),go);t.position.set(0,3.75,0);a.h.add(t);
 a.body.add(box(1.5,1.7,.7,sv,0,2.6,-.85,.15),box(1,.6,.16,dk,0,2.75,.55,.08),box(.24,.24,.12,c,-.22,2.75,.64,.05),box(.24,.24,.12,go,.2,2.75,.64,.05),box(1.96,.26,1.12,c,0,1.75,0,.06))});
// 제목, 한 줄, 하늘색1, 하늘색2, 전광판, 포즈
const RES=[['햇살 직진러','웃으면서 훅 들어오는 사람','#ff8a2e','#ffd48a','인사만 해도 심쿵',0],['무심한 다정파','말은 툭, 챙김은 꼼꼼해','#2f8dff','#a6dcff','가방 벌써 들고 감',1],['엉뚱한 4차원','다음 말을 예측할 수 없어','#9b5cff','#d9bcff','첫 질문: 외계인 믿어?',2],['티키타카 장인','농담 던지면 바로 받아 줘','#19b98c','#a5f0d4','웃다가 막차 놓침',0],['조용한 반전파','얌전한 줄 알았는데 춤꾼','#e8489e','#ffb7e0','음악 나오면 돌변',2],['약속 지킴이','한 말은 꼭 지키는 사람','#1fa9e0','#aeeaff','10분 먼저 와 있음',1],['댕댕이 재질','나만 보면 꼬리가 보여','#ff4b7a','#ffb3c8','산책 가자면 바로 콜',0],['방금 그 사람','지금 떠오른 얼굴 맞아','#e8343f','#ffb0a0','끌림 측정 불가!',3]];
const POSE=[[2.75,0],[1.0,.25],[2.2,-.3],[2.6,.4]];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8];tint(win,near);
 const u=d/BEAT*Math.PI,v=cover?.62:(Math.sin(u)+.22*Math.sin(3*u))*dir/.82,YA=1.5,gap=win?0:.36+.12*Math.abs(v);
 hemi.color.set(win?'#fff':'#c3ccff');hemi.groundColor.set(win?'#ffe6c8':'#1c2470');hemi.intensity=win?1:.85;sun.color.set(win?'#fff3dd':'#ccd6ff');sun.intensity=win?1.7:1.35;S.environmentIntensity=win?1:.5;glow.color.set('#8fd0ff');glow.intensity=win?4:4+near*20;
 sky(win?[r[2],r[3],'#ffffff']:['#060a35','#1527a0','#4f7cf0']);rays.visible=win;out.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.5);
 stars.forEach(o=>{const q=o.userData;o.visible=!win;o.scale.setScalar(q[2]*(.8+.35*Math.sin(ph*q[1]+q[0])))});
 rk.position.set(6.9,13.2+.35*Math.sin(ph),-8);rk.rotation.z=-.4;fire.scale.y=1+.25*Math.sin(ph*4);pA.rotation.y=.2*Math.sin(ph);
 [[mL,A1,-1],[mR,A2,1]].forEach(([m,a,s],i)=>{const y=CY-s*v*YA*(win?0:1),t=win?0:-v*.16;m.position.set(s*gap,y,CZ);m.rotation.z=t;
  const ax=s*(gap+4.22);a.o.x=ax;face(a,win,win?0:Math.max(.3,near),ax-s*4);a.G.position.set(ax,y-2.05+(win?.25:0),-.35);a.G.rotation.set(0,-s*(win?.12:.35),win?s*.04:t*.8-s*.06);a.body.position.set(0,0,0);a.body.rotation.set(0,0,0);
  const P=POSE[r[5]];a.h.rotation.set(win?-.06:0,win?-s*P[1]:-s*.15,win?s*.07:0);
  a.arms.forEach((q,j)=>{const e=j?1:-1,inn=e!=s;if(win)q.rotation.set(-.2,0,inn?e*1.45:e*P[0]);else q.rotation.set(inn?-.5:0,0,inn?e*1.35:e*(1.5+.35*Math.sin(ph*2)))});
  // 다리 둥실
  const c=a.body.children;[1,2,3,4].forEach(z=>{c[z].rotation.x=0})});
 ht.visible=win;if(win){heartFace(k%8);ear.visible=k%8==6}ht.position.set(0,CY-.03,CZ+1.0);ht.scale.setScalar(.8);
 crowd(FR,win,near,0,ph);burst(win,k,(px,py)=>py>500&&py<1300&&px>90&&px<990);
 const G=L1.g;G.fillStyle=win?'#fff8ea':'#0a0f3d';G.fillRect(0,0,1350,195);G.textAlign='center';G.textBaseline='middle';G.font='128px BHS';G.fillStyle=win?r[2]:'#7fe6ff';G.fillText(win?r[4]:'끌림 신호 찾는 중',win?675:610,103);
 if(!win)for(let i=0;i<3;i++){G.beginPath();G.arc(1130+i*46,126-(Math.floor(f/6.5)%4==i?22:0),14,0,7);G.fill()}L1.t.needsUpdate=true;
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff4f86');duo('끌림 ','자석',390,160,'#fff','#ffd84a')}
 else if(win){pill('내가 끌리는 사람',235,r[2]);txt(r[0],392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('끌림 자석',235,'#ff4f86');duo('마주 볼 때 ','멈춰!',368,124,'#fff','#ffd84a');txt('멈춘 화면이 내가 끌리는 사람!',450,50,'#dfe8ff','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
