# Language sheet: Japanese (ja), Japan

Never published (`_i18n` is excluded from the build). Rulebook: TRANSLATION.md. Read this sheet before writing or
reviewing any Japanese page. Every decision a translator would otherwise make differently per page lives here.
Pages are written from the ENGLISH pages, never from another translation.

## Status

| Item | Status |
|---|---|
| Setup (config default, locales.yml block, `_data/i18n/ja.yml`, sitemap and feed stubs) | done 2026-12-24 (ja.yml written by a Sonnet agent, reviewed and copy-edited by another model: 103 of 371 values changed; rendered with throwaway app, support and privacy pages at 1280 and 320 px) |
| Keyword research (Tier 1) | 2026-12-24: Google suggest (hl=ja, gl=jp), Bing (ja-JP), App Store hints (storefront 143462), "People also ask" for 10 queries, Search Console filtered to Japan. Raw data: `_i18n/ja-keywords.md` |
| Tier 1 pages | written (Sonnet, one writer per app page) and reviewed by separate agents on another model 2026-12-24, no native review yet: home, apps hub, 26 app pages (Goful unlisted), 26 support pages, 26 privacy policies + Clippet terms, about, support hub, transparency (+ `_data/i18n_transparency/ja.yml`), llms.txt, llms-full.txt, 26 OG cards. Home, hub, about and every app page had a blind back-translation check |
| Tier 2 pages | written (Sonnet, one writer per page) and reviewed by five separate agents on another model 2026-12-24, no native review yet: 6 guides, 5 local-only guides (iphone-screen-time-limits, shift-calendar-apps, iphone-countdown-widget, one-time-purchase-iphone-apps, bill-splitting-apps), 5 audience pages (for/indie-ios-developers included: Japan is the only language that has it), both hubs, 16 llms.txt lines. Tier 2 complete |
| Tier 3 pages | written (Sonnet, three to five pages per writer) and reviewed by separate agents on another model 2026-12-24, no native review yet: hub and 151 comparisons in batches 1 to 4 (22, 27, 41, 61), incl. 71 Japan-only: shoko, minna-no-tsumeshogi, hyakutan-shogi, kento-shogi, kifumi-ai, duolingo-chess, minna-no-chess, age-of-history, stresswatch, sleep-cycle, jukusui-alarm, sleep-meister, stress-scan, otterlife, ringconn, supershift, nasukare, shift-work-calendar, shifter, kintore-memo, burnfit, gymwork, nike-training-club, smayame, blockin, sutarokku, shuchu, appblock, oazuke, todoist, ticktick, structured, microsoft-to-do, google-tasks, tiimo, lifebear, jorte, keizoku-suru-gijutsu, minchalle, my-routine, thedaybefore, ato-nannichi, koishite, cajico, petnote-plus, pet-techo, dokonoko, ilovepdf, smallpdf, kantan-douga-asshuku, the-unarchiver, clipy, copipe-cho, clibor, aloha-browser, sleipnir, firefox-focus, duckduckgo, moneyforward-me, zaim, moneytree, walica, paypay-warikan, recopay, iphone-measure-app, madori-touch, magicplan, block-blast, mainichi-noutore, peak, lumosity. Tier 3 complete; what was left out and why: see the research file |
| Tier 4 pages | written (Sonnet, two to five posts per writer) and reviewed by separate agents on another model, 2026-12-24, no native review yet: journal hub and 156 posts in batches 1 to 10 (15, 22, 12, 12, 16, 14, 15, 20, 13, 17), 127 of them Japan-only. More batches follow |
| Live | yes, `live: true` since 2026-12-24 (Tier 1; 81 indexable URLs, 99 with Tier 2, Goful's 3 pages unlisted) |
| Native review | none (NATIVE REVIEWER: none). Every page is logged as "no native review yet" |
| Build time | 219 s for the full site before Japanese (2026-12-24) |

## Market and register

- Market: Japan. Folder `/ja/`, `<html lang="ja">`, hreflang `ja`, og:locale `ja_JP`, territory JPN, currency JPY.
- Engines (TRANSLATION.md 7.4): Google first (Yahoo! JAPAN shows Google's results), then Bing. Tools: Search Console, Bing Webmaster Tools.
- **Formality: です・ます on every page, without あなた.** Reasons: the rulebook default; Apple Japan writes です・ます; our 26 apps'
  Japanese catalogs write です・ます (about 14,000 strings with it), so app strings can be quoted as they are.
- Drop the subject. Where a contrast needs one: 「自分の」, 「手元の」, 「ご自身の」 (health and privacy). Third person in policies: 「ユーザー」. Never 「お客様」
  (a company voice; the site speaks for a one-person studio) and never あなた, except inside a quoted app string.
- だ・である never, except in 体言止め headings, labels, table cells and list items. Within one list: all 体言止め or all です・ます.
- Instructions: 「〜をタップします」 in steps, 「〜してください」 only for a real request. Requests for contact: 「ご連絡ください」.
- The studio: 「Lagerland Apps」 or 「開発者」. "we / I" is dropped or written 「開発者」. Never 弊社, 当社, 私.
- Keigo stays light: no 「〜させていただきます」, no 「ご利用いただけます」 where 「使えます」 says it.

## Typography and punctuation

- Full-width 、。「」（）：？！ ; nested quotes 『』. No “ ” and no straight quotes in visible text. No full stop after a closing 」 that ends a label.
- Half-width digits and Latin letters. **No space between Japanese and Latin letters or digits** (Apple Japan: 5,861 against 77).
  Our app strings are mixed: remove the space when a label is quoted in running text.
- ！ at most never in body text. ？ is full-width, also after Latin.
- Lists of nouns: 、 in sentences, ・ in titles, labels and headings (「睡眠・HRV・回復」). Before the last item no 「と」 is needed.
- Ranges with 〜 (「3〜5回」, 「24〜48時間」). No em or en dash anywhere, and no ― or ── as a pause: write two sentences.
- Menu paths as Apple Japan writes them: 「設定」＞「[自分の名前]」＞「サブスクリプション」 (full-width ＞, each part in 「」). UI labels in 「」.
- Numbers: 1,000 with a comma, decimal point, 30% half-width, units without a space (5kg, 8時間, 35℃, 5GB). 万 for round numbers from 10,000 up in prose.
- Times: 「午後10時30分」 or 「22:30」 (one form per page). Dates 「2026年12月24日」, printed by date.html.
- SEO titles: 30 characters or fewer, searched words first, the app name last after ｜ (「カウントダウンアプリ｜Soon.」). Descriptions 50 to 100 characters.
- Katakana with the long vowel: ユーザー, ブラウザー is written ブラウザ (searched form), サーバー, フォルダ, カテゴリ, デベロッパ only when Apple's label is quoted (else 開発者).
- Counters: アプリ「本」 (「{APP_COUNT}本のアプリ」), ウィジェット「種類」, 画面「枚」, 問題「問」.
- Kanji or kana: ください, できる, すべて, さまざまな (a tell, avoid), とき, こと, もの, ため, ほか, いつでも in kana; 今日, 毎日, 一度 in kanji.
- Line breaks: never force one with <br> inside a word; CSS handles `line-break: strict`.

## Formats (checked 2026-12-24 against the Japanese App Store)

Source: iTunes lookup API (`country=jp&lang=ja_jp`) for all 25 live apps and Things 3, and their apps.apple.com/jp product pages.

| What | Format seen | Where | In the site |
|---|---|---|---|
| Price | `¥2,000`, `¥150`, `¥600`: half-width ¥ (U+00A5) first, no space, comma for thousands, no decimals | Mockly, OneHander, Things 3 (`¥1,500`); purchase rows (「プレミアム月額 ¥600」) | locales.yml `JPY: position before, decimals 0, group ","` |
| Free app | `無料` | every free app of ours | `strings.free` |
| In-app purchases | 「アプリ内購入」 | Observa page | glossary |
| Privacy label | 「データの収集なし」 | Observa page | glossary |
| Family Sharing | 「ファミリー共有」 | Observa page | `strings.family_sharing` |
| Ratings / reviews | 「評価とレビュー」, 「1件の評価」 | Observa page | glossary |

Stamp and postmark dates are year first (`26.03.28`, `stamp_date` in locales.yml): 03.12.25 would read as 2003. The home page prints two such dates
itself (`pm_date`, `pm`): use `%y.%m.%d` there too.

Price line pattern: `無料、プレミアムは¥600/月、¥4,000/年または¥6,000（買い切り）`. Trial label `7日間の無料トライアル`. Zero price: `{P_ZERO}` prints `¥0`.
The joining marks 、。： and the missing spaces come from the `punct` block in locales.yml, new with this language.
Note: the App Store shows the developer's personal name and address. That never goes on the site: "Lagerland Apps".

## Glossary

Companion files: `_i18n/ja-glossary.md` (per app: verbatim Japanese strings, App Store name, subtitle and keyword field) and
`_i18n/ja-apple-terms.md` (Apple Japan's own names with sources). A feature name is written exactly as the app's Japanese
interface shows it unless the glossary flags it as defective; an Apple name exactly as Apple Japan writes it.

**Language claims.** All 26 apps have a Japanese catalog (99 to 100% of keys), and the Japanese storefront lists Japanese for all 25 live
apps (read 2026-12-24), OneHander included since 1.3.7. So every page may say the app is in Japanese.
Siri phrases are in Japanese in every app that has them except RightSplit (English only: never print a Japanese command for it). On a Japanese iPhone Whileback answers to 「いつぶり」.

**Paid tier names** per app: table at the top of `_i18n/ja-glossary.md` (from the Japanese store's purchase rows). Monthly and yearly are 月額 and 年額.

**App names in Japan.** Names stay in Latin script (TRANSLATION.md 8.3). Two apps carry a Japanese name in the store: Chessful is
「チェスフル」 there (its Home Screen name stays Chessful), and Whileback is 「いつぶり」 in the store AND under the icon. Decided
2026-12-24: write Chessful and Whileback everywhere, and name the Japanese form once near the top of those app pages and in their FAQ, so readers find the app.
Competitors that are Japanese apps keep their real Japanese names, not the transliteration: 将棋ウォーズ, ぴよ将棋, 将棋クエスト; the engine is やねうら王（YaneuraOu） at first mention.

The terms that matter most across the site:

| English | Japanese on the site | Source |
|---|---|---|
| (address) you | no pronoun; です・ます | this sheet |
| Download on the App Store (badge) | App Store / からダウンロード (large name first) | Apple badge artwork ja-jp, read 2026-12-24 |
| Free / In-App Purchases | 無料 / アプリ内購入 | Japanese App Store |
| subscription / cancel | サブスクリプション (サブスク in titles, keywords and light prose) / 解約; the button is 「サブスクリプションをキャンセル」 | support.apple.com/ja-jp/118428, keywords |
| request a refund | reportaproblem.apple.com: 「返金をリクエストする」 | support.apple.com/ja-jp/118223 |
| lifetime (purchase) | 買い切り everywhere on the site (a plan card named 買い切り shows the bare price, no suffix) (apps show 買い切り, 永久, 永久版 or ライフタイム: flagged in the glossary) | store purchase rows, keywords |
| free trial | 無料トライアル | Apple Japan, app catalogs |
| Family Sharing | ファミリー共有 | Apple Japan |
| Settings / System Settings | 「設定」 / 「システム設定」 | Apple Japan |
| Apple Account | Apple Account | Apple Japan (317 hits, never アカウント) |
| Health app / Apple Health | ヘルスケアアプリ, 「ヘルスケア」 / Appleのヘルスケア | Apple Japan |
| HRV | 心拍変動（HRV） at first mention, then HRV as in Observa; SDNN for Apple Health | Apple Japan, Observa catalog |
| resting heart rate | 安静時心拍数 | Apple Japan, Observa |
| readiness | Observa レディネス, AfterShift 準備度, GymLogger X コンディション: each app's own label. Apple's own Watch feature is also 準備度: write 「AfterShiftの準備度」 where the two could be confused | app catalogs, support.apple.com/ja-jp watchOS guide |
| sleep score / sleep debt | 睡眠スコア / 睡眠負債 | Apple Japan, catalogs, keywords |
| sleep stages | 覚醒, レム, コア, 深い as labels; 「レム睡眠」, 「コア睡眠」, 「深い睡眠」 in sentences; 睡眠ステージ | Apple Japan, Observa |
| heart rate zones | 心拍数範囲 for Apple's feature; an app's own label otherwise | Apple Japan |
| video | 動画 in our copy (searched, and in MediaKit); ビデオ only in Apple's own labels | keywords, Apple Japan |
| Screen Time | スクリーンタイム; iOS 27 「スケジュール」 and 「許容時間」 (iOS 26 and earlier: 「休止時間」) | Apple Japan |
| Focus / Sleep Focus | 集中モード / 「睡眠」集中モード | Apple Japan |
| Home Screen / Lock Screen | ホーム画面 / ロック画面 | Apple Japan |
| Live Activities / Smart Stack | ライブアクティビティ / スマートスタック | Apple Japan |
| Dynamic Island / StandBy | Dynamic Island / スタンバイ | Apple Japan |
| iCloud sync | iCloud同期, iCloudで同期 | catalogs |
| VO2 max / Cardio Fitness | 最大酸素摂取量（VO2 max） / 心肺機能レベル | Apple Japan |
| widget / Shortcuts / Wallet | ウィジェット / ショートカット / ウォレット | Apple Japan |
| tracking / no tracking | トラッキング / トラッキングなし; iOS button 「アプリにトラッキングしないように要求」 | support.apple.com/ja-jp/102420 |
| Data Not Collected / App Privacy | データの収集なし / アプリのプライバシー | Japanese App Store |
| clipboard / paste | クリップボード / ペースト (コピー&ペースト, コピペ in keywords and light prose) | Apple Japan, keywords |
| shift / roster / night shift / nap | シフト / シフト表 / 夜勤 / 仮眠 | AfterShift |
| bill (AllPaid) | 支払い in prose; the app's own label is 「請求」. 請求書 alone reads as a business invoice: never as the lead word | AllPaid catalog, keywords |
| split the bill / settle up | 割り勘 / 精算 | RightSplit, keywords |
| vaccination record / pet record book | ワクチン接種記録 / ペット手帳 | Pawza, keywords |
| workout / set / rep / rest | ワークアウト (筋トレ in titles and prose) / セット / 回 (レップ only as GymLogger X's label) / 休憩 | GymLogger X, LiftLog, keywords |
| blunder / mistake / review (chess) | 大悪手 / ミス / 棋譜レビュー; Shogiful 大悪手 / 悪手 / 検討; Xiangqiful 大悪手 / 悪手 / 解析 | app catalogs |
| xiangqi | 中国将棋（シャンチー） at first mention, then シャンチー; 「シャンチー」 alone is mostly the Marvel film in search | keywords, Xiangqiful |
| chess puzzle / tsume | チェス問題 / 詰将棋 | keywords, Shogiful |
| Civil War / Union / Confederacy | 南北戦争 / 北軍 / 南軍 | Sabres & Rails |
| countdown / days left | カウントダウン / あと何日 | Soon., keywords |
| to-do | タスク, やること, ToDoリスト | Taskful Day, keywords |
| logic puzzle | 論理パズル, パズルゲーム. ロジックパズル in Japan is mostly nonograms: only in keywords | keywords |
| Journal (section) | ブログ; URLs stay `/ja/journal/` (ジャーナル is Apple's app) | as for es-mx and pt-br |
| Comparisons / Alternatives | 比較 / 代わりになるアプリ | this sheet |
| transparency report | 透明性レポート (also the nav label) | this sheet |
| about page (nav) | 開発者について | strings review |
| privacy-first | プライバシー重視 | strings review |
| developer tools | 開発ツール | strings review |
| free with paid options | 基本無料 (sticky bar), 無料・Pro (stamps) | strings review |
| rating N out of 5 | 5点満点中N点 | strings review |
| stamp sheet (design metaphor) | 切手シート, 「シート2025-{year}・フィンランドで発行」; first-day postmark 「初日印」 | Japanese stamp-collecting terms |
| developer | 開発者; 個人開発 for the one-person studio | keywords |

## Keyword research

Raw suggestions and the reasoning per page: `_i18n/ja-keywords.md`. This table is final. Strength is a judgment from suggestion depth,
intent fit and App Store hints: there are no search volumes. Japanese queries are typed with spaces; pages write them as natural
compounds (「筋トレ記録アプリ」 for `筋トレ 記録 アプリ`), and `seo.keywords` keep the typed form.

| Page | Primary query | Secondary queries | Strength |
|---|---|---|---|
| Home (/ja/) | `広告なし アプリ` | `mac アプリ おすすめ`, `apple watch アプリ おすすめ` | weak (tails are games and YouTube) |
| Apps hub (/ja/apps/) | `iphone 便利アプリ` | `iphone アプリ おすすめ`, `ipad アプリ おすすめ` | medium |
| About | `個人開発 アプリ` | `個人開発者` | weak (brand page) |
| Support hub | `サブスク 解約 iphone` | `app store 返金`, `iphone サブスク 確認`, `apple.com/bill とは` | strong |
| Transparency | `アプリ トラッキング` | `アプリ トラッキング 許可`, `アプリ 安全性 確認`, `sdk とは` | strong |
| AfterShift | `シフト勤務 アプリ` | `夜勤明け 睡眠`, `看護師 シフト アプリ`, `睡眠負債` | medium (`シフト管理 アプリ` is staff scheduling and part-time pay: avoid) |
| AllPaid | `支払い管理 アプリ` | `サブスク管理 アプリ`, `固定費 管理 アプリ`, `支払い リマインダー` | strong |
| AppMeta | `app store connect mac` | `app store connect api`, `aso ツール` | medium |
| AppMeta Pulse | `app store connect iphone` | `アプリ 売上 確認`, `mrr とは` | weak |
| Chessful | `チェス アプリ` | `チェス 練習`, `チェス 解析`, `チェス 初心者`, `チェス 問題` | strong |
| Clippet | `クリップボード 履歴 iphone` | `クリップボード アプリ`, `クリップボード 履歴 mac`, `コピペ アプリ` | strong |
| Does It Fit? | `家具 サイズ アプリ` | `メジャー アプリ`, `寸法 測る アプリ`, `iphone 計測アプリ` | medium |
| EarnLock | `スマホ依存 アプリ` (write スマホ依存対策; no medical claim) | `アプリ制限 アプリ`, `アプリ ロック iphone`, `インスタ 制限 アプリ` | strong |
| GymLogger X | `apple watch 筋トレ` | `筋トレ 記録 apple watch`, `トレーニング 記録 アプリ` | medium |
| LiftLog | `筋トレ 記録 アプリ` | `筋トレ アプリ 買い切り`, `筋トレ ノート`, `ジム 記録 アプリ` | strong |
| MediaKit | `動画 圧縮 iphone` | `動画 圧縮 mac`, `heic jpg 変換`, `pdf 結合 mac`, `動画 変換 アプリ` (MediaKit writes no MP3) | strong |
| Millrace (never the number title) | `パズルゲーム 広告なし` | `パズルゲーム オフライン`, `論理パズル アプリ` | strong |
| Mockly | `モックアップ iphone` | `モックアップ 作成`, `app store スクリーンショット 作成`, `app store スクリーンショット サイズ` | medium |
| Observa | `apple watch 心拍変動` | `睡眠スコア`, `睡眠 アプリ apple watch`, `hrv アプリ` (`自律神経 アプリ`: keyword only, no medical claim) | strong |
| OneHander | `動画 ブラウザ` (tails want downloads: never promise them) | `iphone 片手操作`, `iphone ブラウザ おすすめ` | weak |
| Pawza | `ペット 手帳 アプリ` | `ペット 健康管理 アプリ`, `犬 ワクチン スケジュール`, `犬 健康管理 アプリ` | strong |
| RightSplit | `割り勘 アプリ` | `割り勘 レシート`, `割り勘 計算` | strong |
| Sabres & Rails | `南北戦争 ゲーム` | `戦略ゲーム アプリ`, `ターン制 ストラテジー` | weak |
| Shogiful | `将棋 棋譜解析` | `将棋 解析`, `将棋 アプリ`, `詰将棋 アプリ`, `将棋 初心者 アプリ` | strong |
| Soon. | `カウントダウン アプリ` | `カウントダウン ウィジェット`, `あと何日 アプリ`, `記念日 アプリ` | strong |
| Tare | `天秤 パズル` | `脳トレ アプリ`, `頭の体操 アプリ`, `論理パズル アプリ` | medium |
| Taskful Day | `タスク管理 アプリ` | `todoリスト アプリ`, `mac タスク管理`, `一日の予定 アプリ` | strong |
| WanderWiki | `ウィキペディア ランダム` | `雑学 アプリ`, `wikipedia アプリ` | medium |
| Whileback | `家事 管理 アプリ` | `家事 記録 アプリ`, `最後にやった日 アプリ`, `前回いつ` (App Store hints only) | medium |
| Xiangqiful | `中国将棋` | `シャンチー ルール`, `シャンチー アプリ`, `中国将棋 ルール` | medium |
| Goful (unreleased, unlisted) | `囲碁 アプリ` | `囲碁 初心者 アプリ`, `詰碁 アプリ`, `囲碁 ルール` | strong |

Search Console, country Japan (read 2026-12-24): lagerland.app had 0 clicks and 33 impressions (29.10 to 21.12), the old github.io property 51
clicks and 3.25k impressions (14.4 to 21.12, 231 queries, most clicks hidden by Google). Nearly all of it is English: wikiwand,
shogi pieces, habitnow, fastlane frameit. The Japanese ones are about shogi (`詰将棋 アプリ`, `将棋アプリ 無料`, `将棋 アプリ おすすめ`,
`将棋ウォーズ無料`), so Shogiful is the page with a head start. Nothing changes a Tier 1 primary.

## Tier 2 keywords (2026-12-24)

Research, store data and raw suggestions: `~/Downloads/githubcode/ja-tier2-research-2026-12-24.md`. Briefs: `_i18n/ja-tier2-brief.md`, `_i18n/ja-tier2-review-brief.md`.

| Page | Primary query | Notes |
|---|---|---|
| guides/best-shogi-apps-iphone | `将棋 アプリ おすすめ` | no kanji-barrier angle; 将皇 and みんなの詰将棋 added |
| guides/best-chess-apps-iphone | `チェス アプリ おすすめ` | みんなのチェス added |
| guides/best-logic-puzzle-games-iphone | `論理パズル アプリ おすすめ` | |
| guides/workout-app-without-subscription | `筋トレ 記録 アプリ おすすめ` | 筋トレMEMO and ジムワーク added |
| guides/bill-tracker-without-bank-connection | `家計簿 アプリ 連携なし` | compares AllPaid with マネーフォワード ME, Moneytree and Zaim: Rocket Money, Monarch and Copilot aren't sold in Japan. AllPaid is not a 家計簿アプリ and the page says so |
| guides/best-xiangqi-apps-iphone | `シャンチー アプリ おすすめ` | 天天象棋 isn't sold in Japan |
| guides/iphone-screen-time-limits (local-only) | `スクリーンタイム 制限` | |
| guides/shift-calendar-apps (local-only) | `シフト カレンダー アプリ` | 三交代, 4勤2休; not for making staff rosters (シフト作成) |
| guides/iphone-countdown-widget (local-only) | `あと何日 ウィジェット` | |
| guides/one-time-purchase-iphone-apps (local-only) | `買い切り アプリ おすすめ` | apps other than games |
| guides/bill-splitting-apps (local-only) | `割り勘 アプリ おすすめ` | |
| for/shift-workers | `夜勤 過ごし方` | no labour-law or pay-law statements |
| for/apple-health-power-users | `apple watch 健康管理 アプリ` | |
| for/calm-productivity | `仕事効率化 アプリ` | our apps only: no おすすめ |
| for/offline-games | `オフライン ゲーム iphone` | |
| for/indie-ios-developers | `個人開発 ツール` | |

Competitor prices on guides: typed as in the Japanese store (`¥1,000`), read 2026-12-24; a period only where the purchase row names it. Ratings: 「5点満点中4.6（54,212件）」.
Section names: ガイド (/ja/guides/), 対象別 (/ja/for/; the footer link says こんな人に). Our apps on guides: 「当スタジオの…」.

## Tier 3 keywords (2026-12-24)

Research and Japanese store data: `~/Downloads/githubcode/ja-tier3-research-2026-12-24.md`. Briefs: `_i18n/ja-tier3-brief.md`, `-review-brief.md`. Comparisons own the queries with another app's name;
app pages and guides keep theirs. `*` = Japan-only page. Method: the English pages' text was extracted to string files, writers and reviewers edited only the strings, and a script built the
pages (`~/Downloads/githubcode/tools-translation/ja/tier3/`).

| Page | App | Primary query | Secondary queries |
|---|---|---|---|
| alternatives/shogi-wars | Shogiful | `将棋ウォーズ 代わり` | `将棋ウォーズ 料金`, `将棋ウォーズ 無料 回数`, `将棋ウォーズ 棋譜 解析 無料` |
| alternatives/piyoshogi | Shogiful | `ぴよ将棋 強さ` | `ぴよ将棋 料金`, `ぴよ将棋 評判`, `ぴよ将棋 解析 使い方` |
| alternatives/shogi-quest | Shogiful | `将棋クエスト 無料` | `将棋クエスト 料金`, `将棋クエスト 評判`, `将棋クエストは無料ですか` |
| alternatives/81dojo | Shogiful | `81道場 使い方` | `81道場 料金`, `81道場 登録`, `81道場 アカウント作成` |
| alternatives/lishogi | Shogiful | `lishogi 解析` | `lishogi アプリ`, `lishogi app`, `lishogi 使い方` |
| alternatives/kanazawa-shogi | Shogiful | `金沢将棋 レベル300` | `金沢将棋 無料`, `金沢将棋レベル300 棋力`, `金沢将棋` |
| alternatives/shoko* | Shogiful | `将皇 強さ` | `将皇 強すぎ`, `将皇 無料`, `将皇 レベル` |
| alternatives/minna-no-tsumeshogi* | Shogiful | `みんなの詰将棋 アプリ` | `みんなの詰将棋 広告なし`, `みんなの詰将棋 無料`, `みんなの詰将棋` |
| alternatives/hyakutan-shogi* | Shogiful | `百鍛将棋 レベル` | `百鍛将棋 レベル4 勝てない`, `百鍛将棋 課金`, `百鍛将棋 解約` |
| alternatives/kento-shogi* | Shogiful | `kento 将棋 使い方` | `kento 将棋`, `kento 将棋 無料`, `kento 将棋ウォーズ` |
| alternatives/kifumi-ai* | Shogiful | `きふみai 料金` | `きふみai 使い方`, `きふみai 無料`, `きふみai 将棋ウォーズ` |
| alternatives/chess-com | Chessful | `chess.com 料金` | `chess.com 日本語`, `chess.com 解約`, `chess.com 課金` |
| alternatives/lichess | Chessful | `lichess 使い方` | `lichess 日本語`, `lichess 無料`, `lichess アプリ` |
| alternatives/chessable | Chessful | `chessable おすすめ` | `chessable`, `chessable pro`, `chessable app` |
| alternatives/duolingo-chess* | Chessful | `duolingo チェス 評判` | `duolingo チェス 無料`, `duolingo チェス レベル`, `duolingo チェス 対戦` |
| alternatives/minna-no-chess* | Chessful | `みんなのチェス レベル` | `みんなのチェス レーティング`, `みんなのチェス`, `みんなのチェス - 100段階のレベルでチェスが遊び放題` |
| alternatives/chinese-chess-best-xiangqi | Xiangqiful | `中国のチェス 象棋` | `中国のチェス`, `中国のチェス アプリ`, `中国のチェス オフライン` |
| alternatives/polytopia | Sabres & Rails | `polytopia 日本語化` | `polytopia 日本語`, `polytopia 無料`, `polytopia 課金` |
| alternatives/risk-global-domination | Sabres & Rails | `risk ゲームアプリ 日本語` | `risk game app free`, `risk game app download free`, `risk game free play` |
| alternatives/war-and-peace-civil-war | Sabres & Rails | `war and peace civil war` | `war and peace civil war game`, `war and peace civil war app`, `war and peace civil war review` |
| alternatives/civil-war-1863 | Sabres & Rails | `civil war 1863` | `civil war 1863 game`, `civil war 1863 battles`, `civil war 1863 map` |
| alternatives/age-of-history* | Sabres & Rails | `age of history 3 日本語` | `age of history 3 スマホ`, `age of history 3 初心者`, `age of history 2 3 違い` |
| alternatives/whoop | Observa | `whoop 料金` | `whoop apple watch 比較`, `whoop 日本語対応`, `whoop 日本語` |
| alternatives/oura | Observa | `オーラリング 代わり` | `オーラリング サブスク`, `オーラリング 料金`, `オーラリング アップルウォッチ 比較` |
| alternatives/bevel | Observa | `bevel アプリ 使い方` | `bevel アプリ`, `bevel アプリ 評判`, `bevel アプリ 日本 語` |
| alternatives/autosleep | Observa | `autosleep 使い方` | `autosleep ヘルスケア 比較`, `autosleep 買い切り`, `autosleep 純正 比較` |
| alternatives/welltory | Observa | `welltory 日本語` | `welltory`, `welltory cost`, `welltory free vs paid` |
| alternatives/athlytic | Observa | `athlytic 日本語` | `athlytic`, `athlytic アプリ`, `athlytic cost` |
| alternatives/stresswatch* | Observa | `stresswatch 使い方` | `stresswatch 無料`, `stresswatch 安全性`, `stresswatch レビュー` |
| alternatives/sleep-cycle* | Observa | `sleep cycle 無料 有料 違い` | `sleep cycle 料金`, `sleep cycle 解約方法`, `sleep cycle 無料` |
| alternatives/jukusui-alarm* | Observa | `熟睡アラーム 無料 有料 違い` | `熟睡アラーム 料金`, `熟睡アラーム 解約`, `熟睡アラーム プレミアム` |
| alternatives/sleep-meister* | Observa | `sleep meister 使い方` | `sleep meister 無料`, `sleep meister アラーム設定`, `sleep meister apple watch` |
| alternatives/stress-scan* | Observa | `ストレススキャン アプリ` | `ストレススキャン 無料`, `ストレススキャン 仕組み`, `ストレススキャン` |
| alternatives/otterlife* | Observa | `otterlife 使い方` | `otterlife 料金`, `otterlife 安全性`, `otterlife 評判` |
| alternatives/ringconn* | Observa | `ringconn 評判` | `ringconn 日本語`, `ringconn 安全性`, `ringconn 比較` |
| alternatives/rise-sleep-tracker | AfterShift | `rise 睡眠アプリ` | `rise 睡眠アプリ 料金`, `rise 夜勤`, `what is rise sleep app` |
| alternatives/supershift* | AfterShift | `supershift 使い方` | `supershift`, `supershift pro`, `supershift app` |
| alternatives/nasukare* | AfterShift | `ナスカレ 似たアプリ` | `ナスカレ 使い方`, `ナスカレ シフト共有`, `ナスカレ 無料` |
| alternatives/shift-work-calendar* | AfterShift | `シフト勤務カレンダー 使い方` | `シフト勤務カレンダー 無料`, `シフト勤務カレンダー 共有`, `シフト勤務カレンダー アプリ` |
| alternatives/shifter* | AfterShift | `シフター アプリ 使い方` | `シフター アプリ 無料`, `シフター アプリ 有料`, `シフター アプリ 引き継ぎ` |
| alternatives/hevy | LiftLog | `hevy アプリ 使い方` | `hevy 使い方`, `hevy アプリ`, `hevy pro` |
| alternatives/strong-workout-app | GymLogger X | `strong 筋トレ アプリ` | `strong 筋トレ`, `strong 筋トレアプリ`, `strong アプリ 料金` |
| alternatives/fitbod | GymLogger X | `fitbod 使い方` | `fitbod 日本語`, `fitbod 無料`, `fitbod アプリ` |
| alternatives/jefit | GymLogger X | `jefit 日本語` | `jefit`, `jefit app`, `jefit exercise database` |
| alternatives/stronglifts-5x5 | GymLogger X | `stronglifts 5x5` | `筋トレ 5×5`, `stronglifts 5x5 app`, `stronglifts 5x5 app free` |
| alternatives/kintore-memo* | LiftLog | `筋トレmemo 買い切り` | `筋トレmemo 買い切り 値段`, `筋トレmemo 料金`, `筋トレmemo 有料 違い` |
| alternatives/burnfit* | LiftLog | `バーンフィット 料金` | `バーンフィット 無料`, `バーンフィット 解約`, `バーンフィット 有料` |
| alternatives/gymwork* | GymLogger X | `gymwork 料金` | `gymwork アプリ 料金`, `gymwork 無料`, `gymwork pro` |
| alternatives/nike-training-club* | LiftLog | `nike training club 使い方` | `nike training club とは`, `nike training club 料金`, `nike training club 無料` |
| alternatives/forest | EarnLock | `forest アプリ 使い方` | `forest アプリ`, `forest アプリ 料金`, `forest アプリ 課金` |
| alternatives/one-sec | EarnLock | `one sec 使い方` | `one sec 似たアプリ`, `one sec 料金`, `one sec 買い切り` |
| alternatives/opal | EarnLock | `opal アプリ 料金` | `opal アプリ 無料`, `opal アプリ 解約`, `opal アプリ 使い方` |
| alternatives/screenzen | EarnLock | `screenzen 日本語` | `screenzen 無料`, `screenzen 安全性`, `screenzen` |
| alternatives/steppin | EarnLock | `steppin 類似 アプリ` | `steppin アプリ 使い方`, `steppin アプリ 無料`, `steppin アプリ` |
| alternatives/jomo | EarnLock | `jomo アプリ 使い方` | `jomo アプリ`, `jomo 料金`, `jomo 代わり` |
| alternatives/brick | EarnLock | `brick スマホ依存` | `brick スマホ 日本`, `brick スマホブロック`, `brick スマホ` |
| alternatives/smayame* | EarnLock | `スマホをやめれば魚が育つ 似たアプリ` | `スマホをやめれば魚が育つ 使い方`, `スマホをやめれば魚が育つ 口コミ`, `スマホをやめれば魚が育つ 無料` |
| alternatives/blockin* | EarnLock | `blockin 無料 有料 違い` | `blockin 料金`, `blockin 解約`, `blockin 評判` |
| alternatives/sutarokku* | EarnLock | `スタロック 解除方法` | `スタロック 緊急解除`, `スタロック 料金`, `スタロック 買い切り` |
| alternatives/shuchu* | EarnLock | `集中 アプリ 使い方` | `集中 アプリ 課金`, `集中 アプリ 安全性`, `集中 アプリ 無料` |
| alternatives/appblock* | EarnLock | `appblock 厳格モード` | `appblock 料金`, `appblock 評判`, `appblock 安全性` |
| alternatives/oazuke* | EarnLock | `おあずけ アプリ 使い方` | `おあずけ アプリ 無料`, `おあずけ アプリ 安全性`, `おあずけ アプリ` |
| alternatives/habitica | Taskful Day | `habitica 似たアプリ` | `habitica 類似`, `habitica 日本語`, `habitica 使い方` |
| alternatives/streaks-app | Taskful Day | `streaks アプリ 使い方` | `streaks アプリ`, `streaks アプリ 無料`, `streaks アプリ レビュー` |
| alternatives/productive | Taskful Day | `productive アプリ 使い方` | `productive アプリ`, `productive アプリ 無料`, `productive アプリ 料金` |
| alternatives/habitnow | Taskful Day | `habitnow アプリ` | `habitnow iphone`, `habitnow ios`, `habitnow 無料` |
| alternatives/way-of-life | Taskful Day | `way of life アプリ 使い方` | `way of life アプリ`, `way of life app`, `way of life アプリ 料金` |
| alternatives/todoist* | Taskful Day | `todoist 代わり` | `todoist 買い切り`, `todoist 解約`, `todoist サブスク 解約` |
| alternatives/ticktick* | Taskful Day | `ticktick 代わり` | `ticktick 似たアプリ`, `ticktick 買い切り`, `ticktick 無料 有料 違い` |
| alternatives/structured* | Taskful Day | `structured アプリ 買い切り` | `structured アプリ 料金`, `structured アプリ 評判`, `structured アプリ 使い方` |
| alternatives/microsoft-to-do* | Taskful Day | `microsoft to do 代わり` | `microsoft to do 代替`, `microsoft to do 使い方`, `microsoft to do 無料` |
| alternatives/google-tasks* | Taskful Day | `google todoリスト 使い方` | `google todoリスト アプリ`, `google todoリスト 通知`, `google todoリスト 共有` |
| alternatives/tiimo* | Taskful Day | `tiimo 有料 無料 違い` | `tiimo 料金`, `tiimo 評判`, `tiimo 日本語` |
| alternatives/lifebear* | Taskful Day | `ライフベア 代わり` | `ライフベア 似たアプリ`, `ライフベア 料金`, `ライフベア 無料プラン` |
| alternatives/jorte* | Taskful Day | `ジョルテ の 代わり` | `ジョルテ 料金`, `ジョルテ 解約`, `ジョルテ 有料 無料 違い` |
| alternatives/keizoku-suru-gijutsu* | Taskful Day | `継続する技術 アプリ 使い方` | `継続する技術 アプリ 複数`, `継続する技術 アプリ`, `継続する技術 アプリ 無料` |
| alternatives/minchalle* | Taskful Day | `みんチャレ 代わり` | `みんチャレ 似たアプリ`, `みんチャレ 料金`, `みんチャレ 解約` |
| alternatives/my-routine* | Taskful Day | `マイルーティン アプリ 料金` | `マイルーティン アプリ 買い切り`, `マイルーティン アプリ 解約`, `マイルーティン アプリ 有料` |
| alternatives/countdown-star | Soon. | `カウントダウンスター 使い方` | `カウントダウンスター ウィジェット`, `カウントダウンスター 無料`, `カウントダウンスター ロック画面` |
| alternatives/days-matter | Soon. | `days matter` | `days matter ios`, `days matter pro`, `days matter app features` |
| alternatives/thedaybefore* | Soon. | `thedaybefore 使い方` | `thedaybefore ウィジェット`, `thedaybefore ロック画面`, `thedaybefore アプリ` |
| alternatives/ato-nannichi* | Soon. | `あと何日 アプリ 使い方` | `あと何日 アプリ 無料`, `あと何日 アプリ ウィジェット`, `あと何日 アプリ iphone` |
| alternatives/koishite* | Soon. | `恋して アプリ 使い方` | `恋して アプリ 無料`, `恋して アプリ 危険性`, `恋して アプリ` |
| alternatives/last-time-tracker | Whileback | `最後はいつ アプリ 使い方` | `最後はいつ アプリ 無料`, `最後はいつ アプリ`, `最後はいつ 代わり` |
| alternatives/tody | Whileback | `tody アプリ 使い方` | `tody アプリ 料金`, `tody アプリ`, `tody 代わり` |
| alternatives/sweepy | Whileback | `sweepy アプリ` | `sweepy`, `sweepy app`, `sweepy cleaning app` |
| alternatives/cajico* | Whileback | `cajico アプリ` | `カジコ アプリ 無料`, `cajico`, `cajico カジコ` |
| alternatives/petnote-plus* | Pawza | `ペットノート プラス 使い方` | `ペットノート プラス 有料`, `ペットノートプラス 無料`, `ペットノートプラス 共有` |
| alternatives/pet-techo* | Pawza | `ペット手帳 使い方` | `ペット手帳 オンライン受付 やり方`, `ペット手帳 オンライン受付 できない`, `ペット手帳 オンライン受付` |
| alternatives/dokonoko* | Pawza | `ドコノコ 使い方` | `ドコノコ 評判`, `ドコノコ 無料`, `ドコノコ アプリ` |
| alternatives/handbrake | MediaKit | `handbrake 代わり` | `handbrake 使い方`, `handbrake mac`, `handbrake 安全性` |
| alternatives/pdf-expert | MediaKit | `pdf expert 買い切り` | `pdf expert 料金`, `pdf expert 無料 有料 違い`, `pdf expert 解約` |
| alternatives/documents-by-readdle | MediaKit | `documents by readdle 使い方` | `documents by readdle`, `documents by readdleとは`, `documents by readdle 料金` |
| alternatives/cloudconvert | MediaKit | `cloudconvert 安全性` | `cloudconvert 無料 制限`, `cloudconvert 料金`, `cloudconvert 使い方` |
| alternatives/convertio | MediaKit | `convertio 安全性` | `convertio 安全ですか`, `convertio 無料 制限`, `convertio 料金` |
| alternatives/xnconvert | MediaKit | `xnconvert 使い方` | `xnconvert 日本語`, `xnconvert 安全性`, `xnconvert mac` |
| alternatives/wondershare-uniconverter | MediaKit | `uniconverter 無料 有料 違い` | `uniconverter 無料版 有料版 違い`, `uniconverter 買い切り`, `uniconverter 料金` |
| alternatives/hitpaw-video-converter | MediaKit | `hitpaw video converter 評判` | `hitpaw video converter 料金`, `hitpaw video converter 解約方法`, `hitpaw video converter 無料版 制限` |
| alternatives/imazing-heic-converter | MediaKit | `imazing heic converter 使い方` | `imazing heic converter 安全性`, `imazing heic converter 無料`, `imazing heic converter windows` |
| alternatives/izip | MediaKit | `izip 使い方` | `izip 使い方 iphone`, `izip 使い方 パスワード`, `izip pro 違い` |
| alternatives/image-size | MediaKit | `画像サイズ アプリ 使い方` | `画像サイズ アプリ iphone`, `画像サイズ アプリ`, `画像サイズ アプリ 無料` |
| alternatives/compress-videos-resize-video | MediaKit | `動画圧縮 アプリ 無料 安全` | `動画圧縮アプリ 無料 安全`, `動画圧縮 アプリ 無料`, `動画圧縮 アプリ` |
| alternatives/ilovepdf* | MediaKit | `ilovepdf 安全性` | `ilovepdf 無料 制限`, `ilovepdf 料金`, `ilovepdf 比較` |
| alternatives/smallpdf* | MediaKit | `smallpdf 無料 制限` | `smallpdf 安全性`, `smallpdf 解約`, `smallpdf 料金` |
| alternatives/kantan-douga-asshuku* | MediaKit | `かんたん動画圧縮 使い方` | `かんたん動画圧縮 アプリ 使い方`, `かんたん動画圧縮 無料`, `かんたん動画圧縮 安全性` |
| alternatives/the-unarchiver* | MediaKit | `the unarchiver 使い方` | `the unarchiver 安全性`, `the unarchiver 展開 できない`, `the unarchiver mac` |
| alternatives/paste-app | Clippet | `paste mac アプリ` | `paste app for mac`, `paste 料金`, `paste 代わり` |
| alternatives/pastebot | Clippet | `pastebot` | `pastebot mac`, `pastebot 3`, `pastebot alternative` |
| alternatives/maccy | Clippet | `maccy 使い方` | `maccy 無料`, `maccy 安全性`, `maccy mac 無料` |
| alternatives/raycast | Clippet | `raycast 使い方` | `raycast 料金`, `raycast 安全性`, `raycast とは` |
| alternatives/clipy* | Clippet | `clipy 代わり` | `clipy 使い方`, `clipy 安全性`, `clipy paste 比較` |
| alternatives/copipe-cho* | Clippet | `コピペ帳 使い方` | `iphone コピペ帳 使い方`, `コピペ帳 アプリ`, `コピペ帳` |
| alternatives/clibor* | Clippet | `clibor mac` | `clibor mac 使い方`, `clibor mac ダウンロード`, `clibor mac インストール` |
| alternatives/brave-browser | OneHander | `brave ブラウザ 代わり` | `brave ブラウザ`, `brave ブラウザ 比較`, `brave ブラウザ 無料` |
| alternatives/video-lite | OneHander | `video lite 使い方` | `video lite アプリ`, `video lite`, `video lite app` |
| alternatives/yubepip | OneHander | `yubepip アプリ` | `yubepip iphone`, `yubepip`, `yubepip app` |
| alternatives/safari-video | OneHander | `safari 動画` | `safari 動画 全画面`, `safari 動画 片手`, `iphone safari 動画` |
| alternatives/aloha-browser* | OneHander | `aloha browser 代わり` | `aloha browser 使い方`, `aloha browser 安全性`, `aloha browser 無料` |
| alternatives/sleipnir* | OneHander | `sleipnir mobile 代わり` | `sleipnir 代わり`, `sleipnir mobile 使い方`, `sleipnir サービス終了` |
| alternatives/firefox-focus* | OneHander | `firefox focus 使い方` | `firefox focus とは`, `firefox focus 安全性`, `firefox focus 広告ブロック` |
| alternatives/duckduckgo* | OneHander | `duckduckgo ブラウザ 安全性` | `duckduckgo 安全性`, `duckduckgo とは`, `duckduckgo 無料` |
| alternatives/bobby | AllPaid | `bobby アプリ` | `bobby サブスク`, `bobby サブスク管理 アプリ`, `bobby アプリ 代わり` |
| alternatives/moneyforward-me* | AllPaid | `マネーフォワード me 無料 有料 違い` | `マネーフォワード me 料金`, `マネーフォワード me 無料で できること`, `マネーフォワード me 解約` |
| alternatives/zaim* | AllPaid | `zaim 代わり` | `zaim 無料 有料 違い`, `zaim プレミアム 料金`, `zaim 解約` |
| alternatives/moneytree* | AllPaid | `マネーツリー アプリ 安全性` | `マネーツリー アプリ 使い方`, `マネーツリー 無料 有料 違い`, `マネーツリー アプリ 無料` |
| alternatives/splitwise | RightSplit | `splitwise 使い方` | `splitwise 日本語`, `splitwise 無料`, `splitwise` |
| alternatives/tricount | RightSplit | `tricount 日本語` | `tricount 使い方 日本語`, `tricount アプリ`, `tricount` |
| alternatives/walica* | RightSplit | `walica 使い方` | `walica 外貨`, `walica`, `walica とは` |
| alternatives/paypay-warikan* | RightSplit | `paypay 割り勘 やり方` | `paypay 割り勘 使い方`, `paypay 割り勘機能`, `paypay 割り勘` |
| alternatives/recopay* | RightSplit | `レコペイ 使い方` | `レコペイ 割り勘`, `レコペイとは`, `レコペイ` |
| alternatives/iphone-measure-app* | Does It Fit? | `iphone 計測 アプリ 精度` | `iphone 計測アプリ 使い方 長さ`, `iphone 計測 アプリ 使い方`, `iphone 計測 アプリ 無料` |
| alternatives/madori-touch* | Does It Fit? | `間取りtouch+ 使い方` | `間取りtouch+ 無料`, `間取りtouch+ パソコン`, `間取りtouch+ アプリ` |
| alternatives/magicplan* | Does It Fit? | `magicplan 使い方` | `magicplan 日本語`, `magicplan 料金`, `magicplan 無料` |
| alternatives/wikipedia-app | WanderWiki | `ウィキペディア アプリ 使い方` | `ウィキペディア アプリ 評判`, `ウィキペディア アプリ 無料`, `ウィキペディア アプリ と は` |
| alternatives/wikiwand | WanderWiki | `wikiwand wikipedia 違い` | `wikiwand とは`, `wikiwand 日本語`, `wikiwand` |
| alternatives/kiwix | WanderWiki | `kiwix 日本語` | `kiwix とは`, `kiwix 容量`, `kiwix` |
| alternatives/two-dots | Millrace | `two dots 攻略` | `two dots 無料`, `two dots`, `two dots game` |
| alternatives/flow-free | Millrace | `flow free 無料` | `flow free`, `flow free 攻略`, `flow freeゲーム` |
| alternatives/suika-game | Millrace | `スイカゲーム 似たアプリ` | `スイカゲーム 買い切り`, `スイカゲーム 安全性`, `スイカゲーム 料金` |
| alternatives/kami-2 | Millrace | `kami 2 パズル` | `kami 2`, `kami 2 代わり`, `kami 2 ヒント` |
| alternatives/block-blast* | Millrace | `ブロックブラスト 似たアプリ` | `ブロックブラスト 買い切り`, `ブロックブラスト 安全性`, `ブロックブラスト 料金` |
| alternatives/nonograms-katana | Tare | `ノノグラム カタナ 無料` | `ノノグラム カタナ`, `ノノグラムカタナ ダンジョン`, `ノノグラム カタナ ダンジョン` |
| alternatives/baba-is-you | Tare | `baba is you スマホ 違い` | `baba is you 日本語`, `baba is you`, `baba is you 無料` |
| alternatives/mainichi-noutore* | Tare | `毎日脳トレ 無料` | `毎日脳トレ 評判`, `毎日脳トレ`, `毎日脳トレアプリ 無料` |
| alternatives/peak* | Tare | `peak 脳トレ 課金` | `peak 脳トレ 無料`, `peak 脳トレ 効果`, `peak 脳トレ` |
| alternatives/lumosity* | Tare | `lumosity 料金` | `lumosity 日本語`, `lumosity 評判`, `lumosity 無料` |
| alternatives/picsew | Mockly | `picsew 使い方` | `picsew 日本語`, `picsew`, `picsewアプリ` |
| alternatives/fastlane-frameit | Mockly | `fastlane frameit` | `fastlane frameit frames`, `fastlane snapshot frameit`, `fastlane frameit 代わり` |
| alternatives/app-store-connect-web | AppMeta | `app store connect 使い方` | `app store connect とは`, `app store connect 無料`, `app store connect 料金` |
| alternatives/app-store-connect-app | AppMeta Pulse | `app store connect ダウンロード数 確認` | `app store connect ダウンロード数`, `app store connect レビュー 通知`, `app store connect 売上` |
| alternatives/revenuecat | AppMeta Pulse | `revenuecat 使い方` | `revenuecat 料金`, `revenuecat とは`, `revenuecat 日本語` |

## Tier 4 keywords (2026-12-24)

Research: `~/Downloads/githubcode/ja-tier4-research-2026-12-24.md` (Google and Bing Japan, 1,300 queries). Briefs: `_i18n/ja-tier4-brief.md`, `-review-brief.md`, `-notes.md`. `*` = Japan-only post. Tools: `~/Downloads/githubcode/tools-translation/ja/tier4/`.
Queries that moved to a post: `夜勤明け 過ごし方` (from for/shift-workers), `シャンチー ルール` (Xiangqiful page), `app store スクリーンショット サイズ` (Mockly page).

| Post | App | Primary query | Secondary queries |
|---|---|---|---|
| journal/how-long-to-rest-between-sets | LiftLog | `筋トレ インターバル` | `筋トレ インターバル 何分`, `筋トレ インターバル 時間`, `筋トレ インターバル 長すぎ` |
| journal/choosing-a-strength-program-you-will-finish | LiftLog | `筋トレ 分割法` | `筋トレ 分割法 週3`, `筋トレ 分割法 週4`, `筋トレ 分割法 週5` |
| journal/when-to-deload | GymLogger X | `ディロード` | `ディロード 頻度`, `ディロード 期間`, `ディロード 重量` |
| journal/rpe-and-rir-explained | GymLogger X | `rpe 筋トレ` | `rpe 筋トレ とは`, `rpe 筋トレ 表`, `rpe 筋トレ 読み方` |
| journal/how-to-estimate-your-one-rep-max | GymLogger X | `1rm 計算` | `1rm 計算式`, `1rm 計算方法`, `1rm 計算 スクワット` |
| journal/how-many-steps-a-day-to-aim-for | EarnLock | `1日 何歩` | `1日 何歩 健康`, `1日 何歩 痩せる`, `1日 何歩 歩きすぎ` |
| journal/progressive-overload* | LiftLog | `漸進性過負荷` | `漸進性過負荷の原則`, `漸進性過負荷とは`, `漸進性過負荷の法則` |
| journal/how-often-to-work-out* | LiftLog | `筋トレ 頻度` | `筋トレ 週何回`, `筋トレ 頻度 初心者`, `筋トレ 頻度 筋肥大` |
| journal/full-body-workout-routine* | LiftLog | `全身法 メニュー` | `全身法 メニュー 週3`, `全身法 メニュー 週2`, `全身法 メニュー ダンベル` |
| journal/reps-for-muscle-growth* | GymLogger X | `筋肥大 回数` | `筋肥大 回数 重量`, `筋肥大 回数 関係ない`, `筋肥大 回数 5回` |
| journal/sets-per-muscle-per-week* | GymLogger X | `筋トレ セット数` | `筋肥大 セット数`, `筋肥大 セット数 週`, `筋トレ セット数 一日` |
| journal/training-with-sore-muscles* | LiftLog | `筋肉痛 筋トレ` | `筋肉痛 筋トレしていい`, `筋肉痛 筋トレ 休む`, `筋肉痛 筋トレ 効いてる` |
| journal/supercompensation-time* | GymLogger X | `超回復 時間` | `超回復 時間 部位`, `超回復 時間 年齢`, `筋トレ 超回復 時間` |
| journal/cardio-before-or-after-weights* | GymLogger X | `筋トレ 有酸素 順番` | `筋トレ 有酸素 順番 ダイエット`, `筋トレ 有酸素 順番 筋肥大`, `筋トレ 有酸素 順番 時間` |
| journal/10000-steps-distance-and-time* | EarnLock | `1万歩 何キロ` | `1万歩 時間`, `1万歩 カロリー`, `8000歩 何キロ` |
| journal/apple-watch-hrv-without-a-baseline | Observa | `心拍変動 平均` | `心拍変動 平均 50代`, `心拍変動 平均 30代`, `心拍変動 正常値` |
| journal/how-to-sleep-after-a-night-shift | AfterShift | `夜勤明け 過ごし方` | `夜勤明け 寝れない`, `夜勤明け 睡眠時間`, `夜勤明け 過ごし方 看護師` |
| journal/how-to-sleep-on-call | AfterShift | `当直明け` | `当直明け 過ごし方`, `当直 睡眠`, `オンコール 寝れない` |
| journal/resting-heart-rate-by-age* | Observa | `安静時心拍数 年齢` | `安静時心拍数 年齢別`, `安静時心拍数 平均 年齢別`, `安静時心拍数 正常値` |
| journal/heart-rate-while-sleeping* | Observa | `睡眠中 心拍数` | `睡眠中 心拍数 低い`, `睡眠中 心拍数 平均`, `睡眠中 心拍数 30台` |
| journal/blood-oxygen-normal-range* | Observa | `血中酸素濃度 正常値` | `血中酸素濃度 正常値 睡眠時`, `血中酸素濃度 正常値 高齢者`, `血中酸素 睡眠中` |
| journal/vo2-max-by-age* | Observa | `最大酸素摂取量 平均` | `最大酸素摂取量 年齢別`, `最大酸素摂取量 平均 40代`, `最大酸素摂取量 平均 50代` |
| journal/heart-rate-zones* | Observa | `心拍ゾーン` | `心拍ゾーン 計算`, `心拍ゾーン2`, `ゾーン2 心拍数` |
| journal/apple-watch-sleep-score-explained* | Observa | `apple watch 睡眠スコア` | `apple watch 睡眠スコア 見方`, `apple watch 睡眠スコア 仕組み`, `apple watch 睡眠スコア 精度` |
| journal/apple-watch-blood-pressure* | Observa | `apple watch 血圧` | `apple watch 血圧測定`, `apple watch 高血圧通知`, `apple watch 高血圧通知 対応機種` |
| journal/apple-watch-sleep-apnea* | Observa | `apple watch 無呼吸` | `apple watch 無呼吸症候群`, `apple watch 無呼吸症候群 設定`, `apple watch 無呼吸 精度` |
| journal/core-sleep* | Observa | `コア睡眠` | `コア睡眠とは`, `コア睡眠 多い`, `コア睡眠 理想` |
| journal/deep-sleep* | Observa | `深い睡眠 理想` | `深い睡眠 時間`, `深い睡眠 割合`, `深い睡眠 何分` |
| journal/rem-sleep* | Observa | `レム睡眠 時間` | `レム睡眠 時間 平均`, `レム睡眠 割合`, `レム睡眠 割合 理想` |
| journal/sleep-duration-by-age* | Observa | `睡眠時間 年齢別` | `睡眠時間 年齢別 平均`, `睡眠時間 理想`, `睡眠時間 平均` |
| journal/catching-up-on-sleep* | AfterShift | `睡眠負債 解消` | `睡眠負債 解消 何日`, `睡眠負債 解消できない`, `睡眠負債 解消方法` |
| journal/nap-on-a-night-shift* | AfterShift | `夜勤 仮眠 時間` | `夜勤 仮眠 時間 法律`, `夜勤 仮眠時間 労働基準法`, `夜勤 仮眠 時間 看護師` |
| journal/how-long-to-nap* | AfterShift | `昼寝 時間` | `昼寝 時間 ベスト`, `昼寝 時間 最適`, `仮眠 20分` |
| journal/how-long-caffeine-lasts* | AfterShift | `カフェイン 効果 時間` | `カフェイン 抜ける時間`, `カフェイン 抜ける時間 計算`, `カフェイン 何時間前まで` |
| journal/shift-patterns-and-days-off* | AfterShift | `4勤2休` | `4勤2休 年間休日`, `4勤2休 きつい`, `3勤3休` |
| journal/night-work-hours-and-pay* | AfterShift | `深夜手当 何時から` | `深夜手当 何時から 正社員`, `バイト 深夜手当 何時から何時まで`, `残業 深夜手当 何時から` |
| journal/is-night-work-bad-for-you* | AfterShift | `夜勤 体に悪い` | `夜勤 体に悪い 嘘`, `看護師 夜勤 体に悪い`, `夜勤 寿命` |
| journal/puppy-and-kitten-vaccination-schedule | Pawza | `子犬 ワクチン` | `子犬 ワクチン 何回`, `子犬 ワクチン スケジュール`, `子犬 ワクチン 2回目 散歩 いつから` |
| journal/pet-medical-records-what-to-keep | Pawza | `犬 健康手帳` | `ペット 健康手帳`, `犬 健康手帳 ダウンロード`, `犬 健康手帳 手作り` |
| journal/dog-combination-vaccine-types* | Pawza | `犬 混合ワクチン 種類` | `犬 混合ワクチン 何種`, `犬 混合ワクチン 種類と回数`, `犬 混合ワクチン 種類と副作用` |
| journal/how-often-cats-need-vaccines* | Pawza | `猫 ワクチン 頻度` | `猫 ワクチン 毎年必要か`, `室内 猫 ワクチン 頻度`, `猫 三種 混合 ワクチン 頻度` |
| journal/rabies-shots-for-dogs* | Pawza | `狂犬病 予防接種` | `狂犬病 予防接種 期間`, `狂犬病 予防接種 義務`, `狂犬病 予防接種証明書` |
| journal/dog-registration-and-microchip* | Pawza | `マイクロチップ 犬 登録` | `マイクロチップ 犬 登録変更`, `マイクロチップ 犬 登録料`, `犬 登録 市役所` |
| journal/heartworm-prevention* | Pawza | `犬 フィラリア` | `犬 フィラリア 薬 期間`, `犬 フィラリア予防`, `フィラリア 薬 いつからいつまで` |
| journal/ticks-and-fleas-on-dogs* | Pawza | `犬 マダニ` | `犬 マダニ 取り方`, `犬 マダニ 薬`, `犬 マダニに噛まれたら` |
| journal/dog-and-cat-health-checks* | Pawza | `犬 健康診断` | `犬 健康診断 頻度`, `犬 健康診断 何歳から`, `犬 健康診断 費用` |
| journal/dog-and-cat-age-chart* | Pawza | `犬 人間 年齢` | `犬 人間 年齢 換算`, `犬 人間 年齢 計算`, `犬 人間 年齢 小型 犬` |
| journal/dog-and-cat-breathing-rate* | Pawza | `犬 呼吸数` | `犬 呼吸数 正常値`, `犬 呼吸数 測り方`, `猫 呼吸数` |
| journal/pet-disaster-kit* | Pawza | `ペット 防災` | `ペット 防災 必要なもの`, `ペット 防災 リスト`, `ペット 防災 グッズ` |
| journal/how-often-to-change-sheets-and-air-filters | Whileback | `シーツ 洗濯 頻度` | `シーツ 洗う 頻度`, `シーツ 洗濯 頻度 平均`, `枕カバー 洗濯 頻度` |
| journal/how-often-to-wash-a-futon* | Whileback | `布団 洗う 頻度` | `布団 洗う 頻度 コインランドリー`, `布団 洗う 頻度 一人暮らし`, `布団 洗う 頻度 冬` |
| journal/air-conditioner-filter-cleaning* | Whileback | `エアコン フィルター 掃除 頻度` | `エアコン 掃除 頻度`, `エアコン フィルター 掃除 頻度 自動`, `エアコン フィルター 掃除 頻度 ダイキン` |
| journal/washing-machine-drum-cleaning* | Whileback | `洗濯槽 掃除 頻度` | `ドラム式 洗濯槽 掃除 頻度`, `洗濯槽 掃除 頻度 日立`, `洗濯機 カビ 掃除 頻度` |
| journal/kitchen-fan-cleaning* | Whileback | `換気扇 掃除 頻度` | `換気扇 掃除 頻度 キッチン`, `レンジフード 掃除 頻度`, `お 風呂 換気扇 掃除 頻度` |
| journal/humidifier-cleaning* | Whileback | `加湿器 掃除 頻度` | `加湿器 フィルター 掃除 頻度`, `加湿器 クエン酸 掃除 頻度`, `加湿器 スチーム式 掃除 頻度` |
| journal/bathroom-toilet-and-drain-cleaning* | Whileback | `風呂 掃除 頻度` | `風呂 掃除 頻度 一人暮らし`, `風呂 掃除 頻度 シャワー のみ`, `風呂 掃除 頻度 平均` |
| journal/sharing-housework* | Whileback | `家事 分担 表` | `家事 分担 表 テンプレート`, `家事 分担 リスト`, `家事 分担 共働き 割合` |
| journal/year-end-cleaning-checklist* | Whileback | `大掃除 リスト` | `大掃除 リスト 一覧`, `大掃除 順番`, `大掃除 いつから` |
| journal/appliance-lifespan* | Whileback | `家電 寿命` | `家電 寿命 一覧`, `エアコン 寿命`, `冷蔵庫 寿命` |
| journal/smoke-alarm-and-extinguisher-replacement* | Whileback | `火災報知器 交換` | `火災報知器 交換時期`, `火災報知器 交換 自分で`, `火災報知器 交換 しない と どうなる` |
| journal/engine-oil-change-interval* | Whileback | `オイル交換 時期` | `オイル交換 時期 目安`, `オイル交換 何キロ`, `オイル交換 頻度 軽自動車` |
| journal/public-holidays-2027* | Soon. | `祝日 2027` | `2027年 祝日一覧`, `2027年 連休`, `ゴールデンウィーク 2027` |
| journal/common-test-2027* | Soon. | `共通テスト 2027` | `共通テスト 2027 日程`, `共通テスト 2027 時間割`, `共通テスト あと何日` |
| journal/how-to-count-anniversaries* | Soon. | `記念日 数え方` | `付き合って100日`, `何日目 計算`, `記念日 数え方 1ヶ月` |
| journal/wedding-anniversary-names* | Soon. | `結婚記念日 一覧` | `結婚記念日 一覧表`, `結婚記念日 何婚式`, `結婚記念日 名前 一覧` |
| journal/baby-milestones-in-japan* | Soon. | `お宮参り いつ` | `お宮参り いつ 計算`, `お食い初め いつ`, `生後100日 計算` |
| journal/moving-checklist* | Soon. | `引っ越し やることリスト` | `引っ越し やることリスト 手続き`, `引っ越し やることリスト 一人暮らし`, `引っ越し やることリスト 役所` |
| journal/travel-packing-list* | Soon. | `旅行 持ち物リスト` | `国内旅行 持ち物`, `海外旅行 持ち物リスト`, `旅行 持ち物リスト 一泊二日` |
| journal/car-inspection-dates* | Soon. | `車検 いつから` | `車検 いつから受けられる`, `車検 いつからいつまで`, `車検 いつから受けられる 軽自動車` |
| journal/fridge-delivery-measurements* | Does It Fit? | `冷蔵庫 搬入` | `冷蔵庫 搬入経路`, `冷蔵庫 搬入幅 ギリギリ`, `冷蔵庫 搬入できない` |
| journal/washing-machine-size-and-pan* | Does It Fit? | `洗濯機 サイズ` | `洗濯機 サイズ 測り方`, `洗濯機 防水パン サイズ`, `ドラム式洗濯機 サイズ` |
| journal/sofa-delivery-measurements* | Does It Fit? | `ソファ 搬入` | `ソファ 搬入 75cm`, `ソファ 搬入経路`, `ソファ 搬入 計算` |
| journal/door-corridor-and-elevator-widths* | Does It Fit? | `室内ドア 幅` | `室内ドア 幅 規格`, `室内ドア 幅 最小`, `廊下 幅` |
| journal/bed-and-mattress-sizes* | Does It Fit? | `ベッド サイズ 一覧` | `マットレス サイズ`, `ベッド サイズ シングル`, `ベッド サイズ セミダブル` |
| journal/futon-and-duvet-cover-sizes* | Does It Fit? | `布団 サイズ` | `布団 サイズ 一覧`, `布団 サイズ 規格`, `布団 サイズ シングルロング` |
| journal/tv-sizes-and-viewing-distance* | Does It Fit? | `テレビ サイズ 一覧` | `テレビ サイズ インチ`, `テレビ サイズ表`, `テレビ サイズ 距離` |
| journal/tatami-sizes* | Does It Fit? | `畳 サイズ` | `1畳 サイズ`, `6畳 サイズ`, `畳 平米 換算` |
| journal/find-every-recurring-charge | AllPaid | `サブスク 確認方法` | `サブスク 確認方法 クレカ`, `サブスク 確認方法 iphone`, `サブスク 一覧 確認` |
| journal/how-to-organize-bills-each-month | AllPaid | `支払日 管理` | `支払日 管理 エクセル`, `支払い 一覧 表`, `支払い 管理 方法` |
| journal/apple-com-bill-charge* | AllPaid | `apple.com/bill` | `apple.com/bill 確認方法`, `apple.com/bill 請求`, `apple.com/bill からの請求` |
| journal/credit-card-closing-and-payment-dates* | AllPaid | `クレジットカード 締め日 支払日` | `クレジットカード 締め日 支払日 一覧`, `jcb クレジットカード 締め日 支払日`, `paypay クレジットカード 締め日 支払日` |
| journal/direct-debit-on-weekends* | AllPaid | `引き落とし 土日` | `引き落とし 土日 前倒し`, `引き落とし 時間`, `給料日 土日` |
| journal/missed-electricity-or-gas-bill* | AllPaid | `電気代 払い忘れ` | `電気代 払い忘れ いつ止まる`, `電気代 払い忘れ 復旧`, `ガス代 払い忘れ` |
| journal/fixed-costs-list-and-average* | AllPaid | `固定費 一覧` | `固定費 平均`, `一人暮らし 固定費`, `固定費 平均 4人家族` |
| journal/tax-payment-calendar-2027* | AllPaid | `税金 支払い 時期` | `税金 支払い 時期 一覧`, `住民税 いつ`, `自動車税 いつ` |
| journal/how-much-to-tip-in-the-us | RightSplit | `アメリカ チップ` | `アメリカ チップ 相場`, `アメリカ チップ 払わなかったら`, `アメリカ チップ 計算` |
| journal/tipping-in-hawaii* | RightSplit | `ハワイ チップ` | `ハワイ チップ 相場`, `ハワイ チップ 早見表`, `ハワイ チップ 払い方` |
| journal/rounding-a-split-bill* | RightSplit | `割り勘 端数` | `割り勘 端数 どこまで`, `割り勘 端数 切り上げ`, `割り勘 端数 どうする` |
| journal/splitting-a-nomikai-bill-by-share* | RightSplit | `割り勘 傾斜` | `割り勘 傾斜 計算`, `割り勘 傾斜 エクセル`, `割り勘 飲まない人` |
| journal/sharing-living-costs-as-a-couple* | RightSplit | `同棲 生活費` | `同棲 生活費 平均`, `同棲 生活費 分担方法`, `同棲 生活費 折半 おかしい` |
| journal/splitting-trip-costs* | RightSplit | `旅行 割り勘` | `旅行 割り勘 計算`, `旅行 割り勘 モヤモヤ`, `ガソリン代 割り勘` |
| journal/what-an-iphone-app-can-actually-block | EarnLock | `iphone アプリ 制限` | `iphone アプリ 制限 解除`, `iphone アプリ 制限 パスワード`, `iphone アプリ 制限 時間帯` |
| journal/average-screen-time* | EarnLock | `スクリーンタイム 平均` | `スクリーンタイム 平均 大学生`, `スクリーンタイム 平均 30代`, `スクリーンタイム 平均時間` |
| journal/screen-time-not-working* | EarnLock | `スクリーンタイム できない` | `スクリーンタイム 解除できない`, `スクリーンタイム パスコード 忘れた`, `スクリーンタイム 子供 反映されない` |
| journal/phone-before-bed* | EarnLock | `寝る前 スマホ` | `寝る前 スマホ 何時間前`, `寝る前 スマホ 何分前`, `寝る前 スマホ 影響 厚生労働省` |
| journal/digital-detox* | EarnLock | `デジタルデトックス やり方` | `デジタルデトックス`, `デジタルデトックス 効果`, `デジタルデトックス やり方 1日` |
| journal/dopamine-detox* | EarnLock | `ドーパミンデトックス` | `ドーパミンデトックスとは`, `ドーパミンデトックス やり方`, `ドーパミンデトックス 方法` |
| journal/short-videos-and-the-brain* | EarnLock | `ショート動画 脳` | `ショート動画 脳に悪い`, `ショート動画 脳への影響`, `ショート動画 脳への影響 論文` |
| journal/youtube-tiktok-instagram-time-limits* | EarnLock | `youtube 時間制限` | `youtube 時間制限 解除`, `youtube 時間制限 子供`, `tiktok 時間制限` |
| journal/resolutions-and-the-fitness-app-trap | Taskful Day | `新年の抱負` | `新年の抱負 例`, `新年の抱負 例文 健康`, `新年の抱負 一言` |
| journal/eisenhower-matrix* | Taskful Day | `アイゼンハワーマトリクス` | `アイゼンハワーマトリクス 由来`, `アイゼンハワーマトリクス 7つの習慣`, `アイゼンハワーマトリクス 例` |
| journal/how-long-to-form-a-habit* | Taskful Day | `習慣化 何日` | `習慣化 何日かかる`, `習慣化 21日`, `習慣化 66日` |
| journal/how-to-make-a-to-do-list* | Taskful Day | `todoリスト 作り方` | `todoリスト 作り方 コツ`, `todoリスト 作り方 手書き`, `todoリスト 作り方 エクセル` |
| journal/time-blocking* | Taskful Day | `タイムブロッキング` | `タイムブロッキングとは`, `タイムブロッキング やり方`, `タイムブロッキング 手帳` |
| journal/how-to-stop-procrastinating* | Taskful Day | `先延ばし 癖` | `先延ばし癖 治し方`, `先延ばし癖 原因`, `先延ばし 改善` |
| journal/how-to-plan-your-day* | Taskful Day | `スケジュール 立て方` | `スケジュール 立て方 1日`, `スケジュール 立て方 コツ`, `スケジュール 立て方 仕事` |
| journal/compress-a-video-for-email | MediaKit | `動画 メール 送る` | `動画 メール 送れない`, `動画 容量 大きい 送る`, `動画 を メール で 送る gmail` |
| journal/iphone-clipboard-history | Clippet | `iphone クリップボード どこ` | `iphone クリップボード どこで見る`, `クリップボード に コピー どこ iphone`, `クリップボードとは iphone` |
| journal/mac-clipboard-history | Clippet | `mac コピー 履歴` | `mac コピー履歴確認`, `mac コピー 履歴 ショートカット`, `mac コピー 履歴 アプリ` |
| journal/fullscreen-web-video-on-iphone | OneHander | `ピクチャインピクチャ できない` | `ピクチャインピクチャ できない iphone`, `ピクチャインピクチャ できない youtube`, `ピクチャインピクチャ できない safari` |
| journal/left-handed-iphone-settings | OneHander | `iphone 左利き` | `iphone 左利き 設定`, `iphone 左利きモード`, `iphone 左利き 使い づらい` |
| journal/compress-video-without-losing-quality* | MediaKit | `動画 圧縮 画質` | `動画 圧縮 画質落とさず`, `動画 圧縮 画質落とさず iphone`, `動画 圧縮 画質そのまま` |
| journal/send-long-videos-on-line* | MediaKit | `line 動画 送れない` | `line 動画 送れない 容量`, `line 動画 5分以上`, `line 動画 画質 落とさず 送る` |
| journal/iphone-video-file-size* | MediaKit | `iphone 動画 容量` | `iphone 動画 容量 小さく`, `iphone 動画 1分 容量`, `iphone 動画 1時間 容量` |
| journal/heic-to-jpg-on-iphone* | MediaKit | `heic jpg 変換 iphone` | `heic jpg 変換 iphone 設定`, `heic jpg 変換 iphone ファイル`, `heicとは` |
| journal/mov-to-mp4* | MediaKit | `mov mp4 変換` | `mov mp4 変換 iphone`, `mov mp4 違い`, `mov mp4 変換 無料` |
| journal/webp-to-jpg* | MediaKit | `webp jpg 変換` | `webp jpg 変換 一括`, `webpとは`, `webp jpg 変換 mac` |
| journal/h264-or-h265* | MediaKit | `h264 h265 違い` | `h264 h265 違い 画質`, `h264 h265 違い youtube`, `h264 h265 av1 違い` |
| journal/extract-audio-from-video* | MediaKit | `動画 音声 抽出` | `動画 音声 抽出 無料`, `動画 音声 抽出 iphone`, `動画 音声 抽出 wav` |
| journal/merge-pdfs-on-iphone-and-mac* | MediaKit | `pdf 結合 iphone` | `pdf 結合 iphone 無料`, `写真 pdf 結合 iphone`, `pdf 結合 スマホ` |
| journal/compress-pdf* | MediaKit | `pdf 圧縮` | `pdf 圧縮 無料`, `pdf 圧縮 mac`, `pdf 圧縮 mac プレビュー` |
| journal/compress-images* | MediaKit | `画像 容量 小さく` | `画像 容量 小さく スマホ`, `画像 容量 小さく パソコン`, `画像 圧縮` |
| journal/remove-photo-metadata* | MediaKit | `写真 情報 削除` | `写真 位置情報 削除 iphone`, `exif 削除 iphone`, `写真の位置情報を消す方法` |
| journal/garbled-zip-file-names* | MediaKit | `zip 文字化け mac` | `mac zip windows 文字化け`, `mac zip 解凍 文字化け`, `mac で作成した zip 文字化け` |
| journal/open-rar-files* | MediaKit | `rar 解凍 mac` | `rar 解凍 mac フリー`, `rar 解凍 mac コマンド`, `rar 解凍 iphone` |
| journal/universal-clipboard* | Clippet | `ユニバーサルクリップボード` | `ユニバーサルクリップボード できない`, `ユニバーサルクリップボード 設定`, `iphone mac コピペ` |
| journal/reading-a-shogi-engine-evaluation | Shogiful | `将棋 評価値` | `将棋 評価値 目安`, `将棋 評価値 勝率`, `将棋 評価値 見方` |
| journal/shogi-openings-for-beginners | Shogiful | `将棋 戦法 初心者` | `将棋 戦法 初心者 おすすめ`, `将棋 戦法 種類`, `居飛車 振り飛車` |
| journal/shogi-rules* | Shogiful | `将棋 ルール` | `将棋 ルール 簡単`, `将棋 ルール 初心者`, `将棋 ルール 子供向け` |
| journal/shogi-castles* | Shogiful | `将棋 囲い` | `将棋 囲い 一覧`, `将棋 囲い 初心者`, `美濃囲い 手順` |
| journal/shogi-fouls* | Shogiful | `将棋 反則` | `将棋 反則 一覧`, `将棋 反則負け`, `二歩とは` |
| journal/repetition-and-entering-king* | Shogiful | `千日手` | `千日手とは`, `千日手 わざと`, `千日手 ルール` |
| journal/shogi-tesuji* | Shogiful | `将棋 手筋` | `将棋 手筋 一覧`, `将棋 手筋 基本`, `将棋 手筋 覚え 方` |
| journal/how-to-solve-tsume-shogi* | Shogiful | `詰将棋 解き方` | `詰将棋 解き方 コツ`, `詰将棋 3手詰め`, `詰将棋 1手詰め` |
| journal/shogi-handicap-games* | Shogiful | `将棋 駒落ち` | `将棋 駒落ち 目安`, `将棋 駒落ち 種類`, `将棋 駒落ち 棋力 差` |
| journal/shogi-time-controls* | Shogiful | `将棋 持ち時間` | `将棋 持ち時間 一覧`, `将棋 持ち時間 ルール`, `将棋 持ち時間 なくなったら` |
| journal/how-to-improve-at-shogi* | Shogiful | `将棋 上達法` | `将棋 上達法 初心者`, `将棋 上達法 初段`, `将棋 勝てない` |
| journal/climbing-silver* | Shogiful | `棒銀` | `棒銀 攻め方`, `棒銀 受け方`, `棒銀対策` |
| journal/fourth-file-rook* | Shogiful | `四間飛車` | `四間飛車 定跡`, `四間飛車 攻め方`, `四間飛車 対策` |
| journal/30-chess-mistake-motifs | Chessful | `チェス 戦術` | `チェス 戦術 一覧`, `チェス 戦術 名前`, `チェス 戦術 序盤` |
| journal/chess-rules* | Chessful | `チェス ルール` | `チェス ルール 簡単`, `チェス ルール 子供向け`, `チェス ルール 一覧` |
| journal/castling-en-passant-and-promotion* | Chessful | `アンパッサン` | `アンパッサンとは`, `アンパッサン なぜ`, `アンパッサン ポーン以外` |
| journal/stalemate-and-draws* | Chessful | `ステイルメイト` | `ステイルメイト 条件`, `ステイルメイト なぜ`, `ステイルメイト チェックメイト 違い` |
| journal/chess-openings-for-beginners* | Chessful | `チェス オープニング` | `チェス オープニング 初心者`, `チェス オープニング 一覧`, `チェス 定石` |
| journal/how-to-win-at-chess* | Chessful | `チェス 勝ち方` | `チェス 勝ち方 初心者`, `チェス 勝ち方 コツ`, `チェス 最短 チェックメイト` |
| journal/chess-rating* | Chessful | `チェス レーティング` | `チェス レーティング 目安`, `チェス レーティング 日本`, `チェス レーティング 平均` |
| journal/chess-and-shogi-differences* | Chessful | `チェス 将棋 違い` | `チェスと将棋の違い`, `将棋 チェス ルール 違い`, `チェス 将棋 どっちが難しい` |
| journal/xiangqi-rules-for-chess-players | Xiangqiful | `シャンチー ルール` | `シャンチー 駒 動き`, `シャンチー 将棋 違い`, `シャンチー チェス 違い` |
| journal/balance-scale-puzzles* | Tare | `天秤 問題` | `天秤 問題 9個 2回`, `天秤 問題 解き方`, `天秤 問題 12 個` |
| journal/logic-quiz* | Tare | `論理クイズ` | `論理クイズ 難問`, `論理クイズ 面白い`, `論理クイズ 嘘つき` |
| journal/river-crossing-puzzles* | Tare | `川渡り 問題` | `川渡り 問題羊狼`, `川渡り問題 答え`, `川渡り問題 解き方` |
| journal/puzzle-games-without-ads-or-lives | Millrace | `ゲーム 広告なし` | `ゲーム 広告なし 無料`, `ゲーム 広告 消す iphone`, `ゲーム 広告 うざい` |
| journal/offline-strategy-games-iphone-no-ads | Sabres & Rails | `ターン制 ゲーム` | `ターン制 ゲーム スマホ`, `ターン制ゲーム おすすめ`, `戦略ゲーム オフライン` |
| journal/american-civil-war* | Sabres & Rails | `南北戦争 わかりやすく` | `南北戦争 原因`, `南北戦争 きっかけ`, `南北戦争 いつ` |
| journal/battle-of-gettysburg* | Sabres & Rails | `ゲティスバーグの戦い` | `ゲティスバーグの戦い いつ`, `ゲティスバーグの戦い どこ`, `ゲティスバーグの戦い 何戦争` |
| journal/how-to-find-interesting-wikipedia-articles | WanderWiki | `ウィキペディア 面白い記事` | `ウィキペディア おまかせ表示`, `ウィキペディア 秀逸な記事`, `ウィキペディア 面白い記事 事件` |

## Content that needs care in Japan

- Shogiful, Goful: Japanese readers know shogi and go. Don't explain the game as the English page does for newcomers; keep every fact about the app.
- RightSplit: no tipping in Japan. Tip features are for trips abroad; the everyday case is 飲み会 and 旅行の割り勘. Tax included in menu prices is normal.
- Pawza: 狂犬病 and フィラリア are what owners look for, but add no veterinary or legal claim the English page lacks.
- AllPaid: Japanese bills are often 口座振替 or コンビニ払い. Add no payment feature the app lacks.
- Health and money pages: keep every caveat (「医療上の助言ではありません」). No 効果 or 改善 promise.

## Screenshots

`assets/screenshots/<slug>/ja/` already holds complete sets for 23 apps. MediaKit, Mockly and OneHander have none and keep the English set.

## Tells to cut in Japanese (TRANSLATION.md 8.2, plus what reviews find)

- 「いかがでしたか」, 「〜と言えるでしょう」, 「〜ではないでしょうか」, 「さまざまな」, 「〜することが重要です」, 「〜することができます」 (write 〜できます), a まとめ that repeats the page.
- 「〜だけでなく、〜も」 and 「〜ではなく、〜です」 as a reveal; 「〜なし、〜なし、〜なし」 triads; 「まさに」, 「ぜひ」, 「手軽に」, 「簡単に」 as filler; 「あなたの」.
- From the strings review (2026-12-24): 「プライバシーを第一にした」 (write プライバシー重視), 「個人のApple開発者」 (Appleプラットフォームの個人開発者), 「データ経済」, 「未編集」 (原文のまま), 「〜を支える方法」 (〜の仕組み), 「5点中N」 (5点満点中N点).
- Katakana buzzwords: シームレス, ソリューション, パワフル, スマートに, サポートします for every verb, 実現, 体験.
- From the Tier 1 reviews (2026-12-24): 平易な, 区間, 印が付く, 前へ戻る, 構文の色分け (シンタックスハイライト), 44のプログラム (44種類の), 見せかけ for "simulated", {TRIAL}で始まります (から始まります／付き), 既成プログラム, 盤石 for a board set, 段 for a ladder rung,
  計画 for "plan", 限定的 (制限あり), 習慣トラッカー (習慣化アプリ), デイプランナー (デイリープランナー), 表計算シート (表計算ソフト), つくる (作る), 出資者 (投資家), 先へ送る (繰り越す), 申告 for "declare" (宣言), その旨, 「はい、…」 in table cells (use （）).
- From the Tier 2 reviews (2026-12-24): 「→」 in card titles (use ：), 自社 for our apps (当スタジオの), 顔ぶれ and 〜の仲間 for things, 「3つの型」 (3種類), 「アプリが販売しています」, 「〜ではない？」 headings, 「はじめに一つ。」, 有料の壁, 気前がよい,
  頭一つ抜けています (needs a source), 一度払い (買い切り), 拡張する for "upgrade", 〜の形です, 必要なことで選ぶ (目的で選ぶ), DL無料, 期日が抜け落ちる, 目安が使えます, ｜ in an H1.
- H1 and H2 at 320 px: long katakana compounds break inside a word. Put <wbr> between the words (チェスアプリ<wbr>おすすめ) and keep 買い切り whole with a nowrap span.
- Lead with what Japanese readers come for. The English shogi and xiangqi pages sell "no need to read the kanji": true abroad, meaningless in Japan.
- Translationese: それは/これは at the start of every sentence, plural 〜たち for things, long noun chains with の three times in a row, passive where Japanese uses an active verb, 「〜を提供します」.
- From the Tier 3 reviews (2026-12-24), wrong word: 解析 for "analytics" on a chess, shogi or go page (アナリティクス, 利用状況の分析); 申告 for an App Store privacy section (「プライバシー欄によると」, 「書かれています」); ロック画面 for an app's own shield (ロック中のアプリ); 端末 beside デバイス; 時計 for Apple Watch; 鎖 for a streak (連続記録);
  周期 for the time between two shifts (サイクル; 周期 is the rotation); 開放 for 解放; 縮小 for PDFs (圧縮); 送信 for an upload to App Store Connect (アップロード); 定期契約, 定期支払い, 購読 (サブスク, サブスクリプション); 一度払い, 1回払い (買い切り); 自社の (当スタジオの); 数 beside 「1200」 without a comma (1,200).
- Tier 3, "alternative" done badly: 「Xの代わり」 after a verb or a noun of action reads as "instead of X" (「解析の代わり」, 「夜勤の代わり」, 「買い切りの代わり」): name what replaces what. Also 「代わりの案」, 「もう一案」, 「代案」, 「代わり候補」, 「…派の代わり」, 「実力のあるアプリ」, 「これが正解です」.
- Tier 3, listing talk: 「記載がありません」 as the point of a row, 「説明されています」 at the end of every sentence, 「購入欄」, 「〜の行があります」, 「判断の材料にします」, 「判定しません」, 「画面で確かめてください」. The page helps someone choose; it is no report about a listing.
- Tier 3, roles and closers: 「〜が担当です」, 「受け持ちません」, 「役目」, 「守備範囲」, 「〜という位置づけです」, 「〜することが出発点です」, 「種類の違うアプリです」, 「それが役割です。」, 「〜する形です」, 「〜流れです」 as the predicate of 「使い方は」.
- Tier 3, names: an app named with a common noun takes 「」 in running text (「集中」, 「おあずけ」, 「計測」); 「Soon.」 needs は, で or を after it, never 。 or 、; 「マネーフォワード ME」 keeps its space (the only exception to the no-space rule).

## Review log

| Page | Written | Reviewed | Back-translation | Native review |
|---|---|---|---|---|
| home, apps hub, about | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| support hub, transparency | 2026-12-24 | 2026-12-24 | not required | no native review yet |
| apps/aftershift | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/allpaid | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/appmeta | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/appmeta-pulse | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/chessful | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/clippet | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/doesitfit | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/earnlock | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/goful | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/gymlogger-x | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/liftlog | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/mediakit | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/millrace | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/mockly | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/observa | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/onehander | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/pawza | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/rightsplit | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/sabres-and-rails | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/shogiful | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/soon | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/tare | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/taskful-day | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/wanderwiki | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/whileback | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| apps/xiangqiful | 2026-12-24 | 2026-12-24 | 2026-12-24 | no native review yet |
| 26 support pages | 2026-12-24 | 2026-12-24 | not required | no native review yet |
| 26 privacy policies, Clippet terms | 2026-12-24 | 2026-12-24, sentence by sentence | not required | no native review yet |
| llms.txt, llms-full.txt, interface strings | 2026-12-24 | 2026-12-24 | not required | no native review yet |
| 6 guides, 5 local-only guides | 2026-12-24 | 2026-12-24 | not required | no native review yet |
| 5 audience pages | 2026-12-24 | 2026-12-24 | not required | no native review yet |
| guides and audience hubs | 2026-12-24 | 2026-12-24 | not required | no native review yet |

## For a native reader

- 「切手シート」 as the breadcrumb and 「シート2025-2026・フィンランドで発行」 in the header: does the stamp metaphor land?
- 「機微なデータ」 as a privacy heading; 「一人で営む」 for the one-person studio.
- Tier 2: 「タブ疲れ」, 「気負わない」, 「ゲーム感覚の仕事術」; 「家計簿アプリの銀行連携なしで」 as a heading, 「買い切り課金」; 「日勤、準夜勤、夜勤」 for 三交代 (nurses may expect 深夜勤), 歯止め; 夜のくつろぎに, 息の長いゲーム; 割り打ちの銀のような両取り, 研究機能（スタディ）.
- Home H1 「広告も追跡もないアプリを、一人で25本。」 (追跡 against トラッキング); About H1 「…が恋しい人へ」; 「GDPRを基準に」.
- 中番 (swing shift), レディネス, ハードセット, 回復債務, 反映 (push), モノ, 傾斜 for every uneven split, 馬龍消し, 砲架のない砲, 絵で描かれたモビール, 「いつぶりで最後に…をしたのはいつ」 as a spoken phrase.
- Tier 3 (comparisons): H1 lines 「歩いて解くアプリ制限」, 「AI任せにしない鍛え方」, 「買い切り派の選択肢」, 「2本目のバンドは不要」, 「指で測るか、腕で読むか」, 「支払い管理だけ残す」, 「日本語化のいらないPolytopia」; 「歩数ロック」 as a short noun; 準夜勤 and 深夜勤 against 準夜 and 深夜; 「重量の自動アップ」; 「駒を落としてもらう」; 稽古 for solo shogi practice;
  デバイスフレーム against ベゼル; エンタイトルメント without a gloss; 「固定品質」 (constant quality); 「展開」 beside 「解凍」; 神経多様性 without a gloss; 「交換レート」 for steps per minute; the tone of the Moneytree and DuckDuckGo safety answers.
- Tier 3, facts that rest on the English page alone (no Japanese source): Opal's Emergency Pass and website lifetime plan, Jomo's unlock tasks, one sec's Strict Block, Oura's コンディションスコア behind a membership, RISE's help-centre claims, PDF Expert's Mac licence, iZip's ads, Way of Life's skip option, Brave's Playlist, 81Dojo's AI analysis, PiyoShogi's Android and web versions.

## For a Japanese lawyer, if one ever reads the legal pages

Clippet terms §6 現状有姿, §7 liability cap (消費者契約法 limits such clauses), §9 Finnish law; 「同意したことになります」 in every refund clause; 機微な個人情報; データ保護機関; AppMeta Pulse's 責任を負います for the controller role.
