"""もちもち占い(말랑사주 일본어판) 「今日の星座占い」 — malang_star.py 의 일본어판. 같은 디자인, 제목·로고는 글꼴로, 일본어 자형(index 0).
원본: 말랑사주 「오늘의 별자리운세」 캐러셀 1·2장 생성기 (3장은 고정 영상 malang-saju/fixed/star_page3.mp4).

사용법:  python3 tools/malang_star.py malang-saju/star/YYYY-MM-DD/data.json malang-saju/star/YYYY-MM-DD
출력:    01.jpg (양~처녀자리), 02.jpg (천칭~물고기자리) — 1080x1350
data.json: {"date_label": "12월 17일 목요일", "lines": {"양자리": [총운, 연애, 금전, 일], ... 12개}}
문장 규칙: 한 줄 22~25자, 상황 + 실천 팁. OVERFLOW 경고 시 줄인다. 디자인은 사용자 확정(2026-12-17), 바꾸지 않는다.
팔레트: 크림 #FAF1E4 · 살구 #E7A45C · 카카오 #76513C · 새싹 녹색 #8DAD91 · 매화 핑크 #DB8E91 · 다홍 #B5473A
"""
import os
from PIL import Image, ImageDraw, ImageFont
import json, sys
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'malang-saju', 'assets', 'star')
W, H = 1080, 1350
CREAM = (250, 241, 228)
GOLD = (231, 164, 92)
MUTED = (170, 156, 140)
BAR = (231, 164, 92)
SANS_B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SANS_M = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
def F(p, s): return ImageFont.truetype(p, s, index=0)
def _unused_trim(im): return im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())

def _textimg(t, path, size, col, idx=0, track=0):
    f = ImageFont.truetype(path, size, index=idx)
    dd = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    ws = [dd.textlength(c, font=f) for c in t]; w = int(sum(ws) + track * (len(t) - 1)) + 20
    bb = dd.textbbox((0, 0), t, font=f)
    im = Image.new('RGBA', (w, bb[3] + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 10
    for c, cw in zip(t, ws): d.text((x, 10), c, font=f, fill=col); x += cw + track
    return im.crop(im.getchannel('A').getbbox())

def fit(im, w=None, h=None):
    s = min((w / im.width) if w else 9e9, (h / im.height) if h else 9e9)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)

def _load():
    global bg, logo, title, icons
    bg = Image.open(os.path.join(A, 'bg.png')).convert('RGBA').resize((W, H), Image.LANCZOS)
    logo = _textimg('もちもち占い', SERIF_B, 60, (255, 248, 236), 0, 2)
    title = _textimg('今日の星座占い', '/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc' if os.path.exists('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc') else SERIF_B, 120, (255, 248, 236), 0, -4)
    icons = [Image.open(os.path.join(A, 'icons', f'{i:02d}.png')).convert('RGBA') for i in range(12)]

SIGNS = ['おひつじ座', 'おうし座', 'ふたご座', 'かに座', 'しし座', 'おとめ座', 'てんびん座', 'さそり座', 'いて座', 'やぎ座', 'みずがめ座', 'うお座']
RANGES = ['3.21~4.19', '4.20~5.20', '5.21~6.21', '6.22~7.22', '7.23~8.22', '8.23~9.22', '9.23~10.22', '10.23~11.22', '11.23~12.21', '12.22~1.19', '1.20~2.18', '2.19~3.20']
LABELS = ['総合', '恋愛', '金運', '仕事']
LCOL = [(231, 164, 92), (219, 142, 145), (141, 173, 145), (255, 255, 255)]

def render(data, out_prefix):
    ds = data['date_label']
    for p in range(2):
        im = bg.copy(); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W, 17), fill=BAR); d.rectangle((0, H - 18, W, H), fill=BAR)
        lg = fit(logo, h=44); im.alpha_composite(lg, ((W - lg.width) // 2, 44))
        t = fit(title, w=600); im.alpha_composite(t, ((W - t.width) // 2, 100))
        dy = 100 + t.height + 18
        df = F(SERIF_B, 30); dw = d.textlength(ds, font=df)
        lay = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); pd = ImageDraw.Draw(lay)
        pd.rounded_rectangle(((W - dw) - 64, dy * 2, (W + dw) + 64, (dy + 52) * 2), radius=52, fill=BAR + (255,))
        top, bot, gap = dy + 66, 1302, 12
        bh = (bot - top - gap * 5) / 6
        for k in range(6):
            y0 = top + k * (bh + gap)
            pd.rounded_rectangle((120, y0 * 2, 2040, (y0 + bh) * 2), radius=44, fill=(255, 248, 236, 20), outline=(255, 240, 220, 46), width=2)
            pd.line((464, (y0 + 18) * 2, 464, (y0 + bh - 18) * 2), fill=(255, 240, 220, 60), width=3)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS)); d = ImageDraw.Draw(im)
        db = d.textbbox((0, 0), ds, font=df)
        d.text((W / 2 - (db[0] + db[2]) / 2, dy + 26 - (db[1] + db[3]) / 2), ds, font=df, fill=(118, 81, 60))
        fl, ft, fn, fr = F(SANS_B, 26), F(SANS_M, 27), F(SERIF_B, 25), F(SANS_M, 18)
        fp = F(SANS_B, 20)
        for k in range(6):
            i = p * 6 + k; y0 = top + k * (bh + gap)
            ic = fit(icons[i], h=86)
            nb = d.textbbox((0, 0), SIGNS[i], font=fn); rb = d.textbbox((0, 0), RANGES[i], font=fr)
            gh_ = ic.height + 4 + (nb[3] - nb[1]) + 4 + (rb[3] - rb[1])
            gy = y0 + (bh - gh_) / 2; cx = 146
            im.alpha_composite(ic, (cx - ic.width // 2, int(gy)))
            yy = gy + ic.height + 4
            d.text((cx - d.textlength(SIGNS[i], font=fn) / 2, yy - nb[1]), SIGNS[i], font=fn, fill=GOLD)
            yy += nb[3] - nb[1] + 6
            d.text((cx - d.textlength(RANGES[i], font=fr) / 2, yy - rb[1]), RANGES[i], font=fr, fill=MUTED)
            ly = y0 + (bh - 4 * 35) / 2 - 2
            for j in range(4):
                txt = data['lines'][SIGNS[i]][j]
                if 350 + d.textlength(txt, font=ft) > 1000: print('OVERFLOW', SIGNS[i], txt)
                d.text((262, ly), LABELS[j], font=fl, fill=LCOL[j])
                d.text((348, ly), txt, font=ft, fill=CREAM)
                ly += 35
        im.convert('RGB').save(os.path.join(out_prefix, f'{p + 1:02d}.jpg'), quality=92)

if __name__ == '__main__':
    _load()
    os.makedirs(sys.argv[2], exist_ok=True)
    render(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2])
    print('OK')
