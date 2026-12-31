# Per-app glossary: Korean (South Korea)

Part of the language sheet `_i18n/ko.md`. Never published. Built 2026-12-29 from the apps' Korean string catalogs (read-only),
App Store Connect (listing as of 2026-12-15 to 2026-12-29, through AppMeta Pulse) and the Korean App Store. A feature name is written exactly as below unless its
row or a flag says otherwise. Where a flag and the sheet disagree, the sheet wins. Goful is not released yet.

## Paid tier per app, as the Korean App Store sells it (purchase rows read 2026-12-29)

| App | Tier on the site | Purchase rows | Note |
|---|---|---|---|
| aftershift | Premium | Premium 월간 구독 / 연간 구독 / 평생 이용 | |
| allpaid | Pro | AllPaid Pro 월간 / 연간 / 평생 이용 | |
| appmeta | Pro | AppMeta Yearly / 평생 이용권 | the yearly row is still English |
| appmeta-pulse | Pro where the English page has it | AppMeta Pulse 월간 플랜 / 연간 플랜 / 평생 이용권 | |
| chessful | Pro | Chessful Pro 월간 / 연간 / 평생 이용 | |
| clippet | Pro | Clippet Pro 월간 / 연간 / 평생 | |
| doesitfit | Pro | Pro 월간 / 연간 / 평생 이용권 | |
| earnlock | Premium | EarnLock Premium 월간 / 연간 / 1회 구매 | the row for lifetime says 1회 구매 |
| gymlogger-x | Pro | GymLogger X Pro 월간 / 연간 / 평생 이용 | |
| liftlog | four one-time tiers, store labels | 전체 기능 · 기본 / 표준 / 후원 / 패트런 | four different prices in Korea (the catalog and the store agree); the house rule still says never to claim it, because it is not true in every country |
| mediakit | Pro | MediaKit Pro 월간 / 연간 / 평생 이용권 | |
| millrace | packs | 전체 컬렉션, 디자이너 팩 1 / 2, 여름 팩, 겨울 팩, 되돌리기 10 / 50 / 200회 | |
| observa | 프리미엄 | 프리미엄 월간 / 연간 / 1회 구매 | the row for lifetime says 1회 구매 |
| pawza | Pro | Pawza Pro 월간 / 연간 / 평생 이용 | |
| rightsplit | Pro+ | RightSplit Pro+ 연간 / 평생 이용 | |
| sabres-and-rails | 전쟁 전체 | 전쟁 전체 | |
| shogiful, xiangqiful, soon | 프리미엄 | 프리미엄 월간 / 연간 / 평생 (Soon.: 평생 이용) | |
| tare | 챕터 II–X | 챕터 II–X | settled name, never II–IV; on the site without the en dash: 챕터 II~X |
| taskful-day | Pro | Taskful Day Pro 월간 / 연간 / 평생 이용 | |
| wanderwiki | as the English page | WanderWiki 주간 / 월간 / 연간 / 평생 이용 | |
| whileback | Pro | Whileback Pro 월간 / 연간 / 평생 이용 | |
| mockly, onehander | upfront price | none | 유료 앱, 1회 결제 |

On the site the lifetime plan is always 평생 이용권, whatever the row says.

## aftershift
Store: AfterShift: 수면 & 교대근무 · subtitle: 근무표·교대달력·야간근무 회복 · keywords: 교대근무자,수면앱,수면어플,수면기록,수면분석,수면측정,수면부채,낮잠,피로회복,생체리듬,간호사,불면증,3교대,2교대,나이트,카페인,숙면,근무달력,당직,오프,수면관리,교대근무표
Coverage: shiftworkersleep Localizable.strings 1507, AppShortcuts.strings 16, InfoPlist.strings 4 (.strings files: ko counts only); AfterShiftWatchShared Localizable 66/68; AfterShiftWatch AppShortcuts.strings 2; shiftworkersleepWidget 15/15. AppShortcuts (Siri phrases) in Korean: yes, e.g. ‘${applicationName}에서 다음 근무 언제야’.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Readiness | 컨디션 | title, widget, shift-change preview; Siri intent and its lock message say 근무 준비도 |
| Low / OK / Good (Readiness) | 낮음 / 보통 / 좋음 | readiness.* keys; common.ok button = 확인 |
| Sleep Score | 수면 점수 | its "Good" = 양호 |
| Shift Recovery Score | 근무 회복 점수 |  |
| Recovery details | 회복 상세 보기 | button "View Recovery Details"; screen title 회복 |
| Sleep Continuity / Sleep Timing / Sleep Stages | 수면 연속성 / 수면 타이밍 / 수면 단계 |  |
| Awake / Core / Deep / REM | 깨어 있음 / 코어 / 깊은 수면 / REM |  |
| Time asleep / Sleep efficiency | 실제 수면 시간 / 수면 효율 |  |
| Sleep target | 수면 목표 |  |
| Sleep debt | 수면 부채 |  |
| Building / Stable / Recovering | 수면 부채 증가 중 / 안정적 / 회복 중 | accessibility label for Stable: 안정 |
| Do this now | 지금 할 일 | widget.label.doThisNow; card kicker ‘지금 이걸 해요’ |
| Recovery plan | 회복 계획 |  |
| Today / Sleep / Roster / Coach / Settings (tabs) | 오늘 / 수면 / 근무표 / 코치 / 설정 |  |
| Trends | 추이 |  |
| Techniques | 기법 |  |
| Short window | 짧은 창 | technique category |
| Shift types | 근무 유형 |  |
| Day / Night / Evening / On-call / Off | 주간 / 야간 / 저녁 / 대기 / 휴무 | badges say 대기 근무; "a11y.load.trend.xAxis" Day = 날짜 |
| On-call week | 대기 근무 주간 |  |
| Next Shift / Shift Plan | 다음 근무 / 근무 계획 |  |
| Sleep Graph / Rhythm | 수면 그래프 / 리듬 | widgets |
| Shift Dial | 근무 다이얼 | only inside settings.watch.hint |
| Repeating rotation | 반복 근무 주기 |  |
| Three-shift rotation | 3교대 |  |
| 4 on / 4 off; 4 on / 3 off | 4일 근무 / 4일 휴무; 4일 근무 / 3일 휴무 |  |
| 2 days / 2 nights | 주간 2 / 야간 2 |  |
| Panama (2-2-3) | 파나마 (2-2-3) |  |
| Fixed nights / Fixed days | 나이트 전담 / 주간 고정 |  |
| Add shift | 근무 추가 |  |
| Extend shift / Swap with… | 근무 연장 / 바꿀 근무 선택 |  |
| Import from Calendar | 캘린더에서 가져오기 | site term for "Calendar import": 캘린더 가져오기 |
| Calendar Sync | 캘린더 동기화 |  |
| Overtime | 초과 근무: | label with colon |
| Wind-down | 취침 준비 |  |
| Sleep Window / Next Sleep Window | 수면 시간대 / 다음 수면 시간대 |  |
| Caffeine cutoff | 카페인 마감 |  |
| Caffeine sensitivity | 카페인 민감도 |  |
| Nap / Nap timer / Caffeine nap | 낮잠 / 낮잠 타이머 / 카페인 낮잠 |  |
| Breathing coach | 호흡 코치 |  |
| Log Sleep | 수면 기록 | Siri intent |
| Light exposure basics | 빛 노출의 기본 |  |
| Countdown | 카운트다운 |  |
| Live Activity | 실시간 활동 | inside one sentence; Apple's name is 실시간 현황 |
| PDF report | not in the catalog | button ‘PDF로 공유’; site: PDF 리포트 |
| Apple Intelligence | not in the catalog | site: Apple Intelligence |
| Color theme | 색상 테마 |  |
| Family Sharing | not in the catalog | site: 가족 공유 |
| Premium | Premium | Latin throughout; badge PREMIUM |
| Monthly / Yearly / Lifetime | 월간 / 연간 / 평생 이용권 |  |
| Restore Purchases | 구매 복원 |  |
| Apple Health | Apple Health | settings title; sentences say 건강 앱 |

Flags:
- watchSleep.help.step1 (Localizable.strings) says ‘AfterShift에는 Watch 앱이 없고’. The app has a Watch app, and the English source says the same wrong thing. Remove that sentence in all languages.
- review.positive.indieNote: ‘1인 개발자가 만들고 있어요. 당신의 리뷰가…’ breaks the owner's one-person rule and uses 당신. Suggest ‘AfterShift는 독립 개발사가 만들어요. 리뷰가 큰 힘이 됩니다.’
- "window" is translated literally as 창 (reads as a physical window) in about 14 strings: technique.category.shortWindow ‘짧은 창’, playbook.intro.body, playbook.step.protectWindow.title ‘9시간 수면 창’, technique.walk.step3. Use 시간 or 수면 시간대.
- Readiness has two names: 컨디션 (readiness.title, widget) vs 근무 준비도 (intent.readiness.title, intent.readiness.locked, Siri phrase).
- 당신 also in completion.subheading, playbook.intro.body, playbook.smartPlaybook.hint and .tooltip, paywall.lock.smartPlaybook.
- Live Activity is ‘실시간 활동’ (Live Activity description sentence); Apple Korea says 실시간 현황.
- Two labels for "Do this now": ‘지금 이걸 해요’ (playbook.cardKicker) and ‘지금 할 일’ (widget.label.doThisNow).

## allpaid
Store: AllPaid – 요금 관리 · subtitle: 매달 공과금·카드·월세·구독 결제일 리마인더 · keywords: 청구서 알림,납부,납부 기한,월별 요금,지출 관리,자동 알림,가계부,결제 관리,미납 방지,요금 추적,생활비 관리,결제 일정,요금 정리,고지서,세금,갱신,계약,모기지,영수증,만료
Coverage: billreminder 555/555, AppShortcuts 3/3, InfoPlist 3/3, Widget(shared) 131/131, billreminderWidget 57/58. AppShortcuts (Siri phrases) in Korean: yes, “AllPaid에서 마감 예정인 청구서 알려 주세요”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Bill / Bills | 청구서 |  |
| Add Bill | 청구서 추가 |  |
| Mark as paid | 납부 완료로 표시 | ‘Mark paid’ reads 납부 완료 표시 |
| Paid | 납부 완료 |  |
| Undo | 실행 취소 |  |
| Due date | 납부 기한 |  |
| Due today / Due tomorrow | 오늘 납부 / 내일 납부 |  |
| Due date passed | 납부 기한이 지났습니다 | the page's wording for a missed bill |
| Overdue | not in the catalog | the app has no overdue state; site: 납부 기한 지남 |
| Unpaid | not in the catalog | site: 미납 |
| Snooze | not in the catalog | site: 다시 알림; the buttons are the next two rows |
| Remind in 2 hours / Remind tomorrow | 2시간 후 알림 / 내일 알림 |  |
| Remind in 1 week | 1주일 후 알림 |  |
| All bills paid | 모든 청구서 결제 완료 |  |
| On track for %lld months | %lld개월째 순조롭게 진행 중 |  |
| Contract / Contracts | 계약 |  |
| Contract end date | 계약 만료일 |  |
| Track contract end date | 계약 만료일 추적 |  |
| Contract ending soon | 계약 만료 임박 |  |
| Contracts ending soon | 곧 만료되는 계약 |  |
| Auto-renews | 자동 갱신 |  |
| Auto-renews if not cancelled | 취소하지 않으면 자동 갱신 |  |
| Renewal amount | 갱신 금액 |  |
| Mark as renewed | 갱신됨으로 표시 |  |
| Past Renewals | 이전 갱신 |  |
| Auto-pay / Auto-pay coming up | 자동 납부 / 자동 납부 예정 |  |
| Bill due soon / Bill due today | 청구서 납부일이 곧 다가옵니다 / 오늘 납부할 청구서 | notification titles |
| Spending overview / Spending Analytics | 지출 개요 / 지출 분석 |  |
| Category | 카테고리 |  |
| Monthly summary | 월간 요약 |  |
| Payment History | 납부 내역 | paywall: 전체 납부 내역 |
| Attachment / attachments | 첨부 파일 | e.g. 첨부 파일 1개, 첨부 파일 관리 |
| Recurring bills / One-time | 정기 청구서 / 1회 |  |
| Weekly / Quarterly / Semi-annual | 매주 / 분기별 / 반기별 |  |
| Remind on due day | 납부일에 알림 |  |
| Reminders | 알림 |  |
| Share bill | 청구서 공유 |  |
| Notes / Search | 메모 / 검색 |  |
| Sort | 정렬 | also 정렬 기준 |
| App Lock / iCloud Sync | 앱 잠금 / iCloud 동기화 |  |
| Family Sharing | 가족 공유로 받는 중 | status line only (‘via Family Sharing’); feature name site: 가족 공유 |
| Next Bill | 다음 청구서 | widget |
| Monthly Calendar | 월간 캘린더 | widget |
| Contracts (widget) | 계약 |  |
| Horizon / Paid Rhythm | 전망 / 납부 리듬 | widgets |
| Coming Up / Week Ahead | 예정된 청구서 / 향후 일주일 | widgets |
| Month Progress / Recurring Bills | 이번 달 진행률 / 정기 청구서 | widgets |
| Pro / Upgrade to Pro | Pro / Pro로 업그레이드 |  |
| Free plan | 무료 플랜 |  |
| Monthly / Yearly | 매월 / 매년 | same strings serve plan and repeat frequency; site plan names 월간 / 연간 |
| Lifetime | 평생 | button ‘평생 이용권 구매’; site: 평생 이용권 |
| Appearance / Light / Dark / System | 화면 모드 / 라이트 / 다크 / 시스템 |  |
| Restore Purchases | 구매 복원 |  |

Flags:
- `Mark as paid` 납부 완료로 표시 vs `Mark paid` 납부 완료 표시 (billreminder): two labels for one action. Use 납부 완료로 표시 for both.
- `All bills paid` (billreminder, Widget.xcstrings) says 결제 완료 while every other “paid” says 납부 완료. Suggest 모든 청구서 납부 완료.
- `Upcoming` 다가오는 (billreminder, Widget.xcstrings): a dangling modifier as a heading. Suggest 예정.
- `%@ is charged automatically today.` %@이(가) 오늘 자동으로 납부됩니다 (billreminder): notification shows 이(가). Suggest 오늘 %@ 요금이 자동 납부됩니다.

