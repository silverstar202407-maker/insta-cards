#!/usr/bin/env python3
"""능파명리 '월간 길흉 달력' 8장 캐러셀 생성기 (표지 / 띠별 달력 / 띠별 생년별 운세 ×3 / 광고).
사용: neungpa_cal_gen.py [그룹키 ...]  (cal01_sjj, cal01_syc, cal01_ios, cal01_hmm; 없으면 전부)
각 그룹 -> neungpa-extra/cal01_<키>/ 01~08.jpg + caption.txt. 광고(08)는 12월 동일 그룹 광고 이미지를 그대로 복사."""
import os,sys,json,asyncio,shutil,datetime,html
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from neungpa_footer import foot
R=os.path.join(H,'..','neungpa-extra')
FONT='file:///home/claude/fonts/node_modules/@fontsource/nanum-myeongjo/index.css'
ST='甲乙丙丁戊己庚辛壬癸';BR='子丑寅卯辰巳午未申酉戌亥'
NM={'子':'쥐띠','丑':'소띠','寅':'호랑이띠','卯':'토끼띠','辰':'용띠','巳':'뱀띠','午':'말띠','未':'양띠','申':'원숭이띠','酉':'닭띠','戌':'개띠','亥':'돼지띠'}
EM={'子':'🐭','丑':'🐮','寅':'🐯','卯':'🐰','辰':'🐲','巳':'🐍','午':'🐴','未':'🐑','申':'🐵','酉':'🐔','戌':'🐶','亥':'🐷'}
YEARS={z:[1960+i+12*k for k in range(4)] for i,z in enumerate(BR)}  # 子1960.. 丑1961.. 
for i,z in enumerate(BR): YEARS[z]=[1960+i,1972+i,1984+i,1996+i]
def gz(y): return ST[(y-4)%10]+BR[(y-4)%12]
# 그룹: (삼합 표기, 띠 순서, 포인트색, 진한색, 12월 광고 소스)
G={'cal01_sjj':('申子辰','子辰申','#486c90','#2c4a6b','cal12_sjj'),
   'cal01_syc':('巳酉丑','丑巳酉','#877859','#5e5238','cal12_syc'),
   'cal01_ios':('寅午戌','寅午戌','#b36d4b','#7f4528','cal12_ios'),
   'cal01_hmm':('亥卯未','卯未亥','#5b8462','#2f5d3e','cal12_hmm')}
