"""능파명리 일주별 2027 운세 - 디자인B (먹색 바탕, 금빛 선, 둥근 카드, 2장). 사용: python3 neungpa_ilju2.py data.json OUTDIR"""
import sys, json, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neungpa_footer import foot
from neungpa_weekly import PAL, FONT, mk
from neungpa_ilju import EL
GOLD = '#d8b768'
def st(n): return '★'*n + f'<u>{"★"*(5-n)}</u>'
def shell(L, body, title, sub, P3):
    D, BG, LN = P3
    css = f"""body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#222}}
.w{{position:absolute;left:22px;right:22px;top:22px;bottom:22px;border-top:6px solid {L};border-bottom:6px solid {L};display:flex;flex-direction:column}}
.lb{{text-align:center;font-size:29px;font-weight:800;letter-spacing:8px;color:{L};margin-top:14px}}
.tt{{text-align:center;font-size:62px;font-weight:800;letter-spacing:-1px;margin-top:2px;white-space:nowrap}}.tt em{{font-style:normal;color:{D}}}
.sb{{align-self:center;border:2px solid {D};border-radius:40px;padding:6px 26px;font-size:26px;font-weight:700;margin:10px 0 12px;color:#333}}
.bd{{flex:1;min-height:0;display:flex;flex-direction:column;gap:0;padding:0}}.bd>:not(.card):not(.g){{margin:4px 22px}}
.card{{flex:1;display:flex;flex-direction:column;justify-content:center;border-bottom:2px solid {LN};padding:6px 28px}}.card:last-child{{border-bottom:0}}.card:nth-last-child(4),.card:nth-last-child(2){{background:{BG}}}
.ch{{align-self:flex-start;background:{D};color:#fff;font-size:24px;font-weight:800;padding:1px 16px;border-radius:30px;margin-bottom:2px}}
.l{{font-size:34px;font-weight:700;line-height:1.36;white-space:nowrap;overflow:hidden;letter-spacing:-.5px}}
.mk{{background:linear-gradient(transparent 58%,{LN} 58%)}}
u{{text-decoration:none;color:#d9d3e6;opacity:.7}}
.seal{{width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:'Noto Serif CJK KR','Nanum Myeongjo';font-size:54px;font-weight:900;color:#fff}}
.rt{{display:flex;gap:10px;justify-content:center}}.rt div{{background:{BG};border:2px solid {LN};border-radius:30px;padding:4px 18px;font-size:27px;font-weight:800;white-space:nowrap}}.rt span{{color:{L};margin-left:8px;letter-spacing:1px}}
.g{{flex:1;min-height:0;display:grid;grid-template-columns:1fr;grid-auto-rows:1fr;gap:0}}
.t{{padding:8px 22px;display:flex;flex-direction:column;justify-content:center;border-bottom:2px solid {LN}}}.t:nth-child(odd){{border-right:2px solid {LN}}}.t:nth-child(4n+3),.t:nth-child(4n+4){{background:{BG}}}
.t h4{{margin:0;font-size:27px;font-weight:800;color:{D};display:flex;justify-content:space-between;align-items:baseline}}.t h4 i{{font-style:normal;font-size:19px;color:#666;margin-left:6px}}.t h4 s{{text-decoration:none;font-size:20px;color:{L};letter-spacing:1px}}
.t p{{margin:2px 0 0;font-size:28px;font-weight:700;line-height:1.28;letter-spacing:-.5px}}
.m{{display:flex;align-items:center;border-bottom:2px solid {LN};padding:0 24px}}.m:nth-child(even){{background:{BG}}}
.mb{{width:130px;flex:none;font-size:27px;font-weight:800;color:{D};line-height:1.15}}.mb i{{display:block;font-style:normal;font-size:19px;font-weight:700;color:#666}}
.ms{{width:125px;flex:none;font-size:22px;color:{L};letter-spacing:1px}}.mt{{flex:1;font-size:34px;font-weight:700;white-space:nowrap;overflow:hidden;letter-spacing:-.5px}}
.kv{{font-size:30px;font-weight:700;line-height:1.45;white-space:nowrap}}.kv b{{color:{D};margin-right:12px}}"""
    js = "<script>document.fonts.ready.then(()=>document.querySelectorAll('.tt,.l,.kv').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>16){s-=1;e.style.fontSize=s+'px'}}))</script>"
    return (f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>{css}</style></head><body><div class="w">'
            f'<div class="lb">능파명리</div><div class="tt">{title}</div><div class="sb">{sub}</div><div class="bd">{body}</div>{foot(L)}</div>{js}</body></html>')
def build(d):
    P = PAL[d.get('pal','green')]; L = P[0]; nm = d['name']; a, b = d['hj']; t = d['tips']
    ls = lambda xs: ''.join(f'<div class="l">{mk(x)}</div>' for x in xs[:3])
    rt = ''.join(f'<div>{k}<span>{st(v)}</span></div>' for k, v in d['rating'].items())
    p1 = (f'<div style="display:flex;justify-content:center;align-items:center;gap:16px"><div class="seal" style="background:{EL[a]}">{a}</div><div class="seal" style="background:{EL[b]}">{b}</div></div>'
          f'<div style="text-align:center;font-size:27px;font-weight:700;color:#444">{d["nap"]}</div><div class="rt">{rt}</div>'
          f'<div class="card"><div class="ch">총운</div>{ls(d["core"])}</div>'
          + ''.join(f'<div class="card"><div class="ch">{k}</div>{ls(d[key])}</div>' for k, key in (('재물운','money'),('연애운','love'),('직장운','work'))))
    tl = ''.join(f'<div class="m"><div class="mb">{m[0]}<i>{m[1]}</i></div><div class="ms">{st(m[2])}</div><div class="mt">{mk(m[3])}</div></div>' for m in d['months'])
    p2 = (f'<div class="g">{tl}</div><div class="card" style="flex:none;padding:8px 28px;border-top:2px solid {P[3]}">'
          f'<div class="kv"><b>행운</b>{t["color"]} · {t["dir"]} · {t["num"]}</div><div class="kv"><b>조심</b>{t["care"][0]}</div><div class="kv"><b>개운</b>{t["close"]}</div></div>')
    return [shell(L,p1,f'2027년 <em>{nm}</em> 운세',d['sub'],(P[1],P[2],P[3])), shell(L,p2,f'2027년 <em>{nm}</em> 월별',d['sub2'],(P[1],P[2],P[3]))]
async def render(d, out):
    from playwright.async_api import async_playwright
    from PIL import Image
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width':1080,'height':1350})
        bl = build(d)
        for k,h in enumerate(bl):
            fn = os.path.abspath(f'{out}/p{k+1}.html'); open(fn,'w').write(h)
            await pg.goto('file://'+fn); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{out}/0{k+1}.png')
        await br.close()
    for k in range(1,len(bl)+1): Image.open(f'{out}/0{k}.png').convert('RGB').save(f'{out}/0{k}.jpg', quality=93)
if __name__ == '__main__':
    asyncio.run(render(json.load(open(sys.argv[1])), sys.argv[2]))
