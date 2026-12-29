# Writer brief: Korean Tier 1 pages

For the agents who write the Korean pages. Never published. `<scratch>` = the scratchpad path in your prompt; repo worktree `<scratch>/wt/`
(work only there, absolute paths).

## Read first (only what you need)

1. `_i18n/ko.md`, all of it: register, spelling, formats, glossary, keyword table, care points, tells. Everything there is final.
2. Your app's section in `_i18n/ko-glossary.md` (and the tier table at its top, flags included) and in `_i18n/ko-keywords.md`. Apple names: grep `_i18n/ko-apple-terms.md`.
3. The ENGLISH source page. It holds the facts: every fact on your page is there or in the catalog that feeds it.
4. The MEXICAN page with the same path under `es-mx/` ONLY as the structural template: key set, list lengths, Liquid code, how tokens are
   written. Never translate from Spanish, and open no other language (no `ja/` either: Japanese word order and kanji words leak into Korean).
5. `~/.claude/skills/copy-editing/SKILL.md`: apply its Seven Sweeps and AI-tell removal to your finished Korean.

## How to write

- As a good Korean copywriter would write this page from scratch, for the page's primary query in `ko.md`. Not sentence by sentence: rebuild. Short sentences, concrete verbs, the topic
  first. Read each sentence aloud: if it still shows English word order, a stack of relative clauses before a noun, or a noun where Korean uses a verb, write it again.
- **해요체** on home, hub, app pages, support, about, transparency. **합니다체** on privacy, terms and the llms files. Never both on one page. Headings, labels, captions, table cells and list items
  end in a noun or in ~기 / ~음; one form per list. No 당신, 고객님, 여러분; "내" where a contrast needs it. The studio: Lagerland Apps, or no subject.
- After an app name hang the particle on "앱": Observa 앱은, Soon. 앱을. Never 은(는), 을(를), 이(가).
- Vary the endings (~해요, ~돼요, ~이에요, ~ㄹ 수 있어요, noun endings). ~할 수 있어요 at most every fourth sentence: usually the plain verb says it.
- Not 을 통해, 를 제공해요, 에 대한, 가지고 있어요, 가능해요 for "you can", plural -들 on things, 다양한, 강력한, 완벽한, 손쉽게, 간편하게.
- Spelling and spacing as fixed in `ko.md`. Quotes “ ”, UI labels in ‘ ’. No dash of any kind, no exclamation mark, no 「」.
- Every Korean paragraph is ONE line in the file, "double-quoted" strings in YAML (no `>` folding). Inside a string use curly quotes only.
- `seo.title`: 30 characters or fewer INCLUDING spaces and the app name: searched words first, then ` | ` and the app name. Count every character. `seo.description` 50 to
  100 characters with the primary query in natural form. Both count after tokens expand ({APP_COUNT} = 25). `seo.keywords` 5 to 8, real queries as typed, lowercase Latin.
- 아이폰, 애플워치, 맥북, 앱스토어 in Hangul only in the `seo` block and at most once in the H1 or `quick_answer`, when the primary query carries the word. Everywhere else iPhone, Apple Watch, Mac, App Store.
- H1 (`title` where the page type has one) and `quick_answer` answer the page's main question on their own, in two or three sentences.
- `faq`: every English question's facts, phrased the way Koreans ask (“~할 수 있나요?”, “~인가요?”). Same number of questions, plus “한국어를 지원하나요?” as an extra one
  where the page has no language question. Answers start with 네 or 아니요 where the question is yes/no. The FAQ also feeds the support page: keep the answers on sync,
  export, price, cancelling, platforms and privacy complete.
- Every caption, alt text, table cell, enrichment line and JSON-LD name in Korean. Nothing left in English except names.
- Korea's context: see "Content that needs care in Korea" in `ko.md`. Metric units. Replace US examples (Venmo, tax rules) by neutral wording where the fact allows it; invent nothing.

## Facts and machinery (never break these)

- Prices, app counts, platforms, trials only through the tokens the English and Mexican pages use, single braces: `{P_MONTHLY}`, `{P_YEARLY}`, `{P_LIFETIME}`,
  `{P_IAP:<ENGLISH label>}`, `{TRIAL}`, `{PLATFORMS}`, `{SAVE_YEARLY}`, `{P_ZERO}`, `{APP_COUNT}`, `{P_MONTHLY@slug}`. Never type ￦, ₩, 원 or a price.
  A price is read 원 at the end, so it takes 이에요, 을, 은, 으로 ({P_MONTHLY}이에요). `{TRIAL}` prints 7일 무료 체험 (을, 이, 으로). `{PLATFORMS}` prints iOS, iPadOS, macOS (를, 는, 로).
  `{SAVE_YEARLY}` prints a bare number: 약 {SAVE_YEARLY}% only where the English page uses it. `{APP_COUNT}` is a number: 앱 {APP_COUNT}개.
- Keep every hedge as strong as in English (may = ~할 수 있어요 / ~할 때가 있어요, about = 약, only = 만, optional = 선택 사항, "if you turn it on" = 켜면). Add no claim, benefit,
  definition or closing line; drop none.
- 구독 없음, 구독 없이 only for LiftLog, Millrace, Mockly and Tare (and where the English page itself says it, as for Sabres & Rails). Others: 구독은 선택 사항, 평생 이용권도 있어요, where true.
- Millrace never mentions the number title it replaced. Observa's HRV is SDNN, never RMSSD. Sabres & Rails never names the 1989 game. Shogiful, Chessful, Xiangqiful, Goful: AI only where
  the English page says AI; else 분석 엔진 or the engine's name. LiftLog: never say the four tiers have four different prices.
