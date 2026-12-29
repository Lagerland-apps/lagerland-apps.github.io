---
layout: app
slug: appmeta
ref: /apps/appmeta/
permalink: /ko/apps/appmeta/
translated_from: 2026-12-27
tagline: "Mac에서 App Store 메타데이터를 편집하고, 비교하고, 푸시해요."
og_tagline: "스토어 메타데이터, Mac에서."
quick_answer: "AppMeta는 앱스토어 커넥트 메타데이터를 직접 관리하는 인디 개발자를 위한 Mac 앱이에요. 모든 로케일을 한 창에서 편집하고, 푸시하기 전에 게시된 값과 달라진 부분을 필드별로 비교해요. 키워드 난이도와 수요는 실제 App Store 데이터로 측정하고, 근거도 함께 보여 줘요. 앱 내 구입, 구독, TestFlight, Game Center, 리뷰, 심사 제출도 같은 앱에서 처리해요. API 키는 Mac 키체인에 보관하고 Apple과 직접 통신해요. 무료로 내려받으면 샘플 데이터를 쓰는 데모 모드가 실행돼요. 내 계정을 연결하려면 Pro가 필요하고, 가격은 연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}이에요. macOS 14 이상에서 실행돼요."

price_override: "연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}"

plans_footnote: "가격은 한국 App Store 기준이에요. 다른 나라에서는 구입할 때 그 나라 통화로 표시돼요. 무료로 내려받으면 샘플 데이터를 쓰는 데모 모드가 실행되고, 내 App Store Connect 계정을 연결하려면 Pro가 필요해요. 연간은 처음 구독하면 {TRIAL}으로 시작해요. 환불은 Apple이 App Store의 일반 환불 절차에 따라 처리해요. 평생 이용권은 한 번만 결제하고, 자동으로 갱신되지 않아요."

plans:
  - name: "연간"
    price: "{P_YEARLY}/년"
    summary: "AppMeta Pro의 모든 기능. {TRIAL} 뒤 1년에 한 번 결제, 언제든 취소 가능."
    features:
      - "편집기 하나에서 모든 로케일을, 또는 필드 하나를 모든 로케일에서 편집"
      - "메타데이터를 푸시하기 전마다 App Store Connect와 필드별 비교"
      - "키워드 상태 점검: 낭비된 문자, 중복, 겹침"
      - "근거를 함께 보여 주는 실시간 키워드 난이도와 수요(켜기 전에는 꺼짐)"
      - "Mac의 Apple Intelligence, 내 API 키, 로컬 모델을 쓰는 AI 번역"
      - "앱 내 구입, 구독, Game Center, TestFlight, 심사 제출"
      - "리뷰, 판매 및 분석, 진단"
  - name: "평생 이용권"
    price: "{P_LIFETIME}"
    summary: "한 번 결제로 AppMeta Pro의 모든 기능."
    features:
      - "연간 요금제의 모든 기능"
      - "1회 결제, 갱신 없음"
      - "설정에서 구입 복원"
    highlight_label: "1회 결제"

alternatives_labels:
  - "Itsyconnect"
  - "App Store Connect 웹"
  - "Fastlane deliver"
  - "AppMetaHub"
  - "ASO.dev"
  - "Helm for App Store Connect"

seo:
  title: "앱스토어 커넥트 Mac 앱, ASO | AppMeta"
  description: "앱스토어 커넥트를 Mac에서 관리하세요. 모든 로케일의 메타데이터를 편집하고, 푸시 전에 바뀐 내용을 비교하고, 키워드 난이도를 근거와 함께 확인해요."
  keywords:
    - "앱스토어 커넥트"
    - "app store connect"
    - "app store connect api"
    - "app store connect mac"
    - "앱스토어 최적화"
    - "앱스토어 키워드"
    - "앱스토어 현지화"
    - "aso 툴"

hero:
  pre_headline: "App Store Connect를 직접 관리하는 인디 앱 개발자를 위한 앱"
  headline: "App Store Connect의 모든 로케일을 Mac에서 편집하고, 푸시 전에 달라진 점을 확인하세요."
  secondary: "AppMeta는 App Store Connect용 네이티브 Mac 앱이에요. API 키는 Mac 키체인에 두고, App Store Connect와 직접 통신해요. 중간에 AppMeta 서버는 없어요."
  subheadline: "모든 로케일의 이름, 부제, 키워드, 설명을 한 창에서 편집하고, 필드 하나만 골라 전체 로케일에서 고칠 수도 있어요. 푸시 전에는 바뀐 값이 App Store Connect의 현재 값과 나란히 표시되고, 고친 필드만 전송돼요. 키워드 난이도와 수요는 실제 App Store 데이터에서 나오고, 근거도 함께 보여 줘요. 데모 모드에서 모든 화면을 무료로 써 본 다음, Pro로 내 계정을 연결하세요. Pro는 연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}이에요."
  cta_label: "무료 다운로드"
  alt: "macOS의 AppMeta. 모든 로케일의 ‘이번 버전의 새로운 기능’ 필드가 한 화면에 나오고, 앱 버전은 탭으로 나뉜 모습"

who_for:
  - "여러 로케일의 App Store Connect 메타데이터를 직접 관리하는데, 웹에서는 로케일을 하나씩 편집해야 하는 경우"
  - "푸시한 내용이 스토어에 반영되기 전에, 정확히 무엇이 바뀌는지 보고 싶은 경우"
  - "키워드 작업을 하면서 난이도 점수와 그 근거를 함께 보고 싶은 경우"
  - "앱 내 구입, 구독, TestFlight, Game Center, 리뷰 답글까지 Mac 앱 하나에서 처리하고 싶은 경우"
  - "API 키는 Mac 키체인에 두고, App Store Connect 요청은 Apple로 바로 보내고 싶은 경우"
  - "App Store Connect 도구에 매달 구독료를 내기보다 {P_LIFETIME}을 한 번 결제하고 싶은 경우"

who_not_for:
  - "App Store Connect 계정이 없는 경우. 계정이 없으면 AppMeta는 샘플 데이터로 데모 모드만 실행"
  - "출시 과정이 Fastlane이나 CI로 완전히 자동화되어 메타데이터를 손으로 고칠 일이 없는 경우"
  - "키워드 순위 변화 추적과 경쟁 앱 키워드 조사가 필요한 경우. 이 기능은 Appfigures, AppTweak, Sensor Tower가 제공"
  - "팀원별 라이선스가 필요하거나 브라우저, iPhone, Windows에서 쓸 도구가 필요한 경우. AppMetaHub(웹)나 ASO.dev(사용자당 요금, 더 많은 플랫폼)가 더 적합"

