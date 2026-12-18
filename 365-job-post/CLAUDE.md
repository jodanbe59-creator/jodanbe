# 365 서울대한정형외과(개원예정) 채용공고 이미지

850×3500px 채용공고 이미지. 현재 최신본은 시안19이다. 시안9는 시안8(`reference/sian8.png`)을 이어받아 HTML로 다시 만든 것이고, 시안10은 시안9에 주소·개원 시기·문의전화를 넣은 것이고, 시안11은 메인비주얼 맨 위 병원명 글자를 크게 키운 흰색 로고로 바꾸고 워터마크를 없앤 것이고, 시안12는 병원 소개 섹션을 메인비주얼에 합쳐 흰 배경으로 바꾼 것이고, 시안13은 메인비주얼을 레퍼런스 카드(`reference/hero_ref_card.png`) 구성으로 바꾼 것이고, 시안14는 전형절차 칸에 프로스티드 글래스 아이콘을 넣은 것이다(전형절차 324→364px, 푸터 300→260px). 시안15(페이지 전체 프로스티드 글래스)는 'AI 느낌이 너무 난다'고 해서 취소했다. 시안16은 전형절차를 2D 선 아이콘 + 화살표(>) 구성으로 바꾼 것이다(레퍼런스 `reference/process_icons_2d_ref.png`, 전형절차 324px·푸터 300px로 복귀). 시안17은 메인비주얼을 남색 배경 대신 흰~하늘색 배경, 왼쪽 365 건물 사진, 오른쪽 로고·제목·짧은 문장 구성으로 바꾼 것이다(레퍼런스 `reference/hero_layout_ref.png`, 건물 각도 `reference/building_angle_ref2.png`). 시안18은 메인비주얼을 세로 루버 건물 사진(`reference/hero_facade_ref.jpg`, 사용자가 준 사진) + 전부 흰색 세로형 로고 + 큰 제목 '정형외과 / 신규 간호사 채용' + 모서리 꺾쇠로 바꾼 것이다. 배경은 `tools/make_hero_facade.py`가 사진의 영문 제목·꺾쇠를 지우고 아래를 주황으로 짙게 해 `assets/hero_facade_bg.png`로 만든다. 메인비주얼만 따로 `output/365서울대한정형외과_메인비주얼_시안18_1700x1680.png`(2배)로 뽑았다. 시안19는 메인비주얼을 흑백 수술실 사진(`reference/hero_surgeon_ref.png`, 사용자가 준 사진)을 주황빛 듀오톤으로 바꾼 배경 + 왼쪽 위 전부 흰색 가로형 로고 + 왼쪽 아래 제목 '정형외과 / 신규 간호사 채용'·꺾쇠로 바꾼 것이다. 배경은 `tools/make_hero_surgeon.py`가 만든다(사진을 오른쪽에 높이를 꽉 채워 놓고 왼쪽은 검은 배경을 이어 붙임, 아래쪽을 어둡게). 메인비주얼만 `output/365서울대한정형외과_메인비주얼_시안19_1700x1680.png`로 뽑았다.

## 작업 방법
- 문구와 디자인은 모두 `build.py`에 있다. 수정 후 `python build.py`를 실행하면 `output/`에 PNG·PDF·AI가 각각 2종(섹션명표시, 섹션명없음)씩 나온다. PNG는 화면용 RGB, PDF·AI는 인쇄용 CMYK이고 글자가 모두 외곽선(패스)이다.
- 최초 1회 준비: `pip install playwright`, `playwright install chromium` (Claude 클라우드 환경에는 Chromium이 이미 있으므로 `pip install playwright==1.63.0`만 한다), 고스트스크립트 설치(`apt-get install ghostscript`, CMYK 변환·외곽선용)
- `preview.html`은 자동 생성 파일이므로 직접 수정하지 않는다.
- 새 시안을 만들 때는 `build.py` 안의 파일명 `시안19`을 다음 번호로 올린다.
- 섹션 높이의 합은 반드시 3500이어야 한다. 수정 후 이미지를 열어 잘림과 겹침을 확인한다.

