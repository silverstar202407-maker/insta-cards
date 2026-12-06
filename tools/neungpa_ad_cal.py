"""능파명리 광고 D: 나의 열두 달 운세달력 (신년운세 19,900원)
사용: python3 neungpa_ad_cal.py '#포인트색' OUT.jpg   (포인트색으로 어두운 배경을 만든다)"""
import sys, os, colorsys, asyncio
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get('NM_CSS', 'file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css')
SHOT = os.path.join(HERE, '..', 'neungpa-extra', '_ads', 'cal_shot.jpg')
def dark(hexc, l):
    r, g, b = (int(hexc[i:i+2], 16)/255 for i in (1, 3, 5)); h, _, s = colorsys.rgb_to_hls(r, g, b)
    return '#%02x%02x%02x' % tuple(round(c*255) for c in colorsys.hls_to_rgb(h, l, min(s, .45)))
def html(acc):
    bg1, bg2 = dark(acc, .17), dark(acc, .09); G = '#d4b16f'
    return f"""<html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>
body{{margin:0;width:1080px;height:1350px;font-family:'Nanum Myeongjo';color:#fff;background:radial-gradient(ellipse at 50% 55%,{bg1} 0%,{bg2} 75%);overflow:hidden}}
.ln{{position:absolute;left:0;right:0;height:3px;background:{G}}}.ln2{{position:absolute;left:0;right:0;height:1px;background:{G};opacity:.6}}
.w{{position:absolute;top:50px;left:0;right:0;display:flex;flex-direction:column;align-items:center}}
.pill{{border:2px solid {G};color:{G};border-radius:30px;padding:6px 30px;font-size:26px;font-weight:800;letter-spacing:6px}}
.kk{{margin-top:16px;font-size:28px;font-weight:700;color:#e9dfc8}}.kk b{{color:{G}}}
.t1{{margin-top:8px;font-size:58px;font-weight:800;letter-spacing:-1px;line-height:1.15}}.t2{{font-size:64px;font-weight:800;color:{G};letter-spacing:-1px;line-height:1.2}}
.sb{{margin-top:8px;font-size:27px;font-weight:700;color:#ddd5e6}}
.card{{margin-top:22px;width:690px;background:#fbf8f1;border-radius:20px;padding:16px 18px 14px;box-shadow:0 18px 40px rgba(0,0,0,.45);transform:rotate(-1.2deg);position:relative}}
.card .hd{{display:flex;justify-content:space-between;align-items:center;color:#5a4a3a;font-size:25px;font-weight:800;padding:0 6px 10px;border-bottom:1px solid #e6dfcf;margin-bottom:10px}}
.card .hd span{{background:{acc};color:#fff;font-size:20px;padding:3px 12px;border-radius:14px}}
.card img{{width:100%;display:block;border-radius:6px}}
.pr{{margin-top:24px;display:flex;align-items:center;gap:18px}}.pr .a{{font-size:30px;font-weight:800;color:#e9dfc8}}.pr .b{{font-size:50px;font-weight:800;color:{G}}}
.bt{{margin-top:14px;width:720px;height:84px;border-radius:46px;background:linear-gradient({G},#c49c55);color:#2a2116;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;box-shadow:0 6px 18px rgba(0,0,0,.35)}}
.ft{{margin-top:16px;font-size:25px;font-weight:700;color:{G}}}
</style></head><body><div class="ln" style="top:18px"></div><div class="ln2" style="top:27px"></div>
<div class="w"><div class="pill">능파명리</div>
<div class="kk"><b>2027 丁未年</b> 신년운세</div>
<div class="t1">나의 사주팔자로 본</div><div class="t2">열두 달 운세달력</div>
<div class="sb">2027년, 나에게 좋은 날과 조심할 날이 궁금하다면?</div>
<div class="card"><div class="hd">나의 운세달력 · 12월<span>좋은 날 5일</span></div><img src="file://{os.path.abspath(SHOT)}"></div>
<div class="pr"><span class="a">2027 신년운세</span><span class="b">19,900원</span></div>
<div class="bt">내 운세달력 받아보기 →</div>
<div class="ft">프로필 링크를 클릭해 주세요 · wave-saju.netlify.app</div></div>
<div class="ln2" style="bottom:27px"></div><div class="ln" style="bottom:18px"></div></body></html>"""
async def main(acc, out):
    from playwright.async_api import async_playwright
    fn = os.path.abspath(out + '.html'); open(fn, 'w').write(html(acc))
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.goto('file://'+fn); await pg.wait_for_timeout(1500)
        await pg.screenshot(path=out.rsplit('.', 1)[0]+'.png'); await br.close()
    from PIL import Image
    Image.open(out.rsplit('.', 1)[0]+'.png').convert('RGB').save(out, quality=93)
if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2]))
