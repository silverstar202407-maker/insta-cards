import json, os, sys
Z = '子丑寅卯辰巳午未申酉戌亥'
ZK = dict(zip(Z, '자축인묘진사오미신유술해'))
ZN = dict(zip(Z, ['쥐','소','호랑이','토끼','용','뱀','말','양','원숭이','닭','개','돼지']))
EMO = dict(zip(Z, '🐭🐮🐯🐰🐲🐍🐴🐑🐵🐔🐶🐷'))
EL = dict(zip(Z, '수토목목토화화토금금토수'))
G = '甲乙丙丁戊己庚辛壬癸'; GK = dict(zip(G, '갑을병정무기경신임계'))
GE = dict(zip(G, '목목화화토토금금수수'))
GSK = {g: GK[g] + GE[g] for g in G}
CAN = ['甲己','乙庚','丙辛','丁壬','戊癸']
def hapname(a, b):
    p = [x for x in CAN if set(x) == {a, b}][0]; return GK[p[0]] + GK[p[1]] + '합'
NUMK = {1:'한',2:'두',3:'세',4:'네'}
MON = [(1,'辛丑'),(2,'壬寅'),(3,'癸卯'),(4,'甲辰'),(5,'乙巳'),(6,'丙午'),(7,'丁未'),(8,'戊申'),(9,'己酉'),(10,'庚戌'),(11,'辛亥'),(12,'壬子')]
def bat(k): return (ord(k[-1]) - 0xAC00) % 28 != 0
def eun(k): return '은' if bat(k) else '는'
def wa(k): return '과' if bat(k) else '와'
def iga(k): return '이' if bat(k) else '가'
def ida(k): return '이다' if bat(k) else '다'
YUK = ['子丑','寅亥','卯戌','辰酉','巳申','午未']; SAM = ['申子辰','亥卯未','寅午戌','巳酉丑']; BANG = ['寅卯辰','巳午未','申酉戌','亥子丑']
CHUNG = ['子午','丑未','寅申','卯酉','辰戌','巳亥']; HYEONG = ['寅巳','巳申','寅申','丑戌','戌未','丑未','子卯']
WON = ['子未','丑午','寅酉','卯申','辰亥','巳戌']; PA = ['子酉','丑辰','寅亥','卯午','巳申','未戌']; JA = '辰午酉亥'
def pair(a, b, lst):
    for p in lst:
        if set(p) == {a, b} and a != b: return p
def rels(z, m):
    good, bad = [], []
    if (p := pair(z, m, YUK)): good.append((1, '육합', ZK[p[0]] + ZK[p[1]] + ' 육합'))
    for t in SAM:
        if z in t and m in t and z != m: good.append((2, '반합', ''.join(ZK[c] for c in t if c in (z, m)) + ' 반합'))
    for t in BANG:
        if z in t and m in t and z != m: good.append((3, '방합', ''.join(ZK[c] for c in t if c in (z, m)) + ' 방합'))
    if (p := pair(z, m, CHUNG)): bad.append((1, '충', ZK[p[0]] + ZK[p[1]] + '충'))
    if (p := pair(z, m, HYEONG)): bad.append((2, '형', ZK[p[0]] + ZK[p[1]] + '형'))
    if z == m and z in JA: bad.append((2, '자형', ZK[z] * 2 + ' 자형'))
    if (p := pair(z, m, WON)): bad.append((3, '원진', ZK[p[0]] + ZK[p[1]] + ' 원진'))
    if (p := pair(z, m, PA)): bad.append((4, '파', ZK[p[0]] + ZK[p[1]] + '파'))
    return sorted(good), sorted(bad)
SHENG = {'목':'화','화':'토','토':'금','금':'수','수':'목'}
KE = {'목':'토','토':'수','수':'화','화':'금','금':'목'}
def god(me, other):
    if me == other: return '비겁'
    if SHENG[me] == other: return '식상'
    if KE[me] == other: return '재성'
    if KE[other] == me: return '관성'
    return '인성'
