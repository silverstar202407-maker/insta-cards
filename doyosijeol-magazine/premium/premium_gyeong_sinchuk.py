import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "경금 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_gyeong_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">경금 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 겁재",
  "월간의 신금은 경금과 같은 쇠로 겁재에 해당합니다. 겁재는 경쟁자, 동료, 형제처럼 나와 닮은 사람을 뜻합니다. 함께하면 힘이 되지만 돈과 공을 나눠야 하는 일도 생깁니다. 자존심이 세지기 쉬우니 경쟁보다 협력으로 방향을 잡으세요.",
  "함께하면 힘이 되지만 돈과 공을 나눠야 하는 일도 생깁니다."),
 ("丑", "월지 축토(丑), 정인이자 귀인",
  "월지 축토는 쇠를 품은 흙으로 경금에게 정인이 됩니다. 정인은 문서, 자격, 배움, 어머니, 후원을 뜻합니다. 축토는 경금의 천을귀인이기도 해서 곤란한 순간에 도와줄 사람이 나타납니다. 공부와 준비가 실력으로 쌓이는 달입니다.",
  "곤란한 순간에 도와줄 사람이 나타납니다."),
 ("午", "병오년의 관성, 관인상생 · 축오 원진",
  "2026년 병오(丙午)는 경금을 단련하는 불로 직장, 직책, 명예를 뜻합니다. 이달의 축토가 그 불과 경금을 이어 주어 승진, 자격, 평가에 유리한 흐름이 만들어집니다. 다만 축오(丑午) 원진으로 윗사람과 도와주는 사람 사이가 엇갈릴 수 있으니 보고 순서를 지키세요.",
  "승진, 자격, 평가에 유리한 흐름이 만들어집니다."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 경금에게 어떤 달일까", "얼어붙은 폭포 곁, 바위가 단단해지는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 정인의 기운이 들어와 새해 계획과 공부를 시작하기 좋은 때입니다. 자격시험, 교육 신청, 중요한 서류 준비를 이 기간에 해 두면 한 해의 바탕이 됩니다. 윗사람의 조언을 먼저 구하면 일이 순조롭습니다.",
  "자격시험, 교육 신청, 중요한 서류 준비를 이 기간에 해 두면 한 해의 바탕이 됩니다."),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 겁재의 기운이 깊어집니다. 경쟁자가 눈에 띄고, 모임과 경조사로 나가는 돈이 늘어납니다. 비교하는 마음은 내려놓고, 돈 빌려 달라는 부탁이나 공동 투자는 신중하게 판단하세요.",
  "비교하는 마음은 내려놓고"),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작되며 직장운과 문서운이 이어지지만, 축토와 미토가 부딪혀 계약과 서류에 변동이 생기기 쉽습니다. 새해에 할 계약, 이사, 이직 계획을 이 기간에 꼼꼼히 점검하세요.",
  "새해에 할 계약, 이사, 이직 계획을 이 기간에 꼼꼼히 점검하세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("경자(庚子)", "子", "날카로운 말이 좋은 문서가 되는 달", [
   ("일, 직장", "일지 자수는 경금의 상관으로 말과 아이디어를 뜻하는데, 이달의 축토와 자축(子丑)으로 합을 이뤄 그 재주가 문서와 계획으로 정리됩니다. 기획서, 보고서, 제안서에서 좋은 평가를 받습니다. 하고 싶은 말은 글로 쓰면 힘이 됩니다.", "하고 싶은 말은 글로 쓰면 힘이 됩니다."),
   ("재물", "글, 강의, 기술처럼 머리로 버는 돈이 안정적으로 들어옵니다. 계약서나 정산 서류를 꼼꼼히 챙기면 놓친 돈을 찾을 수 있습니다.", "계약서나 정산 서류를 꼼꼼히 챙기면 놓친 돈을 찾을 수 있습니다."),
   ("관계, 애정", "말이 부드러워져 가까운 사람과의 대화가 편안해집니다. 어머니나 스승께 새해 인사를 드리면 좋은 조언이 돌아옵니다.", None),
   ("건강, 주의", "한 해의 오화와 일지 자수가 부딪히는 해라 직장에서 바른말이 튀어나오기 쉽고 몸은 차갑기 쉽습니다. 따뜻하게 입고, 반박은 하루 묵혔다 하세요.", "반박은 하루 묵혔다 하세요.")],
  "말은 글로 다듬으면 힘이 됩니다."),
 ("경인(庚寅)", "寅", "돈과 일이 자리로 이어지는 달", [
   ("일, 직장", "일지 인목은 경금의 편재로, 한 해의 오화와 인오(寅午)로 합을 이뤄 돈을 만드는 능력이 자리와 평가로 이어집니다. 영업, 사업, 프로젝트 성과가 윗사람 눈에 띄어 새해 중요한 일을 맡게 됩니다.", "새해 중요한 일을 맡게 됩니다."),
   ("재물", "벌 수 있는 길은 많지만 이달의 겁재가 내 몫을 넘보기 쉽습니다. 공동 투자, 동업, 돈 빌려주기는 피하고 내가 직접 버는 돈에 집중하세요.", "공동 투자, 동업, 돈 빌려주기는 피하고 내가 직접 버는 돈에 집중하세요."),
   ("관계, 애정", "남성은 이성 인연이 활발하고 여성은 연인, 배우자의 지지를 받아 일에 힘이 납니다. 아버지나 윗세대와 돈 이야기는 서로의 입장을 먼저 들어 주세요.", None),
   ("건강, 주의", "일과 약속이 몰려 체력이 떨어지기 쉽습니다. 간과 눈의 피로가 쌓이지 않게 수면 시간을 지키세요.", None)],
  "내 손으로 번 돈이 내 자리가 됩니다."),
 ("경진(庚辰)", "辰", "생각은 깊고 실행은 천천히 하는 달", [
   ("일, 직장", "일지 진토와 이달의 축토가 모두 경금을 품는 흙이라 배움과 생각이 깊어집니다. 계획과 공부에는 좋지만 축진(丑辰)이 서로 깨뜨려 결정이 미뤄지거나 서류가 다시 바뀌기 쉽습니다. 중요한 결정은 확인을 거친 뒤에 하세요.", "중요한 결정은 확인을 거친 뒤에 하세요."),
   ("재물", "큰돈보다 정산, 환급처럼 서류로 받는 돈을 챙기는 달입니다. 계약 조건이 바뀌지 않았는지 다시 확인하고, 장기 계약은 입춘 뒤로 미루세요.", "계약 조건이 바뀌지 않았는지 다시 확인하고"),
   ("관계, 애정", "생각이 많아 말수가 줄면 상대가 서운해할 수 있습니다. 결론이 나지 않아도 지금 마음을 먼저 나누세요.", None),
   ("건강, 주의", "생각이 많아 잠이 얕아지고 예민해지기 쉽습니다. 밤에는 화면을 멀리하고 생각은 적어서 비우세요.", None)],
  "확인한 뒤에 움직여도 늦지 않습니다."),
 ("경오(庚午)", "午", "윗사람과의 엇갈림을 조심하는 달", [
   ("일, 직장", "일지 오화가 한 해의 오화와 겹쳐 직장과 윗사람의 압박이 커집니다. 이달의 축토와는 원진으로 엇갈려 도와주던 사람과 상사 사이에서 난처해질 수 있습니다. 보고 순서와 절차를 지키고, 억울한 일은 기록으로 남기세요.", "보고 순서와 절차를 지키고, 억울한 일은 기록으로 남기세요."),
   ("재물", "자존심 때문에 쓰는 돈이 늘기 쉽습니다. 큰 구매와 투자는 입춘 뒤로 미루고 비상금은 따로 지켜 두세요.", None),
   ("관계, 애정", "일지는 배우자 자리라 바깥의 스트레스가 가까운 사람에게 향하기 쉬운 일주입니다. 힘든 마음은 탓하기보다 솔직하게 털어놓으세요.", "바깥의 스트레스가 가까운 사람에게 향하기 쉬운 일주입니다."),
   ("건강, 주의", "긴장이 이어져 열이 오르고 잠이 얕아지기 쉽습니다. 무리한 일정은 덜어 내고 따뜻한 차로 마음을 가라앉히세요.", None)],
  "절차를 지키면 나를 지킬 수 있습니다."),
 ("경신(庚申)", "申", "힘은 넘치지만 돈은 지켜야 하는 달", [
   ("일, 직장", "일지 신금에 이달의 신금까지 더해져 쇠의 기운이 매우 강해집니다. 추진력과 결단력이 좋아 어려운 일도 밀어붙여 해냅니다. 다만 내 방식이 옳아도 설명은 친절하게 해야 팀워크가 지켜집니다.", "추진력과 결단력이 좋아 어려운 일도 밀어붙여 해냅니다."),
   ("재물", "나와 같은 기운이 강하면 돈을 두고 경쟁이 생깁니다. 형제, 친구와의 돈거래나 동업 제안은 이달만큼은 피하세요. 버는 것보다 지키는 것이 남는 달입니다.", "형제, 친구와의 돈거래나 동업 제안은 이달만큼은 피하세요."),
   ("관계, 애정", "같은 분야의 경쟁자가 눈에 띄어 자존심이 상할 수 있습니다. 비교보다 내 길에 집중하면 결과가 말해 줍니다.", None),
   ("건강, 주의", "기운이 넘쳐 무리하기 쉽습니다. 찬 바람에 폐와 기관지가 약해지기 쉬우니 목을 따뜻하게 하세요.", None)],
  "힘은 쓰고 지갑은 닫으세요."),
 ("경술(庚戌)", "戌", "인정받되 약속은 다져야 하는 달", [
   ("일, 직장", "일지 술토가 한 해의 오화와 오술(午戌)로 합을 이뤄 책임감으로 윗사람의 신뢰를 얻습니다. 다만 이달의 축토와 축술(丑戌)로 부딪혀 업무 조건이나 담당이 바뀌기 쉬우니 말로 한 약속은 문서로 남기세요.", "말로 한 약속은 문서로 남기세요."),
   ("재물", "다가오는 정미년에 미토까지 더해지면 변동이 커지니 묵은 정산과 애매한 돈 약속은 입춘 전에 정리하세요. 자격이나 교육처럼 나에게 하는 투자는 아깝지 않습니다.", "묵은 정산과 애매한 돈 약속은 입춘 전에 정리하세요."),
   ("관계, 애정", "믿음직한 모습이 매력이 됩니다. 다만 혼자 짊어지는 일이 많으니 가족에게 힘든 점을 솔직하게 나누세요.", None),
   ("건강, 주의", "맡은 일이 많아 피로가 쌓이기 쉽습니다. 쉬는 날을 정해 두고, 미끄러운 길에서는 서두르지 마세요.", None)],
  "믿음은 지키고 약속은 문서로 남기세요."),
]

RATE = {"경자(庚子)": (4, [4, 3, 4, 2]), "경인(庚寅)": (4, [4, 3, 4, 3]), "경진(庚辰)": (3, [3, 3, 3, 3]),
        "경오(庚午)": (2, [3, 2, 2, 3]), "경신(庚申)": (3, [4, 2, 3, 3]), "경술(庚戌)": (3, [4, 3, 3, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("庚", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_gyeong_sinchuk")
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
