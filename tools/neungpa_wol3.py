#!/usr/bin/env python3
"""능파명리 띠별 월운 카드뉴스 4:5 (본문 1장(총운·재물·대인+생년+활용) + 광고 1장). 사용: neungpa_wol2.py data.json OUTDIR [ad: A|B|C]"""
import json,sys,os,asyncio,html,re
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from neungpa_footer import foot
PAL=json.load(open(os.path.join(H,'neungpa_palettes.json')))['palettes']
FONT='file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css'
def hl(t,c):
    return re.sub(r'\[\[(.+?)\]\]',lambda m:f'<b style="color:{c}">{m.group(1)}</b>',html.escape(t))
def stars(n,c): return ''.join(f'<span style="color:{c if i<n else "#d5dae6"}">★</span>' for i in range(5))
d=json.load(open(sys.argv[1]));out=os.path.abspath(sys.argv[2]);ad=sys.argv[3] if len(sys.argv)>3 else 'A'
L,BG,D,LN,_,_=PAL[d['color2']];RED='#c0392b'
css=f"""@import url('{FONT}');
body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#26282e}}
.top,.bot{{position:absolute;left:22px;right:22px;height:5px;background:{D}}}.top{{top:24px}}.bot{{bottom:24px}}
.w{{position:absolute;left:22px;right:22px;top:40px;bottom:40px;display:flex;flex-direction:column}}
.lab{{text-align:center;color:{D};font-size:30px;letter-spacing:8px;font-weight:800;margin-top:10px}}
.tt{{text-align:center;font-size:54px;font-weight:800;margin:2px 0 2px;letter-spacing:-2px}}
.sub{{text-align:center;color:{D};font-size:28px;font-weight:800;padding-bottom:10px}}
.row1{{display:flex;align-items:center;padding:8px 24px;gap:22px;border-top:1.5px solid {LN}}}
.bd0{{width:108px;height:108px;border-radius:50%;background:{d['bc']};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;border:4px solid {LN};flex:none}}
.bd0 b{{font-size:54px;line-height:1}}.bd0 i{{font-style:normal;font-size:22px}}
.tag{{display:inline-block;background:{D};color:#fff;border-radius:30px;padding:2px 20px;font-size:24px;font-weight:800}}
.core{{font-size:44px;font-weight:800;margin-top:4px}}
.sec{{display:flex;border-top:1.5px solid {LN};background:{BG};flex:1}}
.cat{{width:140px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:34px;font-weight:800;color:{D};background:#fff;border-right:1.5px solid {LN}}}
.st{{font-size:28px;margin-top:6px;letter-spacing:2px}}
.bd{{padding:6px 20px;flex:1;display:flex;flex-direction:column;justify-content:center}}
.hd{{font-size:38px;font-weight:800;line-height:1.25}}
.b{{font-size:30px;font-weight:800;line-height:1.38}}
.yr{{flex:1;display:flex;flex-direction:column;justify-content:center;padding:6px 26px;border-top:1.5px solid {LN};background:{BG}}}
.yr .n{{font-size:44px;font-weight:800;color:{D}}}
.yr .t{{font-size:50px;font-weight:800;line-height:1.3;word-break:keep-all}}
.ys3{{border-top:1.5px solid {LN};padding:8px 24px}}.y3{{font-size:30px;font-weight:800;line-height:1.5}}
.use{{border-top:1.5px solid {LN};border-bottom:1.5px solid {LN};text-align:center;padding:8px 10px;font-size:34px;font-weight:800}}
.use u{{text-decoration:none;display:inline-block;background:{D};color:#fff;border-radius:8px;padding:0 14px;font-size:26px;margin-right:12px;vertical-align:2px}}"""
head=lambda t,s:f'<div class=lab>능 파 명 리</div><div class=tt>{t}</div><div class=sub>{s}</div>'
secs=''
for s in d['secs']:
    bl=''.join(f'<div class="b">· {hl(x,RED)}</div>' for x in s['b'])
    secs+=f'<div class="sec"><div class="cat">{s["n"]}<div class="st">{stars(s["s"],D) if s.get("s") else ""}</div></div><div class="bd"><div class="hd">{hl(s["h"],RED)}</div>{bl}</div></div>'
p1=f"""{head(d['title'],d['sub'])}<div class=row1><div class=bd0><b>{d['z']}</b><i>{d['nm']}</i></div><div><span class=tag>{d['tag']}</span><div class=core>{hl(d['core'],RED)}</div></div></div>{secs}<div class=ys3>{''.join(f'<div class=y3><span style="color:{D}">{y} </span>{hl(t,RED)}</div>' for y,t in d['ys'])}</div><div class=use><u>활용</u>{hl(d['use'],RED)}</div>{foot(D)}"""
yr=''.join(f'<div class=yr><div class=n>{y}</div><div class=t>{hl(t,RED)}</div></div>' for y,t in d['ys'])
t2=d.get('t2') or d['title'].replace('운세','생년별 운세')
p2=f"""{head(t2,d['sub'])}<div style="border-top:1.5px solid {LN}"></div>{yr}<div class=use><u>활용</u>{hl(d['use'],RED)}</div>{foot(D)}"""
def doc(b): return f'<html><head><meta charset=utf-8><style>{css}</style></head><body><div class=top></div><div class=bot></div><div class=w>{b}</div></body></html>'
os.makedirs(out,exist_ok=True)
async def go():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        for k,b in enumerate((p1,)):
            fn=f'{out}/p{k+1}.html';open(fn,'w').write(doc(b))
            await pg.goto('file://'+fn);await pg.wait_for_timeout(1500)
            ov=await pg.evaluate("document.querySelector('.w').scrollHeight>document.querySelector('.w').clientHeight+2")
            if ov: print('OVERFLOW page',k+1)
            await pg.screenshot(path=f'{out}/0{k+1}.png');os.remove(fn)
        await br.close()
asyncio.run(go())
sys.path.insert(0,os.path.join(H,'..','neungpa-extra','_ads'))
from recolor import recolor
from PIL import Image
rgb=tuple(int(D[i:i+2],16) for i in (1,3,5))
recolor(rgb,f'{out}/02.png',os.path.join(H,'..','neungpa-extra','_ads',f'ad{ad}.png'))
for k in (1,2):
    Image.open(f'{out}/0{k}.png').convert('RGB').save(f'{out}/0{k}.jpg',quality=93);os.remove(f'{out}/0{k}.png')
