// 빛 효과 8가지. common.js 뒤, 장면 파일 앞에 붙는다. 장면 코드는 건드리지 않는다.
// window.FX 의 값을 true/false 로 바꾸면 효과가 하나씩 켜지고 꺼진다(기본값은 fx.json).
// 움직임은 전부 ph(52프레임 주기)의 정수 배라서 잠김 프레임 재사용 규칙을 지킨다.
// 빛줄기는 가운데에서 퍼지는 방사형이 아니라, 왼쪽 위에서 비스듬히 내려오는 나란한 줄기다.
{
const FX=window.FX=Object.assign({shadow:true,rim:true,godrays:true,bloom:true,fog:true,particles:true,vignette:true,grade:true},window.FXCFG||{});
let cur={win:false,near:0,ph:0};
let inner=null;const outer=(f,c)=>{cur=clock(f,c);return inner(f,c)};
Object.defineProperty(window,'draw',{configurable:true,get:()=>inner&&outer,set:v=>{inner=v}});
rays.children.forEach(m=>m.material.fog=false);

// ── 가장자리 빛: 뒤쪽 오른편에서 비추는 빛이 물체 윤곽에만 걸린다
const rimU={fxRimDir:{value:new THREE.Vector3()},fxRimCol:{value:new THREE.Color()},fxRimK:{value:0}};
const rimW=new THREE.Vector3(.72,.28,-.63).normalize();
function patch(m){if(!m||!m.isMeshStandardMaterial||m.userData.fx)return;m.userData.fx=1;
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,rimU);s.fragmentShader='uniform vec3 fxRimDir;uniform vec3 fxRimCol;uniform float fxRimK;\n'+s.fragmentShader.replace('#include <opaque_fragment>',
 `{vec3 fxV=normalize(vViewPosition);float fxF=pow(1.-clamp(dot(normal,fxV),0.,1.),2.4);
  float fxB=smoothstep(0.,.7,dot(normal,fxRimDir));float fxUp=1.-smoothstep(.9,.995,inverseTransformDirection(normal,viewMatrix).y);
  outgoingLight+=fxRimCol*(fxF*fxB*fxUp*fxRimK);}
 #include <opaque_fragment>`)};m.needsUpdate=true}

