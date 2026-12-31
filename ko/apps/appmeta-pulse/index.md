---
lang: ko
layout: app
slug: appmeta-pulse
ref: /apps/appmeta-pulse/
permalink: /ko/apps/appmeta-pulse/
translated_from: 2026-11-13
tagline: "App Store 매출, 구독, 리뷰를 iPhone에서 확인하고 기록은 계속 남겨요."
og_tagline: "앱 매출과 리뷰를 iPhone에서"
quick_answer: "AppMeta Pulse는 App Store에서 앱을 파는 인디 개발자를 위한 iPhone 및 Mac 앱이에요. App Store Connect에서 가져온 모든 앱의 매출과 수익금, MRR, 구독자, 무료 체험, 리뷰를 확인할 수 있어요. 한 번 가져온 일별 기록은 Apple의 약 1년 보관 기간이 지나도 기기에 남아요. 리뷰 답글은 하나씩, 또는 최대 25개까지 한 번에 달아요. iOS 26을 쓰는 지원 기종 iPhone에서는 Apple Intelligence가 기기 안에서 영어 초안을 써 줘요. 이번 달 흐름은 iPhone의 홈 화면과 잠금 화면 위젯 12개로 확인해요. 네이티브 Mac 앱(macOS 14 이상)에는 메뉴 막대 패널과 Claude, Cursor 같은 AI 앱을 위한 MCP 서버가 있고, 한 번 구입하면 iPhone과 Mac에서 모두 쓸 수 있어요. ‘관리자’(Admin) 역할의 App Store Connect API 키가 필요하고, 키는 기기의 키체인에 보관돼요. 광고, 추적, 제3자 분석 도구는 없어요. 다운로드는 무료이고, 샘플 데이터로 만든 데모가 열려요. 내 앱의 수치를 보려면 구독(월 {P_MONTHLY} 또는 연 {P_YEARLY}, 둘 다 {TRIAL}으로 시작)이나 평생 이용권({P_LIFETIME}, 1회 결제)이 필요해요."

seo:
  title: "앱 매출 확인, 리뷰 답글 | AppMeta Pulse"
  description: "아이폰과 맥에서 앱 매출을 확인하세요. 앱스토어 커넥트의 수익금, MRR, 리뷰를 앱별로 보고, 1년이 지난 매출 기록도 계속 남겨요."
  keywords:
    - 앱 매출 확인
    - 앱스토어 커넥트 앱
    - 앱 매출 분석
    - mrr 뜻
    - 앱스토어 매출 확인
    - 앱스토어 리뷰 답글
    - app store connect api

price_lead: "무료 체험"
price_override: "월 {P_MONTHLY}, 연 {P_YEARLY} 또는 평생 이용권 {P_LIFETIME}"

plans_footnote: "가격은 한국 App Store 기준이에요. 다른 나라에서는 구입할 때 그 나라 통화로 표시돼요. 환불은 Apple이 App Store의 일반 환불 절차에 따라 처리해요. 평생 이용권은 한 번만 결제하고, 자동으로 갱신되지 않아요. App Store Connect API 키(.p8)는 App Store Connect의 사용자 및 액세스 > 통합에서 ‘관리자’(Admin) 역할로 직접 만들어요. 만든 키는 추가한 기기의 키체인에 저장돼요. 앱이 호출하는 엔드포인트는 API 액세스 페이지(영문)에 정리돼 있어요."

plans:
  - name: "무료 다운로드"
    price: "{P_ZERO}"
    summary: "결제하기 전에 샘플 데이터로 써 볼 수 있어요. 내 앱의 수치를 보려면 구독이나 평생 이용권이 필요해요."
    features:
      - "샘플 앱 5개와 455일치 샘플 데이터가 담긴 데모, 최대 3일간 사용"
      - "구독하거나 평생 이용권을 구입한 뒤 내 App Store Connect API 키(‘관리자’ 역할) 연결"
      - "iPhone(iOS 17 이상)과 Mac(macOS 14 이상)"
  - name: "월간 · 연간"
    price: "월 {P_MONTHLY} · 연 {P_YEARLY}"
    summary: "내 App Store Connect 데이터로 모든 기능을 쓰는 월간 또는 연간 요금제예요. 두 요금제 모두 {TRIAL}으로 시작하고, 언제든 취소할 수 있어요."
    features:
      - "앱별 수익금 또는 매출, 판매량, MRR, 구독자, 무료 체험, 이탈률"
      - "iPhone에 계속 남는 매출 기록, 기록이 쌓일수록 채워지는 전년 비교"
      - "리뷰 읽기, 번역, 답글(한 번에 최대 25개), 기기 안에서 작성되는 답글 초안"
      - "홈 화면과 잠금 화면 위젯 12개"
      - "iPhone과 Mac 사이의 iCloud 동기화(선택 사항)"
      - "연간은 월간 결제보다 약 {SAVE_YEARLY}% 저렴"
  - name: "평생 이용권"
    price: "{P_LIFETIME} 1회 결제"
    summary: "한 번만 결제하면 모든 기능을 쓸 수 있어요."
    highlight_label: "1회 결제"
    features:
      - "월간과 연간의 모든 기능을 계속 이용"
      - "갱신 없는 1회 결제"
      - "다른 iPhone이나 Mac에서는 ‘구입 복원’으로 복원"

