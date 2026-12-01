"""능파명리 띠별 내일의 운세 카드 2장 생성 (2026-12-01 확정 양식).
사용: python3 neungpa_daily.py LABEL OUTDIR DATA.json   (LABEL: 능파명리 | 백록사주)
DATA.json: {"title": "2026년 12월 2일 경술일 수요일",
            "palette": [LINE, CELL, ACC, BORDER, SH1, SH2],   # 매일 바꿈
            "rows":  [[지지, [[생년2자리, 풀이], x4]] x6 (子~巳)],
            "rows2": [... (午~亥)]}
풀이 한 줄은 20자 안팎(37px). 줄 끝을 억지로 맞추지 않음. 결과 OUTDIR/1.png, 2.png.
3번째 장은 저장소 neungpa/promo_last.jpg(백록사주는 beakrok/promo_last.jpg) 고정."""
import json, os, sys
from playwright.sync_api import sync_playwright

import pathlib
F = os.environ.get("FONTDIR", str(pathlib.Path(__file__).resolve().parent / "fonts"))
LABEL = sys.argv[1] if len(sys.argv) > 1 else "능파명리"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/work/out"
LINE, CELL, ACC, BORDER = "#9a86b8", "#f3eff8", "#6a4f94", "#e2d9ee"
SH1, SH2 = "#efeaf5", "#f2eef7"
TITLE = "2026년 12월 2일 경술일 수요일"
BADGE = {
 "子": ("쥐띠", "#ddd3ee", "#5a3c8c"), "丑": ("소띠", "#5b3f8a", "#ffffff"),
 "寅": ("호랑이띠", "#3f8a63", "#ffffff"), "卯": ("토끼띠", "#c9dcef", "#2a4a7a"),
 "辰": ("용띠", "#e8cc45", "#3f7a3a"), "巳": ("뱀띠", "#56679e", "#ffffff"),
 "午": ("말띠", "#e05a3a", "#ffffff"), "未": ("양띠", "#3d4a7a", "#ffffff"),
 "申": ("원숭이띠", "#8a6cb6", "#ffffff"), "酉": ("닭띠", "#e8c44a", "#c0302a"),
 "戌": ("개띠", "#3b4a8a", "#ffffff"), "亥": ("돼지띠", "#8a3a5a", "#ffffff"),
}
DATA = sys.argv[3] if len(sys.argv) > 3 else "/home/claude/work/data.json"
D = json.load(open(DATA, encoding="utf-8"))
TITLE = D.get("title", TITLE)
if "palette" in D:
    LINE, CELL, ACC, BORDER, SH1, SH2 = D["palette"]

CSS = f"""
@font-face{{font-family:GB;src:url(file://{F}/GowunBatang-Regular.ttf);font-weight:400}}
@font-face{{font-family:GB;src:url(file://{F}/GowunBatang-Bold.ttf);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#fff;font-family:GB,'Noto Serif CJK KR';color:#222;position:relative;overflow:hidden}}
.ln{{position:absolute;left:6px;right:6px;height:4px;background:{LINE}}}
.lab{{text-align:center;color:{ACC};font-weight:700;font-size:26px;letter-spacing:12px;padding-left:12px}}
.tt{{text-align:center;font-weight:700;font-size:62px;letter-spacing:-1px;-webkit-text-stroke:1px #222}}
"""

def table(rows):
    out = ""
    for hz, yrs in rows:
        nm, bg, fg = BADGE[hz]
        ys = "".join(f"<div>{y}년생</div>" for y, _ in yrs)
        tx = "".join(f"<div><span>{t}</span></div>" for _, t in yrs)
        out += f"""<div class=row><div class=bd><div class=c style="background:{bg};color:{fg}">
<div class=hz>{hz}</div><div class=nm>{nm}</div></div></div>
<div class=yr>{ys}</div><div class=tx>{tx}</div></div>"""
    return out

