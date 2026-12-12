"""능파명리 일주별 2027년 운세 (4장: 총운 / 월별 / 분야별 / 개운법). 사용: python3 neungpa_ilju.py data.json OUTDIR -> 01~04.jpg"""
import sys, json, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neungpa_footer import foot
from neungpa_weekly import PAL, FONT, mk
EL = {'甲':'#5b8a4e','乙':'#5b8a4e','丙':'#c9583d','丁':'#c9583d','戊':'#c9a540','己':'#c9a540','庚':'#8a8f99','辛':'#8a8f99','壬':'#3d4a82','癸':'#3d4a82',
      '子':'#3d4a82','丑':'#c9a540','寅':'#5b8a4e','卯':'#5b8a4e','辰':'#c9a540','巳':'#c9583d','午':'#c9583d','未':'#c9a540','申':'#8a8f99','酉':'#8a8f99','戌':'#c9a540','亥':'#3d4a82'}
def st(n): return '★'*n + f'<u>{"★"*(5-n)}</u>'
def page(d, P, title, sub, body):
    L, D, BG, LN = P
    css = f"""body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#222}}
.w{{position:absolute;left:22px;right:22px;top:22px;bottom:22px;border-top:6px solid {L};border-bottom:6px solid {L};display:flex;flex-direction:column}}
.lb{{text-align:center;font-size:29px;font-weight:800;letter-spacing:8px;color:{L};margin-top:14px}}
.tt{{flex:none;text-align:center;font-size:62px;font-weight:800;letter-spacing:-1px;margin-top:2px;white-space:nowrap}}.tt em{{font-style:normal;color:{D}}}
.sb{{align-self:center;border:2px solid {D};border-radius:40px;padding:6px 26px;font-size:26px;font-weight:700;margin:10px 0 12px;color:#333}}
.tb{{flex:1;min-height:0;display:flex;flex-direction:column;border-top:2px solid {LN}}}
.mk{{background:linear-gradient(transparent 58%,{LN} 58%)}}
u{{text-decoration:none;color:#d9d3e6;opacity:.7}}
.bx{{flex:1;border-bottom:2px solid {LN};padding:12px 28px;display:flex;flex-direction:column;justify-content:center}}.bx:nth-child(even){{background:{BG}}}.bx:last-child{{border-bottom:0}}
.ch{{align-self:flex-start;background:{D};color:#fff;font-size:27px;font-weight:800;padding:2px 18px;border-radius:30px;margin-bottom:8px}}
.l{{font-size:41px;font-weight:700;line-height:1.42;white-space:nowrap;overflow:hidden;letter-spacing:-.5px}}
.m{{flex:1;display:flex;align-items:center;border-bottom:2px solid {LN};padding:0 24px}}.m:nth-child(even){{background:{BG}}}.m:last-child{{border-bottom:0}}
.mb{{width:150px;flex:none;font-size:30px;font-weight:800;color:{D};line-height:1.15}}.mb i{{display:block;font-style:normal;font-size:22px;font-weight:700;color:#666}}
.ms{{width:140px;flex:none;font-size:25px;color:{L};letter-spacing:1px}}
.mt{{flex:1;font-size:33px;font-weight:700;white-space:nowrap;overflow:hidden;letter-spacing:-.5px}}
.hd{{display:flex;align-items:center;justify-content:center;gap:26px;padding:14px 0 6px}}
.cc{{width:170px;height:170px;border-radius:50%;color:#fff;display:flex;align-items:center;justify-content:center;font-family:'Noto Serif CJK KR','Nanum Myeongjo';font-size:108px;font-weight:900;box-shadow:0 0 0 5px rgba(255,255,255,.6) inset}}
.nt{{text-align:center;font-size:33px;font-weight:700;color:{D};padding-bottom:8px}}
.rt{{display:grid;grid-template-columns:1fr 1fr;gap:6px 28px;padding:6px 36px 12px}}.rt div{{font-size:36px;font-weight:800;color:#333}}.rt span{{color:{L};letter-spacing:1px;margin-left:10px}}
.kv{{font-size:40px;font-weight:700;line-height:1.5;white-space:nowrap}}.kv b{{color:{D};margin-right:12px}}"""
    js = """<script>document.fonts.ready.then(()=>document.querySelectorAll('.tt,.l,.mt,.kv,.bx>div:only-child').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>16){s-=1;e.style.fontSize=s+'px'}}))</script>"""
    return (f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>{css}</style></head><body><div class="w">'
            f'<div class="lb">능파명리</div><div class="tt">{title}</div><div class="sb">{sub}</div>'
            f'<div class="tb">{body}</div>{foot(L)}</div>{js}</body></html>')
