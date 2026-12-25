import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "갑목 일간, 신축월 운세"
IMGDIR = os.path.join(HERE, "2027-01_gap_sinchuk", "img")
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
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">갑목 일간<br><span style="color:{GOLD}">1월 신축월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2027. 1. 5 – 2027. 2. 3</p></div></div>', P["pri"])


INFO = [
 ("辛", "월간 신금(辛), 정관",
  "월간의 신금은 갑목을 다듬는 쇠로 정관에 해당합니다. 정관은 직장, 직책, 규칙, 평가, 명예를 뜻합니다. 새해 업무 배치와 목표가 정해지면서 책임이 분명해지고, 원칙을 지키는 사람이 인정받습니다. 여성에게는 남편, 연인의 자리이기도 합니다.",
  "원칙을 지키는 사람이 인정받습니다."),
 ("丑", "월지 축토(丑), 정재이자 귀인",
  "월지 축토는 갑목이 뿌리내려 다스리는 땅으로 정재에 해당합니다. 정재는 월급, 정산, 저축처럼 성실하게 모으는 돈입니다. 축토는 갑목의 천을귀인이기도 해서, 곤란한 순간에 도와줄 사람이 나타나는 달입니다. 남성에게는 아내, 연인의 자리입니다.",
  "곤란한 순간에 도와줄 사람이 나타나는 달입니다."),
 ("午", "축오 원진, 말이 규칙과 부딪히다",
  "2026년 병오(丙午)는 갑목이 피워 내는 불로 말, 표현, 재주를 뜻합니다. 이달의 축토와 한 해의 오화가 원진으로 엇갈려 하고 싶은 말과 지켜야 할 규칙이 부딪히기 쉽습니다. 다만 한겨울 나무에게 불은 꼭 필요한 온기라, 재주를 규칙 안에서 쓰면 오히려 빛을 봅니다.",
  "재주를 규칙 안에서 쓰면 오히려 빛을 봅니다."),
]

def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("신축월이란", title("신축월, 갑목에게 어떤 달일까", "언 땅의 큰 나무가 봄을 기다리는 달"), SEP.join(items))


FLOW = [
 ("초반", "1/5 ~ 1/19", "소한과 함께 정관의 기운이 들어와 새해 목표, 업무 분장, 평가 기준이 정해지는 때입니다. 처음 정한 약속과 원칙이 한 해의 평판이 되니 지각, 마감, 보고를 특히 꼼꼼히 지키세요. 새 일은 크게 벌이기보다 맡은 일부터 정리하세요.",
  "처음 정한 약속과 원칙이 한 해의 평판이 되니"),
 ("전환", "1/20 대한 전후", "한 해 중 가장 추운 때로 축토의 기운이 가장 깊어집니다. 연말정산, 미수금, 카드값처럼 돈의 흐름을 정리하기 좋은 때라 새는 돈을 막고 받을 돈을 챙기면 이달의 재물운이 살아납니다. 귀인의 도움도 이 무렵에 닿기 쉽습니다.",
  "새는 돈을 막고 받을 돈을 챙기면 이달의 재물운이 살아납니다."),
 ("후반", "1/21 ~ 2/3", "2월 4일 입춘부터 정미년이 시작됩니다. 새해에는 재물과 자리의 변화가 커지니, 이 기간에 계약, 이직, 큰 지출 계획을 미리 점검해 두세요. 설을 앞두고 경조사와 모임이 많아지니 체력과 지출을 함께 관리하세요.",
  "이 기간에 계약, 이직, 큰 지출 계획을 미리 점검해 두세요."),
]