TAG={'子':'자축합, 사람과 일이 맞물리는 달','丑':'축토가 겹쳐, 내 기운이 세지는 달','寅':'인축 암합, 숨은 도움이 붙는 달','卯':'신금이 목을 눌러, 압박을 다스리는 달','辰':'진축파, 계획이 한 번 흔들리는 달','巳':'사축 반합, 금 기운이 모이는 달','午':'축오 원진·해, 마음이 엇갈리는 달','未':'축미충, 자리가 흔들리는 달','申':'신금이 겹쳐, 나눠 쓰는 돈이 느는 달','酉':'유축 반합, 자존심이 세지는 달','戌':'축술형, 시비와 의리를 조심하는 달','亥':'해축 방합, 기운이 차오르는 달'}
SAY={'子':'맞물리는 달이니 약속은 길일에 몰아라.','丑':'내 힘이 센 달이니 흉일엔 한 박자 쉬어라.','寅':'숨은 도움은 길일에 오니 연락을 먼저 넣어라.','卯':'압박이 몰리는 날은 보고를 먼저 해라.','辰':'계획이 틀어지는 날을 피해 일정을 잡아라.','巳':'고집을 꺾는 날이 복이 오는 날이다.','午':'엇갈리는 날은 말을 줄이고 길일에 풀어라.','未':'충하는 날은 이동과 결정을 미뤄라.','申':'돈 쓸 일은 길일로 몰고 흉일엔 지갑을 닫아라.','酉':'날 선 말은 흉일에 삼가고 칭찬은 길일에 건네라.','戌':'시비가 붙는 날은 서류와 말을 조심해라.','亥':'찬 기운이 센 날은 몸을 따뜻하게 지켜라.'}
SENT2={'子':'자축합이 들어 사람과 일이 맞물려 돌아간다.','丑':'같은 기운이 겹쳐 고집과 지출을 다스려야 한다.','寅':'인축 암합이 숨은 도움과 숨은 지출을 함께 부른다.','卯':'신금이 목 기운을 눌러 압박이 느껴지는 달이다.','辰':'진축파가 걸려 계획이 한 번 틀어질 수 있다.','巳':'사축 반합으로 금 기운이 모여 고집이 세진다.','午':'축오 원진·해로 가까운 사람과 마음이 엇갈린다.','未':'축미충이 자리와 환경을 흔들어 놓는다.','申':'신금이 겹쳐 나눠 쓰는 돈과 경쟁이 늘어난다.','酉':'유축 반합으로 내 편이 모이지만 자존심이 세진다.','戌':'축술형이 걸려 시비와 의리 문제를 조심해야 한다.','亥':'해축 방합으로 수 기운이 깊어져 몸이 차갑다.'}
# 월간 辛 기준 십성 (태어난 해 천간에 대해)
SS={'甲':'정관','乙':'편관','丙':'정재','丁':'편재','戊':'상관','己':'식신','庚':'겁재','辛':'비견','壬':'정인','癸':'편인'}
TT={'정관':('자리와 명예가 따라오는 달','인정받을 일이 생기고 나를 이끌어 줄 사람이 나타난다.','격식 있는 자리에 얼굴을 비춰라.'),
'편관':('압박 속에 실력이 드러나는 달','책임이 한꺼번에 몰리지만 버티면 평가가 달라진다.','무리한 약속은 줄이고 한 가지에 집중해라.'),
'정재':('차곡차곡 쌓이는 실속의 달','성실하게 한 만큼 정확히 돌아오고 살림이 안정된다.','새는 지출부터 막아라.'),
'편재':('큰돈이 오가는 승부의 달','큰돈이 오가고 승부수를 던질 기회가 온다.','큰돈은 길일에만 움직여라.'),
'식신':('재주가 피어나는 여유의 달','먹고 즐기며 재주와 아이디어가 피어난다.','쉬는 날은 몸을 가볍게 움직여라.'),
'상관':('말 한마디가 복도 화도 되는 달','재치가 넘치지만 윗사람과 부딪히기 쉽다.','흉일엔 말보다 글로 남겨라.'),
'비견':('내 힘으로 자리를 굳히는 달','내 힘으로 버티며 동료와 경쟁이 붙는다.','한 번 더 듣고 결정해라.'),
'겁재':('돈이 들어오는 만큼 나가는 달','주변 사람 일로 지갑이 자주 열리고 뜻밖의 경쟁이 붙는다.','빌려 달라는 말엔 원칙으로 답해라.'),
'정인':('도움과 문서운이 들어오는 달','윗사람의 지원이 붙고 계약, 합격 같은 문서 소식이 온다.','감사 인사를 먼저 건네라.'),
'편인':('생각이 깊어지고 파고드는 달','혼자 파고드는 시간이 길어지고 공부와 자격 준비에 좋다.','혼자 끙끙대지 말고 한 사람에게 털어놔라.')}
HE={('子','丑'),('寅','亥'),('卯','戌'),('辰','酉'),('巳','申'),('午','未')}
SAM={'申':'申子辰','子':'申子辰','辰':'申子辰','巳':'巳酉丑','酉':'巳酉丑','丑':'巳酉丑','寅':'寅午戌','午':'寅午戌','戌':'寅午戌','亥':'亥卯未','卯':'亥卯未','未':'亥卯未'}
CH={('子','午'),('丑','未'),('寅','申'),('卯','酉'),('辰','戌'),('巳','亥')}
HY={('子','卯'),('寅','巳'),('巳','申'),('寅','申'),('丑','戌'),('戌','未'),('丑','未')} # 형(충과 겹치는 조합은 충 우선)
HAE={('子','未'),('丑','午'),('寅','巳'),('卯','辰'),('申','亥'),('酉','戌')}
WON={('子','未'),('丑','午'),('寅','酉'),('卯','申'),('辰','亥'),('巳','戌')}
SELF={'辰','午','酉','亥'}
def pair(a,b,S): return (a,b) in S or (b,a) in S
def grade(day_br,z):
    if pair(day_br,z,CH): return '대흉'
    if pair(day_br,z,HE): return '대길'
    if day_br==z and z in SELF: return '흉'
    if SAM[day_br]==SAM[z]: return '길'
    if pair(day_br,z,HY) or pair(day_br,z,HAE) or pair(day_br,z,WON): return '흉'
    return '평'
