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
| Tier 4 pages | written (Sonnet, two to four posts per writer) and reviewed by separate agents on another model, 2026-12-30, no native review yet: journal hub and 195 posts in batches 1 to 12 (17, 18, 12, 15, 17, 15, 10, 19, 17, 28, 18, 9), 168 of them Korea-only. More batches follow |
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

## For a native reader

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

- 2026-12-30: Tier 3 batches 1 to 4 reviewed in 21 groups against the English pages, the saved Korean listings and the makers' pages; the hub by one more agent. No native review yet.
- 2026-12-29: ko.yml reviewed by a second model (copy-editing pass, placeholders, endings per place of printing). No native review yet.
- 2026-12-30: Tier 2 reviewed in nine groups against the English pages, the saved Korean listings and Apple Korea's guide (30 to 86 strings changed per page, meaning on nearly every page; titles and `quick_answer` read once more by the main session). No native review yet.
- 2026-12-30: Tier 1 reviewed in 14 groups (40 to 170 strings changed per app page, meaning somewhere on nearly every page); H1s, titles and `quick_answer` read once more by the main session. No native review yet.
