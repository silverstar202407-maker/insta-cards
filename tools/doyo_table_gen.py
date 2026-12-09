#!/usr/bin/env python3
"""도요명리 '오늘의 운세' 생년별 표 카드 생성기 (1080x1350, 표 2장 + 신년운세 고정 프로모 1장).

사용: python3 tools/doyo_table_gen.py <data.json> <출력폴더>
출력: 01.jpg (쥐~뱀), 02.jpg (말~돼지), 03.jpg (doyo-table/promo_newyear.jpg 복사)
필요: pip install --break-system-packages playwright pillow ; python3 -m playwright install chromium
      글꼴: npm i @fontsource/nanum-myeongjo 후 FONTDIR=.../node_modules/@fontsource/nanum-myeongjo/files
      (기본값 ./node_modules/@fontsource/nanum-myeongjo/files)

data.json 형식 (예시: doyo-table/sample.json)
{"title": "2026년 12월 6일 갑인일 일요일",
 "rows": [ 12개, 쥐→돼지 순서
   {"z": "자", "lines": ["문구1", "문구2", "문구3", "문구4"]}, ... ]}
lines 4개는 그 띠의 생년 4개(오래된 순)에 맞춘 문구. "~다. ~하라." 두 문장, 공백 포함 18~25자.
생년: 쥐 60·72·84·96 / 소 61·73·85·97 / 호랑이 62·74·86·98 / 토끼 63·75·87·99 / 용 64·76·88·00 / 뱀 65·77·89·01 /
      말 66·78·90·02 / 양 67·79·91·03 / 원숭이 56·68·80·92 / 닭 57·69·81·93 / 개 58·70·82·94 / 돼지 59·71·83·95
글자가 칸을 넘으면 OVERFLOW 를 출력한다 — 문구를 줄여 다시 실행."""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import doyo_badges
from playwright.sync_api import sync_playwright
from PIL import Image

FD = os.path.abspath(os.environ.get("FONTDIR", "./node_modules/@fontsource/nanum-myeongjo/files"))
FF = "".join(f"@font-face{{font-family:NM;src:url('file://{FD}/nanum-myeongjo-{s}-{w}-normal.woff2');font-weight:{w};}}"
             for s in ("korean", "latin") for w in (400, 700, 800))
ZHI = "자축인묘진사오미신유술해"
PROMO = os.path.join(ROOT, "doyo-table", "promo_newyear.jpg")
e = html.escape

# 오행 색 = 띠 자수 패치(tools/doyo_badges)에서 뽑은 실색: 木 인·묘 / 火 오 / 土 미·축 / 金 신 / 水 자·해
GAN = "갑을병정무기경신임계"
GAN_EL = dict(zip(GAN, "목목화화토토금금수수"))
EL_COLOR = {"목": ("#4a6030", "#3a4c26"), "화": ("#b03a1a", "#8c2c12"),
            "토": ("#a87818", "#86600f"), "금": ("#6c6c6c", "#545454"), "수": ("#26405f", "#1b304a")}


def day_element(data):
    """일진 천간의 오행. data['el'] 이 있으면 우선, 없으면 title 의 '○○일' 첫 글자(천간)에서."""
    if data.get("el") in EL_COLOR:
        return data["el"]
    m = re.search(r"([갑을병정무기경신임계])[가-힣]일", data["title"])
    assert m, "title 에서 일진 천간을 찾지 못함 (data.json 에 \"el\" 지정 가능)"
    return GAN_EL[m.group(1)]


def years(z):
    i = ZHI.index(z)
    base = 1960 + i if i < 8 else 1948 + i
    return [(base + 12 * k) % 100 for k in range(4)]


def css(el):
    c, d = EL_COLOR[el]
    return f"""{FF}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#ece5d9;font-family:NM,'Noto Serif CJK KR',serif;color:#2b2622;position:relative;overflow:hidden}}
.top{{position:absolute;left:0;top:0;width:1080px;height:169px;background:{c};border-bottom:3px solid {d};text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}}
.top:after{{content:"";position:absolute;left:14px;right:14px;top:12px;bottom:12px;border:2px dashed rgba(243,234,216,.55);border-radius:6px}}
.foot{{position:absolute;left:0;top:1280px;width:1080px;height:70px;background:{c};border-top:3px solid {d}}}
.foot:after{{content:"";position:absolute;left:14px;right:14px;top:9px;bottom:9px;border:2px dashed rgba(243,234,216,.55);border-radius:6px}}
.brand{{width:100%;line-height:30px;color:#f3ead8;font-size:27px;font-weight:700;letter-spacing:22px;padding-left:22px}}
.title{{width:100%;line-height:62px;font-size:56px;font-weight:800;letter-spacing:-1px;color:#fbf6ea}}
.tbl{{position:absolute;left:0;top:172px;width:1080px;height:1105px;display:flex;flex-direction:column}}
.row{{position:relative;flex:1;display:flex;border-bottom:1px solid #d8cfbf}}
.row:last-child{{border-bottom:none}}
.row:nth-child(odd){{background:#f6efe3}}
.row:nth-child(even){{background:#ebe3d2}}
.bd{{width:180px;display:flex;align-items:center;justify-content:center;border-right:1px solid #d8cfbf}}
.bd img{{width:142px;height:142px;object-fit:contain}}
.yr{{width:140px;border-right:1px solid #d8cfbf;display:flex;flex-direction:column;justify-content:center;align-items:center}}
.tx{{flex:1;display:flex;flex-direction:column;justify-content:center;padding-left:24px}}
.yr div,.tx div{{height:44px;line-height:44px;white-space:nowrap;width:max-content}}
.yr div{{font-size:35px;font-weight:400;color:#3c342d}}
.tx div{{font-size:34px;font-weight:700;color:#2b2622;letter-spacing:-0.5px}}
.pg{{position:absolute;top:1280px;height:70px;line-height:70px;width:100%;text-align:center;font-size:26px;color:#f3ead8;z-index:2}}
"""


