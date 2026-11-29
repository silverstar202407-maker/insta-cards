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
TYPE=C.get("type","mbti")
rows=C.get("rows",[]); m,t=C.get("last",["",""])
def fit(txt,maxpx,width=930):
    n=sum(0.5 if c in " !?.,~" else 1 for c in txt); return int(min(maxpx, width/(n*0.98)))
if TYPE=="ab":
    lst="";ROWGAP=0;foot=""
elif TYPE=="vs":
    VS=lambda a,c:f'<div style="flex:1;height:136px;background:{c};border:4px solid #111;border-radius:18px;box-shadow:5px 5px 0 #111;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;font-size:38px;line-height:1.25;padding:0 10px;letter-spacing:-1px">{a}</div>'
    allr=rows+[C["last"]]
    lst="".join(f'<div class="an row" style="display:flex;align-items:center;gap:14px;margin-bottom:{20 if i<len(allr)-1 else 0}px"><div style="width:52px;font-family:Black Han Sans;font-size:40px;color:{"#FF5C93" if i==len(allr)-1 else "#111"}">{i+1:02d}</div>{VS(a,"#FFD3EC" if i<len(allr)-1 else "#FF9EC8")}<div style="font-family:Black Han Sans;font-size:40px;color:#fff;-webkit-text-stroke:7px #111;paint-order:stroke fill">VS</div>{VS(b,"#C9F0FF" if i<len(allr)-1 else "#7DE3FF")}</div>' for i,(a,b) in enumerate(allr))
    lst+=f'<div class="an" data-s="{1.3+len(allr)*0.55:.2f}" data-k="pop" style="margin-top:34px;font-size:40px;font-weight:900;letter-spacing:-1px">{C.get("bottom","애인이랑 몇 개 똑같은지 비교해 봐 👀")}</div>'
    ROWGAP=0.55
elif TYPE=="action":
    ICON={"무시":'<path d="M5 5l14 14M19 5L5 19"/>',"좋아요":'<path d="M12 20l-7.5-7.5a4.5 4.5 0 0 1 7.5-5a4.5 4.5 0 0 1 7.5 5z"/>',"댓글":'<path d="M4 18l1.5-3.5A7.5 7.5 0 1 1 9 18.5z"/>',"공유":'<path d="M21 3L3 10l7 3 3 7z"/><path d="M10 13L21 3"/>',"리포스트":'<path d="M4 9h12l-3-3M20 15H8l3 3"/>',"팔로우":'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"/>'}
    BC={"무시":"#E2E2E2","좋아요":"#FFB3E6","댓글":"#7DE3FF","공유":"#FFE14D","리포스트":"#C6FF4D","팔로우":"#FF7AA8"}
    def arow(lab,txt,last=False):
        ic=f'<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICON.get(lab,"")}</svg>'
        bg="#111" if last else ("#F3F3F3" if lab=="무시" else "#fff")
        col="#C6FF4D" if last else ("#888" if lab=="무시" else "#111")
        sh="#FF7AA8" if last else "#111"
        return f'<div class="card an row" style="display:flex;align-items:center;gap:26px;min-height:132px;margin-bottom:{0 if last else 14}px;padding:18px 26px;background:{bg};color:{col};box-shadow:6px 6px 0 {sh}"><div style="width:150px;flex:none;display:flex;flex-direction:column;align-items:center;gap:6px"><div style="width:74px;height:74px;border-radius:50%;background:{BC.get(lab,"#fff")};border:4px solid {"#fff" if last else "#111"};display:flex;align-items:center;justify-content:center">{ic}</div><div style="font-weight:900;font-size:30px;letter-spacing:0">{lab}</div></div><div style="font-size:39px;line-height:1.4;letter-spacing:-1px;font-weight:{900 if last else 400}">{txt}</div></div>'
    lst="".join(arow(a,b) for a,b in rows)+arow(m,t,True)
    lst+=f'<div class="an" data-s="{1.3+len(rows)*0.6+0.8:.2f}" data-k="pop" style="margin-top:26px;text-align:center;font-size:44px;font-weight:900;letter-spacing:-1px">{C.get("bottom","어떤 버튼 누를지 정했어? 👀")}</div>'
    ROWGAP=0.6
else:
    bw=118 if TYPE=="mbti" else 74
    lst="".join(f'<div class="card an row" style="display:flex;align-items:center;height:{62 if TYPE=="mbti" else 72}px;margin-bottom:{10 if TYPE=="mbti" else 14}px;padding:0 22px;font-size:36px"><span class="bdg" style="background:{COL[i%4]};width:{bw}px;{"font-size:32px;" if TYPE!="mbti" else ""}">{a}</span><span>{b}</span></div>' for i,(a,b) in enumerate(rows))
    lst+=f'<div class="card an row" style="display:flex;align-items:center;height:80px;padding:0 22px;font-size:38px;background:#111;color:#C6FF4D;box-shadow:6px 6px 0 #FF7AA8"><span class="bdg" style="background:#FF7AA8;color:#111;border-color:#fff;width:{bw}px;{"font-size:32px;" if TYPE!="mbti" else ""}">{m}</span><b>{t}</b></div>'
    ROWGAP=0.32 if TYPE=="mbti" else 0.36
