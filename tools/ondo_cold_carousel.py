#!/usr/bin/env python3
"""연애온도 텍스트 캐러셀 생성기 (검은 한지 배경, 흰 명조, 코랄 구분선) — 사용자 승인 양식(2026-12-13)
사용법: python3 tools/ondo_cold_carousel.py <data.json> <출력폴더>
  → 01.jpg(표지) 02~NN.jpg(항목) 마지막.jpg(팔로우 장), 각 1080x1350 JPEG
data.json:
{"cover": {"title": ["자존감 높은 사람이","절대 하지 않는","7가지 행동"], "big": 2, "sub": ["부제 1줄","부제 2줄"]},
 "pages": [{"title": ["1. 남의 속도와","비교하지 않는다"], "body": ["3~5줄","한 줄 20자 안팎"]}, ...],
 "last": {"title": ["마음을 읽는 문장을","매일 전한다"], "body": ["...", "", "..."]}}   (body 의 "" 는 문단 띄움)
big = 표지 제목에서 크게 키울 줄 번호(0부터). 본문 줄이 너무 길면 OVERFLOW 를 출력한다(문구를 줄여 다시).
"""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "yeonae-ondo", "cold", "assets")
F = os.path.join(A, "NotoSerifKR.ttf")
W, H = 1080, 1350
WHITE = (245, 243, 238); SOFT = (214, 211, 204); DIM = (150, 147, 140); ACC = (232, 96, 76)
def font(size, w):
    f = ImageFont.truetype(F, size); f.set_variation_by_axes([w]); return f
def spaced(d, cx, y, text, f, fill, sp):
    ws = [d.textlength(c, font=f) for c in text]; x = cx - (sum(ws) + sp * (len(text) - 1)) / 2
    for c, w in zip(text, ws):
        d.text((x, y), c, font=f, fill=fill); x += w + sp
def card(title, body, out, big=None):
    im = Image.open(os.path.join(A, "bg_carousel.jpg")).convert("RGB"); d = ImageDraw.Draw(im)
    fonts, sizes = [], []
    for i, l in enumerate(title):
        s = 132 if (big is not None and i == big) else 92
        while d.textlength(l, font=font(s, 900)) > W - 150: s -= 2
        if s < 60: print("OVERFLOW title:", l)
        fonts.append(font(s, 900)); sizes.append(s)
    bf = font(44, 500); blh = 74
    for l in body:
        if d.textlength(l, font=bf) > W - 120: print("OVERFLOW body:", l)
    th = sum(int(s * 1.3) for s in sizes); bh = sum(blh if l else 36 for l in body)
    total = th + 140 + bh
    if total > H - 420: print("OVERFLOW height:", title[0])
    y = (H - total) // 2 - 30
    for l, f, s in zip(title, fonts, sizes):
        d.text((W / 2, y), l, font=f, fill=WHITE, anchor="ma"); y += int(s * 1.3)
    y += 50; d.line((W / 2 - 75, y, W / 2 + 75, y), fill=ACC, width=3); y += 60
    for l in body:
        if not l: y += 36; continue
        d.text((W / 2, y), l, font=bf, fill=SOFT, anchor="ma"); y += blh
    spaced(d, W / 2, H - 150, "연애온도", font(28, 700), DIM, 14)
    im.save(out, quality=93)
def main():
    data = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    n = 1
    c = data["cover"]; card(c["title"], c["sub"], os.path.join(out, f"{n:02d}.jpg"), big=c.get("big"))
    for p in data["pages"]:
        n += 1; card(p["title"], p["body"], os.path.join(out, f"{n:02d}.jpg"))
    n += 1; l = data["last"]; card(l["title"], l["body"], os.path.join(out, f"{n:02d}.jpg"))
    print("pages:", n)
if __name__ == "__main__": main()
