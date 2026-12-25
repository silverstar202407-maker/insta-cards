import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "기토 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_gi_sinchuk", "img")
img = {"cover": url(os.path.join(HERE, "cover_example.png")), "outro": url(os.path.join(HERE, "cover_example.png"))}
for k in list(img):
    for e in ("png", "jpg"):
        f = os.path.join(IMGDIR, f"{k}.{e}")
        if os.path.exists(f):
            img[k] = url(f)


def bd(ch, w=84):
    return f'<img src="{url(os.path.join(HERE, "badges", "%d.png" % ord(ch)))}" style="width:{w}px;height:{w}px;object-fit:contain;display:block;flex-shrink:0">'


def header(right):
    return (f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid #cfc6b6;padding-bottom:16px">'
            f'<p style="margin:0;font-size:26px;font-weight:700;color:#141414">{HEAD} <span style="color:{GOLD};margin-left:6px">PREMIUM</span></p>'
            f'<p style="margin:0;font-size:26px;font-weight:500;color:#555">{right}</p></div>')


def body(t, hl, size=29):
    return f'<p style="margin:0;font-size:{size}px;line-height:1.6;color:#2b2b2b;word-break:keep-all">{mark(t, hl, P["hl"]) if hl else t}</p>'


def textpage(right, top, inner, tight=False):
    pad, g = ("40px 64px 40px", 20) if tight else ("54px 70px 50px", 30)
    return page(
        f'<div style="flex-grow:1;background:#f6f2ea;padding:{pad};box-sizing:border-box;display:flex;flex-direction:column;gap:{g}px">'
        + header(right) + top +
        f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:{14 if tight else 20}px">{inner}</div></div>', P["pri"])


def title(t, sub):
    return (f'<div style="display:flex;flex-direction:column;gap:8px"><h1 style="margin:0;font-size:58px;line-height:1.2;font-weight:900;color:#141414;letter-spacing:-2px">{t}</h1>'
            f'<p style="margin:0;font-size:32px;font-weight:700;color:{GOLD}">{sub}</p></div>')


SEP = '<div style="height:1.5px;background:#ddd5c6"></div>'


def cover():
    return page(
        f'<div style="position:relative;flex-grow:1;background:#f6f2ea;overflow:hidden">'
        f'<img src="{img["cover"]}" style="position:absolute;top:0;left:-127px;width:1334px;height:1000px;display:block;-webkit-mask-image:linear-gradient(to bottom,#000 72%,transparent 100%);mask-image:linear-gradient(to bottom,#000 72%,transparent 100%)">'
        f'<div style="position:absolute;left:0;top:560px;width:1080px;height:754px;background:linear-gradient(to bottom,rgba(246,242,234,0) 0%,rgba(246,242,234,0.45) 40%,rgba(246,242,234,0.6) 65%,rgba(246,242,234,0.7) 100%)"></div>'
        f'<div style="position:absolute;left:0;right:0;top:800px;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:0 60px 10px;box-sizing:border-box">'
        f'<div style="display:flex;gap:14px;align-items:center">'
        f'<p style="margin:0;font-size:28px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:40px;padding:9px 30px;letter-spacing:2px">도요시절</p>'
        f'<p style="margin:0;font-size:28px;font-weight:900;color:{P["pri"]};background:linear-gradient(90deg,#e9cf8f,#c99a45);border-radius:40px;padding:9px 30px">★ 구독자 전용 프리미엄 운세</p></div>'
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">기토 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 식신",
  "월간의 신금은 기토의 밭에서 거둔 단단한 낟알로 식신이 됩니다. 식신은 일솜씨, 꾸준한 생산, 먹을 복을 뜻합니다. 손에 익은 일을 차근차근 해내면 결과물이 쌓이고, 그 결과물이 다음 기회를 불러옵니다. 여성에게는 자녀의 자리이기도 합니다.",
  "손에 익은 일을 차근차근 해내면 결과물이 쌓이고"),
 ("丑", "월지 축토(丑), 비견",
  "월지 축토는 기토와 같은 흙으로 비견에 해당합니다. 비견은 동료, 친구, 나와 닮은 경쟁자를 뜻합니다. 언 땅이라 움직임은 더디지만 함께하는 사람들과 힘을 모으기 좋은 때입니다. 축토 속에는 숨은 돈도 있어 함께 나누는 돈 문제는 미리 분명히 하세요.",
  "함께하는 사람들과 힘을 모으기 좋은 때입니다."),
 ("午", "병오년의 햇볕, 축오 원진",
  "2026년 병오(丙午)는 언 밭을 녹이는 햇볕으로 문서, 자격, 후원, 어머니를 뜻합니다. 한겨울 기토에게 꼭 필요한 온기라 배움과 도움이 이어집니다. 다만 이달의 축토와 한 해의 오화가 원진으로 엇갈려 도와주는 사람과 동료 사이에서 서운함이 생기기 쉬우니 중간에서 말을 아끼세요.",
  "배움과 도움이 이어집니다."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 기토에게 어떤 달일까", "눈 덮인 들녘이 힘을 모으는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 식신의 기운이 들어와 손에 익은 일이 잘 풀리는 때입니다. 새해 계획은 크게 세우기보다 매일 할 수 있는 작은 습관으로 시작하세요. 실무, 요리, 제작, 상담처럼 꾸준함이 필요한 일에서 좋은 평가를 받습니다.",
  "새해 계획은 크게 세우기보다 매일 할 수 있는 작은 습관으로 시작하세요."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 비견의 기운이 깊어집니다. 모임, 회비, 공동 지출처럼 함께 쓰는 돈이 늘어나는 때입니다. 미뤄 둔 정산이나 숨어 있던 돈을 찾아 정리하면 생각보다 실속이 남습니다.",
  "미뤄 둔 정산이나 숨어 있던 돈을 찾아 정리하면 생각보다 실속이 남습니다."),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 축토와 미토가 부딪히는 변화의 해가 열립니다. 이사, 계약, 자리 이동처럼 새해에 바뀔 수 있는 일을 이 기간에 미리 점검해 두세요. 설을 앞두고 가족과 보내는 시간을 넉넉히 잡으세요.",
  "새해에 바뀔 수 있는 일을 이 기간에 미리 점검해 두세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("기축(己丑)", "丑", "같은 기운이 겹쳐 고집을 조심하는 달", [
   ("일, 직장", "일지와 월지가 모두 축토라 나와 같은 기운이 두 배가 됩니다. 맡은 일을 끝까지 해내는 끈기는 강해지지만, 내 방식만 고집하면 동료와 부딪히기 쉽습니다. 협의로 풀면 오히려 일이 빨라집니다.", "협의로 풀면 오히려 일이 빨라집니다."),
   ("재물", "함께 쓰는 돈과 나눠 내는 돈이 늘어 지출이 쉽게 커집니다. 친구, 지인과의 돈거래나 공동 구매는 신중하게 판단하세요. 이달은 버는 것보다 지키는 것이 남습니다.", "이달은 버는 것보다 지키는 것이 남습니다."),
   ("관계, 애정", "친구, 동료와 어울릴 일이 많아지지만 경쟁심도 함께 커집니다. 남성은 아내, 연인에게 소홀해지기 쉬우니 주말 하루는 비워 두세요.", None),
   ("건강, 주의", "몸이 차고 무거워 소화가 더디기 쉽습니다. 따뜻한 음식으로 속을 데우고 가볍게 걸으세요.", None)],
  "고집 대신 협의로 가세요."),
 ("기묘(己卯)", "卯", "책임은 커지고 동료가 받쳐 주는 달", [
   ("일, 직장", "일지 묘목은 기토의 편관으로 책임과 압박을 뜻합니다. 새해 첫 달부터 맡는 일이 늘어 버겁게 느껴질 수 있지만, 이달의 비견이 동료의 도움으로 그 무게를 나눠 줍니다. 혼자 다 하려 하지 말고 함께 나누세요.", "혼자 다 하려 하지 말고 함께 나누세요."),
   ("재물", "큰 수익보다 정해진 수입을 지키는 달입니다. 성과 보상 조건을 확인해 두고, 스트레스로 쓰는 지출이 늘지 않게 예산을 정해 두세요.", None),
   ("관계, 애정", "여성은 듬직한 사람과의 인연이 깊어지기 쉽습니다. 다만 한 해의 오화와 일지 묘목이 어긋나 가까운 사이에 말실수가 생길 수 있으니 농담은 가려서 하세요.", None),
   ("건강, 주의", "긴장이 쌓여 어깨와 위장이 뻣뻣해지기 쉽습니다. 식사 시간을 지키고 잠을 충분히 자세요.", "식사 시간을 지키고 잠을 충분히 자세요.")],
  "무거운 짐은 나눠 들면 가볍습니다."),
 ("기사(己巳)", "巳", "배운 것이 결과물로 이어지는 달", [
   ("일, 직장", "일지 사화가 언 밭을 데우는 햇볕이 되어 추운 달에도 기운이 살아납니다. 이달의 축토와 사축(巳丑)으로 합을 이뤄 배운 것과 준비한 것이 결과물로 이어집니다. 자격, 공부, 기획한 일을 실제로 내놓기 좋은 달입니다.", "배운 것과 준비한 것이 결과물로 이어집니다."),
   ("재물", "재주와 지식이 수입으로 이어지는 흐름입니다. 강의, 상담, 작업 의뢰가 들어오면 조건을 확인하고 받아도 좋습니다. 교육비처럼 나에게 하는 투자도 아깝지 않습니다.", "재주와 지식이 수입으로 이어지는 흐름입니다."),
   ("관계, 애정", "어머니나 스승처럼 나를 아껴 주는 사람의 도움이 큽니다. 고마운 분께 새해 인사를 먼저 드리면 좋은 소식이 돌아옵니다.", None),
   ("건강, 주의", "기운은 좋지만 생각이 많아 잠이 얕아지기 쉽습니다. 밤에는 화면을 멀리하고 따뜻한 차로 마음을 풀어 주세요.", None)],
  "준비한 것을 꺼내 보이세요."),
 ("기미(己未)", "未", "흔들리는 땅에서 중심을 지키는 달", [
   ("일, 직장", "일지 미토와 이달의 축토가 축미(丑未)로 정면으로 부딪혀 일하는 환경이나 역할이 바뀌기 쉽습니다. 동료와 의견이 크게 갈릴 수 있으니 감정보다 기록으로 대응하세요. 새해 정미년에도 변화가 이어지니 미리 대비하세요.", "감정보다 기록으로 대응하세요."),
   ("재물", "예상 밖 지출과 정산 변동이 생기기 쉽습니다. 큰 투자와 계약은 입춘 뒤로 미루고 비상금을 따로 지켜 두세요. 돈 빌려주는 일은 피하세요.", "큰 투자와 계약은 입춘 뒤로 미루고 비상금을 따로 지켜 두세요."),
   ("관계, 애정", "일지는 배우자 자리라 사소한 일로 가족, 연인과 의견이 엇갈릴 수 있습니다. 결론보다 마음을 먼저 나누세요.", None),
   ("건강, 주의", "마음이 분주해 소화가 잘 안되기 쉽습니다. 이동할 때는 미끄러운 길을 조심하고 일정은 넉넉하게 잡으세요.", None)],
  "흔들릴수록 기록을 남기세요."),
 ("기유(己酉)", "酉", "솜씨가 무르익어 열매를 맺는 달", [
   ("일, 직장", "일지 유금은 기토의 식신으로, 이달의 신금과 축토가 유축(酉丑)으로 합을 이뤄 솜씨와 생산의 기운이 크게 모입니다. 제작, 실무, 서비스처럼 결과물을 내는 일에서 칭찬받고 평판이 쌓입니다.", "결과물을 내는 일에서 칭찬받고 평판이 쌓입니다."),
   ("재물", "일한 만큼 돈이 따라오는 달입니다. 부업이나 추가 작업 의뢰가 이어지니 단가를 한 번 올려 볼 만합니다. 꾸준히 모으는 저축도 잘 쌓입니다.", "부업이나 추가 작업 의뢰가 이어지니 단가를 한 번 올려 볼 만합니다."),
   ("관계, 애정", "베풀기를 좋아해 주변에 사람이 모이고 분위기가 따뜻해집니다. 여성은 자녀와의 시간이 즐거워지는 달입니다.", None),
   ("건강, 주의", "기운이 밖으로 많이 빠져나가 쉽게 지칩니다. 끼니를 거르지 말고 찬 바람에 목과 기관지를 따뜻하게 지키세요.", None)],
  "만든 만큼 평판이 됩니다."),
 ("기해(己亥)", "亥", "숨은 돈이 모여드는 달", [
   ("일, 직장", "일지 해수는 기토의 정재로, 이달의 축토와 함께 물의 기운이 모여 돈과 관련된 일이 늘어납니다. 예산, 정산, 영업처럼 숫자를 다루는 일에서 실속을 챙길 수 있습니다. 다만 동료와 몫이 겹치지 않게 역할을 분명히 하세요.", "동료와 몫이 겹치지 않게 역할을 분명히 하세요."),
   ("재물", "미뤄 둔 정산, 환급, 묵은 돈이 들어오기 쉬운 달입니다. 다만 들어온 돈을 함께 나누자는 사람도 생기니 목돈은 따로 묶어 두세요.", "미뤄 둔 정산, 환급, 묵은 돈이 들어오기 쉬운 달입니다."),
   ("관계, 애정", "남성은 아내, 연인과 함께 돈 계획을 세우면 관계가 더 단단해집니다. 여성은 아버지나 집안 어른과 돈 이야기가 오갈 수 있습니다.", None),
   ("건강, 주의", "찬 물의 기운이 많아 몸이 쉽게 붓고 차가워집니다. 따뜻한 물을 자주 마시고 하체를 따뜻하게 하세요.", None)],
  "들어온 돈은 따로 묶어 두세요."),
]

