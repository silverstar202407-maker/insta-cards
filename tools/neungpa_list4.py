"""능파명리 4~5행 해설형 카드 (레퍼런스: y2627 「쥐띠 2026년이 힘들었던 이유 / 2027년은 어떤 해가 될까」)
사용: python3 neungpa_list4.py data.json OUTDIR  -> OUTDIR/01..N.jpg (+ 마지막 장 광고)
data.json = {"pal":"blue|purple|...","ad":"A|B|C",
 "pages":[{"kicker":"작은 윗줄(선택)","t1":"검정 제목 앞부분","t2":"강조색 뒷부분","lead":"요약 박스 (<em>강조</em> 가능)",
           "hint":"활용|위로|주의 (pill 이름)",
           "rows":[{"badge":"安","sub":"(배지 아래 작은 글, 선택)","tag":"(헤드 앞 진한 pill, 선택)","h":"헤드","b":"본문 2줄","u":"pill 뒤 한 줄"}]}]}
"""
import sys, json, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neungpa_footer import foot
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get('NM_CSS', 'file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css')
PAL = {'blue':('#4a5fa6','#2c3d7a','#eef1f9'), 'purple':('#6f5aa8','#4a3684','#f2eff9'), 'teal':('#3d8b8d','#1f5f61','#ecf5f5'),
       'gold':('#a8873e','#7a5c1c','#f8f3e6'), 'pink':('#c25678','#8c2f52','#fbf0f4'), 'green':('#4f8a5b','#2f5e38','#eef5ef'),
       'wine':('#9a4256','#6e2438','#f8eef1'), 'navy':('#34507f','#1f3560','#edf1f8')}
WINE = '#a33a4c'
def grid(p, P):
    L, D, BG = P
    css = f"""body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#222}}
.w{{position:absolute;left:22px;right:22px;top:22px;bottom:22px;border-top:6px solid {L};border-bottom:6px solid {L};display:flex;flex-direction:column}}
.lb{{text-align:center;font-size:29px;font-weight:800;letter-spacing:8px;color:{L};margin-top:14px}}
.kk{{text-align:center;font-size:27px;font-weight:700;color:#777;margin-top:6px}}
.tt{{text-align:center;font-size:66px;font-weight:800;letter-spacing:-1.5px;white-space:nowrap;margin:0 10px}}.tt em{{font-style:normal;color:{D}}}
.lg{{display:flex;justify-content:center;gap:34px;font-size:27px;font-weight:800;margin:12px 0 16px}}.lg i{{display:inline-block;width:26px;height:26px;border-radius:6px;vertical-align:-4px;margin-right:8px}}
.g{{flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr);gap:18px 16px;padding:6px 18px 18px}}
.m{{border-radius:14px;display:flex;flex-direction:column;overflow:hidden;background:#fff;box-shadow:0 3px 0 #e6e4ec,0 0 0 2px #ebe9f0;position:relative}}
.m .hd{{height:56px;flex:none;background:#efeef3;color:#555;display:flex;align-items:center;justify-content:center;font-size:33px;font-weight:800;position:relative}}
.m .hd:before,.m .hd:after{{content:'';position:absolute;top:-7px;width:12px;height:22px;border-radius:6px;background:#fff;box-shadow:0 0 0 2px #d8d6de}}
.m .hd:before{{left:34px}}.m .hd:after{{right:34px}}
.m .bd2{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.m b{{font-family:'Noto Serif CJK KR','Nanum Myeongjo';font-size:62px;font-weight:900;line-height:1;color:#b9b7c2}}
.m s{{text-decoration:none;font-size:22px;font-weight:700;color:#999;margin-top:2px;letter-spacing:2px}}
.m p{{margin:6px 0 0;font-size:26px;font-weight:800;white-space:nowrap;color:#555}}
.m.good{{background:{BG};box-shadow:0 3px 0 {L}55,0 0 0 2px {L}}}.m.good .hd{{background:{L};color:#fff}}.m.good b{{color:{D}}}.m.good p{{color:{D}}}.m.good s{{color:{L}}}
.m.bad{{background:#fbf1f3;box-shadow:0 3px 0 {WINE}44,0 0 0 2px {WINE}}}.m.bad .hd{{background:{WINE};color:#fff}}.m.bad b{{color:{WINE}}}.m.bad p{{color:{WINE}}}.m.bad s{{color:{WINE}}}
.m u{{position:absolute;top:66px;right:12px;text-decoration:none;font-size:30px;line-height:1}}
.m.good u{{color:#e0b43c}}.m.bad u{{color:{WINE}}}"""
    cells = ''
    for c in p['months']:
        st = c.get('st', ''); lab = {'good': '★', 'bad': '!'}.get(st, '')
        gz = c['gz'].replace('月', '')
        cells += (f'<div class="m {st}"><div class="hd">{c["m"]}</div><div class="bd2">' + (f'<u>{lab}</u>' if lab else '')
                  + f'<b>{gz[-1]}</b><s>{gz}月</s><p>{c["kw"]}</p></div></div>')
    kk = f'<div class="kk">{p["kicker"]}</div>' if p.get('kicker') else ''
    return (f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>{css}</style></head><body><div class="w">'
            f'<div class="lb">능파명리</div>{kk}<div class="tt">{p["t1"]} <em>{p["t2"]}</em></div>'
            f'<div class="lg"><span><i style="background:{L}"></i>★ 행운의 달</span><span><i style="background:{WINE}"></i>조심할 달</span><span><i style="background:#efeef3;box-shadow:0 0 0 2px #d8d6de inset"></i>보통</span></div>'
            f'<div class="g">{cells}</div>{foot(L)}</div></body></html>')
