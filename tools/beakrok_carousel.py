"""백록사주 텍스트 캐러셀 (4:5, 1080x1350) — 사용자 승인 양식(2026-12-09).

사용: python3 tools/beakrok_carousel.py DATA.json OUTDIR
 -> OUTDIR/01.jpg (1장: 번호 5줄 + 신살 5줄), 02.jpg (2장: 띠 6줄 + 마무리 한 줄), 03.jpg (고정 상담후기)

DATA.json 형식:
{
 "title1": "떠난 사람이 **다시 찾아오는** 사주",   # ** ** 사이가 금색 핵심어(하나만)
 "sub1": "도화 · 홍염 · 화개로 보는 재회운",
 "label_num": "이런 사람에게 다시 온다",
 "num": ["...5줄..."],                           # 한 줄 20자 안팎
 "label_kv": "이 신살이 있으면",
 "kv": [["도화살", "끊어진 인연도 다시 끌어당긴다"], ...5줄],   # 왼쪽 5자 이내
 "title2": "다시 찾아오는 **띠**",
 "sub2": "떠난 사람이 결국 돌아보는 여섯 띠",
 "tti": [["토끼띠", "75 · 87 · 99", "은근히 스며들어 잔상이 남는다"], ...6줄],
 "foot": "이런 사람은 떠난 쪽이 먼저 후회한다"
}
선택: "theme": "auto"(기본, 날짜별 순환 gold→jade→rose→sky→plum, OUTDIR 이름의 YYYY-MM-DD 기준) | 고정 테마 이름.
03.jpg(상담후기)도 같은 포인트 색으로 바뀐다.
글이 칸을 넘치면 OVERFLOW 를 출력하고 종료 코드 1. 디자인(색·글꼴·배치)은 바꾸지 말 것.
글꼴: Noto Sans CJK KR (apt-get install -y fonts-noto-cjk).
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'beakrok-carousel', 'assets')
W, H, S = 1080, 1350, 2
FD = '/usr/share/fonts/opentype/noto/'
FILES = {'R': 'NotoSansCJK-Regular.ttc', 'M': 'NotoSansCJK-Medium.ttc', 'B': 'NotoSansCJK-Bold.ttc'}
CREAM = (246, 238, 222); GOLD = (226, 190, 112); HEAD = (112, 72, 18); BODY = (44, 33, 22)
SUBC = (214, 200, 172); LINE = (206, 172, 104)
SHIFT = -30
THEMES = {
 'gold': dict(GOLD=(226, 190, 112), HI=(214, 172, 92, 95), LAB=(214, 180, 104), PILL=(222, 186, 108), PILL_O=(246, 226, 176), PILL_I=(196, 158, 84), HEAD=(112, 72, 18), LINE=(206, 172, 104), YRS=(130, 104, 70), CO=(214, 184, 118, 245), CI=(226, 204, 150, 170), EMPH=(24, 18, 10)),
 'jade': dict(GOLD=(122, 206, 192), HI=(64, 160, 146, 105), LAB=(110, 192, 178), PILL=(112, 196, 182), PILL_O=(196, 238, 230), PILL_I=(62, 146, 132), HEAD=(18, 92, 84), LINE=(104, 178, 166), YRS=(62, 118, 110), CO=(120, 190, 178, 245), CI=(170, 220, 210, 170), EMPH=(8, 40, 36)),
 'rose': dict(GOLD=(232, 150, 160), HI=(190, 92, 108, 105), LAB=(220, 138, 150), PILL=(226, 146, 158), PILL_O=(248, 214, 220), PILL_I=(168, 84, 100), HEAD=(122, 34, 52), LINE=(208, 138, 150), YRS=(140, 78, 90), CO=(214, 150, 160, 245), CI=(238, 196, 204, 170), EMPH=(56, 12, 22)),
 'sky': dict(GOLD=(140, 184, 236), HI=(78, 124, 196, 105), LAB=(130, 172, 226), PILL=(136, 178, 230), PILL_O=(206, 224, 248), PILL_I=(70, 110, 176), HEAD=(24, 62, 120), LINE=(130, 166, 214), YRS=(70, 96, 140), CO=(140, 172, 216, 245), CI=(192, 210, 236, 170), EMPH=(10, 28, 60)),
 'plum': dict(GOLD=(196, 164, 228), HI=(130, 96, 180, 105), LAB=(184, 152, 220), PILL=(188, 158, 224), PILL_O=(228, 214, 246), PILL_I=(118, 86, 164), HEAD=(70, 38, 112), LINE=(172, 146, 206), YRS=(104, 84, 132), CO=(176, 152, 210, 245), CI=(214, 200, 236, 170), EMPH=(32, 14, 56)),
}
ORDER = ['gold', 'jade', 'rose', 'sky', 'plum']
T = THEMES['gold']


def theme_for(name, outdir):
    if name != 'auto':
        return name
    import datetime, re
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})', os.path.abspath(outdir))
    d = datetime.date(*map(int, m.groups())) if m else datetime.date.today()
    return ORDER[(d - datetime.date(2026, 12, 9)).days % len(ORDER)]


def review_page(name, out):
    im = Image.open(os.path.join(ASSETS, 'review.jpg')).convert('RGB')
    if name != 'gold':
        import colorsys
        hsv = np.array(im.convert('HSV')).astype(np.float32)
        r, g, b = [v / 255 for v in THEMES[name]['GOLD']]
        th, ts, tv = colorsys.rgb_to_hsv(r, g, b)
        mask = (hsv[..., 1] > 50) & (hsv[..., 2] > 40)
        hsv[..., 0][mask] = th * 255
        hsv[..., 1][mask] = np.clip(hsv[..., 1][mask] * (0.55 + ts), 0, 255)
        im = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')
    im.save(out, quality=93)
_fc = {}
BAD = []


def font(k, size):
    key = (k, size)
    if key not in _fc:
        p = FD + FILES[k]
        idx = 0
        for i in range(10):
            try:
                f = ImageFont.truetype(p, 20, index=i)
            except Exception:
                break
            if 'KR' in ' '.join(f.getname()):
                idx = i; break
        _fc[key] = ImageFont.truetype(p, int(round(size * S)), index=idx)
    return _fc[key]


class C:
    def __init__(self):
        self.im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)

    def rr(self, b, r, fill=None, outline=None, width=2):
        self.d.rounded_rectangle([v * S for v in b], r * S, fill=fill, outline=outline, width=int(width * S))

    def line(self, a, b, col, w=1.5):
        self.d.line([(a[0] * S, a[1] * S), (b[0] * S, b[1] * S)], fill=col, width=int(w * S))

    def tw(self, s, k, size):
        return font(k, size).getlength(s) / S

    def t(self, x, y, s, k, size, fill, anchor='la', maxw=None):
        if maxw and self.tw(s, k, size) > maxw:
            BAD.append(s)
        self.d.text((x * S, y * S), s, font=font(k, size), fill=fill, anchor=anchor)


def title(c, s, top=172):
    plain = s.replace('**', '')
    size = 78
    while c.tw(plain, 'B', size) > 930 and size > 50:
        size -= 1
    if c.tw(plain, 'B', size) > 930:
        BAD.append(plain)
    f = font('B', size)
    parts = [(seg, i % 2 == 1) for i, seg in enumerate(s.split('**')) if seg]
    total = sum(f.getlength(p) for p, _ in parts) / S
    base = top + size * 0.88
    x = 540 - total / 2
    for p, k in parts:
        w = f.getlength(p) / S
        if k:
            c.rr((x - 6, base - size * 0.36, x + w + 6, base + 6), 4, fill=T['HI'])
        x += w
    x = 540 - total / 2
    for p, k in parts:
        c.d.text((x * S, base * S), p, font=f, fill=T['GOLD'] if k else CREAM, anchor='ls')
        x += f.getlength(p) / S


def card(c, b):
    c.rr(b, 24, fill=(253, 249, 238, 238), outline=T['CO'], width=2)
    c.rr((b[0] + 7, b[1] + 7, b[2] - 7, b[3] - 7), 19, outline=T['CI'], width=1)


def label(c, s, y):
    w = c.tw(s, 'B', 26) + 44
    c.rr((70, y, 70 + w, y + 44), 22, fill=T['LAB'])
    c.t(70 + w / 2, y + 22, s, 'B', 26, T['EMPH'], 'mm')
    return y + 56


COMMENT = '댓글에 생년월일시와 고민을 남겨주시면 사주를 풀이해드립니다'


def finish(c, out):
    sh = Image.new('RGBA', c.im.size, (0, 0, 0, 0)); sh.paste(c.im, (0, SHIFT * S)); c.im = sh; c.d = ImageDraw.Draw(c.im)
    x0, y0, x1, y1 = 92, 1088, 988, 1172
    c.rr((x0, y0, x1, y1), 42, fill=T['PILL'], outline=T['PILL_O'], width=2)
    c.rr((x0 + 7, y0 + 7, x1 - 7, y1 - 7), 36, outline=T['PILL_I'], width=1.2)
    size = 33
    while c.tw(COMMENT, 'B', size) > (x1 - x0) - 76:
        size -= 1
    c.t(540, (y0 + y1) / 2 + 1, COMMENT, 'B', size, T['EMPH'], 'mm')
    img = Image.open(os.path.join(ASSETS, 'frame.png')).convert('RGBA')
    img.alpha_composite(c.im.resize((W, H), Image.LANCZOS))
    img.convert('RGB').save(out, quality=93)


def page1(d, out):
    c = C(); title(c, d['title1'])
    c.t(540, 268, d['sub1'], 'M', 29, SUBC, 'ma', maxw=900)
    y = label(c, d['label_num'], 330)
    lh = 50; h = lh * 5 + 34
    assert len(d['num']) == 5 and len(d['kv']) == 5
    card(c, (70, y, 1010, y + h))
    for i, s in enumerate(d['num']):
        cy = y + 17 + lh * i + lh / 2
        c.t(112, cy, str(i + 1), 'B', 31, T['HEAD'], 'mm')
        c.t(146, cy, s, 'R', 30, BODY, 'lm', maxw=830)
    y += h + 26
    y = label(c, d['label_kv'], y)
    card(c, (70, y, 1010, y + h))
    c.line((262, y + 24), (262, y + h - 24), T['LINE'])
    for i, (k, v) in enumerate(d['kv']):
        cy = y + 17 + lh * i + lh / 2
        c.t(166, cy, k, 'B', 30, T['HEAD'], 'mm', maxw=170)
        c.t(290, cy, v, 'R', 30, BODY, 'lm', maxw=690)
    finish(c, out)


def page2(d, out):
    c = C(); title(c, d['title2'])
    c.t(540, 268, d['sub2'], 'M', 29, SUBC, 'ma', maxw=900)
    assert len(d['tti']) == 6
    y, h = 330, 104
    for name, yrs, txt in d['tti']:
        card(c, (70, y, 1010, y + h))
        cy = y + h / 2
        c.t(176, cy - 16, name, 'B', 32, T['HEAD'], 'mm', maxw=190)
        c.t(176, cy + 22, yrs + '년생', 'R', 21, T['YRS'], 'mm', maxw=200)
        c.line((290, y + 22), (290, y + h - 22), T['LINE'])
        c.t(320, cy, txt, 'R', 31, BODY, 'lm', maxw=660)
        y += h + 12
    c.t(540, y + 18, d['foot'], 'B', 34, T['GOLD'], 'ma', maxw=900)
    finish(c, out)


if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); o = sys.argv[2]; os.makedirs(o, exist_ok=True)
    tn = theme_for(d.get('theme', 'auto'), o)
    T.update(THEMES[tn])
    page1(d, os.path.join(o, '01.jpg')); page2(d, os.path.join(o, '02.jpg'))
    review_page(tn, os.path.join(o, '03.jpg'))
    print('theme', tn)
    if BAD:
        print('OVERFLOW:', *BAD, sep='\n  '); sys.exit(1)
    print('ok')