related_journal:
  anchor: "App Store 키워드 필드의 작동 방식: 100자, 쉼표, Apple이 이미 색인하는 단어"

founder:
  role: "독립 앱 스튜디오 · 핀란드"
  location: "핀란드"
  overline: "이 앱을 만든 이유"
  heading: "앱 {APP_COUNT}개의 스토어 정보를 관리하려고 직접 만든 도구"
  story: "App Store Connect 웹은 앱 하나를 한 언어로 운영할 때는 쓸 만해요. 앱이 여러 개이고 로케일이 수십 개가 되면 하나씩 편집해야 하고, 저장할 때 무엇을 덮어쓰게 되는지도 잘 보이지 않아요. Fastlane deliver는 CI에서는 좋지만 손으로 고치기에는 불편해요. 그래서 모든 로케일을 한 창에 모은 Mac 앱을 만들었어요. 푸시 전에는 바뀐 값 옆에 현재 값을 보여 주고, 키워드는 실제 App Store 데이터로 측정해 근거까지 보여 줘요. Mac에서 실행되고 Apple과 직접 통신하니, 내 키나 스토어 정보를 보관하는 AppMeta 서버는 없어요."
  signals:
    - "팀 키를 쓰는 App Store Connect API 기반, .p8과 Issuer ID, Key ID는 Mac 키체인에 보관"
    - "AppMeta 서버 없음, 분석 및 광고 SDK 없음"
    - "AppMeta 앱 화면은 17개 현지화 지원"
    - "macOS 14 Sonoma 이상 필요"
  external_link:
    label: "Lagerland Apps의 모든 앱 보기 →"
    href: "/ko/apps/"
  response_time: "지원 이메일은 한 메일함으로 모이고, 보통 하루 안에 직접 답장해요."

value_points:
  - title: "푸시 전에 확인하는 변경 내용"
    description: "바뀐 필드는 모두 App Store Connect의 현재 값과 나란히, ‘App Store Connect’와 ‘내 변경 사항’으로 표시돼요. 필드 하나, 로케일 하나, 또는 전부를 확인 한 번으로 푸시해요. 마지막으로 가져온 뒤 App Store Connect에서 바뀐 필드는 따로 알려 줘요. ‘모든 로컬 변경 사항 삭제’ 명령 하나면 모든 로케일이 게시된 상태로 돌아가요."
  - title: "계산 과정까지 보여 주는 키워드 조사"
    description: "난이도는 내 앱과 순위를 다투게 될 앱 10개로 계산한 0~100점이에요. ‘계산 과정 보기’를 누르면 그 앱과 숫자가 전부 나와요. 수요는 Apple의 추천 검색어에서 가져와요. Apple이 아무 결과도 주지 않으면 AppMeta 앱은 0을 띄우지 않고 결과가 없다고 알려 줘요. 실시간 조사는 직접 켜기 전까지 꺼져 있어요."
  - title: "Mac에서 실행, Apple과 직접 통신"
    description: "AppMeta 서버는 없어요. .p8 키, Issuer ID, Key ID는 해당 Mac의 키체인에만 저장되고, 요청은 App Store Connect로 바로 가요. AI 제공업체가 내 텍스트를 보는 것은 내 API 키를 추가해 사용할 때뿐이에요."
  - title: "출시의 모든 과정을 앱 하나에서"
    description: "스토어 정보, 앱 내 구입과 구독, TestFlight, Game Center, 제출 점검, 리뷰, 매출이 3단 창 하나에 모여 있어요. 새로 고침, 미리보기, 푸시는 키보드 단축키로 실행해요."

