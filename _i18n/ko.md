# Language sheet: Korean (ko), South Korea

Never published (`_i18n` is excluded from the build). Rulebook: TRANSLATION.md. Read this sheet before writing or
reviewing any Korean page. Every decision a translator would otherwise make differently per page lives here.
Pages are written from the ENGLISH pages, never from another translation.

## Status

| Item | Status |
|---|---|
| Setup (config default, locales.yml block, `_data/i18n/ko.yml`, sitemap and feed stubs) | done 2026-12-29 (ko.yml written by a Sonnet agent, reviewed and copy-edited by another model: 96 of 371 values changed; rendered with throwaway home, app, support and privacy pages at 1280 and 320 px) |
| Keyword research (Tier 1) | 2026-12-29: Google suggest (hl=ko, gl=kr), Daum suggest, Bing (ko-KR), Apple's iTunes Search API (country=kr), "관련 질문" on google.com for 9 queries, Search Console filtered to Korea, our own Korean keyword fields and Korean impressions (AppMeta Pulse). Naver was not read: see "Naver" below. Raw data: `_i18n/ko-keywords.md` |
| Tier 1 pages | written (Sonnet, one writer per app page) and reviewed by separate agents on another model 2026-12-29/30, no native review yet: home, apps hub, 26 app pages (Goful unlisted), 26 support pages, 26 privacy policies + Clippet terms, about, support hub, transparency (+ `_data/i18n_transparency/ko.yml`), llms.txt, llms-full.txt, 26 OG cards. Home, hub, about and every app page had a blind back-translation check |
| Tier 2 pages | written (Sonnet, one writer per page) and reviewed by nine separate agents on another model 2026-12-30, no native review yet: 6 guides, 6 local-only guides (iphone-screen-time-limits, shift-calendar-apps, iphone-countdown-widget, one-time-purchase-iphone-apps, bill-splitting-apps, iphone-measure-apps), 5 audience pages (for/indie-ios-developers included, as in Japanese), both hubs, 17 llms.txt lines. Tier 2 complete |
| Tier 3 pages | written (Sonnet, two to four pages per writer) and reviewed by separate agents on another model 2026-12-30, no native review yet: hub and 143 comparisons in batches 1 to 4 (11, 30, 36, 66), incl. 76 Korea-only: duolingo-chess, chess-online-dobest, age-of-history, civilization-6, stresswatch, sleep-cycle, pillow, sleep-routine, condi, ringconn, gyodaewang, myduty, today-duty, gyodae-dalryeok, supershift, planfit, fleek, burnfit, gymwork, nike-training-club, freeletics, jamgeul-sigan, turning, lockchest, appblock, yeolpumta, focusflight, todomate, todoist, ticktick, structured, microsoft-to-do, google-tasks, apple-reminders, things-3, tiimo, routinery, my-routine, focus-to-do, thedaybefore, dday-count, daybox, mycle, barabom, intopet, video-compressor, ilovepdf, smallpdf, alpdf, bandizip-mac, the-unarchiver, keka, clipy, copyclip, alfred, naver-smartboard, aloha-browser, firefox-focus, duckduckgo, naver-whale, banksalad, whatssub, pyeonhan-gagyebu, weple, travipocket, toss-split, iphone-measure-app, camtoplan, ohouse-3d, magicplan, block-blast, logic-square, brain-test, lumosity, peak, smpro. Tier 3 complete; what was left out and why: see the research file |
| Tier 4 pages | written (Sonnet, two to four posts per writer) and reviewed by separate agents on another model, 2026-12-30, no native review yet: journal hub and 202 posts in batches 1 to 13 (17, 18, 12, 15, 17, 15, 10, 19, 17, 28, 18, 9, 7), 171 of them Korea-only. The approved core list is complete; 49 more posts are in reserve in the research file |
| Live | yes, `live: true` since 2026-12-30 (Tier 1; 81 indexable URLs, 100 with Tier 2, 244 with Tier 3 batches 1 to 4, Goful's 3 pages unlisted) |
| Native review | none (NATIVE REVIEWER: none). Every page is logged as "no native review yet" |

## Market and register

- Market: South Korea. Folder `/ko/`, `<html lang="ko">`, hreflang `ko`, og:locale `ko_KR`, territory KOR, currency KRW.
- Engines (TRANSLATION.md 7.4): Naver and Google equally, then Daum. Tools: Naver Search Advisor (verification file is in the repo root), Search Console.
- **Formality: 해요체 on the home page, the apps hub, app pages, support, about and transparency; 합니다체 on privacy policies and terms, guides,
  journal posts, comparisons' legal notes and the llms files. Never both on one page.** Reasons: the rulebook default; Korean consumer apps (Toss,
  Kakao, 투두메이트) write 해요체; Apple Korea writes 합니다체 with 하십시오, which reads as a manual; our own catalogs are mixed (7,946 sentences in 해요체,
  11,845 in 합니다체), so the apps give no single answer. A quoted app string keeps its own ending inside ‘ ’.
- **Tier 2:** guides (`/ko/guides/`) in 합니다체, audience pages (`/ko/for/`) in 해요체, because they reuse the app pages' wording. On 합니다체 pages questions still end in ~나요? / ~인가요?, and answers may open with 네 or 아니요.
- **Shared strings** (header, footer, dates, labels: they print on 해요체 and on 합니다체 pages) are noun phrases without a verb ending.
- Drop the subject. Never 당신, 고객님, 귀하 or 여러분. Where a contrast needs one: "내" (내 기기, 내 데이터). Third person in policies: "사용자".
- Instructions: "~를 탭하세요" in 해요체 pages, "~를 탭합니다" in 합니다체 pages. Never 하십시오.
- The studio: "Lagerland Apps", or drop the subject; "저희" only on about and support where the English says "we". Never 저, 제가, 1인, 혼자, 당사
  (owner, 2026-12-27: never say that one person makes the apps).
- Light honorifics: no 드립니다 / 드리겠습니다 chains, no 하실 수 있습니다 where 할 수 있어요 says it.

## Typography, spelling and spacing

- Latin punctuation: , . ? : ( ) with a space after, none before. Quotes “ ”, labels and nested quotes ‘ ’. No 「」. No exclamation marks in body text.
- UI labels in ‘ ’ as Apple Korea writes them (‘구독 취소’). Menu path: 설정 > [사용자 이름] > 구독 (half-width >, no quotes).
- A particle joins the word before it, Latin included: iPhone에서, Pro는, HRV를. Choose the particle by the Korean reading of the Latin word
  (Mac은, iPad를, Pro는, Soon.은, GymLogger X는, Observa는). Never write 은(는) or 을(를) on a page. After an app name, "앱" carries the particle (Observa 앱은). After a token ({P_MONTHLY}, {TRIAL}, {PLATFORMS})
  build the sentence so the particle fits every value.
- Space between a Korean word and a following Latin word or number as usual (무료 앱 25개, Apple Watch 앱).
- Number and counter without a space: 25개, 3분, 7일, 5kg, 1.5GB, 35°C, 50%. Thousands with a comma; 만 for round numbers from 10,000 (1만 보).
- Ranges with ~ (3~5회). **No em or en dash, no ― as a pause:** two sentences or a comma.
- Middle dot · only in titles, labels and headings between nouns (수면·HRV·회복). In sentences a comma, and 와/과 or 및 only where needed.
- Times: 오후 10시 30분 or 22:30 (one form per page). Dates 2026년 12월 29일, printed by date.html. Stamp dates are year first (26.12.29).
- Spacing fixed on this site: 할 일, 앱 내 구입, 무료 체험, 평생 이용권, 더치페이, 교대근무, 야간근무, 운동일지, 디데이, 투두리스트, 심박변이도, 건강수첩, 예방접종, 잠금 화면,
  홈 화면, 집안일, 남북전쟁, 중국장기, 한국장기, 근무표, 고정지출, 개인정보, 오픈 소스, 온디바이스 only as a last resort (write 기기 안에서).
- **앱**, never 어플 or 어플리케이션 in the text. 어플 is searched a lot: only in `seo.keywords`.
- **iPhone, iPad, Mac, Apple Watch in Latin in the text** (Apple Korea never writes them in Hangul). Koreans type 아이폰, 아이패드, 맥북, 애플워치, 앱스토어: use those forms in
  `seo.title`, `seo.description`, `seo.keywords`, and once in the H1 or `quick_answer` when the primary query carries them.
- `seo.title`: 30 characters or fewer including spaces, searched words first, the app name last after | (디데이 위젯 앱 | Soon.). `seo.description`: 50 to 100 characters.
- App names, competitor names and "Lagerland Apps" stay in Latin script. Korean competitors keep their real Korean names.

## Formats (checked 2026-12-29 against the Korean App Store)

Source: iTunes lookup API (`country=kr&lang=ko_kr`) for all 25 live apps and Things 3, and their apps.apple.com/kr product pages.

| What | Format seen | Where | In the site |
|---|---|---|---|
| Price | `￦22,000`, `￦1,100`, `￦17,000`: full-width won sign (U+FFE6) first, no space, comma for thousands, no decimals (310 times; the four ₩ (U+20A9) stand in listing texts) | Mockly, OneHander, Things 3; purchase rows (프리미엄 월간 ￦5,500) | locales.yml `KRW: position before, decimals 0, group ","` |
| Free app | `무료` | every free app of ours | `strings.free` |
| In-app purchases | 앱 내 구입 | all product pages | glossary |
| Privacy label | 앱이 수집하는 개인정보: "데이터가 수집되지 않음" | AfterShift, AllPaid pages | `tech_no_data` |
| Ratings | 평가 및 리뷰 | product pages | glossary |
| Dates on Google and Apple | 2026. 12. 29. (short), 2026년 12월 29일 (long) | | long form everywhere |

The rulebook's starting point was `₩5,500`; the store itself prints ￦, so ￦ it is. Koreans say and type 5,500원: never typed on a page, prices come from tokens.
Price line pattern: `무료, 프리미엄 요금제 ￦5,500/월, ￦33,000/년 또는 ￦66,000 평생 이용권`. Trial label `7일 무료 체험`. Zero price: `{P_ZERO}` prints `￦0`.
Note: the App Store shows the developer's personal name and address. That never goes on the site: "Lagerland Apps".

## Glossary

