import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "신금 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_sin_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">신금 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 비견",
  "월간의 신금은 신금과 똑같은 보석으로 비견에 해당합니다. 비견은 동료, 친구, 나와 닮은 경쟁자를 뜻합니다. 독립심과 자존심이 강해져 내 방식대로 하고 싶어지고, 돈과 공을 나눠야 하는 일도 생깁니다. 비교하기보다 내 길에 집중하면 흔들리지 않습니다.",
  "비교하기보다 내 길에 집중하면 흔들리지 않습니다."),
 ("丑", "월지 축토(丑), 편인",
  "월지 축토는 보석을 품은 겨울 흙으로 신금에게 편인이 됩니다. 편인은 직관, 연구, 특별한 기술, 혼자 하는 공부를 뜻합니다. 실력은 안에서 단단히 쌓이지만 흙 속의 보석처럼 바로 드러나지 않아 답답할 수 있습니다. 생각이 많아지니 혼자 끙끙 앓지 마세요.",
  "실력은 안에서 단단히 쌓이지만 흙 속의 보석처럼 바로 드러나지 않아 답답할 수 있습니다."),
 ("午", "병오년의 귀인, 병신합 · 축오 원진",
  "2026년 병오(丙午)는 신금에게 직장과 명예를 뜻하는 관성이자, 오화는 신금의 천을귀인입니다. 병신합으로 일과 자리에 마음이 끌리고 윗사람의 도움도 닿습니다. 여성에게는 인연의 기운이기도 합니다. 다만 축오(丑午) 원진으로 기대와 현실이 엇갈릴 수 있으니 조급해하지 마세요.",
  "병신합으로 일과 자리에 마음이 끌리고 윗사람의 도움도 닿습니다."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 신금에게 어떤 달일까", "언 호수에 서리가 보석처럼 빛나는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 편인의 기운이 들어와 혼자 생각하고 공부하기 좋은 때입니다. 새해 계획, 자격 준비, 기술 연마처럼 안으로 실력을 쌓는 일에 집중하세요. 사람 많은 자리보다 조용한 시간에서 좋은 아이디어가 나옵니다.",
  "안으로 실력을 쌓는 일에 집중하세요."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 비견의 기운이 깊어집니다. 경쟁자가 눈에 띄고 함께 쓰는 돈이 늘어납니다. 돈 빌려 달라는 부탁이나 공동 투자는 신중하게 판단하고, 내 몫의 정산은 날짜를 확인해 두세요.",
  "돈 빌려 달라는 부탁이나 공동 투자는 신중하게 판단하고"),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 일과 책임의 무게가 커지고, 축토와 미토가 부딪혀 문서와 계약에 변동이 생기기 쉽습니다. 새해에 할 계약, 이사, 이직 계획을 이 기간에 꼼꼼히 점검하세요.",
  "새해에 할 계약, 이사, 이직 계획을 이 기간에 꼼꼼히 점검하세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("신축(辛丑)", "丑", "흙 속의 보석이 때를 기다리는 달", [
   ("일, 직장", "일지와 월지가 모두 축토라 생각과 준비가 겹겹이 쌓입니다. 연구, 분석, 기획처럼 깊이가 필요한 일에는 좋지만 결정이 늦어지고 결과가 더디게 나옵니다. 완벽을 기다리기보다 작은 결과물부터 내놓으세요.", "완벽을 기다리기보다 작은 결과물부터 내놓으세요."),
   ("재물", "큰 수익보다 정해진 수입을 지키는 달입니다. 미뤄 둔 정산이나 서류로 받을 돈을 챙기면 실속이 남습니다.", "미뤄 둔 정산이나 서류로 받을 돈을 챙기면 실속이 남습니다."),
   ("관계, 애정", "말수가 줄고 혼자 있고 싶어져 가까운 사람이 서운해할 수 있습니다. 마음이 복잡할 때일수록 짧게라도 안부를 전하세요.", None),
   ("건강, 주의", "생각이 많아 잠이 얕아지고 기분이 가라앉기 쉽습니다. 햇볕을 자주 쬐고 가볍게 걸으며 머리를 비우세요.", None)],
  "작게라도 꺼내 보이면 빛이 납니다."),
 ("신묘(辛卯)", "卯", "실속 있는 돈을 챙기는 달", [
   ("일, 직장", "일지 묘목은 신금의 편재로 일의 목표가 분명해집니다. 영업, 거래, 협상처럼 결과가 숫자로 보이는 일에서 성과를 냅니다. 다만 이달의 비견이 내 몫을 넘보기 쉬우니 성과는 기록으로 남기세요.", "성과는 기록으로 남기세요."),
   ("재물", "돈 들어올 길은 보이지만 나눠 가지려는 사람도 생깁니다. 공동 투자, 동업, 돈 빌려주기는 이달만큼은 피하세요.", "공동 투자, 동업, 돈 빌려주기는 이달만큼은 피하세요."),
   ("관계, 애정", "남성은 이성 인연이 들어오지만 경쟁자가 생길 수 있으니 마음을 분명히 표현하세요. 한 해의 오화와 일지 묘목이 어긋나 가까운 사이의 말실수도 조심하세요.", None),
   ("건강, 주의", "바쁘게 움직이다 근육과 관절이 굳기 쉽습니다. 스트레칭으로 몸을 자주 풀어 주세요.", None)],
  "내 몫은 기록으로 지키세요."),
 ("신사(辛巳)", "巳", "온기와 귀인이 함께하는 달", [
   ("일, 직장", "일지 사화는 신금의 정관으로 차가운 보석을 데워 주는 온기입니다. 한 해의 병화, 오화와도 이어져 직장과 윗사람의 도움이 닿습니다. 다만 사축(巳丑)이 합을 이뤄 맡는 일이 팀 단위로 커지니 역할을 분명히 하세요.", "직장과 윗사람의 도움이 닿습니다."),
   ("재물", "자리와 평가가 먼저 오고 돈은 뒤따르는 달입니다. 수당이나 성과급 조건을 확인해 두고, 회사 일로 쓴 비용은 영수증을 꼭 챙기세요.", None),
   ("관계, 애정", "여성은 듬직한 사람과의 인연이 깊어지기 쉽고, 남성은 일에서 신뢰를 얻어 자신감이 붙습니다. 도움을 준 분께 새해 인사를 먼저 드리세요.", "여성은 듬직한 사람과의 인연이 깊어지기 쉽고"),
   ("건강, 주의", "책임이 늘어 긴장이 쌓이기 쉽습니다. 따뜻한 차로 몸을 데우고 잠을 충분히 자세요.", None)],
  "도움의 손길을 기꺼이 잡으세요."),
 ("신미(辛未)", "未", "문서와 집안일이 흔들리기 쉬운 달", [
   ("일, 직장", "일지 미토와 이달의 축토가 축미(丑未)로 정면으로 부딪혀 계약, 서류, 결재가 뒤집히거나 미뤄지기 쉽습니다. 중요한 서류는 두 번 확인하고, 일정이 바뀌어도 기록을 남기며 차분히 대응하세요.", "중요한 서류는 두 번 확인하고"),
   ("재물", "이사, 수리, 집안 행사처럼 예상 밖 지출이 생길 수 있습니다. 큰 계약과 투자는 입춘 뒤로 미루고 비상금을 따로 지켜 두세요.", "큰 계약과 투자는 입춘 뒤로 미루고 비상금을 따로 지켜 두세요."),
   ("관계, 애정", "일지는 배우자 자리라 집안일이나 어른 문제로 가족, 연인과 의견이 엇갈리기 쉽습니다. 결론보다 서로의 사정을 먼저 들으세요.", None),
   ("건강, 주의", "마음이 분주해 소화가 잘 안되기 쉽습니다. 이동할 때는 미끄러운 길을 조심하고 일정은 넉넉하게 잡으세요.", None)],
  "도장은 두 번 확인하고 찍으세요."),
 ("신유(辛酉)", "酉", "힘은 단단하지만 지갑은 지켜야 하는 달", [
   ("일, 직장", "일지 유금이 이달의 신금, 축토와 유축(酉丑)으로 모여 쇠의 기운이 매우 강해집니다. 혼자서도 끝까지 해내는 힘이 생기고 전문성이 돋보입니다. 다만 고집이 세지면 팀워크가 흔들리니 설명은 친절하게 하세요.", "혼자서도 끝까지 해내는 힘이 생기고 전문성이 돋보입니다."),
   ("재물", "나와 같은 기운이 강하면 돈을 두고 경쟁이 생깁니다. 형제, 친구와의 돈거래나 동업 제안은 피하고, 버는 것보다 지키는 데 집중하세요.", "버는 것보다 지키는 데 집중하세요."),
   ("관계, 애정", "같은 분야의 경쟁자가 눈에 띄어 자존심이 상할 수 있습니다. 비교보다 내 길에 집중하면 결과가 말해 줍니다.", None),
   ("건강, 주의", "기운은 넘치지만 찬 바람에 폐와 기관지가 약해지기 쉽습니다. 목을 따뜻하게 하고 실내 공기를 자주 환기하세요.", None)],
  "고집은 내려놓고 실력만 보여 주세요."),
 ("신해(辛亥)", "亥", "맑은 물에 씻긴 보석이 빛나는 달", [
   ("일, 직장", "일지 해수는 신금의 상관으로 보석을 씻어 빛나게 하는 맑은 물입니다. 이달의 축토와 해자축(亥子丑)으로 물의 기운이 모여 재주와 표현력이 크게 살아납니다. 기획, 콘텐츠, 강의, 발표에서 이름이 알려질 기회가 옵니다.", "기획, 콘텐츠, 강의, 발표에서 이름이 알려질 기회가 옵니다."),
   ("재물", "재주가 수입으로 이어지는 흐름입니다. 프리랜서나 부업을 하고 있다면 단가를 올려 볼 만한 달입니다. 다만 기분에 따른 지출은 줄이세요.", "단가를 올려 볼 만한 달입니다."),
   ("관계, 애정", "말솜씨가 좋아져 사람들이 모여듭니다. 다만 바른말이 직설로 나오면 윗사람이나 연인이 상처받을 수 있으니 한 번 더 다듬어 말하세요.", None),
   ("건강, 주의", "찬 물의 기운이 많아 몸이 쉽게 차가워집니다. 따뜻한 물을 자주 마시고 하체를 따뜻하게 하세요.", None)],
  "재주를 꺼내면 빛이 납니다."),
]

RATE = {"신축(辛丑)": (3, [3, 3, 2, 3]), "신묘(辛卯)": (3, [4, 3, 3, 3]), "신사(辛巳)": (4, [4, 3, 4, 3]),
        "신미(辛未)": (2, [3, 2, 2, 3]), "신유(辛酉)": (3, [4, 2, 3, 3]), "신해(辛亥)": (4, [5, 4, 3, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("辛", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_sin_sinchuk")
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