def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "신축월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("갑자(甲子)", "子", "합이 돈과 귀인을 부르는 달", [
   ("일, 직장", "일지 자수와 이달의 축토가 자축(子丑)으로 합을 이뤄 생각과 현실이 한데 묶입니다. 미뤄 둔 계획이 구체적인 일정과 예산으로 정리되고, 윗사람이 내 제안에 힘을 실어 줍니다. 자료와 근거를 갖춰 보고하면 바로 통과되기 쉽습니다.", "윗사람이 내 제안에 힘을 실어 줍니다."),
   ("재물", "합이 재물로 변하는 흐름이라 여섯 일주 중 재물운이 가장 좋습니다. 월급 외 정산, 환급, 상여처럼 정해진 돈이 들어오고, 꾸준히 모아 온 저축이 목돈의 모양을 갖춥니다. 적금이나 청약처럼 묶어 두는 재테크를 시작하기 좋습니다.", "여섯 일주 중 재물운이 가장 좋습니다."),
   ("관계, 애정", "남성은 아내, 연인과 마음이 잘 맞고 소개로 좋은 인연을 만나기 쉽습니다. 여성은 믿음직한 사람과 관계가 진지해집니다. 어머니나 스승처럼 나를 아껴 온 분께 새해 인사를 드리면 뜻밖의 도움이 돌아옵니다.", None),
   ("건강, 주의", "한 해의 오화와 일지 자수가 부딪히는 해라 마음이 들뜨고 잠이 얕아지기 쉽습니다. 저녁 일정은 줄이고 몸을 따뜻하게 하세요. 좋은 흐름일수록 보증과 돈거래는 정중히 거절하세요.", "보증과 돈거래는 정중히 거절하세요.")],
  "모아 둔 것이 목돈이 되는 달입니다."),
 ("갑인(甲寅)", "寅", "힘은 넘치지만 돈은 지켜야 하는 달", [
   ("일, 직장", "일지 인목이 갑목의 뿌리라 추위 속에서도 기운이 꺾이지 않습니다. 맡은 일을 끝까지 밀어붙이는 힘이 강해 새해 첫 성과를 빠르게 냅니다. 다만 정관의 달이라 내 방식만 고집하면 윗사람과 엇갈리니 보고를 자주 하세요.", "보고를 자주 하세요."),
   ("재물", "나와 같은 기운이 강하면 재물을 두고 경쟁이 생깁니다. 지인의 투자 권유, 공동 구매, 돈을 빌려 달라는 부탁이 들어오기 쉬우니 신중하게 판단하세요. 이달은 버는 것보다 지키는 것이 남는 달입니다.", "이달은 버는 것보다 지키는 것이 남는 달입니다."),
   ("관계, 애정", "친구, 동료와 어울릴 일이 많아지고 분위기를 이끄는 역할을 맡습니다. 그만큼 가족이나 연인이 서운해할 수 있으니 주말 하루는 비워 두세요. 경쟁자와의 비교는 마음에 담지 마세요.", None),
   ("건강, 주의", "기운이 좋은 만큼 무리하기 쉽습니다. 운동은 꾸준히 하되 갑자기 강도를 올리지 마세요. 찬 바람에 근육과 관절이 굳기 쉬우니 충분히 풀어 주세요.", None)],
  "지갑은 닫고 실력은 여세요."),
 ("갑진(甲辰)", "辰", "돈길은 넓고 약속은 흔들리기 쉬운 달", [
   ("일, 직장", "일지 진토와 이달의 축토가 모두 재물의 땅이라 돈과 관련된 일이 한꺼번에 몰립니다. 영업, 정산, 예산 업무에서 능력을 보여 줄 기회가 옵니다. 다만 축진(丑辰)이 서로 깨뜨리는 관계라 일정과 조건이 바뀌기 쉬우니 합의는 문서로 남기세요.", "합의는 문서로 남기세요."),
   ("재물", "들어올 돈의 길이 여러 갈래로 열리지만, 계약이 미뤄지거나 조건이 바뀌는 일도 함께 생깁니다. 계약금, 잔금 날짜를 다시 확인하고 부동산이나 큰 거래는 서류를 꼼꼼히 보세요. 작은 돈이 자주 들어오는 달입니다.", "계약금, 잔금 날짜를 다시 확인하고"),
   ("관계, 애정", "남성은 이성 인연이 많아지지만 약속이 자주 엇갈릴 수 있으니 일정을 미리 맞추세요. 여성은 일과 돈 문제로 바빠져 연인에게 소홀해지기 쉽습니다. 짧은 연락이라도 자주 하세요.", None),
   ("건강, 주의", "일이 많아 끼니를 거르거나 급하게 먹기 쉽습니다. 위장을 아끼고 따뜻한 음식을 챙기세요. 서류와 숫자를 오래 보는 만큼 눈과 어깨도 자주 풀어 주세요.", None)],
  "약속은 말보다 문서로 하세요."),
 ("갑오(甲午)", "午", "말과 감정이 엇갈리기 쉬운 달", [
   ("일, 직장", "일지 오화가 이달의 축토와 원진으로 엇갈리고, 한 해의 오화와도 겹쳐 하고 싶은 말이 넘칩니다. 정관의 달이라 규칙과 평가가 엄격해지는데, 이때 바른말이 직설로 나오면 손해를 봅니다. 의견은 근거와 함께 정중하게 전하세요.", "의견은 근거와 함께 정중하게 전하세요."),
   ("재물", "기분에 따라 쓰는 지출이 늘기 쉽습니다. 재주로 버는 돈은 들어오지만 나가는 돈도 빠르니 쓰기 전에 하루만 기다려 보세요. 큰 투자는 입춘 뒤로 미루는 편이 안전합니다.", "쓰기 전에 하루만 기다려 보세요."),
   ("관계, 애정", "일지는 배우자 자리라 사소한 말이 서운함으로 번지기 쉬운 일주입니다. 감정이 올라올 때는 바로 답하지 말고 시간을 두세요. 대한이 지나면 마음이 차분해지고 오해도 풀립니다.", "사소한 말이 서운함으로 번지기 쉬운 일주입니다."),
   ("건강, 주의", "생각이 많아 잠들기 어렵고 쉽게 예민해질 수 있습니다. 밤에는 화면을 멀리하고 따뜻한 차로 마음을 가라앉히세요. 무리한 일정은 줄이세요.", None)],
  "말은 아끼고 기록은 남기세요."),
 ("갑신(甲申)", "申", "책임이 무거운 만큼 자리가 커지는 달", [
   ("일, 직장", "일지 신금과 이달의 신금이 모두 갑목을 다듬는 쇠라 책임과 압박이 함께 커집니다. 윗사람이 여럿이거나 요구가 겹쳐 버거울 수 있지만, 묵묵히 해내면 새해 승진과 평가에서 가장 크게 인정받는 일주입니다.", "새해 승진과 평가에서 가장 크게 인정받는 일주입니다."),
   ("재물", "큰돈이 움직이기보다 성과에 따른 보상이 정해지는 달입니다. 수당, 성과급 조건을 확인해 두고, 회사 일로 쓴 비용은 영수증을 꼭 챙기세요. 무리한 투자보다 안정적인 수입을 지키세요.", None),
   ("관계, 애정", "여성은 듬직한 사람과의 인연이 생기거나 관계가 한 단계 깊어집니다. 남성은 일에 쫓겨 가족과의 시간이 줄기 쉬우니 짧게라도 마음을 표현하세요. 도움을 청하면 귀인이 손을 내밉니다.", "도움을 청하면 귀인이 손을 내밉니다."),
   ("건강, 주의", "긴장이 이어져 어깨와 목이 굳기 쉽습니다. 혼자 다 떠안지 말고 나눠 맡기세요. 찬 공기에 기관지가 약해지기 쉬우니 목을 따뜻하게 하세요.", None)],
  "버거운 일이 다음 자리를 만듭니다."),
 ("갑술(甲戌)", "戌", "돈 문제를 정리하고 넘어가는 달", [
   ("일, 직장", "일지 술토와 이달의 축토가 축술(丑戌)로 부딪혀 맡은 일의 조건이나 담당이 바뀌기 쉽습니다. 불합리한 일이 있어도 감정보다 절차로 대응하면 귀인의 도움으로 무난히 넘어갑니다. 인수인계와 기록을 꼼꼼히 하세요.", "감정보다 절차로 대응하면 귀인의 도움으로 무난히 넘어갑니다."),
   ("재물", "다가오는 정미년에는 미토까지 더해져 재물의 변동이 커집니다. 묵은 빚, 미뤄 둔 정산, 애매한 돈 약속은 입춘 전에 정리해 두세요. 큰 지출과 투자는 이달만큼은 쉬어 가는 편이 좋습니다.", "애매한 돈 약속은 입춘 전에 정리해 두세요."),
   ("관계, 애정", "가족이나 친척 사이에 돈과 관련된 이야기가 오갈 수 있습니다. 서로의 사정을 먼저 듣고 결론은 서두르지 마세요. 연인과는 솔직한 대화가 오히려 관계를 단단하게 합니다.", None),
   ("건강, 주의", "마음이 답답하면 소화가 잘 안되기 쉽습니다. 가볍게 걷는 시간을 늘리고, 이동할 때는 길이 미끄러우니 서두르지 마세요.", None)],
  "정리하고 넘어가면 새해가 가볍습니다."),
]

RATE = {"갑자(甲子)": (4, [4, 5, 4, 3]), "갑인(甲寅)": (3, [4, 2, 3, 4]), "갑진(甲辰)": (3, [3, 4, 3, 3]),
        "갑오(甲午)": (2, [2, 3, 2, 3]), "갑신(甲申)": (4, [5, 3, 4, 3]), "갑술(甲戌)": (3, [3, 2, 3, 3])}

def stars(n, size, on="#d9a441", off="#d8d1c3"):
    return f'<span style="white-space:nowrap;font-size:{size}px;letter-spacing:1px"><span style="color:{on}">{"★" * n}</span><span style="color:{off}">{"★" * (5 - n)}</span></span>'


ICON = {"일, 직장": "#3c5a8a", "재물": "#b8893a", "관계, 애정": "#c0566b", "건강, 주의": "#4f7a5a"}


def ilju(i, name, ji, head, rows, tip):
    tot, sub = RATE[name]
    top = (f'<div style="display:flex;align-items:center;gap:16px">{bd("甲", 100)}{bd(ji, 100)}'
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

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "2027-01_gap_sinchuk")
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