## appmeta
Store: AppMeta for App Store Connect · subtitle: ASO 키워드 분석·메타데이터 현지화 · keywords: 앱스토어,커넥트,앱,리뷰,별점,번역,매출,수익,구독,인앱결제,개발자,인디,출시,심사,testflight,테스트플라이트,seo,asc,로컬라이징,다국어,게임센터,앱마케팅
Coverage: metabuilder/Localizable 2321/2336; the 15 without ko are symbol and format strings. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Localizations (tab) / Locales | 현지화 | “locale” alone: 로캘; sentences use 로케일 |
| Fields | 필드 |  |
| Metadata | 메타데이터 |  |
| Name | 이름 |  |
| Subtitle | 부제목 | lowercase key and most sentences: 부제 |
| Description / Keywords | 설명 / 키워드 |  |
| Promotional Text / What's New | 프로모션 텍스트 / 이번 버전의 새로운 기능 |  |
| Push / Preview | 푸시 / 미리보기 |  |
| App Store Connect / Your Changes | App Store Connect / 내 변경 사항 |  |
| Discard All Local Changes… | 모든 로컬 변경 사항 삭제… |  |
| Accept Remote | 원격 값 적용 |  |
| Modified / Conflict / Synced / Error / Locked | 수정됨 / 충돌 / 동기화됨 / 오류 / 잠김 |  |
| Refresh / Validate Connection | 새로 고침 / 연결 검증 |  |
| Difficulty / Demand / Opportunity | 난이도 / 수요 / 기회 |  |
| Show the working | 계산 과정 보기 | start of a longer string |
| Live keyword difficulty | 실제 키워드 난이도 가져오기 | the setting; “Live research” not in the catalog |
| Measure Combinations | 조합 측정 |  |
| Health Summary | 상태 요약 | “Keyword health” not in the catalog; site: 키워드 상태 점검 |
| Issues / Wasted Chars / Unique Tokens / Efficiency | 문제 / 낭비된 문자 / 고유 토큰 / 효율성 | Wasted Characters: 낭비 문자 |
| Remove Duplicates / Fix Overlaps | 중복 제거 / 중복 해결 |  |
| Storefront Coverage | 스토어프런트 커버리지 |  |
| Search Coverage | App Store 검색 노출 | key “App Store Search Coverage” |
| Keyword Efficiency Dashboard | 키워드 효율 대시보드 |  |
| AI Translate | AI 번역 |  |
| In-App Purchases / Subscriptions | 앱 내 구입 / 구독 | matches Apple |
| Subscription group | 구독 그룹 |  |
| Introductory offer / Free Trial | 소개 혜택 / 무료 체험 |  |
| Pay Up Front / Pay As You Go | 선결제 / 사용한 만큼 결제 |  |
| Leaderboards / Achievements / Leaderboard Sets | 리더보드 / 성취 / 리더보드 세트 |  |
| TestFlight / Game Center | TestFlight / Game Center | kept in English |
| Screenshots | 스크린샷 |  |
| What to Test / Export Compliance / Phased Release | 테스트할 내용 / 수출 규정 준수 / 단계적 출시 |  |
| Submission / Add for Review | 제출 / 심사에 추가 |  |
| App Review Info / Content Rights | 앱 심사 정보 / 콘텐츠 권한 |  |
| Categories / Pricing / Availability / Age Rating | 카테고리 / 가격 / 제공 여부 / 연령 등급 |  |
| License Agreement / Privacy / Copyright | 라이선스 계약 / 개인정보 / 저작권 |  |
| Reviews / Your Response | 리뷰 / 내 응답 |  |
| Sales & Analytics | 판매 및 분석 | as used in sentences; no tab-title key |
| Diagnostics | 진단 |  |
| Proceeds | 수익 | one key “Proceeds:” has 수익금 |
| Sync Recent / Full Reload | 최근 동기화 / 전체 다시 로드 |  |
| Demo Mode | 데모 모드 |  |
| Keychain | 키체인 |  |
| Yearly / Lifetime | 연간 / 평생 |  |
| AppMeta Pro / Restore Purchases | AppMeta Pro 잠금 해제 / 구입 복원 |  |

Flags:
- One thing, several words (metabuilder/Localizable.xcstrings): locale is 로캘 (keys “locale”, “locales”), 로케일 (39 strings) and 현지화 (“Locales”); storefront is 스토어프런트 (18) and 스토어프론트 (7). Use 로케일 and 스토어프런트.
- Key “Subtitle” is 부제목 while “subtitle” and most sentences say 부제. Use 부제.
- 53 strings print 이(가), 을(를) or 은(는), many in keyword warnings (e.g. “'%@' appears in multiple locales…”). Suggest putting %@ after a colon.
- English left in Korean: “Click Sales and Trends” and “Required for Sales & Analytics…” , while other strings say 판매 및 동향 / 판매 및 분석.
- Vendor number is 판매자 번호 here and 공급업체 번호 in AppMeta Pulse. Use one in both apps.
- App Store Connect's own Korean: the saved Apple pages only confirm 앱 내 구입, 스크린샷 and 키체인; the other ASC terms could not be compared.

## appmeta-pulse
Store: AppMeta Pulse: 앱 매출, AI 리뷰 답글 · subtitle: 인앱 수익·구독자·다운로드·이탈률·전환율 분석 대시보드 · keywords: 개발자,인디,1인,판매,추세,트렌드,그래프,차트,위젯,보고서,리포트,평점,별점,정산,수입,순이익,인앱결제,지표,통계,현황,실적,노출,후기,환불,성장률,답변,체험판,정기결제,인사이트
Coverage: phone and Mac app catalog 1618/1618, widgets 256/256, AppShortcuts 3/3. AppShortcuts (Siri phrases) in Korean: yes, “${applicationName}에서 오늘 매출 보여 줘”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Dashboard / Apps | 대시보드 / 앱 |  |
| Proceeds / Sales / Units | 수익금 / 매출 / 판매량 |  |
| MRR | MRR | spelled out: 월간 반복 매출 |
| Active subscribers | 활성 구독자 |  |
| Active Subscriptions / Active Trials / Trials | 활성 구독 / 활성 무료 체험 / 무료 체험 |  |
| New Subscriptions (New Subs) | 신규 구독 |  |
| Churn | 월간 이탈률 | table header “Churn /mo”: 월 이탈률 |
| Subscriptions / Subs | 구독 |  |
| By Product / By Year / By Territory | 제품별 / 연도별 / 국가 및 지역별 |  |
| Territory / Country | 국가 또는 지역 |  |
| Trends | 추세 |  |
| Year to Date | 올해 초부터 현재까지 | Ledger: 올해 누적 |
| Updates / IAPs | 업데이트 / IAP |  |
| Impressions / Product Page Views / Downloads | 노출 수 / 제품 페이지 조회 수 / 다운로드 |  |
| Conversion Rate / Funnel | 전환율 / 퍼널 | App Store 퍼널 |
| Reviews / Reply / Unanswered | 리뷰 / 답변 / 미답변 |  |
| Response Templates / Templates / Sentiment | 답변 템플릿 / 템플릿 / 감성 |  |
| AI drafts | AI 답변 초안 |  |
| AI Assistants | AI 어시스턴트 |  |
| iCloud Sync | iCloud 동기화 |  |
| Demo Mode / Sample data | 데모 모드 / 샘플 데이터 |  |
| Admin API key | ‘관리자’ 역할의 API 키 |  |
| Vendor Number | 공급업체 번호 |  |
| Show Amount | 금액 표시 |  |
| Pace / Ledger / Shape / Where It Moved | 페이스 / 장부 / 패턴 / 변동 요인 | widget names |
| Menu bar panel | 메뉴 막대 패널 | from “Desktop widgets and a menu bar panel” |
| Recent activity / Sparkline | not in the catalog | site: 최근 활동 / 스파크라인 |
| Monthly / Yearly / Lifetime | 월간 / 연간 / 평생 |  |
| Full access | 전체 이용 | “매출 및 구독 지표 전체 이용”; site: 전체 이용 권한 |
| Settings / Goals / Export | 설정 / 목표 / 내보내기 |  |

Flags:
- Vendor Number is 공급업체 번호 here and 판매자 번호 in AppMeta. Use one in both apps.
- 66 strings use 하십시오 (e.g. “Please set your Vendor Number first…”, metabuilder_phone/Localizable.xcstrings) beside softer forms. The site should not quote these sentences.
- App Store Connect's own Korean: the saved Apple pages do not show its report terms (proceeds, impressions, vendor number, Admin role), so those could not be compared.

## chessful
Store: 체스풀: 초보자 체스 훈련·기보 분석·AI 대국 · subtitle: 전술 퍼즐·실수 복기·약점 진단으로 실력 향상 · keywords: 블런더,엔진,오프닝,엔드게임,미들게임,레이팅,체크메이트,오프라인,전략,포크,계산,기물,중급,핀,문제,마스터,승률,오답,해설,실전,입문,기초,방어,공격,캐슬링,승격,최선수,악수,공부
Coverage: Chessful/Localizable 2186/2187; Lessons 3649/3649; InfoPlist 2/2 (both equal English); MoreAppsKit 5/5. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog or ${applicationName} keys in the extracted strings).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Game Review | 게임 리뷰 |  |
| Accuracy | 정확도 |  |
| Key moments | 주요 순간 | ‘Key Moments’ and next/previous buttons. 핵심 순간 is key `Moments` and the session summary |
| Best move / Brilliant | 최선수 / 명수 |  |
| Great move / Good move | 훌륭한 수 / 좋은 수 |  |
| Inaccuracy / Mistake / Blunder | 부정확 / 실수 / 블런더 |  |
| Book move | 정석 |  |
| Show best move | 최선의 수 보기 |  |
| Hint | 힌트 |  |
| Today's Training | 오늘의 훈련 |  |
| Review past mistakes | 지난 실수 복습하기 |  |
| In-game Coach / Coaching level | 게임 내 코치 / 코칭 수준 |  |
| Ask the Coach | not in the catalog | site: 코치에게 묻기 |
| Analyze All / Import / Settings | 모두 분석 / 가져오기 / 설정 |  |
| Hanging Piece / Missed Fork / Missed Pin / Endgame Error | 헹잉 피스 / 놓친 포크 / 놓친 핀 / 엔드게임 실수 |  |
| Missed Skewer / Missed Back-Rank Mate | 놓친 꼬챙이 / 백랭크 메이트를 놓침 |  |
| Train This Pattern | 이 패턴 훈련 |  |
| Tactics / Defense / Positioning / Endgame / Openings | 전술 / 방어 / 포지셔닝 / 엔드게임 / 오프닝 |  |
| Middlegame | 중반 |  |
| Mistakes / Insights | 실수 / 인사이트 |  |
| Opening Repertoire | 오프닝 레퍼토리 |  |
| Line drills | not in the catalog | site: 라인 연습 (app button: 이 라인 연습하기) |
| Engine Lines / Best line | 엔진 라인 / 최선 수순 |  |
| Weekly Comparison / Weakness Trends | 주간 비교 / 약점 추세 |  |
| Estimated Rating / Puzzle rating / Rating Over Time | 예상 레이팅 / 퍼즐 레이팅 / 레이팅 추이 |  |
| Skills / Achievements | 능력 / 업적 |  |
| Home tab (Dashboard) / Progress tab / Train / Play | 홈 / 진행 / 훈련 / 대국 |  |
| Coaching tiers: Beginner / Intermediate / Advanced | 입문자 / 중급자 / 고급자 |  |
| Opponent tiers: Novice / Casual / Expert / Master | 초보자 / 캐주얼 / 전문가 / 마스터 |  |
| Opponent names | Pebble … / 그랜드마스터 | Names stay Latin except The Grandmaster |
| Board Style | 보드 스타일 |  |
| Boards: Walnut & Maple / Green & Cream / Brown & Tan | 월넛 & 메이플 / 그린 & 크림 / 브라운 & 베이지 |  |
| Boards: Ebony & Bird's-eye Maple / Club Vinyl / Marble | 흑단 & 버즈아이 메이플 / 클럽 비닐 / 대리석 |  |
| Boards: Midnight & Gold / Park Stone / Library Leather | 미드나이트 & 골드 / 공원 석재 / 서재 가죽 |  |
| 2D piece sets: Staunton / Flat / Classic / Modern Wood / Turned Wood | 스톤턴 / 플랫 / 클래식 / 모던 우드 / 선반 가공 우드 |  |
| 3D sets: Marble & Onyx / Glass / Brass & Pewter / Toy | 대리석 & 오닉스 / 유리 / 황동 & 퓨터 / 장난감 |  |
| 3D Board / 3D Piece Style / Piece Style | 3D 보드 / 3D 기물 스타일 / 기물 스타일 |  |
| Pro (plan) | Pro | Also `Chessful Pro`; stays Latin |
| Monthly / Yearly (Annual) / Lifetime | 월간 / 연간 / 평생 | Site writes 평생 이용권 |
| free trial | %@ 무료 체험 | Button: 무료 체험 |
| Family Sharing | 가족 공유 |  |
| Restore Purchases | 구매 복원 |  |
| Universal Purchase | not in the catalog | site: 한 번 구입으로 iPhone·iPad·Mac |
| Piece / check / checkmate / stalemate | 기물 / 체크 / 체크메이트 / 스테일메이트 | Usual Korean chess terms |
| Castling / En passant / Promotion | 캐슬링 / 앙파상 / 승급 | Usual |
| Fork / Pin / Skewer / Sacrifice | 포크 / 핀 / 스큐어 / 희생 | Usual |
| Resign / Draw / Threefold repetition | 기권 / 무승부 / 3회 동형 반복 | Usual |
| Discovered check / Double check | 디스커버드 체크 / 양수 체크 | See flag |
| Zugzwang / Opposition / Gambit / Back rank | 추크츠방 / 오포지션 / 갬빗 / 백랭크 | Usual |

Flags:
- Chessful/Localizable keys `Missed a fork on move 18`, `Hung a piece on move 12`, `…move 24`: Chinese character 第 in Korean (第18수에서 포크 놓침). Use 18수에서 포크 놓침.
- 당신 in 93 strings (68 Localizable, 25 Lessons), e.g. `Your move`=당신의 차례, `You played`=당신의 수, `Your Progress Starts Here`. Use 내 차례, 내가 둔 수, or drop it.
- `Double check` / `Double checks` and lesson text (Localizable, Lessons): 양수 체크. Usual term: 더블 체크.
- `Hanging Piece`, `Hanging pieces`=헹잉 피스: misspelled (행잉, as in 행잉 폰 in Lessons) and the app also calls it 무방비 기물. Use one; 무방비 기물 reads best.
- `Brilliant`=명수: usually means a master player or a clever person. Korean players say 묘수 (chess sites also 탁월한 수).
- `Missed Skewer`=놓친 꼬챙이, everywhere else 스큐어. Use 놓친 스큐어.
- `Push Passed Pawns`=패스트 폰: typo for 패스드 폰.
- `Key Moments`=주요 순간 but `Moments` and `5 key moments to review…`=핵심 순간. Pick one.
- `%@ on %@ is undefended and attacked`: shows 은(는) to the reader; also check other 은(는) fallbacks.
- `Promotion`=승급 (most), `Promote pawn`=폰 승격, `Promotes…`=승격. Pick one (프로모션 or 승급).

