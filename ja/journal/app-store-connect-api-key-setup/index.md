---
lang: ja
layout: journal
slug: app-store-connect-api-key-setup
ref: /journal/app-store-connect-api-key-setup/
permalink: /ja/journal/app-store-connect-api-key-setup/
translated_from: 2026-10-29
last_updated: 2026-12-24
date: 2026-12-24
title: "App Store Connect APIキーの作り方：権限の選び方と.p8の保存"
seo:
  title: "App Store Connect APIキー：作り方と権限"
  description: "App Store Connect APIキーは「ユーザとアクセス」の「統合」で作ります。チームキーと個人キーの違い、権限の選び方、1回だけの.p8ダウンロードを説明します。"
  keywords:
    - "app store connect api キー"
    - "app store connect api p8"
    - "app store connect api 使い方"
    - "app store connect api 権限"
    - "app store connect api key"
    - "app store connect issuer id"
    - "app store connect p8 key"
lede: "Issuer ID、Key ID、.p8ファイルは数分でそろいます。つまずきやすいのはキーの種類と役割の選び方で、.p8をダウンロードできる機会は1回だけです。"
quick_answer: "App Store Connect APIキーは、最初にAccount HolderがAPIへのアクセス権をリクエストし、その後Account HolderかAdminが「ユーザとアクセス」の「統合」＞「App Store Connect API」で生成します。役割を選んで作成したら、.p8の秘密鍵をすぐダウンロードしてください。機会は1回だけで、Appleは控えを持ちません。"
excerpt: "APIアクセスの申請から、チームキーと個人キー、役割の選び方、.p8の保管と無効化、JWTの中身まで。"
faq:
  - q: "App Store Connect APIキーはどうやって作りますか？"
    a: "Account HolderかAdminでサインインし、「ユーザとアクセス」の「統合」を開いて「App Store Connect API」の「Team Keys」（チームキー）を選びます。「APIキーを生成」（すでにキーがあるときは＋ボタン）をクリックし、名前を入れて「アクセス」で役割を選び、生成します。続けて.p8をダウンロードし、ページ上部のIssuer IDとキーの行のKey IDをコピーします。初回は、Account Holderがアクセス権をリクエストして利用規約に同意する必要があります。"
  - q: "チームキーと個人キーの違いは何ですか？"
    a: "チームキーはアカウント内のすべてのアプリが対象で、作成時に選んだ役割の権限を持ち、トークンにはIssuer IDを使います。個人キーは作成した人のアクセス権と役割を引き継ぎ、トークンにIssuer IDの代わりにsub: userを使います。プロビジョニングのエンドポイント、Sales and Finance、notaryToolには使えません。有効な個人キーは1人につき1つです。"
  - q: "Issuer IDとKey IDはどこで確認できますか？"
    a: "どちらも「ユーザとアクセス」＞「統合」＞「App Store Connect API」にあります。Issuer IDはページの上のほうにコピーボタンと一緒に表示され、チームのキーすべてで共通です。Key IDは有効なキーの横に表示され、カーソルを合わせると「Copy Key ID」が出ます。個人キーのKey IDは、自分のプロフィールの「Individual API Key」で確認します。"
  - q: ".p8ファイルをなくしたらどうすればいいですか？"
    a: "新しいキーを生成して、古いキーを無効化してください。秘密鍵のダウンロードは1回だけで、その後はダウンロードのリンクが消えます。Appleは控えを保存していないので、再ダウンロードする方法はありません。"
  - q: "APIキーにはどの役割を選べばいいですか？"
    a: "そのツールの作業に足りる、いちばん小さい役割です。役割は後から変えられないので、生成する前に決めます。App Managerはバージョンの作成、App Storeの情報の編集、アプリの提出などができますが、カスタマーレビューへの返信と売上とトレンドの閲覧はできません。FinanceとSalesは売上のレポートを読めますが（Salesは「Access to Reports」の権限が必要）、メタデータは編集できません。Adminはすべてできる代わりに、ユーザーの作成と削除までできてしまいます。"
  - q: "App Store Connect APIのトークンはどのくらい有効ですか？"
    a: "ほとんどのリクエストでは最長20分です。expからiatを引いた有効期間がこれを超えると、Appleはトークンを拒否します。例外は、長期間のトークンを認める一部のリソースです。scopeをGETのリクエストだけに絞れば、最長6か月まで受け付けます。トークンはリクエストのたびに作らず、期限が切れるまで使い回せます。"