def page(title, rows, n, el):
    body = []
    for r in rows:
        z, lines = r["z"], r["lines"]
        yr = "".join(f"<div>{y:02d}년생</div>" for y in years(z))
        tx = "".join(f"<div>{e(t)}</div>" for t in lines)
        body.append(f"<div class='row'>{doyo_badges.html(z)}<div class='yr'>{yr}</div><div class='tx'>{tx}</div></div>")
    return (f"<html><head><meta charset='utf-8'><style>{css(el)}</style></head><body>"
            f"<div class='top'><div class='brand'>도요명리</div><div class='title'>{e(title)}</div></div>"
            f"<div class='tbl'>{''.join(body)}</div><div class='foot'></div><div class='pg'>{n} / 3</div></body></html>")


def promo_page(el):
    """03 프로모: 고정 이미지 위에 상·하단 오행 색 띠(스티치 박스)를 덧입힌다."""
    import base64
    uri = "data:image/jpeg;base64," + base64.b64encode(open(PROMO, "rb").read()).decode()
    c, d = EL_COLOR[el]
    css = (f"{FF}*{{margin:0;padding:0;box-sizing:border-box}}"
           f"body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:NM,'Noto Serif CJK KR',serif;background:#ece4d7}}"
           f".img{{position:absolute;left:0;top:150px;width:1080px;height:1130px;background:url({uri}) 0 -150px/1080px 1350px;transform-origin:540px 550px;transform:translateY(25.5px) scale(.94)}}"
           f".top,.foot{{position:absolute;left:0;width:1080px;background:{c};display:flex;align-items:center;justify-content:center}}"
           f".top{{top:0;height:169px;border-bottom:3px solid {d}}}.foot{{top:1280px;height:70px;border-top:3px solid {d}}}"
           f".top:after,.foot:after{{content:'';position:absolute;left:14px;right:14px;top:12px;bottom:12px;border:2px dashed rgba(243,234,216,.55);border-radius:6px}}"
           f".foot:after{{top:9px;bottom:9px}}"
           f".brand{{color:#fbf6ea;font-size:38px;font-weight:800;letter-spacing:10px;padding-left:10px}}"
           f".pg{{color:#f3ead8;font-size:26px}}")
    return (f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>"
            f"<div class='img'></div><div class='top'><div class='brand'>도요명리 신년운세</div></div><div class='foot'><div class='pg'>3 / 3</div></div></body></html>")


def main():
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    rows = data["rows"]
    el = day_element(data)
    assert len(rows) == 12 and all(len(r["lines"]) == 4 for r in rows), "rows 12개, 각 lines 4개"
    for r, z in zip(rows, ZHI):
        assert r["z"] == z, f"순서 오류: {r['z']} != {z}"
    bad = False
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for n, part in ((1, rows[:6]), (2, rows[6:])):
            pg.set_content(page(data["title"], part, n, el))
            pg.wait_for_timeout(400)
            over = pg.evaluate("""()=>[...document.querySelectorAll('.tx div')].filter(d=>d.getBoundingClientRect().right>1050).map(d=>d.textContent)""")
            for t in over:
                print("OVERFLOW", n, t)
                bad = True
            png = os.path.join(out, f"0{n}.png")
            pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(os.path.join(out, f"0{n}.jpg"), quality=95)
            os.remove(png)
        pg.set_content(promo_page(el))
        pg.wait_for_timeout(400)
        png = os.path.join(out, "03.png")
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(os.path.join(out, "03.jpg"), quality=95)
        os.remove(png)
        b.close()
    print("DONE" if not bad else "DONE_WITH_OVERFLOW", out)


if __name__ == "__main__":
    main()