## clippet
Store: Clippet: 클립보드 관리·복사 붙여넣기 · subtitle: 자주 쓰는 문구, 상용구, 링크, 이미지 저장 · keywords: (not read)
Coverage: all 892 keys have ko (app 638/638, keyboard 104/104, widgets 63/63, share 28/28, kit 26/26, Mac bridge 19/19, InfoPlist and others complete). AppShortcuts (Siri phrases) in Korean: yes, “${applicationName}에 마지막 복사본 붙여넣기”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Clip / Add Clip | 클립 / 클립 추가 |  |
| Text / Link / Image / Video | 텍스트 / 링크 / 이미지 / 비디오 | video: 동영상 in site prose |
| PDF / Audio / File / Code | PDF / 오디오 / 파일 / 코드 |  |
| Search | 검색 |  |
| Pin / Unpin / Pinned | 고정 / 고정 해제 / 고정됨 |  |
| Boards / Add to Board | 보드 / 보드에 추가 |  |
| Tags / Name | 태그 / 이름 |  |
| Smart Actions | 스마트 액션 |  |
| Open in Maps | 지도에서 열기 — %@ |  |
| Call | %@에 전화 |  |
| Add to Calendar | %@을(를) 캘린더에 추가 | site: 캘린더에 추가 |
| Add to Contacts | %@을(를) 연락처에 추가 | site: ‘연락처에 추가’ (the permission text quotes it this way) |
| Track Package | %@ 택배 추적 | Package Tracking: 택배 추적 |
| Copy Code | 코드 %@ 복사 |  |
| Copy as Plain Text / Save to Photos | 일반 텍스트로 복사 / 사진에 저장 |  |
| QR Code / Card number hidden | QR 코드 / 카드 번호 숨김 |  |
| Auto-Delete | 자동 삭제 |  |
| Keep History | 기록 보관 | Forever: 영구 |
| Types to Save | 저장할 유형 |  |
| Quick Paste | 빠른 붙여넣기 | Quick Paste Shortcut: 빠른 붙여넣기 단축키 |
| Menu Bar / Open at Login | 메뉴 막대 / 로그인 시 열기 |  |
| Accessibility (permission) | not in the catalog | site: 손쉬운 사용 (Apple's name) |
| Clippet keyboard | Clippet 키보드 | built into several strings |
| Allow Full Access | 전체 접근 허용 | in quotes in the Settings instructions |
| Paste from Other Apps / Allow | ‘다른 앱에서 붙여넣기’ / ‘허용’ |  |
| Save (keyboard button) | 저장 |  |
| Save to Clippet (share sheet) | Clippet에 저장 |  |
| Custom Actions | 사용자 설정 액션 |  |
| Translate / Reminder / Web Search | 번역 / 미리 알림 / 웹 검색 |  |
| Latest Clip / Pinned Clips (widgets) | 최신 클립 / 고정된 클립 |  |
| Quick Add / Paste Last Copy | 빠른 추가 / 마지막 복사본 붙여넣기 |  |
| Create Backup / Restore from Backup | 백업 만들기 / 백업에서 복원 |  |
| Merge / Replace | 병합 / 대체 |  |
| iCloud Sync | iCloud 동기화 |  |
| App Lock / Require Unlock | 앱 잠금 / 잠금 해제 요구 | Immediately: 즉시 |
| Redact Previews in App Switcher | 앱 전환기에서 미리보기 가리기 |  |
| Fetch Link Previews | 링크 미리보기 가져오기 |  |
| Clippet Pro | Clippet Pro |  |
| Monthly / Yearly / Lifetime | 월간 / 연간 / 평생 | sentences use 평생 이용권 |
| free trial | 무료 체험 | button: 무료 체험 시작 |
| Restore Purchases / Manage Subscription | 구입 복원 / 구독 관리 |  |
| Family Sharing | 가족 공유 |  |
| Privacy Policy / Terms of Use | 개인정보 처리방침 / 이용 약관 |  |

Flags:
- Unresolved particle fallbacks on action buttons: keys “Add %@ to Calendar” / “Add %@ to Contacts” (ClipboardKit/Sources/ClipboardKit/Resources/Localizable.xcstrings) show %@을(를). Suggest ‘캘린더에 추가: %@’ and ‘연락처에 추가: %@’.
- Same in “Delete “%@”?” and the Shortcuts summary “Save ${content} to Clippet” (을(를)). Suggest ‘삭제할까요? “%@”’ and ‘Clippet에 저장: ${content}’.

## doesitfit
Store: Does It Fit? 줄자 & 치수 측정 · subtitle: 가구와 방 크기를 카메라로 재기 · keywords: 자,길이,사이즈,인테리어,이사,자취방,소파,냉장고,거울,러그,tv,ar,lidar
Coverage: all 654 rows have ko (doesitfit/Localizable 646/646, AppShortcuts 6/6, InfoPlist 2/2). AppShortcuts (Siri phrases) in Korean: yes, “${applicationName}로 공간 측정해 줘”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Space / Thing | 공간 / 물건 |  |
| Fit Check | 크기 확인 | the “Fit checks” counter is just 확인 |
| Check | 확인 | same word as OK |
| Fits / Tight Fit / Does Not Fit | 맞음 / 빠듯함 / 안 맞음 | sentence forms: 빠듯해요, 안 맞아요 |
| Incomplete | 정보 부족 |  |
| Inspection report / Inspection log | 확인 보고서 / 확인 기록 |  |
| Minimum size / Maximum size | 최소 크기 / 최대 크기 |  |
| Safety margins / Fit Policy | 여유 공간 / 판정 기준 |  |
| Exact / Relaxed / Strict | 정확 / 넉넉함 / 엄격함 |  |
| Store Mode / Favorites | 매장 모드 / 즐겨찾기 |  |
| Width / Height / Depth | 너비 / 높이 / 깊이 |  |
| Check Against a Space | 공간에 맞는지 확인 |  |
| Find a Replacement | 교체품 찾기 | the page's “Replacement Match” is not in the catalog; site: 교체품 찾기 |
| Same Size / Close Match / Different Size | 같은 크기 / 비슷한 크기 / 다른 크기 |  |
| Mirror / Furniture / Appliance / Shelf | 거울 / 가구 / 가전 / 선반 | categories |
| TV / Rug / Storage / Wall Decor | TV / 러그 / 수납 / 벽 장식 |  |
| Custom (category) | 벽에 걸려요 | defective, see flags; site: 사용자 지정 |
| Room / Notes / Tags / Photo / Category | 방 / 메모 / 태그 / 사진 / 카테고리 |  |
| Home | 홈 |  |
| Measure with Camera / Measure as Box | 카메라로 측정 / 상자로 측정 |  |
| Snap & Measure / Measure with a Card | 촬영 후 측정 / 카드로 측정 |  |
| Measure on Photo | 사진에서 측정 |  |
| High / Medium / Low Confidence | 신뢰도 높음 / 신뢰도 보통 / 신뢰도 낮음 |  |
| See It in My Room | 내 방에서 보기 |  |
| Inches / Centimeters / Unit | 인치 / 센티미터 / 단위 |  |
| Eagly | Eagly |  |
| Pro / Monthly / Yearly | Pro / 월간 / 연간 |  |
| One-time | 1회 결제 |  |
| Lifetime Unlock | not in the catalog | site: 평생 이용권 |
| Free | 무료 |  |
| Restore Purchases / Manage Subscription | 구입 항목 복원 / 구독 관리 |  |
| Settings / Delete All Data | 설정 / 모든 데이터 삭제 |  |

Flags:
- Shifted translations (doesitfit/Localizable.xcstrings): from “Couldn't Save” to “Custom”, nine keys each show the Korean of the following string; ja is correct. “Couldn't Save” shows 거기서 물체를 찾지 못했어요…, “Couldn't find an object there…” shows the floor-or-table text, then “…floor or table under it…”, “…floor there…”, “Couldn't take the photo…”, “Couldn't tell the object apart…”, “Create a Space first…”, “Crosshair on the object…” (shows 사용자 지정). Retranslate all nine; Couldn't Save = 저장할 수 없음.
- Key “Custom” (same file) shows 벽에 걸려요 (“catches on the wall”). Suggest 사용자 지정.
- “Delete “%@”?” shows “%@”을(를) 삭제할까요? Suggest 삭제할까요? “%@”.

## earnlock
Store: EarnLock: 스크린타임 앱차단·집중 · subtitle: 걸으면 풀리는 휴대폰 잠금, 디지털 디톡스 · keywords: 폰중독,도파민,자제력,의지력,습관형성,산만함,몰입,공부집중,sns끊기,절제,자기관리,운동동기,건강습관,활동량,화면시간,번아웃,미루기,시간관리,focus,집중력,걸음수,스마트폰
Coverage: EarnScreen 632/632, LiveActivity 149/149, watch 28/28, complications 13/13, Shield 6/6, AppShortcuts 9/9, InfoPlist 3/5, watch InfoPlist 2/4 (build folders ignored). AppShortcuts (Siri phrases) in Korean: yes, “EarnLock에서 잠금 해제까지 얼마나 남았어”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Locked apps | 잠긴 앱 |  |
| Daily goal | 오늘의 목표 |  |
| Light / Standard / Challenge / Adaptive | 가볍게 / 표준 / 도전 / 적응형 |  |
| Custom target | 맞춤 목표 |  |
| Unlocked | 잠금 해제됨 |  |
| %@ until unlock | 잠금 해제까지 %@ | shield: ‘잠금 해제까지 2,026 걸음’ pattern |
| Partial unlock | 부분 잠금 해제 | also 부분 해제 |
| Emergency unlock | 비상 잠금 해제 |  |
| Shadow Week | 섀도우 위크 | also 섀도우 모드 |
| Streak / Streak shields | 연속 기록 / 연속 기록 보호막 |  |
| Rest day | 휴식일 |  |
| Milestone | 이정표 | no label for ‘milestone card’ alone; ‘다음 이정표’ |
| Insights / Day / Week / Month | 인사이트 / 일 / 주 / 개월 |  |
| Heatmap | 활동 히트맵 |  |
| Reflect | 돌아보기 |  |
| What were you hoping to find? | 무엇을 찾고 있었나요? |  |
| Boredom / Anxiety / FOMO / Habit / Other | 지루함 / 불안 / FOMO / 습관 / 기타 |  |
| Smart Schedules | 스마트 스케줄 | also 스마트 일정 |
| Work hours / Evenings / Weekends / Sleep | 근무 시간 / 저녁 / 주말 / 수면 |  |
| Blocking off | 차단 꺼짐 |  |
| Steps / Active minutes / Active calories | 걸음 수 / 운동 시간 / 활동 칼로리 |  |
| Earn it | 얻기 | button on the lock screen over an app; see Flags |
| Screen time saved | 절약한 스크린 타임 |  |
| cooldown | 쿨다운 | ‘쿨다운 건너뛰기’, ‘쿨다운 진행 중’ |
| Focus session | 집중 세션 | not on the English page |
| Open the app to catch up. | 앱을 열면 최신 상태로 업데이트됩니다. |  |
| Midnight / Ember / Mono | 미드나잇 / 엠버 / 모노 |  |
| Data & privacy | 데이터 및 개인정보 |  |
| Export my data / Delete all data | 내 데이터 내보내기 / 모든 데이터 삭제 |  |
| Premium | Premium |  |
| Monthly / Yearly / Lifetime | 월간 / 연간 / 평생 | site: 평생 이용권 |
| Family Sharing / Restore Purchases | 가족 공유 / 구입 항목 복원 | 가족 공유 from the paywall sentence ‘가족 공유 지원’ |
| Apple Health / Apple Watch app | Apple 건강 / Apple Watch 앱 |  |
| Today / History / Summary / Settings | 오늘 / 기록 / 요약 / 설정 |  |
| Summary / Streak (widgets) | EarnLock — 요약 / EarnLock — 연속 기록 | also ‘EarnLock — 쌓아온 날들’, ‘EarnLock — 기록’, ‘EarnLock — 오늘과 이번 달’ |
| Live Activity / Dynamic Island / Complications | not in the catalog | site: 실시간 현황 / Dynamic Island / 컴플리케이션 |
| Step goal | not in the catalog | site: 걸음 수 목표 |

Flags:
- `Earn it` 얻기 (EarnScreen, EarnScreenShield): “obtain (what?)”, unclear on the main shield button. Suggest 움직여서 열기.
- `Earn your way in` 입장권을 얻으세요 (EarnScreenShield): means “get an admission ticket”. Suggest 움직이면 열려요.
- `Month` 개월 (EarnScreen) in Insights Day/Week/Month counts months. Suggest 월.
- 당신 in `Your number, your rules.`, `Nothing's blocked yet…` (당신 몫이에요; EarnScreen), `Open EarnLock and pick the apps that pull you in.` (LiveActivity). Drop it.
- `Smart schedules` 스마트 일정 vs `Smart Schedules` 스마트 스케줄 (EarnScreen). Use one.
- Active minutes is 운동 시간 (label) but 활동 분 in `Free is limited to Steps…` and the HealthKit sentence (EarnScreen). Use 운동 시간.
- Shadow Week / Shadow Mode appear as 섀도우 위크 / 섀도우 모드 (EarnScreen; the English does the same).
- `Premium` stays in English while `Focus sessions are a Premium feature…` says 프리미엄 (EarnScreen).

## goful
Store: Goful 바둑 - AI 대국·복기·사활 · subtitle: 초보부터 유단자까지, 오프라인 두뇌 게임 · keywords: 바둑배우기,배우기,강좌,입문,정석,포석,기보,묘수풀이,수읽기,끝내기,보드게임,퍼즐,전략,와이파이,혼자,연습,공부,실력,급수,인공지능,분석,문제,필요없는,데이터,브레인,없이,인터넷
Coverage: Go/Localizable 3170/3170 (no InfoPlist catalog in the extract). AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog or ${applicationName} keys in the extracted strings).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Game review / Analyse the game | 대국 복기 / 대국 분석 |  |
| Accuracy / Score lead / Winning chance | 정확도 / 집 차이 / 승률 |  |
| Brilliant / Best / Good | 묘수 / 최선 / 좋은 수 | Usual |
| Inaccuracy / Mistake / Blunder | 부정확한 수 / 실수 / 대악수 |  |
| Ignored atari / Self-atari / Missed capture | 단수 무시 / 자충 단수 / 놓친 따냄 | Usual |
| Ladder misread / Life and death / Missed tesuji | 축 오독 / 사활 / 놓친 맥 |  |
| Dead group / Overplay / Slow move | 죽은 돌 / 과욕 / 느린 수 |  |
| Unneeded defense / Wrong direction | 불필요한 수비 / 잘못된 방향 |  |
| Opening mistake / Endgame loss | 포석 실수 / 끝내기 손실 |  |
| Home tab (Dashboard) / Play / Training / Analysis / Progress | 대시보드 / 대국 / 훈련 / 분석 / 성장 |  |
| Daily plan (Daily session) | 오늘의 계획 | Recap: 세션 완료 |
| Daily challenge | 오늘의 도전 |  |
| Tsumego Trail / Capture Drills / Lessons | 사활의 길 / 따내기 훈련 / 레슨 |  |
| Lesson tracks: Fundamentals / Capturing / Life & Death / Fuseki | 기초 / 따내기 / 사활 / 포석 |  |
| Lesson tracks: Joseki / Middlegame / Yose / Advanced | 정석 / 중반 / 끝내기 / 고급 |  |
| Joseki Lab / Fuseki Compass / Yose Counting | 정석 연구실 / 포석 나침반 / 끝내기 계산 |  |
| Handicap Dojo / handicap stones | 접바둑 도장 / 접바둑 돌 |  |
| Skill Assessment | 실력 평가 |  |
| Your rank / Skill radar / Weakness trends | 내 급수 / 기량 레이더 / 약점 추세 |  |
| kyu / dan | 급 / 단 |  |
| Opponent tiers (8) | 입문 / 초급 / 캐주얼 / 중급 / 클럽 기사 / 상급 / 고수 / 마스터 |  |
| Komi / Japanese rules / Chinese rules | 덤 / 일본식 / 중국식 | Scoring: 일본식 규칙 · 집, 중국식 규칙 · 면적 |
| Territory / Counting / Dead stones | 집 / 계가 / 사석 (죽은 돌) |  |
| atari / ladder / net / snapback | 단수 / 축 / 장문 / 환격 | All usual |
| ko / seki / eyes / liberties | 패 / 빅 / 눈 / 활로 | All usual |
| Pass / Undo / Resign | 패스 / 무르기 / 기권 | Result text: 흑 불계승 |
| Best move (coach) / Hint / Copy SGF | 최선의 수 / 힌트 / SGF 복사 |  |
| Board sets: Honinbo / Jade Pavilion / Hanok / Kyoto Night | 혼인보 / 비취 누각 / 한옥 / 교토의 밤 |  |
| Board sets: Glacier / Celestial / Sumi-e | 빙하 / 천체 / 스미에 |  |
| High-contrast stones | 고대비 돌 |  |
| Premium | 프리미엄 |  |
| Monthly / Yearly / Lifetime | 월간 / 연간 / 평생 |  |
| free trial | %lld일 무료 체험 | Button: 무료 체험 시작 |
| Restore purchases / Family Sharing | 구입 복원 / 가족 공유 |  |

