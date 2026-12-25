import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "병화 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_byeong_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">병화 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 정재 · 병신합",
  "월간의 신금은 햇볕에 반짝이는 보석으로 병화에게 정재가 됩니다. 정재는 월급, 정산, 저축처럼 성실하게 모으는 돈입니다. 병신합으로 일간과 돈이 끈끈하게 묶여 수입을 챙기기 좋은 반면, 돈 생각에 마음이 쏠려 다른 일을 놓치기 쉽습니다. 남성에게는 아내, 연인의 자리입니다.",
  "수입을 챙기기 좋은 반면, 돈 생각에 마음이 쏠려 다른 일을 놓치기 쉽습니다."),
 ("丑", "월지 축토(丑), 상관",
  "월지 축토는 병화가 데우는 젖은 겨울 흙으로 상관에 해당합니다. 상관은 말, 기술, 아이디어, 표현을 뜻합니다. 다만 젖은 흙이 햇빛을 머금어 가리듯, 애쓴 만큼 빛이 바로 드러나지 않아 답답할 수 있습니다. 여성에게는 자녀의 자리이기도 합니다.",
  "애쓴 만큼 빛이 바로 드러나지 않아 답답할 수 있습니다."),
 ("午", "병오년의 동료와 경쟁, 축오 원진",
  "2026년 병오(丙午)는 병화와 같은 불로 동료이자 경쟁자를 뜻합니다. 한겨울 해에게는 힘이 되어 주지만, 들어온 돈을 함께 나누자는 사람도 늘어납니다. 이달의 축토와 한 해의 오화가 원진으로 엇갈려 말과 돈 문제로 서운함이 생기기 쉬우니 돈 약속은 분명히 하세요.",
  "돈 약속은 분명히 하세요."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 병화에게 어떤 달일까", "언 땅을 비추는 한겨울 해의 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 상관의 기운이 살아나 새해 아이디어와 계획이 쏟아지는 때입니다. 기획, 콘텐츠, 제안서처럼 머리를 쓰는 일에 운이 붙습니다. 다만 말이 앞서기 쉬우니 회의와 단톡방에서는 한 번 정리한 뒤 이야기하세요.",
  "기획, 콘텐츠, 제안서처럼 머리를 쓰는 일에 운이 붙습니다."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 축토 속 정재의 기운이 깊어집니다. 연말정산, 미수금, 성과급처럼 받을 돈을 챙기기 좋은 때입니다. 받을 돈은 날짜와 금액을 확인해 두고, 빌려준 돈도 이 무렵에 정리하세요.",
  "받을 돈은 날짜와 금액을 확인해 두고"),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 경쟁자와 표현의 기운이 더 커집니다. 함께 일하는 사람과의 역할, 수익 배분, 계약 조건을 이 기간에 미리 정리해 두세요. 설을 앞두고 모임이 많아지니 지출 한도를 정해 두면 좋습니다.",
  "역할, 수익 배분, 계약 조건을 이 기간에 미리 정리해 두세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("병자(丙子)", "子", "조직 안에서 재주를 인정받는 달", [
   ("일, 직장", "일지 자수는 병화의 정관으로, 이달의 축토와 자축(子丑)으로 합을 이룹니다. 직장과 내 재주가 하나로 묶여 회사 안에서 아이디어가 채택되거나 새 업무를 맡게 됩니다. 규칙 안에서 실력을 보이면 윗사람의 신뢰가 커집니다.", "규칙 안에서 실력을 보이면 윗사람의 신뢰가 커집니다."),
   ("재물", "월급과 정해진 수입이 안정적으로 들어옵니다. 큰 수익보다 꾸준함이 남는 달이니 적금이나 자동이체로 모으는 습관을 들이세요.", None),
   ("관계, 애정", "여성은 연인, 배우자와 마음이 잘 맞고 관계가 안정됩니다. 남성은 일 이야기만 하다 서운하게 할 수 있으니 따뜻한 말 한마디를 더하세요.", None),
   ("건강, 주의", "한 해의 오화와 일지 자수가 부딪히는 해라 마음이 들뜨고 몸은 차갑기 쉽습니다. 따뜻하게 입고 잠을 충분히 자세요. 이동할 때는 미끄러운 길을 조심하세요.", "따뜻하게 입고 잠을 충분히 자세요.")],
  "규칙 안에서 빛나세요."),
 ("병인(丙寅)", "寅", "한겨울에도 불씨가 꺼지지 않는 달", [
   ("일, 직장", "일지 인목이 병화에게 땔감이 되어 추운 달에도 기운이 꺾이지 않습니다. 한 해의 오화와 인오(寅午)로 합을 이뤄 추진력과 자신감이 커집니다. 새해 첫 프로젝트를 맡거나 공부, 자격 준비를 시작하기 좋은 달입니다.", "새해 첫 프로젝트를 맡거나 공부, 자격 준비를 시작하기 좋은 달입니다."),
   ("재물", "기운이 충분해 들어온 돈을 지킬 힘이 있습니다. 성과에 따른 보상이나 정산이 순조롭습니다. 다만 기분이 좋아 한턱내는 일이 잦아지니 지출은 계획한 만큼만 하세요.", "성과에 따른 보상이나 정산이 순조롭습니다."),
   ("관계, 애정", "어머니나 윗사람처럼 나를 지지해 주는 사람의 도움이 큽니다. 다만 고집이 세질 수 있으니 가까운 사람의 조언에도 귀를 열어 두세요.", None),
   ("건강, 주의", "기운이 좋은 만큼 일을 몰아서 하기 쉽습니다. 밤늦게까지 무리하지 말고 쉬는 날을 정해 두세요.", None)],
  "불씨가 있을 때 시작하세요."),
 ("병진(丙辰)", "辰", "애쓴 만큼 드러나지 않아 답답한 달", [
   ("일, 직장", "일지 진토와 이달의 축토가 모두 젖은 흙이라 햇빛이 가려지는 모습입니다. 열심히 해도 성과가 바로 보이지 않고, 축진(丑辰)이 서로 깨뜨려 계획이 바뀌기 쉽습니다. 결과를 서두르기보다 과정을 기록해 두면 나중에 인정받습니다.", "결과를 서두르기보다 과정을 기록해 두면 나중에 인정받습니다."),
   ("재물", "재주로 버는 돈은 들어오지만 조건이 바뀌거나 입금이 늦어질 수 있습니다. 계약서와 정산 날짜를 꼭 확인하세요. 큰 지출은 입춘 뒤로 미루세요.", "계약서와 정산 날짜를 꼭 확인하세요."),
   ("관계, 애정", "속마음을 다 꺼내지 못해 오해가 쌓이기 쉽습니다. 서운한 일은 쌓아 두지 말고 가볍게 먼저 이야기하세요.", None),
   ("건강, 주의", "몸이 무겁고 처지기 쉬운 달입니다. 햇볕을 자주 쬐고 가볍게 걸으세요. 위장을 아끼고 야식을 줄이세요.", None)],
  "드러나지 않아도 쌓이고 있습니다."),
 ("병오(丙午)", "午", "경쟁이 커져 내 몫을 지켜야 하는 달", [
   ("일, 직장", "일지 오화가 한 해의 오화와 겹쳐 자존심과 경쟁심이 크게 올라옵니다. 이달의 축토와는 원진으로 엇갈려 동료와 공을 다투는 일이 생기기 쉽습니다. 내 성과는 기록으로 남기고, 감정 섞인 말은 아끼세요.", "내 성과는 기록으로 남기고, 감정 섞인 말은 아끼세요."),
   ("재물", "들어온 돈을 함께 나누자는 사람이 늘어 여섯 일주 중 돈이 가장 새기 쉽습니다. 돈 빌려주기, 보증, 동업 제안은 정중히 거절하세요. 충동 지출도 조심하세요.", "돈 빌려주기, 보증, 동업 제안은 정중히 거절하세요."),
   ("관계, 애정", "일지는 배우자 자리라 사소한 말이 다툼으로 번지기 쉽습니다. 이기려 하기보다 한발 물러서면 관계가 편안해집니다.", None),
   ("건강, 주의", "열이 오르고 마음이 급해지기 쉽습니다. 무리한 운동이나 과음은 피하고, 화가 날 때는 잠시 자리를 피하세요.", None)],
  "이기려 하지 말고 지키세요."),
 ("병신(丙申)", "申", "재주가 돈으로 이어지는 달", [
   ("일, 직장", "일지 신금은 병화의 편재로, 이달의 축토가 신금을 키워 재주가 곧바로 돈이 되는 흐름이 만들어집니다. 영업, 협상, 사업 제안, 부업에서 성과가 납니다. 아이디어를 숫자와 계획으로 정리해 보여 주세요.", "영업, 협상, 사업 제안, 부업에서 성과가 납니다."),
   ("재물", "여섯 일주 중 재물운이 가장 좋습니다. 월급 외 수입, 새 거래처, 성과급처럼 돈 들어올 길이 여러 갈래로 열립니다. 다만 들어온 만큼 나가기 쉬우니 목돈은 따로 묶어 두세요.", "여섯 일주 중 재물운이 가장 좋습니다."),
   ("관계, 애정", "남성은 이성 인연이 활발해지고 소개로 좋은 만남이 생깁니다. 여성은 아버지나 윗세대와 돈 이야기가 오갈 수 있으니 서로의 입장을 먼저 들으세요.", None),
   ("건강, 주의", "바쁘게 움직이다 체력이 떨어지기 쉽습니다. 찬 바람에 기관지가 약해지기 쉬우니 목을 따뜻하게 하세요.", None)],
  "아이디어를 숫자로 보여 주세요."),
 ("병술(丙戌)", "戌", "말과 약속을 단단히 다져야 하는 달", [
   ("일, 직장", "일지 술토는 불의 창고라 추운 달에도 버틸 힘이 있습니다. 다만 이달의 축토와 축술(丑戌)로 부딪혀 업무 조건이나 담당이 바뀌기 쉽습니다. 말로 한 약속은 문서로 다시 확인하고, 인수인계를 꼼꼼히 하세요.", "말로 한 약속은 문서로 다시 확인하고, 인수인계를 꼼꼼히 하세요."),
   ("재물", "다가오는 정미년에 미토까지 더해지면 변동이 더 커지니, 애매한 돈 약속과 묵은 정산은 입춘 전에 끝내세요. 큰 투자는 쉬어 가는 편이 좋습니다.", "애매한 돈 약속과 묵은 정산은 입춘 전에 끝내세요."),
   ("관계, 애정", "책임감 있는 모습이 믿음을 주지만, 바른말이 차갑게 들릴 수 있습니다. 가족과는 결론보다 마음을 먼저 나누세요.", None),
   ("건강, 주의", "속이 답답하면 소화가 잘 안되기 쉽습니다. 가볍게 걷는 시간을 늘리고, 미끄러운 길에서는 서두르지 마세요.", None)],
  "약속은 문서로 다지세요."),
]

RATE = {"병자(丙子)": (3, [4, 3, 3, 2]), "병인(丙寅)": (4, [4, 4, 3, 4]), "병진(丙辰)": (3, [3, 3, 3, 2]),
        "병오(丙午)": (2, [3, 2, 2, 3]), "병신(丙申)": (4, [3, 5, 4, 3]), "병술(丙戌)": (3, [3, 3, 3, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("丙", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_byeong_sinchuk")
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
