# insta-cards
## 말랑 연예인 사주풀이 (캐러셀)

```
python3 tools/malang_celeb.py malang-saju/celeb/<이름>/data.json OUTDIR
```

- 결과: `01.jpg` 표지 · `02.jpg` 명식표 · `03~` 본문 · 마지막 장은 `malang-saju/fixed/last_promo.jpg`(신년운세 홍보) 자동 첨부.
- 명식표(네 기둥·십성·12운성·오행 분포·일간 햄찌)는 `birth`(양력 YYYY-MM-DD)로 자동 계산 (`pip install lunar_python`). 태어난 시를 모르면 `hour`를 빼면 시주가 "?"로 나온다.
- `title`에 `\n`을 넣으면 표지 제목이 두 줄(둘째 줄 빨강)이 되고 사진 높이가 줄어든다.
- `sections` 항목은 두 종류: 표 페이지 `{kicker,title,items:[[소제목, 풀이]×3]}` / 사진 페이지 `{kicker,title,photos:[위,아래],text}`.
- 풀이 글의 `[[...]]`는 굵게+형광. 사진(`photo`, `photos`)은 data.json과 같은 폴더에 두며 저장소에는 올리지 않는다.
- 예시: `malang-saju/celeb/wonyoung/data.json`
