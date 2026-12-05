"""백록사주 띠별 내일의 운세 카드 2장 — 확정 양식 (사용자 지정 2026-12-05, 디자인 바꾸지 말 것).
능파명리와 별개 작업: 내용은 beakrok/{T}_data.json 에 백록사주 작업이 직접 쓴다. 예시: beakrok/2026-12-05_data.json
사용: python3 beakrok_daily.py OUTDIR DATA.json
DATA.json: {"title": "2026년 12월 5일 계축일 토요일", "rows": [[지지, [[생년2자리, 풀이] x4]] x6 (子~巳)], "rows2": [... 午~亥]}
배경: beakrok/frame/frame.png (1080x1350, 사용자 제공 프레임. 하단 '백록사주' 로고 포함).
글자 영역: y 40 ~ 1235 (하단 로고 위). 결과 OUTDIR/1.png, 2.png. 'FIT' 줄이 나오면 그 문장을 줄인다."""
import json, os, sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = os.environ.get("FONTDIR", str(ROOT / "tools" / "fonts"))
FRAME = ROOT / "beakrok" / "frame" / "frame.png"
BADGES = ROOT / "beakrok" / "frame" / "badges"   # 子.png ~ 亥.png 가 있으면 그 이미지를 배지로 씀
STYLE = os.environ.get("BADGE", "fill")           # fill(색 채운 둥근 네모) | line(금색 테두리만)
OUT, DATA = sys.argv[1], sys.argv[2]
D = json.load(open(DATA, encoding="utf-8"))

INK = "#ece4d4"      # 프레임 선과 같은 상아색
GOLD = "#d8c7a3"
RULE = "rgba(236,228,212,.28)"
CELL = "rgba(236,228,212,.045)"
YC = {  # 생년 글씨: 배지 색과 같은 계열을 밝게(검은 바탕에서 잘 보이게)
 "子": "#94a6d0", "丑": "#e1b783", "寅": "#a2ca9a", "卯": "#9cc8a8", "辰": "#e6ca7e", "巳": "#e6977e",
 "午": "#ed8a77", "未": "#deb586", "申": "#bfb0a5", "酉": "#dfbd85", "戌": "#d7b18d", "亥": "#94b1d0"}
DATEC = "#e8c27a"  # 제목의 날짜 부분
BADGE = {
 "子": ("쥐띠", "#3b4a6b"), "丑": ("소띠", "#6b5a3e"), "寅": ("호랑이띠", "#3e5f4a"),
 "卯": ("토끼띠", "#4a6a5a"), "辰": ("용띠", "#6e6238"), "巳": ("뱀띠", "#7a4a3a"),
 "午": ("말띠", "#8a3e33"), "未": ("양띠", "#7a6648"), "申": ("원숭이띠", "#6a6a6a"),
 "酉": ("닭띠", "#857550"), "戌": ("개띠", "#5e5040"), "亥": ("돼지띠", "#34465e"),
}

CSS = f"""
@font-face{{font-family:GB;src:url(file://{F}/GowunBatang-Regular.ttf);font-weight:400}}
@font-face{{font-family:GB;src:url(file://{F}/GowunBatang-Bold.ttf);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#0b0b0b url(file://{FRAME}) 0 0/1080px 1350px no-repeat;
font-family:GB,'Noto Serif CJK KR';color:{INK};position:relative;overflow:hidden}}
.tt{{position:absolute;top:52px;left:0;right:0;text-align:center;font-weight:700;font-size:58px;letter-spacing:-1px;color:{INK}}}
.sub{{position:absolute;top:128px;left:0;right:0;text-align:center;color:{GOLD};font-size:22px;letter-spacing:10px;padding-left:10px}}
.tb{{position:absolute;top:172px;left:22px;right:22px;height:1062px;border-top:1.5px solid {RULE}}}
.row{{display:flex;height:177px;border-bottom:1.5px solid {RULE}}}
.bd{{width:150px;flex-shrink:0;display:flex;align-items:center;justify-content:center}}
.c{{width:128px;height:128px;border-radius:26px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{INK}}}
.c.fill{{border:none}}
.c.line{{border:2px solid {GOLD};background:transparent!important}}
.c.img{{background:none!important;border:none;padding:0}}
.c.img img{{width:128px;height:128px;object-fit:contain;display:block}}
.hz{{font-family:'Noto Serif CJK KR';font-weight:900;font-size:72px;line-height:1;margin-top:6px}}
.nm{{font-size:17px;margin-top:2px;color:{GOLD}}}
.yr{{width:140px;flex-shrink:0;display:flex;flex-direction:column;justify-content:space-around;align-items:center;
font-size:34px;font-weight:700;line-height:1.15;padding:4px 0;color:{GOLD};border-left:1.5px solid {RULE};border-right:1.5px solid {RULE}}}
.tx{{flex:1;min-width:0;overflow:hidden;background:{CELL};display:flex;flex-direction:column;justify-content:space-around;
padding:4px 0 4px 22px;line-height:1.15;font-size:36px;white-space:nowrap;letter-spacing:-0.8px}}
"""

def table(rows):
    out = ""
    for hz, yrs in rows:
        nm, bg = BADGE[hz]
        ys = "".join(f"<div>{y}년생</div>" for y, _ in yrs)
        tx = "".join(f"<div><span>{t}</span></div>" for _, t in yrs)
        img = BADGES / f"{hz}.png"
        if img.exists():
            badge = f'<div class="c img"><img src="file://{img}"></div>'
        else:
            badge = f'<div class="c {STYLE}" style="background:{bg}"><div class=hz>{hz}</div><div class=nm>{nm}</div></div>'
        out += f"""<div class=row><div class=bd>{badge}</div><div class=yr style="color:{YC[hz]}">{ys}</div><div class=tx>{tx}</div></div>"""
    return out

def title_html():
    import re
    m = re.match(r"(\d+년 \d+월 \d+일)(.*)", D["title"])
    return f'<span style="color:{DATEC}">{m.group(1)}</span>{m.group(2)}' if m else D["title"]

def page(rows, sub):
    return f"""<html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=tt>{title_html()}</div><div class=sub>{sub}</div><div class=tb>{table(rows)}</div></body></html>"""

FIT = """()=>{for(const sp of document.querySelectorAll('.tx span')){let ls=-0.3;const n=sp.textContent.length;for(let k=0;k<3;k++){sp.style.letterSpacing=ls+'px';const r=sp.getBoundingClientRect();ls=Math.max(-2,Math.min(2,ls+(1030-r.right)/n));}sp.style.letterSpacing=ls+'px';}}"""
CHK = """[...document.querySelectorAll('.tx span')].map(e=>[Math.round(e.getBoundingClientRect().right),e.textContent]).filter(x=>x[0]>1050)"""

os.makedirs(OUT, exist_ok=True)
pages = [page(D["rows"], "띠별 내일의 운세 · 1"), page(D["rows2"], "띠별 내일의 운세 · 2")]
with sync_playwright() as p:
    exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
    b = p.chromium.launch(executable_path=exe, args=["--no-sandbox", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for i, h in enumerate(pages, 1):
        fn = f"{OUT}/p{i}.html"; open(fn, "w").write(h)
        pg.goto("file://" + fn); pg.wait_for_timeout(700)
        for x in pg.evaluate(CHK): print("FIT", i, x)
        pg.screenshot(path=f"{OUT}/{i}.png")
    b.close()
print("done")
