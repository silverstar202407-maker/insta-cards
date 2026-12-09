"""능파명리 TOP3 고정 양식 (EB 지정 2026-12-04, 레퍼런스: 끊어내야 할 인연 TOP3)
사용: python3 neungpa_top3.py data.json OUTDIR
data.json = {(특징형 TOP3: row에 z 대신 badge·bname·color·ylabels(2장 항목명 4개)), "title":..,"t2":"(2장 제목)","sub":"경자월(庚子月) · 12월 7일 ~ 1월 4일","pal":0~,"ad":"A|B|C","labs":[3개 항목명],
 "rows":[{"z":"午","tag":"자오충, ...","core":"...","lines":[3줄],"warn":"...","ys":[4줄(생년순)],"use":"..."} x3]}
1장: 좌측 순위+띠 원형 배지(한자+띠 이름) | 우측 연한 칸: 근거 태그 → 형광펜 헤드라인 → 항목 3줄 → 와인 '주의'
2장: 같은 행 구조에 생년 4줄(00년생) → 주황 '활용'. 3장: 광고(A/B/C) 배경을 포인트색으로.
"""
import sys,json,os,asyncio,colorsys,math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neungpa_footer import foot
COL={'子':'#7d77ad','丑':'#5b4a7a','寅':'#4f8f86','卯':'#7fa3c8','辰':'#c9a23c','巳':'#5c7394','午':'#d0563a','未':'#3c4473','申':'#8a6aa8','酉':'#e0b93f','戌':'#3e4a80','亥':'#8c3f5c'}
NM={'子':'쥐띠','丑':'소띠','寅':'호랑이띠','卯':'토끼띠','辰':'용띠','巳':'뱀띠','午':'말띠','未':'양띠','申':'원숭이띠','酉':'닭띠','戌':'개띠','亥':'돼지띠'}
YR={'子':['60','72','84','96'],'丑':['61','73','85','97'],'寅':['62','74','86','98'],'卯':['63','75','87','99'],'辰':['64','76','88','00'],'巳':['65','77','89','01'],'午':['66','78','90','02'],'未':['67','79','91','03'],'申':['68','80','92','04'],'酉':['69','81','93','05'],'戌':['70','82','94','06'],'亥':['71','83','95','07']}
HERE=os.path.dirname(os.path.abspath(__file__))
FONT=os.environ.get('NM_CSS','file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css')
def hx(h,l,s): return '#%02x%02x%02x'%tuple(round(c*255) for c in colorsys.hls_to_rgb(h,l,s))
def pal(i):
    h=(0.52+i*0.382)%1.0
    return hx(h,0.42,0.38),hx(h,0.965,0.40),hx(h,0.26,0.45),hx(h,0.84,0.35)
PART=('이','가','은','는','을','를','의','에','와','과','도','로')
def mk(t):
    w=t.split(' ');k=max(1,math.ceil(len(w)*0.55))
    a,b=' '.join(w[:k]),' '.join(w[k:])
    if len(a)>2 and a[-1] in PART: a,b=a[:-1],a[-1]+(' '+b if b else '')
    elif b: b=' '+b
    return f'<span class="mk">{a}</span>{b}'