NEU = {'비겁':'경쟁이 붙는 달','식상':'재주를 펴는 달','재성':'돈이 도는 달','관성':'책임이 커지는 달','인성':'배움과 문서의 달'}
THEME = {'재성':('돈길이 열리는 달','들어오는 돈이 커지고 막혔던 수입이 트인다.','큰돈 결정은 {m}월에 잡아라'),
         '관성':('자리가 올라가는 달','맡은 일에 힘이 실리고 평판이 한 단계 오른다.','승진, 이직 이야기는 {m}월에 꺼내라'),
         '인성':('문서와 집 운이 드는 달','계약, 부동산, 시험처럼 도장 찍을 일이 순하게 풀린다.','문서와 계약은 {m}월에 몰아라'),
         '식상':('재주가 돈이 되는 달','아이디어와 솜씨가 인정받고 새 일거리가 들어온다.','새 일의 시작은 {m}월로 잡아라'),
         '비겁':('사람이 일을 끌어오는 달','귀인이 소개한 일이 수입으로 이어지고 막힌 자리가 트인다.','{m}월 모임과 소개는 마다하지 마라')}
ALT = [('묵은 일이 매듭지어지는 달','미뤄 둔 계약과 정산이 순하게 풀리고 도와줄 사람이 곁에 선다.','미룬 일은 {m}월에 마무리하라'),('기회가 먼저 찾아오는 달','기다리던 제안이 먼저 들어오고 사람 운이 함께 붙는다.','{m}월 제안은 바로 잡아라'),('기반이 단단해지는 달','집, 저축처럼 쌓이는 운이 들어와 내년을 받칠 기반이 생긴다.','적금과 문서는 {m}월에 정리하라'),('한 해 운이 가장 밝은 달','막혔던 일이 한꺼번에 풀리고 마음도 가벼워진다.','중요한 약속은 {m}월에 잡아라')]
BADT = {'충':('한 해 중 가장 거센 달','{gz}월의 {mk}{p} {zk}{w} 정면으로 충(沖)한다. 이사, 이직, 큰 결정은 피하고 자리를 지켜라.','새 일을 벌이지 말고 지켜라','큰 결정 금지'),
        '형':('말 한마디가 화를 부르는 달','{gz}월의 {mk}{p} {zk}{w} 형(刑)이다. 가까운 사이일수록 사소한 말이 큰 다툼으로 번진다.','서운해도 하루 묵혔다 말하라','말조심'),
        '자형':('스스로를 몰아세우는 달','{gz}월은 {zk}{w} 같은 기운이 겹치는 자형(自刑)이다. 혼자 앓고 무리하다 몸과 마음이 먼저 지친다.','혼자 끌어안지 말고 나눠라','무리 금지'),
        '원진':('서운함이 쌓이는 달','{gz}월의 {mk}{p} {zk}{w} 원진이다. 가까운 사람의 말에 상처받고 오해가 쌓이기 쉽다.','돈거래와 보증은 거절하라','오해 주의'),
        '파':('약속이 어긋나는 달','{gz}월의 {mk}{p} {zk}{w} 파(破)다. 잡아 둔 일정과 계약이 엎어지기 쉬우니 서류와 날짜를 두 번 확인하라.','계약 조건을 한 번 더 따져라','약속 확인')}
PAL = {'子':'purple','丑':'navy','寅':'green','卯':'teal','辰':'gold','巳':'blue','午':'teal','未':'green','申':'purple','酉':'gold','戌':'navy','亥':'blue'}
HAP = {'甲':'己','乙':'庚','丙':'辛','丁':'壬','戊':'癸','己':'甲','庚':'乙','辛':'丙','壬':'丁','癸':'戊'}
def gods10(me, o):
    g = god(GE[me], GE[o]); same = (G.index(me) % 2) == (G.index(o) % 2)
    return {'비겁':('비견','겁재'),'식상':('식신','상관'),'재성':('편재','정재'),'관성':('편관','정관'),'인성':('편인','정인')}[g][0 if same else 1]
