import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "무토 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_mu_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">무토 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 상관",
  "월간의 신금은 큰 산에서 캐낸 보석으로 무토에게 상관이 됩니다. 상관은 말, 기술, 아이디어, 표현을 뜻합니다. 묵묵하던 무토의 재주가 겉으로 드러나 기획과 발표에서 빛을 봅니다. 다만 바른말이 날카롭게 나오기 쉽습니다. 여성에게는 자녀의 자리이기도 합니다.",
  "묵묵하던 무토의 재주가 겉으로 드러나 기획과 발표에서 빛을 봅니다."),
 ("丑", "월지 축토(丑), 겁재이자 귀인",
  "월지 축토는 큰 산에 더해지는 언 땅으로 겁재에 해당합니다. 겁재는 경쟁자, 동료, 함께 나눠야 하는 돈을 뜻합니다. 동시에 축토는 무토의 천을귀인이라, 경쟁자처럼 보이던 사람이 결정적인 순간에 도움을 주기도 합니다. 고집이 세지기 쉬우니 한발 물러서는 여유를 가지세요.",
  "경쟁자처럼 보이던 사람이 결정적인 순간에 도움을 주기도 합니다."),
 ("午", "병오년의 문서운, 축오 원진",
  "2026년 병오(丙午)는 무토를 데워 주는 불로 문서, 자격, 후원, 어머니를 뜻합니다. 한겨울 산에 꼭 필요한 온기입니다. 다만 이달의 축토와 한 해의 오화가 원진으로 엇갈려 계약이나 서류 조건이 어긋나기 쉬우니, 도장 찍기 전에 한 번 더 확인하세요.",
  "도장 찍기 전에 한 번 더 확인하세요."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 무토에게 어떤 달일까", "언 땅이 쌓인 겨울 큰 산의 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 상관의 기운이 살아나 새해 아이디어와 개선안이 떠오르는 때입니다. 기획서, 제안, 발표처럼 생각을 꺼내는 일에 운이 붙습니다. 다만 윗사람의 방식을 비판하는 말은 아끼고 대안을 함께 내놓으세요.",
  "기획서, 제안, 발표처럼 생각을 꺼내는 일에 운이 붙습니다."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 겁재의 기운이 깊어집니다. 경조사비, 모임 비용, 돈을 빌려 달라는 부탁처럼 돈이 나갈 일이 늘어납니다. 지출 한도를 정해 두면 흔들리지 않고, 이 무렵 만나는 사람 중에 귀한 도움을 주는 이가 있습니다.",
  "지출 한도를 정해 두면 흔들리지 않고"),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 문서운과 경쟁이 함께 커집니다. 새해에 할 계약, 이사, 자격 준비를 이 기간에 미리 점검해 두세요. 설을 앞두고 가족 모임이 많아지니 집안 어른과의 대화도 넉넉하게 준비하세요.",
  "새해에 할 계약, 이사, 자격 준비를 이 기간에 미리 점검해 두세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("무자(戊子)", "子", "돈이 묶이기 쉬워 흐름을 살피는 달", [
   ("일, 직장", "일지 자수는 무토의 정재인데, 이달의 축토와 자축(子丑)으로 합을 이뤄 돈과 일이 남과 얽히기 쉽습니다. 공동 업무, 팀 예산, 나눠 받는 성과처럼 내 몫이 분명하지 않은 일이 생깁니다. 역할과 몫을 처음부터 정리해 두세요.", "역할과 몫을 처음부터 정리해 두세요."),
   ("재물", "들어올 돈이 늦어지거나 다른 일에 묶이기 쉽습니다. 큰 지출은 미루고 받을 돈의 날짜를 확인하세요. 적금처럼 묶어 두는 돈은 오히려 잘 모입니다.", "큰 지출은 미루고 받을 돈의 날짜를 확인하세요."),
   ("관계, 애정", "남성은 아내, 연인과 가까워지는 시기이지만 주변 사람의 말에 휘둘리지 않게 둘만의 시간을 지키세요. 여성은 아버지나 집안 어른과 돈 이야기가 오갈 수 있습니다.", None),
   ("건강, 주의", "한 해의 오화와 일지 자수가 부딪히는 해라 마음이 들뜨고 몸은 차갑기 쉽습니다. 따뜻하게 입고, 저녁 일정은 줄이세요.", None)],
  "내 몫은 처음부터 정해 두세요."),
 ("무인(戊寅)", "寅", "압박이 자리와 문서로 바뀌는 달", [
   ("일, 직장", "일지 인목은 무토의 편관으로 책임과 압박을 뜻하지만, 한 해의 오화와 인오(寅午)로 합을 이뤄 그 압박이 문서와 자리로 바뀝니다. 승진, 발령, 자격 취득, 중요한 결재에서 좋은 결과가 나옵니다. 맡은 일을 끝까지 책임지면 크게 인정받습니다.", "승진, 발령, 자격 취득, 중요한 결재에서 좋은 결과가 나옵니다."),
   ("재물", "큰돈보다 자리와 명예가 먼저 오는 달입니다. 수당, 지원금처럼 문서로 받는 돈을 챙기고, 회사 일로 쓴 비용은 영수증을 꼭 남기세요.", None),
   ("관계, 애정", "여성은 듬직한 사람과의 인연이 깊어지기 쉽습니다. 어머니나 윗사람의 조언이 큰 힘이 되니 고민을 나눠 보세요.", "어머니나 윗사람의 조언이 큰 힘이 되니 고민을 나눠 보세요."),
   ("건강, 주의", "책임감에 긴장이 쌓여 어깨와 위장이 뻣뻣해지기 쉽습니다. 식사 시간을 지키고 가볍게 걸으세요.", None)],
  "무거운 책임이 새 자리가 됩니다."),
 ("무진(戊辰)", "辰", "고집을 내려놓아야 길이 열리는 달", [
   ("일, 직장", "일지 진토와 이달의 축토가 모두 흙이라 산이 더 무거워지는 모습입니다. 자기 방식이 강해져 동료와 부딪히기 쉽고, 축진(丑辰)이 서로 깨뜨려 계획이 바뀌기도 합니다. 내 의견만 고집하기보다 협의로 풀면 일이 빨라집니다.", "내 의견만 고집하기보다 협의로 풀면 일이 빨라집니다."),
   ("재물", "함께 쓰는 돈, 나눠 내는 돈이 늘어나는 달입니다. 친구, 지인과의 돈거래나 보증은 정중히 거절하세요. 계약 조건이 바뀌지 않았는지도 확인하세요.", "친구, 지인과의 돈거래나 보증은 정중히 거절하세요."),
   ("관계, 애정", "믿음직한 모습이 장점이지만 말이 적어 오해가 생길 수 있습니다. 가까운 사람에게는 마음을 한마디 더 표현하세요.", None),
   ("건강, 주의", "몸이 무겁고 소화가 더디기 쉽습니다. 기름진 음식과 야식을 줄이고 가볍게 몸을 움직이세요.", None)],
  "고집을 내려놓으면 길이 넓어집니다."),
 ("무오(戊午)", "午", "문서와 감정이 엇갈리기 쉬운 달", [
   ("일, 직장", "일지 오화가 한 해의 오화와 겹치고 이달의 축토와는 원진으로 엇갈립니다. 서류, 결재, 계약 조건이 생각과 다르게 흘러가 마음이 답답해지기 쉽습니다. 중요한 서류는 두 번 확인하고, 감정이 오를 때는 결정을 미루세요.", "중요한 서류는 두 번 확인하고, 감정이 오를 때는 결정을 미루세요."),
   ("재물", "자존심 때문에 쓰는 돈, 경쟁심에 쓰는 돈이 늘기 쉽습니다. 큰 구매와 투자는 입춘 뒤로 미루고, 돈 빌려주는 일은 피하세요.", None),
   ("관계, 애정", "일지는 배우자 자리라 사소한 말이 서운함으로 번지기 쉬운 일주입니다. 이기려 하기보다 먼저 들어 주면 관계가 편안해집니다.", "사소한 말이 서운함으로 번지기 쉬운 일주입니다."),
   ("건강, 주의", "열이 위로 오르고 마음이 급해지기 쉽습니다. 화가 날 때는 잠시 자리를 피하고, 잠을 충분히 자세요.", None)],
  "급할수록 서류를 다시 보세요."),
 ("무신(戊申)", "申", "재주가 결과물로 쏟아지는 달", [
   ("일, 직장", "일지 신금은 무토의 식신으로, 이달의 신금과 함께 재주와 표현의 기운이 크게 살아납니다. 기술, 콘텐츠, 강의, 제작처럼 결과물을 내놓는 일에서 성과가 납니다. 이달에 만든 결과물이 새해의 이력이 됩니다.", "이달에 만든 결과물이 새해의 이력이 됩니다."),
   ("재물", "재주가 수입으로 이어지는 흐름입니다. 부업, 추가 작업, 강의 의뢰가 들어오면 조건을 확인하고 받아도 좋습니다. 단가를 한 번 올려 볼 만한 달입니다.", "단가를 한 번 올려 볼 만한 달입니다."),
   ("관계, 애정", "말솜씨가 좋아져 사람들이 모입니다. 다만 농담이 지나치면 가까운 사람이 상처받을 수 있으니 수위를 조절하세요. 여성은 자녀와의 시간이 늘어납니다.", None),
   ("건강, 주의", "일을 벌이다 보면 체력이 빠르게 줄어듭니다. 찬 바람에 기관지와 목을 따뜻하게 지키세요.", None)],
  "만든 만큼 이력이 됩니다."),
 ("무술(戊戌)", "戌", "약속과 역할을 단단히 정리하는 달", [
   ("일, 직장", "일지 술토와 이달의 축토가 축술(丑戌)로 부딪혀 맡은 일의 조건이나 담당이 바뀌기 쉽습니다. 동료와 역할을 두고 신경전이 생길 수 있으니 말로 한 약속은 문서로 남기세요. 귀인의 도움이 있어 큰 탈 없이 넘어갑니다.", "말로 한 약속은 문서로 남기세요."),
   ("재물", "다가오는 정미년에 미토까지 더해지면 변동이 더 커지니, 묵은 정산과 애매한 돈 약속은 입춘 전에 끝내세요. 공동 투자는 쉬어 가는 편이 좋습니다.", "묵은 정산과 애매한 돈 약속은 입춘 전에 끝내세요."),
   ("관계, 애정", "책임감이 강해 혼자 짊어지는 일이 많습니다. 가족에게 힘든 점을 솔직하게 나누면 오히려 관계가 가까워집니다.", None),
   ("건강, 주의", "속이 답답하면 소화가 더뎌지기 쉽습니다. 걷는 시간을 늘리고, 미끄러운 길에서는 서두르지 마세요.", None)],
  "약속은 문서로 다지세요."),
]

RATE = {"무자(戊子)": (3, [3, 3, 3, 2]), "무인(戊寅)": (4, [5, 3, 3, 3]), "무진(戊辰)": (3, [3, 2, 3, 3]),
        "무오(戊午)": (2, [3, 2, 2, 3]), "무신(戊申)": (4, [4, 4, 3, 3]), "무술(戊戌)": (3, [3, 2, 3, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("戊", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_mu_sinchuk")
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
