# 연애온도(@yeonae.ondo) 매일 릴스 공통 절차

계정: Windsor instagram account id 17841460019904311. 이 계정 외에는 아무것도 올리지 않는다. 모든 출력은 한국어.

| format | 게시 시각(KST) | 샘플 |
|---|---|---|
| ab (A/B 연애 테스트) | 09:00 | samples/ab.json |
| chosung (초성 연애운) | 15:00 | samples/chosung.json |
| vs (밸런스 게임) | 20:00 | samples/vs.json |
| mbti (MBTI별 리스트) | 23:00 | samples/mbti.json |
| action (좋아요·댓글 반응형) | 21:00 | samples/action.json |
| carousel (심리 정보형 캐러셀, 사진 포함) | 18:00 | samples/carousel.json |

## 1. 준비
- T=$(TZ=Asia/Seoul date +%F)
- posted.json: 배열 {date, format, topic, bg, media_id}. date==T 이고 format==오늘 형식인 항목이 있으면 조용히 끝낸다(중복 금지).

## 2. 콘텐츠 쓰기 (매번 새로)
- 연애·썸·애착유형(안정/불안/회피)·이별·서운함·질투·카톡·데이트 등 연애온도 결. posted.json 에서 같은 format 의 지난 topic 과 겹치지 않게.
- 다른 계정 문구를 베끼지 않고 직접 쓴다. 가볍게 웃기고 공감 가는 톤. 특정 유형·성별 비하, 성적인 내용 금지.
- 해당 format 샘플 json 의 구조를 그대로 따른다:
  - mbti: title1 "MBTI별", title2 주제(11자 이내), pill, rows 15개(ESFP,ENFP,ESTP,ENTP,ESFJ,ENFJ,ESTJ,ENTJ,ISFP,INFP,ISTP,INTP,ISFJ,INFJ,ISTJ 순, 12~20자, 핵심어 <b>), last ["INTJ", 반전 한 줄 + 이모지 1개].
  - chosung: title1 "내 이름 첫 초성으로 보는"(또는 "내 이름 마지막 글자 초성으로 보는" 등 변형), title2 주제(예: 오늘의 연애운, 이번 주 연애운, 12월 연애운, 나에게 다가올 인연, 내 연애 스타일, 올겨울 생길 일), pill "쌍자음은 기본 자음으로! (ㄲ→ㄱ)", rows 13개(ㄱ~ㅍ 순: ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍ, 14~22자), last ["ㅎ", 한 줄 + 이모지].
  - vs: title1 상황(예: "썸이라면", "애인이라면", "첫 데이트라면"), title2 "하나만 고른다면?", pill "3초 안에 골라! ⏱", rows 6쌍 + last 1쌍(각 칸 2줄, <br> 로 줄바꿈, 한 줄 8자 이내), bottom 한 줄.
  - action: title1/title2 "○○ 전에 썸남(좋사)이 / 몰래 이랬으면 좋겠어? + 이모지" 상황 두 줄(각 13자 이내), pill "부담 없이 하나만 눌러 봐 👆", rows 5개 [무시, 좋아요, 댓글, 공유, 리포스트] 순(각 2줄 <br>, 핵심어 <b>; 무시 줄은 아쉬운 행동, 나머지는 점점 설레는 행동), last ["팔로우", 가장 설레는 한 줄 + 이모지], bottom 한 줄. 캡션 둘째 줄은 "좋아요·댓글·공유 중 하나만 눌러 봐 👆" 처럼 반응을 유도.
  - ab: title1/title2 상황 두 줄(각 13자 이내, title2 끝에 이모지 1개 가능), pill "너라면? 3초 안에 골라!", a/b 각각 choice(2줄, <br>), type(‘○○형’ 이름), tip(15자 이내), bottom "너는 어느 쪽이야? 댓글로 알려줘 💬" 등.
- bg: 아래 순서에서 posted.json 의 **마지막 항목(형식 무관)** bg 다음 색. 매 게시물마다 색이 바뀐다.
  #B9A7FF → #8EC5FF → #FFC7A8 → #9FE8C8 → #FFE58A → #FFB3C7 → #C9B8FF → #A8D8FF → 처음으로
  (색 이름: 라벤더, 하늘, 피치, 민트, 레몬, 로즈, 연보라, 파스텔블루)