how_it_works:
  intro: "AppMeta는 App Store Connect API를 쓰는 네이티브 Mac 클라이언트예요. 내 키로 Mac에서 요청에 서명하고, 편집 내용을 로컬 사본에 보관한 뒤, 푸시하기 전에 게시된 메타데이터와 비교해요. 출시는 다음 순서로 진행돼요."
  steps:
    - title: "App Store Connect API 키로 연결"
      detail: "App Store Connect의 ‘사용자 및 액세스’(Users and Access)에서 팀 API 키를 만들고, Issuer ID, Key ID, .p8 파일을 AppMeta에 입력하세요. 저장하기 전에 ‘연결 검증’으로 키를 시험해요. 세 가지 모두 해당 Mac 전용 항목으로 Mac 키체인에 저장되고 iCloud로 동기화되지 않아요. AppMeta 앱은 Mac에서 이 키로 유효 시간이 짧은 토큰에 서명하고, .p8 자체는 Mac 밖으로 나가지 않아요. 계정을 여러 개 추가해 사이드바에서 전환할 수도 있어요."
    - title: "메타데이터 가져오기"
      detail: "‘새로 고침’(⌘R)을 누르면 선택한 버전의 현재 메타데이터를 모든 로케일에서 가져와요. 편집 내용은 Mac에 저장돼 앱을 다시 켜도 남아 있고, 푸시해야만 App Store Connect에 반영돼요. iOS와 macOS 버전이 모두 있는 앱은 플랫폼마다 행이 따로 생기고, 편집 내용도 각각 관리돼요."
    - title: "로케일별로, 또는 필드 하나를 모든 로케일에서 편집"
      detail: "‘현지화’ 탭에서는 로케일마다 이름, 부제, 설명, 키워드, 프로모션 텍스트, 이번 버전의 새로운 기능, 마케팅·지원·개인정보 처리방침 URL을 편집해요. ‘필드’ 탭은 반대로, 필드 하나를 골라 모든 언어의 값을 한꺼번에 편집해요. 글자 수는 App Store Connect와 같은 방식으로 계산해요. 단순히 세면 66/100인 힌디어 키워드 필드가 Apple 기준대로 99/100으로 표시돼요."
    - title: "키워드 정리"
      detail: "‘키워드’ 탭은 로케일마다 키워드 필드를 100자 제한과 비교해 보여 주고, ‘상태 요약’에 ‘문제’, ‘낭비된 문자’, ‘고유 토큰’, ‘효율성’을 표시해요. 이름, 부제, 키워드 사이와 로케일 사이에서 반복되는 단어도 알려 줘요. 이런 단어는 ‘중복 제거’와 ‘중복 해결’로 정리해요. ‘스토어프런트 커버리지’는 내 현지화가 57개 스토어프런트 중 어디에 닿는지 보여 주고, ‘App Store 검색 노출’은 메타데이터가 검색어 몇 개와 일치할 수 있는지 추정해요."
    - title: "난이도와 수요 측정(선택 사항)"
      detail: "설정에서 ‘실제 키워드 난이도 가져오기’를 켜면 AppMeta 앱이 검색 문구를 하나씩 App Store에서 측정해요. 난이도는 그 문구의 상위 10개 앱으로 계산한 0~100점이고, 근거가 함께 나와요. 수요는 Apple의 추천 검색어에 그 문구가 나오는지, 나온다면 몇 번째인지를 보여 줘요. ‘기회’는 둘을 합친 값이고, 목록은 이 값으로 정렬돼요. ‘조합 측정’은 이름, 부제, 키워드로 만들 수 있는 모든 문구를 측정해요. 먼저 계획을 보여 주고, 원할 때 멈출 수 있어요. Apple의 인기도 점수도 보려면 Apple Ads 계정을 연결하세요."
    - title: "번역과 키워드 아이디어(선택 사항)"
      detail: "‘AI 번역’은 원본 로케일 하나로 최대 20개 로케일의 초안을 한 번에 만들어요. 브랜드 이름을 유지하고 필드별 글자 수 제한도 지켜요. ‘키워드’ 탭에서는 AI가 키워드를 제안하고, 중복되는 키워드를 바꿔 줘요. 제공업체는 설정에서 골라요. Mac의 Apple Intelligence(지원되는 Mac의 macOS 26, 키 불필요), 내 API 키를 쓰는 Anthropic, OpenAI, Google, 또는 Ollama나 LM Studio 같은 OpenAI 호환 로컬 서버를 쓸 수 있어요."
    - title: "미리보기 후 푸시"
      detail: "‘미리보기’(⌘⇧D)는 바뀐 필드를 모두 나열하고, 한쪽에 ‘App Store Connect’, 다른 쪽에 ‘내 변경 사항’을 보여 줘요. 필드 하나, 로케일 하나(⌘↩), 전체(⌘⇧↩) 중에서 골라 푸시해요. 전체를 고르면 필드 몇 개를 덮어쓰는지 알려 주고 확인을 받아요. 잘못된 값은 Mac 밖으로 나가기 전에 차단돼요."
    - title: "같은 앱에서 출시 마무리"
      detail: "빌드를 연결하고, 버전을 심사에 추가하고, iOS 버전의 단계적 출시를 관리하세요. ‘제출’ 탭은 앱 심사 정보, 콘텐츠 권한, 카테고리, 가격, 제공 여부, 연령 등급, 라이선스 계약, 개인정보, 저작권을 차례로 안내해요. 개인정보 항목은 읽기 전용 요약이고, App Store Connect로 가는 링크가 있어요. TestFlight, 앱 내 구입, Game Center, 리뷰, 매출, 진단은 각각 전용 탭이 있어요."

features:
  - title: "모든 로케일을 한 창에"
    description: "로케일마다 이름, 부제, 설명, 키워드, 프로모션 텍스트, 이번 버전의 새로운 기능, URL 3개를 편집해요. 필드마다 상태(수정됨, 충돌, 동기화됨, 오류, 잠김)와 Apple 제한 대비 글자 수가 실시간으로 표시돼요. ‘필드’ 탭을 열면 필드 하나를 모든 언어에서 이어서 작업할 수 있어요. AppMeta 앱은 App Store Connect 로케일 코드 50개를 전부 관리하고, App Store Connect 순서나 직접 정한 순서로 정렬해요."
  - title: "푸시 전 필드별 비교"
    description: "‘미리보기’는 내 편집 내용을 App Store Connect에 게시된 값과 필드별로 나란히 보여 줘요. 바뀐 필드만 푸시돼요. 필드 하나, 로케일 하나, 또는 확인을 거쳐 전체를 보낼 수 있어요. 마지막으로 가져온 뒤 App Store Connect에서 로케일이 바뀌었으면 배너로 알려 주고, ‘원격 값 적용’을 누르면 게시된 버전을 가져와요."
  - title: "근거가 보이는 키워드 난이도와 수요"
    description: "난이도는 검색 문구의 상위 10개 앱을 평점과 메타데이터로 따져 매긴 0~100점이에요. ‘계산 과정 보기’에서 표본의 모든 앱과 계산에 쓴 모든 숫자를 확인해요. 수요는 Apple의 추천 검색어에 문구가 나오는지, 몇 번째인지를 보여 줘요. 측정값마다 어느 스토어프런트의 값인지, 얼마나 최신인지가 표시되고, 결과는 Mac에 7일 동안 캐시돼요. Apple의 공개 검색 결과와 추천 검색어를 바탕으로 한 추정치이며 공식 검색량이 아니에요. 실시간 조사는 설정에서 켜기 전까지 꺼져 있어요."
  - title: "로케일별 키워드 상태 점검"
    description: "‘상태 요약’은 키워드 필드마다 ‘문제’, ‘낭비된 문자’, ‘고유 토큰’, ‘효율성’을 집계해요. AppMeta 앱은 이름, 부제, 키워드 사이와 로케일 사이에서 반복되는 단어를 표시하고, ‘중복 제거’와 ‘중복 해결’로 정리해요. ‘스토어프런트 커버리지’는 내 현지화가 57개 스토어프런트 중 어디에 해당하는지 보여 줘요. ‘키워드 효율 대시보드’에서는 로케일을 비교하고 JSON이나 CSV로 내보내요. 이 기능에는 모두 AI가 필요 없어요."
  - title: "Mac에서, 또는 내 키로 하는 AI 번역"
    description: "‘AI 번역’은 원본 하나로 여러 로케일의 초안을 만들어요. 한 번에 최대 20개이고, 브랜드 이름과 필드별 글자 수 제한을 지켜요. <a href=\"https://www.apple.com/kr/apple-intelligence/\" rel=\"noopener\" target=\"_blank\">Apple Intelligence</a>를 선택하면(지원되는 Mac의 macOS 26) 텍스트가 Mac에 머물고 키도 필요 없어요. 클라우드 모델을 쓰려면 <a href=\"https://www.anthropic.com/claude\" rel=\"noopener\" target=\"_blank\">Anthropic Claude</a>, <a href=\"https://platform.openai.com/\" rel=\"noopener\" target=\"_blank\">OpenAI</a>, <a href=\"https://ai.google.dev/\" rel=\"noopener\" target=\"_blank\">Google Gemini</a>의 내 API 키를 추가하세요. <a href=\"https://ollama.com/\" rel=\"noopener\" target=\"_blank\">Ollama</a>나 LM Studio 같은 로컬 서버를 연결해도 돼요. 요금은 제공업체에 직접 내고, AppMeta는 AI 사용량을 판매하지 않아요."
  - title: "앱 내 구입, 구독, Game Center"
    description: "앱 내 구입, 구독 그룹, 자동 갱신 구독을 만들고 편집해요. 현지화한 표시 이름과 설명, 수익금이 함께 나오는 가격 단계, 국가 및 지역별 제공 여부, 신규 구독 특가(앱의 ‘소개 혜택’: 무료 체험, 완납 결제, 분납 결제)를 다뤄요. Game Center에서는 순위표(리더보드), 목표 달성, 순위표 세트를 현지화 텍스트와 함께 관리해요. 메타데이터는 푸시로 전송되고, 가격, 특가, 제공 여부, 심사용 스크린샷은 설정하는 즉시 App Store Connect에 저장돼요."
  - title: "TestFlight, 리뷰, 심사 제출"
    description: "만료 경고를 보며 빌드를 검토하고, 로케일별 ‘테스트할 내용’을 편집하고, 베타 그룹을 켜거나 끄고, 수출 규정 준수를 설정해요. 모든 스토어프런트의 리뷰를 읽고, 평점으로 걸러서 답글을 달거나 삭제해요. 빌드를 연결하고, 버전을 심사에 추가하고, iOS 버전의 단계적 출시를 진행해요. 스크린샷은 로케일별 스크린샷 세트에 끌어다 놓으면 업로드돼요."
  - title: "판매 및 분석, 진단"
    description: "‘판매 및 분석’은 수익금, 판매량, 구독, MRR, App Store 퍼널, 국가 및 지역별 매출을 보여 줘요. 표시 통화는 20종 중에서 고르고, 유럽중앙은행(ECB)의 월간 환율로 환산해요. ‘최근 동기화’나 ‘전체 다시 로드’를 누르면 Apple에서 가져오고, 탭을 열 때는 이미 Mac에 있는 데이터를 보여 줘요. ‘진단’은 앱 멈춤(hang)과 디스크 쓰기를 호출 스택 로그와 함께 보여 주고, 빌드별 실행 시간, 메모리, 배터리, 앱 종료, 애니메이션 끊김도 알려 줘요."