Flags:
- mistake.type.slowMove 느린 수: literal. Go players say 완착.
- mistake.type.overplay 과욕: the usual term is 무리수.
- mistake.type.ladderMisread 축 오독: stiff; use 축 착각.
- gc.achievement.life_death_70.title 삶과 죽음: must be 사활 as elsewhere.
- onboarding.tryIt.title `Your move`=당신 차례, while game.status.yourTurn says 내 차례입니다. Use 내 차례.
- opponent.tier.advanced=상급 vs lessonTrack/level=고급; minor.
- tab.dashboard 대시보드: other chess-family apps say 홈; minor. Term check otherwise: the Go vocabulary is what Korean players use.

## gymlogger-x
Store: GymLogger X: 근력 운동 기록 · subtitle: 헬스 루틴, 헬스장 일지, 애플워치 · keywords: 운동기록,건강,타이머,다이어리,피트니스,웨이트,트레이닝,덤벨,바벨,벤치프레스,스쿼트,데드리프트,보디빌딩,홈트,근육,위젯,심박수,프로그램,gym,workout,5x5,ppl,1rm
Coverage: GymLogger ko.json 2985/2985, InfoPlist.strings 4; GymLoggerWatch ko.json 105/105; GymLoggerWidget ko.json 115/115; MoreAppsKit 5/5. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Workout / Start Workout | 운동 / 운동 시작 |  |
| Start Empty Workout | 빈 운동 시작 |  |
| Exercise | 종목 | single label and custom-exercise buttons; plural "Exercises" = 운동 in lists, 종목: in one label |
| Custom exercise | 커스텀 종목 만들기 | key "Create Custom Exercise" |
| Superset / Giant Set / Warm-up set | 슈퍼세트 / 자이언트 세트 / 워밍업 세트 |  |
| Volume / Reps / Weight / Sets | 볼륨 / 횟수 / 무게 / 세트 |  |
| Plate Calculator | 원판 계산기 |  |
| Heart Rate Rest Timer / Rest Timer | 심박수 휴식 타이머 / 휴식 타이머 |  |
| History | 기록 |  |
| Home / Progress (tabs) | 홈 / 진행 |  |
| Progress Overview | 진행 개요 |  |
| Training Programs / Programs / Templates | 트레이닝 프로그램 / 프로그램 / 템플릿 |  |
| Active Program | 활성 프로그램 |  |
| Smart Program Creator | Smart Program Creator | Latin inside ‘나에게 맞춘 Smart Program Creator’; button ‘프로그램 만들기’ |
| The Golden Six | The Golden Six |  |
| Full Body / Upper / Lower | 전신 / 상체 / 하체 | balance label 상체/하체 |
| Push / Pull / Legs; Push / Pull | 밀기 / 당기기 / 하체; 밀기 / 당기기 |  |
| Arnold Split / Bro Split | 아놀드 스플릿 / 브로 스플릿 |  |
| Front / Back | 전면 / 후면 | one imbalance key uses 앞/뒤 |
| Linear / Undulating / Block / Wave (periodization = 주기화) | 선형 / 비선형 (DUP) / 블록 / 웨이브 |  |
| Deload | 디로드 |  |
| Regenerate / Customize a copy | 다시 생성 / 복사본 맞춤 설정 |  |
| Weekly Summary | 주간 요약 |  |
| Insights | 인사이트 |  |
| Next Move | 다음 단계 |  |
| Readiness | 준비도 |  |
| Training Load Ratio | 트레이닝 부하 비율 |  |
| Muscle Balance / Muscle Heatmap | 근육 밸런스 / 근육 히트맵 |  |
| Recovery / Fatigue | 회복 / 피로 |  |
| In recovery debt | 회복 부채 상태 |  |
| Set Volume | 세트 볼륨 |  |
| Strength Progress | 근력 진척 |  |
| Rep-Max Table | RM 표 |  |
| Overload Score | 과부하 점수 |  |
| Plateau / Plateau Predicted / Watching | 정체 / 정체 예상 / 모니터링 중 | ‘정체기 감지됨’ in onboarding |
| Estimated 1RM | 추정 1RM |  |
| Personal records | 개인 기록 | badges say PR |
| Workout Complete | 운동 완료 |  |
| Coach Verdict | 코치 평가 |  |
| Adherence | 준수율 | key analytics_adherence says 꾸준함 |
| End of Program Report | 프로그램 종료 리포트 |  |
| Import | 가져오기 |  |
| Training Grid / Muscle Map / Today / Lift Ladder / Record | 트레이닝 그리드 / 근육 맵 / 오늘 / 기록 계단 / 개인 기록 | widgets |
| Live Activities | not in the catalog | site: 실시간 현황 |
| Theme | 테마 | "8 color themes": site 색상 테마 |
| Apple Health | 건강 | sentences say 건강 앱 |
| iCloud sync | iCloud 동기화 |  |
| Pro | Pro | badge PRO; GymLogger X Pro |
| Monthly / Yearly / Lifetime | 월간 / 연간 / 평생 |  |
| Free / Restore Purchases | 무료 / 구매 복원 |  |
| Family Sharing | 가족 공유 포함 | paywall line "Includes Family Sharing" |

Flags:
- One thing, two words: "exercise" is 종목 (key exercise, exercises_label, custom-exercise buttons) but "Exercises" is 운동 (key exercises), the same word as Workout; import screens add 운동 동작 (import_program_col_exercise). Use 종목 for exercise, 운동 for workout.
- 당신 in onboarding.smart_programs.title (‘당신의 코치. 당신의 프로그램.’), paywall_feature_patterns, prs_subtitle. Suggest ‘내 코치, 내 프로그램’, ‘정체기가 오기 전에 발견하세요’, ‘나의 근력 성과’.
- Adherence is 준수율 (adherence) and 꾸준함 (analytics_adherence).
- onboarding_health_intro calls the app "GymLogger", without the X.
- analytics_plateau_predicted_message and similar show ‘%@이(가)’, ‘%@을(를)’ to users (about a dozen strings).

## liftlog
Store: LiftLog: 헬스 운동 기록 & 루틴 · subtitle: 웨이트 트레이닝, 헬스장, 피트니스 · keywords: 운동기록,타이머,근력,근육,덤벨,바벨,스쿼트,벤치프레스,데드리프트,초보자,홈트,보디빌딩,일지,다이어리,분할,프로그램,gym,workout,5x5,ppl,1rm,운동일지,계획
Coverage: CoreLift Localizable 1026/1029, AppShortcuts 6/6, InfoPlist 2/4; LiftLogWidgets 137/137. AppShortcuts (Siri phrases) in Korean: yes, e.g. ‘${applicationName}에서 다음 운동 시작’.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Start Workout / Start Empty Workout | 운동 시작 / 빈 운동 시작 |  |
| Repeat Last / Home | 마지막 반복 / 홈 |  |
| Workout / Exercises | 운동 / 운동 | same word for both |
| Custom exercise | 사용자 지정 운동 |  |
| Sets / Reps / Weight | 세트 / 횟수 / 무게 | lowercase "reps" = 회; lowercase "sets" key = ‘ 세트’ |
| Warm-up set | 웜업 세트 | buttons ‘워밍업 추가’ |
| Timed set | 타이머 세트 | "Timed" alone = 시간 |
| Superset / Giant set | 슈퍼세트 / 자이언트 세트 |  |
| Rest timer / Rest complete / Skip | 휴식 타이머 / 휴식 완료 / 건너뛰기 |  |
| Browse Templates / Templates | 템플릿 보기 / 템플릿 |  |
| Programs | 프로그램 |  |
| Use This Program / Active Program | 이 프로그램 사용 / 활성 프로그램 |  |
| Next Session / Start | 다음 운동 / 시작 |  |
| Strength / Hypertrophy / General | 근력 / 비대 / 일반 |  |
| Beginner / Intermediate / Advanced | 초보자 / 중급 / 고급 |  |
| Progression | 프로그레션 |  |
| Progression review | not in the catalog | site: 프로그레션 리뷰 |
| Double progression / Linear / % of training max / RPE / RIR | 더블 프로그레션 / 리니어 / 트레이닝 맥스의 % / RPE / RIR |  |
| Progressed / Hold / Missed / Deload | 진전 / 유지 / 미달성 / 디로드 |  |
| Personal Bests / PR / Rep PRs | 개인 기록 / PR / 반복 횟수 기록 |  |
| Best Set / Best Volume | 최고 세트 / 최고 볼륨 |  |
| Save image / Workout Complete | 이미지 저장 / 운동 완료 |  |
| Duration / Volume / How To | 시간 / 볼륨 / 방법 |  |
| History / Progress | 기록 / 진행 상황 |  |
| Muscle Coverage / Activity | 근육 커버리지 / 활동 |  |
| Estimated 1RM / Est. 1RM / Avg RPE | 예상 1RM / 예상 1RM / 평균 RPE |  |
| Adaptive (recommended) / Brzycki / Epley | 적응형(권장) / Brzycki / Epley |  |
| Bodyweight & Measurements | 체중 및 신체 치수 | equipment "Bodyweight" = 맨몸 |
| Streak / Training Grid | 연속 기록 / 운동 그리드 |  |
| This week / This month | 이번 주 / 이번 달 |  |
| Plate Calculator | 플레이트 계산기 |  |
| Exercise language | 운동 언어 |  |
| Export Data (CSV) / (JSON) | 데이터 내보내기 (CSV) / 데이터 내보내기 (JSON) |  |
| Import Backup | 백업 가져오기 |  |
| Restore / Recently Deleted | 복원 / 최근 삭제 항목 |  |
| Apple Health | Apple 건강 |  |
| Settings | 설정 |  |
| Free trial | 무료 체험 |  |
| Tiers: Fair / Good / Generous / Patron | 기본 / 표준 / 후원 / 패트런 |  |
| One-time purchase | 1회 구매 |  |
| Our pick | not in the catalog | site: 추천 |
| Family Sharing / Restore Purchases | 가족 공유 / 구매 복원 |  |

Flags:
- Tier names: ‘후원’ is used for both "Generous" and "Support", so the tier reads like a button, and ‘패트런’ is a bare transliteration. Suggest 넉넉히 and 서포터 (keys Generous, Patron, CoreLift Localizable).
- Warm-up is spelled two ways: 웜업 (Mark as warm-up, Warm-up set %lld) and 워밍업 (Add Warmup, Timed warm-up set %lld). Use 워밍업.
- Built-in program day names stay in English (e.g. "BLS — Arms", "Glute & Lower — Lower Day 2", "5/3/1 Beginners — Day 1 (Squat / Bench)", over 40 strings). Keep method names, translate the body part and Day.
- 당신 in "What's it worth to you?" (‘당신에게 얼마의 가치일까요?’). Suggest ‘얼마면 적당할까요?’.
- ‘%@은(는)’ shows to users in several strings (exercise delete warnings).
- "Put these plates on each side" says 원판 while the title is 플레이트 계산기. Minor.

## mediakit
Store: MediaKit: 동영상·사진 압축 및 변환 · subtitle: PDF·오디오·ZIP 해제·용량 줄이기 · keywords: 변환기,컨버터,이미지,파일,음악,mp3,mp4,heic,jpg,png,gif,webp,mov,mkv,rar,병합,합치기,자르기,크기조정,리사이즈,문자인식,ocr,일괄,자막,압축풀기
Coverage: Localizable 2610/2610, AppShortcuts 6/6, share extension 13/13, MoreAppsKit 5/5, InfoPlist 23/26 (the 3 empty are app names and copyright). AppShortcuts (Siri phrases) in Korean: yes, “${applicationName}에서 동영상 압축”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Video Compress / Image Compress | 동영상 압축 / 이미지 압축 | keys Compress Video / Compress Image |
| Image Resize | 크기 조정 | key Resize; no “Image Resize” label. site: 이미지 크기 조정 |
| Audio Convert | 변환 | no tool-name label. site: 오디오 변환 |
| PDF Compress | 압축 | no tool-name label. site: PDF 압축 |
| Video / Audio / Image / PDF | 비디오 / 오디오 / 이미지 / PDF | category names |
| Archive / Ebook | 압축파일 / 전자책 | InfoPlist has 아카이브 |
| Home / Library / Queue / Settings | 홈 / 라이브러리 / 대기열 / 설정 |  |
| Recipes / Make It Fit | 레시피 / 크기에 맞추기 |  |
| Auto Subtitle | 자동 자막 |  |
| Compare Takes | 테이크 비교 |  |
| Smart Duplicate Finder / Find Duplicates | 스마트 중복 찾기 / 중복 찾기 |  |
| Folder Automation | 폴더 자동화 | watched folder: 감시 폴더 |
| Try-It sample | 체험용 샘플 | “Try-It sample ready”: 체험용 샘플 준비 완료 |
| Run / Add files / All Tools | 실행 / 파일 추가 / 모든 도구 |  |
| Categories | 카테고리 |  |
| Batch processing | 일괄 처리 |  |
| Convert / Compress / Split | 변환 / 압축 / 분할 |  |
| Merge | 병합 | error messages say 결합 |
| Trim / Crop | 자르기(시간) / 자르기 |  |
| Stabilize / Color Grade / Normalize | 안정화 / 컬러 그레이딩 / 노멀라이즈 |  |
| Burn in | 입히기 |  |
| Transcribe / Ringtone | 받아쓰기 / 벨소리 |  |
| Extract audio / Denoise | 오디오 추출 / 노이즈 제거 |  |
| Strip Metadata / Remove BG | 메타데이터 제거 / 배경 제거 |  |
| OCR / Smart Crop / Collage / GIF Maker | OCR / 스마트 크롭 / 콜라주 / GIF 메이커 |  |
| Sign / Redact / Encrypt / Watermark | 서명 / 블랙아웃 / 암호화 / 워터마크 |  |
| Page Numbers / Header/Footer | 페이지 번호 / 머리글/바닥글 |  |
| Reorder Pages / Flatten Form Fields | 페이지 순서 변경 / 폼 필드 병합 |  |
| EPUB Metadata / Create ZIP / Extract | EPUB 메타데이터 / ZIP 만들기 / 추출 |  |
| Saved %@ / Before / After | %@ 절약 / 이전 / 이후 |  |
| Save to Photos | 사진에 저장 |  |
| Unlimited exports | 무제한 내보내기 |  |
| Pro / MediaKit Pro / MediaKit Free | Pro / MediaKit Pro / MediaKit Free |  |
| Monthly / Annual / Lifetime | 월간 / 연간 / 평생 | button: 평생 이용권 구매 |
| Free (tool badge) | 무료 | key tool.badge.free; key “Free” is 자유 |
| free trial | %@ 무료 체험 |  |
| Restore Purchases | 구매 복원 |  |
| Family Sharing | 가족 공유 지원 | key “Works with Family Sharing” |