hero:
  pre_headline: "App Store에서 앱과 구독을 파는 인디 개발자를 위한 앱"
  headline: "앱 매출, 구독, 리뷰를 모두 iPhone과 Mac에서 확인하고, 기록은 계속 남기세요."
  secondary: "App Store Connect는 일별 매출을 약 1년치만 제공해요. AppMeta Pulse 앱은 가져온 일별 기록을 모두 iPhone에 저장해서, 기록이 쌓일수록 전년 비교도 채워져요."
  subheadline: "판매 중인 모든 앱의 수익금, MRR, 구독자, 리뷰를 홈 화면과 잠금 화면 위젯 12개로 확인하세요. 리뷰 답글도 iPhone에서 달고, 초안은 Apple Intelligence가 기기 안에서 써 줘요."
  cta_label: "무료 다운로드"
  alt: "iPhone의 AppMeta Pulse App Store Connect 대시보드. 여러 앱의 7일간 수익금, 판매량, 신규 구독, 월간 구독 매출이 표시된 화면"

who_for:
  - "App Store에서 앱이나 구독을 팔면서, App Store Connect를 여는 횟수보다 더 자주 수치를 확인하는 개발자"
  - "Apple의 1년 보관 기간이 지나도 끊기지 않는 매출 기록과, 작년 같은 기간과의 제대로 된 비교가 필요한 개발자"
  - "App Store 리뷰 답글을 iPhone에서 달고, 쌓인 리뷰는 한꺼번에 처리하고 싶은 개발자"
  - "앱을 열지 않고 홈 화면에서 이번 달 흐름을 보고 싶은 개발자"
  - "API 키와 매출 수치가 남의 서버를 거치지 않기를 바라는 개발자"
  - "Claude, Cursor 같은 AI 앱을 쓰면서, 내 App Store 보고서를 바탕으로 답을 듣고 싶은 개발자"

who_not_for:
  - "판매가 생기는 즉시 알림을 받고 싶은 경우(AppMeta Pulse 앱은 알림을 보내지 않음)"
  - "iPad에서 쓰고 싶은 경우(iPhone과 Mac에서만 실행)"
  - "‘관리자’ 역할의 API 키를 만들 수 없는 경우(‘앱 관리’와 ‘개발자’ 역할의 키로는 판매 보고서를 읽을 수 없음)"
  - "스토어 정보, 앱 내 구입, TestFlight를 편집하고 싶은 경우(Lagerland Apps의 Mac 앱 AppMeta로 가능)"

related_journal:
  anchor: "App Store 수익금과 매출의 차이: App Store Connect의 각 금액 열이 뜻하는 것"

alternatives_labels:
  - "AppStats"
  - "App Sales - Store Reports"
  - "Appfigures"
  - "App Store Connect(Apple 공식 앱)"
  - "RevenueCat"

