#!/usr/bin/env python3
"""도요시절 매거진 자수형 '오늘의 운세' 카드뉴스 생성기 (1080x1350 PNG 9장).

사용: python3 tools/doyosijeol_magazine.py <data.json> <출력폴더>
출력: 01_표지.png, 02_일진.png, 03~08 띠별(2띠씩), 09_신년운세_안내.png
필요: pip install --break-system-packages playwright pillow ; python3 -m playwright install chromium
      한글 글꼴: apt-get install -y fonts-noto-cjk  (Noto Sans CJK KR / Noto Serif CJK KR)

data.json 형식 (예시: doyosijeol-magazine/2026-12-06/data.json)
{
 "date": "2026-12-06",
 "title_date": "12월 6일 일요일",          # 표지 강조색 제목 1줄
 "ganji_line": "병오년 · 기해월 · 갑인일",   # 표지 아래 줄
 "header": "12월 6일 (일) · 갑인일",        # 안쪽 장 머리줄 왼쪽
 "palette": {"pri": "#1d6470", "dark": "#123f47", "acc": "#e08a3c", "chip": "#e0eef0", "hl": "#f6d98a"},
 "info": {"title": "갑인일은 어떤 날일까요?", "sub": "...",
          "items": [["01", "갑인일의 물상", "본문", "하이라이트할 문장(본문에 그대로 있어야 함)"], ... 3개]},
 "rows": [ 12개, 쥐→돼지 순서
   {"name": "쥐띠", "head": "헤드라인", "body": "5문장 본문(150~175자)",
    "chip1": "행운 색 · 하늘색", "chip2": "행운 시간 · 오후",
    "hl": "본문 속 핵심 한 문장(그대로)", "years": [["48", "짧은 운세(10자 안팎)"], ... 6개]} ],
 "images": {"cover": "경로", "info": "경로", "p1"..."p6": "경로", "outro": "경로"},   # 생략 시 assets 기본 그림
 "positions": {"p1": "center 62%", ...}   # 선택. 그림 띠에서 보일 세로 위치
}
"""
import html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
A = os.path.join(ROOT, "doyosijeol-magazine", "assets")
PATCH = ["rat", "ox", "tiger", "rabbit", "dragon", "snake", "horse", "sheep", "monkey", "rooster", "dog", "pig"]
DEFAULT_IMG = {"cover": "img/cover_tiger.jpg", "info": "img/info_tiger.jpg", "p1": "img/p1_rat_ox.jpg",
               "p2": "img/p2_tiger_rabbit.jpg", "p3": "img/p3_dragon_snake.jpg", "p4": "img/p4_horse_sheep.jpg",
               "p5": "img/p5_monkey_rooster.jpg", "p6": "img/p6_dog_pig.jpg", "outro": "img/outro_village.jpg"}
DEFAULT_POS = {"p1": "center 62%", "p2": "center 45%", "p3": "center 62%", "p4": "center 45%",
               "p5": "center 12%", "p6": "center 45%", "info": "center 55%", "outro": "center 64%"}
SANS = "'Noto Sans CJK KR','Noto Sans KR',sans-serif"
SERIF = "'Noto Serif CJK KR','Noto Serif KR',serif"


def url(p, base=None):
    if os.path.isabs(p):
        return "file://" + p
    for root in ([base] if base else []) + [A, ROOT]:
        q = os.path.join(root, p)
        if os.path.exists(q):
            return "file://" + os.path.abspath(q)
    raise SystemExit(f"IMAGE_NOT_FOUND: {p}")


def page(inner, pri):
    return (f"<!doctype html><html lang='ko'><head><meta charset='utf-8'><style>body{{margin:0}}</style></head><body>"
            f"<div style=\"width:1080px;height:1350px;box-sizing:border-box;background:{pri};padding:18px 0;display:flex;"
            f"flex-direction:column;font-family:{SANS}\">{inner}</div></body></html>")


def mark(body, hl, color):
    b = html.escape(body)
    k = html.escape(hl)
    if k not in b:
        raise SystemExit(f"HIGHLIGHT_NOT_FOUND: {hl}")
    return b.replace(k, f'<span style="background:linear-gradient(transparent 52%,{color} 52%);font-weight:700;color:#141414">{k}</span>')


def header(d, right):
    return (f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid #cfc6b6;padding-bottom:18px">'
            f'<p style="margin:0;font-size:28px;font-weight:700;color:#141414">{html.escape(d["header"])}</p>'
            f'<p style="margin:0;font-size:28px;font-weight:500;color:#555">{right}</p></div>')


