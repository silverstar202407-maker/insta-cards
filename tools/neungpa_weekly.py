"""능파명리 주간 띠별 운세 고정 양식 (레퍼런스: 12월 첫째 주 띠별 운세/재물운, week12a 등)
사용: python3 neungpa_weekly.py data.json OUTDIR   -> OUTDIR/01~05.jpg
data.json = {"week":"12월 둘째 주","kind":"운세","range":"12월 7일(월) ~ 13일(일), 경자월(庚子月)",
  "pal":"blue|pink|gold|teal|purple|...", "ad":"A|B|C",
  "rows":[{"z":"子","star":4,"h":"헤드라인.","d":"~하고, ~엔 ~라."(두 줄이면 ["줄1","줄2"]),"good":"12일(토) 申子합","bad":"7일(월) 子卯형",
           "ys":[생년 4줄]} x12 (子~亥 순)]}
1,2장: 띠별(별점+헤드라인, 한 줄, 좋은 날/조심)  3,4장: 생년별(형광펜)  5장: 광고(포인트색 재색칠)
"""
import sys, json, os, asyncio, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neungpa_footer import foot
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get('NM_CSS', 'file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css')
COL = {'子':'#7b74ad','丑':'#55467a','寅':'#4f8f84','卯':'#86a8d2','辰':'#c9a540','巳':'#5a6d92','午':'#c9583d','未':'#3c4675','申':'#8a6cb0','酉':'#dcb84a','戌':'#3d4a82','亥':'#7f3d5c'}
NM = {'子':'쥐띠','丑':'소띠','寅':'호랑이띠','卯':'토끼띠','辰':'용띠','巳':'뱀띠','午':'말띠','未':'양띠','申':'원숭이띠','酉':'닭띠','戌':'개띠','亥':'돼지띠'}
YR = {'子':'60 72 84 96','丑':'61 73 85 97','寅':'62 74 86 98','卯':'63 75 87 99','辰':'64 76 88 00','巳':'65 77 89 01',
      '午':'66 78 90 02','未':'67 79 91 03','申':'68 80 92 04','酉':'69 81 93 05','戌':'70 82 94 06','亥':'71 83 95 07'}
# (라인/포인트, 진한 강조, 연한 칸, 구분선)
PAL = {'blue':('#4a6fa6','#2c3f6b','#eef2f9','#d6deeb'), 'pink':('#c25678','#8c2f52','#fbf0f4','#efd2dc'),
       'gold':('#a8873e','#7a5c1c','#f8f3e6','#e8dcc0'), 'teal':('#3d8b8d','#1f5f61','#ecf5f5','#cfe3e3'),
       'purple':('#7c5fb1','#4f3784','#f3effa','#ddd3ee'), 'green':('#5b8a4e','#355e2b','#eff5ec','#d5e4cf')}
PART = ('이','가','은','는','을','를','의','에','와','과','도','로')
def mk(t):
    w = t.split(' '); k = max(1, math.ceil(len(w)*0.45))
    a, b = ' '.join(w[:k]), ' '.join(w[k:])
    if len(a) > 2 and a[-1] in PART: a, b = a[:-1], a[-1] + (' '+b if b else '')
    elif b: b = ' '+b
    return f'<span class="mk">{a}</span>{b}'