RATE = {"기축(己丑)": (3, [3, 2, 3, 3]), "기묘(己卯)": (3, [4, 3, 3, 2]), "기사(己巳)": (4, [4, 4, 3, 4]),
        "기미(己未)": (2, [3, 2, 2, 3]), "기유(己酉)": (4, [4, 4, 4, 3]), "기해(己亥)": (3, [3, 4, 3, 2])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("己", 100)}{bd(ji, 100)}'
           f'<div style="display:flex;flex-direction:column;gap:6px;margin-left:8px"><div style="display:flex;align-items:center;gap:18px">'
           f'<h1 style="margin:0;font-size:54px;line-height:1.15;font-weight:900;color:#141414;letter-spacing:-2px">{name} 일주</h1>'
           f'<span style="display:flex;align-items:center;gap:8px;background:{P["pri"]};border-radius:30px;padding:4px 16px">{stars(tot, 26)}'
           f'<b style="font-size:24px;color:#fff">{tot} / 5</b></span></div>'
           f'<p style="margin:0;font-size:31px;font-weight:700;color:{GOLD};letter-spacing:-0.5px">{head}</p></div></div>')
    boxes = "".join(
        f'<div style="background:#fff;border:1.5px solid #e2dacb;border-left:8px solid {ICON[lab]};border-radius:16px;padding:14px 22px 16px;display:flex;flex-direction:column;gap:6px;box-sizing:border-box">'
        f'<div style="display:flex;align-items:center;justify-content:space-between">'
        f'<span style="font-size:27px;font-weight:900;color:{ICON[lab]}">{lab}</span>{stars(r, 24)}</div>'
        f'<p style="margin:0;font-size:26px;line-height:1.5;color:#2b2b2b;word-break:keep-all">{mark(t, hl, P["hl"]) if hl else t}</p></div>'
        for (lab, t, hl), r in zip(rows, sub))
    col = f'<div style="display:flex;flex-direction:column;gap:12px">{boxes}</div>'
    tipb = (f'<div style="background:{P["pri"]};border-radius:16px;padding:14px 24px;display:flex;align-items:center;gap:16px">'
            f'<span style="font-size:24px;font-weight:900;color:{P["pri"]};background:#e9cf8f;border-radius:30px;padding:3px 14px;flex-shrink:0">한 줄 조언</span>'
            f'<p style="margin:0;font-size:29px;font-weight:700;color:#fff">{tip}</p></div>')
    return textpage(f"일주별 운세, {i:02d} / 06", top, col + tipb, tight=True)


