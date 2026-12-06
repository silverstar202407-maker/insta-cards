import os, sys
sys.path.insert(0, "/home/claude/insta-cards/tools")
import doyosijeol_magazine as M
from doyosijeol_magazine import page, mark, url

P = {"pri": "#2b2b30", "dark": "#141417", "acc": "#b8893a", "chip": "#ece7dc", "hl": "#f6d98a"}
GOLD = "#b8893a"
HEAD = "경금 일간, 경자월 운세"
img = {"cover": url("/home/claude/emb/dsimg/cover.png"), "outro": url("/home/claude/emb/dsimg/cover.png")}
for k in list(img):
    for e in ("png", "jpg"):
        f = f"/home/claude/emb/gyimg/{k}.{e}"
        if os.path.exists(f):
            img[k] = url(f)


def bd(ch, w=84):
    return f'<img src="{url("/home/claude/emb/gz/%d.png" % ord(ch))}" style="width:{w}px;height:{w}px;object-fit:contain;display:block;flex-shrink:0">'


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
        f'<img src="{img["cover"]}" style="width:1080px;height:780px;object-fit:cover;display:block">'
        f'<div style="flex-grow:1;background:#f6f2ea;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:20px 60px;box-sizing:border-box">'
        f'<div style="display:flex;gap:14px;align-items:center">'
        f'<p style="margin:0;font-size:28px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:40px;padding:9px 30px;letter-spacing:2px">도요시절</p>'
        f'<p style="margin:0;font-size:28px;font-weight:900;color:{P["pri"]};background:linear-gradient(90deg,#e9cf8f,#c99a45);border-radius:40px;padding:9px 30px">★ 구독자 전용 프리미엄 운세</p></div>'
        f'<h1 style="margin:0;font-size:84px;line-height:1.18;font-weight:900;color:#141414;text-align:center;letter-spacing:-3px">경금 일간<br><span style="color:{GOLD}">12월 경자월</span> 운세</h1>'
        f'<p style="margin:0;font-size:32px;font-weight:700;color:{P["pri"]};letter-spacing:1px">2026. 12. 7 – 2027. 1. 5</p></div>', P["pri"])


INFO = [
 ("庚", "월간 경금(庚), 비견",
  "월간에 나와 같은 경금이 들어와 비견이 됩니다. 비견은 나를 지지하는 동료이자 같은 것을 두고 다투는 경쟁자입니다. 자존심과 독립심이 강해져 남의 지시보다 내 방식대로 하고 싶어지고, 돈과 공을 나눠야 하는 일이 생기기 쉽습니다.",
  "자존심과 독립심이 강해져"),
 ("子", "월지 자수(子), 상관",
  "월지 자수는 경금이 낳는 물로 상관에 해당합니다. 상관은 말, 기술, 표현, 창의력을 뜻합니다. 머리가 빠르게 돌고 낡은 규칙이나 비효율을 보면 바꾸고 싶어집니다. 기술과 콘텐츠로 성과를 내기 좋은 반면 말이 날카로워지기 쉽습니다.",
  "기술과 콘텐츠로 성과를 내기 좋은 반면"),
 ("午", "자오충, 상관이 관을 치다",
  "2026년 병오(丙午)는 경금에게 직장, 윗사람, 규칙, 명예를 뜻하는 관성입니다. 이달의 자수가 한 해의 오화를 정면으로 쳐 조직과 부딪히기 쉽습니다. 다만 겨울의 쇠와 물은 불을 만나야 따뜻해지는 구조라, 예의를 지키고 실력으로 증명하면 오히려 능력을 인정받는 달이 됩니다.",
  "예의를 지키고 실력으로 증명하면 오히려 능력을 인정받는 달"),
]


def info():
    items = [f'<div style="display:flex;gap:24px;align-items:flex-start">{bd(ch, 92)}'
             f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:38px;line-height:1.25;font-weight:900;color:#141414;letter-spacing:-1px">{t}</h2>'
             f'{body(b, hl, 29)}</div></div>' for ch, t, b, hl in INFO]
    return textpage("경자월이란", title("경자월, 경금에게 어떤 달일까", "차가운 쇠가 물을 만나는 달"), SEP.join(items))