Flags:
- Flatten is translated 병합, the same word as Merge: keys “Flatten Form Fields” (폼 필드 병합), “Flattening %@...” and the no-form-fields warning (MediaKit/Localizable.xcstrings). Suggest 평탄화, which other keys already use.
- 86 strings print 이(가), 을(를), 은(는) or (으)로, many in error messages (e.g. “'%@' couldn't be opened…”). Suggest recasting as “파일을 열 수 없습니다: %@”.
- Key “Free” reads 자유 (MediaKit/Localizable.xcstrings): right for a free crop ratio; check that no price or plan label uses this key.
- Archive is 압축파일 in Localizable and 아카이브 in InfoPlist; 압축파일 should be 압축 파일.

## millrace
Store: Millrace 숫자 퍼즐·두뇌 게임 · subtitle: 해법이 검증된 64단계, 입구 하나, 이동 제한 · keywords: (not read)
Coverage: thegame/Localizable 338/338. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog or ${applicationName} keys in the extracted strings).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Campaign | 캠페인 |  |
| Level | 레벨 %lld |  |
| Chapters: Warm-up / Tactics / Pressure | 몸풀기 / 전술 / 압박 |  |
| Chapters: Precision / Deep Water / Mastery | 정밀 / 깊은 물 / 숙련 |  |
| Freeplay | 자유 모드 |  |
| Daily Challenge | 데일리 챌린지 | A second key `Daily challenge` says 일일 챌린지 |
| Hint | 힌트 |  |
| Undo / Undo bundles | 되돌리기 / 되돌리기 10회 · 50회 · 200회 | No “bundle” label; site: 되돌리기 묶음 |
| Coaching notes | 코치 메모 |  |
| move limit / Out of moves | 이동 제한 / 남은 수 없음 |  |
| target cell | 목표 칸 |  |
| tile / arriving | 타일 / 도착 |  |
| Retry / Continue / Stats | 다시 시도 / 이어하기 / 통계 |  |
| Current Streak / Streak Rewards | 현재 연속 기록 / 연속 출석 보상 |  |
| Best Score / Best Tile | 최고 점수 / 최고 타일 |  |
| Leaderboards / Achievements | 리더보드 / 도전 과제 |  |
| Themes / Camera angle / Tilt | 테마 / 카메라 각도 / 기울임 |  |
| Designer Pack 1 / 2 | 디자이너 팩 1 / 디자이너 팩 2 |  |
| Summer Pack / Winter Pack | 여름 팩 / 겨울 팩 |  |
| Complete Collection | 전체 컬렉션 |  |
| Theme packs | not in the catalog | site: 테마 팩 |
| Theme names (Classic, Studio Clay, Paper & Ink, Sakura Pastel, Amber, Heartwood, Concrete Studio, Sunset Dunes, Glacier Ice, Brushed Metal, Midnight Neon, Lido, Riviera, Agrumi, Hygge Hearth, Aurora Drift, Evergreen Noël) | not in the catalog | site: keep Latin names |
| Sound Effects / Music / Haptics | 효과음 / 음악 / 햅틱 |  |
| On-screen move buttons / Automatic | 화면 이동 버튼 / 자동 |  |
| Restore Purchases / Settings | 구매 복원 / 설정 |  |

Flags:
- Particle errors (thegame/Localizable): `Help shape Millrace`=Millrace을, two `Millrace is made by…`=Millrace은, `What would make Millrace better…`=Millrace이. Must be Millrace를 / 는 / 가.
- `Daily challenge`=일일 챌린지 vs `Daily Challenge`, `Dailies Played`=데일리 챌린지. Use 데일리 챌린지.
- `Millrace is made by one independent developer…` (two keys): 한 명의 독립 개발자 (mirrors English; owner's rule for site copy is never to say this). `Tell me what felt off…` uses 저에게.
- `Your default board — always yours.`=언제나 당신의 것: drop 당신 (언제나 내 것).
- Theme names have no catalog entries, so they show in English.

## mockly
Store: Mockly: 앱스토어 스크린샷·목업 제작 · subtitle: 3D 기기 프레임, 50개 언어 번역 · keywords: 현지화,생성기,디자인,마케팅,업로드,아이폰,mockup,screenshot,store,ai,aso,maker
Coverage: AppScreenMaker/Localizable 582/583 (the one without ko is an empty key), InfoPlist 4/4. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Artboard / Preset | 아트보드 / 프리셋 |  |
| Page / Add Page / Duplicate Page | 페이지 / 페이지 추가 / 페이지 복제 |  |
| Devices / Images / Background / Text | 기기 / 이미지 / 배경 / 텍스트 |  |
| Add Device / Add Text / Add Image | 기기 추가 / 텍스트 추가 / 이미지 추가 |  |
| Localizations | 현지화 |  |
| Add Language | 언어 추가 |  |
| Source Language | 원본 언어 |  |
| Link to source language / Unlink from source language | 원본 언어에 연결 / 원본 언어와 연결 해제 |  |
| AI Translate | AI로 번역 |  |
| Do not translate | 번역 안 함 |  |
| Export CSV / Import CSV | CSV 내보내기 / CSV 가져오기 |  |
| Copy Style | 스타일 복사 |  |
| Upload to App Store Connect | App Store Connect에 업로드 |  |
| Display Type | 디스플레이 유형 | some messages say 표시 유형 |
| Save Images | 이미지 저장 |  |
| Export | 내보내기 |  |
| Current Language / All Languages | 현재 언어 / 모든 언어 |  |
| Realistic / Clay / UI Only | 사실적 / 클레이 / UI만 |  |
| Perspective / Orthographic | 원근 / 직교 |  |
| Lighting / Camera | 조명 / 카메라 |  |
| Device Overflow | 기기 오버플로 |  |
| Rotation / Scale | 회전 / 크기 |  |
| Offset X / Offset Y | X 오프셋 / Y 오프셋 |  |
| Font / Bundled Fonts | 글꼴 / 기본 포함 서체 |  |
| Stroke Color / Stroke Width | 윤곽선 색상 / 윤곽선 두께 |  |
| Shadow / Corner Radius / Gradient | 그림자 / 모서리 반경 / 그라디언트 |  |
| Built-in Backgrounds | 기본 제공 배경 |  |
| Panoramic images | 파노라마 이미지 | inside the sentence “파노라마 이미지는 한 페이지에서 다음 페이지로 이어집니다.” |
| Link a folder of images / Unlink Folder | 이미지 폴더 연결 / 폴더 연결 해제 |  |
| Fill from Folders | 폴더에서 채우기 |  |
| API Key / Key ID / Issuer ID / Private Key | API 키 / 키 ID / 발급자 ID / 개인 키 |  |
| Keychain | 키체인 |  |
| Restore Purchases | 구매 복원 | Apple writes 구입 |

Flags:
- Particle fallbacks in 5 messages, e.g. “%@ has no key, so translations use %@.” shows %2$@을(를) (AppScreenMaker/Resources/Localizable.xcstrings). Suggest “%1$@ 키가 없어 %2$@ 번역을 사용합니다.”
- One thing, two names: “Display Type” is 디스플레이 유형 as a label but 표시 유형 in the upload and unknown-artboard messages (same file). Use 디스플레이 유형.

## observa
Store: Observa: HRV·스트레스·수면·회복점수 · subtitle: 심박변이도·심박수·컨디션 관리 · keywords: 수면분석,수면측정,수면기록,수면점수,스트레스측정,스트레스지수,애플워치,심전도,혈압기록,혈압,혈당,만보기,걸음수,건강관리,맥박,자율신경,준비도,피로도,번아웃,신체나이,훈련부하
Coverage: HealthLogger Localizable 6874/6874, AppShortcuts 15/15, InfoPlist 5/5; ObservaWatch Localizable 500/500, InfoPlist 5/5; ObservaWidgets 414/414; MoreAppsKit 5/5. AppShortcuts (Siri phrases) in Korean: yes, e.g. ‘${applicationName} 기준으로 오늘 훈련해도 될까?’.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Readiness | 준비도 |  |
| Readiness score | 준비도 점수 |  |
| Sleep Score | 수면 점수 |  |
| Sleep debt | 수면 부채 | lowest band "Slight Debt" = 경미한 부채 |
| Sleep goal | 수면 목표 |  |
| Sleep Quality | 수면 품질 |  |
| Sleep Consistency | 수면 일관성 |  |
| Sleep Stages | 수면 단계 |  |
| Deep / REM / Core / Awake | 깊은 / REM / 코어 / 깨어 있음 |  |
| Adjust Sleep | 수면 조정 |  |
| Sleep Source | 수면 데이터 출처 |  |
| Bedtime Reminders | 취침 알림 |  |
| HRV / Heart Rate Variability | HRV / 심박 변이도 |  |
| Advanced HRV | 고급 HRV |  |
| Resting heart rate | 안정 시 심박수 | app metric names; widget titles and short labels 안정시 심박수; one "Resting HR" key 안정 시 심박 |
| Walking heart rate / Heart rate recovery | 보행 심박수 / 심박수 회복 |  |
| Heart Rate Zones | 심박수 구간 |  |
| Cardio Fitness | 심폐 체력 | app screens; widgets 심폐 지구력 |
| VO₂ max | VO₂ Max | one metric label 최대 산소 섭취량 |
| Blood oxygen / Respiratory rate | 혈중 산소 / 호흡수 |  |
| Stress | 스트레스 |  |
| Training load | 훈련 부하 |  |
| Today's Plan | 오늘의 플랜 |  |
| Why this score? | 이 점수의 이유 |  |
| Building your baseline | 기준선 구축 중 |  |
| Should I train today? | 오늘 훈련해도 될까요? |  |
| Push / Maintain / Recover / Rest | 고강도 / 유지 / 회복하기 / 휴식 | one suggestion key uses 회복 for Recover |
| Ready / Moderate / Low | 준비됨 / 보통 / 낮음 | readiness_* keys; a correlation key uses 중간 for Moderate |
| Stress Low / Moderate / High | 낮음 / 보통 / 높음 |  |
| Recovery (tab / domain) | 회복 |  |
| Today / Sleep / Heart | 오늘 / 수면 / 심장 |  |
| Activity / Body / Workouts / Nutrition | 활동 / 신체 / 운동 / 영양 |  |
| Patterns | 패턴 |  |
| Feels accurate / Doesn't apply | 정확함 / 해당 없음 |  |
| Why am I seeing this? | 왜 이것이 표시되나요? |  |
| Daily coaching note | 일일 코칭 노트 |  |
| Morning check-in | 아침 체크인 |  |
| Functional Age | 기능 나이 |  |
| Trends & Analysis | 추세 및 분석 |  |
| Effort Score | 노력 점수 |  |
| Training Status | 훈련 상태 |  |
| Load Trends | 운동 부하 추세 | key "Workout Load Trends"; no bare "Load Trends" |
| Monotony & Strain | 단조성 및 부담 |  |
| Personal Records | 개인 기록 |  |
| Workout Replay | 운동 리플레이 |  |
| Start Workout | 운동 시작 | Watch |
| Workout report | 운동 보고서 | ‘운동 보고서 공유’ |
| Your Chronotype | 크로노타입 |  |
| Intermediate chronotype | 중간형 크로노타입 |  |
| %@ confidence | %@ 신뢰도 |  |
| Water / Log water | 수분 / 물 기록 |  |
| Symptom | 증상 |  |
| Body Measurements | 신체 측정 |  |
| Cycle Context | 주기 맥락 |  |
| ECG | ECG |  |
| Widgets: Focus / Trend / Stack / Grid / Breakdown / Insight | 포커스 / 추세 / 스택 / 그리드 / 분석 / 인사이트 | widget gallery titles |
| Full-page widgets: Today / Folio / Last 14 days / Trend | 오늘 / 폴리오 / 최근 14일 / 추세 |  |
| Privacy & Permissions | 개인정보 보호 및 권한 |  |
| Restore Purchases | 구매 복원 |  |
| Restore from Backup | 백업에서 복원 |  |
| Delete All Data | 모든 데이터 삭제 |  |
| Settings | 설정 |  |
| Free | 무료 |  |
| Premium | 프리미엄 | many sentences keep "Premium" in Latin |
| Monthly | 월간 |  |
| Yearly (Best Value) | 연간 (최고 가치) | plain Yearly = 연간 |
| Lifetime | 평생 |  |

Flags:
- 당신 in 30 strings (HealthLogger and widget catalogs), e.g. widget.archetype.focus.desc, widget.desc.smartInsight, onboarding_hk_subheadline, functional_age_explain_older/same/younger, "Top %@ of your nights" (‘당신의 밤 상위 %@’). Reads as machine translation; drop the pronoun or use 내.
- Cardio Fitness has two names: 심폐 지구력 (widget.metric.vo2Max.name) and 심폐 체력 (HealthLogger "Cardio Fitness", functional_age_metric_vo2max). Use 심폐 체력 everywhere.
- Resting heart rate spelled 안정시 (widget.title.restingHR, widget.factor.rhr, ObservaWatch and ObservaWidgets) and 안정 시 (widget.metric.restingHR.name, contributor_resting_hr). Use 안정 시 심박수.
- "Premium" and 프리미엄 are mixed inside one app (about 34 vs 35 distinct strings; "Premium guidance uses your own history…" = ‘Premium 안내는…’). Use 프리미엄 throughout.
- functional_age_title ‘기능 나이’ reads like the age of a feature; suggest 신체 기능 나이.
- "Yearly (Best Value)" = ‘연간 (최고 가치)’ is translationese; suggest 연간 (가장 저렴) or 연간 (추천).
- Unfilled particle choices such as ‘%@이(가) 준비도 점수를…’ and ‘%@와(과) %@’ show to users (about two dozen strings, HealthLogger Localizable).

## onehander
Store: OneHander: 동영상 브라우저 & 플레이어 · subtitle: 한 손 조작, 전체 화면과 백그라운드 재생 · keywords: 영상,인터넷,웹,비디오,광고,차단,광고차단,전체화면,한손,웹브라우저,browser,video,player,web,adblock,엄지,탭,가로모드,앱,웹서핑,영상재생,시청
Coverage: all 144 keys have ko (OneHander/Resources 143/143, OpenInOneHander 1/1). AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Scrubber | 재생 바 | the tick “tape” is 눈금 |
| Scrubber Speed | 재생 바 이동 속도 |  |
| Fine / Normal / Fast | 정밀 / 보통 / 빠름 |  |
| Clear view | 깔끔하게 보기 |  |
| Controls (button) | 컨트롤 |  |
| Back / Forward | 뒤로 / 앞으로 |  |
| Back 10 seconds / Forward 10 seconds | 10초 뒤로 건너뛰기 / 10초 앞으로 건너뛰기 |  |
| Play / Pause | 재생 / 일시 정지 |  |
| Mute / Unmute | 소리 끔 / 소리 켬 |  |
| Fit video to screen | 동영상 전체 표시 |  |
| Fill screen | 화면 채우기 |  |
| Fill Screen in Landscape | 가로 모드에서 화면 채우기 |  |
| Exit fullscreen | 전체 화면 종료 |  |
| Tabs / Open tabs / New Tab | 탭 / 열린 탭 / 새로운 탭 | 탭 appears inside sentences (‘뒤로’와 ‘탭’) |
| Reload | 다시 로드 |  |
| Try again | 다시 시도 |  |
| Share Page | 페이지 공유 |  |
| One-Hand Side | 한 손 조작 위치 |  |
| Left / Right | 왼쪽 / 오른쪽 |  |
| Your hand | 사용하는 손 |  |
| Switch hands | 손 바꾸기 |  |
| Portrait Controls | 세로 모드 버튼 위치 |  |
| Open Videos in Player | 플레이어에서 동영상 열기 |  |
| Keep Playing in Background | 백그라운드에서 계속 재생 |  |
| Reopen Tabs at Launch | 실행 시 탭 다시 열기 |  |
| Clear Website Data | 웹사이트 데이터 지우기 |  |
| Search Engine | 검색 엔진 |  |
| Block Ads and Trackers | 광고 및 추적기 차단 |  |
| No ads / No tracking / No account | 광고 없음 / 추적 없음 / 계정 불필요 |  |
| Safari extension / Share sheet | Safari 확장 프로그램 / 공유 시트 | in the app, not yet on the English page |
| Settings | 설정 |  |

Flags:
- No defective Korean label found in either catalog.
- Not a string fault: the English page (_apps/onehander.md) says version 1.0 with an English-only interface, but the Korean store lists 1.3.7 with Korean among many languages, and the app has a Safari extension the page lacks. Update the page before translating it.

## pawza
Store: Pawza: 반려동물 건강수첩·예방접종·진료기록 · subtitle: 강아지 고양이 투약·구충·체중·동물병원 알림 · keywords: 백신,접종,펫케어,애견,반려견,반려묘,건강관리,기록,병원,심장사상충,예방약,몸무게,약,다견,다묘,노견,노묘,토끼,중성화,건강검진,스캔,수의사,일기,다이어리,미용,산책,수첩,펫
Coverage: PetCare Localizable 1354/1355, AppShortcuts 4/4, InfoPlist 2/4. AppShortcuts (Siri phrases) in Korean: yes, e.g. ‘${applicationName}에서 ${pet}의 케어 기록해 줘’.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| My Pets / Pets | 내 반려동물 / 반려동물 |  |
| The pack | 우리 무리 | widget |
| Up next / Next due | 다음 일정 / 다음 기한 |  |
| Today / Health / Settings | 오늘 / 건강 / 설정 |  |
| Care log / Log care | 돌봄 기록 / 돌봄 기록 |  |
| Quick log / Quick actions | 빠른 기록 / 빠른 작업 |  |
| Record / Records | 기록 / 기록 |  |
| Food / Water / Walk / Toilet / Mood | 사료 / 물 / 산책 / 배변 / 기분 |  |
| Given / Fed | 투약 완료 / 급여 완료 | notification buttons |
| Snooze 1 hour / Mark Done | 1시간 미루기 / 완료로 표시 |  |
| Care streak | 케어 스트릭 |  |
| Medications / Vaccines | 약 / 백신 |  |
| Vaccination / Vaccinations | 예방접종 |  |
| Booster | 추가 접종 |  |
| Lot number | 로트 번호 |  |
| Feeding / Grooming / Vet visit / Custom | 급여 / 그루밍 / 동물병원 방문 / 사용자 지정 |  |
| Reminders / Reminder | 미리 알림 / 알림 |  |
| Time-sensitive | 긴급 |  |
| Track supply / Refill %@ | 재고 관리 / %@ 보충하기 |  |
| Weight / Weight alerts | 체중 / 체중 알림 |  |
| Symptoms / Severity / Diagnosis | 증상 / 심각도 / 진단 |  |
| Diet / Allergies | 식단 / 알레르기 |  |
| Photos / Compare Photos | 사진 / 사진 비교 |  |
| Photo auto-sorting | 사진이 알아서 분류돼요 | feature headline; no noun label, site: 사진 자동 분류 |
| Milestone | 특별한 순간 |  |
| Scan / Review / Import | 스캔 / 검토 / 가져오기 |  |
| Import past records | 과거 기록 가져오기 |  |
| Vet Visit PDF | 동물병원 방문 PDF |  |
| Since last vet visit | 지난 동물병원 방문 이후 |  |
| What to discuss | 논의할 사항 |  |
| Emergency Card | 응급 카드 |  |
| Lost Pet Kit | 실종 대비 키트 |  |
| Sitter Pack | 펫시터 안내서 |  |
| ID Tag QR Codes | 인식표 QR 코드 |  |
| Vet / Clinic | 수의사 / 병원 |  |
| Microchip / Insurance | 마이크로칩 / 보험 |  |
| Vaccination certificate | 예방접종 증명서 |  |
| Lab Result / Prescription / Invoice / Discharge notes | 검사 결과 / 처방전 / 청구서 / 퇴원 메모 |  |
| Export / Full backup (JSON) | 내보내기 / 전체 백업 (JSON) |  |
| Archived | 보관됨 |  |
| Pawza Pro / Free | Pawza Pro / 무료 |  |
| Monthly / Yearly / Lifetime | 매월 / 매년 / 평생 |  |
| Restore Purchases | 구입 복원 |  |
| Family Sharing | not in the catalog | site: 가족 공유 |

Flags:
- "Reminders" is 미리 알림 (key Reminders and 11 distinct strings), Apple's name for its own Reminders app, while "Reminder" and notifications say 알림. A reader may think Pawza writes to Apple's app. Use 알림 (PetCare Localizable).
- Care is 돌봄 in Care log / Log care (‘돌봄 기록’) but 케어 in Care streak (‘케어 스트릭’) and the Siri phrases. ‘스트릭’ is unfamiliar; suggest 연속 돌봄 기록.
- "The pack" = ‘우리 무리’ sounds like a herd of animals in the wild; suggest 우리 아이들.
- 당신 in "PDF, CSV, or JSON. Your data, always yours." (‘데이터는 언제나 당신의 것’). Suggest ‘내 데이터는 언제나 내 것’.
- ‘%@은(는) Pro 기능이에요’, ‘%@이(가)…’ show unfilled particles (about 20 strings).
- A vet "Invoice" is ‘청구서’; Korean clinics give 진료비 영수증. Minor.

## rightsplit
Store: RightSplit: 더치페이 계산기·모임 정산 · subtitle: 영수증 스캔, 팁 계산, 여행·회식 N빵 · keywords: 엔빵,총무,회비,술자리,술값,친구,룸메이트,월세,공과금,관리비,분담,나누기,외식,식비,경비,비용,카페,점심,저녁,데이트,그룹,1/n,송년회,동호회,여행경비,회식비,공평
Coverage: splitit 523/523, splititWidgets 378/378, SplititKit 65/65, splititShare 4/4, InfoPlist 5/5, MoreAppsKit 5/5. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Scan receipt | 영수증 스캔 |  |
| Enter Items Manually | 항목 수동 입력 |  |
| Split by items | 항목별 분할 |  |
| Equal splits & tip | 균등 분할 & 팁 |  |
| Shared dishes / Shared items | 공유 요리 / 공유 항목 |  |
| Round fairly | 공정하게 반올림 |  |
| Adjust amounts | 금액 조정 |  |
| Tip / Tax / Subtotal | 팁 / 세금 / 소계 |  |
| Items | not in the catalog | no standalone label; site: 항목 |
| People / Total | 인원 / 합계 |  |
| New split | 새 분할 |  |
| Send Payment Requests | 결제 요청 보내기 |  |
| Payment reminder | 결제 알림 |  |
| Pay-Me Card | Pay-Me 카드 |  |
| Pay Me | 결제하기 | widget and app; see Flags |
| Primary (payment method) | 기본 |  |
| Mark as paid | 결제 완료로 표시 |  |
| Paid | 지불 | app; widgets 완료, stamp ‘PAID’ 완납 |
| Paid by | 결제자 |  |
| From | 보내는 사람 |  |
| Spaces | 스페이스 |  |
| New space / Edit space | 새 스페이스 / 스페이스 편집 |  |
| Settle Up | 정산하기 | widget |
| Waiting On | 입금 대기 | widget |
| Balance / Expense | 잔액 / 지출 |  |
| Trip / Household | 여행 / 가정 | space types |
| Shared subscriptions | 구독 | the space type is just ‘Subscriptions’ |
| Home currency | 기본 통화 |  |
| Export CSV / Export PDF | CSV 내보내기 / PDF 내보내기 |  |
| Pocket Split | 포켓 분할 | widget |
| Split Stats / Last split / Recent Splits | 분할 통계 / 마지막 정산 / 최근 정산 | widgets |
| History / Templates | 기록 / 템플릿 |  |
| Save as template / Run template | 템플릿으로 저장 / 템플릿 실행 |  |
| Choose from Gallery | 갤러리에서 선택 |  |
| Receipt Language | 영수증 언어 |  |
| Options | 옵션 |  |
| Remember people | 사람 기억하기 |  |
| Show on widgets | 위젯에 표시 |  |
| Pro+ | Pro+ |  |
| Pro+ Yearly / Pro+ Lifetime | Pro+ 연간 / Pro+ 평생 | site: Pro+ 평생 이용권 |
| Free / Restore Purchases | 무료 / 구매 복원 |  |
| Live Activity / Control Center | not in the catalog | site: 실시간 현황 / 제어 센터 |

Flags:
- `Pay Me` / `Pay me` 결제하기 (splitit, splititWidgets): means “make a payment”, the reverse of “pay me” (people pay the user). Suggest 송금받기.
- `Paid` has three words: 지불 (splitit), 완료 (splititWidgets), `PAID` 완납 (both). Elsewhere 결제 완료. Suggest 결제 완료 for status, 낸 금액 where it is an amount.
- “Split” is 분할 on most screens but 정산 in `Last split` / `Recent Splits` (splitit, splititWidgets). Korean users say 더치페이 / 정산; pick one per meaning.
- English page quotes “Hey Siri, split a bill”, but there are no Korean Siri phrases: do not print a Korean one; consider adding an AppShortcuts catalog.

## sabres-and-rails
Store: Sabres & Rails: 남북전쟁 전략게임 · subtitle: 턴제 전략과 실시간 전투 · keywords: north,south,전쟁게임,2인용,civil,war,전쟁,시뮬레이션,땅따먹기,오프라인,군대
Coverage: Localizable 363/363; InfoPlist has 0 keys. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog or ${applicationName} keys in the extracted strings).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| The Whole War | 전쟁 전체 |  |
| Free: the first three months of every war. | 모든 전쟁의 첫 3개월은 무료입니다. |  |
| Arcade / Strategy | 아케이드 / 전략 |  |
| Union / Confederacy | 북부 연방 / 남부 연합 |  |
| Corporal / Sergeant / Captain | 상병 / 중사 / 대위 | Address forms 상병님 / 중사님 / 대위님 (rank.*.address) |
| Officer rank | 계급 |  |
| Computer / Player | 컴퓨터 / 플레이어 |  |
| Start year | 시작 연도 |  |
| Automatic | 자동 |  |
| Tutorial | 튜토리얼 |  |
| Cannons / Infantry / Cavalry | 대포 / 보병 / 기병 |  |
| Army | 군대 | Battle sub-groups are 부대 |
| Territory | 지역 | Map is 지도 |
| Reinforce / Retreat | 증원 / 후퇴 |  |
| Fire / High / Low (controls) | 공격 / 위 · 성벽 / 아래 · 지상 | 위/아래 on trains, 성벽/지상 in forts |
| Victory / Defeat | 승리 / 패배 |  |
| Railway | 철도 | our railway=아군 철도; station=철도역 |
| Gold Train | 황금 열차 |  |
| Train and fort | 열차 강탈·요새 공략 |  |
| Storming the fort | 요새 공략 |  |
| Express car | 귀중품 칸 |  |
| River crossing / Bayou / Mountain pass | 도하 지점 / 늪지대 / 고갯길 |  |
| Prairie gully / Farmland | 초원 협곡 / 농장 지대 |  |
| Easiest … Hardest / Map speed | 가장 쉬움 … 가장 어려움 / 지도 속도 |  |
| Haptics / Screen shake / Reduce Motion | 햅틱 / 화면 흔들림 / 동작 줄이기 |  |
| Music / Sound effects | 음악 / 효과음 |  |
| Restore Purchase | 구입 복원 |  |
| Support the Developer (tips) | 개발자 후원 |  |
| Settings / New game / Continue | 설정 / 새 게임 / 이어하기 |  |

