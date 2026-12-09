"""2027 띠별 찰떡궁합 vs 최악의 궁합 (list4 형식). 사용: python3 neungpa_match27_gen.py 丑寅卯... -> /home/claude/insta-cards/neungpa-extra/match27/<en>/"""
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neungpa_luck27_gen import *
HAE = ['子未','丑午','寅巳','卯辰','申亥','酉戌']
MONB = {gz[1]: (m, gz) for m, gz in MON}
EN = dict(zip(Z, ['rat','ox','tiger','rabbit','dragon','snake','horse','sheep','monkey','rooster','dog','pig']))
GUK = {'申子辰':('수국','물길이 열려 돈이 도는 속도가 빨라진다.'), '亥卯未':('목국','나무가 뻗듯 하는 일이 쑥쑥 자란다.'),
       '寅午戌':('화국','불이 붙듯 의욕과 추진력이 커진다.'), '巳酉丑':('금국','결단이 서서 매듭이 깔끔해진다.')}
BANGN = {'寅卯辰':'동방 목','巳午未':'남방 화','申酉戌':'서방 금','亥子丑':'북방 수'}
def ro(k): return '로' if (not bat(k)) or (ord(k[-1])-0xAC00)%28==8 else '으로'
def gzk(gz): return GK[gz[0]]+ZK[gz[1]]
def nmz(z): return ZN[z] + '띠'
def relset(z, m):
    g, b = rels(z, m)
    if (p := pair(z, m, HAE)): b.append((5, '해', ZK[p[0]] + ZK[p[1]] + '해'))
    return sorted(g), sorted(b)
