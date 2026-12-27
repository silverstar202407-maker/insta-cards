ICE=new THREE.Color('#6f7fd2');
// 무대: 밤 운동회 (청록)
const fl=M('#35b27a',.35);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#ffd98a',.35),0,.3,5,.1),box(15,1.2,2.6,M('#ff9e7a',.35),0,.6,2.4,.1));
const TOP=7,RY=9.45,RZ=.75,pb=M('#ff8f4a',.4),pw=M('#fff7ea',.4),py=M('#ffc93c',.3),gr=M('#4fd08a',.35);
S.add(box(12.6,6.5,4.2,pb,0,3.2,-1.7,.2),box(13.4,.6,4.8,gr,0,TOP-.3,-1.6,.14));
for(const s of[-1,1])studs(S,4,3,TOP,gr,s*4.4,-2.6);
const L1=lcd(10.2,1.7,1530,255);L1.m.position.set(0,5.4,.72);S.add(box(10.7,2.1,.3,py,0,5.4,.54,.12),L1.m);
// 조명탑·만국기·나무
const bulbM=new THREE.MeshBasicMaterial({color:'#fff3b0'});
for(const s of[-1,1]){S.add(box(.4,14.4,.4,pw,s*6.2,7.2,-3.4,.08));
 for(let i=0;i<3;i++){const x=s*(7.6+i*2.1),y=6.2+((i*5)%3)*1.3;S.add(box(.7,4,.7,M('#9a6a45',.4),x,y-2,-8),box(2.7,2,2.4,M('#2fae72',.4),x,y+.6,-8,.25),box(1.8,1.5,1.7,M('#46cf8c',.4),x,y+2.2,-8,.25))}}
