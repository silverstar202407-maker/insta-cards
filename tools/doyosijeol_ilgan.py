#!/usr/bin/env python3
"""도요시절 '일간별 오늘의 운세' 카드뉴스 생성기 (1080x1350 PNG 13장, 검정 배경).

사용: python3 tools/doyosijeol_ilgan.py <data.json> <출력폴더>
출력: 01_표지, 02_일간별_요약, 03~12 갑목~계수 일간, 13_신년운세_안내
기준 구성: 사용자가 보내 준 2026-12-07 을묘일 게시물(13장).

data.json
{
 "title_date": "12월 15일 화요일", "ganji_line": "병오년 · 경자월 · 계해일", "header": "12월 15일 (화) · 계해일",
 "palette": {"pri": "#7a1f3d", "acc": "#e9879c", "hl": "#7a1f3d"},
 "images": {"cover": "경로", "outro": "경로"},          # data.json 기준 상대경로 가능
 "info": {"title": "...", "sub": "...", "items": [[num, title, body, hl, [badge 천간...]], ... 4개]},
 "stems": [10개, 갑→계: {"name":"갑목","ch":"甲","chip1":"행운 색 · 초록","chip2":"행운 시간 · 오전","stars":4,
           "head":"...","body":"...","hl":"...","boxes":[["일, 직장","...",hl또는null], ...4개],
           "ilju":[["갑자일주","..."], ...6개],"tip":"..."}]
}
"""
import html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import doyosijeol_magazine as M  # noqa: E402

BADGE = os.path.join(ROOT, "doyosijeol-magazine", "premium", "badges")
SANS = M.SANS
SERIF = M.SERIF
BG, CARD, TXT, SUB = "#0b0b0c", "#18181b", "#ecebe8", "#9a9a9f"
# theme: data.json 에 "theme": "light" 를 주면 밝은(크림) 배경. 기본은 검정 배경.
DARK = {"bg": BG, "card": CARD, "txt": TXT, "h": "#fff", "line": "#2e2e32", "line2": "#3a3a3e", "muted": "#6d6d72",
        "chip2": "#c9c9cd", "chip2bg": "#2a2a2e", "box": "#d6d5d2", "boxline": "#2a2a2e", "star": "#f2f0ea", "star0": "#55555a",
        "mid": "#3a3a40", "frame": "#333"}
LIGHT = {"bg": "#f6f2ea", "card": "#ece6da", "txt": "#2b2b2b", "h": "#141414", "line": "#ddd5c6", "line2": "#ddd5c6", "muted": "#5f5f5f",
         "chip2": "#5f5f5f", "chip2bg": "#e2dacb", "box": "#2b2b2b", "boxline": "#e2dacb", "star": "#141414", "star0": "#c9c2b4",
         "mid": "#8a8578", "frame": "#ddd5c6"}
C = dict(DARK)
BOXC = {"일, 직장": "#7f9ad1", "재물": "#d9b65f", "관계, 애정": "#d97a8f", "건강, 주의": "#7fb08b"}
LABEL = {5: "활용하면 좋은 일간", 4: "활용하면 좋은 일간", 3: "무난한 일간", 2: "주의가 필요한 일간", 1: "주의가 필요한 일간"}


def esc(t):
    return html.escape(t)


def mark(body, hl, P):
    b, k = esc(body), esc(hl)
    if k not in b:
        raise SystemExit(f"HIGHLIGHT_NOT_FOUND: {hl}")
    return b.replace(k, f'<span style="background:linear-gradient(transparent 58%,{P["hl"]} 58%);font-weight:900;color:{C["h"]}">{k}</span>')


def badge(ch, w):
    return (f'<img src="file://{os.path.join(BADGE, "%d.png" % ord(ch))}" '
            f'style="width:{w}px;height:{w}px;object-fit:contain;display:block;flex-shrink:0">')


def stars(n, size, on=None, off=None):
    on, off = on or C["star"], off or C["star0"]
    return (f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span>'
            f'<span style="color:{off}">{"★" * (5 - n)}</span></span>')


def page(inner, P):
    return (f"<!doctype html><html lang='ko'><head><meta charset='utf-8'><style>body{{margin:0}}</style></head><body>"
            f"<div style=\"width:1080px;height:1350px;box-sizing:border-box;background:{P['pri']};padding:18px 0;display:flex;"
            f"flex-direction:column;font-family:{SANS}\"><div style=\"flex-grow:1;background:{C['bg']};display:flex;flex-direction:column\">{inner}</div></div></body></html>")


def header(d, right):
    return (f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid {C["line2"]};padding-bottom:16px">'
            f'<p style="margin:0;font-size:28px;font-weight:700;color:{C["txt"]}">{esc(d["header"])}</p>'
            f'<p style="margin:0;font-size:28px;font-weight:500;color:{C["muted"]}">{right}</p></div>')