Flags:
- Share text `I'm playing %@: Civil War strategy…`: 남북 전쟁 without 미국; in Korea add 미국 남북전쟁.
- Only the strings were read (no screens); apart from the above: one register (합니다체), no 당신, no English left.

## shogiful
Store: Shogiful 쇼기 - 일본 장기 AI 분석 · subtitle: 내 실수의 이유를 배우고 약점만 골라 집중 훈련 · keywords: 쓰메,묘수,퍼즐,전략,보드게임,체스,두뇌,복기,기보,초보,수읽기,오프라인,게임,정석,종반,입문,외통,박보,학습,연습,전술,승급,명인,기력,규칙,공부,퀴즈,중반,초반
Coverage: shogi/Localizable 3786/3787; InfoPlist 0/2 (no Korean); MoreAppsKit 5/5. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog or ${applicationName} keys in the extracted strings).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Game Review | 대국 복기 |  |
| Accuracy / Key Moments / Insights tab | 정확도 / 핵심 장면 / 인사이트 |  |
| Today's Training | 오늘의 훈련 | Module `Daily Plan`=일일 계획; session screen 오늘의 세션 |
| Train These Weaknesses | 이 약점 훈련하기 |  |
| Weakness Trends | 약점 추이 |  |
| Deep Lines | 심층 변화 |  |
| Tsume Trail | 쓰메 트레일 |  |
| Drop Drills | 놓기 드릴 |  |
| Castle Atelier | 진형 아틀리에 |  |
| Joseki Lab | 정석 연구실 |  |
| Yose Trainer | 요세 트레이너 |  |
| Tesuji Cards | 테스지 카드 |  |
| Komaochi (handicap) | 접장기 | Scenario names: 비차 접기 / 향차 접기 / 각행 접기 / 여덟 점 접기; lessons write 비차 접장기 |
| Lessons | 레슨 |  |
| Skill Assessment / Skill Profile | 실력 평가 / 능력 프로필 |  |
| Estimated Rating / Accuracy Trend | 추정 레이팅 / 정확도 추이 |  |
| Best move / Great move / Good move | 최선수 / 호수 / 좋은 수 |  |
| Inaccuracy / Mistake / Blunder | 부정확 / 실수 / 대실수 |  |
| Coach's tip / In-game Coach / Hint | 코치의 조언 / 대국 코치 / 힌트 |  |
| Drop Mistake / Promotion Mistake | 놓기 실수 / 승격 실수 |  |
| Castle Weakness / Missed Tsume | 진형 약점 / 외통 놓침 |  |
| Drop fork / Drop pin | 놓기 양걸이 / 놓기 핀 |  |
| Sente / Gote | 선수 / 후수 | Handicap texts use 우와테 / 시타테 |
| Pieces: Rook / Bishop / Lance | 비차 / 각행 / 향차 | Usual Korean terms (with 금장, 은장, 계마, 보병) |
| drop / promote | 놓기 / 승격 | Understandable usual terms |
| check / checkmate | 장군 / 외통 |  |
| resign / undo / repetition draw | 기권 / 수 무르기 / 천일수 |  |
| castle / joseki / tsume | 진형 / 정석 / 쓰메 | Explain 쓰메 once as 박보장기 같은 외통 문제 |
| Fundamentals / Openings / Endgame / Advanced | 기초 / 초반 / 종반 / 고급 |  |
| Tactics / Defense / Positioning | 전술 / 수비 / 포석 | Achievement `Positional Sense`=형세 감각 |
| Opponent tiers (8) | 입문 / 초급 / 캐주얼 / 중급 / 도장급 / 고급 / 전문가 / 마스터 | Club Player=도장급 |
| Opponent Meijin | 메이진 / 명인 | Achievements leave Meijin in Latin |
| Board & Pieces | 판과 기물 |  |
| Piece styles: Traditional / International / Chess | 전통 / 인터내셔널 / 체스 | Onboarding adds (한자) for Traditional |
| Piece sets: Satsuma Moriage / Ichiji-goma / Kakigoma | 사쓰마 모리아게 / 이치지고마 / 가키고마 |  |
| Piece sets: Club Plastic / Ebony & Gold | 클럽용 플라스틱 / 흑단과 금 |  |
| Boards: Hon-kaya / Shin-kaya / Hinoki / Ichō | 혼카야 / 신카야 / 히노키 / 이초 |  |
| Boards: Walnut / Dark Lacquer / Practice Mat | 월넛 / 검은 옻칠 / 연습용 매트 |  |
| Notation: Western (P-7f) / Japanese | 서양식 (P-7f) / 일본식 (▲７六歩) |  |
| Castles: Mino / Yagura / Anaguma | 미노 / 야구라 / 아나구마 |  |
| Static Rook Anaguma / Ranging Rook Anaguma | 거비차 아나구마 / 진비차 아나구마 |  |
| Import KIF | KIF 가져오기 |  |
| Home / Play / Analysis / Training / Progress (tabs) | 홈 / 대국 / 분석 / 훈련 / 성장 |  |
| Premium | 프리미엄 |  |
| Premium Monthly / Yearly / Lifetime | 프리미엄 월간 / 프리미엄 연간 / 프리미엄 평생 |  |
| Free trial / Restore Purchases / Family Sharing | %lld일 무료 체험 / 구매 복원 / 가족 공유 |  |

