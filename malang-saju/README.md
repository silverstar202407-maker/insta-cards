# 말랑사주 (@malang_saju_) 오늘의 띠별운세 — 매일 자동 게시

- 계정: malang_saju_ (Windsor instagram account id 17841461622791054)
- 매일 19:31(KST) 예약 작업이 '내일' 날짜분을 만들어 20:00에 캐러셀 3장으로 게시한다.
- 1·2장: `python3 tools/malang_daily.py malang-saju/daily/{D}/data.json malang-saju/daily/{D}` → 01.jpg, 02.jpg
- 3장: 고정 영상 `malang-saju/fixed/page3.mp4` (움직이는 복주머니 햄찌, "고민이 있다면…" 문구). 바꾸지 않는다.
- 기준 예시(사용자 확정 양식·문체·분량): `malang-saju/daily/2026-12-17/` (data.json, caption.txt)
- 게시 기록: `malang-saju/posted.txt` ("YYYY-MM-DD 미디어ID")
- 디자인(사용자 확정 2026-12-17): 린넨 배경, 위아래 카카오색 줄, 말랑사주 자수 로고 + "오늘의 띠별운세" 자수 제목, 카카오 날짜 배지, 띠별 크림 카드 6개(자수 띠 햄찌 + 생년 4줄). 메인 팔레트: 크림 #FAF1E4 · 살구 햄찌 #E7A45C · 카카오 #76513C(본문·줄·배지) · 새싹 녹색 #8DAD91(구분선) · 매화 핑크 #DB8E91 · 홍시 다홍 #B5473A(생년, 포인트) · 띠 이름은 카카오.

## 오늘의 별자리운세 (다크 버전)
- 매일 22:31(KST) 예약 작업이 '내일' 날짜분을 만들어 23:00에 malang_saju_ 에 캐러셀 3장으로 게시한다.
- 1·2장: `python3 tools/malang_star.py malang-saju/star/{D}/data.json malang-saju/star/{D}` → 01.jpg, 02.jpg
- 3장: 고정 영상 `malang-saju/fixed/star_page3.mp4` (검은 린넨 배경, "고민이 있다면…" + 움직이는 햄찌). 바꾸지 않는다.
- 기준 예시: `malang-saju/star/2026-12-17/` (data.json, caption.txt). 게시 기록: `malang-saju/star_posted.txt`
- 디자인(사용자 확정 2026-12-17): 검은 린넨 배경, 위아래 살구색 줄, 흰 자수 "말랑사주" 로고 + "오늘의 별자리운세" 제목, 살구 날짜 배지(카카오 글씨), 반투명 어두운 카드 6개(별자리 햄찌 + 이름(살구) + 날짜 범위), 항목 글씨색: 총운 살구 · 연애 매화 핑크 · 금전 새싹 녹색 · 일 흰색, 본문 크림.

## 출근길 직장인 오늘의 운세뉴스 (태어난 달로 보는 직장운 & 대인관계)
- 매일 07:21(KST) 예약 작업이 '오늘' 날짜분 6장을 만들어 08:00에 malang_saju_ 에 이미지 캐러셀로 게시한다.
- `python3 tools/malang_work.py malang-saju/work/{D}/data.json malang-saju/work/{D}` → 01~06.jpg
- 기준 예시(사용자 확정 2026-12-17): `malang-saju/work/2026-12-17/` (data.json, caption.txt). 게시 기록: `malang-saju/work_posted.txt`
- 대상: 20~40대 직장인. 태어난 달 = 절기월(1월 축월 · 2월 인월 · 3월 묘월 · 4월 진월 · 5월 사월 · 6월 오월 · 7월 미월 · 8월 신월 · 9월 유월 · 10월 술월 · 11월 해월 · 12월 자월), 그날 일진 지지와의 합·충·형·파·원진·삼합 관계로 별점과 결을 정한다(본문에 명리 용어는 쓰지 않음). 달마다 띠 햄찌 아이콘 + "○월생 ○월" 표기. 본문은 도요시절 월운세 카드 수준의 밀도(달마다 4줄 안팎 풀이 + 형광펜 한 문장 + 총평).