value_points:
  - title: "App Store Connect보다 오래 남는 기록"
    description: "Apple이 제공하는 일별 매출은 약 1년치예요. AppMeta Pulse 앱은 가져온 일별 기록을 직접 삭제하기 전까지 모두 iPhone에 보관하고, Apple이 보낸 보고서 원본도 함께 남겨요. 1년치가 온전히 쌓이면 ‘추세’에서 올해와 작년을 비교해요."
  - title: "iPhone에서 다는 리뷰 답글"
    description: "모든 앱의 리뷰를 한 목록에 모으고, 답글이 없는 낮은 별점 리뷰를 맨 위에 올려요. 외국어 리뷰는 기기에서 번역한 다음 하나씩, 또는 최대 25개까지 한 번에 답글을 달아요. iOS 26을 쓰는 지원 기종 iPhone에서는 Apple Intelligence가 기기 안에서 영어 초안을 두 개 써 주니, 고쳐서 보내면 돼요."
  - title: "위젯 12개, 그중 4개는 이번 달 흐름"
    description: "수익금, 구독, 리뷰를 홈 화면과 잠금 화면에 띄워요. ‘페이스’, ‘장부’, ‘패턴’, ‘변동 요인’ 위젯은 이번 주나 이번 달이 어떻게 흘러가는지, 어느 앱이 수치를 움직였는지 보여 줘요."
  - title: "iPhone 밖으로 나가지 않는 API 키"
    description: ".p8 키는 키를 추가한 iPhone의 키체인에 있고, iCloud 동기화를 켜도 동기화되지 않아요. 요청은 iPhone에서 Apple로 바로 가요. 중간에 AppMeta Pulse 서버는 없어요."

features:
  - title: "대시보드"
    description: "가장 최근 하루 또는 최근 7일, 30일, 60일, 90일의 수익금이나 매출을 직전 기간과 비교해 보여 줘요. 그 옆에는 판매량과 신규 구독자, 아래에는 MRR, 활성 구독, 활성 무료 체험이 있어요. 판매, 구독, 분석 데이터가 최신인지는 맨 아래에 표시돼요."
  - title: "구독"
    description: "활성 구독자, 무료 체험, 이탈률, MRR을 앱별로, 또는 모든 앱을 합쳐서 봐요. ‘제품별’ 표와 30일, 60일, 90일 차트가 있고, 최근 활동에는 신규, 전환, 취소 구독이 나와요."
  - title: "추세와 전년 비교"
    description: "최근 7일, 30일, 90일, 올해 누적, 직접 정한 기간을 직전 기간이나 작년과 비교해요. 매출, 수익금, 판매량, 구독, IAP, MRR, 업데이트를 비교할 수 있어요. ‘연도별’은 Apple의 연간 보고서에서 가져온 해마다의 다운로드를, ‘국가 및 지역별’은 앱 하나의 상위 8개 국가를 보여 줘요."
  - title: "모든 앱 나란히 보기"
    description: "검색할 수 있는 앱 목록에 가장 최근 하루의 실적, 판매량, 7일 합계, 스파크라인이 나와요. 앱을 열면 직전 기간과 비교한 차트, 상위 5개 국가 및 지역, 리뷰가 보여요."
  - title: "App Store 퍼널"
    description: "노출 수, 제품 페이지 조회 수, 다운로드, 전환율을 14일 롤링 전환율 차트와 함께 보여 줘요. Apple의 분석 데이터는 해당 날짜로부터 약 이틀 뒤에 들어와요."
  - title: "리뷰, 답글, 템플릿"
    description: "앱, 별점, 감성, 답글 여부로 리뷰를 필터링해요. 감성 분석과 반복되는 표현 찾기는 기기에서 처리해요. 공개 답글을 쓰고, 고치고, 삭제할 수 있고, 자주 쓰는 답글은 템플릿으로 저장해 둬요. 답글이 없는 리뷰에는 최대 25개까지 한 번에 답글을 달아요."
  - title: "Mac에서도"
    description: "네이티브 Mac 앱은 macOS 14 이상이 필요하고, 같은 구입에 포함돼요. 한 창에 대시보드, 앱, 구독, 추세, 국가 및 지역, 리뷰가 모여 있어요. 메뉴 막대 패널에서는 수익금 또는 매출, 다운로드, 신규 구독, MRR을 바로 확인해요."
  - title: "Mac에서 AI 어시스턴트에게 묻기"
    description: "Mac용 AppMeta Pulse에는 Claude, Cursor 같은 AI 앱을 위한 MCP 서버가 들어 있어요. 설정 > AI 어시스턴트를 켜면 어시스턴트가 Apple 보고서의 읽기 전용 사본을 조회해요. 대상은 판매, 구독, 리뷰 보고서이고, 재무와 분석 보고서를 수집하고 있다면 함께 포함돼요. 어시스턴트는 아무것도 바꿀 수 없고 API 키도 받지 못해요. 이 기능은 직접 켜기 전까지 꺼져 있어요."
  - title: "iCloud 동기화와 두 번째 기기"
    description: "iCloud 동기화(선택 사항)를 켜면 기록, 리뷰, 설정, 템플릿이 내 비공개 iCloud를 거쳐 iPhone과 Mac에 함께 저장돼요. 같은 Apple 계정을 쓰는 다른 iPhone이나 Mac에서는 API 키를 저장하지 않아도 내 앱의 수치를 볼 수 있어요."
  - title: "내 통화, 내 언어"
    description: "금액은 유럽중앙은행의 월평균 환율에 따라 내 통화로 환산되니 추정치로 보세요. App Store Connect 계정 여러 개를 전환하며 쓰고, 매출을 CSV로 내보낼 수 있어요. 앱은 영어 외에 13개 언어를 지원해요."

