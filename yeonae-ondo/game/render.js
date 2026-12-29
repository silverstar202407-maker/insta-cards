// node render.js <이름> test 0,8,12,13  |  node render.js <이름> all   (build/<이름>.bundle.js 필요)
const X=process.argv[2];const p=require('puppeteer-core'),fs=require('fs'),{spawn}=require('child_process');
const b64=n=>{const d=`node_modules/@fontsource/${n}/`;return fs.readFileSync(d+'index.css','utf8').replace(/url\(\.\/files\/([^)]+\.woff2)\)/g,(m,f)=>`url(data:font/woff2;base64,${fs.readFileSync(d+'files/'+f).toString('base64')})`).replace(/, url\(\.\/files[^)]*\.woff\) format\('woff'\)/g,'')};
(async()=>{const b=await p.launch({executablePath:'/usr/bin/google-chrome',protocolTimeout:600000,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const g=await b.newPage();
const css=(b64('black-han-sans')+b64('jua')).replace(/'Black Han Sans'/g,'BHS').replace(/'Jua'/g,'JUA');g.on('pageerror',e=>console.log(String(e)));g.on('console',m=>m.type()=='error'&&console.log(m.text()));
await g.setContent(`<style>${css}</style><canvas id=c width=1080 height=1920></canvas>`);await g.evaluate(async s=>{await Promise.all([document.fonts.load('40px BHS',s),document.fonts.load('40px JUA',s)])},fs.readFileSync(`build/${X}.src.js`,'utf8')+'0123456789 !,?-.°C');
const KEYS=['shadow','rim','godrays','bloom','fog','particles','vignette','grade'],fx=JSON.parse(fs.readFileSync('fx.json','utf8')),E=(process.env.FX||'').trim();
if(E){const L=E.split(',').map(s=>s.trim()).filter(Boolean);for(const s of L)if(!['all','none'].includes(s)&&!KEYS.includes(s.replace(/^-/,'')))throw new Error('모르는 빛 효과: '+s);
 if(L.includes('none')||L.some(s=>!s.startsWith('-')&&s!='all'))KEYS.forEach(k=>fx[k]=false);if(L.includes('all'))KEYS.forEach(k=>fx[k]=true);for(const s of L){if(s.startsWith('-'))fx[s.slice(1)]=false;else if(KEYS.includes(s))fx[s]=true}}
console.log('FX',KEYS.filter(k=>fx[k]).join(',')||'none');await g.evaluate(o=>{window.FXCFG=o},fx);
await g.addScriptTag({path:`build/${X}.bundle.js`});
const shot=async(f,c)=>Buffer.from((await g.evaluate((f,c)=>draw(f,c),f,c)).split(',')[1],'base64');
if(process.argv[3]=='test'){for(const f of(process.argv[4]||'0,11,13').split(',')){const t=Date.now();fs.writeFileSync(`build/${X}_${f}.jpg`,await shot(+f));console.log(f,Date.now()-t,'ms')}fs.writeFileSync(`build/${X}_cover.jpg`,await shot(0,true))}
else{fs.rmSync('build/fr_'+X,{recursive:true,force:true});fs.mkdirSync('build/fr_'+X);const lock={};for(let f=0;f<208;f++){const w=f%26==13,k=f%52;let im;if(w)im=await shot(f);else im=lock[k]||(lock[k]=await shot(k));fs.writeFileSync(`build/fr_${X}/${String(f).padStart(3,'0')}.jpg`,im)}}
await b.close()})()
