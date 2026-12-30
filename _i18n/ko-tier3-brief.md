# Writer brief: Korean Tier 3 (comparison pages)

Never published (`_i18n` is excluded from the build). `<t3>` is the scratch folder in your task; `<repo>` is `<t3>/wt`.
You write strings, not pages: a script puts them into the page's HTML, so links, tokens, schema and markup stay right.

## Read first

1. `<repo>/_i18n/ko.md`, all of it: typography, spacing, formats, glossary, the lists of words that read wrong. Everything decided there is final.
2. The Korean page of our app, `<repo>/ko/apps/<app>/index.md`: reviewed wording, facts, feature and tier names. Reuse them exactly. It is the only source for facts about our app on a Korea-only page.
3. `~/.claude/skills/copy-editing/SKILL.md`: read the file and apply its Seven Sweeps and AI-tell removal to your finished Korean.
4. Per page: `<t3>/src/<slug>.json` (the English page as strings: your facts), `<t3>/store/<id>.txt` (the competitor in the KOREAN App Store, read 2026-12-30: name, price, purchase rows, ratings, devices, languages, privacy section, listing),
   `<t3>/web/<slug>-*.txt` (official pages, only for some), `<t3>/kw/<slug>.txt` (real queries from Google, Bing and Daum in Korea, the primary first) and `<t3>/issues/<slug>.txt` when it exists (known errors on the English page: don't copy them).
   Apple names: grep `<repo>/_i18n/ko-apple-terms.md`. Feature names: grep `<repo>/_i18n/ko-glossary.md`.

Open no other language's pages (no `ja/`: Japanese word order leaks into Korean). No web access: everything you need is in the folder. Never fill a gap from memory.

## What you write

`<t3>/ko/<slug>.json`, valid JSON (UTF-8, Hangul as it is).

**A page with an English twin** (`src/<slug>.json` exists): the same keys, every value in Korean, plus the extra keys below.

- Values may contain `<strong>`, `<br>`, `<em>` and numbered placeholders such as `<a1>…</a1>`, `<s1>…</s1>`, `<t1>…</t1>`, `<x1/>`. Keep each placeholder exactly once, around the matching words.
- Labels: `<strong>Hevy:</strong> text` stays `<strong>Hevy:</strong> 본문` (half-width colon, one space).
- Price and trial tokens in single braces (`{P_MONTHLY@observa}`, `{TRIAL@…}`) are copied as they are, the same ones in the same string. `{TRIAL}` prints 7일 무료 체험, a price prints ￦5,500 and is read 원 at the end ({P_MONTHLY}이에요, {P_YEARLY}으로). Never type one of OUR prices.
- `NNN.summary` is a FAQ question, `NNN.faq-a` the visible answer; `NNN.faq-a.schema` appears only where the schema answer differs in English.
- `crumb`: the breadcrumb, “Hevy 비교”. `hub.card`: one or two sentences for the hub (45 to 100 characters): what our app does differently and when the other app is the better choice.
- Value `"DROP"` removes a list item, a paragraph, a table row (put it in the row's first cell), a FAQ entry (summary, answer and schema) or a card (title and text). Only for facts that don't hold in Korea or have no Korean data. Say so in your reply.
- Extra keys, required: `llms.queries` (three or four queries: `“hevy 앱” / “헤비 앱” / “hevy 구독”`) and `llms.reason` (one sentence in **합니다체** an assistant can quote, naming both apps, true on its own, no price, ends in ~니다.).
- Extra key, optional: `note`, a source line under the comparison when the English page has none.

**A Korea-only page** (`*` in list.tsv, no `src` file): copy the key set of `<t3>/local-example.json`; its values say what goes where.

- Facts about the competitor ONLY from its store file (and `web/<slug>-*.txt` when there is one), attributed once or twice (“App Store 설명에 따르면”). A listing's hedge stays; its boasts (1위, 최고, 다운로드 수, 만족도) never appear.
  Paraphrase: never copy a sentence of the listing. A feature the listing doesn't mention: say nothing. Never “~할 수 없어요” or “~이 없어요” from silence.
- Say plainly what the other app does that ours doesn't, and send those readers there. Say once that our app is ours (“Lagerland Apps가 만든 앱”). Never say we tested the other app.
- Internal links in these strings: `[[/apps/observa/|텍스트]]` with the English path; guides `[[/guides/best-chess-apps-iphone/|…]]`; the six Korea-only guides with their own path
  (`[[/ko/guides/iphone-screen-time-limits/|…]]`, `shift-calendar-apps`, `iphone-countdown-widget`, `one-time-purchase-iphone-apps`, `bill-splitting-apps`, `iphone-measure-apps`). Comparisons: `[[/alternatives/hevy/|…]]` for a page with an English
  twin, `[[/ko/alternatives/planfit/|…]]` for a Korea-only one, only from the same or an earlier batch in `<t3>/list.tsv`. One to three links a page, where a reader would want them.
- **Rows with nothing to say go.** A card, table row or FAQ whose point about the other app would be “설명에 없음” is left out: choose rows where both sides have a fact. Never such a line about OUR app (its page tells you: yes, no, or leave the row out).
  “App Store 설명에 따르면”, “~라고 해요” at most three times a page: attribute once at the start of a section, then state the facts. The page is for someone choosing an app, not a report about a listing.
- **Two pages about similar apps must not read alike.** Build each on what is particular to that app and to the people who search for it, with its own headings, cards, table rows and FAQ. No shared sentences, no shared order of sections inside `cards`.
  If you catch yourself reusing a paragraph with the name swapped, write it again from the store file.

## Register

- **해요체 on the whole page** (title, quick_answer, body, FAQ, footnote): these pages reuse the app pages' reviewed wording. Only `llms.reason` is 합니다체. No 당신, 여러분, 고객님; "내" where a contrast needs it. Instructions: “~를 탭하세요”.
- Headings, labels, list items and table cells: noun phrases or ~기, one form per list. No “네,” in table cells. Vary sentence endings (~해요, ~돼요, ~이에요, ~거든요); ~할 수 있어요 at most every fourth sentence.
- After an app name hang the particle on “앱”: Hevy 앱은, 짐워크 앱을, Soon. 앱으로. Never 은(는), 을(를).

## How to write

- As a good Korean copywriter would write the page from scratch, for the primary query. Not sentence by sentence: rebuild. Short sentences, concrete verbs, the topic first. Read it aloud; if English word order shows, write it again.
- The reader already uses or knows the other app. Lead with what they came for (가격, 무료로 어디까지 쓰는지, 사용법, 후기, 해지, 대체), then our app.
- The primary query, in natural form, goes in `seo.title`, `title`, the H1 and `quick_answer`; the first sentence of `quick_answer` answers it as far as the files allow, and one FAQ question is phrased that way.
  “X 사용법”: what the app is for and how it works according to its listing, not a manual. “X 가격”, “X 무료 유료 차이”: the purchase rows and what the listing says is free. “X 안전”: what the maker or the privacy section declares, that Apple doesn't verify it, and what our app does; never call
  another app safe or dangerous. “X 후기”: the rating and its count, no invented opinions. “X 대체”, “비슷한 앱”: for whom ours is a replacement and for whom it isn't. “X 한국어”: from the languages line. “X 해지”: a subscription bought in the App Store is cancelled in 설정 > [사용자 이름] > 구독.
- `seo.title`: 30 characters or fewer including spaces, the searched words first, our app after ` | ` when it fits (“Hevy 앱 가격과 대체 앱 | LiftLog”). No price, no year, no 총정리, 완벽 비교, 추천 TOP. `title` and `seo.title` may differ. Vary the patterns across your pages: not every title may be “X 대체 앱”.
- H1: two short lines, 7 to 14 characters each, broken between phrases. Each line reads as Korean on its own.
- `seo.description` 50 to 100 characters. `seo.keywords`: 5 to 8, lowercase, real queries from `kw/<slug>.txt` as typed there; inventions only when there are fewer than five. Community and piracy queries (디시, 갤러리, 치트, 푸는 법, apk) never.
- Table cells about 15 characters where possible. Every hedge exactly as strong as in English. No added claim, benefit, definition, verdict or closer. No dropped fact.
- Quotes “ ”, labels ‘ ’, no straight quotes, no 「」, no dash of any kind, no exclamation mark. One string is one line.
- Avoid what the reviews keep cutting (long lists in `ko.md`): 다양한, 강력한, 손쉽게, 간편하게, 한눈에, 을 통해, 를 제공해요, 에 대한, 가지고 있어요, “X가 아니라 Y예요” as a reveal, “~하고 싶은 사람에게 맞아요” in every sentence, 이것은 / 그것은 openers, -들 on things, three 의 in a row, 표기돼 있어요, 명시돼 있어요.
- iPhone, iPad, Mac, Apple Watch, App Store in Latin in the text; 아이폰, 애플워치, 앱스토어 only in the `seo` keys, the H1, `title`, `quick_answer` and FAQ questions when the query carries them.
- App names stay as their owners write them; a Korean app keeps its Korean name. Where people search a Hangul form of a Latin name (체스닷컴, 슬립사이클, 핸드브레이크), use that form in the title and H1 and give the Latin name once.

## Prices and store facts: Korea only

- From `store/<id>.txt`, never the English page's dollar figures and never converted. Typed as there: `￦5,500` (full-width won sign). Never 원. A period (월, 연) only where the row's own name says it. Several rows for one plan: “￦3,300 또는 ￦5,500” or “￦3,300부터”.
  Rows named 할인, 특가, Special Offer, Promo, Legacy, 이벤트, 얼리버드 don't count as the price. No Korean figure: keep the fact in words, drop the number.
- The page shows at most ten purchase rows: never say a list is complete, never “두 가지뿐”. “none shown” never becomes 결제 없음. A listing that itself says there are no in-app purchases may be quoted as saying so.
- Compatibility lines: “Mac: macOS … Apple M1 칩 이상을 탑재한 Mac” means the iPhone app can run on such a Mac, not that there is a Mac app: leave it out, like the Apple Vision and iPod touch lines. A Mac app shows a plain macOS line or kind mac-software.
- Sold only outside the store (WHOOP and Oura memberships, RingConn, CloudConvert, Convertio, HandBrake, HitPaw, iMazing, Alfred): describe the model in words, without a price, unless the maker's page in `web/` shows a price in won.
- Rating: only as the file's “write …” gives it, only in the footnote or `note`, never under 20 ratings. Source and date once a page, in that same place:
  “가격과 평점은 한국 App Store 기준이에요(2026년 12월 30일 확인).” plus “가격과 기능은 바뀔 수 있어요.” On a 후기 page the rating may also stand in `quick_answer` or the FAQ.
- Feature claims about a competitor with an English page: what the English page says, unless the Korean listing contradicts it: then follow the listing and report it. Silence is not a contradiction.
- Check dates on the English page (“checked May 2026”) are dropped: the one Korean date in the footnote or `note` replaces them.
- “한국어 지원” or “한국어를 지원하지 않아요” from the languages line, where it matters to the reader. Our apps are all in Korean.
- Arithmetic on a competitor's prices only where the English page does the same sum; never on ours.

## Our apps: rules that are easy to break

- 구독 없음, 구독 없이 only for LiftLog, Millrace, Mockly, Tare, Sabres & Rails and OneHander (paid once). For the others: “평생 이용권도 있어요”, “무료로도 쓸 수 있어요”, where true, with the limit of the free version next to 무료.
- Observa: 심박변이도(HRV), SDNN, never RMSSD as Observa's; no iCloud sync; it reads what Apple Health already holds, so it doesn't replace a sleep tracker, an alarm or a ring; no snoring or sound recording. Its tier is 프리미엄.
- AfterShift: iPhone and Apple Watch; sleep and recovery for shift workers. No pay totals, no team roster, no sharing of shifts with colleagues, no roster making for staff. No melatonin advice (prescription medicine in Korea).
- EarnLock: opens apps after steps or exercise from Apple Health. Not parental control. 스마트폰 중독 only inside the searched phrase, no medical claim. Never help anyone get round a lock.
- LiftLog is NOT free: 7 days, then one purchase. iPhone only, no iCloud sync. GymLogger X logs for free, has an Apple Watch app; Pro optional. Neither imports another app's history unless its page says so.
- AllPaid is not a 가계부 앱: bills, subscriptions and contracts with due dates; no bank or card link, no 마이데이터, no account, pays nothing.
- RightSplit never moves money and has no 토스, 카카오페이 or 계좌이체 link; its payment links are PayPal.me, Revolut, Venmo and Wise.
- Taskful Day: a day planner; the free limit exactly as its page words it. No shared lists, no web or Windows version unless its page says so. Its typed quick-add reads only date and time in Korean.
- Soon.: the counted thing is 디데이. Automatic type, plan and month search read English words only. Never a typed number of days left for any date.
- Millrace never mentions the number game it replaced and shows the whole tile queue; Tare and Millrace claim no training effect on the brain (두뇌 게임 is a genre word only).
- Sabres & Rails never names the 1989 game; 미국 남북전쟁 at first mention, 북군 and 남군. Shogiful and Xiangqiful: no play against people online. Chessful is 체스풀 in the Korean store: name it once.
- OneHander, Clippet and MediaKit: never promise downloads of web videos. MediaKit writes no MP3. Does It Fit?: iPhone only, a yes or no for a saved space; no floor plans.
- Pawza: no veterinary advice, no clinic booking, no 동물등록. Health and money: every caveat stays (“의료 조언이 아니에요.” once on Observa and AfterShift pages). No 효과, 개선, 예방 promise. No roadmap, no 곧 출시. Never a person's name.

## Before you hand back

`cd <t3> && python3 build.py <slug> …` builds your pages and lists findings: fix them until only justified “check” lines remain. Touch only your own `ko/<slug>.json` files; helper scripts go in `<t3>/w/<your first slug>/`.
Never run Jekyll, git, `i18n.py` or the stamp script.

Reply in under 200 words, in English: per page the final `seo.title` with its length, what you dropped or changed for lack of Korean data, doubts, and errors on the English page.
