from PIL import Image, ImageDraw, ImageFont, ImageSequence
import math, os, subprocess

U = '/mnt/user-data/uploads/'
OUT = '/home/claude/malang/'
W, H = 1080, 1350
BROWN = (92, 58, 34)
RED = (176, 58, 46)
BAR = (110, 70, 42)
SANS_B = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SANS_M = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
def F(p, s): return ImageFont.truetype(p, s, index=1)

def trim(im):
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())

bg = Image.open(U + '2bb9c3a3-image.png').convert('RGBA').resize((W, H), Image.LANCZOS)
logo = trim(Image.open(U + '2d570e77-image.png').convert('RGBA'))
g = Image.open(U + '55dcbb37-image.gif')
frames = [f.convert('RGBA') for f in ImageSequence.Iterator(g)]
durs = [f.info.get('duration', 250) for f in ImageSequence.Iterator(g)]
box = None
for f in frames:
    b = f.getchannel('A').getbbox()
    box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
frames = [f.crop(box) for f in frames]

def fit(im, h):
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

def ctext(d, y, s, font, fill):
    bb = d.textbbox((0, 0), s, font=font)
    d.text((W / 2 - (bb[0] + bb[2]) / 2, y - bb[1]), s, font=font, fill=fill)
    return bb[3] - bb[1]

def dashed_round_rect(d, box, r, dash, gap, fill, width):
    x0, y0, x1, y1 = box
    pts = []
    def seg(p, q, n):
        for i in range(n):
            t = i / n
            pts.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    def arc(cx, cy, a0, a1, n):
        for i in range(n):
            a = math.radians(a0 + (a1 - a0) * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    seg((x0 + r, y0), (x1 - r, y0), 400); arc(x1 - r, y0 + r, -90, 0, 80)
    seg((x1, y0 + r), (x1, y1 - r), 200); arc(x1 - r, y1 - r, 0, 90, 80)
    seg((x1 - r, y1), (x0 + r, y1), 400); arc(x0 + r, y1 - r, 90, 180, 80)
    seg((x0, y1 - r), (x0, y0 + r), 200); arc(x0 + r, y0 + r, 180, 270, 80)
    pts.append(pts[0])
    acc, on, cur = 0.0, True, [pts[0]]
    for p, q in zip(pts, pts[1:]):
        L = math.dist(p, q); acc += L; cur.append(q)
        lim = dash if on else gap
        if acc >= lim:
            if on: d.line(cur, fill=fill, width=width, joint='curve')
            on, acc, cur = not on, 0.0, [q]
    if on and len(cur) > 1: d.line(cur, fill=fill, width=width)

# static base
def rich_c(d, y, parts):
    tw = sum(d.textlength(t, font=f) for t, f, _ in parts)
    bb = d.textbbox((0, 0), '가', font=parts[0][1])
    x = (W - tw) / 2
    for t, f, c in parts:
        d.text((x, y - bb[1]), t, font=f, fill=c); x += d.textlength(t, font=f)

base = bg.copy()
d = ImageDraw.Draw(base)
d.rectangle((0, 0, W, 17), fill=BAR)
d.rectangle((0, H - 18, W, H), fill=BAR)
HAM_H = 680
lg = fit(logo, 46)
fh = F(SERIF_B, 84)
f1, f2 = F(SANS_M, 37), F(SANS_B, 37)
hb = d.textbbox((0, 0), '고민이 있다면', font=fh); HH = hb[3] - hb[1]
cb = d.textbbox((0, 0), '가', font=f1); CH = cb[3] - cb[1]
G1, G2, G3, LG = 30, 34, 26, 14
total = lg.height + G1 + HH + G2 + CH * 2 + LG + G3 + HAM_H
y = 18 + ((H - 36) - total) / 2
base.alpha_composite(lg, ((W - lg.width) // 2, int(y))); y += lg.height + G1
ctext(d, y, '고민이 있다면', fh, BROWN); y += HH + G2
rich_c(d, y, [('댓글에 ', f1, BROWN), ('고민', f2, RED), ('과 함께 ', f1, BROWN), ('생년월일', f2, RED), ('을 남겨줘.', f1, BROWN)]); y += CH + LG
rich_c(d, y, [('영험한 말랑햄찌가 간단히 ', f1, BROWN), ('사주풀이', f2, RED), (' 해줄게!', f1, BROWN)]); y += CH + G3
HAM_Y = int(y)

out = []
for f in frames:
    im = base.copy()
    hf = fit(f, HAM_H)
    im.alpha_composite(hf, ((W - hf.width) // 2, HAM_Y))
    out.append(im.convert('RGB'))

os.makedirs(OUT + 'p3', exist_ok=True)
for i, im in enumerate(out):
    im.save(OUT + f'p3/f{i}.png')
out[0].save(OUT + '말랑사주_오늘의운세_1217_3.gif', save_all=True, append_images=out[1:], duration=durs, loop=0)
fps_in = 1000 / durs[0]
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-stream_loop', '5', '-framerate', f'{fps_in}', '-i', OUT + 'p3/f%d.png',
                '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-movflags', '+faststart',
                OUT + '말랑사주_오늘의운세_1217_3.mp4'], check=True)