- Feature names exactly as the app's Korean interface shows them (glossary), in ‘ ’ when a reader must find the button. A label the glossary flags as defective is described, not quoted.
- App names, competitor names and "Lagerland Apps" stay in Latin script; Korean competitors keep their real names. Chessful: near the top and in the FAQ say that the Korean App Store lists it as 체스풀.
- Never any person's name, never one-person wording. Health, money and vet wording: nothing beyond the English, every caveat kept.

## Fixed wordings (use them word for word where the English says the same thing)

| English | Korean |
|---|---|
| Prices in USD; the App Store shows your local currency at checkout. | 가격은 한국 App Store 기준이에요. 다른 나라에서는 구입할 때 그 나라 통화로 표시돼요. |
| Apple handles refunds through the standard App Store refund flow. | 환불은 Apple이 App Store의 일반 환불 절차에 따라 처리해요. |
| Lifetime is a one-time purchase and does not auto-renew. | 평생 이용권은 한 번만 결제하고, 자동으로 갱신되지 않아요. |
| Monthly, Annual, and Lifetime all support Family Sharing. | 월간, 연간, 평생 이용권 모두 가족 공유를 지원해요. |
| … start with a {TRIAL} for new subscribers / eligible Apple Accounts | 처음 구독하면 {TRIAL}으로 시작해요 / 대상 Apple 계정은 {TRIAL}으로 시작해요 |
| cancel before it ends and you aren't charged | 체험이 끝나기 전에 취소하면 요금이 청구되지 않아요 |
| renew automatically until you cancel | 취소할 때까지 자동으로 갱신돼요 |
| Cancel in Settings, your name, Subscriptions | 설정 > [사용자 이름] > 구독에서 취소할 수 있어요 |
| There is no subscription to cancel | 구독이 없으니 취소할 것도 없어요 |
| one-time purchase (label) / Lifetime (plan name) | 1회 결제 / 평생 이용권 |
| Monthly / Annual (plan names) | 월간 / 연간 |
| Everything in Free / in Pro · Monthly | 무료 버전의 모든 기능 / Pro 월간의 모든 기능 |
| no account, no sign-up | 계정도 가입도 필요 없어요 (label: 계정 불필요) |
| no ads, no analytics, no third-party SDKs | 광고도, 분석 도구도, 제3자 SDK도 없어요 |
| Lagerland Apps has no server | Lagerland Apps는 서버를 운영하지 않아요 |
| your own private iCloud (database) | 내 iCloud의 비공개 데이터베이스 |
| stays on your device / iPhone | 데이터는 기기(iPhone)에만 저장되고 밖으로 나가지 않아요 (only where the English says nothing leaves it) |
| on-device | 기기에서, 기기 안에서 |
| tips support the developer and unlock nothing | 후원은 개발을 응원하는 용도이고, 추가되는 기능은 없어요 |
| not medical advice / not a medical device | 의료 조언이 아니에요 / 의료 기기가 아니에요 |
| Yes, the app is in Korean | 네, 앱을 한국어로 쓸 수 있어요. |
| Data Not Collected (label) | 데이터가 수집되지 않음 |
| Requires iOS 18 or later | iOS 18 이상이 필요해요 |

## Links

Pages that will exist in Korean: `/ko/`, `/ko/apps/`, `/ko/apps/<slug>/` with `support/` and `privacy/`, `/ko/lagerland-apps/`, `/ko/support/`,
`/ko/transparency/`. EVERY other target (journal, guides, for, alternatives, coaches) goes to the ENGLISH URL with `hreflang="en"` and the marker, even where the
Mexican page links to a Mexican page:
- front-matter strings: `<a href=\"/journal/<slug>/\" hreflang=\"en\">…</a> (영문)`; markdown: `[…](/journal/<slug>/){: hreflang="en"} (영문)`;
- Liquid pages: the `l.html` pattern the Mexican page uses (it picks URL and marker itself).
A Mexico-only page has no counterpart: link what the ENGLISH source links to, or nothing.

## Front matter

`ref`, `permalink` (`/ko/...`), `translated_from` = the English page's current `last_updated` (plain date), `slug` and `layout` as in the Mexican twin,
`last_updated: 2026-12-29` (privacy and terms keep the ENGLISH policy date). Never `lang`. Replace `es-mx` in Liquid code, data keys and URLs by `ko`
(`site.data.i18n_transparency.ko`), variable names like `mx_apps` by `ko_apps`, `"inLanguage": "es-MX"` by `"ko"`. Goful keeps `sitemap: false`, `noindex: true` and
its comment. `og_tagline` where the twin has one: 20 characters or fewer. App pages: `ko/apps/<slug>/index.md`, English source `_apps/<slug>.md`, body included
when the English has `show_body: true`; `related_journal` holds only `anchor`.
Support page of your app: `ko/apps/<slug>/support/index.html`, English `apps/<slug>/support/index.html`, structure from the Mexican twin: only front matter with a `seo` block. Title
“<App> 고객 지원”-style with the searched help words, description that promises only what the FAQ answers.

## Before you hand back

Run `python3 <scratch>/tools/lint.py <your files>` and fix everything it reports, or say why a line is right. Write each file with the Write tool in one go. Helper scripts go in
`<scratch>/w/<slug>/`. Never build Jekyll, run i18n.py or the stamp script, use git, start other agents, or touch files you were not given. Report English-side errors, don't fix them.

Reply in under 120 words: paths, final `seo.title` with its length, sentences you left out, doubts, English-side errors.