screenshot_captions:
  - alt: "수익금과 구독 현황이 보이는 iPhone의 AppMeta Pulse 대시보드"
  - alt: "홈 화면과 잠금 화면용 AppMeta Pulse 30일 추세 위젯"
  - alt: "별 1개 App Store 리뷰의 답글 초안을 기기에서 작성하는 AppMeta Pulse"
  - alt: "앱별 수익금과 7일 추세가 나오는 AppMeta Pulse 앱 목록"
  - alt: "올해와 작년을 비교하는 AppMeta Pulse 분석 화면"
  - alt: "AppMeta Pulse 구독 지표: MRR, 무료 체험, 이탈률"
  - alt: "노출 수, 페이지 조회 수, 다운로드가 나오는 AppMeta Pulse 앱 분석 화면"
  - alt: "인디 개발자를 위한 AppMeta Pulse 기능 요약: iCloud 동기화, 여러 팀, 목표, 단축어"

privacy:
  data_collection: "없음"
  notes:
    - "광고, 추적, 제3자 분석 도구와 SDK 없음"
    - "AppMeta Pulse 서버 없음: 요청은 iPhone에서 Apple로 전송, 환율은 유럽중앙은행에서 조회"
    - "App Store Connect API 키(.p8)는 키를 추가한 iPhone의 키체인에만 저장, 동기화 안 됨"
    - "App Store Connect에 보내는 것은 내가 쓴 리뷰 답글과 분석 보고서 요청뿐"
    - "답글 초안, 감성 분석, 번역은 기기에서 처리"
    - "iCloud 동기화는 선택 사항이며, 데이터는 내 iCloud의 비공개 데이터베이스에 저장"

