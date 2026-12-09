#!/usr/bin/env python3
"""도요명리 한장카드 릴스 생성기 (능파 한장카드 양식을 도요명리 라벨로 사용; 구글 드라이브 불필요).

사용: FONTDIR=<@fontsource/nanum-myeongjo/files> python3 neungpa_onepage.py queue.json KEY OUTDIR
출력: OUTDIR/cover.jpg (1080x1920), OUTDIR/reel.mp4 (8초, 무음), OUTDIR/caption.txt
넘침이 있으면 "OVERFLOW ..." 를 출력하고 종료코드 2.

queue.json 항목 형식:
{"key":"01_reunion","color":"장미","t1":"떠난 사람이","t2":"꼭 다시 찾아오는 사주",
 "sub":"도화(桃花) · 홍염 · 화개로 보는 재회운",
 "sections":[
   {"tag":"이런 사람에게 다시 온다","type":"num","items":["...", ...]},      # 번호 목록 3~6줄
   {"tag":"이 신살이 있으면","type":"kv","items":[["도화살","..."], ...]},   # 이름|풀이 3~6줄
   {"tag":"다시 찾아오는 띠","type":"tti","items":[["토끼","75·87·99","..."], ...]}  # 띠|생년|풀이 3~6줄
 ],
 "foot":"이런 사람은 떠난 쪽이 먼저 후회한다", "cap":"인스타 본문"}
색(color)은 neungpa_palettes.json 의 이름(장미·청자·쪽빛·금갈·등꽃·단풍).
양식: 흰 배경, 맨 위·아래 끝에 이중 색 라인, 나눔명조, 상단 '도요명리' 자간 라벨,
제목 2줄(1줄 검정, 2줄 강조색), 테두리 pill 부제, 섹션마다 색 pill 태그 + 연한 칸,
띠 행은 지지 한자 원형 배지(띠별 고정색). 내용 묶음을 세로 가운데에 두고 1.2배 확대.
"""
import json, os, sys, subprocess, html

HERE = os.path.dirname(os.path.abspath(__file__))
TTI = {"쥐": ("子", "#34467a"), "소": ("丑", "#8a5a3a"), "범": ("寅", "#3f7f4a"), "호랑이": ("寅", "#3f7f4a"),
       "토끼": ("卯", "#7fae5a"), "용": ("辰", "#6a4f94"), "뱀": ("巳", "#b0403a"), "말": ("午", "#d07a3a"),
       "양": ("未", "#b08a3e"), "원숭이": ("申", "#5a6f86"), "닭": ("酉", "#9a4a7a"), "개": ("戌", "#7a5a3a"),
       "돼지": ("亥", "#3f8a8a")}
e = html.escape


def build(item, fontdir):
    pal = json.load(open(os.path.join(HERE, "neungpa_palettes.json"), encoding="utf-8"))["palettes"][item.get("color", "장미")]
    line, cell, acc, div = pal[0], pal[1], pal[2], pal[3]
    secs = []
    for s in item["sections"]:
        t = s["type"]
        if t == "num":
            body = '<div class="list">' + "".join(f'<div><i>{n}.</i>{e(x)}</div>' for n, x in enumerate(s["items"], 1)) + "</div>"
        elif t == "kv":
            body = '<div class="tb">' + "".join(f'<div class="row"><span class="k">{e(k)}</span><span class="v">{e(v)}</span></div>' for k, v in s["items"]) + "</div>"
        else:
            rows = []
            for name, yrs, txt in s["items"]:
                base = name.replace("띠", "")
                ch, col = TTI[base]
                yrs = yrs if yrs.endswith("년생") else yrs + "년생"
                rows.append(f'<div class="zr"><span class="bd" style="background:{col}">{ch}</span><span class="zn">{e(base)}띠</span><span class="yr">{e(yrs)}</span><span class="zt">{e(txt)}</span></div>')
            body = '<div class="tb">' + "".join(rows) + "</div>"
        secs.append(f'<div class="sec"><span class="tag">{e(s["tag"])}</span>{body}</div>')
    ff = "".join(f'@font-face{{font-family:NM;font-weight:{w};src:url(file://{fontdir}/nanum-myeongjo-korean-{w}-normal.woff2)}}' for w in (400, 700, 800))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{ff}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#fff;font-family:NM,"Noto Serif CJK KR";color:#222;position:relative;overflow:hidden}}
