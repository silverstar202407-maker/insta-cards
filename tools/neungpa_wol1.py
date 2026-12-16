#!/usr/bin/env python3
"""능파명리 띠별 월운 한 장 (9:16, 12월 쥐띠 양식). 사용: neungpa_wol1.py data.json OUTDIR"""
import json,sys,os,asyncio,html,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from neungpa_footer import foot
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
PAL=json.load(open(os.path.join(H,'neungpa_palettes.json')))['palettes']
FONT='file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css'
def hl(t,c):  # [[강조]] 표기
    t=html.escape(t)
    import re
    return re.sub(r'\[\[(.+?)\]\]',lambda m:f'<b style="color:{c}">{m.group(1)}</b>',t)
def stars(n,c): return ''.join(f'<span style="color:{c if i<n else "#d5dae6"}">★</span>' for i in range(5))
d=json.load(open(sys.argv[1]));out=os.path.abspath(sys.argv[2])
L,BG,D,LN,_,_=PAL[d['color']];RED='#c0392b'
secs=''
for s in d['secs']:
    bl=''.join(f'<div class="b">· {hl(x,RED)}</div>' for x in s['b'])
    secs+=f'<div class="sec"><div class="cat">{s["n"]}<div class="st">{stars(s["s"],D)}</div></div><div class="bd"><div class="hd">{hl(s["h"],RED)}</div>{bl}</div></div>'
ys=''.join(f'<div class="y"><span style="color:{D}">{y} </span>{hl(t,RED)}</div>' for y,t in d['ys'])
css=f"""@import url('{FONT}');
body{{margin:0;width:1080px;height:1920px;background:#fff;font-family:'Nanum Myeongjo';color:#26282e}}
.top,.bot{{position:absolute;left:22px;right:22px;height:5px;background:{L}}}.top{{top:26px}}.bot{{bottom:26px}}
.w{{position:absolute;left:22px;right:22px;top:210px;bottom:210px;display:flex;flex-direction:column;justify-content:center}}
.lab{{text-align:center;color:{D};font-size:34px;letter-spacing:8px;font-weight:800}}
.tt{{text-align:center;font-size:62px;font-weight:800;margin:6px 0 4px;letter-spacing:-2px}}
.sub{{text-align:center;color:{D};font-size:30px;font-weight:800;padding-bottom:14px}}
.hr{{border-top:1.5px solid {LN}}}
.row1{{display:flex;align-items:center;padding:10px 24px;gap:22px}}
.bd0{{width:116px;height:116px;border-radius:50%;background:{d['bc']};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;border:4px solid {LN};flex:none}}
.bd0 b{{font-size:58px;line-height:1}}.bd0 i{{font-style:normal;font-size:24px}}
.tag{{display:inline-block;background:{D};color:#fff;border-radius:30px;padding:3px 22px;font-size:25px;font-weight:800}}
.core{{font-size:52px;font-weight:800;margin-top:6px}}
.sec{{display:flex;border-top:1.5px solid {LN};background:{BG}}}
.cat{{width:170px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:40px;font-weight:800;color:{D};background:#fff;border-right:1.5px solid {LN}}}
.st{{font-size:30px;margin-top:6px;letter-spacing:2px}}
.bd{{padding:12px 22px;flex:1}}
.hd{{font-size:46px;font-weight:800;line-height:1.25}}
.b{{font-size:38px;font-weight:800;line-height:1.42}}
.ys{{border-top:1.5px solid {LN};padding:10px 24px}}
.y{{font-size:38px;font-weight:800;line-height:1.5}}
.use{{border-top:1.5px solid {LN};border-bottom:1.5px solid {LN};text-align:center;padding:12px 10px;font-size:40px;font-weight:800}}
.use u{{text-decoration:none;display:inline-block;background:{D};color:#fff;border-radius:8px;padding:0 14px;font-size:30px;margin-right:12px;vertical-align:3px}}"""
h=f"""<html><head><meta charset=utf-8><style>{css}</style></head><body><div class=top></div><div class=bot></div>
<div class=w><div class=lab>능 파 명 리</div><div class=tt>{d['title']}</div><div class=sub>{d['sub']}</div>
<div class=hr></div>
<div class=row1><div class=bd0><b>{d['z']}</b><i>{d['nm']}</i></div><div><span class=tag>{d['tag']}</span><div class=core>{hl(d['core'],RED)}</div></div></div>
{secs}<div class=ys>{ys}</div><div class=use><u>활용</u>{hl(d['use'],RED)}</div>
{foot(D)}</div></body></html>"""
os.makedirs(out,exist_ok=True);fn=os.path.join(out,'p.html');open(fn,'w').write(h)
async def go():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1920});await pg.goto('file://'+fn);await pg.wait_for_timeout(1500)
        await pg.screenshot(path=os.path.join(out,'01.png'));await br.close()
asyncio.run(go())
from PIL import Image
Image.open(os.path.join(out,'01.png')).convert('RGB').save(os.path.join(out,'01.jpg'),quality=93)
os.remove(os.path.join(out,'01.png'));os.remove(fn)
