"""능파명리 '상황 → 답' 12줄 목록 카드. data={"pal","ad","pages":[{"t1","t2","rows":[[배지(지지 또는 숫자),상황,답],…12]}]}
사용: python3 neungpa_rule12.py data.json OUTDIR"""
import sys,json,os,asyncio
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import neungpa_list4 as L4, neungpa_top3 as T3
def page(p,P,k):
    L,D,BG=P; r=''
    for b,s,a in p['rows']:
        z=b in T3.NM
        bd=(f'<div class="bd" style="background:{T3.COL[b]}"><b>{b}</b></div><div class="nm">{T3.NM[b]}</div>' if z else f'<div class="bd" style="background:{L}"><i>{b}</i></div>')
        r+=f'<div class="r">{bd}<div class="x"><span class="s">{s}</span><span class="ar">→</span><span class="a">{a}</span></div></div>'
    css=f"""body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#222}}
.w{{position:absolute;left:22px;right:22px;top:22px;bottom:22px;border-top:6px solid {L};border-bottom:6px solid {L};display:flex;flex-direction:column}}
.lb{{text-align:center;font-size:27px;font-weight:800;letter-spacing:8px;color:{L};margin-top:8px}}
.t1{{text-align:center;font-size:50px;font-weight:800;line-height:1.15}}.t2{{text-align:center;font-size:70px;font-weight:800;line-height:1.15;color:{D};letter-spacing:-1px;margin-bottom:10px;white-space:nowrap}}
.tb{{flex:1;min-height:0;display:flex;flex-direction:column;border-top:2px solid #e3e3e8}}
.r{{flex:1;min-height:0;display:flex;align-items:center;border-bottom:1px solid #e3e3e8;padding-left:12px}}.r:nth-child(even){{background:{BG}}}.r:last-child{{border:0}}
.bd{{width:74px;height:74px;border-radius:50%;flex:none;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}}
.nm{{width:134px;flex:none;text-align:center;font-size:33px;font-weight:800;color:{D};letter-spacing:-1.5px;margin-right:-14px}}.bd b{{font-family:'Noto Serif CJK KR';font-size:46px;font-weight:900;line-height:1}}.bd span{{font-size:15px;font-weight:800;margin-top:2px}}.bd i{{font-style:normal;font-size:38px;font-weight:800}}
.x{{flex:1;min-width:0;margin:0 14px 0 20px;white-space:nowrap;overflow:hidden;font-size:48px;font-weight:800;letter-spacing:-1.6px}}
.ar{{color:{L};margin:0 12px;font-family:'Noto Serif CJK KR'}}.a{{color:{D};background:linear-gradient(transparent 62%,{L}33 62%)}}"""
    js="<script>document.fonts.ready.then(()=>{const q=[...document.querySelectorAll('.x')];let s=48;while(q.some(e=>e.scrollWidth>e.clientWidth)&&s>24){s-=.5;q.forEach(e=>e.style.fontSize=s+'px')}})</script>"
    return f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="{L4.FONT}"><style>{css}</style></head><body><div class="w"><div class="lb">능파명리</div><div class="t1">{p["t1"]}</div><div class="t2">{p["t2"]}</div><div class="tb">{r}</div>{L4.foot(L)}</div>{js}</body></html>'
async def render(d,out):
    o=L4.page; L4.page=page
    try: await L4.render(d,out)
    finally: L4.page=o
if __name__=='__main__': asyncio.run(render(json.load(open(sys.argv[1])),sys.argv[2]))
