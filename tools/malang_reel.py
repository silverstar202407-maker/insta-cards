"""말랑사주 「오늘의 ○○운 — 말랑햄찌 vs 딱딱햄찌」 릴스(재물·애정·합격 3종 번갈아)(9:16, 10초, 움직이는 햄찌 + 경쾌한 BGM) 생성기.
사용: python3 tools/malang_money_reel.py W/data.json W  → W/reel.mp4, W/cover.jpg
data.json = {"theme": "money"|"love"|"pass", "date_label": "12월 17일 목요일", "good": [["닭띠","93년생"],…3개], "bad": [["양띠","91년생"],…3개]}
디자인 고정(2026-12-17 확정): 크림 배경 + 위아래 카카오 줄, 위에서부터 말랑사주 로고(66px) → 날짜 알약 → "오늘의 재물운" →
다홍 "내 재물운은 말랑할까?" → 좌 말랑햄찌(금빛)/우 딱딱햄찌(회색) 세로 카드(이름·설명·움직이는 햄찌·1~3위 띠+생년만) →
"자세한 내용은 캡션에 ↓". 이미지에는 띠·생년만, 자세한 내용은 캡션.
"""
import sys, os, json, io, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageSequence
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'malang-saju', 'assets')
W, H = 1080, 1920
THEMES = {
 'money': dict(title='오늘의 재물운', sub='내 재물운은 말랑할까?', bg=(255,253,249), mix=0.6, good=('돈이 술술 들어오는 띠',(201,140,60),'money_good.gif'), bad=('지갑 단속이 필요한 띠',(120,124,135),'money_bad.gif')),
 'love':  dict(title='오늘의 애정운', sub='내 애정운은 말랑할까?', bg=(253,236,236), mix=0.8, good=('사랑이 몽글몽글 피는 띠',(214,118,128),'love_good.gif'), bad=('마음 단속이 필요한 띠',(78,92,128),'love_bad.gif')),
 'pass':  dict(title='오늘의 합격운', sub='내 합격운은 말랑할까?', bg=(236,244,234), mix=0.8, good=('반가운 소식이 오는 띠',(96,146,104),'pass_good.gif'), bad=('한 번 더 점검할 띠',(150,112,86),'pass_bad.gif')),
}
CREAM=(250,241,228); CACAO=(118,81,60); DAH=(181,71,58); GOLD=(201,140,60); GRAY=(120,124,135)
def F(n, s):
    for p in ['/usr/share/fonts/opentype/noto/', '/usr/share/fonts/noto-cjk/']:
        if os.path.exists(p + n): return ImageFont.truetype(p + n, s, index=1)
    raise SystemExit('font missing ' + n)