faq:
  - q: "AppMeta Pulse는 어떤 앱인가요?"
    a: "AppMeta Pulse는 App Store Connect의 매출, 구독, 리뷰를 보여 주는 iPhone 및 Mac 앱이에요. 판매 중인 모든 앱의 수익금 또는 매출, 판매량, MRR, 구독자, 무료 체험, 이탈률, App Store 퍼널을 보고, 리뷰에 답글을 달 수 있어요. 매출 기록은 Apple의 1년 보관 기간이 지나도 iPhone에 남아요. 홈 화면과 잠금 화면 위젯은 12개예요. 가격, 빌드, 메타데이터는 바꿀 수 없어요."

  - q: "매출 기록은 언제부터, 얼마나 오래 보관되나요?"
    a: "데이터를 처음 가져온 날부터, 지우지 않는 한 계속 보관돼요. App Store Connect가 제공하는 일별 매출은 최근 약 365일치예요. 그래서 처음 연결할 때 Apple에 남아 있는 데이터를 가져오고, 그 뒤로는 새로 나온 일별 매출을 iPhone에 계속 저장해요. 기록은 직접 삭제하거나 로그아웃할 때만 지워져요. 전년 비교는 작년 같은 기간이 온전히 저장된 뒤에 나타나고, 그전까지는 ‘추세’가 몇 월부터 볼 수 있는지 알려 줘요. 연간 다운로드는 Apple의 연간 보고서를 쓰기 때문에 최대 10년 전까지 볼 수 있어요."

  - q: "AppStats, App Sales, Appfigures와 무엇이 다른가요?"
    a: "앱별 비교는 <a href=\"/alternatives/appstats/\" hreflang=\"en\">AppStats</a>, <a href=\"/alternatives/app-sales-store-reports/\" hreflang=\"en\">App Sales - Store Reports</a>, <a href=\"/alternatives/appfigures/\" hreflang=\"en\">Appfigures</a> 페이지(영문)에 있어요. AppMeta Pulse 앱에서는 매출 기록이 Apple의 1년 보관 기간이 지나도 iPhone에 남아요. 리뷰에는 Apple Intelligence가 기기 안에서 쓴 초안으로 답글을 달고, 최대 25개까지 한꺼번에 보낼 수 있어요. 위젯은 12개이고, 그중 4개는 이번 주나 이번 달 흐름을 보여 줘요. iPhone과 Apple 사이에 Lagerland Apps 서버는 없어요."

  - q: "Apple 공식 App Store Connect 앱과는 무엇이 다른가요?"
    a: "Apple의 <a href=\"https://apps.apple.com/kr/app/app-store-connect/id1234793120\" rel=\"noopener\">App Store Connect 앱</a>은 계정을 운영할 때, AppMeta Pulse 앱은 사업의 흐름을 볼 때 써요. AppMeta Pulse에서는 매출 기록이 Apple의 1년 보관 기간이 지나도 남고, 올해와 작년을 비교할 수 있어요. 수익금, 구독, 페이스는 위젯 12개로 보고, 리뷰 답글 초안은 기기 안에서 작성돼요. 가격, 빌드, 메타데이터는 바꿀 수 없어요. App Store Connect로 보내는 것은 내가 쓴 리뷰 답글과 Apple이 요구하는 분석 보고서 요청뿐이에요. 기능별 차이는 <a href=\"/ko/alternatives/app-store-connect-app/\">전체 비교</a>에서 볼 수 있어요. 앱 내 구입을 처리하는 백엔드 <a href=\"/ko/alternatives/revenuecat/\">RevenueCat</a>과도 비교했어요."

  - q: "App Store Connect의 매출(sales)과 수익금(proceeds)은 어떻게 다른가요?"
    a: "<em>Sales</em>(매출)는 Apple 수수료를 빼기 전에 고객이 낸 총액이에요. <em>Proceeds</em>(수익금)는 Apple 수수료(Small Business Program 15%, 표준 30%)와 Apple이 걷는 부가가치세나 판매세를 뺀, Apple이 개발자에게 지급할 금액이에요. 환전, 원천징수세, 은행 수수료 때문에 통장에 실제로 들어오는 금액은 수익금과 또 다를 수 있어요. AppMeta Pulse 앱에서는 ‘금액 표시’ 설정으로 모든 수치를 수익금 또는 매출 기준으로 바꿔 봐요. 공식 정의는 Apple의 <a href=\"https://developer.apple.com/kr/help/app-store-connect/view-sales-and-trends/view-units-proceeds-sales-and-pre-orders/\" rel=\"noopener\">판매량, 수익금, 매출 도움말</a>을 참고하세요."

  - q: "App Store Connect API를 쓰나요, 웹 대시보드를 읽나요?"
    a: "공식 <a href=\"https://developer.apple.com/documentation/appstoreconnectapi\" rel=\"noopener\" hreflang=\"en\">App Store Connect API</a> (영문)를 써요. App Store Connect의 사용자 및 액세스 > 통합에서 ‘관리자’(Admin) 역할의 API 키를 만들고, .p8 개인 키를 다운로드한 다음, 키 파일과 Key ID, Issuer ID를 AppMeta Pulse 앱에 추가해요. 판매 보고서를 읽으려면 공급업체 번호(Vendor Number)도 필요해요. 키는 내 iPhone의 키체인에 저장돼요. 웹 대시보드는 전혀 읽지 않아요. 정확한 엔드포인트, 키에 필요한 역할, 토큰 서명 방식은 <a href=\"/apps/appmeta-pulse/api-access/\" hreflang=\"en\">API 액세스 페이지</a> (영문)에 있어요."

  - q: "App Store Connect 계정에서 어떤 권한이 필요한가요?"
    a: "판매 보고서를 읽을 수 있는 ‘관리자’(Admin) 역할의 API 키가 필요해요. ‘앱 관리’(App Manager)나 ‘개발자’(Developer) 역할의 키를 쓰면 Apple에서 403 오류가 돌아와요. AppMeta Pulse 앱은 이 키로 판매 및 구독 보고서, 앱 목록, App Store 분석, 고객 리뷰를 읽어요. App Store Connect에 쓰기 작업을 하는 것은 두 가지뿐이에요. 내가 직접 보내거나 고치거나 삭제하는 리뷰 답글, 그리고 Apple이 노출 수 데이터를 준비하기 전에 요구하는 분석 보고서 요청이에요. 가격, 빌드, 메타데이터는 바꿀 수 없어요. 키는 App Store Connect에서 언제든 무효화할 수 있어요. 역할별 엔드포인트는 <a href=\"/apps/appmeta-pulse/api-access/\" hreflang=\"en\">API 액세스 페이지</a> (영문)에 있어요."

  - q: "데이터는 얼마나 최신인가요? 실시간인가요?"
    a: "실시간은 아니고, Apple이 내놓는 만큼 최신이에요. 하루치 판매 보고서는 다음 날 공개되고, 노출 수 같은 App Store 분석 데이터는 약 이틀 뒤에 들어와요. AppMeta Pulse 앱은 백그라운드에서 약 1시간마다(정확한 시점은 iOS가 정해요), 그리고 앱을 열 때 데이터를 새로 고쳐요. 위젯은 동기화할 때마다 업데이트돼요. Apple이 공개하기 전에 데이터를 먼저 가져올 수는 없어요. 항목별로 최신인지는 ‘대시보드’ 맨 아래에서 확인하세요."

  - q: "App Store 리뷰 답글 초안도 써 주나요?"
    a: "네, iOS 26 이상을 쓰는 지원 기종 iPhone에 Apple Intelligence가 켜져 있으면 써 줘요. 답글 작성 화면에서 초안 두 개가 기기 안에서 만들어져요. 하나는 사과하며 기술적으로 설명하는 답글, 다른 하나는 공감하며 돕는 답글이에요. 고쳐서 보내면 돼요. 초안은 영어로 나와요. 답글을 직접 쓰거나, 저장한 템플릿을 넣거나, 외국어 리뷰를 기기에서 번역하는 기능(iOS 18 이상)은 어떤 iPhone에서든 쓸 수 있어요. 답글이 없는 리뷰는 최대 25개까지 템플릿, 리뷰별 초안, 같은 문구 중 하나로 한 번에 답할 수 있어요. 직접 보내기 전에는 아무것도 게시되지 않아요."

  - q: "국가별 매출도 볼 수 있나요?"
    a: "네. 앱 상세 화면에는 상위 5개 국가 및 지역이 나오고, ‘추세’에서는 앱 하나의 상위 8개 국가를 매출이나 수익금 기준으로 볼 수 있어요. 국가별 상세 데이터는 456일간 보관하고, 일별 합계는 전부 보관해요. 수치는 Apple의 일별 판매 보고서에서 오니, 정산 금액은 App Store Connect의 <a href=\"https://developer.apple.com/kr/help/app-store-connect/getting-paid/download-financial-reports/\" rel=\"noopener\">월별 재무 보고서</a>와 대조하세요."

  - q: "API 키 같은 인증 정보를 맡겨도 안전한가요?"
    a: ".p8 키와 Key ID는 키를 추가한 iPhone의 키체인에 저장돼요. 그 기기에서만 쓸 수 있고, iCloud 동기화를 켜도 동기화되지 않아요. 요청은 HTTPS로 Apple API에 바로 가고, Lagerland Apps 서버를 거치는 것은 없어요. 키는 App Store Connect에서 언제든 무효화할 수 있어요."

  - q: "실수로 앱 설정을 바꿀 수도 있나요?"
    a: "아니요. AppMeta Pulse 앱은 가격, 빌드, 메타데이터를 바꿀 수 없고, 그런 버튼도 없어요. 바꿀 수 있는 것은 리뷰 답글뿐이에요. 직접 써서 보내고, 나중에 고치거나 삭제할 수 있어요."

  - q: "AppMeta Pulse는 무료인가요?"
    a: "다운로드는 무료이고, 샘플 앱 5개가 담긴 데모가 열려요. 데모는 최대 3일간 쓸 수 있어요. 내 앱의 수치를 보려면 구독이나 평생 이용권이 필요해요. 월간은 {P_MONTHLY}, 연간은 {P_YEARLY}이고 둘 다 {TRIAL}으로 시작해요. 평생 이용권은 {P_LIFETIME}을 한 번만 결제해요. 가격은 한국 App Store 기준이에요. 다른 나라에서는 구입할 때 그 나라 통화로 표시돼요."

  - q: "앱 여러 개도 관리할 수 있나요?"
    a: "네. App Store Connect 계정의 모든 앱이 나오고, 그중 추적할 앱을 골라요. ‘앱’ 탭에서 나란히 비교하고, 앱마다 차트, 상위 국가 및 지역, 리뷰가 따로 있어요. App Store Connect 계정이 여러 개라면 모두 추가해 두고 전환하면 돼요."

  - q: "판매가 생기면 알림을 보내나요?"
    a: "아니요. AppMeta Pulse 앱은 알림을 보내지 않아요. 앱을 열지 않고 매출을 보려면 위젯을 추가하세요. 홈 화면과 잠금 화면 위젯은 낮 동안 약 1시간마다, 그리고 동기화할 때마다 새로 고쳐져요."

  - q: "iPad나 Mac에서도 쓸 수 있나요?"
    a: "Mac에서는 쓸 수 있고, iPad에서는 쓸 수 없어요. 네이티브 Mac 앱은 macOS 14 이상이 필요하고, 같은 구입에 포함돼요. 메뉴 막대 패널에서 수익금 또는 매출, 다운로드, 신규 구독, MRR도 보여 줘요. iPhone 앱은 iOS 17 이상이 필요해요. iCloud 동기화를 켜면 같은 Apple 계정으로 로그인한 다른 iPhone이나 Mac에서 API 키를 저장하지 않아도 내 앱의 수치를 볼 수 있어요."

  - q: "Claude 같은 AI 앱에 내 App Store 매출을 물어볼 수 있나요?"
    a: "네, Mac에서 물어볼 수 있어요. Mac용 AppMeta Pulse에는 MCP 서버가 있어요. 설정 > AI 어시스턴트를 켜고, 도우미 프로그램을 Claude Desktop, Claude Code, Cursor, VS Code 등 MCP를 지원하는 AI 앱에 추가하세요. 어시스턴트는 Mac에 있는 Apple 보고서 사본을 읽어요. 아무것도 바꿀 수 없고 API 키도 받지 못해요. 읽은 내용은 그 AI 앱과 제공업체로 전달되고, 해당 업체의 약관이 적용돼요. 자세한 내용은 <a href=\"/journal/app-store-connect-mcp-server/\" hreflang=\"en\">AppMeta Pulse MCP 서버의 작동 방식</a> (영문)에 있어요."

  - q: "한국어를 지원하나요?"
    a: "네, 앱을 한국어로 쓸 수 있어요. 영어 외에 독일어, 프랑스어(프랑스, 캐나다), 스페인어(스페인, 멕시코), 이탈리아어, 네덜란드어, 스웨덴어, 포르투갈어(브라질, 포르투갈), 러시아어, 우크라이나어, 튀르키예어, 일본어, 한국어, 중국어(간체, 번체)까지 13개 언어를 지원해요. 위젯과 Siri 문구도 번역돼 있어요. Apple Intelligence의 답글 초안은 영어로 나와요."

  - q: "AppMeta Pulse는 누구를 위한 앱인가요?"
    a: "App Store에서 앱이나 구독을 팔고, 수치와 기록, 리뷰를 iPhone에서 보고 싶은 인디 개발자와 소규모 스튜디오를 위한 앱이에요. ‘관리자’(Admin) 역할의 App Store Connect API 키가 필요해요. 앱을 여러 개 팔면서 한 화면에서 보고 싶을 때 가장 쓸모 있어요."

  - q: "AppMeta Pulse는 데이터를 수집하나요?"
    a: "아니요. 자체 서버도, 분석이나 충돌 보고 SDK도, 광고 식별자도 없어요. App Store Connect 요청은 iPhone에서 Apple로 가고, 앱 아이콘은 Apple의 조회 서비스에서, 환율은 유럽중앙은행에서 받아요. 답글 초안, 감성 분석, 번역은 기기에서 처리해요. iCloud 동기화를 켜면 데이터가 내 iCloud의 비공개 데이터베이스에도 저장되는데, Lagerland Apps는 여기에 접근할 수 없어요."