def page(d,P,rows_html,title):
    L,BG,D,LN=P
    css=f"""body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#26282e}}
.w{{position:absolute;inset:24px 22px;border-top:5px solid {L};border-bottom:5px solid {L};display:flex;flex-direction:column}}
.lb{{text-align:center;font-size:30px;font-weight:800;letter-spacing:9px;color:{L};margin-top:22px}}
.tt{{flex:none;text-align:center;font-weight:800;letter-spacing:-1px;margin:6px 20px 0;white-space:nowrap;overflow:hidden}}
.sb{{text-align:center;font-size:27px;font-weight:800;color:{D};margin:10px 0 18px}}
.tb{{flex:1;display:flex;flex-direction:column;border-top:2px solid {LN}}}
.r{{flex:1;display:flex;border-bottom:2px solid {LN}}}.r:last-child{{border-bottom:0}}
.lf{{width:188px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;border-right:2px solid {LN}}}
.rk{{font-size:40px;font-weight:800;color:{D}}}
.bd{{width:136px;height:136px;border-radius:50%;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1;box-shadow:0 0 0 5px rgba(255,255,255,.7) inset}}
.bd b{{font-size:72px;font-weight:800}}.bd span{{font-size:22px;font-weight:800;margin-top:6px}}
.rt{{flex:1;min-width:0;background:{BG};padding:10px 26px;display:flex;flex-direction:column;justify-content:center}}
.tg{{align-self:flex-start;background:{D};color:#fff;font-size:25px;font-weight:800;padding:5px 20px;border-radius:24px;margin-bottom:12px}}
.h{{font-size:44px;font-weight:800;line-height:1.25;margin-bottom:10px;letter-spacing:-1px;white-space:nowrap;overflow:hidden}}
.l{{font-size:33px;font-weight:700;line-height:1.42;white-space:nowrap;overflow:hidden}}.l .k{{color:{L};margin-right:12px}}
.mk{{background:linear-gradient(transparent 55%,{LN} 55%)}}
.p{{display:inline-block;color:#fff;font-size:26px;font-weight:800;padding:2px 12px;border-radius:5px;margin-right:12px;vertical-align:4px}}
.wn .p{{background:#8a3442}}.us .p{{background:#c0843c}}"""
    js="""<script>document.fonts.ready.then(()=>document.querySelectorAll('.tt,.h,.l').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>e.clientWidth&&s>18){s-=1;e.style.fontSize=s+'px'}}))</script>"""
    return f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONT}"><style>{css}</style></head><body><div class="w"><div class="lb">능파명리</div><div class="tt" style="font-size:60px">{title}</div><div class="sb">{d["sub"]}</div><div class="tb">{rows_html}</div>{foot(L)}</div>{js}</body></html>'
def build(d):
    P=pal(d.get('pal',0));p1=p2=''
    for i,r in enumerate(d['rows']):
        z=r.get('z');bg=r.get('badge',z);bn=r.get('bname',NM.get(z,''));bc=r.get('color',COL.get(z,P[2]))
        yl=r.get('ylabels') or [y+'년생' for y in YR[z]]
        left=f'<div class="lf"><div class="rk">{i+1}위</div><div class="bd" style="background:{bc}"><b>{bg}</b><span>{bn}</span></div></div>'
        p1+=f'<div class="r">{left}<div class="rt"><div class="tg">{r["tag"]}</div><div class="h">{mk(r["core"])}</div>'+''.join(f'<div class="l"><span class="k">{k}</span>{mk(t)}</div>' for k,t in zip(d['labs'],r['lines']))+f'<div class="l wn"><span class="p">주의</span>{mk(r["warn"])}</div></div></div>'
        p2+=f'<div class="r">{left}<div class="rt"><div class="tg">{r["tag"]}</div>'+''.join(f'<div class="l"><span class="k">{y}</span>{mk(t)}</div>' for y,t in zip(yl,r['ys']))+f'<div class="l us"><span class="p">활용</span>{mk(r["use"])}</div></div></div>'
    return [page(d,P,p1,d['title']),page(d,P,p2,d['t2'])]
async def render(d,out):
    from playwright.async_api import async_playwright
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        for k,h in enumerate(build(d)):
            fn=os.path.abspath(f'{out}/p{k+1}.html');open(fn,'w').write(h)
            await pg.goto('file://'+fn);await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{out}/0{k+1}.png')
        await br.close()
    sys.path.insert(0,os.path.join(HERE,'..','neungpa-extra','_ads'))
    from recolor import recolor,point_color
    from PIL import Image
    recolor(point_color(f'{out}/01.png'),f'{out}/03.png',os.path.join(HERE,'..','neungpa-extra','_ads',f'ad{d.get("ad","A")}.png'))
    for k in (1,2,3): Image.open(f'{out}/0{k}.png').convert('RGB').save(f'{out}/0{k}.jpg',quality=93)
if __name__=='__main__':
    asyncio.run(render(json.load(open(sys.argv[1])),sys.argv[2]))