def cover(d, P, img):
    return page(
        f'<img src="{img["cover"]}" style="width:1080px;height:840px;object-fit:cover;object-position:center 50%;display:block">'
        f'<div style="flex-grow:1;background:#f6f2ea;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;padding:24px 60px;box-sizing:border-box">'
        f'<p style="margin:0;font-size:30px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:40px;padding:10px 34px;letter-spacing:2px">도요시절</p>'
        f'<h1 style="margin:0;font-size:92px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">'
        f'<span style="color:{P["acc"]}">{html.escape(d["title_date"])}</span><br>오늘의 운세</h1>'
        f'<p style="margin:0;font-size:34px;font-weight:700;color:{P["pri"]};letter-spacing:1px">{html.escape(d["ganji_line"])}</p></div>', P["pri"])


def info(d, P, img, pos):
    I = d["info"]
    items = []
    for num, t, body, hl in I["items"]:
        items.append(f'<div style="display:flex;flex-direction:column;gap:12px"><div style="display:flex;align-items:center;gap:20px">'
                     f'<p style="margin:0;font-family:{SERIF};font-size:52px;line-height:1;font-weight:900;color:{P["pri"]}">{num}</p>'
                     f'<h2 style="margin:0;font-size:40px;line-height:1.2;font-weight:900;color:#141414;letter-spacing:-1px">{html.escape(t)}</h2></div>'
                     f'<p style="margin:0;font-size:30px;line-height:1.6;color:#2b2b2b;word-break:keep-all">{mark(body, hl, P["hl"])}</p></div>')
    sep = '<div style="height:1.5px;background:#ddd5c6"></div>'
    return page(
        f'<div style="flex-grow:1;background:#f6f2ea;display:flex;flex-direction:column">'
        f'<img src="{img["info"]}" style="width:1080px;flex:1 1 0;min-height:160px;object-fit:cover;object-position:{pos["info"]};display:block">'
        f'<div style="flex-shrink:0;padding:30px 70px 40px;box-sizing:border-box;display:flex;flex-direction:column;gap:26px">'
        + header(d, "오늘의 일진") +
        f'<div style="display:flex;flex-direction:column;gap:8px"><h1 style="margin:0;font-size:56px;line-height:1.2;font-weight:900;color:#141414;letter-spacing:-2px">{html.escape(I["title"])}</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["acc"]}">{html.escape(I["sub"])}</p></div>'
        + sep.join(items) + '</div></div>', P["pri"])


