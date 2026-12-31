---
lang: ja
layout: journal
slug: how-to-calculate-mrr-for-app-store-subscriptions
ref: /journal/how-to-calculate-mrr-for-app-store-subscriptions/
permalink: /ja/journal/how-to-calculate-mrr-for-app-store-subscriptions/
translated_from: 2026-11-13
last_updated: 2026-12-24
date: 2026-12-24
title: "MRRの計算方法：App Storeのサブスクを月次収益に直す式"
seo:
  title: "MRRの計算方法｜App Storeサブスク版"
  description: "MRRの計算は、行ごとに収益×通常価格の有効サブスク数÷期間（月数）を足すだけです。Appleのサブスクリプションレポートで使う列と注意点を示します。"
  keywords:
    - mrr 計算
    - mrr 計算式
    - mrr 計算方法
    - arr mrr 違い
    - mrr と arr の違い
    - チャーンレート 計算
lede: "App Store ConnectのアナリティクスにはMRRが表示されますが、Appleは詳しい算出方法を公開していません。日次のサブスクリプションレポートがあれば自分で計算でき、ツールごとに数字がずれる原因も、たいてい4つの判断のどれかに絞れます。"
quick_answer: "MRRの計算は、App Store Connectの日次「サブスクリプション」レポートの行ごとに、Developer Proceeds×Active Standard Price Subscriptions÷期間の月数を求めて合計します。月額は1、年額は12、7日間は約0.23で割ります。収益の通貨が複数あれば、通貨ごとに合計してから換算します。無料トライアルは含めません。"
excerpt: "Appleの日次レポートからMRRを自分で計算する式と、数字がずれる4つの原因を整理しました。"
faq:
  - q: "App StoreのサブスクのMRRはどう計算しますか？"
    a: "App Store Connectの日次の「サブスクリプション」レポートを使います。行ごとにDeveloper ProceedsとActive Standard Price Subscriptionsを掛け、期間の月数で割ります。月額は1、3か月は3、6か月は6、年額は12、7日間は約0.23（7÷30.4375）です。収益の通貨ごとに合計し、1つの通貨に換算して足すと、その日のMRRになります。"
  - q: "MRRは、顧客が払う価格と受け取る収益のどちらで計算しますか？"
    a: "受け取る額を知りたいならDeveloper Proceeds（収益）です。Customer Priceは購入者が支払った額で、Appleの手数料や、多くのストアでは税が含まれます。Appleの基本的な条件では、サブスクリプションの最初の1年は価格の70%、その後は85%から税額を引いた額を受け取り、Small Business Programの参加者は最初から85%です。日本で配信するiOSアプリは2025年12月に条件が変わり、Appleアプリ内購入の標準の手数料は合計26%になりました（1年を超えた更新とSmall Business Programは合計15%）。価格でMRRを作ると、手数料と税の分だけ大きく出ます。"
  - q: "無料トライアルはMRRに含めますか？"
    a: "含めません。トライアル中の登録者はまだ何も支払っていないので、収益ではなく見込みです。サブスクリプションレポートはトライアルを別の列で数え、Active Standard Price Subscriptionsの列は無料トライアル、お試しオファー、サブスクリプションオファー、マーケティングオプトインを除いています。この列だけを使えば、通常価格で払っている登録者だけの控えめなMRRになります。"
  - q: "MRRが先月の収益と合わないのはなぜですか？"
    a: "測っているものが違うためです。売上レポートは年額の更新を更新した日に全額計上しますが、MRRは12か月に分けます。更新が多い月は収益がMRRを大きく上回り、少ない月は下回ります。収益には買い切りの購入、有料アプリの販売、返金も含まれ、これらはMRRに入りません。「売上とトレンド」の数字は翌日に出る速報値で、確定額は「支払と財務報告」にあります。"
  - q: "App Store ConnectにはMRRが表示されますか？"
    a: "はい、アナリティクスに表示されます。AppleがWWDC25で紹介したサブスクリプションのダッシュボードには、有効なプラン、有料プラン、月次経常収益が並びます。Appleの定義は「有効な有料サブスクリプションの収益を月単位にならした額」です。ここでの収益が受取額と価格のどちらか、為替レート、期間のならし方は公開されていないので、レポートから計算した値と一致しないことがあります。"
  - q: "サブスクリプションレポートはいつ取得できますか？"
    a: "サブスクリプションレポートを含む日次の「売上とトレンド」レポートは翌日に利用できるようになり、1日は太平洋時間の午前0時から午後11時59分までです。サブスクリプションレポートが出る条件は、お試し価格を含め、自動更新サブスクリプションが1件以上売れていることです。日次レポートは、入手できるようになってから1年間保存されます。"
  - q: "AppMeta PulseはMRRをどう計算しますか？"
    a: "AppMeta Pulseは、自分のキーを使ってApp Store Connect APIから日次のサブスクリプションレポートを取得します。行ごとにDeveloper ProceedsとActive Standard Price Subscriptionsを掛けて期間の月数で割り、欧州中央銀行の月平均レートで表示通貨に換算します。そのため換算後の合計は概算です。トライアルは別に数え、MRRには含めません。"