def cover(d, P, img):
    return page(
        f'<img src="{img["cover"]}" style="width:1080px;height:840px;object-fit:cover;object-position:{d.get("cover_pos", "center 50%")};display:block">'
        f'<div style="flex-grow:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:20px 60px">'
        f'<p style="margin:0;font-size:30px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:40px;padding:10px 34px;letter-spacing:2px">도요시절</p>'
        f'<h1 style="margin:0;font-size:88px;line-height:1.18;font-weight:900;color:{C["h"]};text-align:center;letter-spacing:-3px">'
        f'<span style="color:{P["acc"]}">{esc(d["title_date"])}</span><br>일간별 오늘의 운세</h1>'
        f'<p style="margin:0;font-size:34px;font-weight:700;color:{P["acc"]};letter-spacing:1px">{esc(d["ganji_line"])}</p></div>', P)


def info(d, P):
    I = d["info"]
    items = []
    for num, t, body, hl, bds in I["items"]:
        b = "".join(badge(c, 62) for c in bds)
        items.append(f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:18px">'
                     f'<p style="margin:0;font-family:{SERIF};font-size:50px;line-height:1;font-weight:900;color:{P["acc"]}">{num}</p>'
                     f'<h2 style="margin:0;font-size:38px;line-height:1.2;font-weight:900;color:{C["h"]};letter-spacing:-1px">{esc(t)}</h2>'
                     f'<div style="display:flex;gap:6px;margin-left:6px">{b}</div></div>'
                     f'<p style="margin:0;font-size:26px;line-height:1.6;color:{C["txt"]};word-break:keep-all">{mark(body, hl, P)}</p></div>')
    sep = f'<div style="height:1.5px;background:{C["line"]}"></div>'
    grid = "".join(
        f'<div style="display:flex;align-items:center;gap:10px">{badge(s["ch"], 52)}<div style="display:flex;flex-direction:column;gap:2px">'
        f'<b style="font-size:24px;color:{C["h"]}">{esc(s["name"])}</b>{stars(s["stars"], 19)}</div></div>' for s in d["stems"])
    return page(
        f'<div style="flex-grow:1;padding:44px 62px 36px;box-sizing:border-box;display:flex;flex-direction:column;gap:20px">'
        + header(d, "오늘의 일진") +
        f'<div style="display:flex;flex-direction:column;gap:6px"><h1 style="margin:0;font-size:52px;line-height:1.2;font-weight:900;color:{C["h"]};letter-spacing:-2px">{esc(I["title"])}</h1>'
        f'<p style="margin:0;font-size:29px;font-weight:700;color:{P["acc"]}">{esc(I["sub"])}</p></div>'
        f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:14px">{sep.join(items)}</div>'
        f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:16px 10px;background:{C["card"]};border-radius:16px;padding:18px 20px">{grid}</div></div>', P)


def stem(d, P, i, s):
    n = s["stars"]
    good = n >= 4
    lab_bg = P["pri"] if good else (C["mid"] if n == 3 else "#4a5578")
    top = (f'<div style="display:flex;align-items:center;gap:26px">{badge(s["ch"], 104)}'
           f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:14px">'
           f'<h1 style="margin:0 6px 0 0;font-size:58px;line-height:1.1;font-weight:900;color:{C["h"]};letter-spacing:-2px">{esc(s["name"])} 일간</h1>'
           f'<span style="font-size:23px;font-weight:700;color:{P.get("chiptxt", P["acc"])};background:{P.get("chipbg", "#3a1a24")};border-radius:30px;padding:5px 16px">{esc(s["chip1"])}</span>'
           f'<span style="font-size:23px;font-weight:700;color:{C["chip2"]};background:{C["chip2bg"]};border-radius:30px;padding:5px 16px">{esc(s["chip2"])}</span></div>'
           f'<span style="align-self:flex-start;display:flex;align-items:center;gap:12px;background:{lab_bg};border-radius:30px;padding:4px 18px">{stars(n, 24, "#f2f0ea", "#55555a" if C["bg"] == BG else "rgba(255,255,255,.35)")}'
           f'<b style="font-size:23px;color:#fff">{LABEL[n]}</b></span></div></div>')
    head = f'<p style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:{P["acc"]};letter-spacing:-1px">{esc(s["head"])}</p>'
    body = f'<p style="margin:0;font-size:25px;line-height:1.55;color:{C["txt"]};word-break:keep-all">{mark(s["body"], s["hl"], P)}</p>'
    boxes = "".join(
        f'<div style="background:{C["card"]};border:1.5px solid {C["boxline"]};border-left:7px solid {BOXC[lab]};border-radius:14px;padding:7px 20px 8px;display:flex;flex-direction:column;justify-content:center;gap:4px;flex:1">'
        f'<b style="font-size:22px;color:{BOXC[lab]}">{lab}</b>'
        f'<p style="margin:0;font-size:21px;line-height:1.45;color:{C["box"]};word-break:keep-all">{esc(t)}</p></div>' for lab, t in s["boxes"])
    ilju = "".join(f'<p style="margin:0;font-size:21px;white-space:nowrap;color:{C["box"]}"><b style="color:{P["acc"]}">{esc(a)}</b> {esc(b)}</p>' for a, b in s["ilju"])
    il = (f'<div style="background:{C["card"]};border-radius:14px;padding:14px 22px;display:flex;flex-direction:column;gap:8px">'
          f'<b style="font-size:23px;color:{P["acc"]}">일주별 한 줄</b>'
          f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px 20px">{ilju}</div></div>')
    tip = (f'<div style="background:{P["pri"]};border-radius:16px;padding:14px 24px;display:flex;align-items:center;gap:18px">'
           f'<span style="font-size:23px;font-weight:900;color:{P["pri"]};background:{P.get("tipbg", "#f6dbe2")};border-radius:30px;padding:3px 14px;flex-shrink:0">TIP</span>'
           f'<p style="margin:0;font-size:31px;font-weight:900;color:#fff">{esc(s["tip"])}</p></div>')
    return page(
        f'<div style="flex-grow:1;padding:32px 56px 30px;box-sizing:border-box;display:flex;flex-direction:column;gap:14px">'
        + header(d, f"오늘의 일간별 운세 · {i:02d} / 10") + top + head + body +
        f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:10px">{boxes}</div>' + il + tip + '</div>', P)


def outro(P, img, pos):
    card = 'width:420px;height:500px;border-radius:26px;border:2px solid ' + C['frame'] + ';display:block;box-sizing:border-box'
    return page(
        f'<div style="flex-shrink:0;display:flex;flex-direction:column;align-items:center;gap:24px;padding:46px 70px 36px;box-sizing:border-box">'
        f'<p style="margin:0;font-size:30px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:40px;padding:10px 34px;letter-spacing:2px">도요시절</p>'
        f'<h1 style="margin:0;font-size:76px;line-height:1.2;font-weight:900;color:{C["h"]};text-align:center;letter-spacing:-2.5px">2027 <span style="color:{P["acc"]}">신년운세</span>,<br>내 사주로 확인하세요</h1>'
        f'<p style="margin:0;font-size:33px;line-height:1.45;font-weight:500;color:#777;text-align:center">생년월일만 넣으면 만세력부터 개운 가이드까지</p>'
        f'<div style="display:flex;gap:28px;justify-content:center;margin-top:6px">'
        f'<img src="{M.url("preview_manse.jpg")}" style="{card};object-fit:cover;object-position:top">'
        f'<img src="{M.url("preview_guide.jpg")}" style="{card};object-fit:contain;background:#fff"></div>'
        f'<p style="margin:10px 0 0;font-size:38px;font-weight:900;color:#fff;background:{P["acc"]};border-radius:60px;padding:22px 64px;text-align:center">프로필 링크에서 신년운세 보기 →</p></div>'
        f'<img src="{img["outro"]}" style="width:1080px;flex:1 1 0;min-height:160px;object-fit:cover;object-position:{pos};display:block">', P)


def main():
    data_path, out = sys.argv[1], sys.argv[2]
    d = json.load(open(data_path, encoding="utf-8"))
    assert len(d["stems"]) == 10 and len(d["info"]["items"]) == 4
    P = d["palette"]
    C.update(d.get("colors") or {})  # 선택: 글자색 등 덮어쓰기 (예: {"txt": "#ffffff"})
    if d.get("theme") == "light":
        C.clear(); C.update(LIGHT)
        BOXC.update({"일, 직장": "#4f6fb0", "재물": "#b08a2a", "관계, 애정": "#c0566e", "건강, 주의": "#4f8a5e"})
    base = os.path.dirname(os.path.abspath(data_path))
    img = {"cover": M.url(M.DEFAULT_IMG["cover"]), "outro": M.url(M.DEFAULT_IMG["outro"])}
    for k, v in (d.get("images") or {}).items():
        img[k] = M.url(v, base)
    pages = [("01_표지", cover(d, P, img)), ("02_일간별_요약", info(d, P))]
    for i, s in enumerate(d["stems"], 1):
        assert len(s["boxes"]) == 4 and len(s["ilju"]) == 6, s["name"]
        pages.append((f"{i + 2:02d}_{s['name']}_일간", stem(d, P, i, s)))
    pages.append(("13_신년운세_안내", outro(P, img, d.get("outro_pos", "center 62%"))))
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
            over = pg.evaluate("() => [...document.querySelectorAll('p,h1,h2')].filter(p => p.scrollWidth > p.clientWidth + 1).map(p => p.textContent)")
            if over:
                print("OVERFLOW", name, over)
            if pg.evaluate("() => document.body.scrollHeight") > 1350:
                print("TOO_TALL", name)
            pg.screenshot(path=os.path.join(out, name + ".png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            os.remove(f)
            print("OK", name)
        b.close()


if __name__ == "__main__":
    main()