## 디자인 규칙
- 섹션명 라벨 표시 필수, 고딕체만 사용(명조 금지)
- 메인비주얼(840px, 시안17): 남색 배경을 쓰지 않는다. 배경은 `assets/hero_building.png` 한 장(`tools/make_hero_building.py`로 만듦)으로, 왼쪽에 365 건물(`building_a_sign.png`의 간판 쪽 모퉁이를 잘라 올려다본 각도로 비튼 것), 건물 옆은 `building_angle_ref2.png` 하늘색(위 184,206,229 → 아래 207,224,240)과 똑같이 맞추고 오른쪽 글자 칸으로 갈수록 흰색에 가깝게 한다. 오른쪽 칸(가운데 정렬): 남색 로고, 제목 2줄 '수술실 PA 간호조무사 / 정규직 모집'(42px 굵게), 짧은 문장, 남색 줄, 개원·주소·문의 3줄, 남색 연봉 칩. 오른쪽 위 '~ 채용 시 마감', 오른쪽 아래 '※ 이미지는 실제와 다를 수 있습니다.'
- PDF 변환에서 반투명이 섞인 그라데이션은 사라질 수 있으므로, 색 도형은 단색으로 그린다(섹션 제목 불릿도 단색 도형 2개)
- 섹션 제목 앞 빨강·파랑 네모 불릿 2개
- 페이지 전체에 유리(글래스모피즘) 효과·큰 그림자·색 번짐 배경을 넣지 않는다(AI 느낌이 나서 취소됨)
- 전형절차 아이콘은 2D 선 아이콘: 남색 선(굵기 3.2/100) + 오른쪽 아래로 비낀 연한 원(#dfe6f6), 단계 사이에 회색 '>'
- 색상: 남색 #1e3a73, 파랑 #4a8bd0, 빨강 #c62a32
- 순서: 메인비주얼 → 모집부문 → 근무조건 → 복리후생 → 전형절차 → 지원방법 → 푸터

## 확정된 내용
- 주소: 문산읍 문산리 10-61 / 개원: 3월 중 (받은 그대로 적음. 시·군과 연도는 받지 않았다)
- 문의: 02-6081-6944
- 수술실 PA(간호조무사) 정규직(수습 3개월), 연봉 3,800~4,300만원(협의)
- 경력 1년 이상, 대학(2,3년) / 우대: 인근거주자, 로컬 유경험자
- 주5일 09~18, 토요일 09~13
- 담당업무: 수술보조(세팅) 및 드레싱, 스프린트, 수술 일정 없는 시간대 외래 처치실 업무지원
- 복리후생: 4대보험, 퇴직연금, 연차(근로기준법 의거), 경조휴가, 의료비지원(본인, 가족), 명절선물

## 아직 없는 내용 (임의로 채우지 말 것, 이미지에는 회색 글씨 또는 00명으로 표시)
모집인원, 가까운 역, 접수기간, 접수방법

## 확인 필요
- 주5일과 토요일 근무의 관계(평일 휴무 또는 격주 여부)
- 간호조무사 공고에 'PA' 표기와 담당업무 범위를 써도 되는지 보건소나 노무사에 확인
- 전형절차(서류심사 → 면접 → 최종합격)는 시안8 기준

## 소재
- 시안16까지 쓰던 메인비주얼 배경(`assets/hero_bg_placeholder.png`, 받기로 한 `assets/hero_bg.jpg`)은 시안17에서 쓰지 않는다. 실제 건물 사진을 받으면 `tools/make_hero_building.py`의 원본을 바꿔 다시 만든다.
- 이미지 생성에 Higgsfield를 쓰지 않는다(사용자 요청). 이미지가 더 필요하면 기존 소재를 가공하거나 사용자에게 받는다.
- `assets/gen/`은 AI(Higgsfield, nano_banana_3)로 만든 프로스티드 글래스 3D 이미지다. `building_a_sign.png`만 시안17 메인비주얼에 가공해 쓴다.
  - `stethoscope_a.png`, `stethoscope_b.png`: 청진기, 2048×2048 (레퍼런스 `reference/frosted_glass_ref.png`, `reference/glass_card_ref.png`)
  - `building_a.png`, `building_b.png`: 유리블록 외관 건물, 16:9 2720×1530 (레퍼런스 `reference/building_ref_glassblock.png`). `building_a_sign.png`는 A의 빈 간판 자리에 벡터 심볼과 '365 서울대한정형외과'를 얹은 것이다.
  - 실제 병원 건물이 아니므로 공고에 쓰면 '이미지는 실제와 다를 수 있습니다' 같은 문구를 넣는 것이 좋다.
- `assets/icons/`는 전형절차 아이콘(01_서류심사, 02_면접, 03_최종합격)이다. `tools/make_icons.py`로 SVG를 그려 투명 배경 PNG(1200×1200)로 저장한다. 프로스티드 글래스 느낌을 낸 것이며 시안14에서만 썼다(지금은 안 씀).
- `assets/icons2d/`는 시안16부터 쓰는 2D 선 아이콘 SVG다(문서, 넥타이 맨 사람, 체크 메달). `build.py`가 그대로 넣으므로 PDF·AI에서도 벡터다. 사람인 등 다른 사이트의 아이콘을 베끼지 않고 흔한 기호(문서+돋보기, 말풍선, 메달+체크)로 만들었다.
- `assets/gen/building_c.png`는 모퉁이 각도·나무·차량을 넣어 다시 만든 건물이다(위층 창이 여전히 많아 보여 다시 만들 예정). 각도 레퍼런스는 `reference/building_angle_ref.png`.
- `assets/bg.png`, `logo1.png`, `logo2.png`는 시안8에서 추출한 것이다. 지금은 셋 다 이미지에 직접 쓰지 않는다(logo2.png는 벡터 로고를 만든 원본).
- `assets/logo_white.svg`는 흰색 벡터 로고이고, 메인비주얼 원과 푸터에서는 `build.py`가 색을 남색으로 바꿔 쓴다. 이 파일은 `tools/make_logo_svg.py`로 만들었다. 심볼은 `sym.txt`를 바로 세워 맞췄고, 365·한글 병원명은 `logo2.png`를 potrace로 딴 것이며, 영문 한 줄(365 SEOUL DAEHAN ORTHOPEDIC CLINIC)은 Noto Sans KR로 다시 쓴 것이라 원본 로고와 글꼴이 조금 다르다. 원본 로고(ai/svg)를 받으면 교체한다.
- `output/svg/`는 내보낸 SVG다. 로고는 병원 공식 로고 이미지(`reference/logo_official_ref.png`)를 `python tools/make_logo_official.py`로 딴 4종(세로형·가로형 × 컬러·흰색)이고, 아이콘 3개는 `assets/icons2d/`를 복사한 것이다. 글자는 모두 윤곽선(path)이며 영문 줄은 Roboto Bold(`assets/roboto-latin-*.woff2`, SIL OFL)다. 공식 색: 남색 #19325f, 빨강 #b4292d, 파랑 #326cb0, 영문 회색 #b0b0b0. `output/365_로고_아이콘_SVG.zip`은 이것을 묶은 것이다. `python tools/export_logo_hires.py`는 로고 4종을 SVG·PDF(벡터)·투명 PNG(가로 4000px)로 `output/logo_hires/`에 내보내고, `output/365_로고_고해상도.zip`은 그 묶음이다.
- `assets/sym.txt`는 로고 심볼의 SVG path다(비스듬히 돌린 상태). 시안9까지는 워터마크로 썼고, 지금은 `logo_white.svg`를 만들 때 쓴다.
- `.ai` 파일은 PDF 호환 형식이다(내용은 같은 PDF). 고스트스크립트로 글자를 외곽선으로 바꾸고 CMYK로 변환했으므로 글자 수정은 `build.py`에서 한다. 비트맵은 메인비주얼 배경 사진뿐이며, 압축·축소 없이 들어간다.
- `assets/NotoSansKR-*-TT.woff2`는 같은 글꼴을 TrueType 윤곽선으로 바꾼 것으로 PDF·AI용이다. 원본(CFF)을 그대로 쓰면 PDF에 Type 3 글꼴로 들어가 외곽선 변환이 깔끔하지 않다.
- 글꼴은 Noto Sans KR(SIL Open Font License)이며 한글과 기본 기호만 담았다.