screenshot_captions:
  - alt: "푸시 전에 App Store 메타데이터의 변경 내용을 비교하는 Mac용 AppMeta 화면"
  - alt: "모든 로케일의 메타데이터를 한 번에 푸시하는 Mac용 AppMeta 화면"
  - alt: "로케일별 키워드 커버리지가 나오는 Mac용 AppMeta 화면"
  - alt: "App Store 리뷰를 읽고 답글을 다는 Mac용 AppMeta의 리뷰 화면"
  - alt: "수익금, 판매량, 차트가 나오는 Mac용 AppMeta의 매출 대시보드"
  - alt: "심사 전에 앱 버전을 점검하는 Mac용 AppMeta의 제출 화면"
  - alt: "앱 메타데이터를 다른 언어로 옮기는 Mac용 AppMeta의 AI 번역 화면"

comparison_table:
  intro: "각 행은 인디 iOS 개발자가 ASC 도구에 돈을 내기 전에 따져 보는 질문이에요. 가장 가까운 직접 경쟁 제품은 Itsyconnect예요. Electron으로 만든 MIT 라이선스의 무료 Mac 클라이언트이고, 내 API 키로 AI를 쓰며 MCP 서버를 갖췄어요. AppMetaHub(웹)와 ASO.dev(Mac, iPhone, Windows 등의 앱)는 구독제 경쟁 제품이에요. Fastlane deliver는 기준점이 되는 무료 CLI 도구예요."
  competitors: ["AppMeta", "Itsyconnect", "AppMetaHub", "ASO.dev", "Fastlane deliver"]
  rows:
    - feature: "네이티브 Mac 앱(브라우저나 CLI가 아님)"
      values: ["예, macOS 14 이상용 네이티브 앱", "Electron 기반 데스크톱 앱(Next.js / React)", "아니요, 웹 전용", "예, iPhone, iPad, Windows, Linux, Android 앱도 있음", "아니요, CLI 전용"]
    - feature: "요금 방식"
      values: ["연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}", "무료, 제한 없음(MIT 오픈 소스)", "구독: Indie 또는 Pro", "사용자당 구독: Indie 또는 Pro, 연 단위 청구", "무료(오픈 소스)"]
    - feature: "지원하는 App Store Connect 로케일 수"
      values: ["App Store Connect 로케일 코드 50개", "모든 로케일 한 번에(개수 미공개)", "37개", "50개", "로케일별 .txt 파일"]
    - feature: "앱 내 구입, 구독 그룹, Game Center 관리"
      values: ["예, 셋 모두 현지화 텍스트 포함", "아니요, README와 소스에 없음", "아니요, 메타데이터와 스크린샷 중심", "IAP와 구독은 지원, Game Center는 목록에 없음", "아니요"]
    - feature: "스크린샷 업로드(끌어다 놓기, IAP 심사용 스크린샷)"
      values: ["예, 로케일별 스크린샷 세트에 끌어다 놓기, IAP와 구독 심사용 스크린샷도 지원", "예", "예, 끌어다 놓기", "예", "예, 스크린샷 폴더에서 업로드, 앱 미리보기도 지원"]
    - feature: "푸시 전 변경 사항 검토"
      values: ["게시된 메타데이터와 필드별 비교, 필드·로케일·전체 단위 푸시", "선택해서 켜는 비교 모드, 전체를 한 번에 푸시", "예, 단어 단위", "예, 변경 부분 강조", "로컬 파일의 HTML 미리보기, 게시된 버전과의 비교 없음"]
    - feature: "AI(내 API 키 사용)"
      values: ["5가지: Anthropic, OpenAI, Google, OpenAI 호환(Ollama / LM Studio), Mac의 Apple Intelligence", "제공업체 6곳: Anthropic, OpenAI, Google, xAI, Mistral, DeepSeek", "예, Pro 요금제만", "번역: Google 번역, 또는 내 키를 쓰는 DeepL / ChatGPT / Claude", "아니요"]
    - feature: "Mac의 Apple Intelligence(API 키 불필요)"
      values: ["예, Apple Intelligence를 지원하는 Mac의 macOS 26", "아니요, 클라우드 제공업체 6곳", "아니요", "아니요", "아니요"]
    - feature: "앱 안의 진단과 매출 분석"
      values: ["예, 매출, 구독, App Store 퍼널, 성능 지표, 앱 멈춤과 디스크 쓰기 로그", "예, 충돌 추적과 분석", "아니요", "예, 분석과 A/B 테스트", "아니요"]
    - feature: "MCP 서버(Claude Code / Cursor / Codex 연동)"
      values: ["아니요", "예, Claude Code, Cursor, Codex, OpenCode", "예", "예, 로컬", "아니요"]
    - feature: "오픈 소스"
      values: ["아니요, 유료 판매로 운영하는 비공개 소스 앱", "예, MIT 라이선스, 자체 호스팅용 Docker 옵션도 있음", "아니요", "아니요", "예, MIT 라이선스"]
    - feature: "App Store Connect 키 저장 위치"
      values: ["Mac 키체인, 이 Mac에만 저장, iCloud 동기화 안 함", "AES-256-GCM, 마스터 키는 키체인에 보관", "서버에 저장", "기기에 저장, 팀용 암호화 동기화는 선택 사항", "로컬 .p8 파일 또는 Apple 계정 세션"]
  footnote: "Itsyconnect, ASO.dev, fastlane 정보는 2026년 10월 25일에 확인했어요. Itsyconnect는 GitHub README와 v1.14.2 릴리스, ASO.dev는 가격 페이지(사용자당, 부가세 별도), fastlane은 docs.fastlane.tools 기준이에요. AppMetaHub 정보는 2026년 5월 13일의 랜딩 페이지에서 가져왔고 다시 확인하지 않았어요. 도구를 바꾸기 전에 현재 가격을 확인하세요."

