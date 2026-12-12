#!/usr/bin/env python3
"""연애온도 리스트 릴스 생성기 (검은 한지 배경, 형광펜 제목, 고딕 번호 리스트) — 사용자 승인 양식(2026-12-13, 시안 6)
사용법: python3 tools/ondo_cold_reel.py <data.json> <출력폴더>
  → cover.jpg (1080x1920) + reel.mp4 (8초, 무음 정지 영상)
data.json: {"title": "마음이 지쳤다는 신호", "items": ["문장1", "문장2", ..., "…이 계정을 팔로우하라."]}
  title 은 한 줄(14자 이내), items 는 6~9개(번호는 자동), 마지막 항목은 팔로우 권유 문장.
  한 항목은 되도록 한 줄(28자 안팎), 길면 번호 뒤에 맞춰 자동 줄바꿈된다. 너무 길면 OVERFLOW 를 출력한다.
"""
import sys, json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "yeonae-ondo", "cold", "assets")
W, H = 1080, 1920
WHITE = (245, 243, 238); SOFT = (214, 211, 204); DIM = (150, 147, 140); ACC = (232, 96, 76); YEL = (242, 214, 84)
def serif(size, w):
    f = ImageFont.truetype(os.path.join(A, "NotoSerifKR.ttf"), size); f.set_variation_by_axes([w]); return f
def sans(size, w=400):
    f = ImageFont.truetype(os.path.join(A, "NotoSansKR.ttf"), size); f.set_variation_by_axes([w]); return f
def spaced(d, cx, y, text, f, fill, sp):
    ws = [d.textlength(c, font=f) for c in text]; x = cx - (sum(ws) + sp * (len(text) - 1)) / 2
    for c, w in zip(text, ws):
        d.text((x, y), c, font=f, fill=fill); x += w + sp
def main():
    data = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    im = Image.open(os.path.join(A, "bg_reel.jpg")).convert("RGB"); d = ImageDraw.Draw(im)
    x = 96; R = W - 80; lf = sans(36); lh = 54; tf = serif(54, 900)
    numw = d.textlength("8. ", font=lf)
    wrapped = []
    for it in data["items"]:
        lines = []; cur = ""
        for w in it.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(t, font=lf) <= R - x - numw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur); wrapped.append(lines)
        if len(lines) > 2: print("OVERFLOW item:", it)
    y = 230
    spaced(d, W / 2, y, "연애온도", serif(42, 900), WHITE, 10)
    spaced(d, W / 2, y + 58, "PSYCHOLOGY NOTE", serif(17, 500), ACC, 6); y += 170
    title = data["title"]
    if d.textlength(title, font=tf) > R - x: print("OVERFLOW title:", title)
    bb = d.textbbox((x, y), title, font=tf); d.rectangle((bb[0] - 12, bb[1] - 9, bb[2] + 12, bb[3] + 9), fill=YEL)
    d.text((x, y), title, font=tf, fill=(20, 20, 20)); y += 135
    for i, lines in enumerate(wrapped, 1):
        d.text((x, y), f"{i}.", font=lf, fill=SOFT)
        for l in lines:
            d.text((x + numw, y), l, font=lf, fill=SOFT); y += lh
    y += 90
    if y > H - 420: print("OVERFLOW height")
    d.text((x + 20, y), "ANALYSIS BY", font=serif(24, 500), fill=DIM); d.text((x + 20, y + 36), "연애온도", font=serif(26, 700), fill=DIM)
    cover = os.path.join(out, "cover.jpg"); im.save(cover, quality=93)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", cover,
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "8", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-profile:v", "high", "-crf", "20", "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart",
                    os.path.join(out, "reel.mp4")], check=True)
    print("ok")
if __name__ == "__main__": main()
