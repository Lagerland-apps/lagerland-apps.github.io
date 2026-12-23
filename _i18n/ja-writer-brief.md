# Writer brief: Japanese Tier 1 pages

For the agents who write the Japanese pages. Never published. `<scratch>` = the scratchpad path in your prompt; repo worktree `<scratch>/wt/`
(work only there, absolute paths).

## Read first (only what you need)

1. `_i18n/ja.md`, all of it: register, typography, formats, glossary, keyword table, care points, tells. Everything there is final.
2. Your app's section in `_i18n/ja-glossary.md` (and the tier table at its top) and in `_i18n/ja-keywords.md`. Apple names: grep `_i18n/ja-apple-terms.md`.
3. The ENGLISH source page. It holds the facts: every fact on your page is there or in the catalog that feeds it.
4. The MEXICAN page with the same path under `es-mx/` ONLY as the structural template: key set, list lengths, Liquid code, how tokens are
   written. Never translate from Spanish, and open no other language.
5. `~/.claude/skills/copy-editing/SKILL.md`: apply its Seven Sweeps and AI-tell removal to your finished Japanese.

## How to write

- As a good Japanese copywriter would write this page from scratch, for the page's primary query in `ja.md`. Not sentence by sentence:
  rebuild. Short sentences, concrete verbs, the topic first. If a sentence still shows English word order when read aloud, write it again.
- です・ます, no あなた, no お客様, no pronoun for the studio. 体言止め for headings, labels, captions and list items; one form per list.
- Don't stack の three times, don't start sentences with これは / それは, don't write 「〜することができます」 or 「〜を提供します」.
- Every Japanese paragraph is ONE line in the file: no YAML `>` folding, no wrapped lines in HTML or markdown (a line break prints as a space inside the sentence). Use "double-quoted" strings.
- No space between Japanese and Latin or digits. 、。「」（）：？ full-width. No “ ”, no straight quotes in visible text, no dash of any kind, no ！.
- `seo.title`: 30 characters or fewer INCLUDING the app name, searched words first, then ｜ and the app name. Count every character. `seo.description` 50 to
  100 characters with the primary query in natural form. Both count after tokens expand ({APP_COUNT} = 25). `seo.keywords` 5 to 8, real queries as typed (with
  spaces), lowercase Latin.
- H1 (`title` where the page type has one) and `quick_answer` answer the page's main question on their own, in two or three sentences.
- `faq`: every English question's facts, phrased the way Japanese users ask (「〜できますか？」, 「〜ですか？」). Same number of questions, plus
  「日本語に対応していますか？」 as an extra one where the page has no language question. The FAQ also feeds the support page: keep the answers on
  sync, export, price, cancelling, platforms and privacy complete.
- Every caption, alt text, table cell, enrichment line and JSON-LD name in Japanese. Nothing left in English except names.
- Japan's context: see "Content that needs care in Japan" in `ja.md`. Metric units. Replace US examples (Venmo, tax rules) by neutral wording; invent nothing.

## Facts and machinery (never break these)

- Prices, app counts, platforms, trials only through the tokens the English and Mexican pages use, single braces: `{P_MONTHLY}`, `{P_YEARLY}`, `{P_LIFETIME}`,
  `{P_IAP:<ENGLISH label>}`, `{TRIAL}`, `{PLATFORMS}`, `{SAVE_YEARLY}`, `{P_ZERO}`, `{APP_COUNT}`, `{P_MONTHLY@slug}`. Never type ¥, 円 or a price.
  `{TRIAL}` prints 「7日間の無料トライアル」: build the sentence around that noun. `{PLATFORMS}` prints 「iOS、iPadOS、macOS」. `{SAVE_YEARLY}` prints a bare
  number: write 「約{SAVE_YEARLY}%お得」 style only where the English page uses it.
- Keep every hedge as strong as in English (may = 〜ことがあります, about = 約, only = だけ, optional = 任意, "if you turn it on" = オンにすると). Add no claim, benefit,
  definition or closing line; drop none.
- 「サブスクなし」 and 「サブスクリプションはありません」 only for LiftLog, Millrace, Mockly and Tare (and where the English page itself says it, as for Sabres & Rails). Others: 「買い切りも選べます」, 「サブスクリプションは任意」, where true.
- Millrace never mentions the number title it replaced. Observa's HRV is SDNN, never RMSSD. Sabres & Rails never names the 1989 game. Shogiful, Chessful,
  Xiangqiful, Goful: 「AI」 only where the English page says AI; else 「解析エンジン」 or the engine's name. LiftLog: never say the four tiers have four different prices.