def page_table(rows):
    return f"""<html><head><meta charset=utf-8><style>{CSS}
.top{{position:absolute;top:58px;left:0;right:0}}
.tt{{margin-top:22px}}
.tb{{position:absolute;top:206px;left:6px;right:6px;bottom:26px;border-top:2px solid {BORDER}}}
.row{{display:flex;height:186px;border-bottom:2px solid {BORDER}}}
.bd{{width:154px;flex-shrink:0;display:flex;align-items:center;justify-content:center;border-right:2px solid {BORDER}}}
.c{{width:146px;height:146px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 0 5px {SH1}}}
.hz{{font-family:'Noto Serif CJK KR';font-weight:900;font-size:78px;line-height:1;margin-top:6px}}
.nm{{font-size:17px;margin-top:2px}}
.yr{{width:150px;flex-shrink:0;border-right:2px solid {BORDER};display:flex;flex-direction:column;justify-content:space-around;align-items:center;font-size:35px;line-height:1.15;padding:2px 0;-webkit-text-stroke:.4px #222}}
.tx{{flex:1;min-width:0;overflow:hidden;background:{CELL};display:flex;flex-direction:column;justify-content:space-around;padding:2px 0 2px 22px;line-height:1.15;font-size:37px;white-space:nowrap;letter-spacing:-0.8px;-webkit-text-stroke:.4px #222}}
</style></head><body><div class=ln style="top:24px"></div>
<div class=top><div class=lab>{LABEL}</div><div class=tt>{TITLE}</div></div>
<div class=tb>{table(rows)}</div><div class=ln style="bottom:20px"></div></body></html>"""

def page_end():
    e = D["end"]
    return f"""<html><head><meta charset=utf-8><style>{CSS}
.w{{position:absolute;top:250px;left:0;right:0;text-align:center}}
.h1{{font-weight:700;font-size:70px;margin-top:30px;-webkit-text-stroke:1px #222}}
.h2{{font-weight:700;font-size:70px;color:{ACC};-webkit-text-stroke:1px {ACC};margin-top:8px}}
.s{{font-size:29px;color:#444;margin-top:40px}}
.box{{margin:52px auto 0;width:860px;background:{CELL};border-top:2px solid {BORDER};border-bottom:2px solid {BORDER};padding:34px 0;font-size:40px;line-height:1.6}}
.box span{{color:{ACC}}}
.ic{{display:flex;justify-content:center;gap:70px;margin-top:52px}}
.i{{display:flex;flex-direction:column;align-items:center;font-size:27px}}
.o{{width:146px;height:146px;border-radius:50%;border:2px solid {BORDER};box-shadow:0 0 0 6px {SH2};display:flex;align-items:center;justify-content:center;margin-bottom:26px}}
</style></head><body><div class=ln style="top:24px"></div>
<div class=w><div class=lab>{LABEL}</div><div class=h1>{e['h1']}</div><div class=h2>{e['h2']}</div>
<div class=s>{e['sub']}</div>
<div class=box><span>팔로우, 좋아요</span> 누르시고<br>좋은 기운 받아가세요</div>
<div class=ic>
<div class=i><div class=o><svg width=48 height=44 viewBox="0 0 24 22"><path d="M12 21s-9-5.6-9-12A5 5 0 0 1 12 6a5 5 0 0 1 9 3c0 6.4-9 12-9 12z" fill="#c9504a"/></svg></div>좋아요</div>
<div class=i><div class=o><svg width=50 height=50 viewBox="0 0 24 24" fill="none" stroke="{ACC}" stroke-width="2.2" stroke-linejoin="round"><path d="M21 3 3 10.5l7.5 3L14 21z"/><path d="M21 3l-10.5 10.5"/></svg></div>공유하기</div>
<div class=i><div class=o><svg width=56 height=50 viewBox="0 0 26 22" fill="none" stroke="{ACC}" stroke-width="2.2" stroke-linecap="round"><circle cx="9" cy="7" r="4.5"/><path d="M1.5 21c0-4.5 3.4-7.5 7.5-7.5s7.5 3 7.5 7.5"/><path d="M20 4v7M16.5 7.5h7"/></svg></div>팔로우</div>
</div></div><div class=ln style="bottom:20px"></div></body></html>"""

FIT = """()=>{for(const sp of document.querySelectorAll('.tx span')){let ls=-0.3;const n=sp.textContent.length;for(let k=0;k<3;k++){sp.style.letterSpacing=ls+'px';const r=sp.getBoundingClientRect();ls=Math.max(-2,Math.min(3,ls+(1044-r.right)/n));}sp.style.letterSpacing=ls+'px';}}"""
CHK = """[...document.querySelectorAll('.tx span')].map(e=>[Math.round(e.getBoundingClientRect().right),e.style.letterSpacing,e.textContent]).filter(x=>x[0]>1062)"""

os.makedirs(OUT, exist_ok=True)
pages = [page_table(D["rows"]), page_table(D["rows2"])]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for i, h in enumerate(pages, 1):
        fn = f"{OUT}/p{i}.html"; open(fn, "w").write(h)
        pg.goto("file://" + fn); pg.wait_for_timeout(600)
        ov = pg.evaluate(CHK)
        for x in ov: print("FIT", i, x)
        pg.screenshot(path=f"{OUT}/{i}.png")
    b.close()
print("done")