mentioned_apps:
  - appmeta
read_time: "約9分で読めます"
---

App Store Connect APIキーは公開鍵と秘密鍵の組です。公開鍵はAppleが保管し、秘密鍵の.p8ファイルを自分でダウンロードして、APIリクエストごとに付ける有効期間の短いトークンに署名します。App Store Connectに接続するツールが求めるのは、次の4つです。

## App Store Connect APIの接続に必要なもの

| 項目 | 内容 | 確認場所 |
|---|---|---|
| Issuer ID | チームを識別するUUID。チームキーならすべて共通 | 「ユーザとアクセス」＞「統合」＞「App Store Connect API」の上部（コピーボタンあり） |
| Key ID | キー1つを示す短いID。例：2X9R4HXF34 | 有効なキーの一覧の各行。カーソルを合わせると「Copy Key ID」 |
| 秘密鍵（.p8） | 鍵の組の秘密側。小さなテキストファイル | 「Download API Key」のリンク。ダウンロードは1回だけ |
| 役割 | キーにできることの範囲 | 生成時に「アクセス」で選択。後から変更不可 |

.p8ファイルは、`-----BEGIN PRIVATE KEY-----`で始まるPEM形式のテキストです。ツールに形式が違うと言われ、ファイルに`BEGIN EC PRIVATE KEY`と書かれているなら、App Store Connectからダウンロードした鍵とは別の、OpenSSLで作った鍵かもしれません。

## チームキーと個人キーの違い

キーは2種類あります。種類を選び間違えると、設定の手順を間違えたときよりも後で困ります。

| | チームキー | 個人キー |
|---|---|---|
| 作れる人 | Account HolderかAdmin | Account Holder、Admin、App Manager、Customer Support、Developer、Marketing。Adminが権限を外した場合を除き、自分のプロフィールから |
| アクセス範囲 | アカウント内の全アプリ。役割を指定。アプリ単位の制限は不可 | 作成した人のアプリと役割 |
| 使えないもの | 役割で許可されないものだけ | プロビジョニングのエンドポイント、Sales and Finance、notaryTool |
| 数 | 複数作成できる | 1人につき有効なものは1つ |
| トークン | `iss`にIssuer ID | `sub`に`user`。`iss`はなし |