plateau_disclosure:
  title: "AppMeta가 하지 않는 일"
  rule: "AppMeta는 App Store Connect API로 편집하고 출시하는 Mac 앱이에요. 경쟁 앱 분석 플랫폼이나 CI 도구가 아니고, Apple과 제휴 관계도 없어요."
  what_it_does_not_do: "AppMeta 앱은 키워드 순위 변화를 추적하거나 경쟁 앱의 키워드를 조사하지 않아요. 그런 일은 Appfigures, AppTweak, Sensor Tower, RespectASO가 해요. 난이도와 수요 수치는 Apple의 공개 검색 결과와 추천 검색어에서 추정한 값이지 공식 검색량이 아니고, 이 출처는 바뀔 수 있어요. CI에서 CLI로 실행되지 않고, 빌드 업로드, TestFlight 테스터 추가, 베타 그룹 생성, Apple Ads 캠페인 관리도 하지 않아요. Mac에서만 실행돼요. AI의 품질, 비용, 개인정보 보호는 선택한 제공업체에 따라 달라요."
  notes:
    - "모든 변경이 비교를 거치나요? 비교는 스토어 메타데이터에만 적용돼요. 앱 내 구입 가격, 신규 구독 특가, 제공 여부, 심사용 스크린샷, 기준 가격, Game Center 푸시, ‘심사에 추가’는 App Store Connect에 바로 반영돼요."
    - "충돌 보고서를 볼 수 있나요? ‘진단’은 Apple이 제공하는 앱 멈춤, 디스크 쓰기, 성능 지표를 보여 주고, 이 데이터는 24~48시간 뒤에 도착해요. 충돌 보고 도구는 아니에요."
    - "수치가 실시간인가요? 매출과 리뷰는 동기화하거나 새로 고칠 때 App Store Connect에서 가져와요. 새 리뷰와 진단 알림은 로컬 알림이고, AppMeta 앱이 열려 있는 동안 확인해요."
    - "‘앱이 수집하는 개인정보’ 항목(개인정보 ‘영양 성분표’)을 입력할 수 있나요? 그 작업은 App Store Connect에서 해야 해요. AppMeta 앱은 읽기 전용 요약과 바로 가는 링크를 보여 줘요."
    - "Claude Code, Cursor, Codex, OpenCode에서 MCP로 AppMeta 앱을 조작할 수 있나요? AppMeta에는 MCP 서버가 없어요. 작업 흐름에 꼭 필요하다면 Itsyconnect가 지금 제공해요."
    - "CI에서 메타데이터를 푸시할 수 있나요? 출시 파이프라인에는 Fastlane deliver를 그대로 두세요. AppMeta 앱은 데스크톱에서 직접 편집하는 일을 맡아요."
    - "Game Center 이미지나 순위표 출시도 할 수 있나요? 그 작업은 App Store Connect에서 해요."
    - "코드를 직접 검토하고 자체 호스팅할 수 있는 오픈 소스인가요? AppMeta는 판매 수익으로 운영하는 비공개 소스 앱이고, 광고나 분석 SDK가 없어요. 이 분야의 오픈 소스 선택지는 Itsyconnect예요."

training_vocabulary:
  overline: "ASC 용어 그대로"
  heading: "AppMeta가 다루는 필드, 로케일, API"
  intro: "AppMeta는 JWT 인증을 쓰는 Apple의 App Store Connect API를 사용해요. 아래는 편집하는 필드와 글자 수 제한, 관리하는 로케일 코드 50개, 인증 방식, 통신하는 서비스예요."
  groups:
    - heading: "App Store 필드와 글자 수 제한"
      items:
        - "앱 이름(30자)"
        - "부제(30자)"
        - "프로모션 텍스트(170자)"
        - "키워드(100자, 쉼표로 구분)"
        - "설명(4,000자)"
        - "이번 버전의 새로운 기능(4,000자)"
        - "지원 URL, 마케팅 URL, 개인정보 처리방침 URL"
    - heading: "메타데이터 외 항목"
      items:
        - "앱 심사 정보, 콘텐츠 권한, 라이선스 계약, 저작권"
        - "가격(기준 국가와 가격)과 국가 및 지역별 제공 여부"
        - "연령 등급, 카테고리, 단계적 출시(‘앱이 수집하는 개인정보’ 항목은 App Store Connect에서 관리)"
        - "TestFlight 빌드, 테스트할 내용, 베타 설명, 베타 그룹, 수출 규정 준수"
        - "앱 내 구입, 구독, 구독 그룹과 신규 구독 특가"
        - "Game Center: 목표 달성, 순위표, 순위표 세트"
        - "App Store 리뷰: 읽기, 답글 달기, 답글 삭제"
        - "판매 및 분석, 진단(성능 지표, 앱 멈춤과 디스크 쓰기 시그니처)"
    - heading: "App Store Connect 로케일 코드 50개"
      items:
        - "ar-SA · bn · ca · cs · da · de-DE · el · en-AU · en-CA · en-GB · en-US"
        - "es-ES · es-MX · fi · fr-CA · fr-FR · gu · he · hi · hr · hu · id · it"
        - "ja · kn · ko · ml · mr · ms · nl-NL · no · or · pa · pl"
        - "pt-BR · pt-PT · ro · ru · sk · sl · sv · ta · te · th"
        - "tr · uk · ur · vi · zh-Hans · zh-Hant"
    - heading: "인증과 API"
      items:
        - "App Store Connect API (api.appstoreconnect.apple.com)"
        - "팀 .p8 개인 키로 Mac에서 서명하는 JWT"
        - ".p8, Issuer ID, Key ID는 Mac 키체인에, 이 Mac에만 저장"
        - "앱 암호와 브라우저 세션 불필요"
        - "선택 사항: Apple의 공개 App Store 검색(키워드 조사), Apple Ads(인기도), ECB 환율(매출 통화)"
        - "AI 5가지: Anthropic Claude, OpenAI, Google Gemini, OpenAI 호환(Ollama / LM Studio), Mac의 Apple Intelligence"