foot=C.get("foot","재미로 보는 MBTI예요 · 과학적으로 검증된 유형 분류는 아니에요 · @yeonae.ondo" if TYPE=="mbti" else "재미로 보는 콘텐츠예요 · @yeonae.ondo")
TL=C.get("title") or [C["title1"],C["title2"]]
TS=[fit(x,120,940) for i,x in enumerate(TL)]
TTOP=150; PILL_TOP=TTOP+sum(int(z*1.1) for z in TS)+30; LIST_TOP=PILL_TOP+100
html=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="tag an" data-s="0.1" data-k="pop" style="top:80px;left:70px">♥ 연애온도</div>
<div id="star" style="position:absolute;top:44px;right:70px;font-size:116px">⭐</div>
<div style="position:absolute;top:205px;left:60px;right:66px;display:flex;flex-direction:column">
<div class="ttl an" data-s="0.25" data-k="big" style="line-height:1.0;padding-left:10px;white-space:nowrap">{"<br>".join(f'<span style="font-size:{z}px">{x}</span>' for x,z in zip(TL,TS))}</div>
<div style="margin:34px 0 30px 10px"><div class="an" data-s="0.85" data-k="pop" style="display:inline-block;font-size:34px;font-weight:900;background:#fff;border:4px solid #111;border-radius:30px;padding:6px 24px;letter-spacing:0">{C["pill"]}</div></div>
<div>{lst}</div>
</div>
<div class="an" data-s="7.0" data-k="fade" style="position:absolute;bottom:44px;left:0;right:0;text-align:center;font-size:24px;color:#222;font-weight:700;letter-spacing:0">{foot}</div>
<script>
const ROWGAP={ROWGAP};
const rows=[...document.querySelectorAll('.row')];
rows.forEach((r,i)=>{{r.dataset.s=(1.3+i*ROWGAP).toFixed(2);r.dataset.k=(i==rows.length-1)?'big':'slide'}});
function back(x){{const c=1.9;x=x-1;return 1+(c+1)*x*x*x+c*x*x}}
function setT(t){{
 document.querySelectorAll('.an').forEach(e=>{{
  const s=+e.dataset.s,k=e.dataset.k,d=k=='fade'?0.6:0.45;let p=Math.min(1,Math.max(0,(t-s)/d));const b=back(p);let tr='';
  if(k=='slide') tr=`translateX(${{(1-b)*-160}}px)`; if(k=='pop') tr=`scale(${{0.4+0.6*b}})`; if(k=='big') tr=`scale(${{0.3+0.7*b}})`;
  e.style.opacity=p<=0?0:Math.min(1,p*2.5); e.style.transform=tr; e.style.transformOrigin='left center';}});
 const last=rows[rows.length-1],ls=+last.dataset.s+0.6;
 if(t>ls && last.classList.contains('card')){{const q=Math.max(0,Math.sin((t-ls)*5));last.style.transform=`scale(${{1+0.025*q}})`;last.style.boxShadow=`${{6+4*q}}px ${{6+4*q}}px 0 #FF7AA8`}}
 document.getElementById('star').style.transform=`rotate(${{14+10*Math.sin(t*3)}}deg) scale(${{1+0.06*Math.sin(t*6)}})`;
}}
</script></body></html>'''

if TYPE=="ab":
    A,B=C["a"],C["b"]
    AS=[fit(C["title1"],116,950),fit(C["title2"],116,950)]
    PT=205+int(sum(AS)*1.0)+34; BT=PT+150; CT=BT+64
    def card(L,d,col,dark):
        return f'''<div class="card an" data-s="{1.2 if L=='A' else 1.5}" data-k="slide" style="background:{col};border-width:6px;border-radius:28px;box-shadow:10px 10px 0 #111;padding:34px 40px 30px;margin-bottom:40px">
 <div style="display:flex;align-items:center;gap:30px"><div style="font-family:Black Han Sans;font-size:150px;line-height:1;color:#fff;-webkit-text-stroke:10px #111;paint-order:stroke fill;text-shadow:6px 6px 0 #111">{L}</div>
 <div style="font-size:50px;font-weight:900;line-height:1.3;letter-spacing:-1.5px">{d["choice"]}</div></div>
 <div style="border-top:4px dashed #111;margin:28px 0 22px;opacity:.5"></div>
 <div class="pre" style="text-align:center;font-size:40px;font-weight:700;color:#444">결과는 3초 뒤에 공개 🤫</div>
 <div class="post" style="opacity:0;display:none"><div style="font-size:46px;font-weight:900">→ <span style="background:linear-gradient(transparent 55%,{dark} 55%)">{d["type"]}</span></div>
 <div style="font-size:36px;margin-top:12px"><b style="color:#FF3D7F">TIP</b> {d["tip"]}</div></div></div>'''
    html=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="tag an" data-s="0.1" data-k="pop" style="top:80px;left:70px">♥ 연애온도</div>
<div class="an" data-s="0.2" data-k="pop" style="position:absolute;top:80px;left:300px;background:#fff;border:4px solid #111;border-radius:30px;padding:6px 22px;font-size:30px;font-weight:900;letter-spacing:0">A / B 연애 테스트</div>
<div id="star" style="position:absolute;top:44px;right:70px;font-size:116px">⭐</div>
<div class="ttl an" data-s="0.35" data-k="big" style="position:absolute;top:205px;left:70px;right:60px;line-height:1.0;white-space:nowrap"><span style="font-size:{fit(C["title1"],116,950)}px">{C["title1"]}</span><br><span style="font-size:{fit(C["title2"],116,950)}px">{C["title2"]}</span></div>
<div class="an" data-s="0.9" data-k="pop" style="position:absolute;top:{PT}px;left:70px;right:70px;display:flex;align-items:center;justify-content:space-between">
 <div style="font-size:40px;font-weight:900;background:#fff;border:4px solid #111;border-radius:30px;padding:6px 26px;letter-spacing:0">{C.get("pill","너라면? 3초 안에 골라!")}</div>
 <div id="cd" style="font-family:Black Han Sans;font-size:120px;color:#FFE14D;-webkit-text-stroke:9px #111;paint-order:stroke fill;text-shadow:6px 6px 0 #111;line-height:1">3</div></div>
<div class="an" data-s="0.9" data-k="fade" style="position:absolute;top:{BT}px;left:70px;right:70px;height:20px;border:4px solid #111;border-radius:12px;background:#fff;overflow:hidden"><div id="bar" style="height:100%;background:#FF7AA8;width:100%"></div></div>
<div style="position:absolute;top:{CT}px;left:60px;right:66px">{card("A",A,"#FFD3EC","#FF9EC8")}{card("B",B,"#C9F0FF","#7DE3FF")}</div>
<div id="ask" class="an" data-s="6.6" data-k="pop" style="position:absolute;bottom:150px;left:70px;right:70px;text-align:center;font-size:50px;font-weight:900;background:#111;color:#C6FF4D;border-radius:24px;padding:22px 0;box-shadow:8px 8px 0 #FF7AA8;letter-spacing:-1px">{C.get("bottom","너는 어느 쪽이야? 댓글로 알려줘 💬")}</div>
<div class="an" data-s="7.0" data-k="fade" style="position:absolute;bottom:60px;left:0;right:0;text-align:center;font-size:24px;color:#222;font-weight:700;letter-spacing:0">{C.get("foot","재미로 보는 테스트예요 · @yeonae.ondo")}</div>
<script>
function back(x){{const c=1.9;x=x-1;return 1+(c+1)*x*x*x+c*x*x}}
function setT(t){{
 document.querySelectorAll('.an').forEach(e=>{{const s=+e.dataset.s,k=e.dataset.k,d=k=='fade'?0.6:0.45;let p=Math.min(1,Math.max(0,(t-s)/d));const b=back(p);let tr='';
  if(k=='slide') tr=`translateX(${{(1-b)*-200}}px)`; if(k=='pop') tr=`scale(${{0.4+0.6*b}})`; if(k=='big') tr=`scale(${{0.3+0.7*b}})`;
  e.style.opacity=p<=0?0:Math.min(1,p*2.5); e.style.transform=tr; e.style.transformOrigin='left center';}});
 const c0=2.4,c1=5.4,cd=document.getElementById('cd'),bar=document.getElementById('bar');
 const left=Math.max(0,Math.min(3,c1-t)); bar.style.width=(t<c0?100:100*left/3)+'%';
 const n=Math.ceil(left); cd.textContent=t>=c1?'!':(t<c0?3:n);
 const ph=(t-c0)%1; cd.style.transform=`scale(${{t>=c0&&t<c1?1+0.25*Math.max(0,1-ph*4):1}})`;
 const rv=t>=c1+0.1; document.querySelectorAll('.pre').forEach(e=>e.style.display=rv?'none':'block');
 document.querySelectorAll('.post').forEach((e,i)=>{{e.style.display=rv?'block':'none';const p=Math.min(1,Math.max(0,(t-c1-0.1-i*0.25)/0.4));e.style.opacity=p;e.style.transform=`translateY(${{(1-p)*20}}px)`}});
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