pages = [("01_표지", cover()), ("02_신축월", info()), ("03_이달의_흐름", flow())]
for i, J in enumerate(IJ, 1):
    pages.append((f"{i + 3:02d}_{J[0][:2]}일주", ilju(i, *J)))
pages.append(("10_신년운세_안내", M.outro({"header": HEAD}, P, img, dict(M.DEFAULT_POS, outro="center 50%"))))

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_gi_sinchuk")
os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    if f.endswith(".png"):
        os.remove(os.path.join(out, f))
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for name, h in pages:
        f = os.path.join(out, name + ".html")
        open(f, "w", encoding="utf-8").write(h)
        pg.goto("file://" + f)
        pg.wait_for_timeout(400)
        over = pg.evaluate("() => [...document.querySelectorAll('p,h1,h2')].filter(p => p.scrollWidth > p.clientWidth + 1).map(p => p.textContent)")
        bottom = pg.evaluate("() => Math.max(...[...document.querySelectorAll('p,span,div')].map(e => e.getBoundingClientRect().bottom))")
        print(name, "bottom", int(bottom), end=" ")
        print(name, "tall", pg.evaluate("() => document.body.scrollHeight"), over or "")
        pg.screenshot(path=os.path.join(out, name + ".png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        os.remove(f)
    b.close()
