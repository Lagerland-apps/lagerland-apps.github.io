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
| Tier 4 pages | written (Sonnet, two to five posts per writer) and reviewed by separate agents on another model, 2026-12-24, no native review yet: journal hub and 161 posts in batches 1 to 11 (15, 22, 12, 12, 16, 14, 15, 20, 13, 17, 5), 128 of them Japan-only. The approved core list is complete; 77 more posts are in reserve in the research file |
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
| journal/washing-machine-drum-cleaning* | Whileback | `洗濯槽 掃除 頻度` | `ドラム式 洗濯槽 掃除 頻度`, `パナソニック 洗濯機 槽洗浄 何時間`, `洗濯機 カビ 掃除 頻度` |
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
| journal/app-store-connect-api-key-setup | AppMeta | `app store connect api キー` | `app store connect api p8`, `app store connect api 使い方`, `app store connect api 権限` |
| journal/app-store-keyword-field-100-characters | AppMeta | `aso対策` | `aso対策 やり方`, `app store キーワード 100文字`, `app store キーワード 設定` |
| journal/app-store-screenshot-review-guidelines-explained | Mockly | `app store スクリーンショット サイズ` | `app store connect スクリーンショット サイズ`, `app store スクリーンショット ガイドライン`, `app store スクリーンショット 6.9インチ` |
| journal/how-to-calculate-mrr-for-app-store-subscriptions | AppMeta Pulse | `mrr 計算` | `mrr 計算式`, `mrr 計算方法`, `arr mrr 違い` |
| journal/app-store-commission-in-japan* | AppMeta Pulse | `app store 手数料` | `app store 手数料 15%`, `app store small business program`, `app store small business program 申請方法` |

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
- From the Tier 4 reviews (blog posts), by topic (wrong → right):
  - strength and steps: ポジションスタンド → 公式見解; 「研究は何と言っている？」 → 「…を比べた研究」; ACSM and 1RM without a gloss → explain once above the table; 「レイズ」 → サイドレイズ; 直線的、直線的プログラム、直線的な段階 (linear progression) → リニア、リニアプログレッション、毎回重量を増やすやり方;
    基準重量 beside トレーニングマックス → トレーニングマックス only; 限界セット (AMRAP) → 最後のセット; ダンベルロー → ダンベルローイング; 崩れ方 as a column → 続かなくなる理由; リセット → 下げ直し、重量を下げて積み直す; 〜する形が多数派です / まねしやすい形です → 〜する人が多数派です / まねするなら、〜; 体がへとへと (for "beaten up") → 体がボロボロに感じる;
    週の「回数」 for sessions is read as reps → 週のトレーニング回数; 正直なつけ方, 正直につける → ずれにくいつけ方; 余らせた回数 → 残した回数, 余裕を残す; 数字を正直に保つコツ → 推定のぶれを抑えるコツ; 他人の曲線を借りるようなもの (literal) → 別の種目に当てはめると、軽い重量ほどずれやすくなります;
    アプリが開くのを待つような毎日 (from « waiting behind it ») → cut; 歩く速さの「対価」「壁」 metaphors → 低すぎれば意味がなく、高すぎれば壁になります; やや低活動 → 活動量が少なめ; 「回数の範囲」 for a rep range → 「回数の幅」;
    声明 for an ACSM position stand → 指針 (2009), 総説 (2026), one name across the training posts; メタ分析 → メタ解析 (厚生労働省's own word and most of the sibling posts); 筋肉の太り方 → 筋肉の増え方; 声明 for a position stand → 公式見解; ブラッド・ショーンフェルド → Schoenfeldら;
    高齢の方 → 高齢の人; 効いているサイン → 効いている証拠; 筋肉痛が引かない against 強まる: keep them apart; 損傷が仲立ちする過程 → 筋損傷が大きいほど筋肉が育つとは言えない; 筋のタンパク合成 → 筋タンパク質の合成; 臀部 → お尻; 「研究整理」 → 総説; 「筋線維の太り方」, 「筋肉の太り方」 → 筋肥大、筋線維の肥大;
    歩くためだけに約2時間を確保する必要はありません → 散歩だけで1万歩を稼ぐ必要はありません.
  - sleep, heart rate, shift work: 測り方が違う数値を「対応しない」 → 「比べません」; 「自分は壊れた」 (I'm broken) → 「体の不調と受け取る」; 「しるし」 for a good reading → 「サイン」; 夜勤明けの「最終日の翌日」 → 最後の夜勤が明けた日; 外は起きていて → 街は動きだし; 眠気の圧力 → 夜に強まる眠気; 運転が自分でないとき → 自分で運転しないとき;
    起こしにくい for « less likely to cause » → 起こりにくい; 体内時計の底 → 体内時計の働きで眠気が最も強まる深夜から明け方; 呼び出しの取り逃し → 聞き逃し; 代償があります for « cost »; 「気にすべきものか見分けられます」 → 「見当がつきます」; 「〜が大事です」 closers cut; 「勤労者」 → 「働く人」; 「寝てる間の平均が毎晩」 → 「夜を通した平均」;
    「示しているところ」 as a column title → 出典; 「1メッツ高いほど」 for a per-unit result → 「1メッツ高いと…10〜20%ほど低い」; ｜ in an H1 → 、; 「時計」 for a smartwatch → スマートウォッチ; 「当てにならない」 → 「目安にならない」; 「Watch」 alone → Apple Watch;
    self-answered question 「昼寝はどう扱われるのでしょうか。」 → state it; 「手首の時計」 for Apple Watch → Apple Watch; steps and lists in plain form (「測る」) → です・ます; 「手元の時計」 for Apple Watch → Apple Watch; 1晩の割合に一喜一憂せず → 1晩の割合より数週間の傾向のほうが参考になります;
    〜のとおりです／〜によると at every table → name the source once in the sentence; 深い睡眠を稼ぐ → 深い睡眠が増える; 間違いの行き先 → 外れるときは〜と判定される; 「長く寝るほど安心」とは言えません → state the figures; 「返せません」「寝床に5時間…を7晩」 → 「寝床にいる時間を…に制限して7日」;
    decimals of an hour (7.37時間) → 7時間22分; 「仮眠明けの強いぼんやり感」 with 「安心です」 as advice → name the source and say what to plan for; 「夜22時以降におよび実働8時間を超える」 → 「実働8時間を超える夜勤」; 「飲んだものをコーヒーならワンタップ」 → 「コーヒーはワンタップ、エスプレッソやお茶などは長押しで記録」; ｜ in an H1;
    正循環 explained as 開始時刻を遅くしていく; list of criteria → table; 時間の区切りを押さえます → 時間帯ごとに分けて見る; routing line 「示している」 → です・ます with the facts; 夜勤が常の人 → ふだんから夜勤をする人; 閉鎖コース → テストコース; 配置換え → 配置替え (wording of 第45条).
  - pets: 非コア → ノンコア (one form on all four posts and pet-medical-records); 「医療上の助言ではありません」（ペットの記事） → 「獣医療の助言ではありません」; 「美容院」（犬の） → 「トリミングサロン」; 全て → すべて; 特例がない場合 → 特例に参加していない市区町村の場合; 予防薬をやめないことが肝心です → 理由を書いて終える;
    食い込んだマダニの扱い方 → 取り方（検索語）; 「数値の良し悪しを判断するアプリではなく」 → 「検査の数値の見方は、獣医師に確認してください」; H1の途中の「。」 → 「：」; 60秒数えても構いません → 60秒数えれば、そのままの数で構いません; 「食べ慣れないものにも慣れておく」 → 「いつもと違うフードでも食べられるよう、日頃から慣らしておく」.
  - home and car: 予定は、実際にいつやったかを知りません → 繰り返し予定は元の日付のまま進みます; 出どころ（表の見出し） → 示しているところ; パナソニックの案内に沿えます → 〜が一つの目安です; 「掃除のやり方は教えてくれません」 for an app → 「掃除のやり方を案内する機能はありません」;
    heading 「超音波式は特に水の管理が大事？」 → the question people type (「超音波式の加湿器は毎日洗う？」); 修理の部品がない場合があります → 部品がなくて修理できないことがあります; 「車種の指定を確認」 in a table cell → 取扱説明書で確認.
  - dates and sizes: 振替の休日 → 振替休日; 祝日2027年一覧 → 2027年の祝日一覧; 「今年度から」 → 「令和9年度の試験から」 (stays true next year); table header 「日目」 → 「何日目」; a CRD (レファレンス協同データベース) answer belongs to the library named under 提供館, not to 国立国会図書館;
    「一言」 as a table column → 「メモ」; 受け付けの始まりを逃しません, 期限を損しない → 残りの期間を失わない; 「幅を稼ぐためにドアを外すのはやめてください」 left open which door → 「自分で冷蔵庫のドアを外すのは」; 「平均値で判断するのは危険です」 → say that no reliable average exists;
    a room-fit claim computed in one direction only → test both directions of the room; 「〜の取り違え。」 fragments followed by です・ます in one list → full sentences.
  - money: closing lists ending in fragments (「明細13か月分は年に一度、毎年同じ月に。」) → full sentences in です・ます; link text 「英語の記事」 followed by （英語） → 「ブログの記事」（英語）; closing line 「税務やお金の助言ではありません。」 → 「お金の助言ではありません。」 (no tax on the page);
    端末 beside デバイス → デバイス; numbered steps in plain form with one です・ます item → all です・ます; H1 「締め日と支払日の一覧と土日の扱い」 (three と) → 「締め日・支払日の一覧：土日祝の引き落としはいつ？」; 「今年の12月27日」 in a post that stays online → 「2026年12月27日」;
    numbered steps in plain form (「確認する」) → です・ます; 「チップ瓶」 → レジ横のチップ入れ; 「チップの選択」 → 端末に出るチップの選択画面; 「とても、またはかなり分かりやすい」 for "extremely or very easy" → 「非常に」または「とても」判断しやすい;
    「金額を引けます」 for looking up a table reads as subtraction → 左の列が飲食代、右の3列が足すチップの額; 「意見書」 for a court opinion → 判決; 遅刻 for someone who joins a dinner late → 遅れてきた人, 途中参加; 清算 for settling a shared bill → 精算.
  - screen time and planning: seo.title 「解除される抜け道」 → 「かけ方と仕組み、解除方法」; 「この取引を決めたのは」 (that trade) → name what was traded; 「輪に入れます」 (in the loop) → 「タッチする方式です」; 「欲求が値切ります」 → say who does it; 「払うもの」 in the ladder → 「失うもの」; 他の beside ほかの;
    H1 or title promising 解除方法 while the page only covers a forgotten passcode → give the steps; 端末 and デバイス mixed → 端末 in our prose, デバイス only inside Apple's labels; 「寝つきが早くなる」 → 寝つくまでの時間が短くなる／寝つきが良くなる;
    「守り通せた人」 for a compliance threshold → 「2週間のうち10日以上止められた人」; 「ハーバード大学系の解説」 → ハーバード大学医学部の健康情報サイト; 「整理されていない利用」 (unstructured use) → cut; 「短尺動画」 beside 「ショート動画」 → ショート動画; 「身体のイメージ」 → ボディイメージ;
    「参考になります」 for a study's advice (書くと参考になります) → name what the study found; list items mixing 辞書形, 体言止め and です・ます → です・ます throughout;
    「単なる緊急性効果」 as if it were an established Japanese term → mere urgency effect with an explanation in brackets; 「返信待ちの電話」 → 折り返しの電話; 「持ち越し」 for the app function → 繰り越し; 「枠の終わりで手を止めるルールを足せます」 → 「枠の終わりを上限と決めて、2つを組み合わせます」;
    「次の見積もりの材料になります」 → 「翌日の枠の長さを決めやすくなります」; 「小さく改善しました」 for a small effect → 「差は小さめでした」; 「もし〜なら計画」 → 「〜したら、〜する」の形; 「対策は単純です。」 → cut; 「遅れを戻す日」 → 「予備日」.
  - files, clipboard, video: 「同上」 in a table cell → write the value out; 本人の意思が必要 → 許可がいる; 〜することを妨げる2つの決まり → 2つの決まりがあり、…できません; コピーしたことにアプリが気づく → コピーしても気づけません; command＋C beside Command＋4 → one form, Command＋C (Apple's Mac guide);
    検索欄 → 検索フィールド in Apple's steps; mixed 体言止め and です・ます in numbered steps → all です・ます; 動画の要素だけ → 動画そのものだけ (general readers); H1 with の three times → 「…iPhoneで動画が全画面になる理由も」; それぞれ操作を割り当てる → 別々の操作を割り当てる;
    list ending 「…を下にする、の5つです」 → full sentences; 左手に効く設定 → 左手で使いやすくする設定; 手軽な方法の一つ → the step itself; 端末 → 機器 or デバイス;
    English menu names of a program that has a Japanese version → its Japanese labels, from the maker's translation file; H1 「PDF結合をiPhoneで：プレビューアプリとMacでまとめる方法」 → 「iPhoneでPDFを結合する方法：…」; seo.title ending in 「無料で」 → 体言止め;
    「重い」 for a PDF beside 「容量」 → one word per page: 容量が大きい; 「画素数と画質のどちらを下げるかを選べます」 → 減らせるのは画素数と画質の2つです; 書庫 for every archive → zip, 圧縮ファイル, RARファイル; 端末 → デバイス.
  - shogi: クラブ級 for "club player" in prose → アマチュア (クラブ級 only as Shogiful's opponent tier); 「打ち込み」「空いた筋に歩を打って3手後に成る」 → 歩を垂らす; 「囲いの一枚を外す」 → 囲いの金銀をはがす; 「1手差で負けた」 → 一手差で負けた; 居飛車対振り飛車 → also 対抗形; 「玉を寄る」 for 5九→4八 → 上がる;
    「歩を取る」 with ▲6四歩 → 取り込む; 囲いの名前 「美濃」 → 美濃囲い in tables and prose; seo.title 「初心者なら居飛車か振り飛車」 says nothing (every 戦法 is one of the two) → name the answer or the choice; 持ち駒 for a player's own 20 pieces → 駒;
    「詰まされた側の負けです。」 is fine, 「負けを悟った側が投了して終わることもあります」 → 投了することもできます; ｜ in the H1 → ：; 「▲5八金（6九から）」 → 「▲5八金左」 (将棋の棋譜は左・右・寄・直・上・引で書く); 「版元の紹介文は」 → 本の名前か「〜の手筋集」と書く; 着手前の時計停止 → 着手完了前の時計操作; 先後の誤り → 先後誤り; 同じ条文に挙げられています → 負けになります;
    間に駒を打つ → 合駒をする; まとめて解説 in an H1 → the facts themselves; 焦って宣言せず、…確認してください → cut; 基本の手筋は5つです (as a fact) → まず覚えたいのは〜の5つです; 「おすすめです」 as an opener → cut; 王手の手をすべて書き出す → 王手をすべて挙げる; 捨て駒を疑う (reads as « distrust ») → 捨て駒も候補に入れる;
    上の町の資料 → おいらせ町の資料; tables of 段級差 and 落とす駒 merged into one; 毎回同じ形から始まるので… (padding) → cut; 棋戦のページに基づきます → 〜で確認した時間です; 王手を打つ → 王手をかける; 意図的な練習 (deliberate practice) → 上達を目的に組んだ練習; glosses of 居飛車 and 振り飛車 → cut, readers know them;
    「〜は四間飛車の仲間」 → 「四間飛車の一種」.
  - chess, puzzles, history: 「練習法は、〜ことです。」 in all 30 entries → 「練習：〜こと。」 label; 「〜状態です。」 for a mistake → 〜ミスです／形です／場合です; chess words: 前哨地 → アウトポスト; 捕獲 → 駒取り; キーマス → キースクエア; ハングピース → ハンギングピース; 逆側へのキャスリング → キャスリングする側の誤り;
    「チェックは次にキングを取るという状態で」 → 「将棋の王手、詰みにあたります」 for readers who know shogi; route line ended in です・ます → plain form like the others; ステイルメイト written with 詰ませる／詰まれる → ステイルメイトにする／される;
    キングス・インディアン, スカンディナビアン → キングズ・インディアン, スカンジナビアン (Chessful's own Japanese strings); ｜ in an H1 → a sentence with 、 or ？;
    「1...e5」 in body text is turned into 「1…e5」 by kramdown → write 「1\...e5」 in the body (front matter stays 1...e5); 手詰まり for stalemate → ステイルメイト; はしご詰め is Chessful's own word for the ladder mate;
    ratings with a comma (約1,570) beside 1400 and 2500 → no comma for ratings (約1570); インターナショナルマスター／候補マスター → 国際マスター／キャンディデート・マスター; 「数の大小は、そのまま〜を示すわけではありません」 → say what the number measures; ｜ in an H1 → ：;
    「ビショップ（ゆるく）」 for "loosely" → 「ビショップ（斜めに動く点だけ）」; チェスと将棋の違いは[チェスと将棋の違い]で比べています (link text repeats the sentence) → describe the target; 枚 and 個 mixed for the same coins → 個 throughout, as in the query; 順位は何番目でしょうか → 順位を答えてください;
    顔ぶれ for things on a bank → 残っているもの; 「課金の壁」 → 購入画面で止める; 「数千面」 beside ステージ → 数千ステージ; 「時計で区切られる遊び時間」 → 回復待ちで区切られる遊び時間; 「まとめます」 as the end of a lede → say what the page shows; 「黄金列車で届く金」 → 列車が運んでくる金; 「盤ゲーム」 → チェス、将棋;
    「定額の代わりに」 → サブスクリプションの料金がかかる代わりに; 国立公文書館 for the US archives beside the Japanese one → アメリカ国立公文書記録管理局 / 日本の国立公文書館; ウィートフィールド, ピーチ・オーチャード left as names → 小麦畑, 桃の果樹園; 「秀逸な記事」か「良質な記事」を開く for a random draw → 〜だけから1本を選ぶ / 1本が出る.
  - developers: 短命のトークン → 有効期間の短いトークン; 習慣トラッカー → 習慣化アプリ; 〜するのが安全です as own advice → state what Apple requires and stop; 登録者の基盤 → 登録者全体の増減; 収益通貨はさまざま → 行によって違う.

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
- Tier 4 (blog posts): choosing-a-strength-program-you-will-finish: 「2分割」 as the short name for upper/lower; 「下げ直し」 for a reset; rpe-and-rir-explained: 読み方「アールアイアール」 for RIR: is it what lifters say?;
  how-often-to-work-out: 「経験が年単位」 for advanced lifters; full-body-workout-routine: ゴブレットスクワット and ブルガリアンスクワット stand without a gloss; sets-per-muscle-per-week: MEV, MAV, MRV stand without a gloss (labels as in the app);
  supercompensation-time: 「前回と同じ重量と回数が挙がるか」 as the test for the next session: natural for gym-goers?; apple-watch-hrv-without-a-baseline: 「回復の良さ」, 「メゾサイクル」 beside 「トレーニングの周期」; how-to-sleep-on-call: 宅直, 副交感神経の働きを示す心拍変動, 邪魔されない仮眠の時間;
  resting-heart-rate-by-age: 「C 要再検査・生活改善」 kept as the society writes it; heart-rate-while-sleeping: table header 「低いほうから 2.5%」 for a percentile; heart-rate-zones: 拍/分 beside 回 in the sibling posts;
  apple-watch-sleep-score-explained: the five classes changed with watchOS 26.2 (older articles show 90 to 100 as the top class); Apple's page carries only the new ones, so the post doesn't mention it;
  sleep-duration-by-age: 高齢者 row 「6時間以上（寝床にいる時間は8時間未満）」: clear at a glance?; catching-up-on-sleep: 「眠気の自覚はあまり強まらず」 and 「休日に長く寝ないともたない」: natural?; how-long-to-nap: 「目覚めるころに効いてくる計算です」; shift-patterns-and-days-off: 3勤3休や4勤2休 as 「勤務の形」;
  4班3交代 against 4直3交替; puppy-and-kitten-vaccination-schedule: AAHA and AAFP facts rest on the English post only (aaha.org refuses automated requests); pet-medical-records-what-to-keep: 「夜中に慌てている自分」（表の「求める相手」の欄）の軽さが合うか;
  how-often-cats-need-vaccines: 「汎白血球減少症」 and 「カリシ」 as short forms after the first full name; rabies-shots-for-dogs: 「3月2日以降に打ってあれば済み」 in the table: clear without a gloss?; dog-registration-and-microchip: 「マイクロチップを入れる」と「装着する」の混在は自然か;
  heartworm-prevention: 「蚊から感染する時期が始まって1か月後から、終わって1か月後まで」は一読で分かるか; ticks-and-fleas-on-dogs: 「うつされる病気」という見出しは自然か; dog-and-cat-breathing-rate: 目安は英語の資料だけにもとづく。日本の獣医循環器の公的な目安は未確認; how-often-to-wash-a-futon: 「干せない家庭の布団の丸洗い」という表の項目名は自然か;
  air-conditioner-filter-cleaning: 「冷房の夏も暖房の冬も、使っている間は同じ間隔で考えます」は三菱電機の「シーズン中」からの読み取り; appliance-lifespan: 「安全に使える期間」 for 設計上の標準使用期間 in running text;
  wedding-anniversary-names: no reading printed for 革婚式, 草婚式, 書籍婚式, 花婚式, 磁器婚式: no dictionary entry found (大宮八幡宮 reads 草婚 そうこん); wedding-anniversary-names: 6, 8, 9, 11, 13 and 14 years are said to be missing from the two lists used;
  鉄婚式, 青銅婚式, 陶器婚式 etc. appear only on wedding shops' sites and one confectioners' association page that did not open; baby-milestones-in-japan: 「100日目に参る土地もあります」 and 「お祝いの日を忘れないために」: natural?;
  car-inspection-dates: 登録車 against 普通車 in running text; 仮ナンバー for 臨時運行許可番号標; washing-machine-size-and-pan: 縦型 is used throughout; 日立 and 東芝 write タテ型; sofa-delivery-measurements: 「短い辺」 as the word for the smallest dimension;
  door-corridor-and-elevator-widths: 「枠の戸当たりの間」 for LIXIL's 有効開口寸法B; bed-and-mattress-sizes: 「1人（2人も可）」 for セミダブル; 「ダブルに準じる」 for ワイドダブル (France Bed treats both in one section);
  tv-sizes-and-viewing-distance: 「テレビボード」 and 「テレビ台」 both used on purpose (search term and everyday word); tatami-sizes: 6畳 of 団地間 is 8.7㎡ and 中京間 9.9㎡ here (computed from the mat size); DAIKEN prints 8.6 and 10.0;
  find-every-recurring-charge: 「マネーフォワード ME」 in the body carries a no-break space, because jlint --fix-read deletes a normal one;
  apple-com-bill-charge: searches name 「150円」 and 「450円」: probably the older iCloud+ prices, but no Apple page we could open says so, so the post doesn't;
  credit-card-closing-and-payment-dates: ビューカード's own FAQ (faq.viewcard.co.jp) opened normally, while jreast.co.jp is on the refused list: drop the row if the two count as one site;
  direct-debit-on-weekends: 「前後どちらの営業日になるか」, 「月末の分は…に回ります」; missed-electricity-or-gas-bill: 「止まる目安」 cells ending in 「〜することがある」; fixed-costs-list-and-average: 「単身の勤労者世帯」 as a column title; 「読み替える」 for adjusting an average;
  tax-payment-calendar-2027: 「第1期」 in table cells after a space (「住民税 第4期」); tipping-in-hawaii: 一般消費税 for the General Excise Tax (GET stands beside it); sharing-living-costs-as-a-couple: 「収入比」, 「項目別」 as names for the ways to split;
  what-an-iphone-app-can-actually-block: 「解除の「値段」で制限アプリを選ぶ」 as an H2; average-screen-time: 「私用」 against 「プライベート」 for private use;
  phone-before-bed: Chang 2015 rests on the abstract only (Europe PMC returned error 500 four times): sample size and device not given in the post; dopamine-detox: 「枯れたドーパミンが補充される」 as a rendering of « depleted stores replenish »;
  youtube-tiktok-instagram-time-limits: 「ショート フィードの上限」 keeps the space inside the label as YouTube writes it;
  how-long-to-form-a-habit: the abstract of Lally 2010 is linked at api.crossref.org, a raw data page: the publisher and UCL refuse automated requests;
  how-to-make-a-to-do-list: Microsoft's Japanese page calls the field 「ソース」, Excel itself shows 「元の値」: the post avoids the label; time-blocking: 「枠を引き直す」 for redrawing blocks: natural beside 「組み直す」?;
  how-to-stop-procrastinating: 「先延ばし癖を直す」 in prose beside the searched 「治し方」 in titles; how-to-plan-your-day: 用件 (main) against 用事 (small) as a pair: does the difference read naturally?;
  fullscreen-web-video-on-iphone: 「ピクチャー イン ピクチャー」 with spaces is the label as Google writes it (jlint flags the space; justified);
  send-long-videos-on-line: 「LINE MUSIC with LYPプレミアム エンジョイ」 is LINE's own name with its space (jlint line justified); iphone-video-file-size: the iPhone's own screen 「設定」＞「カメラ」＞「ビデオ撮影」 may show per-minute sizes, 4K/60fps included;
  no Apple page confirms it, so the post doesn't mention it. A look at a Japanese iPhone would settle it; webp-to-jpg: 「動くWebP｜変換しない」 as a table cell;
  extract-audio-from-video: many Japanese readers expect the 「ショートカット」 way on iPhone (query 「音声 抽出 iphone ショートカット」); left out, no Apple page found; compress-pdf: 「高圧縮PDF」 is Canon's name; other makers use similar names (not checked);
  compress-images: 「Image Resizerでサイズ変更」 is the label on Microsoft's (machine-translated) page; the installed app may space it differently; reading-a-shogi-engine-evaluation: 「はっきり有利」 as the name of the 400 to 900 band;
  Japanese players place 優勢 at different numbers; shogi-rules: src/shogi-rules/k01, k02, k03, k06 are empty files; 04, 05 (shogi-fouls) and 06 (shogi-handicap-games) are saved and were read. Piece moves rest on the 対局規則 PDF;
  shogi-castles: 盤の表は「・」が空きマス: 見やすいか; repetition-and-entering-king: 「宣言勝ち」, 「無勝負で指し直し」 for amateur readers; how-to-solve-tsume-shogi: the 3手詰 was composed by search (an accidental match with a published one cannot be excluded);
  the 1手詰 is the standard 頭金 pattern. Both checked with an own exhaustive search (all checks;
  3手詰 to 9 plies) and with the engine (a black king added on 9九, because it exits without one): mate in 1 and in 3, first move, only reply and last move unique, every other first check refuted, nothing left in hand;
  shogi-time-controls: 王将戦's own page came back empty: its 8時間 and 2日制 rest on faq/provisions alone, and the page says nothing about チェスクロック there; climbing-silver: 「早繰り銀の形に組み替える」「銀の立て直し」は自然か;
  fourth-file-rook: Wikipediaの公式戦集計は脚注の出典を直接確認していない; 「斜め棒銀」を4六銀左戦法の意味で使っている（狭い意味では▲3五歩を先に突く形）; 30-chess-mistake-motifs: 「時間の使いどころの誤り」 and 「守り駒を外す手」 as names of a mistake;
  chess-rating: 「キャンディデート・マスター」, 「女子国際マスター」: no Japanese federation page with these names was found; chess-and-shogi-differences: 「反則はチェスのほうが寛大」 as a heading; xiangqi-rules-for-chess-players: 手詰まり and 困斃 for stalemate (app wording);
  「将の利きが縦の線に通り」; river-crossing-puzzles: 「虎の子渡し：日本の絵や庭にもある川渡り」 as a heading; offline-strategy-games-iphone-no-ads: 「その分を割り引いて読んでください」 as the disclosure line;
  american-civil-war: 南部連合 as the running term, アメリカ連合国 only at first mention: is that what a 中学生 expects?;
  battle-of-gettysburg: 「人民の、人民による、人民のための政治」 is given as the known Japanese wording without a source (americancenterjapan.com refuses automated requests);
  how-to-find-interesting-wikipedia-articles: 「外れを引きたくないとき」, 「好きな棚から眺められます」: natural?; app-store-commission-in-japan: 「減額の対象」 as the column title for the 10% / 15% group.

## For a Japanese lawyer, if one ever reads the legal pages

Clippet terms §6 現状有姿, §7 liability cap (消費者契約法 limits such clauses), §9 Finnish law; 「同意したことになります」 in every refund clause; 機微な個人情報; データ保護機関; AppMeta Pulse's 責任を負います for the controller role.