出どころはAppleの[Creating API Keys for App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi/creating-api-keys-for-app-store-connect-api){: hreflang="en"}（英語）と、[App Store Connect APIのヘルプ](https://developer.apple.com/jp/help/app-store-connect/get-started/app-store-connect-api/)です。

CI、メタデータの編集ツール、売上のダッシュボードのように、アカウント全体を扱うものにはチームキーを使います。個人キーは、ある1人に見える範囲だけをスクリプトに触らせたいときに向いています。個人キーはSales and Financeを読めないため、売上系のツールには使えません。

## チームキーの作り方（手順）

1. **アクセス権をリクエストする（初回だけ）**。Account Holderが「ユーザとアクセス」＞「統合」を開き、「Request Access」（アクセス権のリクエスト）をクリックして、利用規約に同意し「提出」します。リクエストは個別に審査されます。
2. **チームキーを開く**。「App Store Connect API」ページで「Team Keys」（チームキー）を選びます。
3. **生成する**。「APIキーを生成」をクリックします。有効なキーがすでにあれば、＋ボタンです。
4. **名前を付ける**。名前は自分の参照用です。使うツールやMacの名前にしておくと、後で無効化したときに何が止まるかわかります。
5. **役割を選ぶ**。「アクセス」で選びます。生成後は名前もアクセスレベルも編集できないので、変えたいときはキーを無効化して作り直します。
6. **生成する**。続けて新しいキーの横の「Download API Key」で.p8を保存します。ページを離れる前に済ませてください。
7. **Issuer IDとKey IDを控える**。ファイルと一緒にツールに入力します。

個人キーはもっと短い手順です。右上の名前をクリックして「プロフィールを編集」を選び、「Individual API Key」の「Generate Key」（キーを生成）をクリックして、ダウンロードします。

## APIキーの権限（役割）の選び方

キーの役割は、チームメンバーに割り当てる役割と同じです。下の表はAppleの[役割の権限一覧](https://developer.apple.com/jp/help/account/access/roles/)から、APIツールがよく行う作業に絞ったものです。

| 役割 | App Storeの詳細情報の編集 | バージョンの作成・アプリの提出 | レビューへの返信 | 売上とトレンドのレポート |
|---|---|---|---|---|
| Admin | 可 | 可 | 可 | 可 |
| App Manager | 可 | 可 | 不可 | 不可 |
| Marketing | 可 | バージョンの作成のみ | 不可 | 不可 |
| Customer Support | 可 | 不可 | 可 | 不可 |
| Developer | 不可 | 不可 | 不可 | 不可 |
| Sales | 不可 | 不可 | 不可 | 可（「Access to Reports」の権限が必要） |
| Finance | 不可 | 不可 | 不可 | 可 |

作業に足りる中でいちばん小さい役割を選びます。スクリーンショットやメタデータの編集ツールならApp Manager、売上のダッシュボードならFinanceかSalesです。Salesは売上とトレンドの画面を見られますが、レポートには「ユーザとアクセス」で付与する「Access to Reports」（レポートへのアクセス権）が必要だと、権限一覧の注記にあります。メタデータの編集、レビューへの返信、売上の閲覧をまとめて行うツールにはAdminが必要です。ただし、Adminのキーはユーザーの作成と削除もできます。このファイルをダウンロードフォルダに置いたままにしないでください。

## .p8ファイルの保管場所

秘密鍵はパスワードと同じ扱いにします。共有せず、コードのリポジトリにもクライアント側のコードにも入れません。紛失や漏えいのおそれがあれば、すぐに無効化してください。Appleは控えを持たないので、ダウンロードしたファイルが唯一のものです。

保管先はパスワードマネージャ、macOSのキーチェーン、CIサービスのシークレット機能が現実的です。ダウンロードフォルダに残ったコピーは削除します。チームキーは複数作れるので、ツールごとに1本にしておくと、1本を無効化してもほかのツールは動き続けます。

## APIキーの無効化

無効化はすぐに効き、元に戻せません。無効化したキーは、「無効化済み」の欄に30日間表示されます（Appleの[Revoking API Keys](https://developer.apple.com/documentation/appstoreconnectapi/revoking-api-keys){: hreflang="en"}（英語））。

- チームキー：Account HolderかAdminが「ユーザとアクセス」＞「統合」＞「App Store Connect API」で「Team Keys」を開き、「編集」をクリックしてキーを選び、「キーを無効化」して確認します。
- ほかの人の個人キー：同じ画面の「Individual Keys」（個々のキー）で、Account HolderかAdminが操作します。
- 自分の個人キー：「プロフィールを編集」の「Individual API Key」で「無効化」をクリックします。

ファイルを入れたノートPCをなくしたとき、コピーを持つ人がチームを離れたとき、使っていたツールをやめたときは、キーを無効化します。

## JWT（トークン）の中身

APIには.p8ファイルそのものは送られません。ツールが手元のマシンでJSON Web Token（[RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html){: hreflang="en"}（英語））を作り、署名してリクエストに付けます。ヘッダーにはES256で署名していることとKey ID（`kid`）を、ペイロードにはIssuer ID（`iss`）、発行時刻（`iat`）、有効期限（`exp`）、対象（`aud`、値は`appstoreconnect-v1`）を入れます。許可するリクエストを`scope`で絞ることもできます。Appleは保管している公開鍵で署名を確かめるため、署名が正しければ、秘密鍵の持ち主が送ったリクエストだとわかります。ほとんどのリクエストで有効期間が20分を超えるトークンは拒否され、期限内の使い回しが勧められています（[Generating Tokens for API Requests](https://developer.apple.com/documentation/appstoreconnectapi/generating-tokens-for-api-requests){: hreflang="en"}（英語））。

```
Header:  { "alg": "ES256", "kid": "2X9R4HXF34", "typ": "JWT" }
Payload: { "iss": "57246542-96fe-1a63-e053-0824d011072a",
           "iat": 1528407600, "exp": 1528408800,
           "aud": "appstoreconnect-v1" }
```

これはApple自身のサンプル値です。`exp`は`iat`の1,200秒後で、上限の20分ちょうどです。

## よくあるエラー（401・403・429）

| 返ってくる番号 | 意味 | 見直すところ |
|---|---|---|
| 401 `NOT_AUTHORIZED` | 認証情報がないか、正しくない | Issuer IDとKey IDの組み合わせ、`kid`と署名に使った鍵の一致、20分以内の有効期間、パソコンの時計のずれ |
| 403 Forbidden | リクエストが許可されていない | 無効化されたキー、トークンの形式、キーの役割 |
| 429 Too Many Requests | キーのレート制限を超えた | 時間を置いて再試行し、リクエストの間隔を空ける |

403と429の意味は、Appleの[ステータスコード一覧](https://developer.apple.com/documentation/appstoreconnectapi/about-the-http-status-code){: hreflang="en"}（英語）にあります。401は一覧に載っていませんが、認証情報を付けずにAPIを呼ぶと、実際に401と`NOT_AUTHORIZED`が返り、署名と有効期限を確かめるよう促されます（2026年12月24日に確認）。一部のリクエストだけ失敗するなら、原因はたいていキーの役割です。

## AppMetaでのキーの使い方

[AppMeta](/ja/apps/appmeta/)は、当スタジオのアプリで、App Store Connect用のMacアプリです。チームキーを使い、Issuer ID、Key ID、.p8ファイルを入力します。Issuer IDのない個人キーは使えません。「接続を検証」で保存前にキーを試せるので、IDの取り違えや無効化されたキーは設定画面でエラーになります。3つともそのMac専用の項目としてキーチェーンに保存され、iCloudには同期されません。トークンの署名はMac上で行い、.p8はMacの外に出ません。AppMetaのサーバーを経由することもありません。

[キーワード欄](/ja/journal/app-store-keyword-field-100-characters/)を含む全ロケールのメタデータ編集と、バージョンの作成・提出はApp Managerでまかなえます。レビューへの返信と売上の画面は役割の追加が必要で、キーが1本ならAdminになります。売上用のキーを分けたい場合は、[AppMeta PulseのAPIアクセスのページ](/apps/appmeta-pulse/api-access/){: hreflang="en"}（英語）に、Pulseが呼ぶエンドポイントと必要な役割を載せています。

## 出典

2026年12月24日に確認。

- [Creating API Keys for App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi/creating-api-keys-for-app-store-connect-api){: hreflang="en"}（英語）
- [App Store Connect API（App Store Connectヘルプ）](https://developer.apple.com/jp/help/app-store-connect/get-started/app-store-connect-api/)
- [役割の権限（Apple Developer Programにおける役割）](https://developer.apple.com/jp/help/account/access/roles/)
- [Revoking API Keys](https://developer.apple.com/documentation/appstoreconnectapi/revoking-api-keys){: hreflang="en"}（英語）
- [Generating Tokens for API Requests](https://developer.apple.com/documentation/appstoreconnectapi/generating-tokens-for-api-requests){: hreflang="en"}（英語）
- [About the HTTP status code](https://developer.apple.com/documentation/appstoreconnectapi/about-the-http-status-code){: hreflang="en"}（英語）