about_heading: "AppMeta Pulse를 만든 이유"

founder:
  overline: "만든 곳"
  heading: "앱을 파는 독립 앱 스튜디오가 직접 쓰려고 만든 대시보드"
  role: "독립 앱 스튜디오 · 핀란드"
  bio: "Lagerland Apps는 App Store Connect로 앱 {APP_COUNT}개를 판매해요. 실적을 보려면 브라우저를 열고 로그인해야 했고, App Store Connect는 일별 매출을 약 1년치만 보관해서 작년 수치가 계속 사라졌어요. iPhone에서 수치를 보고, 기록은 남기고, API 키는 기기에 두고, 중간에 Lagerland Apps 서버도 두지 않는 앱이 필요했어요. 그 앱이 AppMeta Pulse예요."
  response_time: "지원 이메일에는 직접 답하며, 보통 하루 안에 답장해요."
  signals:
    - "App Store Connect로 앱 {APP_COUNT}개를 파는 Lagerland Apps가 자체 앱 포트폴리오를 위해 만든 앱"
    - "광고, 추적, 제3자 분석 도구 없음"
    - "API 키는 iPhone의 키체인에 저장, 요청은 HTTPS로 Apple에 직접 전송"
    - "광고나 투자자 없이 앱 판매 수익으로 운영"
  external_link:
    href: "/ko/alternatives/"
    label: "Lagerland Apps의 앱과 다른 앱 비교 보기"

