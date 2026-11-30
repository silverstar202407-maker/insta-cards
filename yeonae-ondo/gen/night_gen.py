"""연애온도 새벽 1시 공감 글 릴스 (1080x1920, 12초)
사용: python3 night_gen.py content.json
content.json: {"title":["줄1","줄2"], "hl":"제목 중 강조할 말", "sub":"작은 설명 한 줄",
 "rows":["1번 문장 (<b>강조</b>)", ...5~8개], "end":"맨 아래 밑줄 한 줄", "out":"../reels/T_night.mp4"}
"""
import asyncio, os, sys, json, subprocess, shutil, random
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
if not os.path.isdir("node_modules/@fontsource/black-han-sans"):
    subprocess.run("npm init -y >/dev/null && npm i @fontsource/black-han-sans >/dev/null 2>&1",shell=True,check=True)
C=json.load(open(sys.argv[1])); random.seed(len(C["title"][0]))
HL=C.get("hl",""); HC=C.get("hl_color","#FF7AA8")
def t(x): return x.replace(HL,f'<span style="color:{HC}">{HL}</span>') if HL else x
def fit(txt,mx,w=940):
    n=sum(0.5 if c in " !?.,~" else 1 for c in txt); return int(min(mx,w/(n*0.98)))
ts=min(fit(x,104) for x in C["title"])
stars="".join(f'<div class="st" style="left:{random.randint(0,1080)}px;top:{random.randint(0,1920)}px;width:{(s:=random.choice([3,4,5]))}px;height:{s}px;animation-delay:{random.random()*3:.2f}s;opacity:{random.uniform(.2,.7):.2f}"></div>' for _ in range(70))
N=len(C["rows"]); fs=44 if N<=6 else 40
rows="".join(f'<div class="an row" style="display:flex;gap:18px;font-size:{fs}px;line-height:1.45;margin-bottom:{40 if N<=6 else 30}px"><span style="flex:none;width:52px;height:52px;border-radius:50%;background:{["#C6FF4D","#FFB3E6","#7DE3FF","#FFE14D"][i%4]};color:#111;font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center;margin-top:4px">{i+1}</span><span>{r}</span></div>' for i,r in enumerate(C["rows"]))
html=f'''<html><head><meta charset="utf-8"><style>
@import url("node_modules/@fontsource/black-han-sans/index.css");
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Noto Sans CJK KR';color:#EDEBF5;letter-spacing:-1px;background:#121025}}
.st{{position:absolute;border-radius:50%;background:#fff}}
b{{font-weight:900;color:#FFE14D}}
</style></head><body>{stars}
<div class="an" data-s="0.1" style="position:absolute;top:80px;left:70px;background:#C6FF4D;color:#111;font-weight:900;font-size:30px;padding:8px 22px;border-radius:30px;letter-spacing:1px">♥ 연애온도</div>
<div style="position:absolute;top:80px;right:80px;font-size:84px" id="moon">🌙</div>
<div style="position:absolute;top:200px;bottom:150px;left:70px;right:60px;display:flex;flex-direction:column;justify-content:center">
 <div class="an" data-s="0.3" style="font-family:'Black Han Sans';font-size:{ts}px;line-height:1.12;color:#fff;white-space:nowrap">{"<br>".join(t(x) for x in C["title"])}</div>
 <div class="an" data-s="0.8" style="margin-top:30px;font-size:34px;color:#A9A4C2">{C.get("sub","")}</div>
 <div style="margin-top:70px">{rows}</div>
 <div class="an" id="end" style="margin-top:50px;font-size:38px;font-weight:900;color:#fff"><span style="border-bottom:5px solid {HC};padding-bottom:6px">{C["end"]}</span></div>
</div>
<div style="position:absolute;bottom:70px;left:0;right:0;text-align:center;font-size:26px;color:#6F6A8C;font-weight:700;letter-spacing:0">@yeonae.ondo</div>
<script>
const rows=[...document.querySelectorAll('.row')];
rows.forEach((r,i)=>r.dataset.s=(1.4+i*0.55).toFixed(2));
document.getElementById('end').dataset.s=(1.4+rows.length*0.55+0.4).toFixed(2);
const st=[...document.querySelectorAll('.st')];
function setT(t){{
 document.querySelectorAll('.an').forEach(e=>{{const s=+e.dataset.s;let p=Math.min(1,Math.max(0,(t-s)/0.6));
  e.style.opacity=p; e.style.transform=`translateY(${{(1-p)*24}}px)`;}});
 st.forEach((e,i)=>e.style.opacity=(0.25+0.45*(0.5+0.5*Math.sin(t*2+i))).toFixed(2));
 document.getElementById('moon').style.transform=`rotate(${{-8+6*Math.sin(t*1.5)}}deg)`;
}}
</script></body></html>'''
open("night.html","w").write(html)
DUR,FPS=14,30
async def run():
    shutil.rmtree("frames",ignore_errors=True); os.makedirs("frames")
    async with async_playwright() as p:
        exe="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        b=await (p.chromium.launch(executable_path=exe) if exe else p.chromium.launch())
        P=await b.new_page(viewport={"width":1080,"height":1920})
        await P.goto("file://"+os.path.abspath("night.html")); await P.wait_for_timeout(800)
        for f in range(DUR*FPS):
            await P.evaluate(f"setT({f/FPS})"); await P.screenshot(path=f"frames/{f:04d}.jpg",type="jpeg",quality=92)
        await b.close()
asyncio.run(run())
out=os.path.abspath(C["out"]); os.makedirs(os.path.dirname(out),exist_ok=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i","frames/%04d.jpg","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",out],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-ss","11","-i",out,"-frames:v","1",out.replace(".mp4","_check.jpg")])
shutil.rmtree("frames",ignore_errors=True); print(out)
