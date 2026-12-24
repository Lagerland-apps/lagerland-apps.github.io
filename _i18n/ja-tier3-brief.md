# Writer brief: Japanese Tier 3 (comparison pages)

Never published (`_i18n` is excluded from the build). `<t3>` is the scratch folder in your task; `<repo>` is `<t3>/wt`.
You write strings, not pages: a script puts them into the page's HTML, so links, tokens, schema and markup stay right.

## Read first

1. `<repo>/_i18n/ja.md`, all of it: register (です・ます, no あなた), typography, formats, glossary, tells to cut. Everything decided there is final.
2. The Japanese page of our app, `<repo>/ja/apps/<app>/index.md`: reviewed wording, facts, feature and tier names. Reuse them exactly. It is the only source for facts about our app
   on a Japan-only page.
3. `~/.claude/skills/copy-editing/SKILL.md`: read the file and apply its Seven Sweeps and AI-tell removal to your finished Japanese.
4. Per page: `<t3>/src/<slug>.json` (the English page as strings: your facts), `<t3>/store/<id>.txt` (the competitor in the JAPANESE App Store, read 2026-12-24: name, price, purchase rows, ratings,
   devices, languages, privacy section, listing; the ids are in `<t3>/sid.json` and `sidx.json`), `<t3>/web/<slug>-*.txt` (official pages, only for some), `<t3>/kw/<slug>.txt` (real queries from
   Google and Bing Japan, the primary first) and `<t3>/issues/<slug>.txt` when it exists (known errors on the English page: don't copy them). `<t3>/list.tsv` lists all 152 pages (batch, slug, app, primary).
   Apple names: grep `<repo>/_i18n/ja-apple-terms.md`. Feature names: grep `<repo>/_i18n/ja-glossary.md`.

Open no other language's pages. No web access: everything you need is in the folder. Never fill a gap from memory.

## What you write

`<t3>/ja/<slug>.json`, valid JSON (UTF-8, Japanese characters as they are).

**A page with an English twin** (`src/<slug>.json` exists): the same keys, every value in Japanese, plus the extra keys below.

- Values may contain `<strong>`, `<br>`, `<em>` and numbered placeholders such as `<a1>…</a1>`, `<s1>…</s1>`, `<t1>…</t1>`, `<x1/>`. Keep each placeholder exactly once, around the matching words.
- Labels: `<strong>Hevy:</strong> text` becomes `<strong>Hevy：</strong>本文` (full-width colon, no space).
- Price and trial tokens in single braces (`{P_MONTHLY@observa}`, `{TRIAL@…}`) are copied as they are, the same ones in the same string. `{TRIAL}` prints 「7日間の無料トライアル」. Never type one of OUR prices.
- `NNN.summary` is a FAQ question, `NNN.faq-a` the visible answer; `NNN.faq-a.schema` appears only where the schema answer differs in English.
- `crumb`: the breadcrumb, 「Hevyとの比較」. `hub.card`: one or two sentences for the hub (45 to 90 characters): what our app does differently and when the other app is the better choice.
- Value `"DROP"` removes a list item, a paragraph, a table row (put it in the row's first cell), a FAQ entry (summary, answer and schema) or a card (title and text). Only for facts that don't hold in Japan or
  have no Japanese data. Say so in your reply.
- Extra keys, required: `llms.queries` (three or four queries: `「hevy アプリ 使い方」 / 「hevy 使い方」 / 「hevy 代わり」`) and `llms.reason` (one sentence an assistant can quote, naming both apps, true on its own, no price, ends in 。).
- Extra key, optional: `note`, a source line under the comparison when the English page has none.

**A Japan-only page** (`*` in list.tsv, no `src` file): copy the key set of `<t3>/local-example.json`; its values say what goes where.

- Facts about the competitor ONLY from its store file (and `web/<slug>-*.txt` when there is one), attributed once or twice (「App Storeの説明によると」). A listing's hedge stays; its boasts (No.1, 最強, 満足度) never appear.
  Paraphrase: never copy a sentence of the listing; quotes under 15 words. A feature the listing doesn't mention: say nothing, or 「App Storeの説明には記載がありません」 where the reader needs it. Never 「〜できません」 from silence.
- Say plainly what the other app does that ours doesn't, and send those readers there. Say once that our app is ours (「当スタジオのアプリ」 or 「Lagerland Appsのアプリ」). Never say we tested the other app.
- Internal links in these strings: `[[/apps/observa/|テキスト]]` with the English path; guides `[[/guides/best-shogi-apps-iphone/|…]]`; the five Japan-only guides with their own path
  (`[[/ja/guides/iphone-screen-time-limits/|…]]`, `shift-calendar-apps`, `iphone-countdown-widget`, `one-time-purchase-iphone-apps`, `bill-splitting-apps`). Comparisons: `[[/alternatives/hevy/|…]]` for a page with an English
  twin, `[[/ja/alternatives/kintore-memo/|…]]` for a Japan-only one, only from the same or an earlier batch. One to three links a page, where a reader would want them.
- **Rows with nothing to say go.** A card, table row or FAQ whose point about the other app would be 「記載なし」 is left out: choose rows where both sides have a fact. 「記載がありません」 at most once a page, and never about OUR app (its page tells you: yes, no, or leave the row out).
  「App Storeの説明によると」, 「〜と説明されています」, 「掲載」 at most three times a page: attribute once at the start of a section, then state the facts. The page is for someone choosing an app, not a report about a listing.
- **Two pages about similar apps must not read alike.** Build each on what is particular to that app and to the people who search for it, with its own headings, cards, table rows and FAQ. No shared sentences, no
  shared order of sections inside `cards`. If you catch yourself reusing a paragraph with the name swapped, write it again from the store file.

## How to write

- As a good Japanese copywriter would write the page from scratch, for the primary query. Not sentence by sentence: rebuild. Short sentences, concrete verbs, the topic first. Read it aloud; if English word order shows, write it again.
- The reader already uses or knows the other app. Lead with what they came for (料金, 無料でどこまで使えるか, 使い方, 解約, 代わり), then our app.
- The primary query, in natural form, goes in `seo.title`, `title`, the H1 and `quick_answer`; the first sentence of `quick_answer` answers it as far as the files allow, and one FAQ question is phrased that way.
  「X 使い方」: describe what the app is for and how it works according to its listing, not a manual. 「X 料金」 and 「無料 有料 違い」: the purchase rows and what the listing says is free. 「X 安全性」: what the privacy section declares, that Apple doesn't
  verify it, and what our app does; never call another app safe or dangerous. 「X 代わり」: for whom ours is a replacement and for whom it isn't. 「X 日本語」: from the languages line. 「X 解約」: a subscription bought in the App Store is cancelled in 「設定」＞自分の名前＞「サブスクリプション」; link `[[/support/|…]]`.
  「X 評判」 and 「口コミ」: the rating and its count, no invented opinions.
- `seo.title`: 30 characters or fewer, the searched words first, our app after ｜ when it fits (「Hevyの使い方と買い切りの代わり｜LiftLog」). No price, no year, no 「徹底比較」 「決定版」 「厳選」 「おすすめ」. `title` and `seo.title` may differ. Vary the patterns across your pages: not every
  title may be 「Xの代わりになるアプリ」.
- H1: two short lines, 8 to 14 characters each, broken between phrases. Each line reads as Japanese on its own.
- `seo.description` 50 to 100 characters. `seo.keywords`: 5 to 8, lowercase, real queries from `kw/<slug>.txt` as typed there (with the spaces), inventions only when there are fewer than five.
- Headings, labels, list items and table cells: 体言止め or short forms, one form per list. Table cells about 12 characters where possible. Running text: です・ます.
- Every hedge exactly as strong as in English. No added claim, benefit, definition, verdict or closer. No dropped fact.
- No space between Japanese and Latin letters or digits. 、。「」（）：？ full-width. No “ ”, no straight quotes, no dash of any kind, no ！. One string is one line.
- Avoid what the reviews keep cutting: 〜することができます, 〜を提供します, さまざまな, 〜だけでなく, 〜ではなく…です as a reveal, 手軽に, 簡単に as filler, シームレス, 直感的, それぞれ, 一方で at every turn, 「〜したい人に向いています」 in every sentence, three の in a row,
  これは / それは openers, 「はい、」 in table cells, passive where an active verb works.
- App names stay as their owners write them; a Japanese app keeps its Japanese name. The Japanese store name once where it helps people find the app.

## Prices and store facts: Japan only

- From `store/<id>.txt`, never the English page's dollar figures and never converted. Typed as there: `¥1,000`. Never 円. A period (月額, 年額) only where the row's own name says it. Several rows for one plan: 「¥300または¥550」 or 「¥300から」.
  Rows named 早期割引, 対象者限定, キャンペーン, 割引, Legacy or Promo don't count. No Japanese figure: keep the fact in words, drop the number.
- The page shows at most ten purchase rows: never say a list is complete, never 「〜の2種類だけ」. 「badge on the page: not seen」 may become 「App Storeの掲載にアプリ内購入の表示はありません」.
- Compatibility lines: 「Mac: macOS … M1以降のチップを搭載したMac」 means the iPhone app can run on such a Mac, not that there is a Mac app: leave it out, like the Apple Vision and iPod touch lines. A Mac app shows a plain macOS line or kind mac-software.
- 「none shown」 never becomes 「課金なし」. A listing that itself says there are no in-app purchases may be quoted as saying so.
- Sold only outside the store (WHOOP and Oura memberships, CloudConvert, Convertio, HandBrake, HitPaw, RingConn, the Brick tag, KENTO): describe the model in words, without a price.
- Rating: only as the file's 「write …」 gives it, only in the footnote or `note`, never under 20 ratings. Source and date once a page, in that same place:
  「価格と評価は日本のApp Storeの掲載内容です（2026年12月24日に確認）。」 plus 「価格と機能は変わることがあります。」
- Feature claims about a competitor with an English page: what the English page says, unless the Japanese listing contradicts it: then follow the listing and report it. Silence is not a contradiction.
- Check dates on the English page (「checked May 2026」) are dropped: the one Japanese date in the footnote or `note` replaces them.
- 「日本語対応」 or 「日本語には対応していません」 from the languages line, where it matters to the reader.
- Arithmetic on a competitor's prices only where the English page does the same sum; never on ours.

## Our apps: rules that are easy to break

- 「サブスクなし」 only for LiftLog, Millrace, Mockly, Tare, Sabres & Rails and OneHander (paid once). For the others: 「買い切りも選べます」, 「無料でも使えます」, where true, with the limit of the free version next to 無料.
- Observa: HRV（SDNN）, never RMSSD as Observa's; no iCloud sync; it reads what Apple Health already holds, so it doesn't replace a sleep tracker, an alarm or a ring; no snoring or sound recording. Its tier is プレミアム.
- AfterShift: iPhone and Apple Watch; sleep and recovery for shift workers. No pay totals, no team roster, no sharing of shifts with colleagues, no roster making for staff.
- EarnLock: opens apps after steps or exercise from Apple Health. Not parental control. スマホの使いすぎ or 依存対策, no medical claim.
- LiftLog is NOT free: 7 days, then one purchase. iPhone only, no iCloud sync. GymLogger X logs for free, has an Apple Watch app; Pro optional. Neither imports another app's history unless its page says so.
- AllPaid is not a 家計簿アプリ: bills, subscriptions and contracts with due dates; no bank link, no account, pays nothing. Lead word 支払い, never 請求書.
- RightSplit never moves money and has no PayPay link; its payment links are PayPal.me, Revolut, Venmo and Wise.
- Taskful Day: a day planner; the free limit exactly as its page words it. No shared lists, no web or Windows version unless its page says so.
- Millrace never mentions the number game it replaced; Tare and Millrace claim no training effect on the brain (「脳トレ」 is a genre word only).
- Sabres & Rails never names the 1989 game. Shogiful and Xiangqiful: no play against people online. Shogi and go readers know the rules: no beginner's explanation the English gives to foreigners, no 「漢字が読めなくても」 angle.
- OneHander, Clippet and MediaKit: never promise downloads of web videos. MediaKit writes no MP3.
- Does It Fit?: iPhone only, a yes or no for a saved space; no floor plans.
- Pawza: no veterinary advice, no clinic booking. Whileback is 「いつぶり」 in the Japanese store: name it once. Chessful is 「チェスフル」 there: once.
- Health and money: every caveat stays (「医療上の助言ではありません。」 once on Observa and AfterShift pages). No 効果, 改善, 予防 promise. No roadmap, no 「まもなく」. Never a person's name.

## Before you hand back

`cd <t3> && python3 build.py <slug> …` builds your pages and lists findings: fix them until only justified 「check」 lines remain. Touch only your own `ja/<slug>.json` files; helper scripts go in `<t3>/w/<your first slug>/`.
Never run Jekyll, git, `i18n.py` or the stamp script.

Reply in under 200 words, in English: per page the final `seo.title` with its length, what you dropped or changed for lack of Japanese data, doubts, and errors on the English page.
