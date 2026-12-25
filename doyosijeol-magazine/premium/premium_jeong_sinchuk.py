import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "정화 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_jeong_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">정화 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 편재",
  "월간의 신금은 등불 아래에서 빛나는 보석으로 정화에게 편재가 됩니다. 편재는 사업, 거래, 투자처럼 크게 움직이는 돈과 아버지를 뜻합니다. 새해 첫 달부터 돈 들어올 길과 기회가 눈에 띄는 달입니다. 남성에게는 이성 인연이 들어오는 자리입니다.",
  "새해 첫 달부터 돈 들어올 길과 기회가 눈에 띄는 달입니다."),
 ("丑", "월지 축토(丑), 식신이 재물을 낳다",
  "월지 축토는 정화가 데우는 겨울 흙으로 식신에 해당합니다. 식신은 일솜씨, 꾸준한 생산, 먹을 복을 뜻합니다. 축토가 월간의 신금을 낳아 손으로 하는 일이 곧 돈이 되는 흐름입니다. 다만 젖은 흙이 촛불을 덮듯 쉽게 지칠 수 있으니 체력을 아끼세요.",
  "손으로 하는 일이 곧 돈이 되는 흐름입니다."),
 ("午", "해 아래 촛불, 축오 원진",
  "2026년 병오(丙午)는 정화와 같은 불로 동료이자 경쟁자를 뜻합니다. 한겨울 촛불에게 힘이 되어 주지만, 한낮의 해 아래에서는 촛불 빛이 가려지듯 내 공이 남에게 돌아가기 쉽습니다. 축오(丑午) 원진까지 겹치니 내가 한 일은 기록으로 남기세요.",
  "내가 한 일은 기록으로 남기세요."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 정화에게 어떤 달일까", "눈 내리는 밤, 등불이 보석을 비추는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 식신의 기운이 들어와 손과 몸이 바빠지는 때입니다. 실무, 제작, 요리, 상담처럼 직접 손을 움직이는 일에서 성과가 납니다. 새해 계획은 크게 세우기보다 매일 할 수 있는 작은 습관으로 시작하세요.",
  "직접 손을 움직이는 일에서 성과가 납니다."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 축토가 신금을 키워 편재의 기운이 깊어집니다. 거래, 계약, 새 거래처처럼 돈 이야기가 구체화되는 때입니다. 계획한 거래는 진행해도 좋지만, 처음 듣는 투자 권유는 한 번 더 확인하세요.",
  "처음 듣는 투자 권유는 한 번 더 확인하세요."),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 정화의 기운이 한층 강해집니다. 새해에 펼칠 부업, 사업, 작업 계획을 이 기간에 정리해 두면 좋은 출발이 됩니다. 설을 앞두고 모임이 많아지니 체력과 지출을 함께 챙기세요.",
  "새해에 펼칠 부업, 사업, 작업 계획을 이 기간에 정리해 두면 좋은 출발이 됩니다."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("정묘(丁卯)", "卯", "땔감이 넉넉해 오래 타오르는 달", [
   ("일, 직장", "일지 묘목이 정화에게 땔감이 되어 추운 달에도 불빛이 꺼지지 않습니다. 배움, 자격, 기획처럼 준비가 필요한 일에서 좋은 결과가 나옵니다. 윗사람이나 선배의 조언을 받아들이면 일이 한결 수월해집니다.", "배움, 자격, 기획처럼 준비가 필요한 일에서 좋은 결과가 나옵니다."),
   ("재물", "큰돈보다 꾸준히 들어오는 돈이 쌓이는 달입니다. 공부나 장비처럼 나에게 하는 투자는 새해에 돈이 되어 돌아옵니다.", "나에게 하는 투자는 새해에 돈이 되어 돌아옵니다."),
   ("관계, 애정", "어머니나 스승처럼 나를 아껴 주는 사람의 도움이 큽니다. 다만 한 해의 오화와 일지 묘목이 어긋나 가까운 사이에 말실수가 생길 수 있으니 농담은 가려서 하세요.", None),
   ("건강, 주의", "기운은 좋지만 생각이 많아 잠이 얕아지기 쉽습니다. 밤에는 화면을 멀리하고 따뜻한 차로 마음을 가라앉히세요.", None)],
  "배운 것이 오래 타오르는 불씨가 됩니다."),
 ("정사(丁巳)", "巳", "동료와 손잡으면 돈이 되는 달", [
   ("일, 직장", "일지 사화는 정화의 동료이자 경쟁자인데, 이달의 축토와 사축(巳丑)으로 합을 이뤄 함께 돈을 만드는 흐름이 됩니다. 협업, 공동 작업, 팀 프로젝트에서 성과가 납니다. 다만 역할과 몫은 처음부터 분명히 나누세요.", "역할과 몫은 처음부터 분명히 나누세요."),
   ("재물", "함께 버는 돈은 크지만 나눌 때 서운함이 생기기 쉽습니다. 동업이나 공동 투자는 계약서를 꼭 쓰고, 개인 돈거래는 피하세요.", "동업이나 공동 투자는 계약서를 꼭 쓰고"),
   ("관계, 애정", "친구, 동료와 어울릴 일이 많아지고 새로운 인맥이 생깁니다. 남성은 모임에서 이성 인연을 만나기 쉽습니다. 경쟁자와의 비교는 마음에 담지 마세요.", None),
   ("건강, 주의", "열정이 넘쳐 무리하기 쉽습니다. 일정 사이에 쉬는 시간을 꼭 넣고, 과음은 피하세요.", None)],
  "함께 벌고, 나누는 법은 미리 정하세요."),
 ("정미(丁未)", "未", "흔들림 속에서 내 자리를 지키는 달", [
   ("일, 직장", "일지 미토와 이달의 축토가 축미(丑未)로 정면으로 부딪혀 하던 일의 방식이나 환경이 바뀌기 쉽습니다. 담당이 바뀌거나 일정이 뒤집혀도 당황하지 말고 기록을 남기며 차분히 대응하세요. 새해 정미년은 나와 같은 간지의 해라 준비가 중요합니다.", "기록을 남기며 차분히 대응하세요."),
   ("재물", "예상 밖 지출과 정산 변동이 생기기 쉽습니다. 큰 투자와 계약은 입춘 뒤로 미루고 비상금을 따로 지켜 두세요.", "큰 투자와 계약은 입춘 뒤로 미루고 비상금을 따로 지켜 두세요."),
   ("관계, 애정", "일지는 배우자 자리라 사소한 일로 가족, 연인과 의견이 엇갈릴 수 있습니다. 결론보다 마음을 먼저 나누세요.", None),
   ("건강, 주의", "마음이 분주해 소화가 잘 안되기 쉽습니다. 이동이 많은 달이니 미끄러운 길을 조심하고 일정은 넉넉하게 잡으세요.", None)],
  "흔들려도 기록은 남기세요."),
 ("정유(丁酉)", "酉", "귀인이 돈길을 열어 주는 달", [
   ("일, 직장", "일지 유금은 정화의 편재이자 천을귀인입니다. 이달의 축토와 유축(酉丑)으로 합을 이뤄 재물의 기운이 크게 모입니다. 영업, 거래, 협상, 사업 제안에서 귀한 사람이 길을 열어 줍니다.", "영업, 거래, 협상, 사업 제안에서 귀한 사람이 길을 열어 줍니다."),
   ("재물", "여섯 일주 중 재물운이 가장 좋습니다. 새 거래처, 부수입, 성과급처럼 돈 들어올 길이 여러 갈래로 열립니다. 다만 돈이 많아질수록 체력이 따라가지 못하니 일은 골라서 맡으세요.", "여섯 일주 중 재물운이 가장 좋습니다."),
   ("관계, 애정", "남성은 이성 인연이 활발해지고 소개로 좋은 만남이 생깁니다. 아버지나 윗세대의 도움도 기대할 수 있으니 먼저 안부를 전하세요.", None),
   ("건강, 주의", "바쁘게 움직이다 쉽게 지칠 수 있습니다. 찬 바람에 기관지가 약해지기 쉬우니 목을 따뜻하게 하세요.", None)],
  "귀한 인연이 돈길을 엽니다."),
 ("정해(丁亥)", "亥", "책임이 커지고 귀인이 돕는 달", [
   ("일, 직장", "일지 해수는 정화의 정관이자 천을귀인입니다. 이달의 축토와 함께 물의 기운이 모여 맡는 일과 책임이 커집니다. 버겁게 느껴질 수 있지만 윗사람과 귀인의 도움이 닿아 새해 평가에서 좋은 결과를 얻습니다.", "윗사람과 귀인의 도움이 닿아 새해 평가에서 좋은 결과를 얻습니다."),
   ("재물", "큰 수익보다 정해진 수입을 지키는 달입니다. 성과에 따른 보상 조건을 확인해 두고, 회사 일로 쓴 비용은 영수증을 꼭 챙기세요.", None),
   ("관계, 애정", "여성은 듬직한 사람과의 인연이 깊어지기 쉽습니다. 남성은 일에 쫓겨 가족과의 시간이 줄 수 있으니 짧게라도 마음을 표현하세요.", None),
   ("건강, 주의", "찬 물의 기운이 많아 촛불이 흔들리듯 쉽게 지치고 몸이 차가워집니다. 따뜻한 물을 자주 마시고 잠을 충분히 자세요.", "따뜻한 물을 자주 마시고 잠을 충분히 자세요.")],
  "무거운 책임에 귀인이 손을 보탭니다."),
 ("정축(丁丑)", "丑", "솜씨가 돈이 되지만 기운은 아껴야 하는 달", [
   ("일, 직장", "일지와 월지가 모두 축토라 손으로 하는 일이 두 배로 늘어납니다. 제작, 실무, 서비스처럼 솜씨를 보여 주는 일에서 성과가 나고 결과물이 곧 돈이 됩니다. 다만 일이 몰리니 우선순위를 정해 하나씩 끝내세요.", "솜씨를 보여 주는 일에서 성과가 나고 결과물이 곧 돈이 됩니다."),
   ("재물", "일한 만큼 돈이 따라오는 달입니다. 부업이나 추가 작업 의뢰가 들어오면 조건을 확인하고 받아도 좋습니다. 다만 무리한 일정은 단가보다 손해가 큽니다.", None),
   ("관계, 애정", "베풀기를 좋아해 주변에 사람이 모입니다. 그만큼 내 시간이 부족해질 수 있으니 거절할 일은 부드럽게 거절하세요.", None),
   ("건강, 주의", "기운이 밖으로 많이 빠져나가 쉽게 지칩니다. 끼니를 거르지 말고 따뜻한 음식으로 속을 채우세요. 피곤할 때는 일을 덜어 내는 것이 이득입니다.", "피곤할 때는 일을 덜어 내는 것이 이득입니다.")],
  "솜씨는 쓰고 기운은 아끼세요."),
]

RATE = {"정묘(丁卯)": (4, [4, 3, 3, 4]), "정사(丁巳)": (3, [3, 3, 3, 3]), "정미(丁未)": (2, [3, 2, 2, 3]),
        "정유(丁酉)": (4, [3, 5, 4, 3]), "정해(丁亥)": (3, [4, 3, 4, 2]), "정축(丁丑)": (3, [4, 4, 3, 2])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("丁", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_jeong_sinchuk")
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