// ── 빛줄기: 나란한 줄기 두 겹(무대 뒤 진하게, 무대 앞 옅게). 앞에 있는 물체가 자연스럽게 가린다
const rayMat=(cs,k)=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{ph:{value:0},k:{value:k},col:{value:new THREE.Color('#fff')}},
 vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec2 vUv;uniform float ph,k;uniform vec3 col;
 float b(float x,float c,float w,float a){float d=(x-c)/w;return exp(-d*d)*a;}
 void main(){float x=(vUv.x-.5)*44.,v=vUv.y;float s=${cs.map((q,i)=>`b(x,${q[0].toFixed(2)},${q[1].toFixed(2)},${(1-q[2]).toFixed(2)}+${q[2].toFixed(2)}*sin(ph*${1+i%2}.+${(i*1.7).toFixed(1)}))`).join('+')};
  float fade=smoothstep(.3,.82,v);gl_FragColor=vec4(col*s*fade*k,1.);
  #include <colorspace_fragment>
 }`});
const rayA=new THREE.Mesh(new THREE.PlaneGeometry(44,50),rayMat([[-7.2,.55,.4],[-4.9,.3,.5],[-2.6,.8,.3],[.2,.35,.5],[2.3,.65,.35],[4.6,.3,.5],[6.9,.7,.4]],.27));
const rayB=new THREE.Mesh(new THREE.PlaneGeometry(44,50),rayMat([[-5.6,.5,.45],[-1.3,.4,.5],[3.4,.6,.4]],.11));
rayA.position.set(1.5,10,-7.5);rayB.position.set(1,10,3);rayA.rotation.z=rayB.rotation.z=.42;rayA.renderOrder=2;rayB.renderOrder=3;S.add(rayA,rayB);

// ── 안개: 거리 안개 + 무대 뒤에 깔리는 옅은 안개 띠
const fog=new THREE.Fog('#fff',37,68),fogC=new THREE.Color();
const mc=document.createElement('canvas');mc.width=512;mc.height=128;{const q=mc.getContext('2d');let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<46;i++){const x=r()*512,y=40+r()*56,rr=26+r()*44;for(const dx of[-512,0,512]){const gr=q.createRadialGradient(x+dx,y,0,x+dx,y,rr);gr.addColorStop(0,'rgba(255,255,255,.2)');gr.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=gr;q.fillRect(x+dx-rr,y-rr,rr*2,rr*2)}}}
const mt=new THREE.CanvasTexture(mc);mt.wrapS=THREE.RepeatWrapping;mt.colorSpace=THREE.SRGBColorSpace;
const mist=[[-6.2,7.4,40,9,.55,1],[-12.5,8,52,13,.75,-1]].map(([z,y,w,h,o,d],i)=>{const t=mt.clone();t.needsUpdate=true;t.repeat.x=1.5;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:o,depthWrite:false,fog:false}));m.position.set(0,y,z);m.renderOrder=1;m.userData=[d,i*2.1,y];S.add(m);return m});

// ── 빛 입자: 천천히 떠오르며 깜빡이는 작은 빛 알갱이
const PN=70,pp=new Float32Array(PN*3),pa=new Float32Array(PN*2),pb=[];{let s=4242;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<PN;i++)pb.push([r()*17-8.5,r()*22,r()*15-9,r()*6.28,1+Math.floor(r()*2),.1+r()*.2,r()<.5?1:2])}
const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('sa',new THREE.BufferAttribute(pa,2));
const pts=new THREE.Points(pg,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{col:{value:new THREE.Color('#fff3c2')}},
 vertexShader:'attribute vec2 sa;varying float va;void main(){va=sa.y;vec4 mv=modelViewMatrix*vec4(position,1.);gl_PointSize=sa.x*projectionMatrix[1][1]*960./-mv.z;gl_Position=projectionMatrix*mv;}',
 fragmentShader:`varying float va;uniform vec3 col;void main(){float d=length(gl_PointCoord-.5)*2.;float a=smoothstep(1.,.0,d);gl_FragColor=vec4(col*(a*a*va+smoothstep(.35,.0,d)*va*.6),1.);
  #include <colorspace_fragment>
 }`}));pts.frustumCulled=false;pts.renderOrder=4;S.add(pts);
const pv=new THREE.Vector3();

// ── 번지는 빛·비네트·색 보정: 3D 화면에만 입히는 후처리(제목 글자는 그 뒤에 그려지므로 영향 없음)
let ok=true,rt,b1,b2,c1,c2;const TY=R.extensions.has('EXT_color_buffer_float')||R.extensions.has('EXT_color_buffer_half_float')?THREE.HalfFloatType:THREE.UnsignedByteType;const mk=(w,h,o={})=>new THREE.WebGLRenderTarget(w,h,{type:TY,depthBuffer:false,...o});
try{rt=mk(W,H,{samples:4,depthBuffer:true});b1=mk(W/4,H/4);b2=mk(W/4,H/4);c1=mk(W/8,H/8);c2=mk(W/8,H/8)}catch(e){ok=false}
const qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qs=new THREE.Scene(),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
const VS='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
const sm=(u,fs)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:VS,fragmentShader:fs,depthTest:false,depthWrite:false});
const mBright=sm({t:{value:null},px:{value:new THREE.Vector2(1/W,1/H)},th:{value:.6}},`varying vec2 vUv;uniform sampler2D t;uniform vec2 px;uniform float th;
 void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,mod(float(i),2.)<.5?-1.:1.)*px;c+=texture2D(t,vUv+o).rgb;}c*=.25;
  float l=mix(dot(c,vec3(.2126,.7152,.0722)),max(c.r,max(c.g,c.b)),.5);float w=smoothstep(th,th+.45,l);gl_FragColor=vec4(min(c,vec3(4.))*w,1.);}`);
const mBlur=sm({t:{value:null},d:{value:new THREE.Vector2()}},`varying vec2 vUv;uniform sampler2D t;uniform vec2 d;
 void main(){vec3 c=texture2D(t,vUv).rgb*.227;c+=(texture2D(t,vUv+d*1.385).rgb+texture2D(t,vUv-d*1.385).rgb)*.316;c+=(texture2D(t,vUv+d*3.231).rgb+texture2D(t,vUv-d*3.231).rgb)*.07;gl_FragColor=vec4(c,1.);}`);
const mCopy=sm({t:{value:null}},'varying vec2 vUv;uniform sampler2D t;void main(){gl_FragColor=vec4(texture2D(t,vUv).rgb,1.);}');
const mOut=sm({t:{value:null},a:{value:null},b:{value:null},bk:{value:0},vk:{value:0},gk:{value:0}},`varying vec2 vUv;uniform sampler2D t,a,b;uniform float bk,vk,gk;
 void main(){vec3 c=texture2D(t,vUv).rgb+(texture2D(a,vUv).rgb*.55+texture2D(b,vUv).rgb*.75)*bk;c=clamp(c,0.,1.);
  vec3 s=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));
  float l=dot(s,vec3(.299,.587,.114));vec3 q=mix(s,s*s*(3.-2.*s),.4);q=mix(vec3(dot(q,vec3(.299,.587,.114))),q,1.14);
  q+=(1.-l)*(1.-l)*vec3(-.02,.004,.045)+l*l*vec3(.035,.014,-.025);s=mix(s,clamp(q,0.,1.),gk);
  vec2 p=(vUv-.5)*vec2(1.25,1.);float v=smoothstep(.34,.82,length(p));s*=1.-vk*v*.6;gl_FragColor=vec4(s,1.);}`);
const pass=(m,to)=>{qm.material=m;R.setRenderTarget(to);base(qs,qc)};

const base=R.render.bind(R);
R.render=(sc,cm)=>{if(sc!==S)return base(sc,cm);const{win,near,ph}=cur;cm.updateMatrixWorld();
 sun.castShadow=!!FX.shadow;
 S.traverse(o=>{if(o.material)patch(o.material)});
 rimU.fxRimDir.value.copy(rimW).transformDirection(cm.matrixWorldInverse);rimU.fxRimK.value=FX.rim?(win?.5:.8+near*.15):0;rimU.fxRimCol.value.copy(win?WHITE:ICE).lerp(new THREE.Color(win?'#ffe9c4':'#ffffff'),.55);
 const d=sg.getImageData(0,300,1,1).data;fogC.setRGB(d[0]/255,d[1]/255,d[2]/255,THREE.SRGBColorSpace);
 fog.color.copy(fogC);S.fog=FX.fog?fog:null;
 mist.forEach(m=>{m.visible=!!FX.fog;m.material.color.copy(fogC).lerp(WHITE,win?.5:.25);m.material.map.offset.x=.08*Math.sin(ph+m.userData[1])*m.userData[0];m.position.y=m.userData[2]+.25*Math.sin(ph+m.userData[1]*2)});
 for(const m of[rayA,rayB]){m.visible=!!FX.godrays;m.material.uniforms.ph.value=ph;m.material.uniforms.col.value.copy(fogC).lerp(WHITE,.62).multiplyScalar(win?.55:1+near*.35)}
 pts.visible=!!FX.particles;if(FX.particles){for(let i=0;i<PN;i++){const q=pb[i],t=((ph/6.2832*q[6]+q[3])%1+1)%1,x=q[0]+.5*Math.sin(ph*q[4]+q[3]),y=1+((q[1]+t*22)%22),z=q[2];pp[i*3]=x;pp[i*3+1]=y;pp[i*3+2]=z;
   pv.set(x,y,z).project(cm);const py=(1-pv.y)*960,px=(pv.x+1)*540,edge=Math.min(1,Math.min(y-1,23-y)/2.5),hide=py>170&&py<500&&px>70&&px<1010;pa[i*2]=q[5];pa[i*2+1]=hide?0:edge*(.35+.3*Math.sin(ph*(2+q[4])+q[3]*3))*(win?.7:1)}
  pg.attributes.position.needsUpdate=pg.attributes.sa.needsUpdate=true}
 if(!ok||!(FX.bloom||FX.vignette||FX.grade)){R.setRenderTarget(null);return base(sc,cm)}
 R.setRenderTarget(rt);base(sc,cm);
 if(FX.bloom){mBright.uniforms.t.value=rt.texture;mBright.uniforms.th.value=win?1.02:.6+near*.12;pass(mBright,b1);
  for(const[src,tmp,dst,w,h]of[[b1,b2,b1,W/4,H/4]]){mBlur.uniforms.t.value=src.texture;mBlur.uniforms.d.value.set(1/w,0);pass(mBlur,tmp);mBlur.uniforms.t.value=tmp.texture;mBlur.uniforms.d.value.set(0,1/h);pass(mBlur,dst)}
  mCopy.uniforms.t.value=b1.texture;pass(mCopy,c1);
  for(let i=0;i<2;i++){mBlur.uniforms.t.value=c1.texture;mBlur.uniforms.d.value.set(8/W,0);pass(mBlur,c2);mBlur.uniforms.t.value=c2.texture;mBlur.uniforms.d.value.set(0,8/H);pass(mBlur,c1)}}
 const u=mOut.uniforms;u.t.value=rt.texture;u.a.value=b1.texture;u.b.value=c1.texture;u.bk.value=FX.bloom?(win?.3:.7-near*.25):0;u.vk.value=FX.vignette?(win?.6:1):0;u.gk.value=FX.grade?1:0;pass(mOut,null)};
}
