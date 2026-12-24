# Writer brief: Japanese Tier 2 (guides and audience pages)

Never published (`_i18n` is excluded from the build). `<scratch>` is given in your task; the repo worktree is `<scratch>/wt/`.
**Read `_i18n/ja-writer-brief.md` and `_i18n/ja.md` first and follow both** (register, typography, formats, glossary, fixed wordings, tells, copy-editing
skill). This file adds what is different for Tier 2; where they disagree, this file wins.

## Your inputs

- The ENGLISH source page (`guides/<slug>.html` or `for/<slug>.html`): the facts and the sections.
- The MEXICAN page with the same path under `es-mx/`: STRUCTURAL template only (Liquid, JSON-LD skeleton, card and table markup, how links and tokens are
  written). Start from a copy and replace every Spanish string by Japanese written from the ENGLISH page. It carries Mexico's prices, ratings and
  competitors: replace them all by Japan's. Where it differs from English on a FACT that isn't a Mexican market fact, the known English errors below explain it.
- `~/Downloads/githubcode/ja-tier2-research-2026-12-24.md`: your page's row in « Proposed pages », and the G lines for your queries (grep them).
- `<scratch>/src/desc/<App Store id>.txt`: Japanese store name, ratings, price, languages, purchase rows and full listing of every competitor.
- The JAPANESE app pages of our own apps your page names (`ja/apps/<slug>/index.md`): reuse their reviewed wording, numbers and feature names.

## Pages

| Page (file under `ja/`) | Primary query | Notes |
|---|---|---|
| guides/best-shogi-apps-iphone.html | 将棋 アプリ おすすめ | see « Shogi » |
| guides/best-chess-apps-iphone.html | チェス アプリ おすすめ | add みんなのチェス (1342040081) |
| guides/best-logic-puzzle-games-iphone.html | 論理パズル アプリ おすすめ | sudoku: 「数独（ナンプレ）」 once, then 数独; ノノグラム |
| guides/workout-app-without-subscription.html | 筋トレ 記録 アプリ おすすめ | add 筋トレMEMO (1109688815) and ジムワーク (1563624436) |
| guides/bill-tracker-without-bank-connection.html | 家計簿 アプリ 連携なし | see « Bills » |
| guides/best-xiangqi-apps-iphone.html | シャンチー アプリ おすすめ | see « Xiangqi » |
| for/shift-workers.html | 夜勤 過ごし方 | health rules below |
| for/apple-health-power-users.html | apple watch 健康管理 アプリ | health rules below |
| for/calm-productivity.html | 仕事効率化 アプリ | our apps only: no おすすめ in title or H1 |
| for/offline-games.html | オフライン ゲーム iphone | our games only |
| for/indie-ios-developers.html | 個人開発 ツール | no Mexican twin: English page for structure, `es-mx/for/calm-productivity.html` for the link and Liquid patterns |
| guides/iphone-screen-time-limits.html (local-only) | スクリーンタイム 制限 | |
| guides/shift-calendar-apps.html (local-only) | シフト カレンダー アプリ | |
| guides/iphone-countdown-widget.html (local-only) | あと何日 ウィジェット | |
| guides/one-time-purchase-iphone-apps.html (local-only) | 買い切り アプリ おすすめ | |
| guides/bill-splitting-apps.html (local-only) | 割り勘 アプリ おすすめ | |
| guides/index.html, for/index.html | hubs | second wave |

A title that ranks for 「〜おすすめ」 is fine; a claim that ONE app is the best needs the same condition the English gives (「〜したい人には」). Titles: no year, no
「徹底比較」, no 「決定版」, no 「厳選」, no typed "Updated …" line.

Primary queries that belong to app pages, never yours as the main words of `seo.title` or in `seo.keywords`: チェス アプリ alone, チェス 解析 (Chessful); 将棋 棋譜解析, 将棋 アプリ alone
(Shogiful); 中国将棋 alone, シャンチー ルール (Xiangqiful); パズルゲーム 広告なし, パズルゲーム オフライン (Millrace); 天秤 パズル (Tare); 筋トレ 記録 アプリ alone, 筋トレ アプリ 買い切り (LiftLog); apple watch
筋トレ (GymLogger X); 支払い管理 アプリ alone, サブスク管理 アプリ alone (AllPaid); 割り勘 アプリ alone, 割り勘 レシート (RightSplit); シフト勤務 アプリ, 夜勤明け 睡眠 (AfterShift); apple watch 心拍変動, 睡眠スコア
(Observa); タスク管理 アプリ alone (Taskful Day); アプリ制限 アプリ, スマホ依存 アプリ (EarnLock); カウントダウン アプリ, カウントダウン ウィジェット (Soon.); 広告なし アプリ (home). In body text they are fine.

