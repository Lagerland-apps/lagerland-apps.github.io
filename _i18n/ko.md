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
| Live | yes, `live: true` since 2026-12-30 (Tier 1; 81 indexable URLs, Goful's 3 pages unlisted) |
| Native review | none (NATIVE REVIEWER: none). Every page is logged as "no native review yet" |

## Market and register

- Market: South Korea. Folder `/ko/`, `<html lang="ko">`, hreflang `ko`, og:locale `ko_KR`, territory KOR, currency KRW.
- Engines (TRANSLATION.md 7.4): Naver and Google equally, then Daum. Tools: Naver Search Advisor (verification file is in the repo root), Search Console.
- **Formality: 해요체 on the home page, the apps hub, app pages, support, about and transparency; 합니다체 on privacy policies and terms, guides,
  journal posts, comparisons' legal notes and the llms files. Never both on one page.** Reasons: the rulebook default; Korean consumer apps (Toss,
  Kakao, 투두메이트) write 해요체; Apple Korea writes 합니다체 with 하십시오, which reads as a manual; our own catalogs are mixed (7,946 sentences in 해요체,
  11,845 in 합니다체), so the apps give no single answer. A quoted app string keeps its own ending inside ‘ ’.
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
| AfterShift | `교대근무 앱` | `교대근무 수면`, `교대근무 달력 앱`, `간호사 근무표 어플`, `수면 부채` | strong |
| AllPaid | `고정지출 관리 앱` | `구독 관리 앱`, `정기결제 관리 앱`, `고정지출 관리 어플` | medium to strong |
| AppMeta | `앱스토어 커넥트` | `app store connect api`, `앱스토어 최적화`, `앱스토어 키워드` | strong (part of it navigational) |
| AppMeta Pulse | `앱 매출 확인` | `앱스토어 커넥트 앱`, `mrr 뜻`, `앱 매출 분석` | weak |
| Chessful | `체스 앱` | `체스 분석`, `체스 기보 분석`, `체스 입문`, `체스 퍼즐` | strong |
| Clippet | `아이폰 클립보드 기록` | `클립보드 앱`, `맥 클립보드 히스토리`, `아이폰 복사 기록` | strong |
| Does It Fit? | `줄자 앱` | `치수 재는 앱`, `아이폰 측정 앱`, `가구 사이즈 측정` | strong (`가구 배치 앱` wants a room planner: not ours) |
| EarnLock | `앱 차단` | `스마트폰 중독 방지 앱`, `릴스 차단 앱`, `스크린타임 앱`, `도파민 디톡스 앱` | strong (`만보기 앱` wants paid steps: avoid; no medical claim) |
| GymLogger X | `애플워치 근력운동` | `애플워치 웨이트 기록`, `운동 기록 앱`, `근력 운동 기록 앱` | medium |
| LiftLog | `헬스 기록 앱` | `운동일지 앱`, `헬스 루틴 앱`, `5x5 운동`, `무분할 루틴` | strong |
| MediaKit | `동영상 용량 줄이기` | `아이폰 동영상 압축`, `heic jpg 변환`, `맥 동영상 변환`, `pdf 합치기` | strong (`동영상 mp3 변환` is searched, but MediaKit writes no MP3) |
| Millrace (never the number title) | `광고 없는 퍼즐 게임` | `오프라인 퍼즐 게임`, `숫자 퍼즐`, `논리 퍼즐` | strong |
| Mockly | `앱스토어 스크린샷 만들기` | `앱스토어 스크린샷 사이즈`, `아이폰 목업`, `앱 목업 만들기` | medium |
| Observa | `애플워치 심박변이도` | `애플워치 hrv`, `애플워치 스트레스 측정`, `애플워치 수면 점수` | strong (`회복 점수` is anaesthesia and credit scores: avoid) |
| OneHander | `동영상 브라우저` (tails want downloads: never promise them) | `아이폰 동영상 플레이어`, `아이폰 pip` | weak |
| Pawza | `반려동물 건강 관리 앱` | `강아지 건강수첩`, `강아지 예방접종 시기`, `강아지 접종 수첩`, `고양이 예방접종` | strong |
| RightSplit | `더치페이 계산기` | `더치페이 앱`, `여행 정산 앱`, `모임 정산`, `n빵 계산기` | strong |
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

## For a native reader

Home H1 내 iPhone, 일상에 더 쓸모 있게; About H1 귀찮게 굴지 않는 앱; 컨디션 for readiness, 중간 근무 for swing shift (AfterShift); 정체기, 기본 프로그램 (LiftLog); 벼룩 방지약, 이정표 (Whileback, Soon.); 거비차 / 진비차, 종반 속도전 (Shogiful); 승급 for promotion (Chessful);
포다리, 흐트러진 사 (Xiangqiful); 해외 택배 송장 번호 (Clippet); 평탄화 (MediaKit); 모빌 전체를 잠재우세요 (Tare); 롤링 전환율, 스토어프런트 (Pulse).

## For a Korean lawyer, if one ever reads the legal pages

알면서 수집하지 않습니다 ("knowingly"); the refund consent sentence; 광고 목적으로 판매하거나 공유하거나 사용하지 않습니다 (literal reading of an ambiguous English sentence); Clippet terms §6, §7, §9; 시행일 beside the printed "최종 업데이트".

## Review log

- 2026-12-29: ko.yml reviewed by a second model (copy-editing pass, placeholders, endings per place of printing). No native review yet.
- 2026-12-30: Tier 1 reviewed in 14 groups (40 to 170 strings changed per app page, meaning somewhere on nearly every page); H1s, titles and `quick_answer` read once more by the main session. No native review yet.