def ilju(date):  # 2026-12-01 = 己酉 (60갑자 45번)
    n=(45+(date-datetime.date(2026,12,1)).days)%60
    return ST[n%10]+BR[n%12]
def month_days():
    d=datetime.date(2027,1,1);L=[]
    while d.month==1: L.append(d);d+=datetime.timedelta(1)
    return L
def e(t): return html.escape(t)
def css(A,D):
    return f"""@import url('{FONT}');
body{{margin:0;width:1080px;height:1350px;background:#fff;font-family:'Nanum Myeongjo';color:#26282e}}
.top,.bot{{position:absolute;left:22px;right:22px;height:5px;background:{A}}}.top{{top:22px}}.bot{{bottom:22px}}
.w{{position:absolute;left:22px;right:22px;top:34px;bottom:34px;display:flex;flex-direction:column}}
.brand{{text-align:center;color:{A};font-size:27px;font-weight:700;letter-spacing:10px;margin-top:2px}}
.pill{{align-self:center;background:{A};color:#fff;border-radius:40px;padding:8px 40px;font-size:38px;font-weight:700;margin-top:12px}}
.big{{text-align:center;font-size:86px;font-weight:800;line-height:1.06;margin-top:10px;color:#1f2128}}.big2{{text-align:center;font-size:90px;font-weight:800;line-height:1.1;color:{D}}}
.box{{margin:16px 18px 0;border-left:7px solid {A};background:{A}14;padding:12px 26px;font-size:29px;line-height:1.4;font-weight:700}}.box b{{color:{A}}}
.sh{{display:flex;justify-content:space-between;align-items:baseline;margin:14px 22px 0;border-bottom:3px solid {A};padding-bottom:6px}}.sh .l{{font-size:38px;font-weight:800;color:{D}}}.sh .r{{font-size:25px;color:#888;font-weight:700}}
.lg{{display:flex;align-items:center;margin:0 22px;border-bottom:1.5px solid #e4e4e4;flex:1;min-height:0}}
.dot{{width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:700;box-sizing:border-box}}
.dg{{background:{D};color:#fff}}.gi{{border:3px solid {A};color:{D};background:{A}12}}.py{{border:2px solid #ddd;color:#555}}.hy{{border:2.5px dashed #a58f7a;color:#7a6652}}.dh{{background:#c0392b;color:#fff}}
.lg .nm{{width:130px;text-align:center;font-size:38px;font-weight:800}}.lg .hj{{width:160px;text-align:center;font-size:42px;font-weight:800}}.lg .hj i{{display:block;font-size:20px;font-style:normal;color:#888;font-weight:700}}.lg .ds{{flex:1;font-size:31px;font-weight:800;line-height:1.3}}.lg .ds i{{display:block;font-style:normal;font-size:29px;color:#666;font-weight:700}}
.pick{{display:flex;justify-content:space-around;margin:8px 0 6px}}.pk{{text-align:center}}.pk .c{{width:88px;height:88px;border-radius:50%;background:{A};color:#fff;font-size:50px;font-weight:800;display:flex;align-items:center;justify-content:center;margin:0 auto}}.pk .n{{font-size:40px;font-weight:800;margin-top:6px}}.pk .y{{font-size:25px;color:#666;font-weight:700}}.pk .p{{font-size:25px;color:{A};font-weight:700}}
.hd{{display:flex;align-items:center;justify-content:center;gap:20px;margin-top:10px}}.hd .c{{width:86px;height:86px;border-radius:50%;background:{A};color:#fff;font-size:50px;font-weight:800;display:flex;align-items:center;justify-content:center}}.hd .t{{font-size:64px;font-weight:800;color:#1f2128}}.hd .t b{{color:{D}}}
.yr{{text-align:center;font-size:27px;color:#555;font-weight:700;margin-top:4px}}
.tg{{align-self:center;margin-top:8px;border-left:6px solid {A};background:{A}14;padding:4px 22px;font-size:31px;font-weight:800;color:{D}}}
.wk{{display:grid;grid-template-columns:repeat(7,1fr);margin:14px 22px 0;border-bottom:2.5px solid {A};text-align:center;font-size:29px;font-weight:800;color:#666;padding-bottom:4px}}
.gr{{display:grid;grid-template-columns:repeat(7,1fr);margin:0 22px;border-bottom:1px solid #e4e4e4}}
.cell{{height:127px;text-align:center;padding-top:3px;box-sizing:border-box}}.cell .dot{{margin:0 auto;width:98px;height:98px;font-size:42px;line-height:1;flex-direction:column}}.cell .dot small{{font-size:19px;font-weight:700;margin-top:2px;opacity:.9}}.cell .lb{{font-size:21px;font-weight:800;margin-top:0}}
.cell .pl{{width:98px;height:98px;margin:0 auto;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:42px;color:#555}}.cell .pl small{{font-size:19px;color:#777;margin-top:2px}}
.sm{{margin:8px 22px 0;background:{A}14;padding:8px 20px;font-size:26px;line-height:1.4;font-weight:700}}.sm b{{font-weight:800}}
.row{{display:flex;align-items:center;padding:12px 22px;gap:22px;flex:1}}.row:nth-child(even){{background:{A}14}}
.rc{{width:128px;text-align:center}}.rc .c{{width:122px;height:122px;border-radius:50%;background:{A};color:#fff;font-size:52px;font-weight:800;display:flex;align-items:center;justify-content:center;margin:0 auto}}.rc .y{{font-size:25px;font-weight:700;color:#444;margin-top:2px}}
.rb{{flex:1}}.rb .t{{font-size:40px;font-weight:800;color:#1f2128;line-height:1.3}}.rb .t u{{text-decoration:none;display:inline-block;background:{D};color:#fff;font-size:23px;padding:1px 10px;margin-right:12px;vertical-align:6px;border-radius:3px}}.rb .d{{font-size:28px;line-height:1.45;font-weight:700;color:#333;margin-top:3px}}.rb .g{{font-size:28px;font-weight:800;color:{D};margin-top:3px}}.rb .g u{{text-decoration:none;border:1.5px solid {D};border-radius:12px;font-size:20px;padding:0 9px;margin-right:9px}}
"""
def doc(A,D,body): return f'<html><head><meta charset=utf-8><style>{css(A,D)}</style></head><body><div class=top></div><div class=bot></div><div class=w>{body}</div></body></html>'
def cover(k):
    sam,order,A,D,_=G[k];ys=lambda z:', '.join(map(str,YEARS[z]))
    names=', '.join(NM[z] for z in order)
    rows=[('7','대길','dg','六合','육합','내 띠와 짝을 이루는 날','계약, 고백, 큰 부탁은 이날로'),('7','길','gi','三合','삼합','같은 편이 힘을 보태는 날','사람을 만나고 일을 밀어붙여라'),('7','평','py','—','무관','큰 흐름이 없는 무난한 날','하던 일을 차분히 이어 가라'),('7','흉','hy','刑害','형, 해, 원진','은근히 부딪히는 날','말을 아끼고 서두르지 마라'),('7','대흉','dh','沖','충','정면으로 충돌하는 날','다툼, 지출, 서명은 미뤄라')]
    tr=''.join(f'<div class=lg><div style="width:100px;display:flex;justify-content:center"><div class="dot {c}">{n}</div></div><div class=nm style="color:{"#c0392b" if nm=="대흉" else A if nm in("길","대길") else "#888"}">{nm}</div><div class=hj>{hj}<i>{hk}</i></div><div class=ds>{a}<i>{b}</i></div></div>' for n,nm,c,hj,hk,a,b in rows)
    pk=''.join(f'<div class=pk><div class=c>{z}</div><div class=n>{NM[z]}</div><div class=y>{ys(z)}</div><div class=p>달력 {2+2*i}p, 생년별 {3+2*i}p</div></div>' for i,z in enumerate(order))
    b=f'''<div class=brand>능 파 명 리</div><div class=pill>{sam} 삼합</div><div class=big>{names}</div><div class=big2>1월 길흉 달력</div>
<div class=box>1월 1~4일은 경자월(庚子月), 5일 소한부터 <b>신축월(辛丑月)</b>이 시작된다. 매일 바뀌는 <b>일진의 지지</b>가 내 띠와 합하는지, 충하는지에 따라 하루의 결이 갈린다.</div>
<div class=sh><span class=l>등급 보는 법</span><span class=r>일진 지지 × 내 띠</span></div><div style="display:flex;flex-direction:column;flex:1">{tr}</div>
<div class=sh style="margin-top:8px"><span class=l>내 띠 찾기</span><span class=r>옆으로 넘겨 보세요 →</span></div><div class=pick>{pk}</div>'''
    return doc(A,D,b)