Flags:
- komaochi.starter.*.teaching (shogi/Localizable): 반말 imperatives, with 네 각행 and 너는 (fourPiece.0003), unlike the rest of the app; they call the side 고테 (other handicap texts 우와테, elsewhere 후수). Rewrite in the app’s polite style and use one side name.
- komaochi.starter.bishop.0002.teaching: 거궁 성을 쌓으면서 is wrong (거비차 진형), 성 for castle. Use 거비차 진형을 짜면서.
- concept.* bodies and others (12 strings, e.g. concept.sacrificial-mate.body, concept.endgame-speed.body): “material” as 재료. Use 기물 / 기물 이득.
- 당신 in 18 strings (e.g. lesson.endgame.09.quiz1.optB 당신이 「집니다」). Drop it.
- gc.achievement.meijin_*: Latin “Meijin”, while opponent.meijin.* says 메이진/명인. Use 명인.
- Club tier: opponentTier.clubPlayer=도장급, gc.achievement.club_cleared.*=동호회. Pick one.
- module.yoseTrainer.title 요세, module.tesujiCards.title 테스지: Japanese words a Korean reader may not know. Usual: 끝내기(종반), 맥(묘수).
- onboarding/skill `Positioning`=포석 is a Go word and clashes with 형세 감각; use 형세 판단.
- Term check, low confidence: Korean shogi players commonly say 앉은비차 / 몰이비차 for 거비차 / 진비차; worth a native check, not an error.
- InfoPlist.xcstrings has no Korean (2 keys); check whether anything user-visible.

## soon
Store: Soon. 디데이 카운트다운 위젯 · subtitle: 기념일·생일·여행·시험 날짜 계산 · keywords: dday,d-day,남은날짜,며칠,수능,공무원,결혼식,웨딩,임신,출산,전역,제대,연애,100일,콘서트,휴가,잠금화면,타이머,캘린더,카운트업,군대,백일,커플,계산기,어플
Coverage: countdown 781/782, countdown AppShortcuts 13/13, InfoPlist 5/6, CountdownWidgets 182/184. AppShortcuts (Siri phrases) in Korean: yes, “Soon.에서 내 다음 순간은”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Moment / Moments | 모먼트 | model name; most sentences say 순간 |
| New moment | 새 모먼트 | also ‘New Moment’ 새 순간 |
| Add a moment | 순간 추가 |  |
| What's the moment? | 어떤 모먼트인가요? |  |
| Memory / Memories | 추억 |  |
| Save as memory | 추억으로 저장 |  |
| Plan | 플랜 | tab; the English ‘Plan mode’ has no label of its own |
| Checklist / Timeline | 체크리스트 / 타임라인 |  |
| Milestones | 이정표 |  |
| Reset to suggestions | 추천으로 재설정 |  |
| Count-up | 카운트업 | widget hint ‘카운트업을 고정하세요’ |
| days since | 일 전 |  |
| Days Until | 남은 일수 |  |
| Final Countdown | 파이널 카운트다운 |  |
| Keep on Lock Screen | 잠금 화면에 유지 |  |
| Show months and weeks | 개월과 주 표시 |  |
| ON THIS DAY | 그날의 오늘 | widget: 오늘 같은 날 |
| Weather & daily notes | 날씨와 매일의 메모 |  |
| Weather forecast | 날씨 예보 |  |
| Calm / Playful | 잔잔한 / 발랄한 |  |
| Pin / Pinned | 고정 / 고정됨 |  |
| Theme | 테마 |  |
| Sunrise / Ocean / Forest | 해돋이 / 오션 / 숲 | free themes |
| Home / Search / Share | 홈 / 검색 / 공유 |  |
| Celebrate | 축하하기 |  |
| Anniversary / Anniversary reminders | 기념일 / 기념일 알림 |  |
| Trip / Wedding / Birthday | 여행 / 결혼식 / 생일 |  |
| Exam / Concert / Sport | 시험 / 콘서트 / 스포츠 |  |
| Holiday / Work / Health / Baby | 공휴일 / 업무 / 건강 / 아기 |  |
| Import from your calendar | 캘린더에서 가져오기 |  |
| Premium | 프리미엄 |  |
| Monthly / Yearly | 월간 / 연간 |  |
| Lifetime | 평생 | site: 평생 이용권 |
| Free / Free trial | 무료 / 무료 체험 |  |
| Restore Purchases | 구매 복원 |  |
| Delete All My Data | 내 모든 데이터 삭제 |  |
| Gallery (photos) | not in the catalog | site: 사진 갤러리 |
| Reflection note | not in the catalog | button is ‘메모 추가’; site: 추억 메모 |
| Confetti | not in the catalog | site: 색종이 효과 |

Flags:
- 당신 in 10 keys: `Your moment`, `Plan your moments`, `Your moments matter.`, `The moments\nyou care about.`, `Your moment happened` (countdown), `Your moment as a boarding pass.` (CountdownWidgets) and others. Drop the pronoun (e.g. 소중한 순간, 다가오는 순간을 계획하세요).
- One thing, four words: 모먼트 (`Moment`, `New moment`), 순간 (`New Moment`, `Add a moment`), 이벤트 (`Delete Event`, `No 5-event cap…`), 카운트다운 (countdown). Use 순간.
- `ON THIS DAY` 그날의 오늘 (countdown) is not Korean, and the widget says 오늘 같은 날. Suggest 과거의 오늘 in both.
- `Open Soon. to upgrade to Premium.` writes Premium; the rest of the app says 프리미엄.

## tare
Store: Tare：저울 밸런스 논리 퍼즐·머리 쓰는 두뇌 게임 · subtitle: 숨겨진 무게를 추리하는 광고 없는 힐링 사고력 훈련 · keywords: 균형,시소,모빌,지렛대,물리,추론,지능,아이큐,IQ,수학,브레인,집중력,창의력,천재,어려운,오프라인,와이파이,인터넷,혼자,킬링타임,시간때우기,심심풀이,스트레스해소,귀여운,캐주얼
Coverage: weightbalance/Localizable 133/133. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog or ${applicationName} keys in the extracted strings).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Chapter %lld | %lld장 |  |
| Chapter I / Chapters II to X (plans) | %lld장 / %1$lld장부터 %2$lld장까지 |  |
| Buy Chapters %lld to %lld, %@ | %1$lld장부터 %2$lld장까지 구입, %3$@ |  |
| Level %lld | 레벨 %lld |  |
| Chapter complete | 장 완료 |  |
| The Hang / The Retrospective | 매달기 / 회고전 |  |
| Chapters: The Secret / The Fulcrum / The Cascade | 비밀 / 받침점 / 캐스케이드 |  |
| Chapters: The Inventory / The Ledger / The Forgery / The Restoration / The Exhibition | 재고 조사 / 장부 / 위작 / 복원 / 전시 |  |
| Worlds: Morning Sky / Twilight Meadow / Deep Sea | 아침 하늘 / 어스름 초원 / 깊은 바다 |  |
| Worlds: Evening Stars / Rose Dawn / Firefly Forest | 저녁 별 / 장밋빛 새벽 / 반딧불이 숲 |  |
| Worlds: Coral Reef / Polar Night / Sunset Hills / Summer Fields | 산호초 / 극야 / 노을 언덕 / 여름 들판 |  |
| Mobile | 모빌 |  |
| Beam | 막대 %lld |  |
| Hook (empty hook) | 빈 고리 | Full-board message: 고리가 모두 찼습니다 |
| Notch | 눈금 |  |
| Tray / Return to tray | 트레이 / 트레이로 되돌리기 |  |
| Weight | 추 / 무게 | 추 is the object (황동 추), 무게 the value |
| Hidden weight | 숨은 무게 |  |
| Picture cards | not in the catalog | site: 그림 카드 |
| Stars (up to three gold stars) | 별 |  |
| Hints / Hint | 힌트 |  |
| Sound | 사운드 |  |
| Haptics / High contrast | 햅틱 / 고대비 |  |
| Restart level / Play / Pause | 레벨 다시 시작 / 플레이 / 일시 정지 |  |
| Restore purchases / Leave a Tip / Settings | 구입 항목 복원 / 팁 남기기 / 설정 |  |

Flags:
- `%@ more %lld chapters…` (weightbalance/Localizable): 손으로 만든 레벨이 담긴 %2$#@chapters@이 %1$@ 개 더 — stray space before 개, and counting 장 with 개. Check the plural values; suggestion: 손으로 만든 레벨 %1$@장 더. 영원히 내 것.
- `%@ returned to the tray.`=%@을(를): VoiceOver reads the fallback. Rephrase: %@: 트레이로 되돌렸습니다.
- `cannot settle, hidden weight`=멈출 수 없음: reads as “cannot stop”. Use 균형을 알 수 없음, 숨은 무게.
- `Tip` strings (해요체) vs the rest (합니다체): mixed register; minor.
- Store name uses a full-width colon (Tare：); check it is intended.

## taskful-day
Store: Taskful Day: 할일 플래너 · subtitle: 투두리스트 · 일정관리 · 습관 · 집중 · keywords: 캘린더,일기,포모도로,리마인더,체크리스트,다이어리,메모,할일목록,루틴,목표,생산성,계획,알림,위젯,정리,시간관리,스케줄,타이머,공부,노트,태스크,데일리,todo,주간,플랜
Coverage: TaskLogger 1470/1470, Widgets extension 432/432, TaskfulDayKit 119/119, AppShortcuts 12/12 (watch 4/4), InfoPlist 8/8 and 3/3, MoreAppsKit 5/5. AppShortcuts (Siri phrases) in Korean: yes, “Taskful Day에 작업 추가”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Today / Tomorrow / Later / Now | 오늘 / 내일 / 나중에 / 지금 |  |
| Add a task | 작업 추가 | bar placeholder ‘작업 추가...’ |
| Priority / Category / Checklist | 우선순위 / 카테고리 / 체크리스트 |  |
| Repeat | 반복 |  |
| Reminder | 알림 | watch notification fallback: 미리 알림 |
| Snooze | 1시간 다시 알림 | also ‘10분 다시 알림’; verb on watch hint: 미루기 |
| Carry forward | 이월 | button ‘이월하기’ |
| Auto carry forward | 자동 이월 |  |
| Move to Today | 오늘로 이동 | batch action |
| From Earlier | 이전 항목 |  |
| Carried Forward | 이월 | watch complication |
| Undo | 실행 취소 |  |
| Day Clock | 하루 시계 | paywall; screen title 일일 시계 |
| Energy River / Day Map | 에너지 리버 / 데이 맵 |  |
| Regions / Heatmap / Day part | 영역 / 히트맵 / 시간대 |  |
| Schedule | 일정 |  |
| Time blocks | 시간 블록 | ‘시간 블록으로 한 주를 계획하세요’ |
| Focus Mode | 집중 모드 |  |
| Focus time | 집중 시간 |  |
| +5 min / End | +5분 / 종료 | Live Activity buttons |
| Journal | 일기 | complication ‘저널 연속 기록’ |
| Great / Good / Neutral / Stressed | 最高 / 좋음 / 보통 / 스트레스 | phone; watch Great = 최고 (see Flags) |
| Analytics | 분석 | tab |
| Completion Rate | 완료율 |  |
| Your Score | 내 점수 |  |
| How is this calculated? | 이것은 어떻게 계산되나요? |  |
| This score reflects patterns, not performance. | 이 점수는 성과가 아닌 패턴을 반영합니다. | first sentence of the note |
| Next Task / Today's Tasks | 다음 작업 / 오늘의 작업 | widgets |
| Now & Next | 지금과 다음 | widget |
| Year in Squares | 1년 사각형 | widget |
| Month / Hours | 월간 / 시간대 | widgets |
| Inbox / Triage inbox | 인박스 / 인박스 정리 |  |
| Workspace | 워크스페이스 | watch: 작업 공간 |
| Check-in | 확인 | list: 확인 목록 |
| Quick Capture | 빠른 기록 | widget; iPad sidebar 빠른 수집 |
| Capture | 캡처 | watch |
| Control Center capture button | not in the catalog | site: 제어 센터 빠른 기록 버튼 |
| Voice capture | 음성 캡처 |  |
| iCloud Sync | iCloud 동기화 |  |
| Overdue / Pending / Completed | 기한 초과 / 대기 중 / 완료됨 | Analytics; Today list: 보류 중; Journal: 완료 |
| Apple Reminders | Apple 미리 알림 | settings buttons write 미리알림 |
| Import from Reminders | 미리 알림에서 가져오기 | settings: 미리알림에서 가져오기 |
| Export My Data / Delete All My Data | 내 데이터 내보내기 / 내 모든 데이터 삭제 |  |
| System (theme) | 시스템 |  |
| Taskful Day Pro / Pro | Taskful Day Pro / Pro | badge PRO |
| Monthly / Yearly | 월간 / 연간 |  |
| Lifetime | 평생 | site: 평생 이용권 |

Flags:
- `mood.great` = 最高 (TaskLogger/Localization): Chinese characters in the Journal mood picker. Change to 최고 (the watch `watch.mood.great` already has it).
- `clock.title` 일일 시계 vs `pro.feature.clock_view` 하루 시계 (TaskLogger/Localization): two names for Day Clock. Use 하루 시계.
- Workspace is 작업 공간 on the watch (`watch.workspace.*`, TaskfulDayKit) and 워크스페이스 in the app. Use 워크스페이스.
- `followup.checkin.title` 확인, `followup.checkins.section.title` 확인 목록, `followup.pro.limit.*` (TaskLogger): “check-in” reads as “OK/confirm”. Suggest 다시 확인 / 다시 확인 목록.
- Apple's app is spelled both 미리 알림 (InfoPlist, paywall) and 미리알림 (`settings.import_reminders`, `settings.reimport_reminders`, `settings.apple_reminders.note`). Apple writes 미리 알림.
- Quick Capture is 빠른 수집 (`pad.sidebar.quick_capture`), eyebrow `pad.inbox.eyebrow` 수집, and 빠른 기록 (widgets). Use 빠른 기록.

