"""능파명리 생일별 오늘의 운세 (1~12월생, 6장 + promo_last.jpg)
사용: python3 tools/neungpa_bday.py YYYY-MM-DD   → neungpa-extra/bday/YYYYMMDD/01~07.jpg
"""
import random, os, sys, json, shutil, glob, datetime
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

T = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(T)
NM_EB = os.path.join(T, "nm800.ttf")
NM_B = os.path.join(T, "fonts", "NanumMyeongjoBold.ttf")
SERIF_HJ = (glob.glob("/usr/share/fonts/**/NotoSerifCJK-Bold.ttc", recursive=True) or glob.glob("/usr/share/fonts/**/NotoSansCJK-Bold.ttc", recursive=True))[0]
NM_CMAP = set(TTFont(NM_EB).getBestCmap().keys())
_cache = {}
def F(path, size):
    k = (path, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(path, size, index=1) if path.endswith("ttc") else ImageFont.truetype(path, size)
    return _cache[k]

def runs(txt, path, size):
    out = []
    for ch in txt:
        f = F(path, size) if (ord(ch) in NM_CMAP or ch == " ") else F(SERIF_HJ, int(size * 0.92))
        out.append((ch, f))
    return out
def tw(dr, txt, path, size, sp=0):
    return sum(dr.textlength(c, font=f) + sp for c, f in runs(txt, path, size)) - sp
def draw(dr, x, y, txt, path, size, fill, sp=0):
    base = F(path, size)
    asc = base.getmetrics()[0]
    for c, f in runs(txt, path, size):
        dy = asc - f.getmetrics()[0]
        dr.text((x, y + dy), c, font=f, fill=fill)
        x += dr.textlength(c, font=f) + sp
def ctext(dr, cx, y, txt, path, size, fill, sp=0):
    draw(dr, cx - tw(dr, txt, path, size, sp) / 2, y, txt, path, size, fill, sp)
def cbox(dr, box, txt, path, size, fill, sp=0):
    # center text in box both ways
    x0, y0, x1, y1 = box
    bb = F(path, size).getbbox("가")
    h = bb[3] - bb[1]
    ctext(dr, (x0 + x1) / 2, (y0 + y1) / 2 - h / 2 - bb[1], txt, path, size, fill, sp)

TARGET = datetime.date.fromisoformat(sys.argv[1])
DATE_KEY = TARGET.isoformat()
G = "甲乙丙丁戊己庚辛壬癸"; Z = "子丑寅卯辰巳午未申酉戌亥"
_n = (TARGET - datetime.date(2000, 1, 1)).days + 54
ILJIN = G[_n % 10] + Z[_n % 12]
SUB = f"{TARGET.month}월 {TARGET.day}일 {ILJIN}日"
def hx(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
_P = json.load(open(os.path.join(T, "neungpa_palettes.json"), encoding="utf-8"))
PAL_NAME = _P["order"][(TARGET.toordinal() + 3) % len(_P["order"])]
_pl = _P["palettes"][PAL_NAME]
W, H = 1080, 1350
ROSE = hx(_pl[0])
ROSE_D = hx(_pl[2])
CELL = hx(_pl[1])
INK = (30, 30, 30)

TIERS = [  # min, label, cell bg, badge/score color, hanja
    (90, "대길", hx(_pl[3]), (164, 46, 72), "大吉"),
    (75, "길",   CELL, (176, 120, 44), "吉"),
    (60, "평",   CELL, (63, 127, 110), "平"),
    (45, "흉",   CELL, (61, 90, 138), "凶"),
    (0,  "대흉", CELL, (90, 84, 84), "大凶"),
]
LINE = hx(_pl[3])
PHRASES = {
    0: ["천운의 기세", "대운 충만", "기운의 절정", "만사형통", "복이 몰린다"],
    1: ["힘찬 운기", "상승의 흐름", "생기 가득", "발전의 기운", "귀인 상봉"],
    2: ["무난한 하루", "원만한 흐름", "평온한 운세", "차분한 흐름", "안정의 운기"],
    3: ["말 조심", "지출 주의", "서두르지 말 것", "한 박자 쉬기", "구설 주의"],
    4: ["몸을 사릴 것", "큰일 미루기", "재충전의 날", "내일의 도약", "조용히 쉬기"],
}
def tier(s):
    for i, t in enumerate(TIERS):
        if s >= t[0]: return i
def score(m, d):
    r = random.Random(f"{DATE_KEY}-{m}-{d}")
    x = r.random()
    if x < 0.20: s = r.randint(90, 100)
    elif x < 0.48: s = r.randint(75, 89)
    elif x < 0.75: s = r.randint(60, 74)
    elif x < 0.92: s = r.randint(45, 59)
    else: s = r.randint(32, 44)
    t = tier(s)
    ph = r.choice(PHRASES[t])
    return s, t, ph

DAYS = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def make(page):
    m1, m2 = page * 2 + 1, page * 2 + 2
    im = Image.new("RGB", (W, H), (255, 255, 255))
    dr = ImageDraw.Draw(im)
    # double rose lines
    for y0 in (14, 1328):
        dr.rectangle((0, y0, W, y0 + 5), fill=ROSE)
        dr.rectangle((0, y0 + 10, W, y0 + 11), fill=ROSE)
    ctext(dr, W / 2, 40, "능파명리", NM_EB, 26, ROSE_D, sp=8)
    a, b = f"{m1}·{m2}월생", " 오늘의 운세"
    wa, wb = tw(dr, a, NM_EB, 60), tw(dr, b, NM_EB, 60)
    x0 = (W - wa - wb) / 2
    draw(dr, x0, 78, a, NM_EB, 60, ROSE_D)
    draw(dr, x0 + wa, 78, b, NM_EB, 60, INK)
    # page pill
    dr.rounded_rectangle((960, 44, 1050, 84), radius=20, outline=ROSE, width=2)
    cbox(dr, (960, 44, 1050, 84), f"{page+1}/6", NM_EB, 22, ROSE_D)
    # subtitle pill
    sw = tw(dr, SUB, NM_EB, 26) + 56
    box = ((W - sw) / 2, 158, (W + sw) / 2, 200)
    dr.rounded_rectangle(box, radius=21, outline=ROSE, width=2)
    cbox(dr, box, SUB, NM_EB, 26, (70, 60, 60))
    # legend: circle badge + label + range, on pink strip
    dr.rounded_rectangle((30, 212, W - 30, 262), radius=10, fill=CELL, outline=LINE, width=2)
    lw = (W - 60) / 5
    for i, t in enumerate(TIERS):
        x = 30 + i * lw
        if i: dr.line((x, 222, x, 252), fill=LINE, width=2)
        rng = f"{t[0]}점↑" if i == 0 else (f"{TIERS[i][0]}~{TIERS[i-1][0]-1}" if i < 4 else f"{TIERS[3][0]-1}↓")
        r = 17
        l1w = tw(dr, t[1], NM_EB, 24); l2w = tw(dr, rng, NM_B, 17)
        tot = 2 * r + 8 + l1w + 6 + l2w
        sx = x + (lw - tot) / 2
        dr.ellipse((sx, 237 - r, sx + 2 * r, 237 + r), fill=t[3])
        cbox(dr, (sx, 237 - r, sx + 2 * r, 237 + r), t[4], SERIF_HJ, 15 if len(t[4]) == 1 else 12, (255, 255, 255))
        bb = F(NM_EB, 24).getbbox("가"); cy = 237 - (bb[3]-bb[1]) / 2 - bb[1]
        draw(dr, sx + 2 * r + 8, cy, t[1], NM_EB, 24, t[3])
        bb2 = F(NM_B, 17).getbbox("가"); cy2 = 237 - (bb2[3]-bb2[1]) / 2 - bb2[1]
        draw(dr, sx + 2 * r + 8 + l1w + 6, cy2, rng, NM_B, 17, (110, 96, 98))
    cols, gap, mx = 8, 7, 30
    cw = (W - 2 * mx - (cols - 1) * gap) / cols
    ch = 109
    y = 272
    for m in (m1, m2):
        r0 = 19
        dr.ellipse((mx, y + 2, mx + 2 * r0, y + 2 + 2 * r0), fill=ROSE_D)
        cbox(dr, (mx, y + 2, mx + 2 * r0, y + 2 + 2 * r0), str(m), NM_EB, 22, (255, 255, 255))
        draw(dr, mx + 2 * r0 + 10, y + 5, f"{m}월생", NM_EB, 32, INK)
        dr.line((mx + 2 * r0 + 140, y + 22, W - mx, y + 22), fill=LINE, width=2)
        y += 50
        for d in range(1, DAYS[m - 1] + 1):
            r, c = divmod(d - 1, cols)
            x = mx + c * (cw + gap)
            yy = y + r * (ch + gap)
            s, t, ph = score(m, d)
            bg, col = TIERS[t][2], TIERS[t][3]
            dr.rounded_rectangle((x, yy, x + cw, yy + ch), radius=6, fill=bg, outline=LINE, width=2)
            # day (left) + hanja grade badge (right)
            draw(dr, x + 10, yy + 9, f"{d}일", NM_EB, 22, INK)
            r = 16
            bx = (x + cw - 8 - 2 * r, yy + 6, x + cw - 8, yy + 6 + 2 * r)
            dr.ellipse(bx, fill=col)
            cbox(dr, bx, TIERS[t][4], SERIF_HJ, 15 if len(TIERS[t][4]) == 1 else 12, (255, 255, 255))
            ss = 46 if s < 100 else 40
            s_w = tw(dr, str(s), NM_EB, ss); j_w = tw(dr, "점", NM_B, 17)
            sx = x + (cw - s_w - j_w - 2) / 2
            draw(dr, sx, yy + 34, str(s), NM_EB, ss, col)
            draw(dr, sx + s_w + 2, yy + 34 + ss - 19, "점", NM_B, 17, col)
            ctext(dr, x + cw / 2, yy + 84, ph, NM_B, 16, (90, 74, 76))
        rows = (DAYS[m - 1] + cols - 1) // cols
        y += rows * (ch + gap) + 12
    im.save(os.path.join(OUT, f"0{page+1}.jpg"), quality=92)

OUT = os.path.join(REPO, "neungpa-extra", "bday", TARGET.strftime("%Y%m%d"))
os.makedirs(OUT, exist_ok=True)
for p in range(6): make(p)
shutil.copy(os.path.join(REPO, "neungpa", "promo_last.jpg"), os.path.join(OUT, "07.jpg"))
print(OUT, ILJIN, PAL_NAME)