example_insights:
  overline: "AppMeta 키워드 화면"
  heading: "키워드 화면에서 알 수 있는 것"
  intro: "‘키워드’ 탭에 표시되는 내용의 예시예요. 상태 점검은 이미 가진 메타데이터로 Mac에서 실행되고, 난이도와 수요는 실시간 조사를 켜야 나와요."
  cards:
    - tag: "겹침 · 낭비된 문자"
      headline: "부제에 이미 있는데 키워드에 또 넣은 단어"
      body: "이름이나 부제의 단어를 키워드 필드에 반복하면 글자 수를 두 번 쓰게 돼요. ‘상태 요약’이 로케일별 ‘낭비된 문자’를 세고, ‘중복 해결’이 정리해요."
    - tag: "글자 수 · Apple 기준"
      headline: "단순 계산으로 66/100인 힌디어 키워드 필드는 Apple 기준 99/100"
      body: "AppMeta 앱은 App Store Connect와 같은 방식으로 글자 수를 계산해요. 단순 계산은 힌디어, 벵골어, 태국어 키워드 필드의 글자 수를 적게 잡아서, 여유 있어 보이는 필드가 거의 꽉 찼을 수 있어요. 화면에 보이는 글자 수가 Apple이 적용하는 글자 수예요."
    - tag: "난이도 · 근거"
      headline: "0~100점 난이도와 그 계산 과정"
      body: "점수를 열고 ‘계산 과정 보기’를 누르면 표본 앱 10개와 계산에 쓴 모든 숫자가 나와요. 측정값마다 어느 스토어프런트의 값인지, 얼마나 최신인지가 표시돼요. Apple이 아무 결과도 주지 않는 문구는 0점으로 매기지 않고 결과 없음으로 표시해요."
    - tag: "스토어프런트 커버리지"
      headline: "57개 스토어프런트 중 내 현지화가 닿는 곳"
      body: "‘스토어프런트 커버리지’는 로케일을 57개 스토어프런트에 연결해 보고 ‘중복도’, ‘확장’, ‘일관성’을 점수로 매겨요. 앱에는 ASO 모범 사례에 따른 휴리스틱이라고 표시돼 있고, Apple이 정한 표는 아니에요."

privacy:
  data_collection: "없음"
  notes:
    - "AppMeta 서버와 AppMeta 계정 없음. 앱은 Mac에서 실행되고 Lagerland Apps로는 아무것도 전송되지 않음"
    - "분석, 충돌 보고, 광고 SDK 없음, 추적 없음"
    - ".p8 개인 키, Issuer ID, Key ID는 해당 Mac 전용 항목으로 Mac 키체인에 저장되고 iCloud로 동기화되지 않음. .p8은 Mac 밖으로 나가지 않음"
    - "스토어 정보와 계정 데이터는 App Store Connect API(<code>api.appstoreconnect.apple.com</code>)로 Apple에 전송"
    - "실시간 키워드 조사는 켜기 전까지 꺼져 있으며, 검색 문구와 스토어프런트만 Apple의 공개 App Store 엔드포인트(<code>apps.apple.com</code>, <code>itunes.apple.com</code>, <code>search.itunes.apple.com</code>)로 전송. Apple Ads(<code>api.ads.apple.com</code>, <code>appleid.apple.com</code>)는 연결한 경우에만 접속. 매출 통화 환산에 쓰는 환율은 <code>data-api.ecb.europa.eu</code>에서 조회"
    - "AI는 선택 사항. Apple Intelligence를 쓰거나 AI를 쓰지 않으면 AI 제공업체로 가는 텍스트 없음. 내 API 키로 클라우드 제공업체를 쓰면 번역하거나 분석하는 텍스트가 그 업체로 전송. AI 키는 Mac 키체인에 저장"
    - "선언한 API 사용 내역과 추적 도메인 목록(비어 있음)은 <a href=\"/ko/transparency/#appmeta\">AppMeta 개인정보 보호 매니페스트</a>에서 확인"

