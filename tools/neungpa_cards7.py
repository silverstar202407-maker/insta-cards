#!/usr/bin/env python3
"""능파명리 4:5 한 장 카드형 목록(7장 미니카드) + 광고 1장. 사용: neungpa_cards7.py data.json OUTDIR [A|B|C]
data: {color2,title,hl(제목 강조어),sub,items:[[tag,headline,advice]],note}  [[x]]=빨강 강조"""
import json,sys,os,asyncio,html,re
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from neungpa_footer import foot
PAL=json.load(open(os.path.join(H,'neungpa_palettes.json')))['palettes']
FONT='file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css'
d=json.load(open(sys.argv[1]));out=os.path.abspath(sys.argv[2]);ad=sys.argv[3] if len(sys.argv)>3 else 'A'
L,BG,D,LN,_,_=PAL[d['color2']];RED='#c0392b'
def hl(t,c=RED): return re.sub(r'\[\[(.+?)\]\]',lambda m:f'<b style="color:{c}">{m.group(1)}</b>',html.escape(t))
title=html.escape(d['title']).replace(html.escape(d['hl']),f'<span style="color:{RED}">{html.escape(d["hl"])}</span>')
cards=''.join(f'<div class=cd><div class=bd>{i+1}</div><div class=tx><span class=tg>{html.escape(t)}</span><div class=h>{hl(h)}</div><div class=a><i>→</i>{hl(a)}</div></div></div>' for i,(t,h,a) in enumerate(d['items']))
css=f"""@import url('{FONT}');
body{{margin:0;width:1080px;height:1350px;background:{BG};font-family:'Nanum Myeongjo';color:#26282e}}
.top,.bot{{position:absolute;left:22px;right:22px;height:5px;background:{D}}}.top{{top:24px}}.bot{{bottom:24px}}
.w{{position:absolute;left:22px;right:22px;top:40px;bottom:40px;display:flex;flex-direction:column}}
.lab{{text-align:center;color:{D};font-size:28px;letter-spacing:8px;font-weight:800;margin-top:8px}}
.tt{{text-align:center;font-size:62px;font-weight:800;margin:0;letter-spacing:-2px}}
.sub{{align-self:center;background:{D};color:#fff;border-radius:30px;padding:2px 26px;font-size:26px;font-weight:800;margin:4px 0 12px}}
.lst{{flex:1;display:flex;flex-direction:column;gap:9px;padding:0 14px}}
.cd{{flex:1;display:flex;align-items:center;background:#fff;border-radius:18px;border:2px solid {LN};border-left:10px solid {D};padding:8px 20px 4px 16px;gap:20px;box-shadow:0 3px 8px rgba(0,0,0,.06)}}
.bd{{flex:none;width:76px;height:76px;border-radius:50%;background:{D};color:#fff;display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:800;border:4px solid {LN}}}
.tx{{flex:1}}.tg{{display:inline-block;background:{BG};color:{D};border:1.5px solid {LN};border-radius:20px;padding:0 14px;font-size:23px;font-weight:800}}
.h{{font-size:38px;font-weight:800;line-height:1.2;margin-top:3px;word-break:keep-all}}
.a{{font-size:31px;font-weight:800;line-height:1.25;color:#4a4d57;word-break:keep-all}}.a i{{font-style:normal;color:{D};margin-right:8px}}
.nt{{text-align:center;font-size:33px;font-weight:800;color:{D};padding:10px 0 4px}}"""
body=f'<div class=lab>능 파 명 리</div><div class=tt>{title}</div><div class=sub>{html.escape(d["sub"])}</div><div class=lst>{cards}</div><div class=nt>{html.escape(d["note"])}</div>{foot(D)}'
doc=f'<html><head><meta charset=utf-8><style>{css}</style></head><body><div class=top></div><div class=bot></div><div class=w>{body}</div></body></html>'
os.makedirs(out,exist_ok=True)
async def go():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        fn=f'{out}/p1.html';open(fn,'w').write(doc)
        await pg.goto('file://'+fn);await pg.wait_for_timeout(1500)
        if await pg.evaluate("document.querySelector('.w').scrollHeight>document.querySelector('.w').clientHeight+2"): print('OVERFLOW')
        await pg.screenshot(path=f'{out}/01.png');os.remove(fn);await br.close()
asyncio.run(go())
sys.path.insert(0,os.path.join(H,'..','neungpa-extra','_ads'))
from recolor import recolor
from PIL import Image
rgb=tuple(int(D[i:i+2],16) for i in (1,3,5))
recolor(rgb,f'{out}/02.png',os.path.join(H,'..','neungpa-extra','_ads',f'ad{ad}.png'))
for k in (1,2):
    Image.open(f'{out}/0{k}.png').convert('RGB').save(f'{out}/0{k}.jpg',quality=93);os.remove(f'{out}/0{k}.png')
