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
| night (새벽 공감 글 릴스) | 01:00 | samples/night.json |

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

## 캐러셀 사진 받기 (2026-11-30부터, 사용자 지정)
- 매일 11:30 예약이 그날 18시 캐러셀의 주제·문구를 미리 정해 carousel/{T}/plan.json 에 저장하고(제목 title 3줄, category, items 7개 head/body, bg), 사진 8장(표지 1 + 항목 7) 제미나이 프롬프트를 사용자에게 보낸다. 12시 전에 보낸다.
- 사용자는 사진을 구글 드라이브 폴더 「연애온도 캐러셀 사진」(folder id 1QijYhQI_VEgkoOeT3bKeP6lBLk6DBNMN) 안에 올린다. 날짜 폴더 이름은 T(예: 2026-12-01). 파일 이름 순서 = 장 순서(1 표지, 2~8 항목).
- 프롬프트 규칙: '파스텔' 단어는 넣지 않는다. 반드시 "세밀한 픽셀아트로 그려 줘"(디테일한 도트, 배경까지 정교하게)를 넣는다. 컬러 픽셀아트, 2:1 가로, 20대 후반 한국인 커플(여자: 어깨 길이 갈색 머리 / 남자: 짧은 검은 머리)로 매일 같은 캐릭터, 인물은 화면 가운데, 글자·로고·워터마크 금지, 8장을 따로따로 1~8번 순서대로 연달아 생성, 중간에 멈추지 말 것. 장면은 plan.json 의 각 항목 내용에 맞게.
- 18시 예약: 드라이브 「연애온도 캐러셀 사진」/{T} 폴더의 이미지를 search_files(parentId=그 폴더) → 이름순 정렬 → download_file_content 로 받아 저장. 각 이미지는 아래쪽 165px(원본 720px 높이 기준, 높이의 23%)를 잘라 제미나이 반짝이 로고를 없앤다. 8장이 모두 있으면 plan.json 내용 + 사진으로 만든다. 사진이 없거나 8장보다 적으면 pool 의 안 쓴 사진 → 그것도 없으면 사진 없이 plan.json 내용으로 만들고, 보고에 "오늘 사진이 드라이브에 없어 사진 없이 올렸습니다"를 덧붙인다.

## 새벽 공감 글(format=night) 규칙
- 생성기: gen/night_gen.py (Y2K 팝이 아닌 밤하늘 남색 고정 디자인, 14초). 배경색 순환 대상이 아니다(posted.json 의 bg 는 "#121025" 로 기록하고, 다른 형식의 다음 색 계산에서는 night 항목을 건너뛴다).
- 날짜: 01:00 게시는 그날(T) 새벽 회차. reels/{T}_night.json·mp4.
- 내용: 공감·공유를 부르는 연애 감성 글. 제목 2줄(title 배열, 한 줄 13자 이내), hl = 제목 중 핵심 구절(분홍), sub = 공감 한 줄, rows 5~7개(각 30자 이내, 핵심어 <b>, 마지막 줄이 가장 찡하거나 반전), end = 맨 아래 밑줄 한 줄(여운).
- 주제 예: 새벽에 그 사람 생각나는 이유, 연락 기다릴 때 하는 짓, 헤어지고 알게 된 것, 짝사랑하면 생기는 습관, 좋아하는 티 다 나는 순간, 애인한테만 서운한 이유, 오래 만난 커플만 아는 것, 썸 끝나고 남는 것 등. 다른 계정 문구를 베끼지 않는다. 우울·자해 등 위험한 표현 금지, 따뜻한 여운으로.
- 캡션: 첫 줄 제목+이모지 / 둘째 줄 "생각나는 사람한테 공유해 💌" 처럼 공유 유도 / 빈 줄 / 해시태그 5개(#연애 #연애심리 #새벽감성 #공감 + 주제 태그 1).