def block(i, r, P):
    years = "".join(f'<p style="margin:0;font-size:21px;line-height:1.3;white-space:nowrap;color:#2b2b2b"><b style="color:{P["pri"]};font-weight:900">{y}년생</b> {html.escape(t)}</p>' for y, t in r["years"])
    return (f'<div style="display:flex;flex-direction:column;gap:14px">'
            f'<div style="display:flex;align-items:center;gap:26px">'
            f'<img src="{url("patch/" + PATCH[i] + ".png")}" style="width:112px;height:112px;object-fit:contain;display:block;flex-shrink:0">'
            f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap">'
            f'<h2 style="margin:0 6px 0 0;font-size:52px;line-height:1.15;font-weight:900;color:#141414;letter-spacing:-1.5px">{html.escape(r["name"])}</h2>'
            f'<span style="font-size:23px;font-weight:700;color:{P["pri"]};background:{P["chip"]};border-radius:30px;padding:5px 16px">{html.escape(r["chip1"])}</span>'
            f'<span style="font-size:23px;font-weight:700;color:#5f5f5f;background:#ebe6dc;border-radius:30px;padding:5px 16px">{html.escape(r["chip2"])}</span></div>'
            f'<p style="margin:0;font-size:33px;line-height:1.35;font-weight:700;color:{P["acc"]};letter-spacing:-0.5px">{html.escape(r["head"])}</p></div></div>'
            f'<p style="margin:0;font-size:31px;line-height:1.55;color:#2b2b2b;word-break:keep-all">{mark(r["body"], r["hl"], P["hl"])}</p>'
            f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px 12px;background:#ece6da;border-radius:14px;padding:12px 16px">{years}</div></div>')


def detail(d, P, img, pos, p):
    a, b = (p - 1) * 2, (p - 1) * 2 + 1
    rows = d["rows"]
    return page(
        f'<div style="flex-grow:1;background:#f6f2ea;display:flex;flex-direction:column">'
        f'<img src="{img["p%d" % p]}" style="width:1080px;flex:1 1 0;min-height:160px;object-fit:cover;object-position:{pos["p%d" % p]};display:block">'
        f'<div style="flex-shrink:0;padding:30px 70px 40px;box-sizing:border-box;display:flex;flex-direction:column;gap:24px">'
        + header(d, f"오늘의 띠별 운세 · {p:02d} / 06") +
        f'<div style="display:flex;flex-direction:column;gap:26px">{block(a, rows[a], P)}<div style="height:1.5px;background:#c9c2b4"></div>{block(b, rows[b], P)}</div>'
        f'</div></div>', P["pri"])


def outro(d, P, img, pos):
    card = 'width:420px;height:520px;border-radius:26px;border:2px solid #e2dacb;display:block;box-sizing:border-box'
    return page(
        f'<div style="flex-grow:1;background:#f6f2ea;display:flex;flex-direction:column">'
        f'<div style="flex-shrink:0;display:flex;flex-direction:column;align-items:center;gap:26px;padding:48px 70px 40px;box-sizing:border-box">'
        f'<p style="margin:0;font-size:30px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:40px;padding:10px 34px;letter-spacing:2px">도요시절</p>'
        f'<h1 style="margin:0;font-size:76px;line-height:1.2;font-weight:900;color:#141414;text-align:center;letter-spacing:-2.5px">2027 <span style="color:{P["acc"]}">신년운세</span>,<br>내 사주로 확인하세요</h1>'
        f'<p style="margin:0;font-size:33px;line-height:1.45;font-weight:500;color:#444;text-align:center">생년월일만 넣으면 만세력부터 개운 가이드까지</p>'
        f'<div style="display:flex;gap:28px;justify-content:center;margin-top:8px">'
        f'<img src="{url("preview_manse.jpg")}" style="{card};object-fit:cover;object-position:top">'
        f'<img src="{url("preview_guide.jpg")}" style="{card};object-fit:contain;background:#fff"></div>'
        f'<p style="margin:12px 0 0;font-size:38px;font-weight:900;color:#fff;background:{P["acc"]};border-radius:60px;padding:24px 64px;text-align:center">프로필 링크에서 신년운세 보기 →</p></div>'
        f'<img src="{img["outro"]}" style="width:1080px;flex:1 1 0;min-height:160px;object-fit:cover;object-position:{pos["outro"]};display:block"></div>', P["pri"])


def main():
    data_path, out = sys.argv[1], sys.argv[2]
    d = json.load(open(data_path, encoding="utf-8"))
    assert len(d["rows"]) == 12 and len(d["info"]["items"]) == 3
    for r in d["rows"]:
        assert len(r["years"]) == 6, r["name"]
    P = d["palette"]
    img = {k: url(v) for k, v in DEFAULT_IMG.items()}
    base = os.path.dirname(os.path.abspath(data_path))
    for k, v in (d.get("images") or {}).items():
        if v:
            img[k] = url(v, base)
    pos = dict(DEFAULT_POS, **(d.get("positions") or {}))
    pages = [("01_표지", cover(d, P, img)), ("02_일진", info(d, P, img, pos))]
    names = ["쥐띠_소띠", "호랑이띠_토끼띠", "용띠_뱀띠", "말띠_양띠", "원숭이띠_닭띠", "개띠_돼지띠"]
    for p in range(1, 7):
        pages.append((f"{p + 2:02d}_{names[p - 1]}", detail(d, P, img, pos, p)))
    pages.append(("09_신년운세_안내", outro(d, P, img, pos)))
    os.makedirs(out, exist_ok=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name, h in pages:
            f = os.path.join(out, name + ".html")
            open(f, "w", encoding="utf-8").write(h)
            pg.goto("file://" + os.path.abspath(f))
            pg.wait_for_timeout(400)
            over = pg.evaluate("() => [...document.querySelectorAll('p')].filter(p => p.scrollWidth > p.clientWidth + 1).map(p => p.textContent)")
            imgh = pg.evaluate("() => Math.min(...[...document.images].filter(i => i.style.flex).map(i => i.getBoundingClientRect().height), 9999)")
            if over:
                print("OVERFLOW", name, over)
            tall = pg.evaluate("() => document.body.scrollHeight")
            if tall > 1350 or imgh < 161:
                print("TOO_TALL", name, "글이 카드를 넘칩니다. 본문·생년 문구를 줄이세요.")
            pg.screenshot(path=os.path.join(out, name + ".png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            os.remove(f)
            print("OK", name)
        b.close()


if __name__ == "__main__":
    main()