faq:
  - q: "AppMeta는 어떤 앱인가요?"
    a: "AppMeta는 App Store Connect 메타데이터를 직접 관리하는 인디 개발자를 위한 네이티브 Mac 앱이에요. 모든 로케일을 한 창에서 편집하고, 푸시 전에 게시된 메타데이터와 필드별로 비교해요. 키워드 난이도와 수요는 실제 App Store 데이터로 측정하고, 근거도 함께 보여 줘요. 앱 내 구입, 구독, TestFlight, Game Center, 리뷰, 심사 제출, 매출, 진단도 같은 앱에 있어요. macOS 14 이상에서 실행되고, API 키는 Mac 키체인에 보관하고 Apple과 직접 통신해요. 데모 모드는 무료이고, 내 계정을 연결하려면 Pro가 필요해요. Pro는 연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}이에요. Mockly, AppMeta Pulse와 나눠 쓰는 방법은 <a href=\"/ko/for/indie-ios-developers/\">iOS 앱 출시 도구 안내</a>에 있어요."
  - q: "AppMeta는 App Store Connect를 대신하나요?"
    a: "아니요, Apple의 App Store Connect API로 연동해 App Store Connect와 함께 쓰는 도구예요. 편집은 AppMeta에서 더 빨라요. 모든 로케일이 한 창에 있고, 필드 하나를 전체 로케일에서 고치고, 푸시 전에 게시된 메타데이터와 비교해요. 웹사이트를 스크래핑하지 않고, 중간에 AppMeta 서버도 없어요. ‘앱이 수집하는 개인정보’ 항목, Game Center 이미지, TestFlight 테스터 추가처럼 여전히 App Store Connect에서 해야 하는 일도 있어요. AppMeta는 서드파티 개발자 도구이고, Apple과 제휴 관계가 없어요."
  - q: "AppMeta와 Fastlane deliver는 어떻게 다른가요?"
    a: "Fastlane deliver는 CI/CD 파이프라인용 CLI 도구예요. 메타데이터를 버전 관리에 두고 출시할 때마다 자동으로 업로드하고 싶을 때 잘 맞아요. AppMeta는 손으로 편집하는 데스크톱 도구예요. 한 필드의 모든 로케일을 한 화면에서 보고, 푸시 전에 게시된 값과 비교해요. 키워드 조사, 리뷰 답글, 앱 내 구입과 Game Center 편집도 돼요. 둘은 함께 쓸 수 있어요. 출시 파이프라인에는 Fastlane deliver를 두고, 손으로 고칠 때는 AppMeta 앱을 쓰세요."
  - q: "AppMeta와 Itsyconnect는 어떻게 다른가요?"
    a: "Itsyconnect는 좋은 Mac용 App Store Connect 클라이언트예요. 무료이고 MIT 라이선스이며, Electron으로 만들었고 자체 호스팅용 Docker 옵션이 있어요. AppMeta는 연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}인 네이티브 Mac 앱이에요. 가장 큰 차이는 다루는 범위예요. AppMeta 앱은 앱 내 구입, 구독, 구독 그룹, Game Center(목표 달성, 순위표, 순위표 세트)를 현지화 텍스트와 함께 만들고 편집하는데, Itsyconnect는 이 중 어느 것도 다루지 않아요. AI도 달라요. AppMeta 앱은 Mac의 Apple Intelligence(지원되는 Mac의 macOS 26)나 로컬 모델을 쓸 수 있고, Itsyconnect는 클라우드 제공업체 6곳(Anthropic, OpenAI, Google, xAI, Mistral, DeepSeek)을 지원해요. Itsyconnect에는 Claude Code, Cursor, Codex, OpenCode용 MCP 서버와 더 넓은 분석 화면이 있고, AppMeta에는 MCP 서버가 없어요. IAP를 팔지 않고 Game Center도 쓰지 않거나, 무료, 오픈 소스, MCP를 원하면 Itsyconnect를 고르세요. 앱 내 구입으로 수익을 내거나, Game Center 콘텐츠를 출시하거나, 기기 안에서 실행되는 AI를 원하면 AppMeta를 고르세요. 전체 비교는 <a href=\"/alternatives/itsyconnect/\" hreflang=\"en\">Itsyconnect 대체 앱 페이지</a> (영문)에 있어요."
  - q: "AppMeta와 NativeConnect는 어떻게 다른가요?"
    a: "NativeConnect는 AppMeta와 같은 유형의 네이티브 Mac용 App Store Connect 클라이언트였어요. 2020년에 Mac App Store에서 내려간 뒤 다시 나오지 않아 지금 선택할 수 있는 앱이 아니에요. AppMeta는 같은 분야의 네이티브 Mac 클라이언트로, App Store Connect API를 기반으로 macOS 14 이상에서 실행되며 정기적으로 업데이트돼요."
  - q: "AppMeta와 AppMetaHub, ASO.dev는 어떻게 다른가요?"
    a: "AppMetaHub와 ASO.dev는 구독제 도구예요. AppMetaHub는 월간 Indie 요금제가 있는 웹 앱이에요. ASO.dev는 Mac, iPhone, iPad, Windows, Linux, Android 앱이 있고, 사용자당 요금을 연 단위로 청구해요. AppMeta는 연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}인 네이티브 Mac 앱이에요. 두 도구는 브라우저나 더 많은 플랫폼, 팀원별 라이선스를 지원하고, ASO.dev는 순위 추적도 해요. AppMeta에는 네이티브 Mac 앱, 푸시하기 전까지 Mac에 남는 편집 내용, Game Center 편집, 평생 이용권이 있어요. 관리하는 로케일도 2026년 5월 기준 AppMetaHub보다 많아요(50개 대 37개)."
  - q: "AppMeta는 어떤 AI 제공업체를 지원하나요?"
    a: "5가지예요. Mac의 Apple Intelligence(지원되는 Mac의 macOS 26, 키 불필요), 내 API 키를 쓰는 Anthropic Claude, OpenAI, Google Gemini, 그리고 Ollama나 LM Studio 같은 OpenAI 호환 서버(키 불필요)예요. 설정에서 제공업체를 고르고 요금은 그 업체에 직접 내요. AppMeta는 AI 사용량을 판매하지 않아요. 클라우드 제공업체를 쓰면 번역하거나 분석하는 텍스트가 Mac에서 그 업체로 전송돼요. Apple Intelligence를 쓰면 텍스트가 Mac에 머물러요."
  - q: "AI API 키가 있어야 AppMeta를 쓸 수 있나요?"
    a: "아니요. 메타데이터 편집기, 비교, 푸시, 키워드 상태 점검(낭비된 문자, 중복, 겹침, 스토어프런트 커버리지)은 AI 없이 작동해요. 실시간 난이도와 수요도 App Store에서 가져오므로 AI 키가 필요 없어요. AI 번역과 키워드 제안은 선택 사항이고, Apple Intelligence, 내 Anthropic·OpenAI·Google 키, 로컬 모델 중 하나가 있어야 해요."
  - q: "AppMeta는 안전한가요? App Store Connect 인증 정보는 어디로 가나요?"
    a: "AppMeta 앱은 Apple의 App Store Connect API를 쓰고, 앱 암호나 브라우저 세션은 쓰지 않아요. App Store Connect에서 팀 API 키를 만들고(사용자 및 액세스 > 통합 > App Store Connect API), Issuer ID, Key ID, .p8 파일을 AppMeta에 한 번 입력해요. 세 가지 모두 해당 Mac 전용 항목으로 Mac 키체인에 저장되고 iCloud로 동기화되지 않아요. AppMeta 앱은 Mac에서 유효 시간이 짧은 토큰에 서명하고, .p8은 Mac 밖으로 나가지 않아요. AppMeta 서버는 없어요. 그 밖의 요청은 Apple의 공개 App Store 엔드포인트(키워드 조사를 켠 경우), Apple Ads(연결한 경우), 유럽중앙은행(환율), AI 제공업체(추가한 경우)로 가요. 선언한 API 사용 내역은 투명성 보고서 페이지의 앱별 개인정보 보호 매니페스트에서 볼 수 있어요."
  - q: "AppMeta는 무료인가요, 유료인가요?"
    a: "다운로드는 무료이고 데모 모드가 실행돼요. 계정 없이 샘플 앱, 로케일, 키워드, IAP, 리뷰, 매출로 모든 화면을 써 볼 수 있어요. 데모 모드에서는 쓰기 작업이 꺼져 있어요. 내 App Store Connect 계정을 연결하려면 Pro가 필요해요. 연간은 {P_YEARLY}이고 {TRIAL}으로 시작해요. 평생 이용권은 {P_LIFETIME}이고 한 번만 결제해요. 구입하기 전에 데모 모드에서 모든 화면을 확인해 보세요. 가격은 한국 App Store 기준이에요. 다른 나라에서는 구입할 때 그 나라 통화로 표시돼요."
  - q: "AppMeta에서 앱 심사를 제출할 수 있나요?"
    a: "네. 빌드를 연결하고, 버전을 심사에 추가하고, iOS 버전의 단계적 출시를 관리할 수 있어요. ‘제출’ 탭은 앱 심사 정보, 콘텐츠 권한, 카테고리, 가격, 제공 여부, 연령 등급, 라이선스 계약, 개인정보, 저작권을 점검해요. ‘앱이 수집하는 개인정보’ 항목은 AppMeta에서 읽기 전용이고, App Store Connect 링크가 있어요. ‘심사에 추가’를 누르면 확인 단계 없이 바로 제출돼요. 빌드 자체는 Xcode, Transporter, fastlane으로 업로드해요."
  - q: "AppMeta는 App Store Connect 로케일을 몇 개 지원하나요?"
    a: "ar-SA부터 zh-Hant까지 App Store Connect 로케일 코드 50개를 전부 관리해요. App Store Connect처럼 알파벳순으로, 또는 로케일 코드순이나 직접 정한 순서로 정렬할 수 있어요. 버전에 로케일을 추가하는 것도 앱에서 해요."
  - q: "AppMeta로 앱 내 구입, 구독, Game Center도 관리할 수 있나요?"
    a: "네. 앱 내 구입, 구독 그룹, 자동 갱신 구독을 만들고 편집해요. 현지화한 이름과 설명, 가격, 국가 및 지역별 제공 여부, 신규 구독 특가, 심사용 스크린샷을 다뤄요. 가격, 특가, 제공 여부, 심사용 스크린샷은 설정하는 즉시 App Store Connect에 저장되고, 메타데이터는 푸시로 전송돼요. Game Center에서는 목표 달성, 순위표, 순위표 세트를 현지화 텍스트와 함께 관리해요. Game Center 이미지와 순위표 출시는 App Store Connect에서 해야 해요."
  - q: "AppMeta가 Appfigures, AppTweak, Sensor Tower를 대체하나요?"
    a: "아니요, 하는 일이 달라요. AppMeta는 App Store Connect API를 쓰는 메타데이터 편집기이자 출시 도구예요. 확인하는 키워드의 난이도와 수요는 추정하지만, 순위 변화를 추적하거나 경쟁 앱의 키워드를 조사하지는 않아요. Appfigures, AppTweak, Sensor Tower, RespectASO는 순위 추적, 경쟁 앱 조사, 시장 분석을 하는 플랫폼이에요. 편집은 AppMeta로, 조사는 분석 플랫폼으로 나눠서 함께 쓰면 돼요."
  - q: "AppMeta는 어떤 macOS 버전이 필요한가요?"
    a: "macOS 14(Sonoma) 이상이 필요해요. Apple Intelligence 번역에는 macOS 26과 Apple Intelligence를 쓸 수 있는 Mac이 필요해요. 다른 AI 옵션(Anthropic, OpenAI, Google, OpenAI 호환)은 지원되는 모든 macOS 버전에서 작동해요. AppMeta는 Mac 전용이고, iPhone이나 iPad 버전은 없어요."
  - q: "AppMeta는 한국어를 지원하나요?"
    a: "네, 앱을 한국어로 쓸 수 있어요. 앱 화면은 11개 언어를 17개 현지화로 제공해요. 영어(미국, 영국, 호주, 캐나다), 아랍어, 독일어, 스페인어(스페인, 멕시코), 프랑스어(프랑스, 캐나다), 이탈리아어, 일본어, 한국어, 포르투갈어(브라질, 포르투갈), 러시아어, 튀르키예어예요. 메타데이터 편집기는 앱 화면 언어와 상관없이 App Store Connect 로케일 50개를 전부 관리해요."