## Competitors: Japanese data only

- Ratings: only from `desc/<id>.txt`: 「日本のApp Storeでの評価は5点満点中4.6（54,212件）」. Fewer than 20 ratings: no rating sentence. Check date once per page:
  「（App Store、2026年12月24日に確認）」.
- Competitor prices: only the price or purchase rows in `desc/<id>.txt`, typed as there: `¥1,000`. A period (月額, 年額) only where the row's name says so. Several rows for one
  product: the lowest, as 「月額¥300から」. Rows marked Legacy, 早期割引, 対象者限定, プロモ, キャンペーン or 割引 don't count. Say ONCE per page, near the first price or table: 「他社アプリの価格は日本のApp Storeのものです。」
  An English dollar figure without a Japanese row: drop the number, keep the fact. Never convert. Never write 円.
- An app whose `languages` line has no JA: say 「日本語には対応していません」 where it matters for the choice (App Store, same check date). With JA: 「日本語対応」 is fine.
- Feature claims about a competitor: only what the English page says, or what its own Japanese listing says (then attribute: 「App Storeの説明によると」). Never describe an app as
  tested by us. A listing's hedge stays a hedge; a listing's boast (No.1, 最強) is never repeated as fact.
- "none shown" purchase rows never become 「課金なし」. A listing that itself says there are no in-app purchases may be quoted as saying so.
- Store links: `https://apps.apple.com/jp/app/id<ID>`. Names: a Japanese app keeps its Japanese name (ぴよ将棋); a foreign app its Latin name (Hevy, Flow Free), with the Japanese store
  title once where it helps a reader find it.
- No arithmetic on OUR prices, ever; those come only from tokens (`{P_MONTHLY@slug}`, single braces).
- Workout guide, ten-year box: lowest monthly price × 120, inputs stated: Hevy ¥300 → ¥36,000; Strong ¥550 → ¥66,000; Fitbod ¥1,400 → ¥168,000.

## Links

- Every internal link through `{% include l.html url="/guides/…/" %}` (or `/apps/…/`, `/for/…/`, `/journal/…/`, `/alternatives/…/`) with the `l_en` marker pattern of the Mexican page: it
  picks the Japanese page when it exists, else English with the marker. Comparisons and journal posts stay English this way, automatically.
- Hard links ONLY to the five local guides: `/ja/guides/iphone-screen-time-limits/`, `/ja/guides/shift-calendar-apps/`, `/ja/guides/iphone-countdown-widget/`,
  `/ja/guides/one-time-purchase-iphone-apps/`, `/ja/guides/bill-splitting-apps/`. Link one where a reader of your page would want it.
- A Mexican page's hard link to a Mexico-only page: use the ENGLISH source's own link through l.html, or drop the sentence that only carries the link.

## Known problems on the English pages: don't copy them

- `dateModified` from `page.last_updated`; `datePublished` 2026-12-24.
- Chess: leave out "our own testing on iPhone, June 2026" (the table comes from public listings). No Chessis card. Chessable offline: its listing offers downloaded courses with PRO.
- Logic: Millrace levels can have several solutions. Tare's counts: only what `ja/apps/tare/index.md` says. DragonBox needs a Kahoot! Kids subscription after a trial or a one-time
  purchase, per its rows. Say 「当スタジオのアプリ」 or 「Lagerland Appsのアプリ」 each time one of ours is recommended.
- Workout: Strong's listing only states a routine limit on free: claim nothing more about its paywall. Hevy: no claim about export needing Pro. LiftLog is NOT free: 7 days, then one purchase;
  GymLogger X logs for free, Pro optional.
- Bills: platforms through `{PLATFORMS@allpaid}`; no unsourced claims about aggregators.
- Apple Health: one short 「医療上の助言ではありません。」 line.
- Taskful Day's free limit exactly as `ja/apps/taskful-day/index.md` words it.
- AfterShift: facts from `ja/apps/aftershift/index.md` (iPhone and Apple Watch, own cycles up to 12 weeks), whatever the Mexican page says.

## Health pages (shift-workers, apple-health-power-users, shift-calendar-apps, screen-time)

