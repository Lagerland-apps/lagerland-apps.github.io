# Privacy and terms brief: Japanese, writers and reviewers

Legal texts. Read `_i18n/ja-writer-brief.md` and `_i18n/ja.md` first. English source `apps/<slug>/privacy/index.html` (Clippet also `apps/clippet/terms/index.html`), structure from the
`es-mx/` twin only. Output `ja/apps/<slug>/privacy/index.html`.

- Sentence by sentence, exact meaning: every obligation, permission, qualifier ("may", "only", "not", "if", "optional", "on your device", "knowingly"), list item and section, in the same
  order and scope. Nothing added, softened or strengthened. Precision beats style, but every sentence is correct, plain Japanese: split long English sentences where the logic stays intact.
- です・ます. Drop "you"; where the grammar needs a subject: ユーザー. "We" = Lagerland Apps. No legal reference (個人情報保護法, GDPR) the English lacks. No dashes: use 、 or a new sentence.
- `last_updated` and `translated_from` = the ENGLISH policy's `last_updated`. Never `app_name`, `contact_email`, `back_url`. `title: "プライバシーポリシー"`. Goful keeps `sitemap: false`, `noindex: true`.
- `seo.title`: 「<App>のプライバシーポリシー」 (30 or fewer; add nothing). Description 50 to 100 characters, 5 to 7 keywords.
- Run `python3 <scratch>/tools/lint.py <files>` before handing back. No build, map, stamp or git.

## Terms (one per concept, on every page)

| English | Japanese |
|---|---|
| privacy policy / this policy explains | プライバシーポリシー / このポリシーでは、…について説明します |
| what it processes and the choices you have | 取り扱う情報と、ユーザーが選べること |
| personal information, personal data | 個人情報 |
| process (an app or Apple, information) | 取り扱う; "Apple may process limited data" = Appleが限定的なデータを処理することがあります |
| collect, store, keep, share, transmit, upload, delete | 収集、保存、保持、共有、送信、アップロード、削除 |
| on your device / on the device only | デバイス上 / デバイス上だけ |
| third party / third-party SDK | 第三者 / 第三者のSDK |
| analytics / advertising / tracking / attribution / crash reporting | 解析 / 広告 / トラッキング / アトリビューション / クラッシュレポート |
| privacy manifest / tracking domains / Required Reason API | プライバシーマニフェスト / トラッキングドメイン / Required Reason API |
| private iCloud database / iCloud Backup / iCloud Drive | iCloudのプライベートデータベース / iCloudバックアップ / iCloud Drive |
| Apple acts as the storage provider | Appleがストレージの提供者となります |
| does not operate its own servers | 独自のサーバーを運用していません |
| Keychain / iCloud Keychain | キーチェーン / iCloudキーチェーン |
| network request / networking code | 通信 / 通信を行うコード |
| under its own privacy policy | Apple（提供元）のプライバシーポリシーに従って |
| purchase handled entirely by Apple | 購入はすべてAppleが処理します |
| payment details / Apple Account / purchase history | 支払い情報 / Apple Account / 購入履歴 |
| Ask to Buy / Family Sharing / Screen Time | 承認と購入のリクエスト / ファミリー共有 / スクリーンタイム |
| from time to time | 必要に応じて |
| Any changes will be reflected on this page | 変更した場合は、このページに反映します |
| the effective date / "Last updated" date will be updated accordingly | それに合わせて発効日 / 「最終更新日」も更新します |
| published on this page before the version it describes is released | 対象となるバージョンの公開前に、このページに掲載します |
| not directed at children under 13 | 13歳未満の子どもを対象としたものではありません |
| intended for general audiences and is not specifically directed at … | 一般の方に向けたもので、特に13歳未満の子どもを対象としたものではありません |
| we do not knowingly collect personal information from children | 子どもの個人情報を、それと知りながら収集することはありません |
| your data protection authority / lodge a complaint | お住まいの地域のデータ保護機関 / 申し立てをする |
| if you write to us, we use your email only to answer you | メールをいただいた場合、メールアドレスは返信のためだけに使います |

Refund clause, same words everywhere:
- intro: 「<App>の購入についてAppleに返金を申請すると、Appleが判断のために、Lagerland Appsに情報を求めることがあります。購入することで、その購入について次の情報を回答する場合があることに同意したことになります。」
- items: 「購入したものが提供され、アプリ内で使えるようになったかどうか」 / 「購入の前に、アプリの無料版を利用できたかどうか」 / 「Lagerland Appsが返金の承認と却下のどちらを希望するか」
- closing: 「…は送りません。<App>がそのデータをデバイス上に保存していて、Lagerland Appsは持っていないためです。返金するかどうかは、最終的にAppleが決定します。」 (list exactly what the English lists)

Reviewers compare each page with the English sentence by sentence and fix every drift; reply in under 200 words: meaning fixes (before, after), terms standardized, terms a Japanese
lawyer should see, English-side issues.

## Sentences settled in the reviews (2026-12-24, binding for new policies)

