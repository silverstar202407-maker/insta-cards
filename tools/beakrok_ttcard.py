"""백록사주 띠별 한 장 카드 (4:5, 1080x1350) — 사용자 승인 양식(2026-12-09).

사용: python3 tools/beakrok_ttcard.py DATA.json OUTDIR  ->  OUTDIR/01.jpg ~ 12.jpg (쥐→돼지)

DATA.json:
{
 "label": "2027년",            # 큰 제목 = "{tti} {label}" (예: "쥐띠 2027년", "쥐띠 동지부터", "쥐띠 1월")
 "theme": "gold",              # gold | jade | rose | sky | plum (포인트 색)
 "cta": "지금 당장 이 메시지를 나에게 보내세요",   # 고정(사용자 지정)
 "cards": [ 12개, 쥐→돼지 순
   {"tti": "쥐띠",
    "rel": "자미원진(子未怨嗔)을 지나",             # 금색 근거 한 줄(실제 합충·십성), 22자 안팎
    "hook": ["엇갈린 마음을 풀고", "진짜 인연만 남는다"],   # 큰 문구 2줄, 각 11자 안팎
    "body": [[문단1 3줄], [문단2 3줄]]}          # 한 줄 28자 안팎. 문단1=작용과 생기는 일, 문단2=조언 한 줄 + 좋은 시기(양력 ○월 무렵)
 ]}
본문에서 **핵심 구절** 은 하이라이트(굵은 연금색 + 반투명 금색 형광펜). 카드마다 문단1에 1곳, 문단2의 시기에 1곳.
글이 칸을 넘치면 OVERFLOW 출력 후 종료 코드 1. 디자인은 바꾸지 말 것.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beakrok_carousel as b
from PIL import Image

BODY = (214, 204, 184)


def render(card, label, cta, out):
    c = b.C()
    y = 240
    c.t(540, y, f"{card['tti']} {label}", 'B', 92, b.CREAM, 'ma', maxw=960); y += 120
    c.t(540, y, card['rel'], 'B', 42, b.T['GOLD'], 'ma', maxw=940); y += 78
    for h in card['hook']:
        c.t(540, y, h, 'B', 66, b.CREAM, 'ma', maxw=960); y += 84
    y += 34
    for pi, para in enumerate(card['body']):
        for ln in para:
            sz = 31
            plain = ln.replace('**', '')
            while c.tw(plain, 'R', sz) > 930 and sz > 26:
                sz -= 0.5
            if c.tw(plain, 'R', sz) > 930:
                b.BAD.append(plain)
            parts = [(p, i % 2 == 1) for i, p in enumerate(ln.split('**')) if p]
            fr, fb = b.font('R', sz), b.font('B', sz)
            tw = sum((fb if k else fr).getlength(p) for p, k in parts) / b.S
            x = 540 - tw / 2
            for p, k in parts:
                f = fb if k else fr
                w = f.getlength(p) / b.S
                if k:
                    c.rr((x - 4, y + sz * 0.62, x + w + 4, y + sz * 1.18), 3, fill=b.T['HI'])
                c.d.text((x * b.S, y * b.S), p, font=f, fill=(246, 228, 180) if k else BODY, anchor='la')
                x += w
            y += 47
        if pi == 0:
            y += 22
    y += 46
    c.t(540, y, cta, 'B', 36, b.T['GOLD'], 'ma', maxw=920)
    if y > 1120:
        b.BAD.append('TOO_TALL ' + card['tti'])
    img = Image.open(os.path.join(b.ASSETS, 'frame.png')).convert('RGBA')
    img.alpha_composite(c.im.resize((b.W, b.H), Image.LANCZOS))
    img.convert('RGB').save(out, quality=93)


if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); o = sys.argv[2]; os.makedirs(o, exist_ok=True)
    b.T.update(b.THEMES[d.get('theme', 'gold')])
    assert len(d['cards']) == 12
    for i, card in enumerate(d['cards'], 1):
        render(card, d['label'], d.get('cta', '지금 당장 이 메시지를 나에게 보내세요'), os.path.join(o, f'{i:02d}.jpg'))
    if b.BAD:
        print('OVERFLOW:', *b.BAD, sep='\n  '); sys.exit(1)
    print('ok')
