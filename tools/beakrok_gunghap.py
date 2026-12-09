"""백록사주 「○○띠 최고의 궁합 VS 최악의 궁합」 캐러셀 (사용자 승인 2026-12-09).
사용: python3 tools/beakrok_gunghap.py DATA.json OUTDIR -> 01.jpg(최고) 02.jpg(최악, 4~6줄) 03.jpg(상담후기)
DATA 는 beakrok_carousel.py 와 같은 키(theme,title1,sub1,label_num,num,label_kv,kv,title2,sub2,foot) + tti 4~6줄."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beakrok_carousel as b


def page1(d, out):
    n = len(d['num']); assert n in (4, 5) and len(d['kv']) == n
    c = b.C(); b.title(c, d['title1'])
    c.t(540, 268, d['sub1'], 'M', 29, b.SUBC, 'ma', maxw=900)
    lh = 50 if n == 5 else 58
    h = lh * n + 34
    y = b.label(c, d['label_num'], 330)
    b.card(c, (70, y, 1010, y + h))
    for i, s in enumerate(d['num']):
        cy = y + 17 + lh * i + lh / 2
        c.t(112, cy, str(i + 1), 'B', 31, b.T['HEAD'], 'mm')
        c.t(146, cy, s, 'R', 30, b.BODY, 'lm', maxw=830)
    y += h + 26
    y = b.label(c, d['label_kv'], y)
    b.card(c, (70, y, 1010, y + h))
    c.line((262, y + 24), (262, y + h - 24), b.T['LINE'])
    for i, (k, v) in enumerate(d['kv']):
        cy = y + 17 + lh * i + lh / 2
        c.t(166, cy, k, 'B', 30, b.T['HEAD'], 'mm', maxw=170)
        c.t(290, cy, v, 'R', 30, b.BODY, 'lm', maxw=690)
    b.finish(c, out)


def make(d, o):
    os.makedirs(o, exist_ok=True)
    b.T.update(b.THEMES[d.get('theme', 'gold')])
    page1(d, o + '/01.jpg')
    c = b.C(); b.title(c, d['title2'])
    c.t(540, 268, d['sub2'], 'M', 29, b.SUBC, 'ma', maxw=900)
    rows = d['tti']; n = len(rows); assert 3 <= n <= 6
    gap = 14 if n < 6 else 12
    h = {3: 190, 4: 160, 5: 128, 6: 104}[n]
    y = 336 if n < 6 else 330
    for name, yrs, txt in rows:
        b.card(c, (70, y, 1010, y + h)); cy = y + h / 2
        c.t(176, cy - 18, name, 'B', 34 if n < 6 else 32, b.T['HEAD'], 'mm', maxw=190)
        c.t(176, cy + 24, yrs + '년생', 'R', 22, b.T['YRS'], 'mm', maxw=200)
        c.line((290, y + 22), (290, y + h - 22), b.T['LINE'])
        c.t(320, cy, txt, 'R', 33 if n < 6 else 31, b.BODY, 'lm', maxw=665)
        y += h + gap
    c.t(540, y + 18, d['foot'], 'B', 36, b.T['GOLD'], 'ma', maxw=900)
    b.finish(c, o + '/02.jpg')
    b.review_page(d.get('theme', 'gold'), o + '/03.jpg')


if __name__ == '__main__':
    make(json.load(open(sys.argv[1])), sys.argv[2])
    if b.BAD:
        print('OVERFLOW:', *b.BAD, sep='\n  '); sys.exit(1)
    print('ok')