GOODS2 = {'정재':'돈이 차곡차곡 쌓이는 달','정관':'인정받고 이름이 서는 달','정인':'도장 찍을 일이 풀리는 달','편재':'수익이 크게 터지는 달','편관':'책임만큼 보상받는 달'}
GOODS3 = {'정재':'목돈이 모이는 달','정관':'책임이 기회가 되는 달','정인':'든든한 뒷배가 생기는 달','편재':'뜻밖의 돈이 드는 달','편관':'위기가 기회로 바뀌는 달','식신':'여유가 돈이 되는 달','상관':'말이 돈이 되는 달','편인':'눈이 트이는 달','비견':'함께 크는 달','겁재':'내 몫을 지키는 달'}
GOODS4 = {'정재':'살림이 넉넉해지는 달','정관':'선발과 합격이 따르는 달','정인':'합격 소식이 오는 달','편재':'수익이 크게 터지는 달','편관':'이름이 오르는 달'}
GOODS2.update({'식신':'여유가 생기는 달','상관':'재능이 빛나는 달','편인':'공부가 길이 되는 달','비견':'동료 덕을 보는 달','겁재':'경쟁에서 앞서는 달'})
def hd(g, n):
    if n <= 1: return GOODS[g][0]
    return [GOODS2, GOODS3, GOODS4][min(n, 4) - 2].get(g, GOODS[g][0])
GOODS = {'정재':('귀한 돈이 드는 달','고정 수입이 늘고 묵은 돈이 돌아온다.'),'편재':('큰돈이 움직이는 달','투자와 부업 수익이 한 해 중 가장 크게 들어온다.'),
         '정관':('자리가 올라가는 달','명예와 인정이 따르고 맡은 일에 힘이 실린다.'),'편관':('실력이 이름을 얻는 달','시험, 선발처럼 겨루는 자리에서 이름이 오른다.'),
         '정인':('문서 운이 드는 달','계약, 부동산, 합격 같은 문서 소식이 온다.'),'편인':('배움이 길이 되는 달','공부와 자격이 새 길을 연다.'),
         '식신':('복이 넉넉한 달','먹고사는 일이 편해지고 몸도 마음도 여유가 생긴다.'),'상관':('재주로 판을 바꾸는 달','말과 솜씨가 인정받아 새 기회가 온다.'),
         '비견':('든든한 동료가 생기는 달','함께할 사람이 나타나 일이 수월해진다.'),'겁재':('경쟁에서 이기는 달','경쟁 속에서 내 몫을 확실히 챙긴다.')}
GRP = {'정재':'재','편재':'재','정관':'관','편관':'관','정인':'인','편인':'인','식신':'식','상관':'식','비견':'비','겁재':'비'}
AGE_S = {'재':['자녀와 집안에서 반가운 돈 소식이 오고 노후 자금이 든든해진다.','묵은 부동산과 미수금이 돈으로 바뀐다.','투자와 부업 수익이 눈에 띄게 늘어난다.','연봉과 성과급에 운이 붙는다.','용돈과 알바비가 두둑해진다.'],
 '관':['집안과 모임에서 어른 대접을 받는다.','맡은 자리에서 책임과 권한이 함께 커진다.','승진, 발탁 이야기가 오가는 달이다.','윗사람 눈에 들어 중요한 일을 맡는다.','선발, 합격처럼 이름이 오르는 소식이 온다.'],
 '인':['건강을 되찾고 마음이 편안해진다.','집 문서와 계약 일이 유리하게 마무리된다.','자격과 공부가 몸값을 올린다.','이사, 계약처럼 도장 찍을 일이 순하다.','공부가 손에 붙고 시험운이 따른다.'],
 '식':['손주, 자녀 일로 웃을 일이 생긴다.','오랜 경험이 새 일거리가 된다.','아이디어가 돈이 되는 달이다.','재능을 알아보는 사람이 나타난다.','재주와 끼가 인정받는다.'],
 '비':['오랜 벗과 다시 이어진다.','동업과 협력이 힘을 얻는다.','든든한 동료가 일을 거든다.','함께할 사람이 나타나 일이 수월해진다.','친구 덕에 기회가 온다.']}
