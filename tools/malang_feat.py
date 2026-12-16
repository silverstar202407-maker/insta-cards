"""말랑사주 「○○ 사주 특징」 리스트 이미지 1장 생성기.
사용: python3 tools/malang_feat.py W/data.json W  → W/01.jpg
data.json = {"title": "<…사주 특징>", "lines": ["1. …", … 10줄]}
디자인 고정(2026-12-17 확정): 어두운 천 배경(assets/feat/bg.png, 검정 55% 덮음), 위아래 살구색 줄,
제목만 살구 하이라이트, 본문 흰 글씨 31px 줄간격 50, 마지막 '어떤 사주냐면' 살구색, 하단 흰 로고.
한 줄이 920px 넘으면 OVERFLOW 출력.
"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(R, 'malang-saju', 'assets')
W, H = 1080, 1350
APR = (231, 164, 92)
def font(name, size):
    for p in ['/usr/share/fonts/opentype/noto/' + name, '/usr/share/fonts/noto-cjk/' + name]:
        if os.path.exists(p): return ImageFont.truetype(p, size, index=1)
    raise SystemExit('font missing: ' + name)
def main(src, out):
    data = json.load(open(src, encoding='utf-8'))
    bg = Image.open(os.path.join(A, 'feat', 'bg.png')).convert('RGBA').resize((W, H), Image.LANCZOS)
    bg = Image.blend(bg, Image.new('RGBA', (W, H), (0, 0, 0, 255)), 0.55)
    ft = font('NotoSansCJK-Bold.ttc', 40); fb = font('NotoSansCJK-Medium.ttc', 31); fbb = font('NotoSansCJK-Bold.ttc', 31)
    d = ImageDraw.Draw(bg); x = 80; lh = 50
    title, lines = data['title'], data['lines']
    for t in [title] + lines:
        if d.textlength(t, font=ft if t is title else fb) > W - 2 * x: print('OVERFLOW', t)
    total = ft.size + 64 + lh * len(lines) + 44 + fb.size
    y = (H - total) // 2 - 10
    tw = d.textlength(title, font=ft)
    tl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(tl).rectangle((x - 6, y + 27, x + tw + 6, y + 53), fill=APR + (170,))
    bg.alpha_composite(tl); d = ImageDraw.Draw(bg)
    d.text((x, y), title, font=ft, fill=(255, 255, 255)); y += ft.size + 64
    for l in lines:
        d.text((x, y), l, font=fb, fill=(245, 242, 236)); y += lh
    y += 44
    d.text((x, y), '어떤 사주냐면', font=fbb, fill=APR)
    lg = Image.open(os.path.join(A, 'star', 'logo.png')).convert('RGBA')
    lg = lg.resize((int(lg.width * 30 / lg.height), 30), Image.LANCZOS)
    bg.alpha_composite(lg, ((W - lg.width) // 2, H - 76))
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 0, W, 16), fill=APR); d.rectangle((0, H - 16, W, H), fill=APR)
    bg.convert('RGB').save(os.path.join(out, '01.jpg'), quality=95)
    print('OK')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