Companion files: `_i18n/ko-glossary.md` (per app: verbatim Korean strings, App Store name, subtitle and keyword field) and
`_i18n/ko-apple-terms.md` (Apple Korea's own names with sources). A feature name is written exactly as the app's Korean
interface shows it unless the glossary flags it as defective; an Apple name exactly as Apple Korea writes it.

**Language claims.** All 26 apps have a Korean catalog (97 to 100% of keys; checked 2026-12-29 in the Xcode projects) and the Korean storefront lists Korean for all 25
live apps. So every page may say the app is in Korean.

**App names in Korea.** Names stay in Latin script (TRANSLATION.md 8.3). Only Chessful has a Korean name in the store: 체스풀 (its Home Screen name stays Chessful). Write
Chessful everywhere and name 체스풀 once near the top and in the FAQ. Whileback is Whileback in Korea too.

The terms that matter most across the site:

| English | Korean on the site | Source |
|---|---|---|
| (address) you | no pronoun; 해요체 | this sheet |
| Download on the App Store (badge) | App Store에서 / 다운로드 하기 (large line first) | Apple badge artwork ko-kr, read 2026-12-29 |
| Free / In-App Purchases | 무료 / 앱 내 구입 | Korean App Store |
| subscription / cancel | 구독 / 구독 취소 (button ‘구독 취소’); 해지 only in keywords | support.apple.com/ko-kr/118428 |
| request a refund | 환불 요청 (reportaproblem.apple.com) | support.apple.com/ko-kr/118223 |
| lifetime (purchase) | 평생 이용권 everywhere on the site (apps show 평생 이용, 평생, 1회 구매) | store purchase rows |
| one-time purchase, pay once | 1회 결제 (label), 한 번만 결제하면 (prose) | this sheet |
| monthly / yearly | 월간 / 연간 | store purchase rows |
| free trial | 무료 체험 | Apple Korea |
| Family Sharing / Ask to Buy | 가족 공유 / 구입 요청 | Apple Korea |
| Settings / System Settings | 설정 / 시스템 설정 | Apple Korea |
| Apple Account | Apple 계정 | Apple Korea |
| Health app / Apple Health | 건강 앱 / Apple 건강 앱 | Apple Korea |
| HRV | 심박변이도(HRV) at first mention, then HRV as in Observa; SDNN for Apple Health. Apple's own label is 심박 변이: quote it only when the reader must find it in the Health app | keywords, Observa catalog, Apple Korea |
| resting heart rate | 안정 시 심박수 (Observa); Apple's label is 휴식기 심박수 | Observa catalog, Apple Korea |
| readiness | Observa 준비도, GymLogger X 준비도, AfterShift 컨디션: each app's own label. Apple's own Watch feature is 준비 상태 | app catalogs, Apple Korea |
| sleep score / sleep debt | 수면 점수 / 수면 부채 | Apple Korea, catalogs, keywords |
| sleep stages | 각성, REM 수면, 코어 수면, 깊은 수면; 수면 단계 | Apple Korea; the app's own labels win on its page |
| heart rate zones | 심박수 영역 | Apple Korea |
| VO2 max / Cardio Fitness | 최대산소섭취량(VO2 max) / 유산소 피트니스 | Apple Korea |
| video | 동영상 in our copy (searched); 비디오 only in Apple's labels and where the app shows 비디오 | keywords, Apple Korea |
| Screen Time / Focus | 스크린 타임 / 집중 모드 | Apple Korea |
| Home Screen / Lock Screen | 홈 화면 / 잠금 화면 | Apple Korea |
| Live Activities / Smart Stack / StandBy | 실시간 현황 / 스마트 스택 / 스탠바이 | Apple Korea |
| Dynamic Island | Dynamic Island | Apple Korea |
| Picture in Picture | 화면 속 화면(PIP) | Apple Korea, keywords |
| widget / Shortcuts / Wallet | 위젯 / 단축어 / 지갑 | Apple Korea |
| iCloud sync | iCloud 동기화 | Apple Korea |
| tracking / Ask App Not to Track | 추적 / ‘앱에 추적 금지 요청’ | support.apple.com/ko-kr/102420 |
| Data Not Collected / App Privacy | 데이터가 수집되지 않음 / 앱이 수집하는 개인정보 | Korean App Store |
| privacy policy | 개인정보 처리방침 | Korean legal standard term, Apple Korea |
| clipboard / paste | 클립보드 / 붙여넣기 | Apple Korea |
| shift / roster / night shift / nap | 근무 / 근무표 / 야간근무 / 낮잠 | AfterShift, keywords |
| bill (AllPaid) | 청구서 (the app's label); 고정지출, 납부할 요금 in prose and titles | AllPaid catalog, keywords |
| split the bill / settle up | 더치페이 / 정산. 정산 alone in a title is read as year-end tax settlement (연말정산) | RightSplit, keywords |
| vaccination / pet health record | 예방접종 / 반려동물 건강수첩 | Pawza, keywords |
| workout / set / rep / rest | 운동 / 세트 / 회 / 휴식; strength training 근력 운동, 헬스 or 웨이트 in titles | GymLogger X, LiftLog, keywords |
| blunder / mistake / review (chess) | Chessful 블런더 / 실수 / 게임 리뷰; Shogiful and Xiangqiful 대실수 / 실수; Goful 대악수 / 복기 | app catalogs |
| shogi | 쇼기 (일본 장기 once near the top) | keywords, Shogiful |
| tsume shogi | the app's 쓰메; explain once as 박보장기 같은 외통 문제 | Shogiful, keywords |
| xiangqi | 중국장기(샹치) at first mention, then 샹치. 샹치 alone is the Marvel film in search | keywords, Xiangqiful |
| go / joseki / life and death | 바둑 / 정석 / 사활 | Goful |
| Civil War / Union / Confederacy | 미국 남북전쟁 at first mention (남북 alone reads as the two Koreas) / 북부 연방 / 남부 연합; troops 북군 / 남군 | Sabres & Rails |
| countdown / days left | 디데이, 카운트다운 / 남은 날짜 | Soon., keywords |
| to-do / task | 할 일 (투두리스트 in titles); the app's label 작업 only when quoting the app | Taskful Day, keywords |
| logic puzzle | 논리 퍼즐 | keywords |
| Journal (section) | 블로그; URLs stay `/ko/journal/` | as for ja, es-mx and pt-br |
| Comparisons / Alternatives / Guides | 비교 / 대체 앱 / 가이드 | this sheet |
| transparency report | 투명성 보고서 | this sheet |
| about (nav) / support (nav) | 스튜디오 소개 / 고객 지원 | this sheet |
| independent studio | 독립 앱 스튜디오 | this sheet |
| privacy-first | 개인정보 보호를 우선하는 (once per page at most) | this sheet |
| no account / no ads / no tracking | 계정 불필요 / 광고 없음 / 추적 없음 (labels); 계정 없이, 광고 없이 (prose) | this sheet |
| stamp sheet (design metaphor) | 우표 시트, "우표 시트 2025-{year} · 핀란드 발행"; first-day postmark 발행 첫날 (초일 소인 is the collectors' word, unknown to most readers) | strings review |

## Keyword research

Raw suggestions and the reasoning per page: `_i18n/ko-keywords.md`. This table is final. Strength is a judgment from suggestion depth and
intent fit: there are no search volumes. `seo.keywords` keep the typed form, 어플 variants included.

| Page | Primary query | Secondary queries | Strength |
|---|---|---|---|
| Home (/ko/) | `광고 없는 앱` | `맥 앱 추천`, `애플워치 앱 추천` | weak (tails are games, YouTube and weather). The headline rule of 2026-12-27 stands: nothing about cost |
| Apps hub (/ko/apps/) | `아이폰 앱 추천` | `아이폰 필수 앱`, `아이패드 앱 추천`, `맥북 필수 앱` | strong demand, listicle intent |
| About | `앱 개발사` (brand page: Lagerland Apps first) | `인디 앱 개발` | weak. `1인 개발자`, `1인 앱 개발` are deep but off limits (owner rule) |
| Support hub | `아이폰 구독 취소` | `앱스토어 환불`, `아이폰 구독 해지`, `apple.com/bill` | strong |
| Transparency | `앱 추적 허용` | `앱 추적 금지 요청`, `앱 개인정보 수집`, `sdk 뜻` | strong |
| AfterShift | `교대근무 앱` | `교대근무 수면`, `간호사 근무표 어플`, `수면 부채` | strong |
| AllPaid | `고정지출 관리 앱` | `구독 관리 앱`, `정기결제 관리 앱`, `고정지출 관리 어플` | medium to strong |
| AppMeta | `앱스토어 커넥트` | `app store connect api`, `앱스토어 최적화`, `앱스토어 키워드` | strong (part of it navigational) |
| AppMeta Pulse | `앱 매출 확인` | `앱스토어 커넥트 앱`, `mrr 뜻`, `앱 매출 분석` | weak |
| Chessful | `체스 앱` | `체스 분석`, `체스 기보 분석`, `체스 입문`, `체스 퍼즐` | strong |
| Clippet | `아이폰 클립보드 기록` | `클립보드 앱`, `맥 클립보드 히스토리`, `아이폰 복사 기록` | strong |
| Does It Fit? | `줄자 앱` | `치수 재는 앱`, `가구 사이즈 측정` | strong (`가구 배치 앱` wants a room planner: not ours) |
| EarnLock | `앱 차단` | `스마트폰 중독 방지 앱`, `릴스 차단 앱`, `스크린타임 앱`, `도파민 디톡스 앱` | strong (`만보기 앱` wants paid steps: avoid; no medical claim) |
| GymLogger X | `애플워치 근력운동` | `애플워치 웨이트 기록`, `운동 기록 앱`, `근력 운동 기록 앱` | medium |
| LiftLog | `헬스 기록 앱` | `운동일지 앱`, `헬스 루틴 앱`, `5x5 운동`, `무분할 루틴` | strong |
| MediaKit | `동영상 용량 줄이기` | `아이폰 동영상 압축`, `heic jpg 변환`, `맥 동영상 변환`, `pdf 합치기` | strong (`동영상 mp3 변환` is searched, but MediaKit writes no MP3) |
| Millrace (never the number title) | `광고 없는 퍼즐 게임` | `오프라인 퍼즐 게임`, `숫자 퍼즐`, `논리 퍼즐` | strong |
| Mockly | `앱스토어 스크린샷 만들기` | `앱스토어 스크린샷 사이즈`, `아이폰 목업`, `앱 목업 만들기` | medium |
| Observa | `애플워치 심박변이도` | `애플워치 hrv`, `애플워치 스트레스 측정`, `애플워치 수면 점수` | strong (`회복 점수` is anaesthesia and credit scores: avoid) |
| OneHander | `동영상 브라우저` (tails want downloads: never promise them) | `아이폰 동영상 플레이어`, `아이폰 pip` | weak |
| Pawza | `반려동물 건강 관리 앱` | `강아지 건강수첩`, `강아지 예방접종 시기`, `강아지 접종 수첩`, `고양이 예방접종` | strong |
| RightSplit | `더치페이 계산기` | `더치페이 앱`, `모임 정산`, `n빵 계산기` | strong |
| Sabres & Rails | `남북전쟁 게임` | `턴제 전략 게임`, `역사 전략 게임` | medium |
| Shogiful | `쇼기` (title: 쇼기 앱) | `일본 장기`, `쇼기 룰`, `쇼기 ai`, `박보장기` | strong |
| Soon. | `디데이 앱` | `아이폰 디데이 위젯`, `디데이 계산기`, `커플 디데이 앱`, `수능 디데이` | strong |
| Tare | `논리 퍼즐` | `머리 쓰는 게임`, `두뇌 게임`, `저울 문제` | strong |
| Taskful Day | `투두리스트 앱` | `할일 관리 앱`, `플래너 앱`, `일정 관리 앱`, `맥북 투두리스트 앱` | strong |
| WanderWiki | `위키백과 앱` | `상식 앱`, `위키백과 랜덤`, `오늘의 상식` | medium |
| Whileback | `집안일 관리 앱` | `마지막으로 언제`, `필터 교체주기`, `엔진오일 교체주기` | medium (the exact job, 마지막으로 언제 했지, is an established App Store category) |
| Xiangqiful | `중국장기` | `중국장기 규칙`, `샹치 룰`, `중국장기 한국장기 차이` | medium |
| Goful (unreleased, unlisted) | `바둑 앱` | `바둑 입문`, `사활 문제`, `바둑 배우기 앱` | strong |

Search Console, country Korea (read 2026-12-29, last 3 months): lagerland.app had 0 clicks and 15 impressions; queries `shogiquest`, `random wikipedia page`,
`wikipedia random`. There is no Korean data to write for yet.
Korean App Store search impressions (AppMeta Pulse, all days up to 2026-12-28), highest first: Pawza 2,481, Shogiful 1,805, Observa 1,510, Chessful 1,324, MediaKit 1,260,
GymLogger X 1,182, AfterShift 1,131, Taskful Day 839, RightSplit 738, AllPaid 667.

### Naver

Naver's autocomplete and search hosts tell every automated client to stay out (robots.txt `Disallow: /`, and it names AI retrieval), so they were not read, by any route.
Real Naver volumes need the owner's account: the keyword tool in Naver Search Ads (searchad.naver.com, 도구 > 키워드 도구) gives monthly searches per query. If an export arrives, check
the primary queries above against it before Tier 2.

## Tier 2 keywords (2026-12-30)

Research, store data and raw suggestions: `~/Downloads/githubcode/ko-tier2-research-2026-12-30.md`. Briefs: `_i18n/ko-tier2-brief.md`, `_i18n/ko-tier2-review-brief.md`.

| Page | Primary query | Notes |
|---|---|---|
| guides/workout-app-without-subscription | `헬스 기록 앱 추천` | "without a subscription" isn't searched: it is the page's angle; 플랜핏, 플릭, 번핏, 짐워크 added |
| guides/best-chess-apps-iphone | `체스 앱 추천` | 체스 - 채스 온라인 added |
| guides/best-logic-puzzle-games-iphone | `모바일 퍼즐 게임 추천` | 로직스퀘어 added; nonogram = 네모로직 |
| guides/bill-tracker-without-bank-connection | `구독 관리 앱 추천` | compares AllPaid with 뱅크샐러드, 왓섭, 편한가계부 and 위플 가계부: Rocket Money, Monarch and Copilot aren't sold in Korea. AllPaid is no 가계부 and the page says so |
| guides/best-shogi-apps-iphone | `쇼기 앱 추천` | the kanji-barrier angle fits Korean readers |
| guides/best-xiangqi-apps-iphone | `샹치 게임` | weak demand; 天天象棋 isn't sold in Korea |
| guides/iphone-screen-time-limits (local-only) | `스크린타임 제한` | iOS 27 calls the app limit 허용 시간; no help with getting round a parent's limit |
| guides/shift-calendar-apps (local-only) | `교대근무 캘린더` | not for making a staff roster (근무표 짜기) |
| guides/iphone-countdown-widget (local-only) | `아이폰 디데이 설정` | |
| guides/one-time-purchase-iphone-apps (local-only) | `아이폰 유료 앱 추천` | apps other than games |
| guides/bill-splitting-apps (local-only) | `여행 경비 정산` | 더치페이 앱 추천 has no suggestions; the need is settling a trip |
| guides/iphone-measure-apps (local-only) | `아이폰 줄자` | no twin in any language; Apple's own app first |
| for/shift-workers | `교대근무 건강관리` | no labour-law, no 수면제, no melatonin advice |
| for/apple-health-power-users | `애플워치 건강 앱` | our apps only |
| for/calm-productivity | `생산성 앱` | our apps only: no 추천 |
| for/offline-games | `아이폰 오프라인 게임` | our games only |
| for/indie-ios-developers | `ios 앱 출시` | never 1인, 혼자 |

Competitor prices on guides: typed as in the Korean store (`￦5,500`), read 2026-12-30; a period only where the purchase row names it. Ratings: “5점 만점에 4.8점(평가 27,277개)”.
Section names: 가이드 (/ko/guides/), 사용자별 안내 (/ko/for/).

## Tier 3 keywords (2026-12-30)

Research and Korean store data: `~/Downloads/githubcode/ko-tier3-research-2026-12-30.md`. Briefs: `_i18n/ko-tier3-brief.md`, `-review-brief.md`. Comparisons own the queries with another app's name;
app pages and guides keep theirs. `*` = Korea-only page. Register: 해요체 like the app pages, `llms.reason` lines in 합니다체. Method: the English pages' text was extracted to string files, writers and reviewers edited only the
strings, and a script built the pages (`~/Downloads/githubcode/tools-translation/ko/tier3/`).

| Page | App | Primary query | Secondary queries |
|---|---|---|---|
| alternatives/chess-com | Chessful | `체스닷컴 회원권` | `체스닷컴`, `chess.com 가격`, `chess.com 유료` |
| alternatives/lichess | Chessful | `리체스 분석` | `lichess 분석`, `리체스`, `리체스 퍼즐` |
| alternatives/chessable | Chessful | `체서블 한국어` | `체서블`, `chessable`, `체서블 가격` |
| alternatives/duolingo-chess* | Chessful | `듀오링고 체스` | `듀오링고 체스 무료`, `듀오링고 체스 elo 점수`, `듀오링고 체스 하는법` |
| alternatives/chess-online-dobest* | Chessful | `체스 채스 온라인` | `체스 온라인`, `채스 온라인`, `체스 앱 광고 제거` |
| alternatives/shogi-wars | Shogiful | `쇼기워즈` | `쇼기 워즈`, `shogi wars`, `shogi wars english` |
| alternatives/playok-xiangqi | Xiangqiful | `playok 장기` | `playok`, `playok 중국장기`, `playok 샹치` |
| alternatives/polytopia | Sabres & Rails | `폴리토피아 같은 게임` | `폴리토피아`, `폴리토피아 부족`, `polytopia` |
| alternatives/risk-global-domination | Sabres & Rails | `리스크 게임` | `리스크 보드 게임`, `리스크 보드 게임 방법`, `risk global domination` |
| alternatives/age-of-history* | Sabres & Rails | `에이지 오브 히스토리 3` | `에이지 오브 히스토리2`, `에이지 오브 히스토리`, `age of history 3` |
| alternatives/civilization-6* | Sabres & Rails | `문명6 모바일` | `문명 모바일`, `문명모바일`, `문명 모바일 pc` |
| alternatives/whoop | Observa | `whoop 구독료` | `whoop 가격`, `whoop 구독`, `whoop 밴드` |
| alternatives/oura | Observa | `오우라링 구독료` | `오우라링 구독`, `오우라링 가격`, `오우라링 구독 가격` |
| alternatives/autosleep | Observa | `오토슬립 사용법` | `오토슬립`, `오토슬립 앱`, `애플워치 오토슬립` |
| alternatives/bevel | Observa | `bevel 앱` | `bevel 가격`, `bevel 구독`, `bevel 대체 앱` |
| alternatives/athlytic | Observa | `athlytic` | `athlytic app`, `athlytic price`, `athlytic app cost` |
| alternatives/welltory | Observa | `웰토리` | `welltory`, `welltory app`, `welltory garmin` |
| alternatives/gentler-streak | Observa | `gentler streak 후기` | `gentler streak`, `gentler streak app`, `gentler streak review` |
| alternatives/stresswatch* | Observa | `스트레스워치 후기` | `stresswatch 후기`, `애플워치 스트레스워치`, `스트레스워치 앱` |
| alternatives/sleep-cycle* | Observa | `슬립사이클 무료` | `슬립사이클 가격`, `슬립사이클 후기`, `슬립사이클 애플워치` |
| alternatives/pillow* | Observa | `필로우 앱` | `pillow 앱`, `필로우 수면 앱`, `pillow 수면 추적` |
| alternatives/sleep-routine* | Observa | `슬립루틴 후기` | `슬립루틴 앱`, `슬립루틴`, `에이슬립 슬립루틴` |
| alternatives/condi* | Observa | `컨디 앱` | `애플워치 스트레스`, `condi 앱`, `컨디 앱 가격` |
| alternatives/ringconn* | Observa | `링콘 링` | `링콘 스마트링`, `ringconn`, `ringconn app` |
| alternatives/gyodaewang* | AfterShift | `교대왕 어플` | `교대왕`, `교대왕 앱`, `교대왕 사용법` |
| alternatives/myduty* | AfterShift | `마이듀티 사용법` | `마이듀티`, `마이듀티 앱`, `마이듀티 공유` |
| alternatives/today-duty* | AfterShift | `오늘근무 어플` | `오늘근무`, `오늘근무 앱`, `오늘근무 사용법` |
| alternatives/gyodae-dalryeok* | AfterShift | `교대달력 어플` | `교대달력`, `교대달력 앱`, `포스코 교대달력` |
| alternatives/supershift* | AfterShift | `슈퍼시프트` | `supershift`, `supershift calendar`, `supershift app free` |
| alternatives/rise-sleep-tracker | AfterShift | `rise 수면 앱` | `rise 앱`, `rise sleep`, `rise sleep tracker` |
| alternatives/hevy | LiftLog | `hevy 앱` | `헤비 앱`, `hevy 구독`, `hevy 어플` |
| alternatives/strong-workout-app | GymLogger X | `스트롱 앱` | `strong 앱`, `스트롱 앱 대체`, `스트롱 앱 가격` |
| alternatives/fitbod | GymLogger X | `fitbod 후기` | `fitbod`, `fitbod app`, `fitbod price` |
| alternatives/jefit | GymLogger X | `jefit` | `jefit app`, `jefit apple watch`, `jefit vs hevy` |
| alternatives/stronglifts-5x5 | GymLogger X | `스트롱리프트 5x5 어플` | `스트롱리프트 5x5 루틴`, `스트롱리프트 5x5 후기`, `스트롱리프트 5x5` |
| alternatives/planfit* | LiftLog | `플랜핏 유료 무료 차이` | `플랜핏 가격`, `플랜핏 무료 유료 차이`, `플랜핏 프리미엄 가격` |
| alternatives/fleek* | LiftLog | `플릭 운동 앱` | `플릭 앱`, `플릭 pro 가격`, `플릭 운동 기록` |
| alternatives/burnfit* | LiftLog | `번핏 가격` | `번핏 프로 가격`, `번핏 구독`, `번핏 대체` |
| alternatives/gymwork* | GymLogger X | `짐워크 무료 유료 차이` | `짐워크 가격`, `짐워크 환불`, `짐워크 프로 가격` |
| alternatives/nike-training-club* | LiftLog | `나이키 트레이닝 클럽 후기` | `나이키 트레이닝 클럽 앱`, `나이키 트레이닝 클럽`, `나이키 트레이닝 클럽(ntc)` |
| alternatives/freeletics* | LiftLog | `프리레틱스 후기` | `프리레틱스 루틴`, `프리레틱스`, `프리레틱스 프로그램` |
| alternatives/forest | EarnLock | `포레스트 앱 유료` | `포레스트 앱 사용법`, `포레스트 같은 앱`, `포레스트 앱 가격` |
| alternatives/one-sec | EarnLock | `one sec 앱` | `one sec 대체 앱`, `one sec 가격`, `one sec 무료` |
| alternatives/opal | EarnLock | `opal 앱 후기` | `opal 앱`, `opal 가격`, `opal 대체 앱` |
| alternatives/screenzen | EarnLock | `스크린젠 사용법` | `스크린젠`, `screenzen`, `screenzen app store` |
| alternatives/jomo | EarnLock | `jomo 앱` | `jomo`, `jomo 대체 앱`, `jomo 가격` |
| alternatives/jamgeul-sigan* | EarnLock | `잠글시간 가격` | `잠글시간 유료`, `잠글시간 무료`, `잠글시간 후기` |
| alternatives/turning* | EarnLock | `터닝 앱 후기` | `터닝 앱 사용법`, `터닝 앱`, `터닝 앱 잠금` |
| alternatives/lockchest* | EarnLock | `락체스트 앱` | `락체스트`, `락체스트 가격`, `락체스트 후기` |
| alternatives/appblock* | EarnLock | `앱블록 가격` | `앱블록 사용법`, `앱블록 유료`, `앱블록 후기` |
| alternatives/yeolpumta* | EarnLock | `열품타 사용법` | `열품타 가격`, `열품타 무료`, `열품타 프리미엄 가격` |
| alternatives/focusflight* | EarnLock | `포커스플라이트 유료` | `포커스플라이트 가격`, `포커스플라이트 후기`, `focus flight 비슷한 앱` |
| alternatives/habitica | Taskful Day | `해비티카 사용법` | `해비티카 한글`, `해비티카`, `habitica 같은 앱` |
| alternatives/streaks-app | Taskful Day | `streaks 앱` | `스트릭스 앱`, `streaks 대체 앱`, `streaks 가격` |
| alternatives/productive | Taskful Day | `productive 앱` | `productive 가격`, `productive 대체 앱`, `productive 습관 앱` |
| alternatives/way-of-life | Taskful Day | `way of life 앱` | `way of life 습관 트래커`, `way of life 대체 앱`, `way of life 가격` |
| alternatives/todomate* | Taskful Day | `투두메이트 유료` | `투두메이트 프리미엄 가격`, `투두메이트 대체`, `투두메이트 pc` |
| alternatives/todoist* | Taskful Day | `todoist 무료 유료 차이` | `todoist 가격`, `투두이스트 사용법`, `todoist 무료` |
| alternatives/ticktick* | Taskful Day | `ticktick 유료 무료 차이` | `ticktick 가격`, `ticktick 대체`, `ticktick 사용법` |
| alternatives/structured* | Taskful Day | `structured 앱 후기` | `structured 앱`, `스트럭처드 앱`, `structured 앱 pc` |
| alternatives/microsoft-to-do* | Taskful Day | `마이크로소프트 투두 사용법` | `ms to do 사용법`, `마이크로소프트 투두`, `ms 투두` |
| alternatives/google-tasks* | Taskful Day | `구글 tasks 사용법` | `구글 tasks`, `구글 할일`, `구글 태스크` |
| alternatives/apple-reminders* | Taskful Day | `아이폰 미리알림 사용법` | `아이폰 미리알림`, `아이폰 미리알림 활용`, `아이폰 미리알림 반복` |
| alternatives/things-3* | Taskful Day | `things 3 가격` | `things 3 후기`, `things 3 사용법`, `things 3 앱` |
| alternatives/tiimo* | Taskful Day | `tiimo 가격` | `tiimo 후기`, `tiimo 앱`, `tiimo 무료` |
| alternatives/routinery* | Taskful Day | `루티너리 가격` | `루티너리 무료`, `루티너리 유료`, `루티너리 구독` |
| alternatives/my-routine* | Taskful Day | `마이루틴 유료` | `마이루틴 가격`, `마이루틴 평생 구독`, `마이루틴 무료` |
| alternatives/focus-to-do* | Taskful Day | `포커스 투두 사용법` | `focus to-do 사용법`, `focus to do 유료`, `focus to do 후기` |
| alternatives/countdown-star | Soon. | `카운트다운 스타` | `카운트다운 앱`, `디데이 카운트다운 앱`, `카운트다운 스타 대체` |
| alternatives/days-matter | Soon. | `days matter app` | `days matter`, `days matter widget`, `days matter change language` |
| alternatives/thedaybefore* | Soon. | `더데이비포` | `thedaybefore`, `더데이비포 디데이`, `더데이비포 위젯` |
| alternatives/dday-count* | Soon. | `디데이 카운트 앱` | `디데이 카운트`, `디데이 카운트다운`, `디데이카운트다운` |
| alternatives/daybox* | Soon. | `데이박스` | `daybox`, `d day box`, `데이박스 앱` |
| alternatives/last-time-tracker | Whileback | `마지막으로 언제 앱` | `마지막으로 언제 했지 앱`, `last time 앱`, `last time 마지막으로 언제` |
| alternatives/mycle* | Whileback | `마이클 앱 엔진오일` | `마이클 차계부`, `마이클 앱 후기`, `차계부 앱 추천` |
| alternatives/barabom* | Pawza | `반려동물 건강수첩` | `바라봄`, `바라봄 반려동물`, `바라봄 구독` |
| alternatives/intopet* | Pawza | `인투펫` | `인투펫 등록방법`, `인투펫 ai리포트`, `인투펫 앱` |
| alternatives/handbrake | MediaKit | `핸드브레이크 사용법` | `handbrake 용량 줄이기`, `핸드브레이크 용량 줄이기`, `handbrake 무료` |
| alternatives/pdf-expert | MediaKit | `pdf expert 가격` | `pdf expert 무료 버전`, `pdf expert 대체`, `pdf expert 구독 취소` |
| alternatives/documents-by-readdle | MediaKit | `documents 앱 사용법` | `documents 앱 유료`, `documents 앱 한글`, `documents 앱` |
| alternatives/cloudconvert | MediaKit | `cloudconvert 사용법` | `cloudconvert (클라우드컨버트)`, `cloudconvert`, `cloudconvert mp4` |
| alternatives/convertio | MediaKit | `convertio 안전` | `convertio 무료`, `convertio 사용법`, `컨버티오 가격` |
| alternatives/wondershare-uniconverter | MediaKit | `유니컨버터 가격` | `유니컨버터 무료 버전`, `유니컨버터 워터마크`, `유니컨버터 무료` |
| alternatives/hitpaw-video-converter | MediaKit | `hitpaw 가격` | `hitpaw video converter 무료`, `hitpaw 무료`, `hitpaw 무료 체험` |
| alternatives/imazing-heic-converter | MediaKit | `imazing heic converter` | `imazing heic converter app`, `imazing heic converter online`, `imazing heic converter safe` |
| alternatives/xnconvert | MediaKit | `xnconvert 사용법` | `xnconvert 다운로드`, `xnconvert 무료 다운로드`, `xnconvert pdf to jpg` |
| alternatives/izip | MediaKit | `izip 사용법` | `izip`, `izip pro`, `izip 대체 앱` |
| alternatives/image-size | MediaKit | `이미지 크기 조절 앱` | `이미지 크기 줄이기 앱`, `이미지 크기 변경 앱`, `이미지 크기 변환 앱` |
| alternatives/video-compressor* | MediaKit | `동영상 압축 앱 추천` | `비디오 압축 앱`, `무료 동영상 압축 앱`, `동영상 압축 앱` |
| alternatives/ilovepdf* | MediaKit | `아이러브pdf 무료` | `ilovepdf 프리미엄 가격`, `ilovepdf 사용법`, `아이러브pdf 합치기` |
| alternatives/smallpdf* | MediaKit | `smallpdf 무료` | `smallpdf 무료사용`, `smallpdf 사용법`, `smallpdf 구독취소` |
| alternatives/alpdf* | MediaKit | `알pdf 합치기` | `알pdf 무료`, `알pdf앱`, `알pdf 용량 줄이기` |
| alternatives/bandizip-mac* | MediaKit | `반디집 맥` | `반디집 맥북`, `반디집 맥용`, `반디집 mac` |
| alternatives/the-unarchiver* | MediaKit | `the unarchiver mac` | `the unarchiver`, `the unarchiver download`, `the unarchiver mac os` |
| alternatives/keka* | MediaKit | `맥북 압축프로그램` | `맥 압축 프로그램`, `keka`, `keka download` |
| alternatives/maccy | Clippet | `maccy 사용법` | `maccy 무료`, `maccy 유료`, `maccy 다운로드` |
| alternatives/paste-app | Clippet | `paste 앱` | `paste mac app`, `paste 가격`, `paste 대체` |
| alternatives/raycast | Clippet | `raycast 사용법` | `레이캐스트 사용법`, `레이캐스트 클립보드`, `맥 raycast 사용법` |
| alternatives/clipy* | Clippet | `clipy` | `clipy for mac`, `clipy github`, `clipy macos` |
| alternatives/copyclip* | Clippet | `copyclip mac` | `copyclip`, `copyclip 2`, `copyclip download` |
| alternatives/alfred* | Clippet | `맥 알프레드` | `alfred raycast 비교`, `alfred mac`, `alfred mac os` |
| alternatives/naver-smartboard* | Clippet | `네이버 스마트보드 아이폰` | `네이버 스마트보드`, `네이버 스마트보드 pc`, `아이폰 상용구 키보드` |
| alternatives/brave-browser | OneHander | `브레이브 브라우저 단점` | `브레이브 브라우저`, `브레이브 브라우저 백그라운드`, `브레이브 브라우저 무료` |
| alternatives/safari-video | OneHander | `사파리 pip` | `사파리 pip 안됨`, `아이폰 사파리 pip 안됨`, `사파리 pip 끄기` |
| alternatives/video-lite | OneHander | `비디오 라이트 앱` | `아이폰 비디오 라이트`, `비디오 라이트`, `video lite` |
| alternatives/yubepip | OneHander | `유튜브 pip 앱` | `yubepip`, `yubepip app`, `yubepip pip video player` |
| alternatives/aloha-browser* | OneHander | `알로하 브라우저 후기` | `알로하 브라우저 대체`, `알로하 브라우저`, `aloha 브라우저` |
| alternatives/firefox-focus* | OneHander | `파이어폭스 포커스` | `firefox focus`, `firefox focus download`, `firefox focus features` |
| alternatives/duckduckgo* | OneHander | `덕덕고 브라우저` | `덕덕고`, `덕덕고 후기`, `덕덕고 다운로드` |
| alternatives/naver-whale* | OneHander | `네이버 웨일 모바일` | `웨일 모바일`, `네이버 웨일 모바일 버전`, `웨일 브라우저` |
| alternatives/bobby | AllPaid | `bobby 앱` | `bobby 대체 앱`, `bobby 앱 가격`, `bobby 구독 관리` |
| alternatives/banksalad* | AllPaid | `뱅크샐러드 가계부` | `뱅크샐러드 앱`, `뱅크샐러드 사용법`, `뱅크샐러드 탈퇴` |
| alternatives/whatssub* | AllPaid | `왓섭 앱` | `왓섭`, `왓섭 구독 관리`, `왓섭 구독 해지` |
| alternatives/pyeonhan-gagyebu* | AllPaid | `편한가계부 사용법` | `편한가계부`, `편한가계부 앱`, `편한가계부 pc` |
| alternatives/weple* | AllPaid | `위플 가계부` | `위플가계부`, `위플 가계부 다운로드`, `편한가계부 위플가계부` |
| alternatives/splitwise | RightSplit | `splitwise 사용법` | `splitwise 앱`, `splitwise`, `스플릿와이즈` |
| alternatives/tricount | RightSplit | `tricount` | `tricount app`, `tricount meaning`, `tricount 정산` |
| alternatives/travipocket* | RightSplit | `트라비포켓` | `트라비 포켓`, `트라비포켓 pc`, `트라비포켓 여행 가계부` |
| alternatives/toss-split* | RightSplit | `토스 더치페이` | `토스 정산하기`, `토스 정산`, `토스 모임 정산` |
| alternatives/iphone-measure-app* | Does It Fit? | `아이폰 측정앱` | `아이폰 측정 정확도`, `아이폰 측정`, `아이폰 측정기능` |
| alternatives/camtoplan* | Does It Fit? | `camtoplan` | `camtoplan app`, `camtoplan pro`, `camtoplan 3d scanner` |
| alternatives/ohouse-3d* | Does It Fit? | `오늘의집 3d 인테리어` | `오늘의집 3d 인테리어 사용법`, `오늘의집 3d 가구 시뮬레이터`, `오늘의집 3d 방꾸미기` |
| alternatives/magicplan* | Does It Fit? | `magicplan` | `magicplan app`, `magicplan download`, `magicplan app features` |
| alternatives/two-dots | Millrace | `투닷츠 게임` | `투닷츠`, `two dots`, `투닷츠 같은 게임` |
| alternatives/flow-free | Millrace | `플로우 프리` | `flow free`, `flow free bridges`, `flow free shapes` |
| alternatives/suika-game | Millrace | `수박게임 무료` | `수박게임`, `수박게임 가격`, `수박게임 무료 다운로드` |
| alternatives/threes | Millrace | `threes 게임` | `threes`, `threes 가격`, `threes 무료` |
| alternatives/block-blast* | Millrace | `블록 블라스트 비슷한 게임` | `블록 블라스트`, `블록 블라스트 무료`, `블록블라스트 게임` |
| alternatives/kami-2 | Millrace | `kami 2` | `kami 2 game`, `kami 2 solutions`, `kami 2 가격` |
| alternatives/nonograms-katana | Tare | `네모로직 카타나` | `노노그램 카타나`, `네모로직 카타나 길드`, `네모로직 카타나 던전` |
| alternatives/baba-is-you | Tare | `바바이즈유 모바일` | `바바이즈유 가격`, `바바이즈유 무료`, `바바이즈유` |
| alternatives/logic-square* | Tare | `로직스퀘어` | `네모네모 로직 게임`, `네모네모 로직`, `로직스퀘어 네모로직` |
| alternatives/brain-test* | Tare | `브레인 테스트` | `브레인테스트 게임`, `브레인 테스트 까다로운 퍼즐`, `브레인테스트 올스타` |
| alternatives/lumosity* | Tare | `루모시티` | `루모시티 게임`, `lumosity`, `lumosity app` |
| alternatives/peak* | Tare | `peak 두뇌` | `peak 앱`, `peak 브레인 트레이닝`, `peak 두뇌 게임` |
| alternatives/wikipedia-app | WanderWiki | `위키피디아 앱` | `위키피디아 앱 대체`, `wikipedia 앱 대체`, `위키피디아 랜덤 글` |
| alternatives/kiwix | WanderWiki | `kiwix 사용법` | `kiwix`, `키윅스`, `kiwix wikipedia` |
| alternatives/app-store-connect-web | AppMeta | `앱스토어 커넥트 로그인 안됨` | `앱스토어 커넥트 오류`, `앱스토어 커넥트 홈페이지`, `애플 앱스토어 커넥트` |
| alternatives/fastlane-deliver | AppMeta | `fastlane 사용법` | `fastlane 설치`, `fastlane`, `fastlane github` |
| alternatives/app-store-connect-app | AppMeta Pulse | `app store connect app` | `apple app store connect`, `app store connect log in`, `app store connect 앱` |
| alternatives/revenuecat | AppMeta Pulse | `revenuecat 가격` | `revenuecat 비용`, `revenuecat 사용법`, `revenuecat 후기` |
| alternatives/picsew | Mockly | `긴 스크린샷` | `picsew`, `picsew app`, `picsew pro` |
| alternatives/smpro* | Mockly | `아이폰 목업 앱` | `smpro`, `smpro 목업`, `smpro 가격` |

## Tier 4 keywords (2026-12-30)

Research: `~/Downloads/githubcode/ko-tier4-research-2026-12-30.md` (Google, Bing and Daum for Korea, 1,900 queries). Briefs: `_i18n/ko-tier4-brief.md`, `-review-brief.md`, `-notes.md`. `*` = Korea-only post. Tools: `~/Downloads/githubcode/tools-translation/ko/tier4/`. Register: 합니다체 on every post.
Queries that moved to a post: `무분할 루틴` (LiftLog page), `쇼기 룰` (Shogiful page), `체스 오프닝` (Chessful page), `중국장기 규칙` (Xiangqiful page), `앱스토어 키워드` (AppMeta page), `앱스토어 스크린샷 사이즈` (Mockly page), `맥북 클립보드` (alternatives/clipy).

| Post | App | Primary query | Secondary queries |
|---|---|---|---|
| journal/how-long-to-rest-between-sets | LiftLog | `세트간 휴식시간` | `헬스 세트간 휴식시간`, `세트간 휴식시간 1분`, `세트간 휴식시간 2분` |
| journal/choosing-a-strength-program-you-will-finish | LiftLog | `헬스 분할` | `헬스 분할 추천`, `헬스 3분할`, `상하체 분할` |
| journal/when-to-deload | GymLogger X | `디로딩` | `디로딩 뜻`, `디로딩 주기`, `디로딩 기간` |
| journal/rpe-and-rir-explained | GymLogger X | `rpe 뜻` | `rir 뜻`, `rpe 8 뜻`, `rpe 10 뜻` |
| journal/how-to-estimate-your-one-rep-max | GymLogger X | `1rm 계산기` | `1rm 계산`, `1rm 계산기 공식`, `벤치프레스 1rm 계산기` |
| journal/how-many-steps-a-day-to-aim-for | EarnLock | `하루 걷기` | `하루 걷기 권장량`, `하루 권장 걸음수`, `하루 평균 걸음수` |
| journal/10000-steps-distance-and-time* | EarnLock | `만보 시간` | `만보 걷기 시간`, `만보 거리`, `1만보 거리` |
| journal/big-three-lifts* | GymLogger X | `3대 500` | `3대 500 뜻`, `3대 500 비율`, `3대 500 현실` |
| journal/progressive-overload* | LiftLog | `점진적 과부하` | `점진적 과부하 뜻`, `점진적 과부하 방법`, `점진적 과부하의 원리` |
| journal/full-body-workout-routine* | LiftLog | `무분할 루틴` | `헬스 무분할 루틴`, `무분할 루틴 순서`, `무분할 루틴 추천` |
| journal/beginner-gym-routine* | LiftLog | `헬스 초보 루틴` | `헬스 초보 일주일 루틴`, `남자 헬스 초보 루틴`, `여자 헬스 초보 루틴` |
| journal/sets-per-muscle-per-week* | GymLogger X | `헬스 세트수` | `헬스 주당 세트수`, `헬스 부위별 세트수`, `헬스 하루 세트수` |
| journal/reps-for-muscle-growth* | GymLogger X | `근비대` | `근비대 뜻`, `근비대 스트렝스 차이`, `근비대 횟수` |
| journal/training-with-sore-muscles* | LiftLog | `근육통 운동` | `근육통 있을때 운동`, `근육통 있을때 운동해도 될까`, `근육통 운동 휴식` |
| journal/muscle-recovery-time* | GymLogger X | `근육 회복` | `근육 회복 시간`, `근육 회복 빠르게`, `초과회복` |
| journal/cardio-before-or-after-weights* | GymLogger X | `무산소 유산소` | `무산소 유산소 순서`, `무산소 유산소 차이`, `무산소 유산소 비율` |
| journal/muscle-loss-after-a-break* | LiftLog | `근손실` | `근손실 기간`, `근손실 2주`, `근손실 언제부터` |
| journal/apple-watch-hrv-without-a-baseline | Observa | `hrv 수치` | `hrv 수치 해석`, `hrv 정상 수치`, `hrv 수치 낮으면` |
| journal/resting-heart-rate-by-age* | Observa | `안정시 심박수` | `안정시 심박수 평균`, `안정시 심박수 측정 방법`, `안정시 심박수 50` |
| journal/heart-rate-while-sleeping* | Observa | `수면 심박수` | `수면 심박수 평균`, `수면 심박수 40`, `수면 심박수 50` |
| journal/max-heart-rate-formula* | Observa | `최대심박수` | `최대심박수 계산`, `최대심박수 공식`, `최대심박수 공식 220-나이` |
| journal/heart-rate-zones* | Observa | `존2 심박수` | `존2 심박수 계산`, `존2 러닝`, `존2 심박수 140` |
| journal/blood-oxygen-normal-range* | Observa | `산소포화도 정상` | `산소포화도 정상 범위`, `산소포화도 95`, `산소포화도 낮으면` |
| journal/vo2-max-by-age* | Observa | `최대산소섭취량` | `최대산소섭취량 평균`, `최대산소섭취량 늘리기`, `최대산소섭취량 계산` |
| journal/apple-watch-sleep-tracking* | Observa | `애플워치 수면` | `애플워치 수면측정`, `애플워치 수면 측정 안됨`, `애플워치 수면 측정 오류` |
| journal/apple-watch-blood-pressure* | Observa | `애플워치 혈압` | `애플워치 혈압측정`, `애플워치 혈압 측정 방법`, `애플워치 혈압 정확도` |
| journal/apple-watch-ecg* | Observa | `애플워치 심전도` | `애플워치 심전도 측정`, `애플워치 심전도 측정 안됨`, `애플워치 심전도 양호하지 않은 기록` |
| journal/core-sleep* | Observa | `코어수면` | `코어수면 뜻`, `코어수면 깊은수면 차이`, `코어수면 렘수면 깊은수면` |
| journal/deep-sleep* | Observa | `깊은수면` | `깊은수면 시간`, `깊은수면 비율`, `깊은수면 늘리는법` |
| journal/rem-sleep* | Observa | `렘수면` | `렘수면 뜻`, `렘수면 주기`, `렘수면 시간` |
| journal/sleep-duration-by-age* | Observa | `적정 수면시간` | `나이별 권장 수면시간`, `청소년 권장 수면시간`, `적정 수면시간 6시간` |
| journal/average-sleep-time-in-korea* | Observa | `평균 수면시간` | `한국인 평균 수면시간`, `평균 수면시간 통계`, `청소년 평균 수면시간` |
| journal/sleep-debt* | AfterShift | `수면부채` | `수면부채 뜻`, `수면부채 갚는 법`, `수면부채란` |
| journal/how-long-to-nap* | AfterShift | `낮잠 시간` | `낮잠 시간별 효과`, `낮잠 적정시간`, `최적의 낮잠 시간` |
| journal/how-long-caffeine-lasts* | AfterShift | `카페인 지속시간` | `카페인 반감기`, `커피 카페인 지속시간`, `카페인 100mg 지속시간` |
| journal/how-to-sleep-after-a-night-shift | AfterShift | `야간근무 잠` | `야간근무 잠 안올때`, `야간근무 낮잠`, `야간근무 커피` |
| journal/4-crew-3-shift-schedule* | AfterShift | `4조3교대` | `4조3교대 근무표`, `4조3교대 근무시간`, `4조3교대 근무패턴` |
| journal/4-crew-2-shift-schedule* | AfterShift | `4조2교대` | `4조2교대 근무표`, `4조2교대 근무시간`, `4조2교대 근무방식` |
| journal/3-crew-2-shift-schedule* | AfterShift | `3조2교대` | `3조2교대 근무표`, `3조2교대 근무시간`, `3조2교대 장단점` |
| journal/day-night-off-rotation* | AfterShift | `주야비휴` | `주야비휴 뜻`, `주야비휴 근무표`, `주야비휴 근무시간` |
| journal/2-crew-and-5-crew-shifts* | AfterShift | `2조2교대` | `2조2교대 근무시간`, `2조2교대 근무표`, `2조2교대 3조2교대 차이` |
| journal/nurse-shift-hours* | AfterShift | `간호사 근무시간` | `간호사 3교대 근무시간`, `간호사 데이 근무시간`, `간호사 이브닝 근무시간` |
| journal/night-work-hours-and-pay* | AfterShift | `야간수당` | `야간수당 계산법`, `야간수당 기준`, `야간수당 몇시부터` |
| journal/break-times-at-work* | AfterShift | `휴게시간` | `휴게시간 기준`, `휴게시간 근로시간 포함`, `근로기준법 휴게시간` |
| journal/night-work-health-check* | AfterShift | `야간작업 특수건강진단` | `야간작업 특수건강진단 대상`, `야간작업 특수건강진단 주기`, `야간작업 특수건강진단 항목` |
| journal/is-night-work-bad-for-you* | AfterShift | `야간근무 건강` | `야간근무 수명`, `밤낮 바뀌면 암`, `밤낮 바뀌면 수명` |
| journal/reset-your-body-clock* | AfterShift | `수면패턴 바꾸기` | `수면패턴 바꾸기 밤샘`, `밤낮 바뀜`, `생체시계` |
| journal/puppy-and-kitten-vaccination-schedule | Pawza | `강아지 예방접종` | `강아지 예방접종 주기`, `강아지 예방접종 순서`, `강아지 예방접종 몇차까지` |
| journal/pet-medical-records-what-to-keep | Pawza | `강아지 예방접종 증명서` | `강아지 예방접종 증명서 발급`, `강아지 예방접종 증명서 온라인 발급`, `강아지 광견병 예방접종 증명서` |
| journal/cat-vaccination-schedule* | Pawza | `고양이 백신` | `고양이 백신 접종 시기`, `고양이 백신 종류`, `고양이 백신 주기` |
| journal/dog-combination-vaccine-types* | Pawza | `강아지 종합백신` | `강아지 종합백신 dhppl`, `강아지 종합백신 4종`, `강아지 종합백신 주기` |
| journal/rabies-shots-for-dogs* | Pawza | `광견병 예방접종` | `광견병 예방접종 주기`, `광견병 예방접종 비용`, `광견병 예방접종 증명서` |
| journal/dog-registration-and-microchip* | Pawza | `동물등록` | `동물등록 방법`, `강아지 내장칩 비용`, `동물등록 변경신고` |
| journal/heartworm-prevention* | Pawza | `강아지 심장사상충` | `강아지 심장사상충 약`, `강아지 심장사상충 약 주기`, `강아지 심장사상충 증상` |
| journal/heartworm-in-cats* | Pawza | `고양이 심장사상충` | `고양이 심장사상충 약`, `고양이 심장사상충 주기`, `고양이 심장사상충 증상` |
| journal/deworming-schedule* | Pawza | `강아지 구충제` | `강아지 구충제 주기`, `강아지 구충제 종류`, `강아지 구충제 범위` |
| journal/ticks-on-dogs* | Pawza | `강아지 진드기` | `강아지 진드기 제거`, `강아지 진드기 제거 방법`, `강아지 진드기 물렸을 때` |
| journal/dog-and-cat-health-checks* | Pawza | `강아지 건강검진` | `강아지 건강검진 주기`, `강아지 건강검진 금식`, `강아지 건강검진 항목` |
| journal/dog-and-cat-age-chart* | Pawza | `강아지 나이` | `강아지 나이 계산법`, `강아지 나이 사람 나이`, `강아지 나이 계산표` |
| journal/dog-and-cat-breathing-rate* | Pawza | `강아지 호흡` | `강아지 호흡수`, `강아지 정상 호흡수`, `강아지 호흡수 40회` |
| journal/dog-and-cat-ideal-weight* | Pawza | `강아지 몸무게` | `강아지 적정 몸무게`, `강아지 평균 몸무게`, `강아지 몸무게 예측` |
| journal/vet-fees-in-korea* | Pawza | `동물병원 진료비` | `동물병원 진료비 공개`, `동물병원 진료비 비교`, `동물병원 진료비 게시` |
| journal/how-often-to-change-sheets-and-air-filters | Whileback | `청소 주기` | `청소 주기표`, `수건 세탁 주기`, `에어컨 필터 교체 주기` |
| journal/how-often-to-wash-bedding* | Whileback | `이불 빨래` | `이불 빨래 주기`, `이불 빨래 하는법`, `이불 빨래 세탁기 용량` |
| journal/air-conditioner-filter-cleaning* | Whileback | `에어컨 필터 청소` | `에어컨 필터 청소 방법`, `에어컨 필터 청소 주기`, `에어컨 필터 청소 안하면` |
| journal/washing-machine-drum-cleaning* | Whileback | `세탁조 청소` | `세탁조 청소 방법`, `세탁조 청소 과탄산소다`, `세탁조 청소 주기` |
| journal/humidifier-cleaning* | Whileback | `가습기 청소` | `가습기 청소 방법`, `가습기 청소 주기`, `가습기 청소 구연산` |
| journal/dryer-and-dishwasher-cleaning* | Whileback | `건조기 청소` | `건조기 청소 방법`, `건조기 필터 청소`, `건조기 열교환기 청소` |
| journal/bathroom-and-drain-cleaning* | Whileback | `화장실 청소` | `화장실 청소 방법`, `화장실 청소 순서`, `화장실 청소 주기` |
| journal/sharing-housework* | Whileback | `집안일 분담` | `집안일 분담 표`, `집안일 분담 비율`, `집안일 리스트` |
| journal/appliance-lifespan* | Whileback | `에어컨 수명` | `시스템 에어컨 수명`, `냉장고 수명`, `김치냉장고 수명` |
| journal/smoke-alarm-and-extinguisher-replacement* | Whileback | `소화기 유효기간` | `소화기 유효기간 지나면`, `소화기 유효기간 연장`, `소화기 폐기` |
| journal/engine-oil-change-interval* | Whileback | `엔진오일 교환주기` | `엔진오일 교환주기 1년`, `엔진오일 교환주기 가혹조건`, `엔진오일 교환주기 하이브리드` |
| journal/tyre-replacement* | Whileback | `타이어 교체주기` | `타이어 교체주기 km`, `타이어 교체주기 5년`, `타이어 제조일자 보는법` |
| journal/car-parts-replacement* | Whileback | `자동차 소모품` | `자동차 소모품 교체주기표`, `자동차 배터리 교체주기`, `와이퍼 교체주기` |
| journal/water-and-air-filter-replacement* | Whileback | `정수기 필터 교체` | `정수기 필터 교체 주기`, `정수기 필터 교체 안하면`, `정수기 필터 교체 방법` |
| journal/when-to-replace-household-items* | Whileback | `수세미 교체` | `수세미 교체 주기`, `수세미 교체 시기`, `설거지 수세미 교체 주기` |
| journal/cosmetics-expiry-dates* | Whileback | `화장품 유통기한` | `화장품 유통기한 지난거`, `화장품 유통기한 확인`, `화장품 유통기한 보는법` |
| journal/houseplant-watering* | Whileback | `화분 물주기` | `화분 물주기 표`, `화분 물주기 방법`, `화분 물주기 수돗물` |
| journal/public-holidays-2027* | Soon. | `2027 공휴일` | `2027년 공휴일`, `2027 공휴일 달력`, `2027 공휴일 수` |
| journal/substitute-holidays* | Soon. | `대체공휴일` | `대체공휴일 기준`, `대체공휴일 적용 대상`, `대체공휴일 휴일수당` |
| journal/seollal-and-chuseok-2027* | Soon. | `2027년 설날` | `2027 설날 연휴`, `2027년 설날 날짜`, `2027년 추석` |
| journal/suneung-2028* | Soon. | `2028 수능` | `2028 수능 날짜`, `2028 수능 개편안`, `2028 수능 과목` |
| journal/how-to-count-anniversaries* | Soon. | `기념일 계산` | `기념일 계산기`, `기념일 계산법`, `커플 기념일 계산기` |
| journal/baby-100-days-and-first-birthday* | Soon. | `아기 백일` | `아기 백일 계산기`, `아기 백일 계산법`, `아기 백일 날짜 계산법` |
| journal/wedding-anniversary-names* | Soon. | `결혼기념일` | `결혼기념일 이름`, `결혼 기념일 명칭`, `은혼식 금혼식` |
| journal/sixtieth-and-seventieth-birthdays* | Soon. | `환갑 나이` | `환갑 나이 계산`, `환갑 나이 몇년생`, `환갑 나이 만나이` |
| journal/military-discharge-date* | Soon. | `전역일 계산` | `전역일 계산기`, `육군 전역일 계산기`, `군대 전역일 계산기` |
| journal/auspicious-moving-days-2027* | Soon. | `손없는날 2027` | `2027년 손없는날 달력`, `손없는날 2027 1월`, `손없는날 2027 2월` |
| journal/moving-checklist* | Soon. | `이사 체크리스트` | `이사 준비 체크리스트`, `이사 준비 순서`, `원룸 이사 체크리스트` |
| journal/travel-packing-list* | Soon. | `여행 준비물 체크리스트` | `해외 여행 준비물 체크리스트`, `일본 여행 준비물 체크리스트`, `국내 여행 준비물 체크리스트` |
| journal/passport-validity* | Soon. | `여권 유효기간` | `여권 유효기간 6개월 미만`, `여권 유효기간 6개월 미만 일본`, `여권 유효기간 만료 재발급` |
| journal/car-inspection-dates* | Soon. | `자동차검사 기간` | `자동차검사 기간 지나면`, `자동차검사 과태료`, `자동차검사 기간 조회` |
| journal/licence-renewal-period* | Soon. | `운전면허 갱신기간` | `운전면허 갱신기간 확인`, `운전면허 갱신기간 초과`, `운전면허 갱신기간 지나면` |
| journal/fridge-measurements* | Does It Fit? | `냉장고 사이즈` | `냉장고 사이즈 재는 법`, `키친핏 냉장고 사이즈`, `양문형 냉장고 크기` |
| journal/washer-and-dryer-measurements* | Does It Fit? | `세탁기 사이즈` | `드럼 세탁기 사이즈`, `통돌이 세탁기 사이즈`, `건조기 사이즈` |
| journal/sofa-measurements* | Does It Fit? | `소파 사이즈` | `3인용 소파 사이즈`, `4인용 소파 사이즈`, `2인용 소파 사이즈` |
| journal/door-and-elevator-sizes* | Does It Fit? | `엘리베이터 크기` | `아파트 엘리베이터 크기`, `8인승 엘리베이터 크기`, `15인승 엘리베이터 크기` |
| journal/bed-and-mattress-sizes* | Does It Fit? | `침대 사이즈` | `침대 사이즈 표`, `매트리스 사이즈`, `슈퍼싱글 사이즈` |
| journal/duvet-sizes* | Does It Fit? | `이불 사이즈` | `이불 사이즈 표`, `슈퍼싱글 이불 사이즈`, `퀸 이불 사이즈` |
| journal/tv-sizes-and-viewing-distance* | Does It Fit? | `tv 사이즈` | `tv 크기`, `tv 시청거리`, `tv 사이즈 재는법` |
| journal/pyeong-to-square-metres* | Does It Fit? | `평수 계산` | `1평 크기`, `59제곱미터 평수`, `84제곱미터 평수` |
| journal/parcel-size-measuring* | Does It Fit? | `택배 사이즈` | `택배 사이즈 재는법`, `택배 규격`, `우체국 택배 크기` |
| journal/carry-on-suitcase-size* | Does It Fit? | `기내용 캐리어 사이즈` | `기내용 캐리어 사이즈 20인치`, `기내용 캐리어 사이즈 24인치`, `기내용 캐리어 사이즈 규정` |
| journal/find-every-recurring-charge | AllPaid | `정기결제 확인` | `카드 정기결제 확인`, `구글 정기결제 확인`, `네이버페이 정기결제 확인` |
| journal/how-to-organize-bills-each-month | AllPaid | `자동이체 날짜` | `자동이체 날짜 추천`, `자동이체 날짜 변경`, `자동이체 날짜 지나면` |
| journal/apple-charges-explained* | AllPaid | `애플 결제` | `애플 결제내역 확인`, `애플 결제 내역`, `애플 결제 취소` |
| journal/credit-card-billing-dates* | AllPaid | `카드 결제일` | `결제일별 이용기간`, `카드 결제일 추천`, `카드 결제일 변경` |
| journal/direct-debit-on-weekends* | AllPaid | `자동이체 주말` | `자동이체 공휴일`, `자동이체 주말이면`, `월세 자동이체 주말` |
| journal/missed-card-payment* | AllPaid | `카드 연체` | `카드 연체 1일`, `카드 연체 5일`, `카드 연체 기준` |
| journal/missed-electricity-or-gas-bill* | AllPaid | `전기요금 미납` | `전기요금 미납 단전`, `전기요금 연체료`, `전기세 미납` |
| journal/missed-phone-bill* | AllPaid | `휴대폰 요금 미납` | `휴대폰 요금 미납 정지`, `휴대폰 요금 미납 몇개월`, `휴대폰 요금 미납 정지 해제` |
| journal/fixed-costs-list* | AllPaid | `고정지출` | `고정지출 항목`, `고정지출 뜻`, `고정지출 종류` |
| journal/average-living-costs* | AllPaid | `1인가구 생활비` | `1인가구 생활비 평균`, `1인가구 한달 생활비`, `생활비 평균` |
| journal/tax-payment-calendar-2027* | AllPaid | `재산세 납부기간` | `7월 재산세 납부기간`, `9월 재산세 납부기간`, `주민세 납부기간` |
| journal/car-tax-yearly-payment* | AllPaid | `자동차세 연납` | `자동차세 연납 신청 기간`, `자동차세 연납 할인율`, `자동차세 연납 신청방법` |
| journal/how-much-to-tip-in-the-us | RightSplit | `미국 팁` | `미국 팁 문화`, `미국 팁 얼마`, `미국 팁 비율` |
| journal/tipping-in-europe* | RightSplit | `유럽 팁` | `유럽 팁문화`, `프랑스 팁`, `이탈리아 팁` |
| journal/tipping-in-southeast-asia* | RightSplit | `태국 팁` | `태국 팁 문화`, `태국 팁 얼마`, `태국 팁 달러` |
| journal/splitting-evenly-and-rounding* | RightSplit | `n빵` | `n빵 뜻`, `n빵 다른말`, `n빵 엑셀` |
| journal/living-costs-as-a-couple* | RightSplit | `부부 생활비` | `부부 생활비 평균`, `부부 생활비 통장`, `부부 생활비 관리` |
| journal/group-dues* | RightSplit | `모임 회비` | `모임 회비 관리`, `모임 회비 엑셀`, `모임 회비 결산` |
| journal/splitting-fuel-costs* | RightSplit | `기름값 계산` | `기름값 계산법`, `주행거리 기름값 계산`, `키로당 기름값 계산` |
| journal/what-an-iphone-app-can-actually-block | EarnLock | `아이폰 앱 제한` | `아이폰 앱 제한 시간`, `아이폰 앱 제한 설정`, `아이폰 앱 제한 기능` |
| journal/average-screen-time* | EarnLock | `스마트폰 사용시간` | `스마트폰 사용시간 평균`, `스마트폰 사용시간 통계`, `청소년 평균 스마트폰 사용시간` |
| journal/smartphone-dependency-scale* | EarnLock | `스마트폰 과의존 척도` | `스마트폰 과의존 검사`, `스마트폰 과의존 척도 결과`, `스마트폰 과의존 척도 고위험 사용자군` |
| journal/screen-time-not-working* | EarnLock | `스크린타임 비밀번호` | `스크린타임 비밀번호 분실`, `스크린타임 비밀번호 변경`, `스크린타임 비밀번호 재설정` |
| journal/digital-detox* | EarnLock | `디지털 디톡스` | `디지털 디톡스 뜻`, `디지털 디톡스 방법`, `디지털 디톡스 효과` |
| journal/dopamine-detox* | EarnLock | `도파민 디톡스` | `도파민 디톡스 뜻`, `도파민 디톡스 방법`, `도파민 디톡스 효과` |
| journal/short-videos-and-the-brain* | EarnLock | `숏폼 중독` | `숏폼 중독 뇌`, `숏폼 중독 해결`, `숏폼 중독 문제점` |
| journal/youtube-tiktok-instagram-time-limits* | EarnLock | `유튜브 시간 제한` | `유튜브 시간 제한 해제`, `유튜브 시간 제한 설정`, `유튜브 쇼츠 시간 제한` |
| journal/iphone-grayscale* | EarnLock | `아이폰 흑백` | `아이폰 흑백모드`, `아이폰 흑백모드 해제`, `아이폰 흑백 설정` |
| journal/resolutions-and-the-fitness-app-trap | Taskful Day | `새해 목표` | `새해 목표 세우기`, `새해 목표 예시`, `새해 목표 리스트` |
| journal/eisenhower-matrix* | Taskful Day | `아이젠하워 매트릭스` | `아이젠하워 매트릭스 예시`, `아이젠하워 매트릭스 뜻`, `아이젠하워 매트릭스 사용법` |
| journal/how-long-to-form-a-habit* | Taskful Day | `습관 만들기` | `습관 만들기 기간`, `습관 만들기 표`, `습관 21일` |
| journal/how-to-make-a-to-do-list* | Taskful Day | `투두리스트` | `투두리스트 작성법`, `투두리스트 양식`, `투두리스트 뜻` |
| journal/time-boxing* | Taskful Day | `타임박스` | `타임박스 플래너`, `타임박스 플래너 사용법`, `타임박스 플래너 양식` |
| journal/how-to-stop-procrastinating* | Taskful Day | `미루는 습관` | `미루는 습관 고치는 법`, `미루는 습관 극복하기`, `미루는 습관 adhd` |
| journal/how-to-plan-your-day* | Taskful Day | `하루 계획표` | `하루 계획표 짜기`, `하루 계획표 만들기`, `하루 계획표 양식` |
| journal/mandalart* | Taskful Day | `만다라트` | `만다라트 계획표`, `만다라트 뜻`, `만다라트 작성법` |
| journal/compress-a-video-for-email | MediaKit | `메일 첨부 용량` | `네이버 메일 첨부 용량`, `구글 메일 첨부 용량`, `아웃룩 메일 첨부 용량` |
| journal/compress-video-without-losing-quality* | MediaKit | `동영상 압축` | `동영상 압축 방법`, `동영상 압축 용량 줄이기`, `화질 저하 없이 동영상 용량 줄이기` |
| journal/iphone-video-file-size* | MediaKit | `아이폰 동영상 용량` | `아이폰 동영상 용량 줄이기`, `아이폰 동영상 용량 확인`, `아이폰 동영상 용량 압축` |
| journal/heic-to-jpg-on-iphone* | MediaKit | `아이폰 heic` | `아이폰 heic jpg 변환`, `아이폰 heic jpg 설정`, `아이폰 heic 끄기` |
| journal/mov-to-mp4* | MediaKit | `mov mp4 변환` | `mov mp4 변환 맥북`, `mov mp4 변환 아이폰`, `mov mp4 변환 무료` |
| journal/mkv-to-mp4* | MediaKit | `mkv mp4 변환` | `mkv mp4 변환 무료`, `mkv mp4 변환 자막`, `mkv mp4 변환 프로그램` |
| journal/webp-to-jpg* | MediaKit | `webp jpg 변환` | `webp jpg 변환 방법`, `webp jpg 일괄 변환`, `webp 파일 jpg 변환` |
| journal/h264-or-h265* | MediaKit | `hevc 코덱` | `h264 h265 차이`, `h264 h265 화질 차이`, `h265 코덱` |
| journal/extract-audio-from-video* | MediaKit | `동영상 음성 추출` | `동영상 음성 추출 무료`, `동영상 음성 추출 방법`, `동영상 음성 추출 아이폰` |
| journal/merge-pdfs-on-iphone-and-mac* | MediaKit | `pdf 파일 합치기` | `pdf 파일 합치기 방법`, `pdf 파일 합치기 무료`, `아이폰 pdf 합치기` |
| journal/split-pdf* | MediaKit | `pdf 나누기` | `pdf 나누기 방법`, `pdf 나누기 무료`, `pdf 분할` |
| journal/compress-pdf* | MediaKit | `pdf 용량 줄이기` | `pdf 용량 줄이기 방법`, `pdf 용량 줄이기 무료`, `pdf 용량 줄이기 맥` |
| journal/pdf-password* | MediaKit | `pdf 비밀번호 설정` | `pdf 비밀번호 설정 방법`, `pdf 비밀번호 설정 해제`, `pdf 비밀번호 설정 무료` |
| journal/photos-to-pdf* | MediaKit | `사진 pdf 변환` | `사진 pdf 변환 방법`, `사진 pdf 변환 무료`, `아이폰 사진 pdf 변환` |
| journal/compress-images* | MediaKit | `이미지 용량 줄이기` | `이미지 용량 줄이기 아이폰`, `이미지 용량 줄이기 무료`, `이미지 용량 줄이기 50kb` |
| journal/resize-images* | MediaKit | `사진 크기 조절` | `사진 크기 조절 cm`, `사진 크기 조절 픽셀`, `사진 크기 조절 mm` |
| journal/remove-photo-metadata* | MediaKit | `사진 위치정보` | `사진 위치정보 삭제`, `사진 위치정보 끄기`, `사진 위치정보 확인` |
| journal/garbled-korean-file-names* | MediaKit | `맥 자소분리` | `맥 한글 자소분리 해결법`, `맥 자소분리 프로그램`, `맥 윈도우 한글 자소분리` |
| journal/open-rar-files* | MediaKit | `rar 압축풀기` | `rar 압축풀기 mac`, `rar 압축풀기 맥북`, `rar 압축풀기 모바일` |
| journal/iphone-clipboard-history | Clippet | `아이폰 클립보드` | `아이폰 클립보드 보는법`, `아이폰 클립보드 내역 보기`, `아이폰 클립보드 히스토리` |
| journal/mac-clipboard-history | Clippet | `맥북 클립보드` | `맥북 클립보드 보는법`, `맥북 클립보드 히스토리`, `맥북 클립보드 확인` |
| journal/iphone-paste-permission* | Clippet | `아이폰 붙여넣기` | `아이폰 붙여넣기 허용`, `아이폰 붙여넣기 허용 끄기`, `아이폰 붙여넣기 안됨` |
| journal/paste-without-formatting* | Clippet | `서식 없이 붙여넣기` | `서식 없이 붙여넣기 단축키`, `서식 없이 붙여넣기 맥`, `맥북 서식 없이 붙여넣기` |
| journal/mac-screenshots* | Clippet | `맥북 캡쳐` | `맥북 캡쳐 단축키`, `맥북 캡쳐 저장위치`, `맥북 캡쳐 클립보드` |
| journal/iphone-text-replacement* | Clippet | `아이폰 텍스트 대치` | `아이폰 텍스트 대치 모음`, `아이폰 텍스트 대치 안됨`, `아이폰 텍스트 대치 하는 법` |
| journal/fullscreen-web-video-on-iphone | OneHander | `유튜브 pip 안됨` | `아이폰 유튜브 pip 안됨`, `유튜브 pip 안됨 아이폰`, `유튜브 pip 모드 안됨` |
| journal/left-handed-iphone-settings | OneHander | `아이폰 왼손` | `아이폰 왼손잡이`, `아이폰 왼손잡이 설정`, `아이폰 왼손 모드` |
| journal/one-handed-iphone* | OneHander | `아이폰 한손 모드` | `아이폰 한손 모드 끄기`, `아이폰 한손 모드 하는 법`, `아이폰 한손 모드 사용법` |
| journal/shogi-rules* | Shogiful | `쇼기 룰` | `일본 쇼기 룰`, `쇼기 규칙`, `일본장기 규칙` |
| journal/making-shogi-readable-without-kanji | Shogiful | `쇼기 기물` | `쇼기 기물 점수`, `쇼기 기물 가치`, `쇼기 말 이름` |
| journal/shogi-and-janggi-differences* | Shogiful | `쇼기 장기 차이` | `장기 쇼기 차이`, `쇼기 한국장기 차이`, `장기 체스 차이` |
| journal/30-chess-mistake-motifs | Chessful | `체스 전술` | `체스 전술 종류`, `체스 전술 전략 차이`, `체스 포크` |
| journal/chess-rules* | Chessful | `체스 규칙` | `체스 규칙 정리`, `체스 기본 규칙`, `체스 룰` |
| journal/chess-pieces* | Chessful | `체스 말` | `체스 말 이름`, `체스 말 이동 규칙`, `체스 말 종류` |
| journal/en-passant* | Chessful | `앙파상` | `앙파상 뜻`, `앙파상 조건`, `체스 앙파상` |
| journal/castling* | Chessful | `캐슬링` | `캐슬링 조건`, `캐슬링 뜻`, `캐슬링 하는법` |
| journal/stalemate-and-draws* | Chessful | `스테일메이트` | `스테일메이트 뜻`, `스테일메이트 조건`, `스테일메이트 체크메이트 차이` |
| journal/checkmate-patterns* | Chessful | `체스 체크메이트` | `체스 체크메이트 종류`, `체스 체크메이트 뜻`, `체스 체크메이트 조건` |
| journal/chess-openings-for-beginners* | Chessful | `체스 오프닝` | `체스 오프닝 추천`, `체스 오프닝 종류`, `체스 오프닝 정리` |
| journal/london-system* | Chessful | `런던 시스템` | `런던 시스템 순서`, `런던 시스템 하는 법`, `런던 시스템 오프닝` |
| journal/italian-game* | Chessful | `이탈리안 게임` | `이탈리안 게임 메인라인`, `이탈리안 게임 나이트 어택`, `이탈리안 게임 트랩` |
| journal/sicilian-defence* | Chessful | `시실리안 디펜스` | `시실리안 디펜스 종류`, `시실리안 디펜스 드래곤`, `시실리안 디펜스 나이도프` |
| journal/how-to-win-at-chess* | Chessful | `체스 이기는 법` | `체스 이기는법`, `체스 빨리 이기는 법`, `체스 무조건 이기는 법` |
| journal/chess-rating* | Chessful | `체스 레이팅` | `체스 레이팅 수준`, `체스 레이팅 1000 수준`, `체스 레이팅 1500 수준` |
| journal/chess-notation* | Chessful | `체스 기보` | `체스 기보 표기법`, `체스 기보 읽는법`, `체스 기보법` |
| journal/xiangqi-rules-for-chess-players | Xiangqiful | `중국장기 규칙` | `중국장기 룰`, `중국장기 한국장기 차이`, `중국장기 두는법` |
| journal/logic-quiz* | Tare | `논리 퀴즈` | `논리 퀴즈 모음`, `어려운 논리 퀴즈`, `논리 퀴즈 푸는 법` |
| journal/river-crossing-puzzles* | Tare | `강건너기` | `강건너기 문제`, `강건너기 게임`, `강건너기 게임 정답` |
| journal/tower-of-hanoi* | Millrace | `하노이의 탑` | `하노이의 탑 공식`, `하노이의 탑 규칙`, `하노이의 탑 64개` |
| journal/puzzle-games-without-ads-or-lives | Millrace | `광고 없는 게임` | `광고없는 게임 추천`, `광고 없는 무료 게임`, `아이폰 광고 없는 게임` |
| journal/offline-strategy-games-iphone-no-ads | Sabres & Rails | `턴제 게임 추천` | `턴제 게임 추천 모바일`, `모바일 턴제 게임 추천`, `턴제 전략 게임 추천` |
| journal/american-civil-war* | Sabres & Rails | `미국 남북전쟁` | `미국 남북전쟁 요약`, `미국 남북전쟁 원인`, `미국 남북전쟁 기간` |
| journal/gettysburg* | Sabres & Rails | `게티즈버그` | `게티즈버그 연설`, `게티즈버그 전투`, `게티즈버그 연설문` |
| journal/civil-war-and-shinmiyangyo* | Sabres & Rails | `신미양요` | `신미양요 원인`, `신미양요 결과`, `신미양요 병인양요` |
| journal/how-to-find-interesting-wikipedia-articles | WanderWiki | `재미있는 상식` | `재미있는 상식 이야기`, `재미있는 과학 상식`, `알면 재미있는 상식` |
| journal/app-store-connect-api-key-setup | AppMeta | `app store connect api key` | `app store connect api key p8`, `app store connect api key roles`, `app store connect api key permissions` |
| journal/app-store-keyword-field-100-characters | AppMeta | `앱스토어 키워드` | `앱스토어 키워드 최적화`, `앱스토어 키워드 분석`, `앱스토어 검색 키워드` |
| journal/app-store-screenshot-review-guidelines-explained | Mockly | `앱스토어 스크린샷 사이즈` | `ios 앱스토어 스크린샷 사이즈`, `애플 앱스토어 스크린샷 사이즈`, `앱스토어 스크린샷 규격` |
| journal/how-to-calculate-mrr-for-app-store-subscriptions | AppMeta Pulse | `mrr 계산` | `mrr 계산기`, `mrr arr`, `이탈률 계산` |
| journal/app-store-commission-in-korea* | AppMeta Pulse | `애플 수수료` | `애플 수수료 30`, `애플 수수료 15`, `애플 수수료 인하` |
| journal/app-review-time-and-rejections* | AppMeta | `앱 심사` | `앱 심사 기간`, `앱 심사 거절`, `앱 심사 대기 중` |
| journal/apple-developer-account* | AppMeta | `애플 개발자 계정` | `애플 개발자 계정 비용`, `애플 개발자 등록`, `애플 개발자 등록 무료` |

## Content that needs care in Korea

- Sabres & Rails: 남북 also means the two Koreas. Title and first mention say 미국 남북전쟁; never 남북 alone, never 북한 / 남한 vocabulary.
- Shogiful, Xiangqiful: every Korean knows 장기 (Korean chess). Explain shogi and xiangqi by what the English page says, with the words Koreans use for janggi pieces and moves; add no
  comparison with 한국장기 the English page or the app does not support. "You don't need to read the characters" is a real selling point here (한자).
- Goful: readers know 바둑. Don't explain the game as for newcomers.
- RightSplit: no tipping in Korea, prices include tax. Tip features are for trips abroad; the everyday cases are 회식 and 여행 정산. The app has no 토스, 카카오페이 or 계좌이체 link: never suggest it.
- AllPaid: Korean bills are mostly 자동이체 or 카드 자동결제. Add no payment feature the app lacks; it connects to no bank or 마이데이터.
- AfterShift: melatonin is a prescription medicine in Korea. Never suggest buying or taking it.
- EarnLock: 중독 only inside the searched phrase 스마트폰 중독 방지; no treatment or cure claim.
- Pawza: 심장사상충, 광견병 are what owners look for, but add no veterinary or legal claim (동물등록) the English page lacks.
- Health and money pages: keep every caveat (의료 조언이 아니에요 / 의료 조언이 아닙니다). No 효과, 개선 or 치료 promise.
- Privacy pages: 개인정보 처리방침 as the title. Add no reference to Korean law the English lacks.

## Screenshots

Korean sets already in `assets/screenshots/<slug>/ko/` for 23 apps (placed 2026-10-28 and later). English set for MediaKit, Mockly and OneHander: no Korean set exists.

## Tells to cut in Korean (TRANSLATION.md 8.2, plus what reviews find)

- Openers and closers: 오늘날 빠르게 변화하는, 자세히 알아보겠습니다, 살펴보겠습니다, 결론적으로, ~라고 할 수 있습니다, 뿐만 아니라, 핵심적인, ~의 세계로, 지금 바로 시작하세요.
- Sales words: 완벽한, 강력한, 혁신적인, 놀라운, 차별화된, 스마트하게, 손쉽게, 간편하게, 한눈에 (at most once), 다양한, 맞춤형, 최적의, 원활한.
- Translationese: ~을 통해, ~에 대한, ~를 제공합니다, ~를 가지고 있습니다, ~할 수 있도록 도와줍니다, ~하는 것은 ~입니다, 그것은 / 이것은 at the start, 되어집니다 and other double passives, -들 on things, ~의 ~의 ~의,
  ~할 수 있어요 in every sentence, 가장 ~한 것 중 하나.
- The "X가 아니라 Y예요" reveal, "~ 없이, ~ 없이, ~ 없이" triads, one-line closers.
- Endings: five sentences in a row on ~해요. Vary with ~돼요, ~이에요, ~거든요, noun endings in lists; one form per list.

- From the strings review (2026-12-29): "독립 Apple 앱 스튜디오" (reads as Apple's own; write 독립 앱 스튜디오), "모든 인사이트 뒤에 있는 방법", "데이터 경제에서 빠지고 싶은", a label with the name in front of
  a colon ("{name}: 선택하는 이유") where "{name} 앱을 고르는 이유" works, "-용" for people (교대근무자용 → 교대근무자를 위한 앱), "거기에 먼저 반영돼요", 지원받기 as a link, 작게 느껴지는, "비교 읽기" (비교 보기).
- **Particle trick:** after an app name write "앱" and hang the particle on it: "Observa 앱은", "Soon. 앱을", "GymLogger X 앱으로". It works for every name, and Soon.'s full stop never meets a particle.

## Decided in the setup reviews

- **비밀번호**, not Apple's 암호, except inside an Apple label: it is what Korean readers say.
- **화면 속 화면(PIP)** at first mention: Apple writes only 화면 속 화면, Koreans search PIP.
- RightSplit has no Korean Siri phrases (no AppShortcuts catalog): never print a Korean command for it. Chessful, Shogiful, Xiangqiful, Goful, Sabres & Rails, Millrace, Tare and GymLogger X have no Siri phrases either.
- OneHander is in Korean since 1.3.7; the English page still says English only (ISSUES I-0575). Write the Korean page correctly from the start.
- App labels flagged as defective (ISSUES I-0607, I-0608) are not quoted on the site: describe the function instead.

## Tells and rules from the Tier 1 reviews (2026-12-30)

- Counts: "앱 25개", "글 20개", "레벨 200개", never "200레벨" (reads as level 200) or "20개 글". 종목 = an exercise, 운동 = a workout, 중량 (not 무게) for the load.
- Words that read wrong: 세요 from 세다 (reads as an order: 세어 줘요), 끄세요 from 끌다 (reads as "turn off": 드래그하세요), 실수로 (also "by accident"), 추가 right after 추 (Tare), 맥 (reads as Mac: 묘수), 장을 보다 for non-food shopping, 순환 근무 (job rotation: 순환 교대),
  호박 (pumpkin: 앰버 or the app's 주황색), 요일 for a program day (일차), 분석 도구 없음 beside charts (사용자 분석 도구), 보상 for "earn" (앱테크), 실시간 대국 (sounds online), "A, B, C 키" where English says "or" (또는).
- Stiff or translated: ~를 더해 줘요 ("adds"), 더미, 세션, ~에서 멈춰요, 내 숫자, 방식으로 세요, 완성 프로그램, 초점 이동, 클릭 한 번 거리, 동기화가 따라잡아요, Pro가 열리고, 직접 적은 내용으로 움직여요, 대가를 치러요, 한 번에 {price}.
- **Lifetime card:** the card named 평생 이용권 shows the bare price, no suffix (it broke into two lines). LiftLog, Tare and Sabres & Rails: "{P_IAP:…} 1회 결제" with a no-break space.
- Same English, same Korean: `tools-translation/ko/harmonize.py` holds the fixed short strings (role, reply time, plan names, table labels). Run it after every edit of an app page. `particle.py` checks particles after numbers and names.
- Soon.: the counted thing is 디데이 (app labels 모먼트, 순간 only in ‘ ’). Tips are 후원. Privacy manifest = 개인정보 보호 매니페스트, Required Reason API = 사유가 필요한 API (developer.apple.com/kr), with the English at first mention.
- App Store Connect: 사용자 및 액세스 > 통합, 관리 (Admin), 앱 관리, 신규 구독 특가, 순위표, 목표 달성 (developer.apple.com/kr/help/app-store-connect).
- Melatonin is a prescription medicine in Korea and blocked in imported supplements: the AfterShift FAQ says so, with a government source (the English page has no such sentence).
- Taskful Day's typed quick-add reads only date and time in Korean, Soon.'s automatic type, plan and month search read English words only: both pages say it.
- `support_words` in ko.yml picks the six questions on each support page. It matches inside words (해지 in 더해지나요, 얼마 in 얼마나): after changing it, compare every support description with the questions shown.

## Tells and rules from the Tier 2 reviews (2026-12-30)

- Words that read wrong: 네 앱 / 네 게임 ("your app": 앱 4개), 아이폰 6가지 (iPhone 6: 앱 6가지), 주간 근무시간 (day-shift hours: 한 주 동안 일한 시간), 수면을 세다 (재다), 근무표 나누기 (공유), 마지막 근무 for "last shift" (지난 근무), 첫 3개월 for in-game time (게임 속 시간으로 첫 3개월: reads as a trial),
  말 for chess pieces (기물), 클럽 수준 (동호인), 유료 잠금 for "paywall" (유료 기능), 하려는 일 for "job" (목적), 유료판 없음 (유료 앱은 없음).
- Stiff or translated: 조합 for "stack" (앱 구성), 어떤 주장도 하지 않아요, 이 가이드를 발행하는, 설명에 따르면 …하면 …하면, ~다고 설명합니다 in every card, X의 범위 / X의 방식 as card titles, 이 의견은 ~의 것입니다, 내려 세거나 올려 세는 (카운트다운 / 카운트업), 여기서 시작, ~습니까 in FAQ questions.
- 데이터가 수집되지 않음 means the developer says it collects no data from the app. It never means that nothing leaves the app.
- Listings: "none shown" purchase rows never become 결제 없음, and a Korean app whose language line lacks KO is not called "no Korean". Rows without a period stay without one unless the description names it (then attribute it).
- Not a 가계부 앱 (AllPaid), no 토스 / 카카오페이 / 계좌번호 link (RightSplit), no shared roster or pay (AfterShift): each guide says it in the quick_answer or near the top.
- 일본 기사들 (= professional players: 일본 사람들), 말판 (a yut board: 기물), 손님 for guest (게스트), 되돌리기 (무르기), 웹 플랫폼 (사이트), 깊이 쓰는 for "power user", 슬라이더를 끌다 (드래그하다), 결이 다르다, 엽니다 for unlocking features, 반복 수익을 줍니다, ~편이 좋습니다 repeated.

## Tells and rules from the Tier 3 reviews (2026-12-30)

- **Privacy sections:** 신고했어요, 신고돼 있어요 and 개발자 신고 read as reporting someone to the authorities. Write 표시했어요, 밝혔어요 or 개인정보 항목. 연락처 (the address book) and 연락처 정보 (your e-mail and the like) are two different categories in Apple's section; in a sentence say 이메일 주소 같은 연락처 정보. Use the label's own
  ‘사용자에게 연결된 데이터’, not 신원에 연결되는.
- **“Alternative” done badly:** 아이폰 대체 앱 (an app that replaces the iPhone: 아이폰에서 쓸 대체 앱), 플래너 대체 앱 where OUR app is the one being replaced, 대신이 될까요?, 대안은 뭘까, 대안 확인. Name what replaces what.
- **Behind a paywall:** 멤버십 뒤에 있어요, 구독 뒤에 있어요, 유료 기능을 열어요, Pro에서 열려요 (…이 필요해요, … 구독에 들어 있어요).
- **Listing talk:** 요금이 보여요, 항목이 보여요, 앱 내 구입 항목에서 가져왔어요, 이름에 기간이 적혀 있지 않아 금액만 옮겼어요, App Store에 표시돼요 as a table cell. State the price, or leave the row out.
- **Roles and closers:** ~를 맡아요, ~만 담당해요, 상황을 맡아요, 맡는 일이 다르다, 갈림길이에요, 갈리는 지점, ~에서 갈려요, 자리가 달라요, ~하는 방식이에요, 강점이에요 as a verdict, a noun stop such as “Jomo예요.”
- **Headings no Korean writes:** 한눈 비교, 한눈표, 한눈에 보는 차이, 발전 확인, 여기서 담기, question pairs (타이핑이냐 복사 기록이냐), 가격 구조, 개인정보 방식, 움직이는 방식.
- **Wrong word:** 초기화 for a deload (중량 낮추기), 화면 시간 (스크린 타임), 휴대폰을 멀리하면 (내려놓고 있으면), 푸는 문제 for “problems they solve” (해결하려는 문제), 구매 항목 (구입 항목), 마찰 and 개입 for friction and intervention, 버티다 for “wait out” (기다리다), 체인 for a streak
  (연속 기록), 책임감을 유지 for “stay accountable”, 기상 창 (wake-up window), 시계 화면 for a watch face (시계 페이스), 암호 (비밀번호), 무료 체험 for using the free version, 큰 일 (reads as trouble), 카드 격자 (카드 화면), 3달 이용권 (3개월), 무료판 (무료 버전), 병원 생활 (being in hospital).
- **세요 again:** 횟수만 세요 reads as an order; 끊다, 풀리다 and 잠기다 have double meanings on lock pages (잘 안 풀리는 날).
- **압축** alone is ambiguous on MediaKit pages: ‘PDF 압축’ and 동영상 압축 make a file smaller, 압축 파일 도구 and ZIP 만들기 are the archive tools (Pro).
- **People in lists:** 사람 or 분, one of them per page; a card titled “~ 사람” never holds items ending in ~분. No full stop in list items. “앱은 네.” is no answer: 네, 앱이라면 ….
- 붙여 넣어요 is the verb, 붙여넣기 the noun. RightSplit은 / RightSplit과 (받침). WHOOP takes 밴드 or 앱 before its particle. Oura: 오우라링 is the ring, Oura 앱 the app. tricount in lower case, as its store page writes it.
- Two pages about sister apps get different questions, card titles and table rows: `cross.py` lists shared sentences and similarity.

## Tells and rules from the Tier 4 reviews (2026-12-30)

- From the Tier 4 reviews (blog posts), by topic (wrong → right):
  - training and steps: 다음 세트가 잘리지 않을 만큼 → 다음 세트의 횟수가 크게 줄지 않을 만큼; 유지되는 횟수를 거쳐 → 쉰 덕분에 지켜 낸 횟수가; 무너지는 지점 / 갈리는 지점 → 중간에 그만두게 되는 이유; 분할은 쉬운 절반 → 분할을 고르는 일은 쉬운 편; 닫히는 구간 → 끝나는 시기; 내 숫자는 과거에서 뽑습니다 → 내게 맞는 날수는 지난 기록에서 찾습니다;
    기록이 승부를 가릅니다 → 운동 기록이 필요한 이유; 실패 지점에서 더 멀리 멈추다 (« further from failure ») → 실패까지 여유를 더 남기다; 볼륨 디로드 / 강도 디로드 / 노력 디로드 → 볼륨 줄이기 / 중량 낮추기 / 여유 늘리기; 디로딩 in our own text, 디로드 only as the app's label;
    근력·피지크 선수 for « strength and physique athletes » → 파워리프팅, 보디빌딩 같은 종목의 선수; 세지 않음 for « n/a » in a table → 해당 없음; *느꼈는지* (italics for stress in Korean) → plain text; 이기는 공식 for « no formula wins » → 가장 정확한 공식;
    이득이 줄어들기 시작 (reads as losing the benefit) → 더 얻는 이득이 작아짐; 최고의 날 → 많이 걸은 날; 수천 보 후반 → 1만 보에 이르기 전; 500kg에 대면 → 500kg에 대입하면; 합산은 어떻게 추정하나요 → 3대 합계는 어떻게 계산하나요; 초반 성장기 (reads as puberty) → 운동을 막 시작한 시기;
    결과를 꾸준히 바꾸지 않았습니다 → 더 늘지는 않았습니다; 자극하다 for training a muscle, 결과를 약속하는 숫자는 아닙니다 → 결과는 사람마다 다릅니다; 빈 머신 → 머신의 가장 가벼운 칸; 무게 for the load → 중량 (sheet rule), also in beginner posts; 종설 → 검토 논문; 정량 분석 → 수치 분석; 메타 회귀분석 → 메타회귀분석;
    검토 (for a review paper) → 검토 논문; 횟수 연속체 → 중량과 반복 횟수; 근육을 감싸다 (guarding), 신장성으로 운동하다, 훈련은 나아가는 중입니다 → 버티며 내리는 동작, 중량이나 횟수가 늘고 있는지로 확인합니다; 실패까지 가다 / 끝까지 밀다 → 실패 지점까지 하다; 저하가 남음 → 힘이 덜 돌아옴; 같은 시간에 하면 (same session) → 이어서 하면.
  - sleep and heart: 기준선은 고정된 숫자가 아니라 함께 움직이는 기준입니다 → 기준선도 생활에 따라 움직인다고 보고 …; 아기의 탄생은 평소 값을 옮겨 놓습니다 → 아기가 태어나는 일로 평소 값이 달라집니다; 심장박동 간격의 흔들림 → 심장박동 간격의 변화; 손목 시계에 50이 뜨면 → Apple Watch에 50이 뜨면; 참고 정도로 보는 편이 낫습니다 → 참고만 합니다;
    가운데 95% for a 2.5 to 97.5 percentile range; 비감소형(non-dipper) glossed once; 한눈에 비교합니다, …까지 담았습니다 (description) → name what the table shows; 끝난 운동 → 운동을 마친 뒤; 존2는 심박수 비율이 아니라 … 강도로 정의했습니다 → … 강도를 알맞은 강도로 꼽았습니다;
    수치를 기다리다 / 도움을 받아야 하는 (translated) → 바로 119에 전화합니다; 똑같은 저울로 보다 → 큰 의미를 두지 않다; 심박 조율기 → 심장 박동기; 수면 메뉴가 없음 → 수면 기능을 쓸 수 없음; 움직임이 이상하게 많음 → 뒤척임이 너무 많이 잡힘; 문턱 (threshold) → 시작점, 기준; 혈압을 감시하다 → 지켜보다;
    전자제품에서 떨어집니다 (reads as « falls off ») → 멀리 떨어져서 재기; 특이성 (specificity) → 특이도; 22세 미만을 대상으로 만들지 않았습니다 → 만 22세 이상을 위한 앱입니다; ~이 높은 관련이 있었습니다 → ~와 ~이 관련 있었습니다; 시간표 for a table of hours (reads as a timetable) → 권장 시간;
    평균은 사람마다의 분포를 보여 주지 않아서 → 평균이 8시간이라고 모두 8시간을 자는 것은 아닙니다; 같은 선상에서 비교할 수 없습니다 → 바로 비교하기 어렵습니다; 덜 잔 것을 몸은 알아차릴까 → 수면부채 증상, 스스로 느낄 수 있나요?; 잠이 부족한 채인 사람 → 보충 없이 잠이 부족한 사람; 낮잠 시간은 몇 분이 좋을까 (H1) → 낮잠 시간은 몇 분이 좋나요?;
    기억 부호화가 나아졌습니다 → 기억 과제 성적이 올랐습니다; 마지노선입니다 → 늦어도 오후 5시 전에는 끊습니다; 시계가 아니라 잠들 시각에서 거꾸로 셉니다 → 자는 시각에서 거꾸로 계산합니다.
  - shift work: 낮잠자리 for a bed used by day → 낮에 자는 침실; 물 for « drink » → 음료; 배치 시간, 조당 배치 → 휴게시간을 포함한 근무시간; 잠이 무너지면 → 잠을 제대로 못 자는 날이 이어지면; 정방향 beside 역방향 → 순방향; 근무를 나눠 맡아 배치, 근무 만족 (shift satisfaction) → 근무 일정 만족도;
    근무 교대, 어떤 순서로 짜도 … 7일 구간이 생깁니다 → 근무표를 어떻게 짜도 … 주가 나옵니다; 당번을 서다 used for shifts, 자리를 바꿔 가며 → 하루씩 어긋나게 돌며; 24시간 맞교대 for 2조2교대 (that is 격일제) → 12시간 맞교대 or 2조2교대; 그 시간에 눈을 붙이는 연구는 꽤 있습니다 (the studies nap) → 야간근무 중 낮잠을 다룬 연구.
  - pets: 코어 백신, 비코어 → 핵심 백신, 비핵심 백신; 횟수는 날짜를 따라갑니다 → 시작한 때와 간격에 따라 달라집니다; 보데텔라 → 보르데텔라 (as on the Pawza page); 다리의 먼 부위 → 다리 아래쪽; 위탁 시설 (cats) → 고양이 호텔; 연례 접종 → 매년 접종;
    law.go.kr/행정규칙/<name>: open the address, it can be dead although the notice exists (the other ten such links in the ko posts open);
    기관 카드뉴스 credited to a ministry because its name stands in the page menu → credit the « 자료 : » line at the end; 붓기 → 부기; 체형점수, « 9점 체형점수 » (reads as a score of 9) → 9단계 신체충실지수(BCS).
  - home and car: 이불 alone means cover or duvet → say 커버 and 이불 when the intervals differ; 청소할 부위가 쌓였다 → 먼지가 쌓였다 / 필터를 청소할 때가 됐다; 타이어는 늙습니다 → 낡습니다; 토양 표면 → 겉흙; 물주기 표를 담았습니다 → the fact itself.
  - dates and trips: 쉬는 날이 119일 beside 공휴일 72일 without saying that Sundays count → 일요일 52일을 포함해 72일; 대체공휴일은 …등은 토·일, 설날과 추석은 일요일에 겹칠 때 (double topic) → …이 토·일요일과, …가 일요일과 겹칠 때; 답안지를 분리해 운영하며 (press-release wording) → 답안지가 따로 있습니다;
    1일일 때 → 1일로 세면; 몇 년생인가 in a title (report voice) → 몇 년생인가요?; 복무기간을 늘이다 → 늘리다; 4만원 → 4만 원.
  - money: X가 아니라 Y에서 시작하는 편 → 시작하고 … 뒤에 보는 편; 세게 권하다 → 열심히 권하다; 좌석제 도구 → 업무용 도구 … 2~5명분; 읽힙니다 (거래) → 읽을 수 있게 됩니다; 뒤부터로 모으고 → 뒤로 모으고; 고지서 달력 → 고정지출 달력 (most Korean items have no 고지서); 납부받는 회사 → 요금을 받는 회사; Apple 계정 암호 → 비밀번호;
    수상한 이메일의 가짜 알림 as a cause of a charge → its own paragraph (a fake mail is no charge); 가계에 맞춰 보려면 → 한 달 지출을 그대로 보려면; 월급일 → 월급날; 긁은 것은 → 쓴 돈은; 주기와 납부 시점 → 내는 때; 날짜가 정해진 돈 → 내는 날과 주기가 정해진 돈; 20만원, 250만원 → 20만 원, 250만 원;
    확정신고(상반기분) → (2027년 상반기분); 일수 계산해 나눕니다 → 소유한 날수만큼 냅니다; 테이블 서비스 식당 → 직원이 서빙하는 식당; 에티켓 기준의 위쪽 끝 → 가장 많이 주는 쪽; 손님 마음 → 자유; coperto = 자릿세; 표현이 다릅니다 for two sources that disagree → say who says what;
    « 음식 168,000원과 술 67,000원을 7명 중 5명이 마셨다면 » (food is not drunk) → 음식값 168,000원, 술값 67,000원이고 7명 중 5명이 마셨다면; H1 ending in ~나누나 → noun phrase (나누는 방법);
    277만 3천원 → 277만 3천 원 (won amounts: space before 원, as in most posts of this tier); 모임통장은 누구 돈인가요 → 누구 명의인가요 (the section is about the account holder); H1 « 유가로 나눠 내기 » (reads as dividing by the oil price) → 주행거리와 연비로 1인당 금액 구하기.
  - screen time and planning: 타사 앱 for third-party app → App Store에서 받은 앱; 나가는 문, 빠져나갈 길, 벗어나다 for bypass → 풀다, 푸는 방법; 이 교환 for trade-off → 편의보다 개인정보를 택한 결과; 욕구가 흥정합니다 → 스스로 깎게 됩니다; 예 / 아니요 in a table cell « 앱이 알 수 있나 » → 앎 / 모름;
    숫자와 견주다 → 비교하다; 실린 것이며, 다음과 같습니다 → the fact itself; 날짜를 탭하면 → Apple's own ‘주’, ‘일’; 통제력을 상실해 → 통제하지 못해; 면대면 상담 → 직접 만나는 상담; 홈페이지 → 누리집 (public bodies); 암호 in running text → 비밀번호, with « 설정 화면에는 ‘암호’라고 나옵니다 » once;
    말을 듣지 않는다, 반영 안 됨 → 제한이 걸리지 않는다, 적용되지 않음; 본인 암호 → 내 비밀번호; 그림이 덜 선명합니다, 개선이 더 자주 보였다고 정리했고 → the numbers; 휴대전화의 모바일 인터넷 → 휴대전화의 인터넷; 개선 in a result cell → 나아짐; 도파민 단식의 규칙 옮기기 « 하루 끝 1~4시간 » → « 하루를 마칠 무렵 1~4시간 »;
    « 오락용 약물 » → « 기분 전환용 약물 »; « 문헌 검토 » → « 문헌 고찰 »; « 양쪽이 서로 영향을 주는 관계로 보인 것입니다 » → say who was higher at first and what followed; TikTok « Family Pairing » → 세이프티 페어링; « Screen time » → 스크린 타임;
    « Time and well-being » → 시간관리 및 웰빙 (TikTok's Korean newsroom); « 화면 시간 » in studies → « 사용 시간 »; 연속 기록이 부서지다 → 끊기다; 차가워지는 앱 → 돌변하는 앱; 성장 담당자 → 앱을 키우는 팀; 하루 이용자 → 매일 쓰는 이용자 수; 어절 기울임(*…*) → ‘ ’; 품을 줄이다 → 간단히 끝내기;
    긴급함과 중요함의 두 축 → 긴급도와 중요도; 몸에 붙다 → 몸에 배다 (습관); 자동화되다 → 저절로 하게 되다; 한도에 닿다 → 한도가 차다; 큰 일 (reads as trouble) → 오래 걸리는 일; 상태 ‘전’ → ‘시작 전’; 동사형으로 끝나다 → 무엇을 할지가 적혀 있다; 인터넷 업체 → 통신사; 끝낸 정도 → 어디까지 했는지; 여유 시간을 비워 둡니다 → 여유 칸을 하나씩 비워 둡니다;
    자신감의 낮음 → 자신감 부족; 결과가 나오기까지의 거리 → 멀리 있는 마감이나 결과; 거친 초안 → 초안은 대충 쓰기; 걸리는 시간은 왜 늘 짧게 잡힐까 (H2) → 계획이 자꾸 밀리는 이유; 남는 시간을 세다 → 계산하다; 3×3 덩어리 → 3×3 칸; 운을 높이는 행동 → ‘운’ 둘레에는.
  - files and clipboard: 언제는 링크로 → 언제 링크로; 메일에 여유 있게 작아야 → 한도보다 여유 있게 작아야; 아이폰 기본 앱 for iMovie (it is downloaded) → 아이폰에서 iMovie로; 아닙니다 as the first word of an answer → 아니요; 하려는 일 (table head) → 목적; 파일을 올리지 않습니다 → 업로드하지 않고;
    아닙니다 as the answer to a yes/no FAQ → 아니요; bold label lists for solutions (**확장 설치:** …) → plain sentences; 영상의 소리를 추출은 … M4A를 만듭니다 (subject and verb don't match) → 맥에서 동영상 음성 추출은 QuickTime Player로 합니다;
    맥에서 PDF를 합치는 방법은 무엇인가요? as a heading → 맥에서 PDF 합치는 방법; 인쇄 창 → 프린트 창 (Apple's menu says 프린트); Mac: 연속한 몇 장 빼기 → 원하는 페이지 빼내기 (Apple doesn't limit it to consecutive pages); 조작 / 조절할 수 있는 것 as table heads → 메뉴 / 고를 수 있는 옵션;
    “글자가 아니라 이미지이기 때문입니다” → “글자 대신 이미지가 들어 있기 때문입니다”; “설정 방법은?” as a heading → “설정하는 방법”; “사진 PDF 변환은 … 끝납니다” → “… 고르면 됩니다”; 손에 든 것이 종이라면 → 아직 종이 문서가 손에 있다면; 지나치게 누르면 for « compress too hard » → 지나치면; 블록 경계가 드러납니다 → 네모난 블록 자국이 드러납니다;
    암호 for a password → 비밀번호 (ko.md); 풀 수 있다고 App Store 설명에 적혀 있습니다 → 풉니다; 보는법 → 보는 법 in titles and text (the unspaced form only in keywords); 보는법 in title and H1 → 보는 법 (typed form only in keywords); 앱을 더할지 고르다 → 앱이 따로 필요한지;
    허용 끄기·안됨 설정 (title) → 허용 끄기, 안 될 때 해결; ⌘⇧V → ⇧⌘V (Apple's order); 화면을 잡다 for a screenshot → 캡처하다, 찍다; 데스크탑 once with (바탕화면); 키보드 화면에서 ~를 누르다 for a long press → 길게 터치하다; 탐색 막대 for a video's seek bar → 진행 막대;
    PIP 모드 자동 시작 → 화면 속 화면 자동 시작 (iOS label); ~용 for people in a title (왼손잡이용 5가지) → 왼손잡이 설정 5가지; 뒷면 탭 (Back Tap) is confirmed by support.apple.com/ko-kr/guide/iphone/iphaa57e7885: ko-apple-terms.md still says « not verified »;
    손이 덜 가게 하는 설정 (손이 가다 = to need care) → 함께 쓰면 좋은 설정.
  - chess and shogi: 외통으로 잡다 → 외통으로 몰다; 왕을 공격받는 채로 두다 → 왕이 공격받는 채로 두다; 말 for a shogi piece in a post that also has 계마 and 말 머리 → 기물; 승진 (promotion) → 승급, 폰의 정사각형 → 폰의 사각형 (Chessful labels); 레이팅 1,200 → 1200;
    승진 → 승급 in chess (30-chess-mistake-motifs still has 승진 twice, motif 28); 앙파상은 꼭 해야 하나요 → 앙파상은 강제인가요 (searched word: 앙파상 강제수); 말 (chess piece) → 기물; 킹 쪽, 퀸 쪽 → 킹사이드, 퀸사이드;
    particles after a square follow the Korean number: Nf3을, Qb6으로, Bd6이나, c4가, h5로 (never Nf3를, Qb6로); 끝내기 (baduk) in chess → 엔드게임; 외통 (janggi) in chess → 체크메이트; 1000점대 for « around 1000 » → 1000점;
    마그누스 칼센 → 망누스 칼센 (as on the Chessful page); 왕 앞 폰 in chess → 킹 앞의 폰; 랭크 for a xiangqi board → 가로줄; 비슷한 말 (also « synonym ») → 닮은 체스 기물.
  - puzzles and history: 서로 다른 쪽 (knights and knaves) → 한 명만 참말쟁이; 노는 누구나 저을 수 있습니다 (노는 also reads « playing ») → 배는 누구나; 라이프 → 목숨 (the ko Two Dots, Millrace and Tare pages all say 목숨); 외형 (cosmetics) → 테마;
    시계에 맞춰 끊기는 플레이 → 다시 찰 때까지 기다리는 시간; “언급 없음” / “표시 없음” in one table → “없음” explained once; 남부 깊숙한 주 (Deep South) → 최남부(Deep South); 남부군 → 남군 (ko.md); 과수원 for the Peach Orchard → 복숭아 과수원;
    사전 for the encyclopedia (reads as « dictionary » or « beforehand ») → 한국민족문화대백과사전; 좋은 글 for “a high-quality article” beside Wikipedia's grade 좋은 글 → 수준 높은 글; 손으로 고른 길 (hand-picked routes) → 편집자가 골라 둔 글.
  - developers: 개인 키 for an individual key → 개별 키 (개인 키 = private key); 암호 관리자 → 비밀번호 관리 앱; 사례별로 심사 → 건별로 심사; 구절보다 낱말 → 문구보다 낱개 단어; 참조 문서 → 버전 정보 문서; « 통설. » as a table verdict → 문서에 없음; 제목 아트 → 타이틀 이미지; 평면화 → 레이어를 합친;
    상태 막대 → 상태 표시줄; 색 면 → 단색 배경; 구독 개월 수 → 요금제 개월 수; 확정 정도 → 금액이 확정됐는지; 회의록 (속기록 when it is a transcript), 몫 in the commission column (수수료), 걷어 내다 for collecting tax (걷어 납부하다); 항상은 아닙니다 as an FAQ opener → 아니요, ….

## For a native reader

- Tier 4 (blog posts): how-long-to-rest-between-sets: ACSM 2009 rows « 주요 종목 2~3분 이상, 보조 종목 1~2분 » rest on the English post: the abstract doesn't carry them and the full text isn't open;
  choosing-a-strength-program-you-will-finish: 자율 조절 for autoregulation, 비율 방식 for percentage-based; how-many-steps-a-day-to-aim-for: 주로 앉아서 생활 for the sedentary band; 10000-steps-distance-and-time: 만보기 걷기, 키(cm)에서 100을 뺀 값;
  big-three-lifts: 상위 10% 선 for the 90th percentile; 보조 장비를 쓰지 않는 대회 for raw / classic (비장비, 노기어?); sets-per-muscle-per-week: MEV, MAV, MRV stay unexplained beyond 볼륨 기준점: no page of ours spells them out;
  cardio-before-or-after-weights: 폭발력(빠르게 힘을 내는 능력), 지근(유형 I 근섬유), 하체 1RM 증가율; muscle-loss-after-a-break: 등속성 근력, 신장성 근력, 근육 기억; apple-watch-hrv-without-a-baseline: 잘 회복했다는 신호, 번번이 값이 떨어진다면;
  resting-heart-rate-by-age: 느린 맥, 안정시 심박수 40, 50, 60은 괜찮나요?; heart-rate-while-sleeping: 잠깐 찍힌 40회대, 비감소형, 가운데 95%의 밤 평균 (table label);
  max-heart-rate-formula: 눈대중으로 직선을 맞춘 것 (« superficial estimate, based on observation, of a linear best fit »); heart-rate-zones: 존2 beside Apple's 영역 2 and Observa's 구간;
  카르보넨 공식 for the heart rate reserve method (KDCA gives the method without the name); blood-oxygen-normal-range: 119에 전화합니다 beside 신고합니다: both natural?;
  vo2-max-by-age: KJSS 2016 table 3: the 20th percentile for women 40~49 (25.6) lies outside its own printed 95% CI (25.1~25.3), a slip in the paper; the table prints 25.6;
  apple-watch-ecg: 심근경색 같은 심장마비: Apple writes 심장마비, people search 심근경색; 4-crew-3-shift-schedule: 저녁 for the middle shift (고용노동부 word) or 오후; day-night-off-rotation: 비번 and 휴무 are used differently by workplace;
  the post follows the police and fire rules; nurse-shift-hours: 나이트를 서다, 나이트킵 as the ward word for 야간전담 (no written source); night-work-health-check: 건강디딤돌 rates are from the 2025 guide and labelled so;
  the 2026 page on portal.kosha.or.kr returns no text; is-night-work-bad-for-you: « 야간교대 근무자들의 » in the source list is the paper's own title (jlint line justified);
  reset-your-body-clock: the 대한수면연구학회 FAQ link is page 3 of a paged list: the answers may move to another page; puppy-and-kitten-vaccination-schedule: 핵심 백신 or 필수 백신 for core vaccine; 비강형;
  pet-medical-records-what-to-keep: 외출묘, 동반 음식점; cat-vaccination-schedule: 주사부위 육종, 불활화 백신; dog-combination-vaccine-types: 간이 키트, 전문 검사실; rabies-shots-for-dogs: 시술료 / 접종비 (서울시 says 시술료, 강남구 접종비);
  heartworm-prevention: the season question stays open on purpose: 1년 내내 (AHS) against 모기철 (정책브리핑, ESCCAP); no Korean veterinary society guideline was found; heartworm-in-cats: Korean figures are for stray cats only (2005, 2014);
  the post says so; deworming-schedule: 풀려 다니며 (free-roaming); dog-and-cat-ideal-weight: 신체충실지수 (RDA's term) beside 체형표 for the WSAVA chart; how-often-to-change-sheets-and-air-filters: 세면 수건 beside 목욕 타월 for hand and face towels;
  how-often-to-wash-bedding: 차렵이불 as the duvet used without a cover; air-conditioner-filter-cleaning: 극세필터 and 먼지거름필터 (both makers' words for the same mesh filter);
  humidifier-cleaning: 2011 is the newest official cleaning advice found; the page says the year; bathroom-and-drain-cleaning: « 변기의 앉는 부분 » (변기 시트)이 자연스러운지; sharing-housework: « 남편 대 아내 약 28 대 72 » 표기;
  smoke-alarm-and-extinguisher-replacement: H1 « 소화기 유효기간 10년과 연장·폐기 방법, 화재감지기 교체 »; engine-oil-change-interval: 가혹조건 / 통상 조건 as the manuals write them; 1만 5천km beside 15,000km;
  tyre-replacement: 마모한계 표시 for the wear indicator (manual: 마모한도 표시밴드); car-parts-replacement: 배터리 표시등이 녹색이 아님 as a sign; when-to-replace-household-items: 양은 냄비;
  cosmetics-expiry-dates: the open-jar picture (뚜껑이 열린 용기 그림) is described from general knowledge: the law's annex shows it only as an image; houseplant-watering: 겉흙, 흠뻑, 흐늘거림;
  seollal-and-chuseok-2027: 설 기차표 paragraph and FAQ go out of date when Korail announces the 2027 sale (2026: 6 January): recheck in the first half of January;
  baby-100-days-and-first-birthday: 한 손을 자유롭게 해 주기 (초이레: the source does not say how); wedding-anniversary-names: 도자기혼식 beside 도혼식, 에메랄드혼식 for 55주년 (names formed from the material; no open Korean reference page lists them);
  sixtieth-and-seventieth-birthdays: 괴어 올립니다 (food piled up on a 환갑상), 잔치를 치르다; military-discharge-date: 복무율, 소속 부대에 확인합니다; moving-checklist: 도시가스 철거 신청, 이사 정산, 옵션 가전; travel-packing-list: 발이 묶입니다, 방수팩, 2차원 코드;
  passport-validity: 머무는 기간, 여권을 찾으러 가다; Vietnam and Thailand rest on 2023 embassy notices (no newer one found); China left out: the Chinese embassy's Q&A page does not open for automated requests; car-inspection-dates: 앞뒤로 넉 달쯤 여유;
  fridge-measurements: 뒷면에 달린 운반용 손잡이, 도어 측면 기준; washer-and-dryer-measurements: 앵글로 된 범용 키트, 문을 연 깊이; sofa-measurements: 카우치형, 일으키다 (for tipping a box upright);
  door-and-elevator-sizes: no citable source gives a usual size for Korean 현관문 or 방문; the post says they differ and how to measure; bed-and-mattress-sizes: « 발치에 남는 길이 »; duvet-sizes: « 한쪽에 늘어지는 폭 »;
  carry-on-suitcase-size: 휴대품, 처리 수수료, 옆 손잡이; find-every-recurring-charge: 정작 아까운 돈은 … 결제에서 나갑니다; 잘 숨는 정기결제; how-to-organize-bills-each-month: 고정지출 달력 as the name of the method;
  apple-charges-explained: 애플 결제 also means Apple Pay (애플페이) to some readers: one paragraph separates the two; credit-card-billing-dates: 롯데 and 삼성 stay out of the table (pages empty or closed), said in one line;
  average-living-costs: 남는 돈 for 흑자액; 가구주 평균 나이 beside 가구주연령; how-much-to-tip-in-the-us: 벨보이 beside 포터 (Emily Post: bellhop); 팁 통 for tip jar; tipping-in-europe: 자릿세 for coperto; 포터 for the hotel porter;
  tipping-in-southeast-asia: 침대 1개에 20~40바트 for bed making; 포터 for the hotel porter; living-costs-as-a-couple: 가구주 평균 나이 beside 가구주연령 in the statistics; 번갈아 결제한 생활비를 정산할 때 as a heading;
  group-dues: 찬조금, 상계, 불법영득의 의사 explained in brackets: does it read naturally in a post for a 총무?; what-an-iphone-app-can-actually-block: 앎 / 모름 as table cells; 동선 늘리기 for friction;
  average-screen-time: 1인 가구 2시간 10분 is the 가구주's time in the release; screen-time-not-working: Apple's iOS 27 page asks for the old passcode on the child route and names no way for a parent who forgot it: the post sends to Apple 지원;
  dopamine-detox: 도파민네이션 as the Korean title of « Dopamine Nation » (seen only in search results, no page opened);
  youtube-tiktok-instagram-time-limits: 수면 모드 as the Korean name of Instagram's « Sleep mode » (Meta Korea's own texts say 음소거 모드 and 사용 제한 모드); resolutions-and-the-fitness-app-trap: 첫 주에 센 앱은 2월이면 짐이 됩니다;
  eisenhower-matrix: 4분면 / 2사분면 beside 칸; how-long-to-form-a-habit: 사이코사이버네틱스 (title as Korean Wikipedia writes it); mandalart: キレ on Ohtani's sheet given as 구위 (as Korean media do); some fans might say 볼 끝;
  compress-video-without-losing-quality: handbrake.fr bars automated requests, so HandBrake is only named, with a link to our own comparison page;
  iphone-video-file-size: iPhone Settings > 카메라 > 비디오 녹화 may print Apple's own MB per minute for each format: worth a look on a real device, no web page shows it; mkv-to-mp4: 그림으로 된 PGS 자막, 자막을 입히다;
  webp-to-jpg: the clipboard route is Apple's documented one for images in general, not tried with a WebP on a device; Microsoft's page does not say that Paint opens WebP (the post says what to do if it does not);
  h264-or-h265: Korean name of the extension: Microsoft writes both HEVC Video Extension and HEVC 동영상 확장; extract-audio-from-video: ‘미디어 인코딩’ steps: does ‘사진 선택’ include videos by default?;
  compress-pdf: 파일 크기 최적화 steps rest on our own test, no Apple page;
  pdf-password: doubt kept: Apple's page documents ‘권한 편집’ and the ‘문서를 열려면 암호 필요’ checkbox, but never says in words that clearing it removes the password. Nobody tried it here;
  photos-to-pdf: Files app ‘빠른 동작’ > ‘PDF 생성’ with several PHOTOS would be the shortest way, but only PDFs were tested (I-0595) and no Apple page describes it, so the post leaves it out. Test it once on an iPhone;
  compress-images: 그림판 (often searched) is left out: Microsoft's ko-kr Paint page has no resize steps; resize-images: 폭 (iPhone label) beside 너비 (Mac label);
  remove-photo-metadata: ‘속성 및 개인 정보 제거’ (Windows button): from memory and Microsoft Q&A, no official Korean page; paste-without-formatting: ‘기본 값으로 설정’ and ‘골라 붙이기’ are Hancom's own spellings;
  shogi-rules: 승격 or 승급 for shogi promotion; 우치후즈메 in Hangul; 30-chess-mistake-motifs: 엉뚱한 수에 쓴 시간, 예방수 건너뛰기, 늦은 킹 as names of mistakes; chess-pieces: 비숍 = 주교 is the dictionary meaning, not in the saved pages;
  en-passant: 군데르센(Gundersen), 플라이시히: transcriptions of the names; checkmate-patterns: 바보 메이트(풀스 메이트) and 사다리 메이트(래더 메이트): the first is ko.wikipedia's title, the second the Chessful label (Ladder mate = 사다리 메이트);
  ko.wikipedia writes 래더 체크메이트. Both forms are given; london-system: 어두운 칸 비숍 / 밝은 칸 비숍 (ko.wikipedia) or 흑칸 / 백칸 비숍; italian-game: 폴레리오 디펜스, 울베스타드 / 프리츠 바리에이션, 트랙슬러 반격, 롤리 어택 as Hangul names;
  sicilian-defence: 스베시니코프 (standard transcription) against ko.wikipedia's 스베슈니코프; 유고슬라브 against 유고슬라비아 어택; chess-rating: names of the world top 3 follow common Korean press spelling (히카루 나카무라);
  chess-notation: jlint's straight quotes stand in the PGN code block, the exclamation marks are the annotation symbols: both justified;
  xiangqi-rules-for-chess-players: 포다리, 마의 다리, 곤폐: right for janggi players? (the app and ko.wikipedia use them); river-crossing-puzzles: 젊은이의 머리를 벼리는 문제들 (our title for Propositiones ad acuendos iuvenes; ko.wikipedia has 영재를 위한 문제);
  american-civil-war: 최남부 for the Deep South; 셔먼의 넥타이; gettysburg: our Korean translation of the Gettysburg Address: rhythm of the last sentence; 신성하게 / 거룩하게 for consecrate / hallow;
  civil-war-and-shinmiyangyo: 상륙 부대, 부함장 (executive officer), 해군 대위 for Lieutenant McKee (many Korean texts say 중위); civil-war-and-shinmiyangyo: 어재연's garrison: 600여 or 350여 명, both shown;
  how-to-find-interesting-wikipedia-articles: 필수 문서 for Vital articles (Korean Wikipedia has no such page); app-store-keyword-field-100-characters: 떠도는 말 (table head for ASO folklore);
  how-to-calculate-mrr-for-app-store-subscriptions: 월 순환 수입 (Apple's own label), 들쭉날쭉; app-store-commission-in-korea: H2 « 애플 수수료는 인하되나요? »; apple-developer-account: 개인 사업자도 개인으로 등록하므로 상호 대신 이름이 나옵니다.

From Tier 3 (comparisons): H1 lines 걸으면 풀리는 잠금, 기다림 대신 걷기, 추천받을까 직접 정할까, 함께 쓸까 혼자 쓸까, 아이러브pdf 무료로 / 쓸까, 구독할까, 슬립사이클 무료?, Way of Life 앱의 / 체인이 버거울 때; 스트레인 for WHOOP's Strain; 준비 상태 (Oura) beside 준비도 (Observa); 회복률 (Athlytic); 스트릭 beside 연속 기록;
  숨 고르기, 멈춤 화면, 해제 과제 (blockers); 데일리 or 일일과제 in Habitica; 탑세트, 백오프, 3대 합계 (lifting); 타임라인형 플래너; ‘My Day’ and ‘Paste automatically’ (Korean interface names of Microsoft To Do and Maccy unknown); 띵스3, 티모, 트라이카운트 as Hangul names; 신경다양성; 누적 잔액; 도면을 뽑다; 말장난 (opal).
- Tier 3, facts that rest on the English page alone (no Korean source): Chess.com's Game Review limit and paid narration, Chessable's web and Android, Strong's and Jefit's account requirement and Strong's Pro-only CSV export, StrongLifts on Android, one sec's Strict Block, Jomo's sharing with five family members, Opal's website lifetime plan, Way of Life's skip option,
  Last Time's Siri, CSV and App Lock, Welltory's server sync, iMazing's « no upload », Raycast's Pro-only sync (raycast.com against its own iOS listing).
From Tier 2: 부담 없는 for "low-pressure", 탭에 지치지 않게 (indie H1), 목표를 들이대요, 앉은자리에서, 예고 알림, 절사나 올림 단위 (bills), 동호인, 제격입니다, 스터디 (chess), 도장으로 찍히고, 가장자리 측정선 (measuring), 찍기 게임 (puzzles), 스크린타임 (title, H1) beside Apple's 스크린 타임 in the text, 늦추기 (one sec), 코칭형 앱, 원하는 등급으로 결제, 다리 / 곧 멱, 놓기, 국제식 기물.
From Tier 1: 
Home H1 내 iPhone, 일상에 더 쓸모 있게; About H1 귀찮게 굴지 않는 앱; 컨디션 for readiness, 중간 근무 for swing shift (AfterShift); 정체기, 기본 프로그램 (LiftLog); 벼룩 방지약, 이정표 (Whileback, Soon.); 거비차 / 진비차, 종반 속도전 (Shogiful); 승급 for promotion (Chessful);
포다리, 흐트러진 사 (Xiangqiful); 해외 택배 송장 번호 (Clippet); 평탄화 (MediaKit); 모빌 전체를 잠재우세요 (Tare); 롤링 전환율, 스토어프런트 (Pulse).

## For a Korean lawyer, if one ever reads the legal pages

알면서 수집하지 않습니다 ("knowingly"); the refund consent sentence; 광고 목적으로 판매하거나 공유하거나 사용하지 않습니다 (literal reading of an ambiguous English sentence); Clippet terms §6, §7, §9; 시행일 beside the printed "최종 업데이트".

## Review log

- 2026-12-30: Tier 4 batches 1 to 13 (202 posts) written on Sonnet and reviewed by separate agents on another model against the saved sources. No native review yet.
- 2026-12-30: Tier 3 batches 1 to 4 reviewed in 21 groups against the English pages, the saved Korean listings and the makers' pages; the hub by one more agent. No native review yet.
- 2026-12-29: ko.yml reviewed by a second model (copy-editing pass, placeholders, endings per place of printing). No native review yet.
- 2026-12-30: Tier 2 reviewed in nine groups against the English pages, the saved Korean listings and Apple Korea's guide (30 to 86 strings changed per page, meaning on nearly every page; titles and `quick_answer` read once more by the main session). No native review yet.
- 2026-12-30: Tier 1 reviewed in 14 groups (40 to 170 strings changed per app page, meaning somewhere on nearly every page); H1s, titles and `quick_answer` read once more by the main session. No native review yet.
