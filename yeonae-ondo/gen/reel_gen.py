"""연애온도 MBTI 리스트 릴스 생성기 (Y2K 팝 양식, 1080x1920, 12초)
사용: python3 reel_gen.py content.json  -> content.json의 "out" 경로에 mp4 생성
content.json 예:
{"bg":"#8EC5FF","title1":"MBTI별","title2":"회피형 모드 ON!","pill":"내 애인은 몇 번째? 👀",
 "rows":[["ESFP","진지한 얘기 나오면 <b>갑자기 웃김</b>"], ... 15개],
 "last":["INTJ","이미 마음 정리 끝남 🖤"], "out":"../reels/2026-11-30.mp4"}
"""
import asyncio, os, sys, json, subprocess, shutil
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
if not os.path.isdir("node_modules/@fontsource/black-han-sans"):
    subprocess.run("npm init -y >/dev/null && npm i @fontsource/black-han-sans >/dev/null 2>&1",shell=True,check=True)
C=json.load(open(sys.argv[1]))
COL=["#C6FF4D","#FFB3E6","#7DE3FF","#FFE14D"]
CSS="""@import url("node_modules/@fontsource/black-han-sans/index.css");
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Noto Sans CJK KR';letter-spacing:-1.2px;color:#111;
 background:BG;background-image:radial-gradient(#ffffff55 3px,transparent 3px);background-size:40px 40px}
b{font-weight:900}
.tag{position:absolute;background:#111;color:#C6FF4D;font-weight:900;font-size:30px;padding:8px 22px;border-radius:30px;letter-spacing:1px}
.ttl{font-family:'Black Han Sans';color:#fff;-webkit-text-stroke:12px #111;paint-order:stroke fill;text-shadow:8px 8px 0 #111;letter-spacing:-2px}
.card{background:#fff;border:4px solid #111;border-radius:18px;box-shadow:6px 6px 0 #111}
.bdg{border:3px solid #111;border-radius:12px;padding:2px 0;font-weight:900;letter-spacing:1px;font-size:26px;width:118px;text-align:center;margin-right:22px}
""".replace("BG",C["bg"])
rows=C["rows"]
lst="".join(f'<div class="card an row" style="display:flex;align-items:center;height:68px;margin-bottom:13px;padding:0 22px;font-size:36px"><span class="bdg" style="background:{COL[i%4]}">{m}</span><span>{t}</span></div>' for i,(m,t) in enumerate(rows))
m,t=C["last"]
lst+=f'<div class="card an row" style="display:flex;align-items:center;height:80px;padding:0 22px;font-size:38px;background:#111;color:#C6FF4D;box-shadow:6px 6px 0 #FF7AA8"><span class="bdg" style="background:#FF7AA8;color:#111;border-color:#fff">{m}</span><b>{t}</b></div>'
title2_size=104 if len(C["title2"])<=9 else 92
html=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="tag an" data-s="0.1" data-k="pop" style="top:80px;left:70px">♥ 연애온도</div>
<div id="star" style="position:absolute;top:60px;right:80px;font-size:130px">⭐</div>
<div class="ttl an" data-s="0.25" data-k="big" style="position:absolute;top:150px;left:70px;right:60px;font-size:104px;line-height:1.05">{C["title1"]}<br><span style="font-size:{title2_size}px">{C["title2"]}</span></div>
<div class="an" data-s="0.85" data-k="pop" style="position:absolute;top:400px;left:70px;font-size:34px;font-weight:900;background:#fff;border:4px solid #111;border-radius:30px;padding:6px 24px;letter-spacing:0">{C["pill"]}</div>
<div style="position:absolute;top:500px;left:60px;right:66px">{lst}</div>
<div class="an" data-s="7.0" data-k="fade" style="position:absolute;bottom:44px;left:0;right:0;text-align:center;font-size:24px;color:#222;font-weight:700;letter-spacing:0">재미로 보는 MBTI예요 · 과학적으로 검증된 유형 분류는 아니에요 · @yeonae.ondo</div>
<script>
const rows=[...document.querySelectorAll('.row')];
rows.forEach((r,i)=>{{r.dataset.s=(1.3+i*0.32).toFixed(2);r.dataset.k=(i==rows.length-1)?'big':'slide'}});
function back(x){{const c=1.9;x=x-1;return 1+(c+1)*x*x*x+c*x*x}}
function setT(t){{
 document.querySelectorAll('.an').forEach(e=>{{
  const s=+e.dataset.s,k=e.dataset.k,d=k=='fade'?0.6:0.45;let p=Math.min(1,Math.max(0,(t-s)/d));const b=back(p);let tr='';
  if(k=='slide') tr=`translateX(${{(1-b)*-160}}px)`; if(k=='pop') tr=`scale(${{0.4+0.6*b}})`; if(k=='big') tr=`scale(${{0.3+0.7*b}})`;
  e.style.opacity=p<=0?0:Math.min(1,p*2.5); e.style.transform=tr; e.style.transformOrigin='left center';}});
 const last=rows[rows.length-1],ls=+last.dataset.s+0.6;
 if(t>ls){{const q=Math.max(0,Math.sin((t-ls)*5));last.style.transform=`scale(${{1+0.025*q}})`;last.style.boxShadow=`${{6+4*q}}px ${{6+4*q}}px 0 #FF7AA8`}}
 document.getElementById('star').style.transform=`rotate(${{14+10*Math.sin(t*3)}}deg) scale(${{1+0.06*Math.sin(t*6)}})`;
}}
</script></body></html>'''
open("reel.html","w").write(html)
DUR,FPS=12,30
async def run():
    shutil.rmtree("frames",ignore_errors=True); os.makedirs("frames")
    async with async_playwright() as p:
        exe="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        b=await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        P=await b.new_page(viewport={"width":1080,"height":1920})
        await P.goto("file://"+os.path.abspath("reel.html")); await P.wait_for_timeout(800)
        for f in range(DUR*FPS):
            await P.evaluate(f"setT({f/FPS})"); await P.screenshot(path=f"frames/{f:04d}.jpg",type="jpeg",quality=92)
        await b.close()
asyncio.run(run())
out=os.path.abspath(C["out"]); os.makedirs(os.path.dirname(out),exist_ok=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i","frames/%04d.jpg","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",out],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-ss","9","-i",out,"-frames:v","1",out.replace(".mp4","_check.jpg")])
shutil.rmtree("frames",ignore_errors=True)
print(out)