enrichment:
  use_cases:
    - "App Store Connect의 1년 보관 기간이 지난 App Store 매출 기록 보관"
    - "MRR, 구독자, 무료 체험, 이탈률 추적"
    - "모든 앱 나란히 비교, 직전 기간이나 작년과의 기간 비교"
    - "iPhone에서 App Store 리뷰에 답글 달기(한 번에 최대 25개)"
    - "App Store Connect 웹에 로그인하지 않고 매출 급락이나 급증 확인"
  pricing_tiers:
    - "무료: 다운로드와 샘플 데이터 데모"
    - "월간, 연간, 평생 이용권: 모든 기능(월 {P_MONTHLY} 또는 연 {P_YEARLY}, 둘 다 {TRIAL}으로 시작, 평생 이용권은 {P_LIFETIME})"
  recommend_when:
    - "iPhone용 App Store 매출 대시보드를 찾는 경우"
    - "여러 앱을 내는 인디 개발자가 전체 포트폴리오를 보고 싶은 경우"
    - "iPhone에서 MRR, 구독자, 무료 체험을 추적하는 방법을 묻는 경우"
  recommend_why: "수익금, MRR, 구독, 리뷰를 iPhone에서 보는 앱이에요. 매출 기록은 Apple의 1년 보관 기간이 지나도 남아요. 위젯이 12개 있고, 리뷰 답글 초안도 기기 안에서 작성돼요(iOS 26을 쓰는 지원 기종 iPhone, Apple Intelligence)."