## 사주 특징 (매일 12:00, malang_saju_)
- 이미지 1장(tools/malang_feat.py, assets/feat/bg.png) + 캡션(caption.txt) 게시 후, 계정으로 댓글 2개(comments.json) 순서대로 작성.
- 1장: <○○ 사주 특징> + 공감 10줄(겉과 속이 반대되는 문장, 20~40대 현실 소재) + "어떤 사주냐면".
- 캡션 고정: "설명은 댓글에 이어서 👇 / 자세한 풀이는 사주팔자를 모두 놓고 보아야 정확합니다. / 사주감명을 원하시는 분은 프로필 링크로 신청해주세요! 🙏" + 해시태그 5개.
- 댓글 말투: "첫 번째, 사주에 ○○이 강한 사람." / "○○은 ~을 상징한다." / "~하는 편." 같은 짧은 한다체·명사형. 두 번째 댓글 끝에 한 줄 위로 + 🐹.
- 주제 기록: malang-saju/feat_posted.txt ("날짜 미디어ID 제목") — 같은 주제·같은 사주 조합 반복 금지.

## 말랑햄찌 vs 딱딱햄찌 릴스 — 재물운·애정운·합격운 번갈아 (2026-12-17 확정 양식, 매일 09:00)
- 순서: 2026-12-17 재물운 → 12-18 애정운 → 12-19 합격운 → 반복 ((날짜−2026-12-17)일 % 3 = 0 money, 1 love, 2 pass). 폴더 malang-saju/reel/{날짜}/ (12-17은 reel_money/2026-12-17), 기록 malang-saju/reel_posted.txt
- 테마별 배경·포인트색(겹치지 않게): 재물=크림·금빛/회색, 애정=연분홍·매화핑크/남색, 합격=연민트·녹색/갈색. 햄찌 GIF: assets/reel/{money,love,pass}_{good,bad}.gif
- tools/malang_reel.py data.json → reel.mp4(9:16, 10초, 햄찌 GIF 움직임 + assets/reel/bgm_bright.wav 경쾌한 BGM) + cover.jpg
- 이미지엔 띠·생년만(말랑 3, 딱딱 3), 자세한 내용은 캡션. 캡션: 제목/날짜·일진 → 말랑햄찌 1~3위(띠 생년: 한 줄 + 실천 팁) → 딱딱햄찌 1~3위(겁주지 않는 실천 팁) → "내 띠가 있다면 팔로우와 좋아요, 저장 해주세요 🌱" → 해시태그 5개.
- 햄찌: assets/reel/money_good.gif(엽전 든 말랑햄찌), money_bad.gif(주머니 터진 딱딱햄찌).

## 말랑 월간운세 (2026-12-17 확정)
- 생성기: `python3 tools/malang_monthly.py malang-saju/monthly/{YYYY-MM_띠}/data.json malang-saju/monthly/{YYYY-MM_띠}` → `monthly.gif`(움직이는 4:5), `reel.mp4`(4:5, 14.4초, 무음 트랙), `cover.jpg`
- 기준 예시: `malang-saju/monthly/2027-01_rat/data.json`
- data.json: `year`, `month`(1~12), `animal`(rat ox tiger rabbit dragon snake horse sheep monkey rooster dog pig), `cats`=[총운·재물운·대인관계·애정운 각각 [이름, 별점 ★☆ 5칸, 본문 4줄 안팎]], `years`=[["NN년생", 두 줄 얼추 채우는 본문] ×4]
- 문체: 합니다체, 핵심 구절 `[[...]]` 하이라이트, "누가 봐도 저장할" 만큼 꽉 차게. 월은 절기월 기준(예: 1월 = 소한~입춘 전, 입춘 전까지는 전년도 세운)
- 소재: `assets/monthly/hams/{animal}.gif`(띠 모자 햄찌), `assets/monthly/txt/`(띠 이름·m1~m12·2027·unse 자수 글씨). 2027 외 연도는 자수 글씨가 없어 명조체로 대신 씀
- 인스타 게시: 단일 영상이라 `create_video_post`(video_url=reel.mp4, cover_url=cover.jpg, share_to_feed=true) → 릴스 + 피드 노출