FLOW = [
 ("초반", "12/7 ~ 12/21", "대설로 자수가 들어오면서 상관의 기운이 가장 날카로운 때입니다. 회의, 보고, 단톡방에서 말이 앞서기 쉬우니 중요한 발언은 정리해서 문서로 남기세요. 이직, 계약 해지, 관계 정리 같은 큰 결정은 이 기간에 내리지 않는 것이 좋습니다.",
  "중요한 발언은 정리해서 문서로 남기세요."),
 ("전환", "12/22 동지 전후", "동지부터 양의 기운이 처음 생겨납니다. 차가운 물에 묻혀 있던 불(관성)이 살아나는 때라 서먹해진 윗사람과 화해하고 평가를 회복하기에 좋습니다. 감사 인사나 연말 보고를 이 무렵에 하면 효과가 큽니다.",
  "서먹해진 윗사람과 화해하고 평가를 회복하기에 좋습니다."),
 ("후반", "12/23 ~ 1/5", "한 해의 성과를 정리하고 새해를 준비하는 시기입니다. 이달에 떠오른 아이디어와 계획을 문서로 남겨 두면 1월 신축월에 바로 실행으로 이어집니다. 연말 모임이 많아지니 지출과 체력 관리를 함께 챙기세요.",
  "문서로 남겨 두면 1월 신축월에 바로 실행으로 이어집니다."),
]


def flow():
    items = [f'<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:16px">'
             f'<span style="font-size:25px;font-weight:900;color:#fff;background:{P["pri"]};border-radius:30px;padding:4px 18px">{lab}</span>'
             f'<h2 style="margin:0;font-size:42px;font-weight:900;color:#141414;letter-spacing:-1px">{d}</h2></div>{body(b, hl, 30)}</div>' for lab, d, b, hl in FLOW]
    return textpage("이달의 흐름", title("언제 조심하고, 언제 움직일까", "경자월 한 달의 흐름"), SEP.join(items))


