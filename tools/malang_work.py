"""말랑사주 「출근길에 보세요! 슬기로운 사회생활을 위한 오늘의 운세뉴스 — 태어난 달로 보는 직장운 & 대인관계」 6장 캐러셀 생성기.
사용법: python3 tools/malang_work.py malang-saju/work/YYYY-MM-DD/data.json malang-saju/work/YYYY-MM-DD
출력: 01.jpg(표지: 사무실 햄찌 + 하단 그라데이션 + 제목·날짜) 02~05.jpg(본문, 3달씩) 06.jpg(마지막: 로고·"오늘도 무사히 칼퇴하길 바라요!"·햄찌 패치)
data.json: {"date_label": "12월 17일 목요일", "months": {"1": {"work_star": 1~5, "people_star": 1~5,
  "text": "4줄 안팎(공백 포함 130~150자) 풀이, 핵심 한 문장은 [[...]]로 감싸 형광펜", "summary": "총평 한 줄(15자 안팎, ~날.)"}, ... "12"}}
경고: TOO_LONG(5줄 이상) → 문장 줄이기. 디자인은 사용자 확정(2026-12-17), 바꾸지 않는다.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageSequence

A = os.environ.get('MALANG_ASSETS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'malang-saju', 'assets'))
W, H = 1080, 1350
CREAM = (250, 241, 228); APRICOT = (231, 164, 92); CACAO = (118, 81, 60)
SPROUT = (141, 173, 145); PLUM = (219, 142, 145); DAHONG = (181, 71, 58)
SANS_B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SANS_M = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
def F(p, s): return ImageFont.truetype(p, s, index=1)
def fit(im, w=None, h=None):
    s = min((w / im.width) if w else 9e9, (h / im.height) if h else 9e9)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)

bg = Image.blend(Image.open(os.path.join(A, 'bg.png')).convert('RGBA').resize((W, H), Image.LANCZOS), Image.new('RGBA', (W, H), (255, 253, 249, 255)), 0.5)
logo = Image.open(os.environ.get('MALANG_LOGO', os.path.join(A, 'work', 'logo.png'))).convert('RGBA')
logo = logo.crop(logo.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
g = Image.open(os.path.join(A, 'hamster.gif'))
ham = [f.convert('RGBA') for f in ImageSequence.Iterator(g)][0]
ham = ham.crop(ham.getchannel('A').getbbox())

def ctext(d, y, s, font, fill):
    bb = d.textbbox((0, 0), s, font=font)
    d.text((W / 2 - (bb[0] + bb[2]) / 2, y - bb[1]), s, font=font, fill=fill)
    return bb[3] - bb[1]

def base():
    im = bg.copy(); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 17), fill=CACAO); d.rectangle((0, H - 18, W, H), fill=CACAO)
    return im, d

def pill(im, y, text, font, fill=CACAO, tcol=CREAM, padx=34, h=52):
    d = ImageDraw.Draw(im)
    tw = d.textlength(text, font=font)
    lay = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle(((W / 2 - tw / 2 - padx) * 2, y * 2, (W / 2 + tw / 2 + padx) * 2, (y + h) * 2), radius=h, fill=fill + (255,))
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    d = ImageDraw.Draw(im); bb = d.textbbox((0, 0), text, font=font)
    d.text((W / 2 - (bb[0] + bb[2]) / 2, y + h / 2 - (bb[1] + bb[3]) / 2), text, font=font, fill=tcol)

TITLE = Image.open(os.environ.get('MALANG_WORK_TITLE', os.path.join(A, 'work', 'title.png'))).convert('RGBA')
TITLE = TITLE.crop(TITLE.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
PATCH = Image.open(os.environ.get('MALANG_WORK_PATCH', os.path.join(A, 'work', 'hamster_patch.png'))).convert('RGBA')
PATCH = PATCH.crop(PATCH.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
SCENE = Image.open(os.environ.get('MALANG_WORK_SCENE', os.path.join(A, 'work', 'hamster_office.png'))).convert('RGBA')

def cover(data):
    im = SCENE.resize((W, round(SCENE.height * W / SCENE.width)), Image.LANCZOS).crop((0, 0, W, H)).convert('RGBA')
    import numpy as np
    gh = 640
    al = (np.clip((np.arange(gh) / gh) / 0.55, 0, 1) ** 1.2 * 244).astype(np.uint8)
    grad = np.zeros((gh, W, 4), np.uint8); grad[..., :3] = CREAM; grad[..., 3] = al[:, None]
    im.alpha_composite(Image.fromarray(grad), (0, H - gh))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 17), fill=CACAO); d.rectangle((0, H - 18, W, H), fill=CACAO)
    lg = fit(logo, h=48)
    lay = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle(((W - lg.width) - 56, 36 * 2, (W + lg.width) + 56, (36 + lg.height + 24) * 2), radius=60, fill=CREAM + (230,))
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    im.alpha_composite(lg, ((W - lg.width) // 2, 48))
    t = fit(TITLE, w=880)
    ty = 1292 - t.height
    fblk = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
    pill(im, ty - 76 - 34, data['date_label'], F(fblk if os.path.exists(fblk) else SANS_B, 48), fill=DAHONG, h=76, padx=52)
    im.alpha_composite(t, ((W - t.width) // 2, ty))
    d = ImageDraw.Draw(im)
    return im

INK = (84, 60, 46)
# 태어난 달 = 절기월: 1월 축월 · 2월 인월 · … · 11월 해월 · 12월 자월 (아이콘 00 쥐 ~ 11 돼지, 월 m → m % 12)
BRANCH = ['자', '축', '인', '묘', '진', '사', '오', '미', '신', '유', '술', '해']
ICONS = [Image.open(os.path.join(A, 'icons', f'{i:02d}.png')).convert('RGBA') for i in range(12)]
def wrap_runs(d, text, font, bfont, maxw):
    """[[...]] 구간은 굵게+형광펜. 어절 단위로 줄바꿈."""
    words = []
    parts = text.split('[[')
    segs = [(parts[0], False)]
    for p_ in parts[1:]:
        hl, rest = p_.split(']]', 1)
        segs += [(hl, True), (rest, False)]
    for t, hl in segs:
        toks = t.split(' ')
        for i, tok in enumerate(toks):
            if tok == '' and i > 0:
                continue
            words.append([tok, hl, i < len(toks) - 1])  # trailing space?
    lines, cur, w = [], [], 0
    for tok, hl, sp in words:
        f = bfont if hl else font
        tw = d.textlength(tok, font=f)
        spw = d.textlength(' ', font=f) if sp else 0
        if cur and w + tw > maxw and not (tok and tok[0] in '.,!?)~' and d.textlength(tok[:1], font=f) + w <= maxw + 14 and len(tok) <= 1):
            lines.append(cur); cur = []; w = 0
        cur.append((tok + (' ' if sp else ''), hl)); w += tw + spw
    if cur: lines.append(cur)
    return lines

def body(data, p):
    im, d = base()
    lgb = fit(logo, h=46)
    im.alpha_composite(lgb, (70, 84 - lgb.height // 2))
    d = ImageDraw.Draw(im)
    meta = f"{data['date_label']} · 직장인 오늘의 운세 · {p + 2} / 6"
    fmeta = F(SANS_M, 24)
    d.text((1010 - d.textlength(meta, font=fmeta), 70), meta, font=fmeta, fill=(130, 104, 86))
    d.line((70, 134, 1010, 134), fill=(214, 196, 170), width=2)
    fb, ft, ftb, fc, fsum, fspill = F(SERIF_B, 26), F(SANS_M, 26), F(SANS_B, 26), F(SANS_B, 21), F(SANS_B, 27), F(SANS_B, 20)
    ftitle = F(SANS_B, 44)
    ft, ftb = F(SANS_M, 27), F(SANS_B, 27)
    LH = 48
    wrapped = [wrap_runs(d, data['months'][str(p * 3 + k + 1)]['text'], ft, ftb, 940) for k in range(3)]
    heights = [76 + len(w_) * LH + 8 + 58 for w_ in wrapped]
    avail = 1306 - 156
    gap = (avail - sum(heights)) / 3
    y = 156 + gap / 2
    for k in range(3):
        m = p * 3 + k + 1
        info = data['months'][str(m)]
        ic = fit(ICONS[m % 12], h=70)
        im.alpha_composite(ic, (70 + (78 - ic.width) // 2, int(y + 29 - ic.height / 2)))
        tb = d.textbbox((0, 0), f'{m}월생', font=ftitle)
        d.text((162, y + 29 - (tb[1] + tb[3]) / 2), f'{m}월생', font=ftitle, fill=(46, 34, 26))
        bx = 162 + d.textlength(f'{m}월생', font=ftitle) + 10
        br = BRANCH[m % 12] + '월'; fbr = F(SANS_B, 26); rb = d.textbbox((0, 0), br, font=fbr)
        d.text((bx, y + 32 - (rb[1] + rb[3]) / 2), br, font=fbr, fill=(150, 120, 100))
        cx = bx + d.textlength(br, font=fbr) + 16
        chip = f"직장 {'★' * info['work_star']}{'☆' * (5 - info['work_star'])} · 관계 {'★' * info['people_star']}{'☆' * (5 - info['people_star'])}"
        cw = d.textlength(chip, font=fc) + 28
        d.rounded_rectangle((cx, y + 11, cx + cw, y + 47), radius=8, fill=(242, 226, 204))
        cb = d.textbbox((0, 0), chip, font=fc)
        d.text((cx + 14, y + 29 - (cb[1] + cb[3]) / 2), chip, font=fc, fill=(150, 98, 52))
        y += 76
        lines = wrapped[k]
        if len(lines) > 4: print('TOO_LONG', m, len(lines))
        for ln in lines:
            x = 70
            for t, hl in ln:
                f = ftb if hl else ft
                tw = d.textlength(t, font=f)
                if hl:
                    d.rectangle((x, y + 21, x + tw, y + 35), fill=(245, 214, 160))
                d.text((x, y), t, font=f, fill=(46, 34, 26) if hl else INK)
                x += tw
            y += LH
        y += 8
        d.rounded_rectangle((70, y, 1010, y + 58), radius=10, fill=(240, 228, 212))
        d.rectangle((70, y, 76, y + 58), fill=PLUM)
        pw = d.textlength('총평', font=fspill) + 26
        d.rounded_rectangle((96, y + 14, 96 + pw, y + 44), radius=15, fill=DAHONG)
        sb = d.textbbox((0, 0), '총평', font=fspill)
        d.text((96 + pw / 2 - (sb[0] + sb[2]) / 2, y + 29 - (sb[1] + sb[3]) / 2), '총평', font=fspill, fill=CREAM)
        sb2 = d.textbbox((0, 0), info['summary'], font=fsum)
        d.text((96 + pw + 16, y + 29 - (sb2[1] + sb2[3]) / 2), info['summary'], font=fsum, fill=(46, 34, 26))
        y += 58 + gap
    if y - gap > 1312: print('PAGE_OVERFLOW', p, y - gap)
    return im

def last(data):
    im, d = base()
    lg = fit(logo, h=50)
    f = F(SERIF_B, 80)
    b1 = d.textbbox((0, 0), '오늘도 무사히', font=f); th = b1[3] - b1[1]
    h = fit(PATCH, h=640)
    G1, G2, G3 = 30, 14, 44
    total = lg.height + G1 + th + G2 + th + G3 + h.height
    y = 18 + ((H - 36) - total) / 2
    im.alpha_composite(lg, ((W - lg.width) // 2, int(y))); y += lg.height + G1
    ctext(d, y, '오늘도 무사히', f, CACAO); y += th + G2
    ctext(d, y, '칼퇴하길 바라요!', f, DAHONG); y += th + G3
    im.alpha_composite(h, ((W - h.width) // 2, int(y)))
    return im

if __name__ == '__main__':
    data = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    pages = [cover(data)] + [body(data, p) for p in range(4)] + [last(data)]
    for i, im in enumerate(pages):
        im.convert('RGB').save(os.path.join(out, f'{i + 1:02d}.jpg'), quality=92)
    print('OK')