.ln{{position:absolute;left:0;right:0;height:5px;background:{line}}}.ln2{{position:absolute;left:0;right:0;height:1.5px;background:{line}}}
.wrap{{position:absolute;left:40px;width:833px;top:50%;transform:translateY(-50%);zoom:1.2}}
.label{{color:{line};font-weight:800;font-size:27px;letter-spacing:10px}}
h1{{font-weight:800;font-size:60px;line-height:1.22;margin-top:10px;letter-spacing:-1px;white-space:nowrap}} h1 b{{color:{acc}}}
.sub{{display:inline-flex;align-items:center;justify-content:center;margin-top:14px;border:2px solid {line};border-radius:30px;padding:0 24px;height:46px;font-size:23px;color:{acc};font-weight:700;white-space:nowrap}}
.sec{{margin-top:17px}}
.tag{{display:inline-flex;align-items:center;justify-content:center;background:{line};color:#fff;border-radius:26px;height:44px;padding:0 24px;font-size:25px;font-weight:800}}
.list{{margin-top:10px;background:{cell};border-radius:14px;padding:10px 26px}}
.list div{{font-size:27px;line-height:41px;font-weight:700;white-space:nowrap;overflow:hidden}} .list div i{{font-style:normal;color:{acc};font-weight:800;margin-right:12px}}
.tb{{margin-top:10px;padding:2px 26px;background:{cell};border-radius:14px}}
.row{{display:flex;align-items:center;height:41px;border-bottom:1.5px solid {div};font-size:27px;white-space:nowrap;overflow:hidden}} .row:last-child,.zr:last-child{{border-bottom:none}}
.k{{width:150px;flex:none;font-weight:800;color:{acc}}} .v{{font-weight:700}}
.zr{{display:flex;align-items:center;height:46px;border-bottom:1.5px solid {div};white-space:nowrap;overflow:hidden}}
.bd{{width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-family:"Noto Serif CJK KR";font-weight:700;font-size:24px;flex:none}}
.zn{{width:104px;flex:none;margin-left:12px;font-weight:800;font-size:27px}} .yr{{width:200px;flex:none;color:{acc};font-weight:800;font-size:23px}} .zt{{font-weight:700;font-size:26px}}
.end{{margin-top:20px;text-align:center;font-size:30px;font-weight:800;color:{acc};white-space:nowrap}}
</style></head><body>
<div class="ln" style="top:18px"></div><div class="ln2" style="top:28px"></div><div class="ln2" style="bottom:28px"></div><div class="ln" style="bottom:18px"></div>
<div class="wrap"><div class="label">도요명리</div><h1>{e(item['t1'])}<br><b>{e(item['t2'])}</b></h1>
<div class="sub">{e(item['sub'])}</div>{''.join(secs)}<div class="end">{e(item['foot'])}</div></div></body></html>"""


def main():
    qf, key, out = sys.argv[1:4]
    fontdir = os.environ.get("FONTDIR") or os.path.expanduser("~/work/node_modules/@fontsource/nanum-myeongjo/files")
    item = next(x for x in json.load(open(qf, encoding="utf-8")) if x["key"] == key)
    os.makedirs(out, exist_ok=True)
    hp = os.path.join(out, "card.html")
    open(hp, "w", encoding="utf-8").write(build(item, fontdir))
    from playwright.sync_api import sync_playwright
    png = os.path.join(out, "card.png")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + os.path.abspath(hp)); pg.wait_for_timeout(900)
        bad = pg.evaluate("""(()=>{const r=[];const w=document.querySelector('.wrap').getBoundingClientRect();
          if(w.top<45||w.bottom>1875) r.push('HEIGHT '+Math.round(w.top)+'-'+Math.round(w.bottom));
          document.querySelectorAll('.list div,.row,.zr,h1,.end,.sub').forEach(el=>{if(el.scrollWidth>el.clientWidth+1) r.push('WIDTH '+el.textContent.trim().slice(0,30));});
          const wr=document.querySelector('.wrap');if(wr.scrollWidth>wr.clientWidth+1) r.push('WRAP WIDTH');
          return r})()""")
        pg.screenshot(path=png); b.close()
    if bad:
        print("OVERFLOW", bad); sys.exit(2)
    from PIL import Image
    Image.open(png).convert("RGB").save(os.path.join(out, "cover.jpg"), quality=93)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", png, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-t", "8", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                    os.path.join(out, "reel.mp4")], check=True)
    open(os.path.join(out, "caption.txt"), "w", encoding="utf-8").write(item["cap"].strip() + "\n")
    os.remove(png); os.remove(hp)
    print("OK", out)


if __name__ == "__main__":
    main()