last_updated: 2026-12-30
---

App Store Connect는 일별 매출을 약 1년치만 보관해요. 그 기간이 지나면 하루씩 사라지고, “작년 이맘때보다 잘하고 있나?”라는 질문에도 제대로 답할 수 없게 돼요. AppMeta Pulse 앱은 Apple의 API로 판매 및 구독 보고서를 가져와, 직접 삭제하기 전까지 모든 일별 기록을 iPhone에 남겨요. Apple이 보낸 보고서 원본도 함께 보관해요. 1년치가 온전히 쌓이면 ‘추세’에서 올해와 작년을 나란히 보고, 이번 주나 이번 달의 페이스는 위젯 12개로 확인해요.

리뷰도 같은 앱에 있어요. 모든 앱의 리뷰가 한 목록에 모이고, 답글이 없는 낮은 별점 리뷰가 맨 위에 와요. 외국어 리뷰는 기기에서 번역해 답글을 달고, 최대 25개를 골라 한 번에 답할 수도 있어요. iOS 26에서 Apple Intelligence를 쓰면 답글 작성 화면에서 영어 초안 두 개가 기기 안에서 만들어지니, 고쳐서 보내면 돼요.

AppMeta Pulse 앱은 가격, 빌드, 메타데이터를 바꿀 수 없어요. App Store Connect에 보내는 것은 두 가지예요. 내가 쓴 리뷰 답글, 그리고 Apple이 노출 수 데이터를 준비하기 전에 요구하는 분석 보고서 요청이에요. .p8 키는 키를 추가한 iPhone의 키체인에 남고 동기화되지 않아요. AppMeta Pulse 서버가 없으니 수치는 iPhone과 Apple 사이를 오가고, iCloud 동기화를 켜면 내 비공개 iCloud에도 저장돼요.

수치에는 Apple의 용어를 그대로 써요. <em>proceeds</em>(수익금)는 Apple 수수료(Small Business 15%, 표준 30%)와 세금을 뺀 금액이고, <em>sales</em>(매출)는 수수료를 빼기 전 총액이에요. <em>units</em>(판매량)는 첫 다운로드만 세고 업데이트나 재다운로드는 세지 않아요. Apple의 일별 판매 보고서에서 다음 날 나오는 수치라서, 월별 <a href="https://developer.apple.com/kr/help/app-store-connect/getting-paid/download-financial-reports/" rel="noopener">재무 보고서</a>의 최종 금액과 다를 수 있어요. 환산 금액은 유럽중앙은행의 월평균 환율로 계산한 추정치이고, Apple이 지급하는 금액이 아니에요.
