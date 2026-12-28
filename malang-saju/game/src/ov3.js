process.chdir('/home/claude/mal/v');const p=require('/home/claude/mal/v/node_modules/puppeteer-core'),fs=require('fs');
const src=fs.readFileSync('y.js','utf8'),mb=fs.readFileSync('mbase.js','utf8').split('\n');
const fn=mb.filter(l=>/^function (txt|T|D2|tag|logo)\(/.test(l)).join('\n');const RES=src.match(/const RES=(\[.*?\]);\s*$/m)||src.match(/const RES=(\[\[.*?\]\]);/);
const fx=s=>s.replace(',215,',',206,');const winl=src.match(/if\(win\)\{(tag\('2027년.*?)\}\s*\n/)[1],lk=src.match(/else\{(tag\('2027 신.*?)\}/)[1];
(async()=>{const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const g=await b.newPage();g.on('pageerror',e=>console.log(String(e)));
const font=fs.readFileSync('/home/claude/hq/jua.ttf').toString('base64');
await g.setContent(`<style>@font-face{font-family:JUA;src:url(data:font/ttf;base64,${font})}body{font-family:JUA}</style>말랑<canvas id=c width=1080 height=1920></canvas>`);
await g.addScriptTag({content:`const g=document.getElementById('c').getContext('2d');let LG;${fn}\nconst RES=${RES[1]};
window.pre=async()=>{await document.fonts.load('40px JUA','말랑운');LG=await Promise.all(window.LOGO.map(s=>new Promise(r=>{const i=new Image;i.onload=()=>r(i);i.src=s})))};
const st=()=>{g.clearRect(0,0,1080,1920);g.save();g.translate(0,-14);logo(false);g.restore()};
window.lk=(p,a,b,c)=>{st();tag(p,206,'#8DAD91');D2(a,b,350,108,'#fff','#FFD27A');T(c,430,50,'#FFF6E8',14);return document.getElementById('c').toDataURL()};
window.wn=(p,a,b,c,col,n,gl)=>{st();tag(p,206,col);let z=136;g.font=z+'px JUA';while(g.measureText(a+b).width>860){z-=2;g.font=z+'px JUA'}D2(a,b,352,z,'#fff','#FFD27A');T(c,432,50,'#FFF6E8',14);const w=560;g.fillStyle=col;g.beginPath();g.roundRect(540-w/2-10,468,w+20,104,52);g.fill();g.fillStyle='#FFF9EF';g.beginPath();g.roundRect(540-w/2,478,w,84,42);g.fill();g.font='46px JUA';g.textAlign='left';g.fillStyle='#5a382a';g.fillText(gl,300,537);for(let i=0;i<5;i++){g.fillStyle=i<n?col:'#e6dccb';g.beginPath();g.ellipse(520+i*58,521,23,20,0,0,7);g.fill()}return document.getElementById('c').toDataURL()}`});
await g.evaluate(a=>{window.LOGO=a},['logo','logow'].map(n=>'data:image/png;base64,'+fs.readFileSync(n+'.png').toString('base64')));
await g.evaluate(()=>pre());const J=JSON.parse(fs.readFileSync('/home/claude/hq/texts.json','utf8'));for(const[n,t]of Object.entries(J))fs.writeFileSync('/home/claude/hq/tx/'+n+'.png',Buffer.from((await g.evaluate((n,t)=>(t.length==4?lk:wn)(...t),n,t)).split(',')[1],'base64'));await b.close()})()