AGE_U = ['{m}월에 집안 대소사를 정하라','{m}월에 계약서에 도장 찍어라','{m}월에 투자와 이직을 결정하라','{m}월에 연봉과 계약을 정하라','{m}월 시험과 지원서에 힘을 몰아라']
def build(z):
    zk = ZK[z]; nm = ZN[z] + '띠'
    months = []; goodc = []; badc = []
    for m, gz in MON:
        gd, bd = rels(z, gz[1])
        months.append((m, gz, gd, bd))
        if gd and not bd: goodc.append((gd[0][0], m, gz, gd[0]))
        if bd and not gd: badc.append((bd[0][0], m, gz, bd[0]))
    # 합과 충돌이 같이 있는 달: 부족할 때만 보충
    if len(goodc) < 4:
        for m, gz, gd, bd in months:
            if gd and bd and len(goodc) < 4: goodc.append((gd[0][0] + 5, m, gz, gd[0]))
    if len(badc) < 4:
        for m, gz, gd, bd in months:
            if bd and gd and len(badc) < 4 and m not in [x[1] for x in goodc]: badc.append((bd[0][0] + 5, m, gz, bd[0]))
    goodc = sorted(sorted(goodc)[:4], key=lambda x: x[1]); badc = sorted(sorted(badc)[:4], key=lambda x: x[1])
    gm = {x[1] for x in goodc}; bm = {x[1] for x in badc}
    grid = []
    for m, gz, gd, bd in months:
        if m in gm: kw, st = [x for x in goodc if x[1] == m][0][3][2], 'good'
        elif m in bm:
            b = [x for x in badc if x[1] == m][0][3]; kw, st = b[2] + ', ' + BADT[b[1]][3], 'bad'
            if len(kw) > 11: kw = b[2]
        else: kw, st = NEU[god(EL[z], EL[gz[1]])], ''
        grid.append({'m': f'{m}월', 'gz': gz + '月', 'kw': kw, 'st': st})
    rows_g = []; used = set()
    for _, m, gz, r in goodc:
        th = god(EL[z], EL[gz[1]]); h, s, u = THEME[th]
        if h in used: h, s, u = [a for a in ALT if a[0] not in used][0]
        used.add(h); mk = ZK[gz[1]]
        tag = r[2].replace(' ', '')
        b = f'{gz}월의 {gz[1]}{eun(mk)} {z}{wa(zk)} {r[1]}{ida(r[1])}. {s}'
        rows_g.append({'badge': f'{m}월', 'sub': gz + '月', 'tag': tag, 'h': h, 'b': b, 'u': u.format(m=m)})
    rows_b = []; usedb = set()
    for _, m, gz, r in badc:
        h, b, u, _s = BADT[r[1]]; mk = ZK[gz[1]]
        if h in usedb: h = h.replace('달', '시기')
        usedb.add(h)
        bb = b.format(gz=gz, mk=gz[1], p=eun(mk), zk=z, w=wa(zk))
        if gz == '丁未' and r[1] != '자형': bb = bb.replace(f'{gz}월의 {gz[1]}{eun(mk)}', f'{gz}월은 올해 간지와 같아 {gz[1]}{iga(mk)}')
        rows_b.append({'badge': f'{m}월', 'sub': gz + '月', 'tag': r[2].replace(' ', ''), 'h': h, 'b': bb, 'u': u})
    base = 1960 + (Z.index(z) if Z.index(z) < 8 else Z.index(z) - 12)
    years = [base + 12 * k for k in range(5)]
    rows_y = []; hc = {}
    for i, y in enumerate(years):
        st = G[(y - 4) % 10]; sk = GK[st]
        cands = [(m, gz) for m, gz in MON if gz[0] == HAP[st] and m not in bm]
        if cands:
            m, gz = cands[0]; g10 = gods10(st, gz[0]); h, s = GOODS[g10]
            hc[g10] = hc.get(g10, 0) + 1
            h = hd(g10, hc[g10])
            if hc[g10] > 1: s = AGE_S[GRP[g10]][i]
            hn = hapname(st, gz[0]); h = f'{hn}, {h}'
            b = f'{gz}월의 {gz[0]}{eun(GK[gz[0]])} {GSK[st]}생에게 {g10}이자 {hn}이다. {s}'
        else:
            m, gz = goodc[[2, 0, 3, 1, 2][i] % len(goodc)][1:3]; g10 = gods10(st, gz[0]); h, s = GOODS[g10]
            hc[g10] = hc.get(g10, 0) + 1
            h = hd(g10, hc[g10])
            if hc[g10] > 1: s = AGE_S[GRP[g10]][i]
            r = [x for x in goodc if x[1] == m][0][3][2]
            b = f'{gz}월은 {nm}와 {r}을 이루고, {gz[0]}{eun(GK[gz[0]])} {GSK[st]}생에게 {g10}{ida(g10)}. {s}'
        rows_y.append({'badge': st + z, 'sub': f'{y}년생', 'tag': f'{m}월 {gz}', 'h': h, 'b': b, 'u': AGE_U[i].format(m=m)})
    gl = ', '.join(f"{x[1]}월 {x[3][2].replace(' ', '')}" for x in goodc)
    worst = badc and sorted(badc)[0]
    d = {'pal': PAL[z], 'ad': 'D', 'pages': [
        {'kicker': '2027년 정미년(丁未年)', 't1': nm, 't2': '2027년 열두 달', 'months': grid},
        {'kicker': '2027년 정미년(丁未年)', 't1': nm, 't2': '2027년 행운의 달', 'lead': f'{nm}의 {z}{wa(zk)} <em>합(合)</em>을 이루는 달이 행운의 달이다. 이 달에 중요한 일을 몰아라.', 'hint': '활용', 'rows': rows_g},
        {'kicker': '2027년 정미년(丁未年)', 't1': nm, 't2': '2027년 조심할 달', 'lead': '<em>충(沖), 형(刑), 원진, 파(破)</em>가 걸리는 달은 벌이기보다 지키는 달이다.', 'hint': '주의', 'rows': rows_b},
        {'t1': nm, 't2': '생년별 최고의 달', 'lead': '태어난 해의 천간과 그 달의 기운이 맺는 관계로 <em>가장 좋은 한 달</em>을 골랐다.', 'hint': '활용', 'rows': rows_y}]}
    cap = (f"🍀{nm} 2027년 행운의 달🍀\n\n✨️복채는 좋아요로 부탁드립니다.✨️\n\n2027년 정미년(丁未年), {nm}의 {z}{wa(zk)} 합을 이루는 달이 행운의 달이다.\n"
           f"{gl}의 {NUMK[len(goodc)]} 달에 중요한 일을 몰아라.\n"
           + (f"{worst[1]}월은 {worst[3][2].replace(' ', '')}{iga(worst[3][2][-1])} 걸리는 달이니 큰 결정을 피하라.\n" if worst else '')
           + f"\n{EMO[z]} {nm} : {', '.join(map(str, years))}년생\n열두 달 흐름과 생년별 최고의 달은 카드에서 확인하세요.\n\n"
           "내 띠가 있다면 팔로우와 좋아요, 저장 해주세요.\n\n🙏 간절한 소원이 있다면 댓글에 남겨주세요.\n#사주 #운세 #신년운세 #대박 #명언\n")
    return d, cap
if __name__ == '__main__':
    EN = dict(zip(Z, ['rat','ox','tiger','rabbit','dragon','snake','horse','sheep','monkey','rooster','dog','pig']))
    for z in sys.argv[1]:
        d, cap = build(z); o = f'/home/claude/luck27/{EN[z]}'; os.makedirs(o, exist_ok=True)
        json.dump(d, open(f'{o}/data.json', 'w'), ensure_ascii=False, indent=1); open(f'{o}/caption.txt', 'w').write(cap)
        print(z, [x['st'] or '-' for x in d['pages'][0]['months']])