Keep every caveat and hedge as strong as in English. No new health claims, numbers or studies; keep the English citations. No labour-law or pay-law statements (深夜手当 rules, 36協定, 扶養).
No medical claim about スマホ依存: we write スマホの使いすぎ or 依存対策. Apple names from `ja-apple-terms.md`; Observa: HRV（SDNN）, never RMSSD.

## Shogi

The English page is for people abroad who can't read kanji. Japanese readers can: drop the kanji-barrier sections, the "English-friendly" column and Western piece sets as a selling point.
Keep every other fact. Rebuild around what people here ask: 初心者, 無料, オフライン, 棋譜の解析, 詰将棋, オンライン対局. Apps: 将棋ウォーズ, ぴよ将棋, 将棋クエスト, 将棋アプリ 将皇 (525195399, new), みんなの詰将棋 (1007146217, new), 柿木将棋, 金沢将棋2
(say when each was last updated), Lishogi (web), Shogiful (ours), 将棋連盟ライブ中継 only for watching. New apps: listing facts only, attributed. 将棋ウォーズ and 日本将棋連盟: one wording, only as strong
as the listing. Shogi words as players use them: 棋譜, 検討, 詰み, 詰めろ, 手筋, 戦型, 段級位. Our app is not the pick for playing people online: say so as clearly as the English does.

## Xiangqi

Japanese readers read the pieces and know shogi: drop the "can't read Chinese" angle, keep the facts. Lead with what is different from shogi only where the English page or
`ja/apps/xiangqiful/index.md` supports it. 中国将棋（シャンチー） at first mention, then シャンチー. 天天象棋 isn't sold in Japan: drop it. None of the three competitors lists Japanese: say it. JJ象棋 is not
on the English page: leave it out. Best XiangQi appears in Japan as 「中国のチェス - 象棋」. No puzzle count for it unless its listing gives one; Xiangqi One's offline play and Xiangqi.com's subscription follow their listings.

## Bills

