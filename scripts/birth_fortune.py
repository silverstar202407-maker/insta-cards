import random, os
import sys, datetime as dt
# usage: python3 birth_fortune.py YYYY-MM-DD OUTDIR  -> OUTDIR/YYYY-MM-DD_birth_01..06.jpg (두 달씩 한 장: 01=1·2월생 … 06=11·12월생)
D = dt.date.fromisoformat(sys.argv[1]); OUT = sys.argv[2]
G="갑을병정무기경신임계"; Z="자축인묘진사오미신유술해"
def gz(i): return G[i%10]+Z[i%12]
day_i=(54+(D-dt.date(2000,1,1)).days)%60
# 절입일(근사): 소한1/6 입춘2/4 경칩3/6 청명4/5 입하5/6 망종6/6 소서7/7 입추8/8 백로9/8 한로10/8 입동11/7 대설12/7
JQ=[(1,6),(2,4),(3,6),(4,5),(5,6),(6,6),(7,7),(8,8),(9,8),(10,8),(11,7),(12,7)]
y=D.year if (D.month,D.day)>=(2,4) else D.year-1
year_i=(y-1984)%60
k=sum(1 for m,d in JQ if (D.month,D.day)>=(m,d))  # 0..12 ; 1=소한(축월)
mz=(k)%12  # 지지 index: 소한후 축(1), 입춘후 인(2) ... 대설후 자(0)
mz=[0,1,2,3,4,5,6,7,8,9,10,11,0][k]
mz = 0 if k in (0,12) else k  # 자=0, 축=1, 인=2 ...
ystem = year_i%10 if mz>=2 else (year_i-1)%10  # 축/자월은 입춘 전후 처리
ys = (y - 1984) % 10 if mz>=2 or (D.month==12) else (y-1984)%10
first_in = (2*( (y-1984)%10 ) + 2) % 10  # 인월 천간
order = (mz-2)%12
month_stem = (first_in + order) % 10
WD="월화수목금토일"[D.weekday()]
DATE_LINE = f"{D.month}월 {D.day}일 / {gz(year_i)}년 / {G[month_stem]}{Z[mz]}월 / {gz(day_i)}일"
SEED = int(D.strftime("%Y%m%d"))
from PIL import Image, ImageDraw, ImageFont

FD = "/usr/share/fonts/opentype/noto/"
def F(w, s): return ImageFont.truetype(FD + f"NotoSansCJK-{w}.ttc", s, index=1)  # KR

W, H = 1080, 1350
BG = (14, 14, 14)
WHITE = (245, 245, 245)
GRAY = (160, 160, 160)
ACCENT = (255, 107, 129)

TIERS = [  # name, min score, text color, cell bg
    ("대길", 95, (255, 122, 154), (58, 29, 38)),
    ("길", 85, (242, 193, 78), (53, 44, 21)),
    ("평", 75, (143, 209, 138), (28, 47, 29)),
    ("흉", 60, (127, 178, 255), (26, 38, 56)),
    ("대흉", 0, (200, 200, 200), (40, 40, 40)),
]
LABELS = [
    ["최상의 흐름", "대길의 기운", "복운 충만", "눈부신 기운", "복운의 절정", "귀인의 날", "만사형통", "황금빛 하루"],
    ["운기의 상승", "힘찬 기운", "활기찬 운세", "상승의 흐름", "순조로운 운", "기운의 확장", "뜻이 이뤄짐", "재물운 상승", "든든한 하루", "기세 등등", "탄탄한 운", "솟는 기운", "막힘 없는 날", "빛나는 운세"],
    ["밝은 운세", "온화한 길운", "길운의 흐름", "따뜻한 기운", "온화한 운세", "긍정의 기운", "차분한 상승", "작은 행운", "산뜻한 기운", "좋은 소식", "부드러운 운", "맑은 흐름", "기분 좋은 날"],
    ["원만한 흐름", "균형의 기운", "균형 잡힌 운", "고요한 흐름", "평정의 기운", "안온한 운세", "무난한 하루", "잔잔한 기운", "차분한 하루", "편안한 흐름", "꾸준한 기운", "담담한 운세", "정돈의 날"],
    ["새로운 시작", "재충전의 날", "새로운 흐름", "도약의 준비", "평온한 휴식", "기운의 전환", "쉼표의 하루", "숨 고르기"],
]
DAYS = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def tier_of(s):
    for i, t in enumerate(TIERS):
        if s >= t[1]: return i

def ctext(d, x, y, txt, font, fill):
    w = d.textlength(txt, font=font)
    d.text((x - w / 2, y), txt, font=font, fill=fill)

def block(d, month, top):
    rnd = random.Random(SEED * 100 + month)
    d.text((44, top), f"{month}월생", font=F("Black", 40), fill=ACCENT)
    cols, gx, gy, gap = 8, 40, top + 58, 8
    cw = (1000 - gap * (cols - 1)) / cols
    ch = 96
    used = [set() for _ in TIERS]
    f_day, f_sc, f_pt = F("Bold", 24), F("Black", 48), F("Medium", 20)
    for day in range(1, DAYS[month - 1] + 1):
        s = max(41, min(99, int(rnd.triangular(40, 100, 88))))
        ti = tier_of(s)
        pool = [l for l in LABELS[ti] if l not in used[ti]] or LABELS[ti]
        lab = rnd.choice(pool); used[ti].add(lab)
        _, _, fg, bg = TIERS[ti]
        r, c = divmod(day - 1, cols)
        x, y = gx + c * (cw + gap), gy + r * (ch + gap)
        d.rounded_rectangle((x, y, x + cw, y + ch), 10, fill=bg)
        cx = x + cw / 2
        ctext(d, cx, y + 8, f"{day}일생", f_day, WHITE)
        sw, pw2 = d.textlength(str(s), font=f_sc), d.textlength("점", font=f_pt)
        sx = cx - (sw + pw2 + 2) / 2
        d.text((sx, y + 32), str(s), font=f_sc, fill=fg)
        d.text((sx + sw + 2, y + 60), "점", font=f_pt, fill=fg)

def make2(m1):
    m2 = m1 + 1
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f_t = F("Black", 66)
    a, b = f"{m1}·{m2}월생", " 오늘의 운세"
    wa, wb = d.textlength(a, font=f_t), d.textlength(b, font=f_t)
    x0 = (W - wa - wb) / 2
    d.text((x0, 30), a, font=f_t, fill=ACCENT)
    d.text((x0 + wa, 30), b, font=f_t, fill=WHITE)
    ctext(d, W / 2, 128, DATE_LINE, F("Medium", 32), GRAY)
    lx, ly, lw, lh = 40, 184, 1000, 64
    d.rounded_rectangle((lx, ly, lx + lw, ly + lh), 14, outline=(90, 90, 90), width=2)
    pw = (lw - 12 - 4 * 8) / 5
    for i, (name, _, fg, bg) in enumerate(TIERS):
        px = lx + 6 + i * (pw + 8)
        d.rounded_rectangle((px, ly + 7, px + pw, ly + lh - 7), 9, fill=bg)
        ctext(d, px + pw / 2, ly + 13, name, F("Bold", 26), fg)
    block(d, m1, 270)
    block(d, m2, 752)
    ctext(d, W / 2, 1278, "백록사주", ImageFont.truetype(FD + "NotoSerifCJK-Light.ttc", 36, index=1), (225, 225, 225))
    os.makedirs(OUT, exist_ok=True)
    img.save(f"{OUT}/{D.isoformat()}_birth_{(m1 + 1) // 2:02d}.jpg", quality=93)

for m in range(1, 13, 2): make2(m)