def ctext(d, y, t, f, c): w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=c)
def pill(im, y, t, f, fill, col, padx=34, h=64):
    d = ImageDraw.Draw(im); w = d.textlength(t, font=f)
    L = Image.new('RGBA', (W*2, H*2), (0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle(((W-w)-2*padx, y*2, (W+w)+2*padx, (y+h)*2), radius=h, fill=fill)
    im.alpha_composite(L.resize((W, H), Image.LANCZOS)); d = ImageDraw.Draw(im)
    bb = d.textbbox((0,0), t, font=f); d.text(((W-w)/2, y+(h-(bb[3]+bb[1]))/2), t, font=f, fill=col)
def main(src, out):
    data = json.load(open(src, encoding='utf-8')); T = THEMES[data.get('theme', 'money')]
    bg = Image.open(os.path.join(A, 'bg.png')).convert('RGBA')
    s = max(W/bg.width, H/bg.height); bg = bg.resize((int(bg.width*s)+1, int(bg.height*s)+1), Image.LANCZOS)
    bg = bg.crop(((bg.width-W)//2, (bg.height-H)//2, (bg.width-W)//2+W, (bg.height-H)//2+H))
    im = Image.blend(bg, Image.new('RGBA', (W, H), T['bg']+(255,)), T['mix'])
    d = ImageDraw.Draw(im); d.rectangle((0,0,W,18), fill=CACAO); d.rectangle((0,H-18,W,H), fill=CACAO)
    Y = 233
    lg = Image.open(os.path.join(A, 'work', 'logo.png')).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg = lg.resize((int(lg.width*66/lg.height), 66), Image.LANCZOS)
    im.alpha_composite(lg, ((W-lg.width)//2, Y))
    pill(im, Y+96, data['date_label'], F('NotoSansCJK-Bold.ttc', 34), CACAO, CREAM); d = ImageDraw.Draw(im)
    ctext(d, Y+152, T['title'], F('NotoSansCJK-Black.ttc', 92), CACAO)
    ctext(d, Y+280, T['sub'], F('NotoSansCJK-Bold.ttc', 42), DAH)
    S = [('말랑햄찌',)+T['good']+(data['good'],), ('딱딱햄찌',)+T['bad']+(data['bad'],)]
    CW = 460; y0 = Y+385; RS = 66; CH = 170+400+30+RS*3+30; slots = []
    for (name, sub, col, g, items), x0 in zip(S, [60, W-60-CW]):
        L = Image.new('RGBA', (W*2, H*2), (0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((x0*2, y0*2, (x0+CW)*2, (y0+CH)*2), radius=70, fill=(255,253,249,235), outline=col+(255,), width=5)
        im.alpha_composite(L.resize((W, H), Image.LANCZOS)); d = ImageDraw.Draw(im); cx = x0+CW/2
        fk = F('NotoSansCJK-Black.ttc', 52); w = d.textlength(name, font=fk); d.text((cx-w/2, y0+36), name, font=fk, fill=col)
        fs = F('NotoSansCJK-Bold.ttc', 28); w = d.textlength(sub, font=fs); d.text((cx-w/2, y0+108), sub, font=fs, fill=CACAO)
        slots.append((g, cx, y0+165)); ry = y0+600; x = x0+75
        for i, (zz, yr) in enumerate(items):
            d.ellipse((x, ry+4, x+46, ry+50), fill=col); n = str(i+1); fn = F('NotoSansCJK-Black.ttc', 30); nw = d.textlength(n, font=fn); d.text((x+23-nw/2, ry+3), n, font=fn, fill=(255,255,255))
            fz = F('NotoSansCJK-Black.ttc', 40); d.text((x+62, ry-2), zz, font=fz, fill=CACAO); zw = d.textlength(zz, font=fz)
            d.text((x+62+zw+10, ry+8), yr, font=F('NotoSansCJK-Bold.ttc', 29), fill=DAH); ry += RS
    ctext(d, y0+CH+40, '자세한 내용은 캡션에 ↓', F('NotoSansCJK-Bold.ttc', 38), CACAO)
    G = []
    for g, cx, y in slots:
        gi = Image.open(os.path.join(A, 'reel', g)); fr = [(x.convert('RGBA'), x.info.get('duration', 200)) for x in ImageSequence.Iterator(gi)]
        bb = [f.getbbox() for f, _ in fr]; U = (min(b[0] for b in bb), min(b[1] for b in bb), max(b[2] for b in bb), max(b[3] for b in bb))
        sc = 400/(U[3]-U[1]); w = int((U[2]-U[0])*sc)
        G.append(([f.crop(U).resize((w, 400), Image.LANCZOS) for f, _ in fr], [dd for _, dd in fr], int(cx-w/2), y))
    def idx(durs, ms):
        ms %= sum(durs)
        for i, dd in enumerate(durs):
            if ms < dd: return i
            ms -= dd
        return 0
    FPS, DUR = 30, 10; cache = {}
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-i',os.path.join(A,'reel','bgm_bright.wav'),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',os.path.join(out,'reel.mp4')], stdin=subprocess.PIPE)
    for k in range(FPS*DUR):
        key = tuple(idx(dd, k*1000/FPS) for _, dd, _, _ in G)
        if key not in cache:
            fr = im.copy()
            for (frs, _, x, y), i in zip(G, key): fr.alpha_composite(frs[i], (x, y))
            b = io.BytesIO(); fr.convert('RGB').save(b, 'JPEG', quality=92); cache[key] = b.getvalue()
            if k == 0: fr.convert('RGB').save(os.path.join(out, 'cover.jpg'), quality=92)
        p.stdin.write(cache[key])
    p.stdin.close(); p.wait(); print('OK')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