## wanderwiki
Store: WanderWiki: 매일 새로운 발견 · subtitle: 역사·과학·상식을 한 장씩 · keywords: wikipedia,위키백과,백과사전,상식,잡학,역사,과학,학습,지식,읽기,퀴즈,발견
Coverage: WanderWiki 471/471, AppShortcuts 5/5, WanderWikiWidget 129/129. AppShortcuts (Siri phrases) in Korean: yes, “WanderWiki에서 놀래줘”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Random | 랜덤 |  |
| For You | 추천 |  |
| Today | 오늘 |  |
| Browse | 둘러보기 |  |
| Today in History / On This Day | 역사 속 오늘 |  |
| Highlights | 하이라이트 |  |
| Events / Births / Deaths / Holidays | 사건 / 탄생 / 사망 / 기념일 |  |
| Where next | 다음은 어디로 |  |
| Back to discovery | 발견으로 돌아가기 |  |
| Jump to top | 맨 위로 이동 |  |
| Listen | 듣기 |  |
| Offline copy | 오프라인 사본 |  |
| Save / Saved | 저장 / 저장됨 |  |
| Like / Liked | 좋아요 / 좋아요 완료 |  |
| Folders | 폴더 |  |
| Surprise Me | 놀래줘 |  |
| Continue Reading | 이어 읽기 |  |
| Reading Year | 올해의 독서 |  |
| Got a Minute | 자투리 시간 |  |
| Two Doors | 두 개의 문 |  |
| Reader Theme | 리더 테마 |  |
| System / Sepia / Solarized / True Black | 시스템 / 세피아 / Solarized / 순수한 검정 |  |
| Open in Wikipedia | 위키백과에서 열기 |  |
| Show less like this | 이런 글 덜 보기 |  |
| Not interested in %@ | %@에 관심 없음 |  |
| Hide this article | 이 글 숨기기 |  |
| Your Interests | 내 관심사 |  |
| Streak reminder | 연속 기록 알림 |  |
| Quiet hours | 방해 금지 시간 |  |
| Share recap | 요약 공유 |  |
| Profile / Language / Search / Share / Settings | 프로필 / 언어 / 검색 / 공유 / 설정 |  |
| Delete My Data | 내 데이터 삭제 |  |
| Science / Technology / History / Arts | 과학 / 기술 / 역사 / 예술 |  |
| Music / Sports / Nature / Space | 음악 / 스포츠 / 자연 / 우주 |  |
| Philosophy / Geography / Literature / Movies | 철학 / 지리 / 문학 / 영화 |  |
| Food / Architecture / Mathematics / Politics | 음식 / 건축 / 수학 / 정치 |  |
| Premium | 프리미엄 | only inside ‘프리미엄 잠금 해제’, ‘프리미엄 기능’ |
| Monthly / Yearly | 월간 / 연간 |  |
| Lifetime | 평생 | site: 평생 이용권 |
| Restore Purchases | 구매 복원 |  |
| Story / Square (share formats) | not in the catalog | site: 스토리 / 정사각형 |

Flags:
- “Article” is 글 in most strings and 기사 (news story) in about 29: `library_search_*`, `a11y_next_article`, `onboarding_*`, `error_*_failed`, `no_saved_articles`, paywall (WanderWiki). Use 글 everywhere.
- 당신 in `Articles shaped around what you love`, `Share what surprises you`, `Your week of discovery`, `Tap a chip to dive into a related article…` (WanderWiki). Drop it (e.g. 이번 주의 발견).
- `Surprise Me` 놀래줘 (WanderWiki, Widget, Siri): colloquial banmal, sounds like “startle me”. Suggest 아무거나 보여 줘.
- `paywall_headline` “WanderWiki는 프리미엄 경험입니다.” is translationese. Suggest WanderWiki 프리미엄.

## whileback
Store: Whileback: 언제 했는지 기록 · subtitle: 집안일, 자동차, 식물, 반려동물 · keywords: 마지막,청소,물주기,강아지,고양이,차계부,엔진오일,미용실,루틴,습관,주기,알림,미리알림,체크리스트,관리,할일,화분,일기,다이어리,캘린더,adhd,위젯,필터,구충제
Coverage: sincewhen 355/355, AppShortcuts 2/2, InfoPlist 1/1, sincewhenWidgets 74/74, widget InfoPlist 1/1. AppShortcuts (Siri phrases) in Korean: yes, “Whileback에서 ${event} 마지막으로 언제 했어”.

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Event / Events | 항목 |  |
| New event / Open Event | 새 항목 / 항목 열기 |  |
| Log it | 기록하기 |  |
| Log / Logs (tab) | 기록 |  |
| History | 기록 내역 |  |
| Just now | 방금 |  |
| Usually every %lld days | 보통 %lld일마다 |  |
| Usual rhythm | 평소 리듬 |  |
| Set the rhythm myself | 리듬 직접 설정 | the page's ‘fixed rhythm’ |
| Still learning your rhythm | 아직 리듬을 알아가는 중 |  |
| A little overdue | 조금 지났어요 |  |
| Expected / Expected today | 예상일 / 오늘 예상 |  |
| Home (tab) | 홈 |  |
| Home (starter category) | 집 |  |
| Insights | 인사이트 | tab |
| Recently done | 최근에 한 일 |  |
| Total logs / Last logged | 총 기록 / 마지막 기록 |  |
| Now / Yesterday / Custom | 지금 / 어제 / 사용자 지정 |  |
| Note / Emoji | 메모 / 이모지 |  |
| Color | not in the catalog | site: 색상 |
| Timer / Four Timers | 타이머 / 타이머 4개 | widgets |
| Log Grid / Event Grid | 기록 그리드 / 항목 그리드 | widgets |
| Paper Tape / Year Register | 종이 테이프 / 연간 기록부 | widgets |
| Emoji Calendar / Year Console | 이모지 캘린더 / 연간 콘솔 | widgets |
| Water plants / Change sheets | 식물 물 주기 / 침대 시트 교체 |  |
| Oil change / Haircut / Flea treatment | 엔진오일 교체 / 머리 자르기 / 벼룩 방지약 |  |
| Categories / Pin / Pinned | 카테고리 / 고정 / 고정됨 |  |
| Sort / Search / Archive / Edit | 정렬 / 검색 / 보관 / 편집 |  |
| Reminders | 미리 알림 |  |
| Undo | 실행 취소 |  |
| Backup / Back up now | 백업 / 지금 백업 |  |
| Export as CSV / Export as JSON | CSV로 내보내기 / JSON으로 내보내기 |  |
| iCloud sync | iCloud 동기화 |  |
| Siri & Shortcuts | Siri 및 단축어 |  |
| Whileback Pro / Pro | Whileback Pro / Pro |  |
| Monthly / Yearly plan | 월간 / 연간 | no label for ‘Yearly’ alone found |
| Lifetime | 평생 이용 | badge ‘Paid once’ 1회 결제; site: 평생 이용권 |
| Free plan | 무료 플랜 |  |
| Restore purchases | 구입 항목 복원 |  |
| Settings | 설정 |  |

Flags:
- `%lld events free, forever.` 항목 %lld개까지 평생 무료 (sincewhen): fine Korean, but 평생 also names the paid `Lifetime` plan (평생 이용). Suggest 항목 %lld개까지 계속 무료.
- No other defect found (no 당신, no untranslated labels).

## xiangqiful
Store: Xiangqiful 샹치·중국장기 입문 · subtitle: 규칙부터 AI 복기와 묘수풀이까지 · keywords: 체스,전략,오프라인,인공지능,기보,정석,종반,포진,초보,강좌,퍼즐,분석,전술,두뇌,혼자,고수,해설,복습,약점,중반,대국,한자,연습,고전,배우기,중국체스,공부,실력,향상,초급
Coverage: Xiangqi/Localizable 3390/3390; InfoPlist 2/2 (both equal English); MoreAppsKit 5/5. AppShortcuts (Siri phrases) in Korean: none (no AppShortcuts catalog or ${applicationName} keys in the extracted strings).

| English | Korean in the app (verbatim) | Note |
|---|---|---|
| Game review | 대국 복기 |  |
| Analyze | 분석 |  |
| Today's plan | 오늘의 계획 |  |
| Mate Trail | 외통 길 |  |
| Opening Lab | 포진 연구실 |  |
| Palace Workshop | 궁성 공방 |  |
| Cannon Range | 포 사격장 |  |
| Horse Trails | 마의 길 |  |
| Endgame Studio | 종반 공방 |  |
| Tactic Cards / Tactics Yard | 전술 카드 / 전술 연습장 |  |
| Handicap House | 접기 대국장 |  |
| Classical Studies | 고전 창작 문제 |  |
| Seven Stars Gather / A Thousand Miles Alone | 일곱 별이 모이다 / 홀로 가는 천 리 |  |
| Book (classification / puzzle help) | 정석 / 기보 | Move grade is 정석, the help button is 기보 |
| Best / Great / Good | 최선수 / 훌륭한 수 / 좋은 수 |  |
| Inaccuracy / Mistake / Blunder | 부정확한 수 / 실수 / 대실수 |  |
| Accuracy / Key moments / Best line | 정확도 / 핵심 장면 / 최선 수순 |  |
| Play (tab) / lesson playback | 대국 / 재생 |  |
| Home / Training / Progress (tabs) | 홈 / 훈련 / 성장 |  |
| Fundamentals / Openings / Palace Defense | 기본기 / 포진 / 궁성 수비 |  |
| Cannon Tactics / Horse Technique | 포 전술 / 마 기술 |  |
| Middlegame / Endgame / Advanced (track) | 중반 / 종반 / 고급 |  |
| Opponent tiers (8) | 입문 / 초급 / 캐주얼 / 중급 / 동호회급 / 상급 / 전문가 / 마스터 | `opponent.tier.advanced`=상급, lesson track=고급 |
| Shīfu | 사부 | Other boss names not found as name keys; site: Shadow Horse, Iron Abacus, Divine Cannon, Sage |
| Aggressive / Defensive / Balanced | 공격형 / 수비형 / 균형형 |  |
| Cannoneer / Horse Specialist / River Controller | 포 명수 / 마 전문가 / 강 지배자 |  |
| Positional / Endgame Grinder | 형세형 / 종반 승부사 |  |
| Red / Black | 홍 / 흑 |  |
| Chariot / Horse / Cannon / Elephant | 차 / 마 / 포 / 상 | Usual |
| Advisor / General / Soldier | 사 / 장 / 졸 | Red soldier 병 in lessons; usual |
| palace / screen | 궁성 / 포다리 | Usual |
| check / mate / perpetual check | 장군 / 외통 / 연속 장군 | Usual |
| draw / stalemate loss | 비김 (result: 무승부) / 수 막힘 |  |
| Mate in %lld | %lld수 외통 |  |
| Missed mate / Missed cannon tactic | 놓친 외통 / 놓친 포 전술 |  |
| Palace weakness / Trapped piece | 궁성 약점 / 갇힌 기물 |  |
| Screenless cannon / Empty-Head Cannon | 포다리 없는 포 / 빈 머리 포 | Lessons also 빈줄포 |
| Trapped horse / Broken advisors / Palace breach | 갇힌 마 / 흐트러진 사 / 뚫린 궁성 |  |
| Iron Bolt / Lost initiative | 쇠빗장 / 주도권 상실 |  |
| Traditional / Western / Hybrid pieces | 전통 / 서양식 / 혼합 |  |
| Characters: Traditional / Simplified | 번체 / 간체 | Setting label 한자 |
| WXF / Chinese notation / coordinates | WXF / 중국식 / 좌표 표시 |  |
| Boards: Boxwood / Rosewood / Park Stone Table / Club Mat | 회양목 / 자단목 / 공원 돌탁자 / 클럽용 매트 |  |
| Boards: Xuan Paper Scroll / Red Lacquer & Gold / Marble & Jade | 선지 족자 / 붉은 옻칠과 금 / 대리석과 옥 |  |
| Piece sets: Ivory / Carved Wood / Club Melamine / Jade | 아이보리 / 조각 목재 / 클럽용 멜라민 / 옥 |  |
| Piece sets: River Stone / Rosewood & Brass / Porcelain / Gilded Lacquer | 강돌 / 자단목과 황동 / 자기 / 금칠 옻칠 |  |
| Board / Piece set | 판 / 말 세트 |  |
| Skill Assessment | 실력 진단 |  |
| Skill profile / Estimated rating | 실력 프로필 / 예상 레이팅 | Game Center leaderboard: 추정 레이팅 |
| Weakness trends / This week / Streak | 보완할 점의 흐름 / 이번 주 / 연속 기록 |  |
| Premium | 프리미엄 |  |
| Monthly / Yearly / Lifetime | 월간 / 연간 / 평생 이용권 |  |
| Free trial / Restore purchases / Family Sharing | 무료 체험 시작 / 구매 복원 / 가족 공유 |  |

Flags:
- 당신 in 12 strings (drill.endgame.classics.prompt.*, .success.*, drill.endgame.technique.0005.prompt, …). Drop it or use 내.
- Perpetual check: 연장군 (lesson.fund.repetitionEtiquette.*) vs 연속 장군 (game.explainer.perpetualCheck, game.reason.perpetual.*). Use one (연속 장군).
- Empty-Head Cannon: 빈 머리 포 (pattern.emptyHeadCannon.name) vs 빈줄포 (lesson.cannon.emptyHeadCannon.*). The reader cannot tell they are one pattern.
- General: 장 in rules and drills, 장수 in others (72 strings, e.g. lesson.cannon.emptyHeadCannon.intro.body, drill.horse.legNavigation.*). Use one.
- Pieces: 기물 (board.pieceSet.title) vs 말 (game.settings.pieceSet 말 세트, drill.palace.breakthrough.*). Use one.
- opponent.tier.advanced=상급 vs lesson.track.advanced.title / level=고급; minor.
- progress.weaknesses.title 보완할 점의 흐름 reads translated; use 약점 추세.

## marblings

From the page writer and the reviewer, 2026-12-31 (not released yet; app strings: the app's docs/GLOSSARY.md).

### Marblings, Korean: choices for later writers

- marble 구슬 (유리구슬 once per passage, never 유리알), jar 유리병, short 병. The sound of a marble is 톡 (the app's own word).
- chore 집안일, counted in 가지 (12가지, 100가지); jars 개, rewards 가지, people 명. points 점.
- turn 차례, "Whose turn?" 누구 차례?; the draw: 휴대폰을 흔들면 유리병이 한 명을 뽑아요.
- reward 보상; the line 유리병에 그어 둔 선, "선까지 차면". Pizza night is 피자 먹는 밤 (app string). ‘치킨 시키기’ is the example of an own reward (App Store page).
- Tidy Party 정리 파티, award 상, shelf 선반, schedule 요일과 차례, ‘일주일 계획’ is the week view, reminder 알림.
- "Board" is also 선반 in the app: on the site write 골라 둔 집안일, so it doesn't mix with the shelf of old jars.
- Undo ‘되돌리기’, restore ‘구입 복원’ (this app's label; other apps say 구입 항목 복원), chore chart 집안일 분담표.
- Plan cards: 무료, Plus · 매월, Plus · 매년, Plus · 평생 (the app's words). In prose 월 결제, 연 결제, 평생 이용권 (the site's word, searched).
- App name + 앱 carries the particle: Marblings 앱은. Marblings, Marblings Plus and Plus stay in Latin.
- 누르다 for tap, as in the app and its store page; the two taps are "두 번 누르면".
- 해요체 on the app page and support, 합니다체 on privacy and in llms.txt.
- Search phrase: 집안일 분담 앱 (title, H1 label, body); 칭찬스티커 앱 in keywords, description and llms. 집안일 alone brings cleaning services.
- Classroom jar: not confirmed as a usual thing in Korean schools (two searches, 2026-12-31, found only 칭찬스티커 and general reward systems). So the page says that children know 칭찬스티커, and that the marble jar is used in classrooms abroad (해외 교실). Never write that Korean classes have one.
- For a native reader: the headline (설거지하면 유리병에 구슬이 톡), 아무도 안 알아주던 ‘휴지 채우기’, 사본 and 가족의 Marblings 데이터 in the privacy policy.
- 17 awards. The FAQ questions carry iCloud, iPad, 인터넷 연결, 개인정보 and 취소 on purpose: the support page picks its six questions by these words.
