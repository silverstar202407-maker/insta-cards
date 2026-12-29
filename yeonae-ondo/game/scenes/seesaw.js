ICE=new THREE.Color('#7f9a55');
// 무대: 달밤 숲속 놀이터 (올리브 초록)
const fl=M('#ffd98f',.35);S.add(box(26,1,30,fl,0,-.5,2));studs(S,26,30,0,fl,0,2);
S.add(box(15,.6,2.6,M('#ff9ec0',.35),0,.3,5,.1),box(15,1.2,2.6,M('#ffb765',.35),0,.6,2.4,.1));
const TOP=6.3,SY=8.3,SX=3.55,SZ=.35,dkM=M('#5cc46a',.35),wd=M('#ffe9bd',.35),yl=M('#ffc93c',.25),pk=M('#ff6f9f',.3),bl=M('#4aa8ff',.3),wh=M('#ffffff',.4);
S.add(box(12.6,5.9,4.2,dkM,0,2.95,-1.7,.2),box(13.4,.55,4.8,wd,0,TOP-.28,-1.6,.14));
const L1=lcd(9.2,1.24,1380,186);L1.m.position.set(0,4.86,.98);S.add(box(9.6,1.6,.5,yl,0,4.86,.7,.12),L1.m);
// 나무·미끄럼틀·그네
const lf=[M('#3fbf6b',.4),M('#7ad65a',.4),M('#2fa57a',.4)],tk=M('#a06a43',.4);
for(const s of[-1,1])for(let i=0;i<3;i++){const x=s*(6.3+i*2.3),y=5.6+((i*2+(s>0?1:0))%3)*1.5,z=-9-i*.6;S.add(box(.9,9,.9,tk,x,y-4,z),box(3.4,2.3,2.8,lf[i%3],x,y+1,z,.35),box(2.4,1.9,2.1,lf[(i+1)%3],x,y+2.8,z,.35),box(1.3,1.2,1.2,lf[i%3],x,y+4.1,z,.3))}
const sl=new THREE.Group();sl.position.set(-3.1,TOP,-3.4);for(const a of[-.75,.75])sl.add(box(.2,3.6,.2,wh,a-.9,1.8,0,.05));sl.add(box(1.9,.25,1.4,yl,-.9,2.5,0,.08));{const p=box(3.8,.22,1.2,pk,1.45,1.25,0,.08);p.rotation.z=-.72;sl.add(p)}S.add(sl);
const sw=new THREE.Group();S.add(sw,box(4,.26,.3,bl,3.2,TOP+3.7,-3.6,.08),box(.26,3.7,.3,bl,1.3,TOP+1.85,-3.6,.08),box(.26,3.7,.3,bl,5.1,TOP+1.85,-3.6,.08));sw.position.set(3.2,TOP+3.6,-3.6);for(const a of[-.6,.6])sw.add(box(.08,2.4,.08,wh,a,-1.2,0,.02));sw.add(box(1.5,.2,.7,pk,0,-2.4,0,.06));
// 초승달·구름·반딧불
const ms=new THREE.Shape();ms.absarc(0,0,1.7,.892,5.391,false);ms.absarc(.8,0,1.35,-1.372,1.372,true);
const moon=new THREE.Mesh(new THREE.ExtrudeGeometry(ms,{depth:.4,bevelEnabled:true,bevelSize:.08,bevelThickness:.08,curveSegments:32}),new THREE.MeshBasicMaterial({color:'#fff0a8'}));moon.position.set(5,20.5,-12);moon.scale.setScalar(.72);moon.rotation.z=.45;S.add(moon);
for(const[x,y,s]of[[-6.4,21.2,1.1],[9.2,18.3,.9]])S.add(box(4.4*s,1.3*s,1,wh,x,y,-14,.3),box(2.4*s,1.4*s,1,wh,x+.4,y+s,-14,.3));
const ffm=new THREE.MeshBasicMaterial({color:'#f4ff8a'}),ff=[];[[-5.3,12.4],[5.2,12.9],[-1.9,12.7],[2.1,11.9],[-5.6,8.2],[5.6,8],[-6,10.6],[4.4,10.6],[.2,12.9]].forEach((q,i)=>{const o=new THREE.Mesh(new THREE.SphereGeometry(.1+.03*(i%3),12,10),ffm);o.userData=[q[0],q[1],i*1.9,1+i%2];o.position.z=-2.4;S.add(o);ff.push(o)});
// 시소
const tri=new THREE.Mesh(new THREE.ExtrudeGeometry(new THREE.Shape([new THREE.Vector2(-1.15,0),new THREE.Vector2(1.15,0),new THREE.Vector2(.3,SY-TOP),new THREE.Vector2(-.3,SY-TOP)]),{depth:.9,bevelEnabled:true,bevelSize:.1,bevelThickness:.1,bevelSegments:4}),yl);tri.position.set(0,TOP,SZ-.45);tri.castShadow=tri.receiveShadow=true;S.add(tri);
const saw=new THREE.Group();saw.position.set(0,SY,SZ);S.add(saw);const pkw=M('#fff4e6',.25);
for(let i=0;i<9;i++)saw.add(box(1.03,.4,1.25,i%2?pkw:M('#ff5d8f',.15),(i-4)*1.02,0,0,.08));
const ax=cyl(.36,1.7,bl,0,0,0,28);ax.rotation.x=Math.PI/2;saw.add(ax);
for(const s of[-1,1])saw.add(box(.16,.9,.16,bl,s*(SX-1.45),.6,.1,.05),box(.16,.16,.9,bl,s*(SX-1.45),1.05,.1,.05));
const hm=new THREE.MeshStandardMaterial({color:'#ff3f78',emissive:'#ff2d63',emissiveIntensity:.3,roughness:.28}),ht=new THREE.Mesh(hg,hm),HY=2.05,HS=.7;ht.castShadow=true;ht.position.set(0,HY,.1);saw.add(ht,box(.24,.9,.24,yl,0,.6,0,.05));
// 수평 표시
const om=new THREE.MeshBasicMaterial({color:'#ffd86b'}),hpt=[];for(let i=0;i<72;i++){const p=hp(i/72*6.2832);hpt.push([p[0]*(HS+.09),(p[1]+.15)*(HS+.09)])}
const o1=dots(hpt,32,om,SZ+.75,.14);o1.position.y=SY+HY;const o2=dots([[-4.75,-.3],[4.75,-.3],[4.75,.3],[-4.75,.3]],56,om,SZ+.85,.13);o2.position.y=SY;S.add(o1,o2);
FRONT.concat(MID,[{x:-3,z:2.3,y:.4,s:.6,type:'long',hair:'#2b2230',skin:K[1],top:'#ff9ec4'},{x:3,z:2.3,y:.4,s:.6,type:'spike',hair:'#ffd98a',skin:K[3],top:'#45b7ff'},{x:0,z:2.3,y:.4,s:.6,type:'cap',hair:'#333',skin:K[0],top:'#fff',acc:'#7be04a'}]).forEach(o=>avatar({...o,s:o.s*.9}));const FR=av.slice();
avatar({x:-SX,z:0,s:.62,type:'pig',hair:'#c9682f',skin:K[3],top:'#a477ff',pants:'#ff6fa8',heart:1,acc:'#ffd23f'});avatar({x:SX,z:0,s:.62,type:'curl',hair:'#4a2f25',skin:K[0],top:'#ff8a3d',pants:'#2f3550',heart:1});
const me=av[av.length-2],you=av[av.length-1];
[me,you].forEach(a=>{const c=a.body.children;[[1,2,-1],[3,4,1]].forEach(([l,sh2,s])=>{c[l].rotation.x=-Math.PI/2;c[l].position.set(s*.5,1.25,.6);c[sh2].rotation.x=-Math.PI/2+.25;c[sh2].position.set(s*.5,1.3,1.6)})});
// 제목, 한 줄, 하늘색1, 하늘색2, 전광판, 포즈
const RES=[['찰떡 콤비','말 안 해도 통하는 사이','#ff4b7a','#ffb3c8','눈빛만 봐도 통과',0],['티격태격형','싸워도 금방 웃음 터져','#ff8a2e','#ffd48a','싸움 5분 화해 5초',1],['극과 극 커플','달라서 매일이 새로워','#2f8dff','#a6dcff','너는 짜장 나는 짬뽕',2],['먹방 메이트','만나면 메뉴부터 골라','#19b98c','#a5f0d4','2차는 무조건 디저트',0],['집사와 고양이','튕기다가 슬쩍 옆에 와','#9b5cff','#d9bcff','간식 주면 애교 발사',2],['느긋한 온돌형','천천히 데워져 오래 가','#1fa9e0','#aeeaff','약불로 평생 따끈',3],['꿀 뚝뚝 커플','같이 있던 친구들 퇴장','#e8489e','#ffb7e0','애칭만 벌써 12개',3],['천생연분','돌고 돌아도 결국 너야','#e8343f','#ffb0a0','하늘이 도장 쾅!',0]];
// 포즈: [왼쪽 캐릭터 바깥팔, 안쪽팔, 오른쪽 바깥팔, 안쪽팔, 고개 돌림]
const POSE=[[2.6,2.4,2.6,2.4,0],[.35,1.75,.35,1.75,.45],[2.9,.4,.4,2.9,-.3],[.6,2.2,.6,2.2,.5]];
window.draw=(f,cover)=>{const{k,d,win,near,ph,dir}=clock(f,cover),r=RES[k%8];tint(win,near);
 const u=d/BEAT*Math.PI,th=cover?.2:.46*(Math.sin(u)+.25*Math.sin(3*u))*dir,hx=-Math.sin(th)*6;
 hemi.color.set(win?'#fff':'#e2f0b0');hemi.groundColor.set(win?'#ffe6c8':'#2c3d14');hemi.intensity=win?1:.85;sun.color.set(win?'#fff3dd':'#eef5c0');sun.intensity=win?1.7:1.35;S.environmentIntensity=win?1:.5;glow.color.set('#ffe07a');glow.intensity=win?4:4+near*18;
 sky(win?[r[2],r[3],'#ffffff']:['#101c0c','#33501c','#a3b04a']);rays.visible=win;moon.visible=!win;o1.visible=o2.visible=!win;om.color.copy(GOLD).lerp(WHITE,near*.5);hm.emissiveIntensity=.25+near*.3;
 ff.forEach(o=>{const q=o.userData;o.visible=!win;o.position.x=q[0]+.35*Math.sin(ph*q[3]+q[2]);o.position.y=q[1]+.3*Math.cos(ph*q[3]+q[2]*2)});sw.rotation.x=win?0:.4*Math.sin(ph);
 saw.rotation.z=win?0:th;ht.scale.setScalar(win?HS*1.12:HS);
 crowd(FR,win,near,hx,ph);const P=POSE[r[5]];
 [me,you].forEach((a,i)=>{const s=i?1:-1,t=win?0:th,c=Math.cos(t),n=Math.sin(t),lx=s*SX,ly=.2-.76*.62;a.o.x=lx;face(a,win,win?0:Math.max(.35,near),lx-s*4);
  a.G.position.set(lx*c-ly*n,SY+lx*n+ly*c+(win?.12:0),SZ-.1);a.G.rotation.set(0,win?-s*.1:-s*.2,t*.45);a.body.position.set(0,0,0);a.body.rotation.set(0,0,win&&r[5]==3?-s*-.1:0);
  a.h.rotation.set(win?-.08:0,win?-s*P[4]:-s*.2,win?s*.08:-t*.3);
  a.arms.forEach((m,j)=>{const q=j?1:-1,inn=q!=s;if(win)m.rotation.set(-.2,0,q*P[i*2+(inn?1:0)]);else{const up=s*th>0;m.rotation.set(inn?-.7:-.2,0,q*(inn?.55:.5+Math.max(0,s*th)*4))}})});
 burst(win,k,(px,py)=>py>530&&py<1380&&px>90&&px<990);
 const G=L1.g;G.fillStyle=win?'#fff8ea':'#16240c';G.fillRect(0,0,1380,186);G.textAlign='center';G.textBaseline='middle';G.font='128px BHS';G.fillStyle=win?r[2]:'#d8f06a';G.fillText(win?r[4]:'궁합 재는 중',win?690:635,98);
 if(!win)for(let i=0;i<3;i++){G.beginPath();G.arc(1030+i*48,122-(Math.floor(f/6.5)%4==i?22:0),14,0,7);G.fill()}L1.t.needsUpdate=true;
 R.render(S,cam);g.drawImage(R.domElement,0,0);
 if(cover){pill('기회는 딱 8번',235,'#ff5d8f');duo('커플 ','시소',390,160,'#fff','#ffd84a')}
 else if(win){pill('우리 궁합 유형',235,r[2]);txt(r[0],392,136,'#fff','BHS',26);txt(r[1],474,52,'#fff3b0','JUA',16)}
 else{pill('커플 시소',235,'#ff5d8f');duo('수평일 때 ','멈춰!',368,124,'#fff','#ffd84a');txt('멈춘 화면이 우리 궁합!',450,50,'#f4ffd6','JUA',15)}
 return cv.toDataURL('image/jpeg',.95)};