- Feature names exactly as the app's Japanese interface shows them (glossary), in 「」 when a reader must find the button.
- App names, competitor names and "Lagerland Apps" stay in Latin script. Whileback: near the top say that its name on Japanese iPhones and in the App
  Store is 「いつぶり」, and add an FAQ line. Chessful: near the top or in the FAQ say that it is listed as 「チェスフル」 in the Japanese App Store.
- Never any person's name. Health, money and vet wording: nothing beyond the English, every caveat kept.

## Fixed wordings (use them word for word where the English says the same thing)

| English | Japanese |
|---|---|
| Prices in USD; the App Store shows your local currency at checkout. | 価格は日本のApp Storeのものです。ほかの国では、購入時にその国の通貨で表示されます。 |
| Apple handles refunds through the standard App Store refund flow. | 返金はAppleが、App Storeの通常の手続きで受け付けます。 |
| Lifetime is a one-time purchase and does not auto-renew. | 買い切りは1回だけの支払いで、自動更新はありません。 |
| Monthly, Annual, and Lifetime all support Family Sharing. | 月額、年額、買い切りのすべてがファミリー共有に対応しています。 |
| … start with a {TRIAL} for new subscribers / eligible Apple Accounts | 初めて登録する場合は{TRIAL}があります / 対象のApple Accountには{TRIAL}があります |
| cancel before it ends and you aren't charged | 期間が終わる前に解約すれば、料金はかかりません |
| renew automatically until you cancel | 解約するまで自動で更新されます |
| Cancel in Settings, your name, Subscriptions | 「設定」＞「[自分の名前]」＞「サブスクリプション」で解約できます |
| There is no subscription to cancel | サブスクリプションはないので、解約の手続きもありません |
| one-time purchase (label) / Lifetime (plan name) | 買い切り / 買い切り |
| Everything in Free / in Pro · Monthly | 無料版のすべての機能 / Pro・月額のすべての機能 |
| no account, no sign-up | アカウントも登録も必要ありません (label: アカウント不要) |
| no ads, no analytics, no third-party SDKs | 広告も解析ツールも第三者のSDKも入っていません |
| Lagerland Apps has no server | Lagerland Appsはサーバーを運用していません |
| your own private iCloud (database) | 自分のiCloudのプライベートデータベース |
| stays on your device / iPhone | データはデバイス（iPhone）の中に保存され、外に送られることはありません (only where the English says nothing leaves it) |
| on-device | デバイス上で |
| tips support the developer and unlock nothing | チップは開発者への応援で、機能は増えません |
| not medical advice / not a medical device | 医療上の助言ではありません / 医療機器ではありません |
| Yes, the app is in Japanese | はい。アプリの画面は日本語に対応しています。 |
| Data Not Collected (label) | データの収集なし |

## Links

Pages that will exist in Japanese: `/ja/`, `/ja/apps/`, `/ja/apps/<slug>/` with `support/` and `privacy/`, `/ja/lagerland-apps/`, `/ja/support/`,
`/ja/transparency/`. EVERY other target (journal, guides, for, alternatives, coaches) goes to the ENGLISH URL with `hreflang="en"` and the marker, even where the
Mexican page links to a Mexican page:
- front-matter strings: `<a href=\"/journal/<slug>/\" hreflang=\"en\">…</a>（英語）`; markdown: `[…](/journal/<slug>/){: hreflang="en"}（英語）`;
- Liquid pages: the `l.html` pattern the Mexican page uses (it picks URL and marker itself).
A Mexico-only page has no counterpart: link what the ENGLISH source links to, or nothing.

## Front matter

`ref`, `permalink` (`/ja/...`), `translated_from` = the English page's current `last_updated` (plain date), `slug` and `layout` as in the Mexican twin,
`last_updated: 2026-12-24` (privacy and terms keep the ENGLISH policy date). Never `lang`. Replace `es-mx` in Liquid code, data keys and URLs by `ja`
(`site.data.i18n_transparency.ja`), variable names like `mx_apps` by `ja_apps`, `"inLanguage": "es-MX"` by `"ja"`. Goful keeps `sitemap: false`, `noindex: true` and
its comment. `og_tagline` where the twin has one: 20 characters or fewer. App pages: `ja/apps/<slug>/index.md`, English source `_apps/<slug>.md`, body included
when the English has `show_body: true`; `related_journal` holds only `anchor`.

## Before you hand back

Run `python3 <scratch>/tools/lint.py <your files>` and fix everything it reports, or say why a line is right. Write the file with the Write tool in one go. Helper scripts go in
`<scratch>/w/<slug>/`. Never build Jekyll, run i18n.py or the stamp script, use git, or touch files you were not given. Report English-side errors, don't fix them.

Reply in under 120 words: path, final `seo.title` with its length, sentences you left out, doubts, English-side errors.
