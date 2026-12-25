import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "을목 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_eul_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">을목 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 편관 · 을신충",
  "월간의 신금은 을목을 베는 칼날로 편관에 해당합니다. 편관은 압박, 책임, 시험, 경쟁, 갑작스러운 요구를 뜻합니다. 게다가 을신충으로 일간을 바로 치니 새해 첫 달부터 몸과 마음이 긴장하기 쉽습니다. 여성에게는 강한 남성 인연의 자리이기도 합니다.",
  "새해 첫 달부터 몸과 마음이 긴장하기 쉽습니다."),
 ("丑", "월지 축토(丑), 편재",
  "월지 축토는 을목이 뿌리내리려는 언 땅으로 편재에 해당합니다. 편재는 사업, 투자, 거래처럼 크게 움직이는 돈과 아버지를 뜻합니다. 돈 이야기는 많이 오가지만 언 땅이라 결과가 더디게 나옵니다. 남성에게는 이성 인연이 들어오는 자리입니다.",
  "돈 이야기는 많이 오가지만 언 땅이라 결과가 더디게 나옵니다."),
 ("丙", "병오년의 햇볕, 압박을 녹이다",
  "2026년 병오(丙午)는 을목이 피워 내는 꽃과 햇볕으로 재주와 표현을 뜻합니다. 한겨울 풀에게 꼭 필요한 온기이자 칼날 같은 편관을 녹여 주는 힘입니다. 다만 축오(丑午) 원진으로 말과 돈이 엇갈릴 수 있으니, 재주와 실력으로 압박을 이겨 내되 말은 아끼세요.",
  "재주와 실력으로 압박을 이겨 내되 말은 아끼세요."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 을목에게 어떤 달일까", "언 땅의 풀이 햇볕을 기다리는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 편관의 기운이 가장 날카로운 때입니다. 새해 업무 지시, 평가, 시험이 한꺼번에 몰려 압박을 느끼기 쉽습니다. 갑작스러운 요구에는 바로 맞서기보다 기본과 절차를 지키며 하나씩 처리하면 탈이 없습니다.",
  "기본과 절차를 지키며 하나씩 처리하면 탈이 없습니다."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 축토의 기운이 깊어집니다. 투자 권유, 큰 거래, 돈 빌려 달라는 부탁처럼 돈 이야기가 많아지는 때입니다. 언 땅에 씨를 뿌리지 않듯 큰돈은 입춘 뒤로 미루고 지금은 흐름만 살피세요.",
  "큰돈은 입춘 뒤로 미루고 지금은 흐름만 살피세요."),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 을목에게 재주와 재물의 기회가 함께 열립니다. 이 기간에 새해에 펼칠 기술, 콘텐츠, 사업 계획을 정리해 두세요. 설을 앞두고 모임과 지출이 늘어나니 체력과 예산을 함께 챙기세요.",
  "새해에 펼칠 기술, 콘텐츠, 사업 계획을 정리해 두세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("을축(乙丑)", "丑", "돈 일이 겹겹이 쌓이는 달", [
   ("일, 직장", "일지와 월지가 모두 축토라 돈과 관련된 일이 겹쳐 들어옵니다. 예산, 정산, 영업처럼 숫자를 다루는 일에서 능력을 보여 줄 기회가 옵니다. 다만 편관의 압박이 함께 오니 혼자 다 해내려 하지 말고 진행 상황을 자주 공유하세요.", "진행 상황을 자주 공유하세요."),
   ("재물", "돈이 들어올 길과 나갈 길이 동시에 열립니다. 부수입이나 거래 기회는 반갑지만 비슷한 제안이 반복되면 조건을 꼼꼼히 비교하세요. 묵은 돈 문제를 정리하면 오히려 실속이 남는 달입니다.", "묵은 돈 문제를 정리하면 오히려 실속이 남는 달입니다."),
   ("관계, 애정", "남성은 이성 인연이 들어오지만 일에 쫓겨 마음을 표현할 틈이 부족합니다. 여성은 아버지나 집안 어른과 돈 이야기가 오갈 수 있으니 서로의 사정을 먼저 들어 주세요.", None),
   ("건강, 주의", "찬 기운이 겹쳐 몸이 쉽게 무거워집니다. 따뜻한 음식으로 속을 데우고, 일이 많아도 끼니와 잠은 거르지 마세요.", None)],
  "겹친 일은 하나씩 매듭지으세요."),
 ("을묘(乙卯)", "卯", "뿌리가 단단해 흔들려도 버티는 달", [
   ("일, 직장", "일지 묘목이 을목의 든든한 뿌리라 편관의 압박에도 쉽게 꺾이지 않습니다. 어려운 과제나 경쟁 속에서 끈기로 결과를 만들어 냅니다. 동료와 힘을 모으면 새해 첫 평가에서 좋은 점수를 받습니다.", "끈기로 결과를 만들어 냅니다."),
   ("재물", "나와 같은 기운이 강해 돈을 두고 경쟁이 생기기 쉽습니다. 공동 투자, 동업, 친구와의 돈거래는 이달만큼은 피하세요. 꾸준한 수입을 지키는 쪽이 남는 달입니다.", "공동 투자, 동업, 친구와의 돈거래는 이달만큼은 피하세요."),
   ("관계, 애정", "친구, 동료와 어울릴 일이 많아지고 내 편이 늘어납니다. 다만 한 해의 오화와 일지 묘목이 서로 어긋나 가까운 사이의 말실수가 생길 수 있으니 농담도 가려서 하세요.", None),
   ("건강, 주의", "기운은 좋지만 긴장이 쌓여 어깨와 목이 굳기 쉽습니다. 스트레칭과 가벼운 걷기로 몸을 풀어 주세요.", None)],
  "흔들려도 뿌리는 지켜집니다."),
 ("을사(乙巳)", "巳", "재주로 압박을 이겨 내는 달", [
   ("일, 직장", "일지 사화는 을목이 피워 내는 재주로, 칼날 같은 편관을 녹이는 힘이 됩니다. 기술, 기획, 발표처럼 실력을 보여 주는 일로 압박을 정면 돌파할 수 있습니다. 다만 사축(巳丑)이 합을 이뤄 맡는 일이 늘어나니 범위를 분명히 정하세요.", "실력을 보여 주는 일로 압박을 정면 돌파할 수 있습니다."),
   ("재물", "재주로 버는 돈은 들어오지만 큰 수익보다 작은 성과가 이어지는 달입니다. 장비, 교육처럼 일에 필요한 지출은 아끼지 않아도 좋지만 충동구매는 줄이세요.", None),
   ("관계, 애정", "바른말이 직설로 나오기 쉬워 윗사람이나 연인과 부딪힐 수 있습니다. 말하기 전에 한 번 더 부드럽게 다듬으세요. 여성은 연인과의 관계에서 주도권 다툼을 조심하세요.", "말하기 전에 한 번 더 부드럽게 다듬으세요."),
   ("건강, 주의", "몸은 차고 마음은 뜨거워 잠이 얕아지기 쉽습니다. 밤에는 화면을 멀리하고 따뜻한 차로 긴장을 푸세요.", None)],
  "실력은 보여 주고 말은 다듬으세요."),
 ("을미(乙未)", "未", "돈의 창고가 흔들리는 달", [
   ("일, 직장", "일지 미토와 이달의 축토가 축미(丑未)로 정면으로 부딪혀 맡은 일이나 일하는 환경이 바뀌기 쉽습니다. 이동, 담당 변경, 계약 조건 변화가 생겨도 당황하지 말고 기록을 남기며 차근차근 대응하세요.", "기록을 남기며 차근차근 대응하세요."),
   ("재물", "충은 닫힌 창고를 여는 힘이라 묵은 돈이 들어오기도 하지만 예상 밖 지출도 큽니다. 큰 투자와 계약은 미루고 비상금을 따로 지켜 두세요. 다가오는 정미년에도 재물 변동이 이어지니 미리 정리해 두면 좋습니다.", "큰 투자와 계약은 미루고 비상금을 따로 지켜 두세요."),
   ("관계, 애정", "일지는 배우자 자리라 돈 문제로 가족, 연인과 의견이 엇갈릴 수 있습니다. 결론은 서두르지 말고 서로의 입장을 먼저 들으세요.", None),
   ("건강, 주의", "마음이 분주해 소화가 잘 안되기 쉽습니다. 이동이 많은 달이라 미끄러운 길을 조심하고 일정은 넉넉하게 잡으세요.", None)],
  "흔들릴 때일수록 비상금을 지키세요."),
 ("을유(乙酉)", "酉", "압박이 가장 큰 만큼 단단해지는 달", [
   ("일, 직장", "일지 유금이 편관인데 이달의 신금과 축토까지 쇠의 기운을 보태 여섯 일주 중 압박이 가장 큽니다. 까다로운 상사, 엄격한 평가, 갑작스러운 요구가 겹칠 수 있습니다. 맞서기보다 규정과 근거로 대응하면 오히려 실력을 인정받습니다.", "규정과 근거로 대응하면 오히려 실력을 인정받습니다."),
   ("재물", "돈보다 자리를 지키는 것이 먼저인 달입니다. 성과에 따른 보상은 늦게 오더라도 반드시 옵니다. 스트레스로 쓰는 지출이 늘지 않게 예산을 정해 두세요.", None),
   ("관계, 애정", "일지는 배우자 자리라 예민한 마음이 가까운 사람에게 향하기 쉽습니다. 힘든 마음은 탓하기보다 솔직하게 털어놓으세요. 여성은 강한 성격의 이성 인연을 조심스럽게 지켜보세요.", "힘든 마음은 탓하기보다 솔직하게 털어놓으세요."),
   ("건강, 주의", "긴장이 이어져 두통과 피로가 쌓이기 쉽습니다. 무리한 일정은 덜어 내고, 찬 바람에 목과 기관지를 따뜻하게 지키세요.", None)],
  "버틴 만큼 단단해집니다."),
 ("을해(乙亥)", "亥", "귀한 도움으로 압박이 기회가 되는 달", [
   ("일, 직장", "일지 해수가 이달의 축토와 해자축(亥子丑)으로 물의 기운을 모아, 편관의 압박을 지혜와 도움으로 바꿔 줍니다. 윗사람이나 스승의 추천, 자격과 시험, 문서 업무에서 좋은 결과가 나옵니다. 새해 승진이나 자리 이동에 유리합니다.", "윗사람이나 스승의 추천, 자격과 시험, 문서 업무에서 좋은 결과가 나옵니다."),
   ("재물", "큰돈보다 문서와 자격이 돈이 되는 달입니다. 계약서, 지원금, 환급처럼 서류로 받는 돈을 챙기세요. 공부나 자격증에 쓰는 돈은 새해에 몇 배로 돌아옵니다.", None),
   ("관계, 애정", "어머니나 윗사람처럼 나를 아껴 주는 사람의 도움이 큽니다. 연인과는 서로 기대며 마음이 깊어지는 시기입니다. 고마운 분께 새해 인사를 먼저 드리세요.", "어머니나 윗사람처럼 나를 아껴 주는 사람의 도움이 큽니다."),
   ("건강, 주의", "물과 찬 기운이 많아 몸이 쉽게 붓고 무거워집니다. 따뜻한 물을 자주 마시고 하체를 따뜻하게 하세요. 생각이 많아지면 걷기로 비우세요.", None)],
  "도움을 청하면 길이 열립니다."),
]

RATE = {"을축(乙丑)": (3, [3, 4, 3, 3]), "을묘(乙卯)": (4, [4, 3, 3, 4]), "을사(乙巳)": (3, [3, 3, 2, 3]),
        "을미(乙未)": (3, [3, 2, 3, 3]), "을유(乙酉)": (2, [2, 3, 2, 2]), "을해(乙亥)": (4, [5, 3, 4, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("乙", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_eul_sinchuk")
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