def page(p, P, k):
    if p.get('months'): return grid(p, P)
    L, D, BG = P
    sub = any(r.get('sub') for r in p['rows'])
    css = f"""body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#222}}
.w{{position:absolute;left:22px;right:22px;top:22px;bottom:22px;border-top:6px solid {L};border-bottom:6px solid {L};display:flex;flex-direction:column}}
.lb{{text-align:center;font-size:29px;font-weight:800;letter-spacing:8px;color:{L};margin-top:14px}}
.kk{{text-align:center;font-size:27px;font-weight:700;color:#777;margin-top:6px}}
.tt{{text-align:center;font-size:66px;font-weight:800;letter-spacing:-1.5px;white-space:nowrap;overflow:hidden;margin:0 10px}}.tt em{{font-style:normal;color:{D}}}
.ld{{word-break:keep-all;margin:10px 18px 12px;background:{BG};border-left:7px solid {L};padding:12px 20px;font-size:27px;font-weight:700;line-height:1.5}}.ld em{{font-style:normal;color:{D}}}
.tb{{flex:1;display:flex;flex-direction:column;border-top:2px solid #e3e3e8}}
.r{{flex:1;display:flex;align-items:center;border-bottom:2px solid #e3e3e8}}.r:last-child{{border-bottom:0}}.r:nth-child(even){{background:{BG}}}
.lf{{width:168px;flex:none;display:flex;flex-direction:column;align-items:center}}
.bd{{width:112px;height:112px;border-radius:50%;background:{L};color:#fff;display:flex;align-items:center;justify-content:center;font-family:'Noto Serif CJK KR','Nanum Myeongjo';font-weight:900;line-height:1;white-space:nowrap}}
.sb{{font-size:25px;font-weight:700;color:{D};margin-top:8px;white-space:nowrap}}
.c{{flex:1;min-width:0;padding-right:20px}}
.h{{font-size:41px;font-weight:800;white-space:nowrap;overflow:hidden;letter-spacing:-1px}}.h .tg{{display:inline-block;background:{D};color:#fff;font-size:25px;padding:3px 12px;border-radius:5px;vertical-align:7px;margin-right:12px;letter-spacing:0}}
.b{{font-size:30px;font-weight:700;line-height:1.45;margin:6px 0 6px;letter-spacing:-.5px;word-break:keep-all}}.b em{{font-style:normal;font-weight:800}}
.u{{font-size:28px;font-weight:800;color:{D};white-space:nowrap;overflow:hidden}}.u span{{display:inline-block;border:2px solid {D};border-radius:20px;font-size:22px;padding:0 9px;margin-right:9px;vertical-align:3px}}"""
    if len(p['rows']) >= 5:  # 5행: 제목 잘림 방지, 행 간격 조정
        css += ".tt,.lb,.kk,.ld{flex:none}.kk{margin-top:2px}.lb{margin-top:10px}.tt{line-height:1.2}.ld{margin:6px 18px 10px;padding:9px 20px}.h{font-size:39px;line-height:1.15}.b{line-height:1.34;margin:3px 0 4px}.u{line-height:1.25}"
    js = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('.bd').forEach(e=>{const n=e.textContent.length;e.style.fontSize=(n<=1?70:n==2?44:36)+'px'});document.querySelectorAll('.tt,.h,.u').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>16){s-=1;e.style.fontSize=s+'px'}});document.querySelectorAll('.b').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.getClientRects().length&&e.scrollHeight>s*1.45*2+4&&s>18){s-=1;e.style.fontSize=s+'px'}})})</script>"""
    rows = ''
    for r in p['rows']:
        tg = f'<span class="tg">{r["tag"]}</span>' if r.get('tag') else ''
        sb = f'<div class="sb">{r["sub"]}</div>' if r.get('sub') else ''
        rows += (f'<div class="r"><div class="lf"><div class="bd">{r["badge"]}</div>{sb}</div><div class="c"><div class="h">{tg}{r["h"]}</div>'
                 f'<div class="b">{r["b"]}</div><div class="u"><span>{p.get("hint","활용")}</span>{r["u"]}</div></div></div>')
    kk = f'<div class="kk">{p["kicker"]}</div>' if p.get('kicker') else ''
    return (f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>{css}</style></head><body><div class="w">'
            f'<div class="lb">능파명리</div>{kk}<div class="tt">{p["t1"]} <em>{p["t2"]}</em></div><div class="ld">{p["lead"]}</div>'
            f'<div class="tb">{rows}</div>{foot(L)}</div>{js}</body></html>')
async def render(d, out):
    from playwright.async_api import async_playwright
    os.makedirs(out, exist_ok=True); P = PAL[d.get('pal', 'blue')]; n = len(d['pages'])
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width': 1080, 'height': 1350})
        for k, p in enumerate(d['pages'], 1):
            fn = os.path.abspath(f'{out}/p{k}.html'); open(fn, 'w').write(page(p, P, k))
            await pg.goto('file://'+fn); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{out}/{k:02d}.png')
        await br.close()
    sys.path.insert(0, os.path.join(HERE, '..', 'neungpa-extra', '_ads'))
    from recolor import recolor, point_color
    from PIL import Image
    sys.path.insert(0, HERE)
    if d.get('ad') == 'D':
        import neungpa_ad_cal
        await neungpa_ad_cal.main(P[0], f'{out}/{n+1:02d}.jpg')
    else:
        recolor(point_color(f'{out}/01.png'), f'{out}/{n+1:02d}.png', os.path.join(HERE, '..', 'neungpa-extra', '_ads', f'ad{d.get("ad","A")}.png'))
    for k in range(1, n+2 if d.get('ad')!='D' else n+1): Image.open(f'{out}/{k:02d}.png').convert('RGB').save(f'{out}/{k:02d}.jpg', quality=93)
if __name__ == '__main__':
    asyncio.run(render(json.load(open(sys.argv[1])), sys.argv[2]))
