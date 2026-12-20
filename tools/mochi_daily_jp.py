"""もちもち占い(말랑사주 일본어판) 「今日の干支占い」 — malang_daily.py 의 일본어판. 같은 디자인, 제목·로고는 글꼴로, 글꼴은 일본어 자형(index 0).
원본: 말랑사주 「오늘의 띠별운세」 캐러셀 1·2장 생성기 (3장은 고정 영상 malang-saju/fixed/page3.mp4).

사용법:  python3 tools/malang_daily.py malang-saju/daily/YYYY-MM-DD/data.json malang-saju/daily/YYYY-MM-DD
출력:    01.jpg (쥐~뱀띠), 02.jpg (말~돼지띠)  — 1080x1350, 인스타 4:5

data.json 형식:
{
  "date_label": "12월 17일 목요일 · 을축일",      # 갈색 배지에 들어가는 문구 (한글 일진)
  "lines": {                                      # 띠마다 4줄, 생년 순서는 아래 YEARS 와 같다
    "쥐띠": ["60년생 문장", "72년생 문장", "84년생 문장", "96년생 문장"],
    ... 12띠 모두 ...
  }
}
문장 규칙: 한 줄 20~25자, 명리 용어(충·합·형·파 등) 금지, 그날 운세 + 실천 팁. 긴 문장은 OVERFLOW 경고.
디자인은 사용자가 확정한 양식(2026-12-17)이므로 바꾸지 않는다.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, '..', 'malang-saju', 'assets')
W, H = 1080, 1350
# 말랑사주 메인 팔레트(2026-12-17 고정): 크림 #FAF1E4 · 살구 햄찌 #E7A45C · 카카오 #76513C · 새싹 녹색 #8DAD91 · 매화 핑크 #DB8E91
CREAM = (250, 241, 228)
APRICOT = (231, 164, 92)
CACAO = (118, 81, 60)
SPROUT = (141, 173, 145)
PLUM = (219, 142, 145)
DAHONG = (181, 71, 58)  # 홍시 다홍 #B5473A (포인트 붉은색, 2026-12-17 추가)
BROWN = CACAO
RED = PLUM
BAR = CACAO

def font(kind, size):
    paths = {
        'sans_b': ['/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'],
        'sans_m': ['/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc', '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'],
        'serif_b': ['/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'],
    }[kind]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size, index=0)  # index 0 = JP
    sys.exit('글꼴 없음: apt-get install -y fonts-noto-cjk')

NAMES = ['ねずみ年', 'うし年', 'とら年', 'うさぎ年', 'たつ年', 'へび年', 'うま年', 'ひつじ年', 'さる年', 'とり年', 'いぬ年', 'いのしし年']
YEARS = [[f'{(60 + i + 12 * k) % 100:02d}' for k in range(4)] for i in range(12)]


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

def main(data_path, out_dir):
    data = json.load(open(data_path, encoding='utf-8'))
    os.makedirs(out_dir, exist_ok=True)
    bg = Image.open(os.path.join(A, 'bg.png')).convert('RGBA').resize((W, H), Image.LANCZOS)
    title = _textimg('今日の干支占い', '/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc' if os.path.exists('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc') else '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc', 120, CACAO, 0, -4)
    logo = _textimg('もちもち占い', '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc', 60, CACAO, 0, 2)
    icons = [Image.open(os.path.join(A, 'icons', f'{i:02d}.png')).convert('RGBA') for i in range(12)]
    ds = data['date_label']
    warn = False
    for n in range(2):
        im = bg.copy()
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W, 17), fill=BAR)
        d.rectangle((0, H - 18, W, H), fill=BAR)
        lg = fit(logo, h=44)
        im.alpha_composite(lg, ((W - lg.width) // 2, 44))
        t = fit(title, w=600)
        im.alpha_composite(t, ((W - t.width) // 2, 100))
        dy = 100 + t.height + 14
        df = font('serif_b', 30)
        dw = d.textlength(ds, font=df)
        lay = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0))
        pd = ImageDraw.Draw(lay)
        pd.rounded_rectangle(((W - dw) - 64, dy * 2, (W + dw) + 64, (dy + 52) * 2), radius=52, fill=BAR + (255,))
        top, bot, gap = dy + 66, 1302, 12
        bh = (bot - top - gap * 5) / 6
        for k in range(6):
            y0 = top + k * (bh + gap)
            pd.rounded_rectangle((120, y0 * 2 + 6, 2040, (y0 + bh) * 2 + 6), radius=44, fill=(160, 120, 80, 40))
            pd.rounded_rectangle((120, y0 * 2, 2040, (y0 + bh) * 2), radius=44, fill=CREAM + (240,))
            pd.line((464, (y0 + 18) * 2, 464, (y0 + bh - 18) * 2), fill=SPROUT + (255,), width=3)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        d = ImageDraw.Draw(im)
        db = d.textbbox((0, 0), ds, font=df)
        d.text((W / 2 - (db[0] + db[2]) / 2, dy + 26 - (db[1] + db[3]) / 2), ds, font=df, fill=CREAM)

        fy, ft, fn = font('sans_b', 27), font('sans_m', 26), font('serif_b', 26)
        for k in range(6):
            i = n * 6 + k
            y0 = top + k * (bh + gap)
            ic = fit(icons[i], h=100)
            cx = 146
            bb = d.textbbox((0, 0), NAMES[i], font=fn)
            gy = y0 + (bh - (ic.height + 6 + bb[3] - bb[1])) / 2
            im.alpha_composite(ic, (cx - ic.width // 2, int(gy)))
            d.text((cx - d.textlength(NAMES[i], font=fn) / 2, gy + ic.height + 6 - bb[1]), NAMES[i], font=fn, fill=CACAO)
            lines = data['lines'][NAMES[i]]
            assert len(lines) == 4, f'{NAMES[i]} 줄 수가 4가 아님'
            ly = y0 + (bh - 4 * 34) / 2 - 4
            for j in range(4):
                txt = lines[j].strip()
                if 370 + d.textlength(txt, font=ft) > 1000:
                    print(f'OVERFLOW {NAMES[i]} {YEARS[i][j]}年生: {txt}'); warn = True
                d.text((262, ly), YEARS[i][j] + '年生', font=fy, fill=DAHONG)
                d.text((370, ly), txt, font=ft, fill=BROWN)
                ly += 34
        im.convert('RGB').save(os.path.join(out_dir, f'{n + 1:02d}.jpg'), quality=92)
    print('OK' if not warn else 'DONE_WITH_OVERFLOW')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