## 3. 만들기
- reels/{T}_{format}.json 에 위 내용 + "type": format + "out": "../reels/{T}_{format}.mp4" 저장.
- cd gen && python3 reel_gen.py ../reels/{T}_{format}.json (필요 시 pip install --break-system-packages playwright; 크롬 /usr/bin/google-chrome, 없으면 python3 -m playwright install chromium).
- reels/{T}_{format}_check.jpg 를 Read 로 열어 글자가 넘치거나 겹치지 않는지 확인. 문제가 있으면 문구를 줄여 다시(최대 2번).

## 4. 올리기
- git add yeonae-ondo && git -c user.name=EB -c user.email=noreply@example.com commit -m "yeonae-ondo {format} {T}" && git -c push.negotiate=true push origin HEAD:main (거절 시 git fetch --depth=20 origin main && git rebase origin/main 후 한 번만 다시).
- curl -sI https://raw.githubusercontent.com/silverstar202407-maker/insta-cards/main/yeonae-ondo/reels/{T}_{format}.mp4 가 200 인지 확인(30초 간격 최대 5번).
- 게시 시각 1분 전 이후까지 기다린다(이미 지났으면 바로).
- Windsor_ai list_actions(connector "instagram")로 create_video_post 스키마 확인 → execute_action: connector=instagram, account=17841460019904311, action=create_video_post, params={"video_url": raw 주소, "caption": 캡션, "thumb_offset": 9000, "share_to_feed": true}. 실패하면 https://cdn.jsdelivr.net/gh/silverstar202407-maker/insta-cards@main/yeonae-ondo/reels/{T}_{format}.mp4 로 한 번만 재시도. 같은 릴스를 두 번 올리지 않는다.
- 캡션: 첫 줄 제목(+이모지) / 둘째 줄 댓글 참여 유도 한 줄 / 빈 줄 / 해시태그 정확히 5개 (예: #연애심리 #연애 #애착유형 + 형식 태그 #MBTI·#밸런스게임·#연애테스트·#연애운 + 주제 태그 1개).

## 5. 기록·보고
- 성공 시 posted.json 에 {"date":T,"format":format,"topic":제목,"bg":bg,"media_id":id} 추가 후 commit/push(4번과 같은 방식).
- 성공: SendUserMessage "오늘 {시각} 연애온도에 「{제목}」 릴스를 올렸습니다 (배경 {색 이름})." 한 줄.
- 실패: 원인 한 줄 + "직접 업로드해 주세요" + SendUserFile(status proactive, display attach)로 mp4, 캡션은 복사할 수 있게.

## 캐러셀(format=carousel) 추가 규칙
- 생성기: gen/carousel_gen.py content.json → out_dir/01.jpg(표지)…(N+2).jpg(마지막 저장·팔로우 장). 게시는 create_carousel_post(image_urls 순서대로, 최대 10장 → 항목은 7개까지).
- 미리 만들어 둔 carousel/{T}/ 폴더(01.jpg…, caption.txt)가 있으면 새로 만들지 않고 그대로 게시한다.
- 내용: "○○ 7가지" 연애·애착 심리 정보형(신호, 이유, 차이, 방법 등). category 는 "연애심리"·"남녀심리"·"애착유형" 중 하나. title 3줄 배열(한 줄 9~10자), items 7개 {head(14자 이내), body(3줄, <br>, 핵심 문장 <b>)}. 단정적 진단·의학적 표현은 피하고 공감형으로.
- 사진: pool/pool.json 에서 used 가 비어 있는 사진을 장면(scene)이 각 항목과 가장 맞게 골라 cover_img·items[].img 로 넣는다(경로는 file://절대경로). 쓴 사진의 used 에 T 를 추가해 저장. 안 쓴 사진이 8장보다 적으면 사진 없이(cover_img·img 키 없이) 만들고, 보고에 "사진 창고가 비었습니다 — 새 이미지를 올려 주세요"를 덧붙인다.
- out_dir: ../carousel/{T}. caption.txt 도 같은 폴더에 저장. 이미지 주소: https://raw.githubusercontent.com/silverstar202407-maker/insta-cards/main/yeonae-ondo/carousel/{T}/NN.jpg (대체: jsDelivr).
- posted.json 에 같은 날 carousel 항목이 있고 media_id 가 "scheduled-" 로 시작하면 아직 안 올린 것 — 게시 후 실제 id 로 바꾼다. 실제 id 면 중복이므로 끝낸다.