def page(d, P, body, t2, half):
    L, D, BG, LN = P
    css = f"""body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#222}}
.w{{position:absolute;left:22px;right:22px;top:22px;bottom:22px;border-top:6px solid {L};border-bottom:6px solid {L};display:flex;flex-direction:column}}
.lb{{text-align:center;font-size:29px;font-weight:800;letter-spacing:8px;color:{L};margin-top:14px}}
.tt{{text-align:center;font-size:66px;font-weight:800;letter-spacing:-1px;margin-top:2px;white-space:nowrap}}.tt em{{font-style:normal;color:{D}}}
.sb{{align-self:center;border:2px solid {D};border-radius:40px;padding:6px 26px;font-size:26px;font-weight:700;margin:10px 0 12px;color:#333}}
.tb{{flex:1;min-height:0;display:flex;flex-direction:column;border-top:2px solid {LN}}}
.r{{flex:1;display:flex;align-items:center;border-bottom:2px solid {LN}}}.r:last-child{{border-bottom:0}}.r:nth-child(even){{background:{BG}}}
.bd{{width:126px;height:126px;flex:none;margin:0 22px 0 24px;border-radius:50%;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1;box-shadow:0 0 0 4px rgba(255,255,255,.55) inset,0 0 0 3px {LN}}}
.bd b{{font-family:'Noto Serif CJK KR','Nanum Myeongjo';font-size:66px;font-weight:900}}.bd span{{font-size:21px;font-weight:800;margin-top:4px}}
.c{{flex:1;min-width:0;padding-right:16px}}
.h{{font-size:42px;font-weight:800;color:{D};white-space:nowrap;overflow:hidden;letter-spacing:-.5px}}.h i{{font-style:normal;font-size:27px;letter-spacing:1px;margin-right:12px;vertical-align:5px}}.h i u{{text-decoration:none;color:{LN}}}
.d{{font-size:33px;font-weight:700;margin:8px 0 8px;white-space:nowrap;overflow:hidden;letter-spacing:-.5px}}
.two .h{{font-size:39px;line-height:1.1}}.two .t{{font-size:25px;line-height:1.36;margin-top:1px}}.two .t .p{{font-size:21px;line-height:30px;padding:0 11px;vertical-align:1px}}.dd{{margin:3px 0 4px}}.d2{{font-size:30px;font-weight:700;line-height:1.2;white-space:nowrap;overflow:hidden;letter-spacing:-.8px}}
.t{{font-size:27px;font-weight:800;white-space:nowrap;overflow:hidden}}.t .p{{display:inline-block;color:#fff;padding:1px 12px;border-radius:4px;margin-right:9px;font-size:24px}}
.g{{color:#2e7a55;margin-right:14px}}.g .p{{background:#2e7a55}}.x{{color:#9a3040}}.x .p{{background:#8f2f3d}}
.y{{font-size:33px;font-weight:700;line-height:1.16;white-space:nowrap;overflow:hidden;letter-spacing:-.5px}}.y b{{color:{D};margin-right:14px}}
.mk{{background:linear-gradient(transparent 58%,{LN} 58%)}}"""
    js = """<script>document.fonts.ready.then(()=>document.querySelectorAll('.tt,.h,.d,.d2,.t,.y').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>16){s-=1;e.style.fontSize=s+'px'}}))</script>"""
    return (f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>{css}</style></head><body><div class="w">'
            f'<div class="lb">능파명리</div><div class="tt">{d["week"]} <em>{t2}</em></div><div class="sb">{d["range"]} {half}/2</div>'
            f'<div class="tb">{body}</div>{foot(L)}</div>{js}</body></html>')
def badge(z): return f'<div class="bd" style="background:{COL[z]}"><b>{z}</b><span>{NM[z]}</span></div>'
def build(d):
    P = PAL[d.get('pal', 'blue')]; out = []
    for half in (0, 1):
        b = ''
        for r in d['rows'][half*6:half*6+6]:
            st = '★'*r['star'] + f'<u>{"★"*(5-r["star"])}</u>'
            b += (f'<div class="r">{badge(r["z"])}<div class="c{"" if isinstance(r["d"], str) else " two"}"><div class="h"><i>{st}</i>{r["h"]}</div>' + (f'<div class="d">{r["d"]}</div>' if isinstance(r["d"], str) else '<div class="dd">' + ''.join(f'<div class="d2">{x}</div>' for x in r["d"]) + '</div>') +
                  f'<div class="t"><span class="g"><span class="p">좋은 날</span>{r["good"]}</span><span class="x"><span class="p">조심</span>{r["bad"]}</span></div></div></div>')
        out.append(page(d, P, b, f'띠별 {d["kind"]}', half+1))
    for half in (0, 1):
        b = ''
        for r in d['rows'][half*6:half*6+6]:
            b += f'<div class="r">{badge(r["z"])}<div class="c">' + ''.join(f'<div class="y"><b>{y}년생</b>{mk(t)}</div>' for y, t in zip(YR[r["z"]].split(), r['ys'])) + '</div></div>'
        out.append(page(d, P, b, f'생년별 {d["kind"]}', half+1))
    return out
async def render(d, out):
    from playwright.async_api import async_playwright
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width': 1080, 'height': 1350})
        for k, h in enumerate(build(d)):
            fn = os.path.abspath(f'{out}/p{k+1}.html'); open(fn, 'w').write(h)
            await pg.goto('file://'+fn); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{out}/0{k+1}.png')
        await br.close()
    sys.path.insert(0, os.path.join(HERE, '..', 'neungpa-extra', '_ads'))
    from recolor import recolor, point_color
    from PIL import Image
    recolor(point_color(f'{out}/01.png'), f'{out}/05.png', os.path.join(HERE, '..', 'neungpa-extra', '_ads', f'ad{d.get("ad","A")}.png'))
    for k in range(1, 6): Image.open(f'{out}/0{k}.png').convert('RGB').save(f'{out}/0{k}.jpg', quality=93)
if __name__ == '__main__':
    asyncio.run(render(json.load(open(sys.argv[1])), sys.argv[2]))