const fg=new THREE.ExtrudeGeometry(new THREE.Shape([new THREE.Vector2(-.42,0),new THREE.Vector2(.42,0),new THREE.Vector2(0,-.95)]),{depth:.08,bevelEnabled:false}),flags=[];
for(let i=0;i<13;i++){const u=(i-6)/6,m=new THREE.Mesh(fg,M(PAL[i%6],.25,{side:THREE.DoubleSide}));m.position.set(u*6.1,13.15+u*u*1.1,-3.2);m.rotation.z=u*.33;S.add(m);flags.push(m);const b=new THREE.Mesh(new THREE.SphereGeometry(.13,12,10),bulbM);b.position.set((u+1/12)*6.1,13.2+(u+1/12)**2*1.1,-3.1);if(i<12)S.add(b)}
const cw=M('#ffffff',.5);for(const[x,y,s]of[[-7.6,19.4,1.1],[7.4,20.6,1.2],[9.2,13.6,.9],[-9.6,14.6,.9]])S.add(box(4.4*s,1.3*s,1,cw,x,y,-13,.3),box(2.4*s,1.4*s,1,cw,x+.4,y+1*s,-13,.3));
// 가운데 표시: 금색 고리 + 받침
const ringM=new THREE.MeshStandardMaterial({color:'#ffc93c',roughness:.3,emissive:'#ffb020',emissiveIntensity:.3}),ring=new THREE.Mesh(new THREE.TorusGeometry(1.62,.17,16,56),ringM);ring.position.set(0,RY,RZ-.35);ring.castShadow=true;S.add(ring,box(1.5,.5,1.1,py,0,TOP+.25,RZ-.35,.12),cyl(.2,.6,py,0,TOP+.6,RZ-.35));
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'}),hpt=[];for(let i=0;i<72;i++){const p=hp(i/72*6.2832);hpt.push([p[0]*.66,(p[1]+.15)*.66])}
const out=dots(hpt,30,om,RZ+.3,.13);out.position.y=RY;S.add(out);
// 줄과 하트 매듭
const rope=new THREE.Group(),ra=M('#fff1d6',.2),rb=M('#ff9a3d',.2);S.add(rope);
for(let i=-22;i<=22;i++){const c=new THREE.Mesh(new THREE.CapsuleGeometry(.17,.34,6,12),i&1?ra:rb);c.rotation.z=Math.PI/2+.28;c.position.x=i*.42;c.castShadow=true;rope.add(c)}
rope.position.set(0,RY,RZ);
const hm=new THREE.MeshStandardMaterial({color:'#ff3f78',emissive:'#ff2d63',emissiveIntensity:.3,roughness:.28}),knot=new THREE.Mesh(hg,hm);knot.castShadow=true;S.add(knot);
FRONT.concat(MID,[{x:-3,z:2.3,y:.65,s:.6,type:'spike',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:.65,s:.6,type:'long',hair:'#ffd98a',skin:K[3],top:'#45b7ff'},{x:0,z:2.3,y:.65,s:.6,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,s:o.s*.9}));const FR=av.slice();
avatar({x:-4,z:-.5,s:.78,type:'bun',hair:'#8a4a2c',skin:K[3],top:'#ff5f9a',pants:'#fff',heart:1,acc:'#ffd23f'});avatar({x:4,z:-.5,s:.78,type:'curl',hair:'#2f2a55',skin:K[0],top:'#2f8dff',pants:'#2f3550',heart:1});
const me=av[av.length-2],you=av[av.length-1];
// 제목, 한 줄, 하늘색1, 하늘색2, 나, 그 사람, 나 x, 그 사람 x
const RES=[['그 사람이 더!','안 그런 척 티 내는 중','#ff4b7a','#ffb3c8',30,70,-3.7,3.2],['내가 더 푹 빠짐','인정하면 마음이 편해','#ff8a2e','#ffd48a',80,20,-3.2,3.8],['딱 반반이야','서로 눈치만 보는 중','#2f8dff','#a6dcff',50,50,-3.5,3.5],['힘자랑 중이야','마음은 아직 준비 운동','#19b98c','#a5f0d4',10,10,-4,4],['나만 몰랐네','친구들은 벌써 다 알아','#9b5cff','#d9bcff',20,80,-3.8,3.1],['밀당 고수 등장','일부러 살짝 놓아 줬대','#1fa9e0','#aeeaff',45,55,-3.4,3.8],['줄 놓고 달려와','승부보다 네가 더 좋대','#e8489e','#ffb7e0',0,100,-3.7,2.5],['둘 다 100이야','줄이 못 버틸 만큼 좋아해','#e8343f','#ffb0a0',100,100,-2.6,2.6]];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8];tint(win,near);const x=cover?1.9:3.3*Math.sin(d/BEAT*Math.PI)*dir;
 hemi.color.set(win?'#fff':'#a9f0ea');hemi.groundColor.set(win?'#ffe6c8':'#0d4a52');hemi.intensity=win?1:.85;sun.color.set(win?'#fff3dd':'#c4f3f0');sun.intensity=win?1.7:1.35;S.environmentIntensity=win?1:.5;glow.color.set('#ffb35a');glow.intensity=win?5:5+near*20;
 sky(win?[r[2],r[3],'#ffffff']:['#04222e','#0b5560','#2fa493']);rays.visible=win;out.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.5);ringM.emissiveIntensity=.2+near*.6;hm.emissiveIntensity=.25+near*.3;
 bulbM.color.set(win?'#fff3b0':Math.floor(f/13)%2?'#ffe08a':'#c9a24a');flags.forEach((m,i)=>m.rotation.x=.18*Math.sin(ph*2+i));
 rope.position.x=x;knot.position.set(x,RY,RZ+.25);knot.scale.setScalar(win?.86:.62);knot.rotation.z=win?0:-x*.07;
 crowd(FR,win,near,x,ph);
 [me,you].forEach((a,i)=>{const s=i?1:-1,gx=win?r[6+i]:s*4.1+x*.17,pull=win?0:s*x/3.3;a.o.x=gx;face(a,win,win?0:Math.max(.35,near),win?0:x*1.4);a.G.position.set(gx,TOP,win?.1:-.05);a.body.position.set(0,win?.25:0,0);a.body.rotation.set(0,0,0);
  if(win){a.G.rotation.set(0,-s*.22,0);a.h.rotation.set(-.08,0,s*.08);a.arms.forEach((m,j)=>{const q=j?1:-1;m.rotation.set(-.25,0,q*(q==s?2.55:2.2))})}
  else{a.G.rotation.set(0,-s*.72,0);a.body.rotation.x=-.1-.34*pull;a.h.rotation.set(.14,s*.3,0);a.arms.forEach((m,j)=>m.rotation.set(-1.22+.22*pull,0,-(j?1:-1)*(.42+.1*j)))}});
 burst(win,k,(px,py)=>py>560&&py<1270&&px>110&&px<970);
 const G=L1.g;G.fillStyle=win?'#fff8ea':'#062a35';G.fillRect(0,0,1530,255);G.textAlign='center';G.textBaseline='middle';
 if(win){const t=r[4]+r[5],w=1470*r[4]/t;G.fillStyle='#2f8dff';G.fillRect(30,196,1470,36);G.fillStyle='#ff4f86';G.fillRect(30,196,w,36)}
 const yy=win?102:134;G.font='112px BHS';G.fillStyle='#ff5f92';G.fillText('나',170,yy);G.fillStyle=win?'#2f8dff':'#5cc4ff';G.fillText('그 사람',1312,yy);G.font=(win?158:150)+'px BHS';G.fillStyle=win?r[2]:'#ffd84a';G.fillText(win?r[4]+' : '+r[5]:'? : ?',765,yy+4);L1.t.needsUpdate=true;
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff7a2e');duo('썸 ','줄다리기',385,160,'#fff','#ffd84a')}
 else if(win){pill('누가 더 좋아해?',235,r[2]);txt(r[0],392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('썸 줄다리기',235,'#ff7a2e');duo('가운데 올 때 ','멈춰!',368,116,'#fff','#ffd84a');txt('누가 더 좋아하는지 나와요!',450,50,'#d9fff6','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
