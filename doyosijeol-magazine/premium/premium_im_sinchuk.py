import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "임수 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_im_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">임수 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 정인",
  "월간의 신금은 큰 강에 맑은 물을 보태는 샘의 바위로 임수에게 정인이 됩니다. 정인은 문서, 자격, 배움, 어머니, 후원을 뜻합니다. 새해 첫 달에 공부를 시작하거나 중요한 서류를 준비하면 든든한 바탕이 됩니다. 윗사람의 도움도 자연스럽게 닿습니다.",
  "새해 첫 달에 공부를 시작하거나 중요한 서류를 준비하면 든든한 바탕이 됩니다."),
 ("丑", "월지 축토(丑), 정관 · 관인상생",
  "월지 축토는 강물의 둑이 되는 언 땅으로 정관에 해당합니다. 정관은 직장, 직책, 규칙, 평가를 뜻하고 여성에게는 남편, 연인의 자리입니다. 축토가 신금을 낳아 직장과 문서가 서로 돕는 관인상생의 흐름이 만들어져 승진, 자격, 계약에 유리합니다.",
  "승진, 자격, 계약에 유리합니다."),
 ("午", "병오년의 재물, 축오 원진",
  "2026년 병오(丙午)는 겨울 강을 데우는 햇볕으로 임수에게 재물을 뜻합니다. 한 해 내내 돈의 기회가 이어지는 해입니다. 다만 이달의 축토와 한 해의 오화가 원진으로 엇갈려 직장의 규칙과 돈 욕심이 부딪힐 수 있으니, 부업이나 투자는 회사 규정부터 확인하세요.",
  "부업이나 투자는 회사 규정부터 확인하세요."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 임수에게 어떤 달일까", "얼음 강물이 깊이를 더하는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 정관의 기운이 들어와 새해 업무 배치와 목표가 정해지는 때입니다. 처음 정한 약속과 원칙이 한 해의 평판이 되니 마감과 보고를 꼼꼼히 지키세요. 자격시험이나 교육 신청도 이 기간에 해 두면 좋습니다.",
  "처음 정한 약속과 원칙이 한 해의 평판이 되니"),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 축토 속 물의 기운이 깊어집니다. 경쟁자가 눈에 띄고, 돈을 함께 쓰자는 제안이 늘어납니다. 함께 쓰는 돈은 미리 정해 두고, 이 무렵 들어오는 정산과 환급은 날짜를 확인해 챙기세요.",
  "함께 쓰는 돈은 미리 정해 두고"),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 재물과 인연의 기회가 커지지만, 축토와 미토가 부딪혀 직장과 자리의 변화도 함께 옵니다. 새해 이직, 계약, 큰 지출 계획을 이 기간에 미리 점검해 두세요.",
  "새해 이직, 계약, 큰 지출 계획을 이 기간에 미리 점검해 두세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("임자(壬子)", "子", "넘치는 기운을 규칙 안에 담는 달", [
   ("일, 직장", "일지 자수는 임수의 겁재로 경쟁심과 추진력이 강한 자리입니다. 이달의 축토와 자축(子丑)으로 합을 이뤄 그 힘이 직장의 규칙 안에 담깁니다. 혼자 앞서가기보다 조직의 방향에 맞추면 큰일을 맡게 됩니다.", "혼자 앞서가기보다 조직의 방향에 맞추면 큰일을 맡게 됩니다."),
   ("재물", "한 해의 오화와 일지 자수가 부딪히는 해라 돈이 들어와도 쉽게 빠져나갑니다. 돈 빌려주기, 보증, 동업 제안은 정중히 거절하고 목돈은 따로 묶어 두세요.", "돈 빌려주기, 보증, 동업 제안은 정중히 거절하고"),
   ("관계, 애정", "여성은 듬직한 사람과의 인연이 깊어지기 쉽습니다. 남성은 경쟁심이 연인에게 향하지 않게 말투를 부드럽게 하세요.", None),
   ("건강, 주의", "물의 기운이 넘쳐 몸이 차고 붓기 쉽습니다. 따뜻한 물을 자주 마시고 하체를 따뜻하게 하세요.", None)],
  "힘은 규칙 안에서 쓰세요."),
 ("임인(壬寅)", "寅", "재주가 돈으로 흘러가는 달", [
   ("일, 직장", "일지 인목은 임수의 식신으로 일솜씨와 아이디어를 뜻합니다. 한 해의 오화와 인오(寅午)로 합을 이뤄 재주가 곧 돈이 되는 흐름이 만들어집니다. 영업, 기획, 콘텐츠, 부업에서 성과가 나고 새해 계획이 숫자로 보이기 시작합니다.", "재주가 곧 돈이 되는 흐름이 만들어집니다."),
   ("재물", "여섯 일주 중 재물운이 가장 좋습니다. 새 거래처, 추가 수입, 성과급처럼 돈 들어올 길이 여러 갈래로 열립니다. 단가를 올려 볼 만한 달입니다.", "여섯 일주 중 재물운이 가장 좋습니다."),
   ("관계, 애정", "남성은 이성 인연이 활발해지고 모임에서 좋은 만남이 생깁니다. 여성은 자녀나 아랫사람과 함께하는 시간이 즐거워집니다.", None),
   ("건강, 주의", "바쁘게 움직이다 체력이 떨어지기 쉽습니다. 간과 눈의 피로가 쌓이지 않게 수면 시간을 지키세요.", None)],
  "재주를 숫자로 보여 주세요."),
 ("임진(壬辰)", "辰", "책임이 겹쳐 차분함이 필요한 달", [
   ("일, 직장", "일지 진토와 이달의 축토가 모두 임수를 막는 둑이라 책임과 요구가 겹쳐 들어옵니다. 윗사람이 여럿이거나 지시가 엇갈려 버거울 수 있고, 축진(丑辰)이 서로 깨뜨려 계획이 바뀌기도 합니다. 우선순위를 확인받고 하나씩 처리하세요.", "우선순위를 확인받고 하나씩 처리하세요."),
   ("재물", "큰 수익보다 정해진 수입을 지키는 달입니다. 계약 조건이 바뀌지 않았는지 다시 확인하고, 큰 지출은 입춘 뒤로 미루세요.", None),
   ("관계, 애정", "바깥 일로 예민해져 가까운 사람에게 날카로워지기 쉽습니다. 힘든 마음은 솔직하게 털어놓으면 오히려 관계가 가까워집니다.", "힘든 마음은 솔직하게 털어놓으면 오히려 관계가 가까워집니다."),
   ("건강, 주의", "긴장이 이어져 두통과 피로가 쌓이기 쉽습니다. 무리한 일정은 덜어 내고 쉬는 시간을 꼭 지키세요.", None)],
  "하나씩 처리하면 둑이 길이 됩니다."),
 ("임오(壬午)", "午", "돈과 마음이 엇갈리기 쉬운 달", [
   ("일, 직장", "일지 오화는 임수의 정재로, 한 해의 오화와 겹치고 이달의 축토와는 원진으로 엇갈립니다. 돈과 관련된 업무에서 규정과 현실이 부딪히기 쉽습니다. 정산과 계약은 원칙대로 처리하고 기록을 남기세요.", "정산과 계약은 원칙대로 처리하고 기록을 남기세요."),
   ("재물", "돈의 기회는 보이지만 조건이 바뀌거나 지출이 겹치기 쉽습니다. 큰 투자와 구매는 입춘 뒤로 미루고 비상금을 지켜 두세요.", "큰 투자와 구매는 입춘 뒤로 미루고 비상금을 지켜 두세요."),
   ("관계, 애정", "일지는 배우자 자리라 돈 문제로 가족, 연인과 서운함이 생기기 쉬운 일주입니다. 결론보다 마음을 먼저 나누세요.", "돈 문제로 가족, 연인과 서운함이 생기기 쉬운 일주입니다."),
   ("건강, 주의", "물과 불이 부딪혀 마음이 급해지고 잠이 얕아지기 쉽습니다. 무리한 일정은 줄이고 따뜻한 차로 긴장을 푸세요.", None)],
  "돈 약속은 원칙대로 하세요."),
 ("임신(壬申)", "申", "문서와 자격이 자리를 여는 달", [
   ("일, 직장", "일지 신금은 임수의 편인으로, 이달의 신금과 함께 문서와 배움의 기운이 크게 살아납니다. 축토의 정관과 이어져 승진, 발령, 자격 취득, 중요한 결재에서 좋은 결과가 나옵니다. 새해 자리를 준비하기 가장 좋은 일주입니다.", "승진, 발령, 자격 취득, 중요한 결재에서 좋은 결과가 나옵니다."),
   ("재물", "큰돈보다 문서로 받는 돈을 챙기는 달입니다. 지원금, 환급, 계약금을 확인하고, 공부나 자격증에 쓰는 돈은 새해에 돌아옵니다.", None),
   ("관계, 애정", "어머니나 윗사람의 도움이 큽니다. 다만 생각이 많아 말수가 줄면 상대가 서운해할 수 있으니 마음을 먼저 표현하세요.", None),
   ("건강, 주의", "생각이 많아 잠이 얕아지기 쉽습니다. 밤에는 화면을 멀리하고, 찬 바람에 목과 기관지를 따뜻하게 지키세요.", None)],
  "준비한 문서가 새 자리를 엽니다."),
 ("임술(壬戌)", "戌", "약속과 조건을 단단히 다지는 달", [
   ("일, 직장", "일지 술토가 이달의 축토와 축술(丑戌)로 부딪혀 업무 조건이나 담당이 바뀌기 쉽습니다. 한 해의 오화와는 오술(午戌)로 합을 이뤄 돈과 관련된 책임도 커집니다. 말로 한 약속은 문서로 다시 확인하세요.", "말로 한 약속은 문서로 다시 확인하세요."),
   ("재물", "다가오는 정미년에 미토까지 더해지면 변동이 더 커지니 묵은 정산과 애매한 돈 약속은 입춘 전에 끝내세요. 공동 투자는 쉬어 가는 편이 좋습니다.", "묵은 정산과 애매한 돈 약속은 입춘 전에 끝내세요."),
   ("관계, 애정", "책임감 있는 모습이 믿음을 주지만 바른말이 차갑게 들릴 수 있습니다. 가족과는 결론보다 마음을 먼저 나누세요.", None),
   ("건강, 주의", "속이 답답하면 소화가 더뎌지기 쉽습니다. 가볍게 걷는 시간을 늘리고 미끄러운 길에서는 서두르지 마세요.", None)],
  "약속은 문서로 다지세요."),
]

RATE = {"임자(壬子)": (3, [4, 2, 3, 3]), "임인(壬寅)": (4, [4, 5, 3, 3]), "임진(壬辰)": (3, [3, 3, 3, 2]),
        "임오(壬午)": (2, [3, 2, 2, 3]), "임신(壬申)": (4, [5, 3, 3, 3]), "임술(壬戌)": (3, [3, 3, 3, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("壬", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_im_sinchuk")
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
