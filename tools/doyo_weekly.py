"""도요명리 띠별 이번 주 운세 카드 생성기 (4:5, 1080x1350, 2장)

사용: python3 tools/doyo_weekly.py data.json OUTDIR
 - FONTDIR 환경변수 = @fontsource/nanum-myeongjo/files 폴더 (없으면 /home/claude/fonts/package/files)
 - OUTDIR 에 01.jpg(신자진·해묘미), 02.jpg(인오술·사유축) 생성. 넘치는 줄은 글자를 줄이고 "FIT" 를 출력,
   카드 전체가 넘치면 "OVERFLOW" 출력(문구를 줄여 다시).

data.json 형식:
{
 "date_line": "12월 둘째 주 · 12/6(일) ~ 12/12(토) · 대설 경자월",
 "groups": {            # 키 4개 고정: sinjajin, haemyomi, inosul, sayuchuk
   "sinjajin": {"tag": "물의 삼합 · ...", "rows": [ROW, ROW, ROW]},  # 순서: 신·자·진 / 해·묘·미 / 인·오·술 / 사·유·축
   ...
 }
}
ROW = {"rel": "신자 반합 · 경금 같은 기운", "hl": "~주다", "desc": "근거 한 문장",
       "good": "12/11(금) 천을귀인", "bad": "12/6(일) 인신충"}

디자인: 도요명리 기본틀 — 베이지(#e9e1d6) 바탕, 나눔명조, 위 굵은 검정 라인+얇은 라인, "도요명리" 헤더 + 영문 띠 이름 이탤릭,
가운데 연베이지 패널(빨간 날짜 줄, 큰 제목 뒷부분 빨강), 삼합 묶음 머리줄, 띠별 오행색 사각 지지 배지,
빨간 헤드라인, 남색 '좋은 날' 배지, 빨간 테두리 '조심' 배지, 패널 하단 "가족·친구 띠도 찾아서 보내 주세요", 아래 라인 + "도요명리".
"""
import json, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

FONTDIR = os.environ.get("FONTDIR", "/home/claude/fonts/package/files")
PKG = str(Path(FONTDIR).parent)
COL = {'수': '#2c3a55', '목': '#4c7354', '화': '#b8342b', '토': '#a9803f', '금': '#7d7a73'}
META = {
 "sinjajin": ("신자진(申子辰)", [("申", "원숭이띠", "금", "1956 · 1968 · 1980 · 1992 · 2004"),
                                ("子", "쥐띠", "수", "1960 · 1972 · 1984 · 1996 · 2008"),
                                ("辰", "용띠", "토", "1964 · 1976 · 1988 · 2000 · 2012")]),
 "haemyomi": ("해묘미(亥卯未)", [("亥", "돼지띠", "수", "1959 · 1971 · 1983 · 1995 · 2007"),
                                ("卯", "토끼띠", "목", "1963 · 1975 · 1987 · 1999 · 2011"),
                                ("未", "양띠", "토", "1967 · 1979 · 1991 · 2003 · 2015")]),
 "inosul": ("인오술(寅午戌)", [("寅", "호랑이띠", "목", "1962 · 1974 · 1986 · 1998 · 2010"),
                              ("午", "말띠", "화", "1966 · 1978 · 1990 · 2002 · 2014"),
                              ("戌", "개띠", "토", "1958 · 1970 · 1982 · 1994 · 2006")]),
 "sayuchuk": ("사유축(巳酉丑)", [("巳", "뱀띠", "화", "1965 · 1977 · 1989 · 2001 · 2013"),
                                ("酉", "닭띠", "금", "1957 · 1969 · 1981 · 1993 · 2005"),
                                ("丑", "소띠", "토", "1961 · 1973 · 1985 · 1997 · 2009")]),
}
CARDS = [("01.jpg", "Monkey · Rat · Dragon · Pig · Rabbit · Sheep", "신자진 · 해묘미", ["sinjajin", "haemyomi"]),
         ("02.jpg", "Tiger · Horse · Dog · Snake · Rooster · Ox", "인오술 · 사유축", ["inosul", "sayuchuk"])]