def build(d):
    P = PAL[d.get('pal', 'green')]; nm = d['name']; a, b = d['hj']
    ls = lambda xs: ''.join(f'<div class="l">{mk(x)}</div>' for x in xs)
    rt = ''.join(f'<div>{k}<span>{st(v)}</span></div>' for k, v in d['rating'].items())
    p1 = (f'<div class="hd"><div class="cc" style="background:{EL[a]}">{a}</div><div class="cc" style="background:{EL[b]}">{b}</div></div>'
          f'<div class="nt">{d["nap"]}</div><div class="rt">{rt}</div><div class="bx" style="justify-content:center;padding:12px 30px"><div style="font-size:45px;font-weight:700;line-height:1.62;letter-spacing:-.5px">{"<br>".join(mk(x) for x in d["core"])}</div></div>')
    p2 = ''.join(f'<div class="m"><div class="mb">{m[0]}<i>{m[1]}</i></div><div class="ms">{st(m[2])}</div><div class="mt">{mk(m[3])}</div></div>' for m in d['months'])
    p3 = ''.join(f'<div class="bx"><div class="ch">{k}</div>{ls(d[key])}</div>' for k, key in (('재물운','money'),('연애운','love'),('직장운','work')))
    t = d['tips']
    p4 = (f'<div class="bx"><div class="ch">행운</div><div class="kv"><b>색</b>{t["color"]}</div><div class="kv"><b>방향</b>{t["dir"]}</div><div class="kv"><b>숫자</b>{t["num"]}</div></div>'
          f'<div class="bx"><div class="ch">조심</div>{ls(t["care"])}</div><div class="bx"><div class="ch">개운법</div>{ls(t["do"])}</div>'
          f'<div class="bx" style="justify-content:center"><div class="l" style="font-size:46px;text-align:center;color:{P[1]}">{t["close"]}</div></div>')
    return [page(d,P,f'2027년 <em>{nm}</em> 운세',d['sub'],p1), page(d,P,f'2027년 <em>{nm}</em> 월별',d['sub2'],p2),
            page(d,P,f'2027년 <em>{nm}</em> 분야별',d['sub'],p3), page(d,P,f'2027년 <em>{nm}</em> 개운법',d['sub'],p4)]
def build2(d):
    P = PAL[d.get('pal', 'green')]; nm = d['name']; a, b = d['hj']; t = d['tips']
    ls = lambda xs, fs=36: ''.join(f'<div class="l" style="font-size:{fs}px;line-height:1.34">{mk(x)}</div>' for x in xs)
    rt = ''.join(f'<div>{k}<span>{st(v)}</span></div>' for k, v in d['rating'].items())
    p1 = (f'<div class="hd" style="padding:6px 0 0"><div class="cc" style="width:88px;height:88px;font-size:58px;background:{EL[a]}">{a}</div><div class="cc" style="width:88px;height:88px;font-size:58px;background:{EL[b]}">{b}</div></div>'
          f'<div class="nt" style="font-size:28px;padding-bottom:2px">{d["nap"]}</div><div class="rt" style="padding:0 36px 6px"><style>.rt div{{font-size:30px!important}}</style>{rt}</div>'
          f'<div class="bx" style="flex:none;padding:4px 28px">{ls(d["core"][:3],37)}</div>'
          + ''.join(f'<div class="bx"><div class="ch" style="font-size:23px;margin-bottom:2px;padding:0 16px">{k}</div>{ls(d[key][:3],33)}</div>' for k, key in (('재물운','money'),('연애운','love'),('직장운','work'))))
    p2 = ''.join(f'<div class="m" style="padding:0 24px"><div class="mb" style="font-size:27px;width:130px">{m[0]}<i style="font-size:19px">{m[1]}</i></div><div class="ms" style="font-size:22px;width:125px">{st(m[2])}</div><div class="mt" style="font-size:34px">{mk(m[3])}</div></div>' for m in d['months'])
    p2 += (f'<div class="bx" style="flex:none;padding:8px 28px"><div class="kv" style="font-size:33px"><b>행운</b>{t["color"]} · {t["dir"]} · {t["num"]}</div>'
           f'<div class="kv" style="font-size:33px"><b>조심</b>{t["care"][0]}</div><div class="kv" style="font-size:33px"><b>개운</b>{t["close"]}</div></div>')
    return [page(d,P,f'2027년 <em>{nm}</em> 운세',d['sub'],p1), page(d,P,f'2027년 <em>{nm}</em> 월별',d['sub2'],p2)]
async def render(d, out):
    from playwright.async_api import async_playwright
    from PIL import Image
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width': 1080, 'height': 1350})
        bl = build2(d) if d.get('pages') == 2 else build(d)
        for k, h in enumerate(bl):
            fn = os.path.abspath(f'{out}/p{k+1}.html'); open(fn, 'w').write(h)
            await pg.goto('file://'+fn); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{out}/0{k+1}.png')
        await br.close()
    for k in range(1, len(bl)+1): Image.open(f'{out}/0{k}.png').convert('RGB').save(f'{out}/0{k}.jpg', quality=93)
if __name__ == '__main__':
    asyncio.run(render(json.load(open(sys.argv[1])), sys.argv[2]))
