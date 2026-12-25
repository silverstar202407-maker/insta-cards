import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "계수 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_gye_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">계수 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 편인",
  "월간의 신금은 맑은 샘물을 내는 바위로 계수에게 편인이 됩니다. 편인은 직관, 연구, 특별한 기술, 혼자 하는 공부를 뜻합니다. 남들이 보지 못한 것을 알아채는 감이 좋아지는 달입니다. 다만 생각이 많아지면 실행이 늦어지니 떠오른 것은 바로 적어 두세요.",
  "남들이 보지 못한 것을 알아채는 감이 좋아지는 달입니다."),
 ("丑", "월지 축토(丑), 편관 · 살인상생",
  "월지 축토는 계수를 가두는 언 땅으로 편관에 해당합니다. 편관은 압박, 책임, 시험, 경쟁을 뜻하고 여성에게는 강한 남성 인연의 자리입니다. 그런데 축토가 신금을 낳아 압박이 배움과 실력으로 바뀌는 살인상생의 흐름이 만들어집니다. 까다로운 과제를 해내면 크게 인정받습니다.",
  "까다로운 과제를 해내면 크게 인정받습니다."),
 ("午", "병오년의 재물, 축오 원진",
  "2026년 병오(丙午)는 차가운 겨울비를 데우는 햇볕으로 계수에게 재물을 뜻합니다. 한 해 내내 돈의 기회가 이어집니다. 다만 이달의 축토와 한 해의 오화가 원진으로 엇갈려 압박감 속에서 돈을 쓰기 쉬우니, 스트레스성 지출과 급한 투자는 조심하세요.",
  "스트레스성 지출과 급한 투자는 조심하세요."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 계수에게 어떤 달일까", "눈발과 안개 속 계곡물이 흐르는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 편관의 기운이 날카로워 새해 업무 지시, 평가, 시험이 한꺼번에 몰리기 쉽습니다. 압박을 피하기보다 하나씩 해결해 나가면 오히려 실력이 드러납니다. 자격 공부나 교육을 시작하기에도 좋은 때입니다.",
  "압박을 피하기보다 하나씩 해결해 나가면 오히려 실력이 드러납니다."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 축토 속 물의 기운이 깊어집니다. 경쟁자가 눈에 띄고, 함께 쓰자는 돈이나 부탁이 늘어납니다. 내 몫의 정산은 날짜를 확인해 두고, 돈 빌려주는 일은 정중히 거절하세요.",
  "내 몫의 정산은 날짜를 확인해 두고"),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 재물의 기회와 책임이 함께 커지고, 축토와 미토가 부딪혀 직장과 자리에도 변화가 옵니다. 새해 이직, 계약, 큰 지출 계획을 이 기간에 미리 점검해 두세요.",
  "새해 이직, 계약, 큰 지출 계획을 이 기간에 미리 점검해 두세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("계축(癸丑)", "丑", "무거운 짐이 실력으로 바뀌는 달", [
   ("일, 직장", "일지와 월지가 모두 축토라 책임과 압박이 겹쳐 들어옵니다. 버겁게 느껴질 수 있지만 이달의 신금이 그 압박을 배움으로 바꿔 줍니다. 어려운 과제를 차근차근 해내면 새해 평가에서 실력을 인정받습니다.", "어려운 과제를 차근차근 해내면 새해 평가에서 실력을 인정받습니다."),
   ("재물", "큰 수익보다 정해진 수입을 지키는 달입니다. 스트레스로 쓰는 지출이 늘지 않게 예산을 정해 두고, 받을 돈의 날짜를 확인하세요.", None),
   ("관계, 애정", "일지는 배우자 자리라 바깥의 압박이 가까운 사람에게 향하기 쉽습니다. 힘든 마음은 탓하기보다 솔직하게 털어놓으세요.", "힘든 마음은 탓하기보다 솔직하게 털어놓으세요."),
   ("건강, 주의", "몸이 차고 긴장이 쌓여 피로가 쉽게 몰려옵니다. 따뜻한 음식으로 속을 데우고 쉬는 날을 꼭 정해 두세요.", None)],
  "버틴 만큼 실력이 됩니다."),
 ("계묘(癸卯)", "卯", "재주로 압박을 다스리는 달", [
   ("일, 직장", "일지 묘목은 계수의 식신이자 천을귀인입니다. 편관의 압박을 일솜씨와 아이디어로 다스려 어려운 일도 부드럽게 풀어냅니다. 기획, 상담, 교육, 콘텐츠처럼 재주를 보여 주는 일에서 귀한 사람의 도움을 받습니다.", "재주를 보여 주는 일에서 귀한 사람의 도움을 받습니다."),
   ("재물", "재주가 수입으로 이어지는 흐름입니다. 부업이나 추가 작업 의뢰가 들어오면 조건을 확인하고 받아도 좋습니다. 꾸준한 수입이 쌓이는 달입니다.", "재주가 수입으로 이어지는 흐름입니다."),
   ("관계, 애정", "부드러운 말솜씨로 주변 분위기가 좋아집니다. 다만 한 해의 오화와 일지 묘목이 어긋나 가까운 사이에 말실수가 생길 수 있으니 농담은 가려서 하세요.", None),
   ("건강, 주의", "일을 벌이다 보면 쉽게 지칩니다. 잠을 충분히 자고, 스트레칭으로 굳은 몸을 자주 풀어 주세요.", None)],
  "부드러움이 가장 강한 힘입니다."),
 ("계사(癸巳)", "巳", "돈이 문서와 자격으로 이어지는 달", [
   ("일, 직장", "일지 사화는 계수의 정재이자 천을귀인으로, 차가운 물을 데우는 햇볕입니다. 이달의 축토와 사축(巳丑)으로 합을 이뤄 돈과 일이 문서와 자격으로 이어집니다. 계약, 승인, 자격 취득에서 좋은 결과가 나옵니다.", "계약, 승인, 자격 취득에서 좋은 결과가 나옵니다."),
   ("재물", "월급과 정해진 수입이 안정적으로 들어오고, 계약금이나 환급처럼 서류로 받는 돈도 챙길 수 있습니다. 적금이나 청약처럼 묶어 두는 재테크를 시작하기 좋습니다.", "적금이나 청약처럼 묶어 두는 재테크를 시작하기 좋습니다."),
   ("관계, 애정", "남성은 아내, 연인과 마음이 잘 맞고 함께 미래를 계획하기 좋습니다. 여성은 아버지나 윗사람의 도움을 받을 수 있으니 먼저 안부를 전하세요.", None),
   ("건강, 주의", "기운은 좋지만 몸이 쉽게 차가워집니다. 따뜻한 물을 자주 마시고 하체를 따뜻하게 하세요.", None)],
  "들어온 돈은 문서로 지키세요."),
 ("계미(癸未)", "未", "자리가 흔들려 차분함이 필요한 달", [
   ("일, 직장", "일지 미토와 이달의 축토가 축미(丑未)로 정면으로 부딪혀 직장과 역할에 변화가 생기기 쉽습니다. 부서 이동, 상사 교체, 갑작스러운 지시가 겹칠 수 있습니다. 감정보다 절차와 기록으로 대응하세요.", "감정보다 절차와 기록으로 대응하세요."),
   ("재물", "변동이 큰 달이라 큰 투자와 계약은 입춘 뒤로 미루세요. 비상금은 따로 지켜 두고 예상 밖 지출에 대비하세요.", None),
   ("관계, 애정", "일지는 배우자 자리라 예민한 마음이 가까운 사람과의 다툼으로 번지기 쉬운 일주입니다. 감정이 올라올 때는 바로 답하지 말고 시간을 두세요.", "감정이 올라올 때는 바로 답하지 말고 시간을 두세요."),
   ("건강, 주의", "긴장이 이어져 소화가 잘 안되고 잠이 얕아지기 쉽습니다. 이동할 때는 미끄러운 길을 조심하고 일정은 넉넉하게 잡으세요.", None)],
  "흔들릴수록 절차를 지키세요."),
 ("계유(癸酉)", "酉", "깊은 공부가 실력이 되는 달", [
   ("일, 직장", "일지 유금이 이달의 신금, 축토와 유축(酉丑)으로 모여 배움과 연구의 기운이 크게 살아납니다. 자격시험, 전문 기술, 분석 업무에서 좋은 결과가 나옵니다. 다만 생각이 너무 많으면 실행이 늦어지니 마감을 먼저 정하세요.", "자격시험, 전문 기술, 분석 업무에서 좋은 결과가 나옵니다."),
   ("재물", "돈보다 실력이 먼저 쌓이는 달입니다. 공부나 자격증에 쓰는 돈은 아깝지 않지만, 생활비 지출은 계획대로 하세요.", None),
   ("관계, 애정", "혼자 있고 싶어져 연락이 뜸해지기 쉽습니다. 어머니나 스승처럼 나를 아껴 주는 분께 먼저 안부를 전하면 좋은 조언이 돌아옵니다.", None),
   ("건강, 주의", "생각이 많아 잠이 얕아지고 기분이 가라앉기 쉽습니다. 햇볕을 자주 쬐고 가볍게 걸으며 머리를 비우세요.", None)],
  "생각은 적고, 마감은 정하세요."),
 ("계해(癸亥)", "亥", "경쟁 속에서 내 몫을 지키는 달", [
   ("일, 직장", "일지 해수가 이달의 축토와 해자축(亥子丑)으로 물의 기운을 모아, 압박에 맞설 힘과 경쟁심이 함께 커집니다. 혼자서도 끝까지 해내지만 동료와 공을 다투는 일이 생기기 쉬우니 성과는 기록으로 남기세요.", "성과는 기록으로 남기세요."),
   ("재물", "나와 같은 기운이 강해 돈이 들어와도 나누자는 사람이 많아집니다. 형제, 친구와의 돈거래나 공동 투자는 이달만큼은 피하세요.", "형제, 친구와의 돈거래나 공동 투자는 이달만큼은 피하세요."),
   ("관계, 애정", "친구, 동료와 어울릴 일이 많아지지만 비교하는 마음에 자존심이 상할 수 있습니다. 내 길에 집중하면 결과가 말해 줍니다.", None),
   ("건강, 주의", "찬 물의 기운이 넘쳐 몸이 쉽게 붓고 차가워집니다. 따뜻한 물을 자주 마시고 하체를 따뜻하게 하세요.", None)],
  "내 몫은 기록으로 지키세요."),
]

RATE = {"계축(癸丑)": (3, [3, 3, 2, 2]), "계묘(癸卯)": (4, [4, 4, 4, 3]), "계사(癸巳)": (4, [4, 4, 3, 3]),
        "계미(癸未)": (2, [2, 3, 2, 3]), "계유(癸酉)": (3, [4, 2, 3, 3]), "계해(癸亥)": (3, [3, 2, 3, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("癸", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_gye_sinchuk")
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