CSS = """
@import url('file://%(p)s/400.css'); @import url('file://%(p)s/700.css'); @import url('file://%(p)s/800.css');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{background:#e9e1d6;font-family:'Nanum Myeongjo','Noto Serif CJK KR',serif;color:#1f1b17;display:flex;flex-direction:column;padding:0 40px}
.top{padding-top:34px}
.rule{height:5px;background:#1f1b17}.thin{height:1.5px;background:#1f1b17;margin-top:5px}
.head{display:flex;justify-content:space-between;align-items:baseline;padding:12px 4px 0}
.brand{font-size:34px;font-weight:800;letter-spacing:6px}
.eng{font-style:italic;font-size:19px;color:#5d554c}
.panel{flex:1;margin:14px 0 12px;background:#f3ede4;padding:24px 32px 14px;display:flex;flex-direction:column}
.date{color:#b8342b;font-size:25px;font-weight:800;white-space:nowrap}
.title{font-size:50px;font-weight:800;margin-top:6px;line-height:1.15;white-space:nowrap}
.title span{color:#b8342b}
.ghead{display:flex;align-items:baseline;gap:14px;margin-top:10px;padding-bottom:6px;border-bottom:1.5px solid #1f1b17}
.gname{font-size:27px;font-weight:800;white-space:nowrap}
.gtag{font-size:19px;color:#7a7066;white-space:nowrap;overflow:hidden}
.row{display:flex;gap:22px;padding:7px 0;border-bottom:1px solid #d6cbbb;align-items:center}
.row.last{border-bottom:none}
.badge{width:104px;min-width:104px;height:116px;color:#f3ede4;display:flex;flex-direction:column;align-items:center;justify-content:center}
.badge b{font-size:52px;font-weight:700;line-height:1;font-family:'Noto Serif CJK KR',serif}
.badge i{font-style:normal;font-size:19px;margin-top:9px;font-weight:700}
.info{flex:1;min-width:0}
.yrs{font-size:18px;color:#6b6259;white-space:nowrap;overflow:hidden}
.yrs em{font-style:normal;color:#8c8177;margin-left:8px}
.hl{font-size:30px;font-weight:800;color:#b8342b;margin-top:3px;white-space:nowrap;overflow:hidden}
.desc{font-size:21px;margin-top:3px;white-space:nowrap;overflow:hidden}
.days{font-size:19px;margin-top:7px;white-space:nowrap;overflow:hidden;display:flex;align-items:center;gap:8px}
.g{background:#2c3a55;color:#f3ede4;font-weight:700;padding:2px 9px 3px;font-size:17px}
.b{border:1.5px solid #b8342b;color:#b8342b;font-weight:700;padding:1px 8px 2px;font-size:17px;margin-left:14px}
.foot{margin-top:auto;text-align:center;font-size:21px;color:#5d554c;padding-top:8px}
.bottom{padding-bottom:28px}
.bottom .brand{font-size:26px;text-align:center;padding:10px 0 0;letter-spacing:8px}
"""

FIT = """() => { let n=0;
document.querySelectorAll('.date,.title,.gtag,.yrs,.hl,.desc,.days').forEach(el=>{
  let s=parseFloat(getComputedStyle(el).fontSize), s0=s;
  while(el.scrollWidth>el.clientWidth+1 && s>12){s-=0.5;el.style.fontSize=s+'px';}
  if(s<s0*0.85) n++;
}); return n; }"""


def html(d, eng, title, keys):
    body = ""
    for k in keys:
        name, metas = META[k]
        g = d["groups"][k]
        body += f'<div class="ghead"><div class="gname">{name}</div><div class="gtag">{g["tag"]}</div></div>'
        for i, ((h, nm, el, yrs), r) in enumerate(zip(metas, g["rows"])):
            last = " last" if i == 2 else ""
            body += f'''<div class="row{last}"><div class="badge" style="background:{COL[el]}"><b>{h}</b><i>{nm}</i></div>
<div class="info"><div class="yrs">{yrs}<em>· {r["rel"]}</em></div><div class="hl">{r["hl"]}</div>
<div class="desc">{r["desc"]}</div>
<div class="days"><span class="g">좋은 날</span>{r["good"]}<span class="b">조심</span>{r["bad"]}</div></div></div>'''
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS % {"p": PKG}}</style></head><body>
<div class="top"><div class="rule"></div><div class="thin"></div>
<div class="head"><div class="brand">도요명리</div><div class="eng">{eng}</div></div></div>
<div class="panel"><div class="date">{d["date_line"]}</div>
<div class="title">{title} <span>이번 주 운세</span></div>{body}
<div class="foot">가족·친구 띠도 찾아서 보내 주세요</div></div>
<div class="bottom"><div class="thin"></div><div class="rule" style="margin-top:5px"></div><div class="brand">도요명리</div></div>
</body></html>'''


def main():
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for fn, eng, title, keys in CARDS:
            f = out / (fn + ".html"); f.write_text(html(d, eng, title, keys), encoding="utf-8")
            pg.goto(f"file://{f}"); pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            shrunk = pg.evaluate(FIT)
            if shrunk: print("FIT", fn, shrunk, "lines shrunk >15%")
            ov = pg.evaluate("document.querySelector('.bottom').getBoundingClientRect().bottom > 1350 || document.querySelector('.foot').getBoundingClientRect().bottom > document.querySelector('.panel').getBoundingClientRect().bottom + 1")
            if ov: print("OVERFLOW", fn)
            png = out / (fn + ".png"); pg.screenshot(path=str(png))
            from PIL import Image
            Image.open(png).convert("RGB").save(out / fn, quality=93)
            png.unlink(); f.unlink()
            print("OK", out / fn)
        b.close()


if __name__ == "__main__":
    main()