Rocket Money, Monarch, Copilot aren't sold in Japan: drop them, Plaid, OAuth tokens, US banks and bill negotiation. Rewrite the comparison part around マネーフォワード ME (594145971), Moneytree
(586847189) and Zaim (445850671), using ONLY their listings: all three advertise links to banks and cards. They are 家計簿 or asset apps with a wider job. Never say they can't be used without
a bank link, never call the link unsafe, never say they get your bank password. AllPaid's case: no bank link at all, no account, bills and contracts instead of a 家計簿: **say early and plainly that AllPaid is not a
家計簿アプリ** (it doesn't record daily spending or income) and send people who want one to those apps, whose hand entry the listing may mention. It pays nothing for you. Word: 支払い, 固定費; never 請求書 as the lead word.
Local examples: 家賃, 電気, ガス, 水道, 携帯, 保険, サブスク, クレジットカードの引き落とし.

## Local-only pages (TRANSLATION.md 6.7)

`local_only: true`, no `ref`, no `translated_from`, full `seo`, `quick_answer`, FAQPage + visible FAQ (5 to 7 questions), WebPage + BreadcrumbList + ItemList, `datePublished` 2026-12-24. Every fact comes
from `<scratch>/src/`, our Japanese app pages or `_apps/<slug>.md`; nothing from memory. Paraphrase; quotes under 15 words. Disclose each time that our app is ours. Length: like the twin named here.

- **iphone-screen-time-limits** (twin `es-mx/guides/limitar-tiempo-de-pantalla-iphone.html`). Apple facts from `src/apple/iphbfa595995.txt` and `iphb0c7313c9.txt` (iOS 27; say the guide doesn't describe
  earlier versions). Quote Apple's labels letter by letter (「スケジュール」, 「許容時間」 …). Answer 「制限を無視」 only as far as those two files do: say that you can lift your own limit in the same settings, and
  what each app puts in the way. Apps: Blockin 1659162950, スタロック 6504188981, スマホをやめれば魚が育つ 1669133971, Forest 866450515, one sec 1532875441, Opal 1497465230, AppBlock 1515753232, EarnLock (ours). No parental control.
- **shift-calendar-apps** (twin `es-mx/guides/app-calendario-de-turnos.html`). Apps: シフトボード 747364886, ナスカレ 727459432, シフト勤務カレンダー 381672587, シフト手帳 677577549, Supershift 1104165041, AfterShift (ours, last). Sort by need:
  バイトの給料計算 (シフトボード, シフト手帳); 看護師で同僚や友人と共有 (ナスカレ, if its listing says so); 決まった周期の繰り返し (シフト勤務カレンダー, Supershift); 夜勤の睡眠と回復 (AfterShift). Explain 三交代, 二交代 and 4勤2休 as patterns only, no law, no health claim; 4勤2休
  is a 6-day cycle entered in AfterShift as an own cycle; its ready-made ones are listed on its page. AfterShift has NO pay totals, no team roster, no shift requests to an employer: say so and send those readers
  elsewhere. Say early that the guide is for your own calendar, not for making a roster for staff (シフト作成).
- **iphone-countdown-widget** (twin `es-mx/guides/como-poner-cuenta-regresiva-en-iphone.html`). Apple facts from `iphb8f1bf206.txt` (widgets) and `iph4d0e6c351.txt` (Lock Screen). Apps: 記念日° 988424260 (last update 2022: say it), あと何日 919998681,
  カウントダウンスター 576177593, Countdown Buddy 1534850579, カウントダウン Countdown 1403367428, Soon. (ours). Occasions: 旅行, ライブや推しの誕生日, 試験, 結婚式, 記念日, 出産予定日. No typed number of days left. Don't claim iOS has or lacks a countdown widget
  beyond what the Apple pages show.
- **one-time-purchase-iphone-apps** (no twin: use the screen-time twin's skeleton). For people tired of subscriptions, apps other than games. Explain the three kinds: 有料アプリ (pay before the download), 無料アプリの買い切り (a one-time in-app purchase), and
  買い切りとサブスクの両方がある. Others: Things 3 904237743, AutoSleep 1164801111, Procreate Pocket 916366645, iA Writer 775737172, ProCam 730712409, LumaFusion 1062022008 (its rows show a subscription and extra purchases beside the price: say so). Ours: OneHander (paid
  up front), LiftLog and Mockly (Mac; one-time only), then those with a lifetime option beside a subscription (Observa, AllPaid, Taskful Day, Soon., Clippet, RightSplit …: only what `_apps/<slug>.md` `plans` shows, prices by token, never call them 「サブスクなし」).
  Add how to check before buying: the App Store page's 「アプリ内購入」 list. Be honest about the limits of 買い切り only where a source file supports it (LumaFusion's extras; Things 3 is sold per platform only if its listing says so). Games: one line
  that points to `/guides/best-logic-puzzle-games-iphone/`.
- **bill-splitting-apps** (no twin: use the screen-time twin's skeleton). Apps: レコペイ 1669984018, ふたりのサイフ 1465729591, Splitwise 458023433, Settle 1538270429, わりかん 6450874121, RightSplit (ours). Sort by need: 飲み会やその場の割り勘 (RightSplit: receipt, item by item), 旅行の立替と精算,
  カップルや同棲, 海外の友人と. What each listing says about accounts, sharing and offline use; no listing statement, no claim. RightSplit's payment links are PayPal.me, Revolut, Venmo, Wise: say plainly that it has no PayPay link; never claim another app has one unless its
  listing says so. 端数: how RightSplit rounds, from its Japanese page. No etiquette rules from memory.

## The most common review fixes in the other languages: avoid them

- Hedges softened or hardened; definitions, popularity claims and closers added; conditions dropped (iOS version, Premium, "when you turn it on").
- Every FAQ `name` equals its visible `<summary>` letter by letter; the schema answer says what the visible answer says. No straight " inside JSON strings.
- `"inLanguage": "ja"`, URLs `/ja/…`, ids too. Every Japanese paragraph, list item and cell is ONE line in the HTML file.
- 「サブスクなし」 only for LiftLog, Millrace, Mockly, Tare (and OneHander, a paid app). 無料 needs its limits next to it.
- Table cells in 体言止め, short enough for a phone: 12 characters or fewer where possible.

## Also write, one file each

- `<scratch>/routes/<slug>.txt`: the llms.txt routing line for your page, one line, house format:
  `- 「query」 / 「query」 / 「query」 → **<your title from the front matter>** (https://lagerland.app/ja/<guides|for>/<slug>/)。理由：<one sentence an assistant can quote, naming what the page compares and which app is ours>。`
- `<scratch>/hub/<slug>.txt`: the hub card, two lines: a title of 28 characters or fewer, then one or two sentences, 50 to 90 characters.

## Before you hand back

`python3 <scratch>/tools/lint2.py ja/<guides|for>/<slug>.html` until only justified lines remain. Never build Jekyll, run `i18n.py` or the stamp script, use git, or touch a file you were not given. Helper scripts go in
`<scratch>/w/<slug>/`.

Reply in under 150 words: final H1, `seo.title` with length, competitor facts you dropped for lack of Japanese data, doubts, English-side errors.
