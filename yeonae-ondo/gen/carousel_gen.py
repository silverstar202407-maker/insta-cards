"""연애온도 카드뉴스 캐러셀 생성기 (Y2K 팝, 1080x1350 JPEG)
사용: python3 carousel_gen.py content.json
content.json: {"bg":"#FFC7A8","category":"연애심리","title":["연인이 나를","진짜 편하게 생각한다는","신호 7가지"],
 "items":[{"head":"짧은 소제목","body":"본문 2~3줄 (<br>, <b> 사용)"}, ... 7개],
 "out_dir":"../carousel/2026-12-01"}
결과: out_dir/01.jpg(표지) ~ 0N.jpg(항목) + 마지막(팔로우) 장
"""
import asyncio, os, sys, json, subprocess
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
if not os.path.isdir("node_modules/@fontsource/black-han-sans"):
    subprocess.run("npm init -y >/dev/null && npm i @fontsource/black-han-sans >/dev/null 2>&1",shell=True,check=True)
C=json.load(open(sys.argv[1])); BG=C["bg"]; N=len(C["items"])
COL=["#C6FF4D","#FFB3E6","#7DE3FF","#FFE14D"]
CSS=f"""@import url("node_modules/@fontsource/black-han-sans/index.css");
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:'Noto Sans CJK KR';letter-spacing:-1.2px;color:#111;
 background:{BG};background-image:radial-gradient(#ffffff55 3px,transparent 3px);background-size:40px 40px}}
b{{font-weight:900}}
.tag{{position:absolute;top:70px;left:70px;background:#111;color:#C6FF4D;font-weight:900;font-size:30px;padding:8px 22px;border-radius:30px;letter-spacing:1px}}
.ttl{{font-family:'Black Han Sans';color:#fff;-webkit-text-stroke:12px #111;paint-order:stroke fill;text-shadow:8px 8px 0 #111;letter-spacing:-2px;line-height:1.05}}
.card{{background:#fff;border:5px solid #111;border-radius:26px;box-shadow:9px 9px 0 #111}}
.foot{{position:absolute;bottom:44px;left:70px;right:70px;display:flex;justify-content:space-between;font-size:28px;font-weight:900;letter-spacing:0}}
"""
def fit(t,mx,w=940):
    n=sum(0.5 if c in " !?.,~" else 1 for c in t); return int(min(mx,w/(n*0.98)))
def page(b): return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{b}</body></html>'
total=N+2; pages=[]
T=C["title"]; ts=[min(fit(x,130) for x in T)]*len(T)
pages.append(page(f'''<div class="tag">♥ 연애온도</div>
<div style="position:absolute;top:60px;right:70px;font-size:120px;transform:rotate(14deg)">⭐</div>
<div style="position:absolute;top:0;bottom:0;left:70px;right:50px;display:flex;flex-direction:column;justify-content:center">
 <div><span style="display:inline-block;background:#FF7AA8;border:5px solid #111;border-radius:16px;box-shadow:6px 6px 0 #111;font-weight:900;font-size:40px;padding:4px 22px;transform:rotate(-3deg);letter-spacing:0">{C.get("category","연애심리")}</span></div>
 {f'<div class="card" style="margin:0 0 40px;height:430px;border-width:6px;background:url({C["cover_img"]}) center/cover;transform:rotate(-1.5deg)"></div>' if C.get("cover_img") else ""}
 <div class="ttl" style="margin-top:{30 if C.get("cover_img") else 40}px;white-space:nowrap">{"<br>".join(f'<span style="font-size:{int(z*(0.85 if C.get("cover_img") else 1))}px">{x}</span>' for x,z in zip(T,ts))}</div>
 <div style="margin-top:56px;font-size:38px;font-weight:900;letter-spacing:-1px">{C.get("sub","옆으로 넘겨서 확인해 봐 →")}</div></div>
<div class="foot"><span>@yeonae.ondo</span><span>1/{total}</span></div>'''))
for i,it in enumerate(C["items"],1):
    pages.append(page(f'''<div class="tag">♥ 연애온도</div>
<div style="position:absolute;top:70px;right:70px;font-size:28px;font-weight:900;background:#fff;border:4px solid #111;border-radius:30px;padding:6px 20px;letter-spacing:0;max-width:600px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{" ".join(T)}</div>
<div style="position:absolute;top:0;bottom:0;left:70px;right:70px;display:flex;flex-direction:column;justify-content:center">
 {f'<div class="card" style="height:400px;margin-bottom:-60px;border-width:6px;background:url({it["img"]}) center 30%/cover"></div>' if it.get("img") else ""}
 <div style="position:relative;margin-left:{30 if it.get("img") else 0}px;width:150px;height:150px;border-radius:50%;background:{COL[(i-1)%4]};border:6px solid #111;box-shadow:7px 7px 0 #111;display:flex;align-items:center;justify-content:center;font-family:'Black Han Sans';font-size:84px">{i}</div>
 <div style="margin-top:{30 if it.get("img") else 44}px;font-family:'Black Han Sans';font-size:{fit(it["head"],92 if not it.get("img") else 80,940)}px;line-height:1.15;white-space:nowrap">{it["head"]}</div>
 <div class="card" style="margin-top:{30 if it.get("img") else 44}px;padding:{"34px 46px" if it.get("img") else "54px 56px"};font-size:{40 if it.get("img") else 46}px;line-height:1.55;color:#222">{it["body"]}</div></div>
<div class="foot"><span>@yeonae.ondo</span><span>{i+1}/{total}</span></div>'''))
icons=[("#C6FF4D",'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"/>',"팔로우"),("#7DE3FF",'<path d="M6 3h12v18l-6-4-6 4z"/>',"저장"),("#FF7AA8",'<path d="M22 3L2 10l8 3 3 8z"/><path d="M10 13L22 3"/>',"공유")]
ic="".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px"><div style="width:200px;height:200px;border-radius:50%;background:{c};border:6px solid #111;box-shadow:8px 8px 0 #111;display:flex;align-items:center;justify-content:center"><svg width="96" height="96" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{s}</svg></div><div style="font-family:Black Han Sans;font-size:48px">{t}</div></div>' for c,s,t in icons)
pages.append(page(f'''<div class="tag">♥ 연애온도</div>
<div style="position:absolute;top:0;bottom:0;left:0;right:0;display:flex;flex-direction:column;align-items:center;justify-content:center">
 <div class="ttl" style="font-size:100px;text-align:center">{C.get("end_title","공감됐다면<br>저장해 두기!")}</div>
 <div style="display:flex;gap:56px;margin-top:80px">{ic}</div>
 <div style="margin-top:70px;font-size:36px;font-weight:900;letter-spacing:-1px">매일 연애가 조금 더 따뜻해지는 곳, 연애온도</div></div>
<div class="foot"><span>@yeonae.ondo</span><span>{total}/{total}</span></div>'''))
async def run():
    out=os.path.abspath(C["out_dir"]); os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        exe="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        b=await (p.chromium.launch(executable_path=exe) if exe else p.chromium.launch())
        P=await b.new_page(viewport={"width":1080,"height":1350})
        for k,h in enumerate(pages,1):
            open("car.html","w").write(h); await P.goto("file://"+os.path.abspath("car.html")); await P.wait_for_timeout(400)
            await P.screenshot(path=f"{out}/{k:02d}.jpg",type="jpeg",quality=92)
        await b.close()
    print(out, len(pages))
asyncio.run(run())