IJ = [
 ("경자(庚子)", "子", "상관이 두 배, 말이 칼이 되는 달", [
   ("일, 직장", "일지와 월지가 모두 자수라 상관의 기운이 두 배가 됩니다. 아이디어와 말솜씨가 최고조라 기획, 발표, 기술 업무에서 누구보다 돋보입니다. 그러나 윗사람의 판단이 답답하게 느껴져 바른말이 직설로 튀어나오기 쉽습니다. 반박은 하루 묵혔다가 문서로 하세요.", "반박은 하루 묵혔다가 문서로 하세요."),
   ("재물", "기술, 강의, 글, 콘텐츠처럼 말과 손으로 버는 돈이 들어옵니다. 프리랜서나 부업을 하고 있다면 단가를 올려 볼 만한 달입니다. 반면 기분에 따라 쓰는 충동 지출도 커지니 연말 예산을 미리 정해 두세요.", "단가를 올려 볼 만한 달입니다."),
   ("관계, 애정", "솔직함이 지나쳐 가까운 사람이 상처받기 쉽습니다. 여성은 연인, 배우자에게 불만이 쏟아지기 쉬우니 칭찬을 먼저 건네세요. 남성은 표현력이 좋아져 고백과 화해에 유리합니다. 단톡방의 농담도 한 번 더 읽고 보내세요.", None),
   ("건강, 주의", "이직, 퇴사 충동이 여섯 일주 중 가장 큽니다. 자오충이 겹쳐 직장과 집 모두 흔들릴 수 있으니 큰 결정은 1월 소한 이후로 미루세요. 몸이 차가워지기 쉬워 신장, 방광, 허리를 따뜻하게 지키세요.", "큰 결정은 1월 소한 이후로 미루세요.")],
  "침묵이 가장 강한 무기입니다."),
 ("경인(庚寅)", "寅", "재주가 돈으로 이어지는 달", [
   ("일, 직장", "이달의 자수가 일지 인목(편재)을 키워 재주가 재물을 낳는 흐름이 만들어집니다. 아이디어가 곧 거래와 매출로 이어져 영업, 협상, 사업 제안에서 성과가 납니다. 다만 인오(寅午)가 합을 이뤄 윗사람의 기대와 요구도 함께 커집니다.", "영업, 협상, 사업 제안에서 성과가 납니다."),
   ("재물", "부업, 추가 수당, 새 거래처처럼 돈 들어올 길이 여러 갈래로 보입니다. 큰 투자보다 내가 직접 움직여 버는 돈이 남는 달이니 발로 뛰는 일을 늘리세요. 받을 돈은 연말 전에 꼭 정리해 두세요.", "돈 들어올 길이 여러 갈래로 보입니다."),
   ("관계, 애정", "남성은 이성 인연이 활발해지고 연말 모임에서 좋은 만남이 생깁니다. 여성은 연인, 배우자의 지지를 받아 일에 힘이 납니다. 아버지나 윗세대와 돈 이야기가 오갈 수 있으니 서로의 입장을 먼저 들어 주세요.", None),
   ("건강, 주의", "일과 약속이 한꺼번에 몰려 체력이 떨어지기 쉽습니다. 간과 눈의 피로가 쌓이지 않게 연말 모임은 골라서 가고 수면 시간을 지키세요. 무리한 운전과 과음도 피하세요.", None)],
  "투자보다 영업으로 버세요."),
 ("경진(庚辰)", "辰", "생각이 정리되어 문서에 강한 달", [
   ("일, 직장", "자진(子辰)이 합을 이뤄 흩어졌던 아이디어가 하나의 계획으로 모입니다. 일지 진토(편인)가 생각을 정리해 주어 기획서, 보고서, 계약, 자격 공부에 운이 붙습니다. 새해 사업 계획이나 포트폴리오를 준비하기 좋은 달입니다.", "기획서, 보고서, 계약, 자격 공부에 운이 붙습니다."),
   ("재물", "서류로 받는 돈, 정산, 환급, 계약금처럼 문서가 돈이 되는 달입니다. 미뤄 둔 서류 업무를 처리하면 생각지 못한 돈이 들어옵니다. 부동산, 보험 같은 장기 계약은 조건을 꼼꼼히 비교한 뒤 진행하세요.", "문서가 돈이 되는 달입니다."),
   ("관계, 애정", "머리로 따지는 말투가 차갑게 들릴 수 있습니다. 논리보다 공감을 먼저 표현하면 관계가 부드러워집니다. 어머니나 스승처럼 나를 도와준 분께 연말 인사를 드리면 좋은 도움이 돌아옵니다.", None),
   ("건강, 주의", "생각이 많아 잠이 얕아지고 예민해지기 쉽습니다. 밤에는 화면을 멀리하고, 생각은 적어서 비우세요. 위장이 약해지기 쉬우니 늦은 야식은 줄이세요.", None)],
  "떠오른 생각은 바로 적어 두세요."),
 ("경오(庚午)", "午", "자리와 인연이 흔들리는 달", [
   ("일, 직장", "이달의 자수가 일지 오화(정관)를 정면으로 치는 자오충이 직접 일어납니다. 부서 이동, 역할 변화, 상사와의 마찰처럼 내 자리가 흔들리는 일이 생기기 쉽습니다. 억울한 일이 있어도 감정보다 기록으로 대응하세요.", "감정보다 기록으로 대응하세요."),
   ("재물", "갑작스러운 수리비, 경조사비 같은 예상 밖 지출이 생길 수 있습니다. 비상금은 따로 지켜 두고 큰 구매는 미루세요. 변동이 큰 투자는 이달만큼은 쉬어 가는 편이 안전합니다.", None),
   ("관계, 애정", "일지는 배우자 자리라 배우자, 연인과의 다툼을 가장 조심해야 하는 일주입니다. 감정이 오를 때는 자리를 피하고 다음 날 대화하세요. 동지 이후에는 오해가 풀리고 관계가 다시 따뜻해집니다.", "배우자, 연인과의 다툼을 가장 조심해야 하는 일주입니다."),
   ("건강, 주의", "이동과 변동이 많은 달이라 교통, 낙상 같은 안전 문제를 먼저 챙기세요. 물과 불이 부딪혀 심장, 혈압, 눈의 피로가 생기기 쉬우니 무리한 일정은 줄이세요.", None)],
  "큰 결정은 동지 뒤로 미루세요."),
 ("경신(庚申)", "申", "실력으로 이름을 알리는 달", [
   ("일, 직장", "신자(申子)가 합을 이뤄 상관의 기운이 크게 모입니다. 기술, 발표, 콘텐츠처럼 실력을 보여 주는 일에서 이름이 알려질 기회가 옵니다. 일지 신금(비견)의 추진력까지 더해져 혼자서도 큰일을 해냅니다.", "이름이 알려질 기회가 옵니다."),
   ("재물", "실력이 곧 수입이 되는 달입니다. 다만 비견이 겹쳐 돈과 공을 나눠야 하는 일이 생기니 동업, 공동 투자, 돈거래는 피하세요. 내 이름을 걸고 하는 일은 계약 조건을 분명히 해 두세요.", "동업, 공동 투자, 돈거래는 피하세요."),
   ("관계, 애정", "같은 분야의 경쟁자가 눈에 띄어 자존심이 상할 수 있습니다. 비교보다 내 길에 집중하면 결과가 말해 줍니다. 형제, 친구와의 돈 문제는 이달에 꺼내지 않는 것이 좋습니다.", None),
   ("건강, 주의", "고집이 세지는 달이라 팀워크에서 마찰이 생기기 쉽습니다. 내 방식이 옳아도 설명은 친절하게 하세요. 찬 바람에 폐, 기관지가 약해지기 쉬우니 목을 따뜻하게 하세요.", None)],
  "실력은 보여 주고, 자랑은 아끼세요."),
 ("경술(庚戌)", "戌", "가장 안정적으로 인정받는 달", [
   ("일, 직장", "일지 술토(편인)가 이달의 자수를 막아 주어 말실수가 적습니다. 오술(午戌)이 합을 이뤄 관성과 인성이 서로 돕는 구조라 책임감으로 윗사람의 신뢰를 얻고 승진과 평가에 유리합니다.", "책임감으로 윗사람의 신뢰를 얻고 승진과 평가에 유리합니다."),
   ("재물", "큰돈보다 꾸준한 수입이 쌓이는 달입니다. 연말 정산, 보험, 적금처럼 지키는 재테크를 꼼꼼히 챙기세요. 자격증이나 교육처럼 나에게 하는 투자는 새해에 돈이 되어 돌아옵니다.", "나에게 하는 투자는 새해에 돈이 되어 돌아옵니다."),
   ("관계, 애정", "믿음직한 모습이 매력이 됩니다. 연말에 먼저 손을 내밀면 오래된 관계가 더 깊어집니다. 조언을 구하는 후배나 동료가 늘어나니 기꺼이 시간을 내 주세요.", None),
   ("건강, 주의", "맡은 일을 혼자 짊어지기 쉬워 피로가 쌓입니다. 일은 나눠 맡기고 쉬는 날을 정해 두세요. 위장과 피부가 건조해지기 쉬우니 물을 자주 마시세요.", None)],
  "지금 쌓은 신뢰가 새해의 자리가 됩니다."),
]

RATE = {"경자(庚子)": (3, [3, 4, 2, 2]), "경인(庚寅)": (4, [4, 5, 4, 3]), "경진(庚辰)": (4, [5, 4, 3, 3]),
        "경오(庚午)": (2, [2, 2, 2, 3]), "경신(庚申)": (4, [5, 3, 3, 3]), "경술(庚戌)": (5, [5, 4, 5, 4])}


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


pages = [("01_표지", cover()), ("02_경자월", info()), ("03_이달의_흐름", flow())]
for i, J in enumerate(IJ, 1):
    pages.append((f"{i + 3:02d}_{J[0][:2]}일주", ilju(i, *J)))
pages.append(("10_신년운세_안내", M.outro({"header": HEAD}, P, img, dict(M.DEFAULT_POS, outro="center 50%"))))

out = "/home/claude/emb/out/gyeong"
os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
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