| English | Japanese |
|---|---|
| under Apple's own / its own privacy policy (subject Apple) | Appleのプライバシーポリシーに従って (not 自社の, not Apple自身の) |
| or any other personal data (refund closing) | そのほかの個人情報 (not その他の) |
| (and in your own iCloud, if you use iCloud sync) (refund closing) | （iCloud同期を使う場合はユーザー自身のiCloudにも） (自分の could be read as the app) |
| By default, all data is stored locally on your device | 初期設定では、すべてのデータはデバイス上に保存されます |
| securely stored in your personal iCloud account and synced across your devices using Apple's infrastructure | ユーザー個人のiCloudアカウントに安全に保存され、Appleの基盤を使ってデバイス間で同期されます |
| Apple may process limited data as part of services you choose to use, such as A, B | A、Bなど、ユーザーが利用を選んだサービスの一部として、Appleが限定的なデータを処理することがあります |
| never sees your payment details or your Apple Account, and receives only Apple's confirmation of the purchase | <App>が支払い情報やApple Accountを見ることはなく、受け取るのは購入についてのAppleの確認だけです |
| manage them with Ask to Buy, Family Sharing, and Screen Time | 「承認と購入のリクエスト」、ファミリー共有、スクリーンタイムで管理できます |
| If you back up your device to iCloud (or a computer), your data may be included in that backup according to / under your Apple settings | デバイスをiCloud（やコンピュータ）にバックアップする場合、Appleの設定に応じて、<App>のデータがそのバックアップに含まれることがあります |
| because it collects no personal information from anyone, it collects none from children | 誰の個人情報も収集しないため、子どもの個人情報を収集することもありません |
| Any change will be published on this page before the version it describes is released | 変更する場合は、対象となるバージョンの公開前に、このページに掲載します |
| this policy will always describe the version of X currently on the App Store | このポリシーは常に、その時点でApp Storeで公開されている<App>のバージョンについて説明します |
| asks for no permissions (at all) | アクセス許可を一切求めません |
| There is no account to create, no email address to hand over, and no sign-in of any kind | 作成するアカウントも、提供するメールアドレスもなく、どのような形のサインインもありません |
| health, financial, or biometric information | 健康、金融、生体に関する情報 |
| that app or website's own privacy practices apply | そのアプリやウェブサイトのプライバシーの取り扱いが適用されます |
| This policy explains what information X processes, how it is used, and the choices you have | このポリシーでは、<App>がどの情報を取り扱うか、その情報がどう使われるか、ユーザーが何を選べるかについて説明します |
| Privacy is a core part of the app's design | プライバシーは、このアプリの設計の中核をなす要素です |
| health data (generic; the page heading says 健康データ) / health-related data / Apple Health | 健康データ / 健康に関するデータ / Appleのヘルスケア |
| X does not sell, share, or use health data (this data) for advertising (purposes) | <App>が健康データ（このデータ）を販売したり、共有したり、広告の目的で使ったりすることはありません |
| X does not use third-party analytics, advertising, or tracking services | <App>は、第三者の解析、広告、トラッキングのサービスを使いません |
| your own iCloud account / your own private iCloud database (body text) | ユーザー自身のiCloudアカウント / ユーザー自身のiCloudのプライベートデータベース |
| hold / your personal data (GDPR passages) | 個人情報 (never 個人データ) |
| we don't have it / Lagerland Apps has no access to it | Lagerland Appsは持っていないためです / Lagerland Appsはこのデータにアクセスできません |
| Any changes will be reflected on this page, and the effective date ("Last updated" date) will be updated (revised) accordingly | 変更した場合は、このページに反映します。それに合わせて発効日（「最終更新日」）も更新します。 (two sentences) |
| We may update this privacy policy from time to time. | このプライバシーポリシーは、必要に応じて更新することがあります。 |
| X is not directed at children under 13, and we do not knowingly collect … | <App>は、13歳未満の子どもを対象としたものではありません。また、子どもの個人情報を、それと知りながら収集することはありません。 (two sentences, so the app is not the one collecting; no また where the English starts a new sentence) |
| (seo.description) no third-party tracking, no ads, no account — your data stays on your device | 第三者によるトラッキングも、広告も、アカウントもなく、データはデバイス上にとどまります |
| its privacy manifest declares no tracking and no collected data | プライバシーマニフェストでは、トラッキングも収集するデータもないと申告しています |
| never contacts Lagerland Apps | Lagerland Appsに接続することもありません |
| information you choose to enter / provide; documents you choose to attach | ユーザーが選んでアプリに入力した情報 / 選んで提供した情報 / 選んで添付した書類 |
| Apple handles the payment / processes / stores it under its own privacy policy | …は、Appleのプライバシーポリシーに従ってAppleが処理します（取り扱います、保存します） |
| Apple's confirmation of what you own | 購入済みの内容についてのAppleの確認 |
| contains no networking code of its own | アプリ自体には、通信を行うコードも含まれていません |
| keep / keeps (outside the refund clause) | 保持します; store = 保存します; stays on = …にとどまります |
| Game Center achievements | 実績 (the apps' own word) |
| Subscriptions are managed and cancelled in Apple's own settings | サブスクリプションの管理と解約は、Appleの設定で行います |
| (your_rights) You can ask us to delete that correspondence, and you have the right to complain to your data protection authority | そのやり取りの削除を依頼でき、お住まいの地域のデータ保護機関に申し立てをする権利があります |
| the date above will change with it | それに合わせて上の日付も更新します (own sentence) |
| user-generated content | ユーザーが作成するコンテンツ |
| made by Lagerland Apps | Lagerland Appsが開発した |
| privacy manifest declares no tracking, no tracking domains and no collected data | プライバシーマニフェストでは、…のいずれもないと申告しています (申告, not 宣言) |
| website / web search | ウェブサイト / ウェブ検索 (not Web) |
| permission(s) the app asks for | アクセス許可 (not 権限); ask for = 求める |
| X's own private iCloud database after "Apple stores this data under its own privacy policy" | このデータは、Appleのプライバシーポリシーに従ってAppleが保存します |
| we do not sell/share … at all vs "never transmitted" | 送信されることも一切ありません (never = 一切 / 決して, not weakened) |
| If you ask us / email us (rights: access, correction, deletion, copy, restrict, withdraw consent) | 開示、訂正、削除、コピーの提供、利用の制限や停止、同意の撤回 |
| Changes are posted on this page | 変更した場合は、このページに掲載し、… |