mentioned_apps:
  - appmeta-pulse
read_time: "約8分で読めます"
---

App Storeでサブスクリプションを売るアプリのMRR（月次経常収益）は、有効な有料サブスクリプションが1か月あたりいくら稼ぐかを、どのプランも月単位にそろえて表した額です。材料はApp Store Connectの日次「[サブスクリプションレポート](https://developer.apple.com/jp/help/app-store-connect/reference/reporting/subscription-report)」にそろっています。行ごとの式は次のとおりです。

**MRR＝Developer Proceeds×Active Standard Price Subscriptions÷期間の月数**

行を足し、通貨が違うものは換算してから合計すると、その日のMRRになります。

## MRRの計算に使うレポートの列

レポートは日次のみで、「売上とトレンド」か、App Store Connect APIの[`salesReports`](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-salesreports){: hreflang="en"}（英語）から取得します。1つのサブスクリプションは、国、価格、収益率などで分かれて何行にもなります。MRRを左右する列は次のとおりです。

| 列 | 内容 | MRRでの役割 |
|---|---|---|
| Standard Subscription Duration | 期間：7 Days、1 Month、2 Months、3 Months、6 Months、1 Year | 割る数 |
| Developer Proceeds | その行のサブスク1件あたりの収益 | 1件あたりの金額 |
| Proceeds Currency | 収益の通貨 | 換算前に通貨ごとに合計 |
| Proceeds Reason | 1年以上続いた更新で、受取率が基本の70%から85%に上がった行はRate After One Year | 作業は不要（収益の額に反映済み） |
| Active Standard Price Subscriptions | 有効な有料サブスク数（無料トライアル、サブスクリプションオファー、お試しオファー、マーケティングオプトインを除く） | 掛ける数 |
| Active Free Trial Introductory Offer Subscriptions | 無料トライアル中のお試しオファー | 除外（まだ収益がない） |
| Active Pay Up Front / Pay as You Go Introductory Offer Subscriptions | 割引価格のお試しオファー | 通常価格のMRRからは除外 |
| Billing Retry、Grace Period | 支払いの問題を解決中のサブスク | 除外 |
| Subscribers | ファミリー共有の家族を含む利用者数（その行のサブスクが4件以上の場合のみ） | 掛ける数にしない（有料の件数ではなく人数） |

## 期間ごとの月数の計算式

| 期間 | 行の値を割る数 | 言い換え |
|---|---|---|
| 7 Days | 0.23（7÷30.4375） | 約4.35倍 |
| 1 Month | 1 | そのまま |
| 2 Months | 2 | 半分 |
| 3 Months | 3 | 3分の1 |
| 6 Months | 6 | 6分の1 |
| 1 Year | 12 | 12分の1 |

30.4375は平均的な1か月の日数（365.25÷12）です。1か月を4週間とすると、週額プランは約8%少なく出ます。

## MRRの計算例

月額と年額があるアプリの、ある1日分の架空の数字です。金額はドルです。

| 行 | 期間 | Developer Proceeds | 有効サブスク数（通常価格） | 計算 | MRR |
|---|---|---|---|---|---|
| 月額 | 1 Month | 3.49 | 120 | 3.49×120÷1 | 418.80 |
| 年額（初年度） | 1 Year | 20.99 | 300 | 20.99×300÷12 | 524.75 |
| 年額（Rate After One Year） | 1 Year | 25.49 | 80 | 25.49×80÷12 | 169.93 |
| 年額の無料トライアル（45件） | 1 Year | なし | 0 | 対象外 | 0.00 |
| **合計** | | | | | **1,113.48ドル** |

年額の登録者380人がMRRに占める額は、月額の120人より大きくなります。売上レポートでは、年額の収益は更新日にまとめて現れます。その偏りをならして見せるのがMRRです。

## MRRとARRの違い、チャーンレートの計算

ARRは年単位の経常収益で、[StripeはMRRを12倍する式](https://stripe.com/resources/more/what-is-arr-and-how-do-you-calculate-it){: hreflang="en"}（英語）を示しています。上の例なら1,113.48×12＝13,361.76ドルです。MRRは短期の動き、ARRは長期の計画向けです。

チャーンレート（解約率）は、期間中に失った顧客数を期間の最初の顧客数で割り、100を掛けて求めます（[Stripeの解説](https://stripe.com/resources/more/what-is-an-average-churn-rate-here-is-how-to-figure-it-out){: hreflang="en"}（英語））。最初に1,000人いて50人が解約すれば5%です。ツールによって定義は違うので、比べる前に確認してください。サブスクリプションレポートはその日の件数を示すだけなので、解約の件数は[サブスクリプションのイベント](https://developer.apple.com/jp/help/app-store-connect/reference/reporting/subscription-events/)のレポート（Cancelなど）から取ります。

## ツールごとのMRRがずれる4つの原因

どのツールのMRRでも、比べる前に次の4つの扱いを書き出してください。

### 1. 収益か価格か

Customer Priceは購入者が払った額で、手数料や、多くのストアでは税を含みます。Developer Proceedsは自分が受け取る額です。Appleの[サブスクリプションの条件](https://developer.apple.com/jp/app-store/subscriptions/)では、登録者の最初の1年は価格の70%から税額を引いた額、その後は85%を受け取り、[Small Business Program](https://developer.apple.com/jp/app-store/small-business-program/)の参加者は最初から85%です。日本で配信するiOSアプリは2025年12月に条件が変わり、Appleアプリ内購入の手数料は標準で合計26%、1年を超えた更新とSmall Business Programは合計15%です（[日本のApp Storeの手数料](/ja/journal/app-store-commission-in-japan/)）。レポートのDeveloper Proceedsは手数料を引いた後の額なので、式のほうは変わりません。価格でMRRを作ると、手数料と税の分だけ過大になります。売上レポートの金額の列は[App Storeの収益と売上の違い](/journal/app-store-proceeds-vs-sales/){: hreflang="en"}（英語）で整理しています。

### 2. 誰を有料とするか

無料トライアルは見込みです。お試し価格やプロモーションのオファーは判断が分かれます。収入はありますが、一時的な価格だからです。Active Standard Price Subscriptionsだけなら控えめな数字になり、割引のオファーを含めると数字は大きく、不安定になります。

### 3. 通貨

収益の通貨は行によって違うので、通貨ごとに合計してから換算します。Appleの[配信可否のページ](https://developer.apple.com/jp/help/app-store-connect/reference/reporting/sales-and-trends-reports-availability/)によると、「売上とトレンド」の米ドル換算は前月の為替レートのローリング平均に基づきます。別のツールは別のレートを使うので、同じデータでも通貨をまたぐ合計はわずかに違うことがあります。

### 4. 時間

MRRは残高と同じで、ある時点の値です。週や月のMRRを出すときは、日次の値を平均します。30日分を足すと、約30倍の数字になってしまいます。レポートがない日は、ゼロにせず欠測として扱ってください。

## MRRが先月の収益と合わない理由

売上レポートは年額の更新を更新日に全額計上し、MRRは12か月に分けます。年額の更新が集中した月は収益がMRRを大きく上回り、翌月は下回ります。買い切りの購入、有料アプリの販売、返金は収益には入りますが、MRRには入りません。

確定度も違います。「売上とトレンド」は翌日に出るデータで、[最終の収益は「支払と財務報告」](https://developer.apple.com/jp/help/app-store-connect/view-sales-and-trends/download-and-view-reports)で確認します。MRRは登録者全体の増減を読む数字です。入金との照合には財務レポートを使ってください。

## App Store ConnectのMRRとの違い

アナリティクスにもMRRはあります。Appleが[WWDC25](https://developer.apple.com/videos/play/wwdc2025/252/){: hreflang="en"}（英語）で紹介したサブスクリプションのダッシュボードには、有効プラン、有料プラン、月次経常収益が並びます。[指標の定義](https://developer.apple.com/help/app-store-connect-analytics/reference/metrics-definitions/){: hreflang="en"}（英語）は「有効な有料サブスクリプションの収益を月単位にならした額」だけで、収益が受取額か価格か、為替レート、期間のならし方は書かれていません。自分の値と違うときは、上の4つを順に見てください。

同じ発表でAppleは、アナリティクスレポートAPIの新しいサブスクリプションレポート2種類（状態のレポートとイベントのレポート）が、従来の「売上とトレンド」のレポートに置き換わると述べています。従来のサブスクリプションレポートはまだAPIで取得でき、新しいレポートに移っても計算式は同じです。

## 日次レポートが届くタイミング

日次の「売上とトレンド」レポートは[翌日に利用可能](https://developer.apple.com/jp/help/app-store-connect/reference/reporting/sales-and-trends-reports-availability/)になり、1日は[太平洋時間の午前0時から午後11時59分まで](https://developer.apple.com/jp/help/app-store-connect/view-sales-and-trends/download-and-view-reports)です。日本時間では午後5時から翌日の午後4時59分まで（夏時間の間は1時間早い）にあたります。レポートは通常、太平洋時間の午前8時、日本時間なら午前1時（夏時間の間は午前0時）までに届きます。サブスクリプションレポートが出るのは、お試し価格を含め、自動更新サブスクリプションが1件以上売れているときです。日次レポートの保存は1年なので、長いMRRの履歴を作るには、届いたファイルを自分で保存しておきます。

## AppMeta PulseでのMRRの計算

当スタジオのアプリ[AppMeta Pulse](/ja/apps/appmeta-pulse/)は、自分で作ったApp Store Connect APIキーで日次のサブスクリプションレポートを取得します。キーはiPhoneのキーチェーンに残り、呼び出すエンドポイントと必要な役割は[APIアクセスのページ](/apps/appmeta-pulse/api-access/){: hreflang="en"}（英語）にあります。行ごとにDeveloper Proceeds×Active Standard Price Subscriptionsを期間の月数で割り、欧州中央銀行の月平均レートで選んだ通貨に換算します。換算したMRRは概算です。トライアルは別に数え、割引のオファーは通常価格の列にないので入りません。取得した日次レポートはiPhoneに保存するので、Appleの1年分より長い履歴になります。

MRRは「ダッシュボード」と「サブスクリプション」の画面（アクティブな登録者、トライアル、月間解約率、「プロダクト別」の表）、「トレンド」、ウィジェットで見られます。MRRの予測はできず、Appleより早くデータを出すこともできません。外出先で数字を見る理由は[売上をiPhoneで見る](/journal/read-only-revenue-on-the-iphone/){: hreflang="en"}（英語）に、ほかのアプリとの違いは[AppStats](/alternatives/appstats/){: hreflang="en"}（英語）、[App Sales](/alternatives/app-sales-store-reports/){: hreflang="en"}（英語）、[Appfigures](/alternatives/appfigures/){: hreflang="en"}（英語）の比較にあります。Macでは、レポートの行をClaudeなどのAIアプリに渡して[この計算を検算させる](/journal/app-store-connect-mcp-server/){: hreflang="en"}（英語）こともできます。