def build(z):
    goods, bads = [], []
    for m in Z:
        if m == z: continue
        g, b = relset(z, m)
        if g: goods.append((g[0][0], m, g[0]))
        elif b: bads.append((b[0][0], m, b[0]))
    goods.sort(key=lambda x: (x[0], Z.index(x[1]))); bads.sort(key=lambda x: (x[0], Z.index(x[1])))
    goods, bads = goods[:4], bads[:4]
    zk = ZK[z]; nm = nmz(z)
    def rowg(m, r):
        mn, gz = MONB[m]; kind = r[1]; mnm = nmz(m); tag = r[2]
        if kind == '육합': h, b = '가장 찰떡인 짝', f'서로 끌어당겨 한 몸처럼 맺어지는 합이다. 곁에 두면 마음과 돈이 함께 안정된다.'; u = f'동업과 연애는 {mnm}와 먼저 의논하라.'
        elif kind == '반합':
            t = [t for t in SAM if z in t and m in t][0]; gk, eff = GUK[t]
            h, b = '함께하면 일이 풀리는 짝', f'{gk} 삼합의 두 글자가 만나 힘이 합쳐진다. {eff}'; u = f'큰 계획은 {mn}월에 {mnm}와 시작하라.'
        else:
            t = [t for t in BANG if z in t and m in t][0]
            h, b = '같은 기운이라 편안한 짝', f'{"".join(ZK[c] for c in t)} {BANGN[t]}{ro(BANGN[t])} 묶이는 같은 편이다. 속마음을 숨기지 않아도 되는 사이다.'; u = f'{mn}월에는 {mnm}와 마음을 나눠라.'
        if m == '未': b = b.rsplit('. ', 1)[0] + '. 올해 양띠 해라 인연이 더 힘을 받는다.' if b.count('. ') else b
        return {'badge': m, 'sub': mnm, 'tag': tag, 'h': h, 'b': b, 'u': u}
    def rowb(m, r):
        mn, gz = MONB[m]; kind = r[1]; mnm = nmz(m); tag = r[2]
        if kind == '충': h, b, u = '정면으로 부딪히는 짝', f'서로 맞서는 충이다. 사소한 말다툼이 큰 싸움으로 번지고 {mn}월 {gzk(gz)}월에 가장 거세다.', f'큰 결정은 {mn}월에 {mnm}와 하지 마라.'
        elif kind == '형': h, b, u = '말이 칼이 되는 짝', f'가까울수록 말이 거칠어지는 형이다. {mn}월 {gzk(gz)}월에는 말조심이 필요하다.', f'직설과 농담은 {mnm}에게 줄여라.'
        elif kind == '원진': h, b, u = '정은 깊은데 자꾸 어긋나는 짝', '잘해 주고도 서운함이 쌓이는 원진이다. 작은 오해가 오래 간다.', '서운한 말은 그날 풀어라.'
        elif kind == '파': h, b, u = '맺고도 깨지기 쉬운 짝', '잘 맺은 일도 흐지부지 흩어지는 파다. 돈 거래와 약속이 얽히면 틀어지기 쉽다.', f'돈 거래는 {mnm}와 기록으로 남겨라.'
        else: h, b, u = '아끼다 상처 주는 짝', '가까운 사이에서 은근히 해를 입히는 해(害)다. 도와주고도 섭섭한 소리를 듣기 쉽다.', '부탁과 보증은 거절하라.'
        if m == '未': b += ' 올해는 양띠 해라 더 짙다.'
        return {'badge': m, 'sub': mnm, 'tag': tag.replace(' ', ' '), 'h': h, 'b': b, 'u': u}
    rg = [rowg(m, r) for _, m, r in goods]; rb = [rowb(m, r) for _, m, r in bads]
    ng, nb = len(rg), len(rb); NUM = {3: '세', 4: '네'}
    leadb = f'{nm}의 {z}{wa(zk)} <em>부딪히거나 어긋나는 띠</em>가 최악의 궁합이다.' + (' 올해는 양띠 해라 특히 조심해야 한다.' if any(m == '未' for _, m, _ in bads) and z != '未' else '')
    pg = [{'kicker': '2027년 정미년(丁未年) 궁합', 't1': nm, 't2': '찰떡궁합 띠', 'hint': '활용', 'lead': f'{nm}의 {z}{wa(zk)} <em>합을 이루는 띠</em>가 찰떡궁합이다. 2027년에도 이 {NUM.get(ng, str(ng))} 띠를 곁에 두면 일이 풀린다.', 'rows': rg},
          {'kicker': '2027년 정미년(丁未年) 궁합', 't1': nm, 't2': '최악의 궁합 띠', 'hint': '주의', 'lead': leadb, 'rows': rb}]
    base = 1960 + (Z.index(z) if Z.index(z) < 8 else Z.index(z) - 12); years = [base + 12 * k for k in range(5)]
    def ln(lst, key): return ', '.join(f'{EMO[m]} {nmz(m)}({r[2]})' for _, m, r in lst)
    cap = (f"🍀2027년 {nm} 찰떡궁합 vs 최악의 궁합🍀\n\n✨️복채는 좋아요로 부탁드립니다.✨️\n\n2027년 정미년(丁未年), {nm}의 {z}{wa(zk)} 합을 이루는 띠는 곁에 둘수록 좋고 충, 원진, 형, 파로 부딪히는 띠는 조심해야 한다.\n"
           + ('올해는 양띠 해라 자미 원진과 해가 겹치니 서운한 말은 그날 풀어라.\n' if z == '子' else '') +
           f"\n💕 찰떡궁합 : {ln(goods, 0)}\n💔 최악의 궁합 : {ln(bads, 0)}\n\n{EMO[z]} {nm} : {', '.join(map(str, years))}년생\n\n"
           "내 띠가 있다면 팔로우와 좋아요, 저장 해주세요.\n\n🙏 간절한 소원이 있다면 댓글에 남겨주세요.\n#사주 #운세 #신년운세 #대박 #명언\n")
    return {'pal': PAL[z], 'ad': 'C', 'pages': pg}, cap
if __name__ == '__main__':
    ADS = ['D', 'A', 'B', 'C']
    for i, z in enumerate(sys.argv[1]):
        d, cap = build(z); d['ad'] = ADS[i % 4]
        o = f'/home/claude/insta-cards/neungpa-extra/match27/{EN[z]}'; os.makedirs(o, exist_ok=True)
        json.dump(d, open(f'{o}/data.json', 'w'), ensure_ascii=False, indent=1); open(f'{o}/caption.txt', 'w').write(cap)
        print(z, len(d['pages'][0]['rows']), len(d['pages'][1]['rows']))
