"""백록사주 한 장짜리 카드(9:16) 생성기.
사용: python3 beakrok_onepage.py queue.json KEY OUTDIR
 - queue.json: [{key,t1,t2,tag,en,sections:[{badge,type(num|kv|tti),w?,navy?,rows}],foot,cap}, ...]
   num rows=["문장",...]  kv rows=[["이름","풀이"],...] (w=이름 칸 px, 기본 150)  tti rows=[["띠","75·87·99","풀이"],...]
 - OUTDIR 에 card.png, cover.jpg, reel.mp4(3초, 무음), caption.txt 생성. 넘침이 있으면 OVERFLOW 출력.
디자인(2026-12-05 변경): 배경은 검정 직물 이미지(tools/assets/beakrok_bg.jpg), 상단 자수 '백록사주' 헤더와 위아래 자수 선은 배경 이미지 그대로 두고, 그 사이에 패널 없이
흰 글씨를 배경 위에 바로 띄운다. 돋움 계열(Noto Sans CJK KR). en 필드는 쓰지 않는다. 맨 아래 문구는 FOOT 고정값(queue 의 foot 무시). 본문 '받습니다' 유도 문구 금지.
"""
import asyncio, json, pathlib, subprocess, sys
BG = (pathlib.Path(__file__).resolve().parent/'assets'/'beakrok_bg.jpg').as_uri()
from playwright.async_api import async_playwright
FOOT = '띠 궁합은 참고,<br>내 생년월일시로 풀어낸 정확한 풀이는 프로필 링크에서'  # 고정 문구(2026-12-05 사용자 지정), queue 의 foot 은 쓰지 않음
T = dict(name="백록사주", bg="#0d0d0d", panel="#1a1a1a", ink="#f4f1ea", body="#d9d5cc", gray="#9a958c", line="#3a3833")
def section(s):
    if s["type"] == "num":
        rows = "".join(f"<li><span class=n>{i}.</span>{x}</li>" for i, x in enumerate(s["rows"], 1))
    elif s["type"] == "kv":
        w = s.get("w", 150)
        rows = "".join(f"<li><b style='width:{w}px'>{a}</b>{b}</li>" for a, b in s["rows"])
    else:
        rows = "".join(f"<li><b style='width:150px'>{a}</b><em>{y}년생</em>{d}</li>" for a, y, d in s["rows"])
    return f"<h2>{s['badge']}</h2><ul>{rows}</ul>"
def page(tp):
    t = T; secs = "".join(section(s) for s in tp["sections"])
    return f"""<html><head><meta charset=utf-8><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif;width:1080px;height:1920px;background:{t['bg']} url('{BG}') center/1080px 1920px no-repeat;color:{t['ink']};position:relative;overflow:hidden;text-shadow:0 2px 6px rgba(0,0,0,.6)}}
.pn{{position:absolute;top:170px;bottom:150px;left:120px;right:120px}}
h1{{font-size:64px;font-weight:800;line-height:1.3;letter-spacing:-1px}}
.tg{{font-size:28px;color:{t['gray']};margin:16px 0 40px}}
h2{{font-size:30px;font-weight:800;color:{t['bg']};background:{t['ink']};display:inline-flex;align-items:center;justify-content:center;height:50px;padding:0 22px;border-radius:25px;margin:0 0 18px;text-shadow:none}}
ul{{list-style:none;margin-bottom:40px;border-top:1.5px solid {t['line']};padding-top:16px}}
li{{font-size:31px;line-height:1.72;color:{t['body']};display:flex}}
.n{{width:42px;flex:none;color:{t['ink']};font-weight:800}}
li b{{flex:none;color:{t['ink']};font-weight:800}}
li em{{flex:none;width:200px;font-style:normal;color:{t['gray']};font-size:27px;padding-top:3px}}
.ft{{position:absolute;left:0;right:0;bottom:0;text-align:center;font-size:29px;color:{t['ink']};font-weight:700;line-height:1.5;border-top:1.5px solid {t['line']};padding-top:26px}}
</style></head><body>
<div class=pn><h1>{tp['t1']}<br>{tp['t2']}</h1><div class=tg>{tp['tag']}</div>{secs}<div class=ft>{FOOT}</div></div></body></html>"""
async def main(qf, key, out):
    tp = next(x for x in json.load(open(qf)) if x["key"] == key)
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    (out/"card.html").write_text(page(tp))
    exe = None
    for c in ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]:
        if pathlib.Path(c).exists(): exe = c; break
    async with async_playwright() as p:
        br = await p.chromium.launch(**({"executable_path": exe} if exe else {}))
        pg = await br.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((out/"card.html").resolve().as_uri()); await pg.wait_for_timeout(500)
        over = await pg.evaluate("""()=>{const u=[...document.querySelectorAll('ul')].pop();const f=document.querySelector('.ft');
          let o=u.getBoundingClientRect().bottom-f.getBoundingClientRect().top;
          document.querySelectorAll('li').forEach(l=>{if(l.scrollWidth>l.clientWidth+2)o=Math.max(o,1)});return o}""")
        await pg.screenshot(path=str(out/"card.png")); await br.close()
    if over > -10: print("OVERFLOW", round(over))
    (out/"card.html").unlink()
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(out/"card.png"),"-q:v","2",str(out/"cover.jpg")],check=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-loop","1","-i",str(out/"card.png"),"-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
        "-t","3","-r","30","-vf","scale=1080:1920,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-shortest",str(out/"reel.mp4")],check=True)
    (out/"caption.txt").write_text(tp["cap"].strip()+"\n")
    print("OK", out)
if __name__ == "__main__":
    asyncio.run(main(*sys.argv[1:4]))
