#!/usr/bin/env python3
"""도요명리 'TOP3 + 생년별' 피드 2장 생성기 (1080x1350). 상·하단 띠는 주제 오행 색(자수 배지 실색).
사용: python3 tools/doyo_top3_post.py <data.json> <출력폴더>   -> 01.jpg(TOP3) 02.jpg(생년별) 03.jpg(신년운세 광고, 고정 양식)
data.json: doyo-top3-post/sample/data.json 참고 (el: 목화토금수, items/years 각 3개, 1위부터)
생년: 쥐 60·72·84·96 / 소 61·73·85·97 / 호랑이 62·74·86·98 / 토끼 63·75·87·99 / 용 64·76·88·00 / 뱀 65·77·89·01 /
      말 66·78·90·02 / 양 67·79·91·03 / 원숭이 56·68·80·92 / 닭 57·69·81·93 / 개 58·70·82·94 / 돼지 59·71·83·95
OVERFLOW 가 출력되면 문구를 줄여 다시 실행. 글꼴: FONTDIR (doyo_table_gen.py 와 동일)."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import doyo_badges
from doyo_table_gen import FF, EL_COLOR, years, promo_page
from playwright.sync_api import sync_playwright
from PIL import Image
e = html.escape


def hl(t):
    """*중요단어* 만 형광펜 하이라이트."""
    return re.sub(r'\*(.+?)\*', r'<mark>\1</mark>', html.escape(t))
FOOT = "댓글에 생년월일시와 고민을 남겨주세요! 간단히 사주를 풀이해드립니다."
DDI = dict(zip("자축인묘진사오미신유술해", "쥐 소 호랑이 토끼 용 뱀 말 양 원숭이 닭 개 돼지".split()))


def css(el):
    c, d = EL_COLOR[el]
    return f"""{FF}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#ece5d9;font-family:NM,'Noto Serif CJK KR',serif;color:#2b2622;position:relative;overflow:hidden}}
.top,.foot{{position:absolute;left:0;width:1080px;background:{c};display:flex;flex-direction:column;align-items:center;justify-content:center}}
.top{{top:0;height:169px;border-bottom:3px solid {d};gap:6px}}
.foot{{top:1280px;height:70px;border-top:3px solid {d}}}
.top:after,.foot:after{{content:"";position:absolute;left:14px;right:14px;top:12px;bottom:12px;border:2px dashed rgba(243,234,216,.55);border-radius:6px}}
.foot:after{{top:9px;bottom:9px}}
.brand{{color:#f3ead8;font-size:27px;font-weight:700;letter-spacing:22px;padding-left:22px;line-height:30px}}
.title{{color:#fbf6ea;font-size:54px;font-weight:800;letter-spacing:-1px;line-height:62px;white-space:nowrap}}
.pg{{color:#fbf6ea;font-size:28px;font-weight:700;z-index:2;white-space:nowrap}}
.sub{{position:absolute;top:184px;width:100%;text-align:center;font-size:29px;font-weight:700;color:{d};letter-spacing:1px}}
.rows{{position:absolute;left:28px;right:28px;top:236px;height:{{RH}}px;display:flex;flex-direction:column;gap:10px}}
.row{{flex:1;background:#f6efe3;border-top:1px solid #d8cfbf;display:flex;align-items:center;gap:6px;padding:0 10px 0 4px}}
.row:nth-child(even){{background:#efe7d8}}
.lf{{width:170px;display:flex;flex-direction:column;align-items:center;gap:2px;flex:none}}
.rk{{font-size:38px;font-weight:800;color:{d}}}
.bd{{width:150px;height:150px}}.bd img{{width:100%;height:100%;object-fit:contain}}
.tx{{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center}}
.pill{{align-self:flex-start;background:{d};color:#f3ead8;font-size:25px;font-weight:700;padding:3px 18px;border-radius:20px;white-space:nowrap;margin-bottom:4px}}
.hd{{font-size:44px;font-weight:800;line-height:58px;white-space:nowrap}}
.ln{{font-size:33px;font-weight:700;line-height:46px;white-space:nowrap;width:max-content}}
.ln u{{text-decoration:none;color:{d};margin-right:10px}}
.ln mark{{color:inherit;background:linear-gradient(transparent 58%,{c}4d 58%)}}
.tg{{display:inline-block;color:#fff;font-size:23px;font-weight:700;padding:0 10px;border-radius:4px;margin-right:12px;line-height:34px}}
.cta{{position:absolute;left:28px;right:28px;top:1205px;height:56px;background:{d};color:#fbf6ea;border-radius:10px;text-align:center;line-height:56px;font-size:28px;font-weight:700}}
"""


def band(title, n, el, body, sub, rh, extra=""):
    return (f"<html><head><meta charset='utf-8'><style>{css(el).replace('{RH}', str(rh))}</style></head><body>"
            f"<div class='top'><div class='brand'>도요명리</div><div class='title'>{e(title)}</div></div>"
            f"<div class='sub'>{e(sub)}</div><div class='rows'>{body}</div>{extra}"
            f"<div class='foot'><div class='pg'>{e(FOOT)}</div></div></body></html>")


def build(d):
    el = d["el"]
    r1 = "".join(
        f"<div class='row'><div class='lf'><div class='rk'>{i+1}위</div>{doyo_badges.html(t['z'])}</div><div class='tx'>"
        f"<div class='pill'>{e(t['tag'])}</div><div class='hd'>{e(t['hd'])}</div>"
        + "".join(f"<div class='ln'><u>{e(k)}</u><span>{hl(v)}</span></div>" for k, v in t["lines"])
        + f"<div class='ln'><i class='tg' style='background:#8a3326'>주의</i><span>{hl(t['warn'])}</span></div></div></div>"
        for i, t in enumerate(d["items"]))
    r2 = "".join(
        f"<div class='row'><div class='lf'><div class='rk'>{i+1}위</div>{doyo_badges.html(t['z'])}</div><div class='tx'>"
        f"<div class='pill'>{e(t['tag'])}</div>"
        + "".join(f"<div class='ln'><u>{y:02d}년생</u><span>{hl(l)}</span></div>" for y, l in zip(years(t["z"]), t["lines"]))
        + f"<div class='ln'><i class='tg' style='background:#b0803a'>활용</i><span>{hl(t['use'])}</span></div></div></div>"
        for i, t in enumerate(d["years"]))
    cta = ""
    return (band(d["title"], 1, el, r1, d["sub"], 1030, cta),
            band(d["title"].replace(" TOP3", "") + " 생년별", 2, el, r2, d["sub"], 1030, cta))


def main():
    d = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    assert len(d["items"]) == 3 and len(d["years"]) == 3 and d["el"] in EL_COLOR
    bad = False
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for n, h in enumerate(build(d), 1):
            pg.set_content(h); pg.wait_for_timeout(400)
            for t in pg.evaluate("()=>[...document.querySelectorAll('.ln,.hd,.title,.pill,.pg')].filter(x=>x.getBoundingClientRect().right>1046).map(x=>x.textContent)"):
                print("OVERFLOW", n, t); bad = True
            png = os.path.join(out, f"0{n}.png"); pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(os.path.join(out, f"0{n}.jpg"), quality=95); os.remove(png)
        pg.set_content(promo_page(d["el"])); pg.wait_for_timeout(400)   # 03: 고정 신년운세 광고 카드(오행 색 띠)
        png = os.path.join(out, "03.png"); pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(os.path.join(out, "03.jpg"), quality=95); os.remove(png)
        b.close()
    print("DONE_WITH_OVERFLOW" if bad else "DONE", out)


if __name__ == "__main__":
    main()