def calpage(k,z):
    sam,order,A,D,_=G[k];days=month_days();first=days[0].weekday()  # Mon=0
    off=(first+1)%7  # Sunday-start
    gl={};cells=''
    for _ in range(off): cells+='<div class=cell></div>'
    for d in days:
        j=ilju(d);g=grade(j[1],z);gl[d.day]=g
        if g=='평': inner=f'<div class=pl>{d.day}<small>{j}</small></div>'
        else:
            cls={'대길':'dg','길':'gi','흉':'hy','대흉':'dh'}[g];col={'대길':D,'길':A,'흉':'#9a7b5a','대흉':'#c0392b'}[g]
            inner=f'<div class="dot {cls}">{d.day}<small>{j}</small></div><div class=lb style="color:{col}">{g}</div>'
        cells+=f'<div class=cell>{inner}</div>'
    while (len(days)+off)%7: 
        cells+='<div class=cell></div>';off+=0;days=days+[None]
    dg=[d for d,g in gl.items() if g=='대길'];dh=[d for d,g in gl.items() if g=='대흉']
    pick=lambda L:[L[0],L[len(L)//2],L[-1]] if len(L)>=3 else L
    ac=['계약, 고백','결과 받기','큰 부탁'];ar=['다툼 금지','큰 지출 보류','서명 미루기']
    s1='대길일 '+', '.join(f'{d}일 {ac[i]}' for i,d in enumerate(pick(dg)))
    s2='대흉일 '+', '.join(f'{d}일 {ar[i]}' for i,d in enumerate(pick(dh)))
    s3=f'한마디 좋은 날 {dg[0]}일, 조심할 날 {dh[0]}일. {SAY[z]}'
    wk=''.join(f'<div style="color:{"#c0392b" if i==0 else "#666"}">{c}</div>' for i,c in enumerate('일월화수목금토'))
    b=f'''<div class=brand>능 파 명 리</div><div class=hd><div class=c>{z}</div><div class=t>{NM[z]} <b>1월</b> 길흉 달력</div></div><div class=yr>{', '.join(map(str,YEARS[z]))}년생</div><div class=tg>{TAG[z]}</div>
<div class=wk>{wk}</div><div class=gr>{cells}</div><div class=sm><b style="color:{D}">{s1}</b><br><b style="color:#c0392b">{s2}</b><br><b style="color:#6b5a48">{s3}</b></div><div style="flex:1"></div>{foot(D)}'''
    return doc(A,D,b),gl,dg,dh
def yrpage(k,z):
    sam,order,A,D,_=G[k]
    rows=''
    for y in YEARS[z]:
        g=gz(y);ss=SS[g[0]];t,d1,tip=TT[ss]
        rows+=f'<div class=row><div class=rc><div class=c>{g}</div><div class=y>{y}년생</div></div><div class=rb><div class=t><u>{ss}</u>{t}</div><div class=d>{d1} {SENT2[z]}</div><div class=g><u>개운</u>{tip}</div></div></div>'
    b=f'''<div class=brand>능 파 명 리</div><div class=hd><div class=c>{z}</div><div class=t>{NM[z]} 생년별 <b>1월</b> 운세</div></div>
<div class=box style="margin-top:12px;font-size:28px;padding:10px 22px">1월 신축월(辛丑月)의 천간 <b>신금(辛金)</b>이 태어난 해의 천간과 맺는 <b>십성</b>으로 풀었다. 같은 띠도 생년마다 받는 바람이 다르다.</div>
<div style="display:flex;flex-direction:column;flex:1;margin-top:10px;border-top:2px solid {A}">{rows}</div>{foot(D)}'''
    return doc(A,D,b)
def caption(k,info):
    sam,order,A,D,_=G[k];names=', '.join(NM[z] for z in order)
    L=[f'🍀{names} 1월 길흉 달력🍀','','✨️복채는 좋아요로 부탁드립니다.✨️','',f'{sam} 삼합 띠의 1월 길흉 달력과 생년별 1월 운세입니다.','1월 1~4일은 경자월(庚子月), 5일 소한부터 신축월(辛丑月)이 시작됩니다.','매일 바뀌는 일진이 내 띠와 합하는지, 충하는지에 따라 하루의 결이 달라집니다.','']
    L+=[f'{NM[z]} : '+', '.join(map(str,YEARS[z]))+'년생' for z in order]
    L+=['','📅 대길 : 계약, 고백, 큰 부탁은 이날','📅 길 : 사람을 만나고 일을 밀어붙이는 날','📅 평 : 무난한 날','📅 흉 : 말을 아끼고 서두르지 않는 날','📅 대흉 : 다툼, 지출, 서명은 미루는 날','','길일에 큰일을 몰고, 흉일엔 한 템포 쉬어 가세요.','','내 띠가 있다면 팔로우와 좋아요, 저장 해주세요.','','🙏 간절한 소원이 있다면 댓글에 남겨주세요.','#사주 #운세 #신년운세 #대박 #명언']
    return '\n'.join(L)+'\n'
async def render(pages,out):
    from playwright.async_api import async_playwright
    from PIL import Image
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        for n,(name,h) in enumerate(pages):
            fn=f'{out}/p{n}.html';open(fn,'w').write(h)
            await pg.goto('file://'+fn);await pg.wait_for_timeout(1200)
            ov=await pg.evaluate("document.querySelector('.w').scrollHeight>document.querySelector('.w').clientHeight+2")
            if ov: print('OVERFLOW',out,name)
            await pg.screenshot(path=f'{out}/{name}.png');os.remove(fn)
            Image.open(f'{out}/{name}.png').convert('RGB').save(f'{out}/{name}.jpg',quality=93);os.remove(f'{out}/{name}.png')
        await br.close()
if __name__=='__main__':
    for k in (sys.argv[1:] or list(G)):
        sam,order,A,D,src=G[k];out=os.path.join(R,k);os.makedirs(out,exist_ok=True)
        pages=[('01',cover(k))];info={}
        for i,z in enumerate(order):
            h,gl,dg,dh=calpage(k,z);pages.append((f'0{2+2*i}',h));pages.append((f'0{3+2*i}',yrpage(k,z)));info[z]=(dg,dh)
        asyncio.run(render(pages,out))
        shutil.copy(os.path.join(R,src,'08.jpg'),os.path.join(out,'08.jpg'))
        open(os.path.join(out,'caption.txt'),'w').write(caption(k,info));print('ok',k,{NM[z]:(len(v[0]),len(v[1])) for z,v in info.items()})