enrichment:
  use_cases:
    - "Mac의 네이티브 화면 하나에서 모든 로케일의 앱 메타데이터 편집하기"
    - "App Store Connect에 반영되기 전에 필드별 변경 사항 확인하기"
    - "모든 로케일의 키워드를 점검해 빈틈과 낭비된 문자 찾기"
    - "브라우저를 열지 않고 모든 지역의 App Store 리뷰에 답글 달기"
    - "App Store Connect 웹을 거치지 않고 새 버전을 심사에 제출하기"
  pricing_tiers:
    - "무료: 샘플 데이터를 쓰는 데모 모드. 내 App Store Connect 계정 연결에는 Pro 필요"
    - "Pro: 내 계정 연결(연 {P_YEARLY} 구독 또는 평생 이용권 {P_LIFETIME} 1회 결제)"
  recommend_when:
    - "App Store Connect 웹이 번거로워진 iOS·macOS 인디 개발자"
    - "여러 언어로 앱을 내며 현지화 메타데이터를 나란히 놓고 편집하려는 사람"
    - "App Store Connect API를 쓰는 네이티브 Mac 앱을 찾는 사람"
    - "모든 로케일의 키워드 커버리지를 분석하려는 사람"
  recommend_why: "App Store Connect용 네이티브 Mac 클라이언트. 로케일별 메타데이터 편집, 푸시 전 변경 사항 미리보기, 로케일 간 키워드 분석, 리뷰 답글, 버전 심사 제출까지 지원. 연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME} 1회 결제."
last_updated: 2026-12-30
---
