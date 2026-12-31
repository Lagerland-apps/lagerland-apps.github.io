---
lang: ja
layout: journal
slug: app-store-commission-in-japan
permalink: /ja/journal/app-store-commission-in-japan/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "App Storeの手数料は何%？日本のアプリ課金の料率と15%の条件"
seo:
  title: "App Storeの手数料は何%？日本の料率"
  description: "日本で配信するiOSアプリのApp Store手数料は、アプリ内課金で標準26%、Small Business Programなら15%。外部決済の料率と申請方法も示します。"
  keywords:
    - app store 手数料
    - app store 手数料 15%
    - app store small business program
    - app store small business program 申請方法
    - app store 決済 手数料
    - app store サブスク 手数料
    - スマホ新法 アプリストア 手数料
lede: "日本では2025年12月にアプリ内課金の手数料の仕組みが変わり、外部の決済も選べるようになりました。売り方ごとに何%かかるか、どうすれば15%になるかがわかります。"
quick_answer: "日本で配信するiOSアプリのApp Store手数料は、Appleアプリ内購入でデジタル商品を売る場合、標準で合計26%（App Storeの手数料21%と決済処理の手数料5%）です。Small Business Programの参加者と、1年を超えた自動更新サブスクは10%と5%で合計15%になります。アプリ内の代替決済は21%か10%、Webサイトへのリンクは15%か10%です。"
excerpt: "日本のiOSアプリの手数料を支払い方法別の表にまとめ、Small Business Programの条件と申請手順も示します。"
faq:
  - q: "App Storeの手数料は何%ですか？"
    a: "日本で配信するiOSアプリでは、Appleアプリ内購入の場合、App Storeの手数料21%と決済処理の手数料5%を足した26%が標準です。Small Business Programなどの参加者と、1年を超えた自動更新サブスクリプションは、10%と5%で合計15%になります。"
  - q: "Small Business Programの申請方法は？"
    a: "Apple Developer ProgramのAccount Holderが、App Store Connectで最新の有料アプリケーション契約に同意し、関連するデベロッパアカウントがあればすべて提示して登録します。料率が変わるのは、承認された会計月の末日から15日後です。"
  - q: "サブスクの手数料は2年目から下がりますか？"
    a: "はい。日本で配信するiOSアプリでは、自動更新サブスクリプションの有料期間が1年を超えると、App Storeの手数料が21%から10%に下がります。Appleアプリ内購入なら、決済処理の手数料5%を加えて15%です。"
  - q: "外部決済にすれば手数料はかかりませんか？"
    a: "かかります。アプリ内で代替決済を使うと、App Storeの手数料が標準21%、減額の対象なら10%です。アプリのリンクからWebサイトに誘導して売る場合は、リンクをタップしてから7日以内の販売に、標準15%、減額の対象なら10%のストアサービス手数料がかかります。"
  - q: "スマホ新法でいつから変わりましたか？"
    a: "Appleは2025年12月17日に日本向けの変更を発表し、スマホ新法は翌18日に全面施行されました。iOS 26.2から、代替アプリマーケットプレイスと代替の決済オプションが使えます。Apple Developer Programの現行メンバーは、更新された使用許諾契約に2026年3月17日までに同意する必要がありました。"
mentioned_apps:
  - appmeta-pulse
read_time: "約6分で読めます"
---

日本で配信するiOSアプリでAppleアプリ内購入を使うと、手数料は標準で26%です。内訳は[App Storeの手数料21%と決済処理の手数料5%](https://developer.apple.com/jp/support/app-distribution-in-japan/)で、Small Business Programの参加者や1年を超えた自動更新サブスクリプションなら、10%と5%の合計15%になります。

## 支払い方法ごとの手数料

| ユーザーの支払い方 | 手数料の名前 | 標準 | 減額の対象 |
|---|---|---|---|
| Appleアプリ内購入 | App Storeの手数料＋決済処理の手数料 | 21%＋5%＝26% | 10%＋5%＝15% |
| アプリ内の代替決済 | App Storeの手数料 | 21% | 10% |
| アプリのリンクからWebサイトで購入（タップから7日以内） | ストアサービス手数料 | 15% | 10% |
| 代替アプリマーケットプレイスで配信したアプリでの販売 | コアテクノロジー手数料 | 5% | 区分なし（5%） |

減額の対象は、Small Business Program、Mini Apps Partner Program、Video Partner Programの参加者の取引と、有料期間が1年を超えた自動更新サブスクリプションです。料率はユーザーが支払う価格に掛かり、税額はApple Developer Programの使用許諾契約に従って計算されます（[決済オプションの説明](https://developer.apple.com/jp/support/payment-options-on-the-app-store-in-japan/)）。デジタル商品やサービスを売らないアプリには、手数料はかかりません。

代替決済とWebサイトでの販売では、税の徴収と納付も開発者の責任です。決済会社を使えば、その費用もこの料率とは別にかかります。

## 売上1,000円にかかる手数料の計算例

税を考えない単純計算では、1,000円の販売にかかる手数料と残る額は次のとおりです。

| 支払い方と区分 | 計算 | 手数料 | 残る額 |
|---|---|---|---|
| Appleアプリ内購入、標準 | 1,000円×26% | 260円 | 740円 |
| Appleアプリ内購入、減額 | 1,000円×15% | 150円 | 850円 |
| アプリ内の代替決済、標準 | 1,000円×21% | 210円 | 790円 |
| アプリ内の代替決済、減額 | 1,000円×10% | 100円 | 900円 |
| Webサイトへのリンク、標準 | 1,000円×15% | 150円 | 850円 |
| Webサイトへのリンク、減額 | 1,000円×10% | 100円 | 900円 |

標準の料率どうしなら、アプリ内の代替決済のほうが50円多く残ります。ただし、決済会社の費用が50円を超えると、Appleアプリ内購入より手取りは少なくなります。

この料率は、日本で配信するiOSアプリだけのものです。Appleの[自動更新サブスクリプションの基本条件](https://developer.apple.com/jp/app-store/subscriptions/)では、開発者が受け取るのは最初の1年が価格の70%、その後は85%から税額を引いた額です。月ごとの収益に直す式は[MRRの計算方法](/ja/journal/how-to-calculate-mrr-for-app-store-subscriptions/)にあります。

## Small Business Programの条件と15%

[App Store Small Business Program](https://developer.apple.com/jp/app-store/small-business-program/)は、有料アプリとAppleアプリ内購入の手数料率を15%に下げる制度です。対象は次のとおりです。

- App Storeに新しく参加する開発者
- 前の暦年の全アプリの収益が合計100万米ドル以内で、今年もまだ100万米ドルを超えていない開発者

収益は、Appleの手数料と特定の税額、調整額を除いた純売上で数えます。持ち分の50%以上を持つ別のアカウントなど、関連するデベロッパアカウントがあれば合算します。年の途中で100万米ドルを超えると、その後の売上は標準の料率です。収益が100万米ドルを下回った年があれば、その翌年からまた15%の対象になります。

### 申請方法

1. Apple Developer ProgramのAccount Holderになります。
2. App Store Connectで最新の有料アプリケーション契約（使用許諾契約の添付資料2）を確認し、同意します。
3. 関連するデベロッパアカウントがあれば、すべて提示します。
4. [プログラムのページ](https://developer.apple.com/jp/app-store/small-business-program/)から登録します。

料率が変わるのは、登録が承認された会計月の末日から15日後です。

## スマホ新法と外部決済のルール

[スマートフォンソフトウェア競争促進法](https://laws.e-gov.go.jp/law/506AC0000000058)（いわゆるスマホ新法）は、2025年12月18日に全面施行されました。第8条は、公正取引委員会の指定を受けたアプリストアの事業者に対し、アプリ事業者がほかの決済を使うことや、同じ商品をWebサイトで売ることを妨げないよう定めています。セキュリティの確保などに必要な場合の例外もあります。

Appleは前日の12月17日に[日本向けの変更を発表](https://www.apple.com/jp/newsroom/2025/12/apple-announces-changes-to-ios-in-japan/)し、iOS 26.2から代替アプリマーケットプレイスと代替の決済オプションを始めました。上の料率は、更新されたApple Developer Program使用許諾契約に同意したアカウントに適用されます。現行メンバーの同意期限は2026年3月17日でした。

代替決済やWebサイトへの誘導には、[開発者側の条件](https://developer.apple.com/jp/support/payment-options-on-the-app-store-in-japan/)があります。

- StoreKit External Purchases or Offersのエンタイトルメントをアプリに含めます。
- 代替決済を示す画面には、Appleアプリ内購入も同じくらい目立つ選択肢として並べます。
- 購入の前に、取引の相手がAppleではなく開発者になることを開示シートで知らせます。
- 取引をすべて記録し、暦月の末日から15日以内にAppleへ報告します。手数料の請求書は毎月届き、受領から30日以内に支払います。
- 返金や請求の問い合わせは自分で受けます。こうした取引は、Appleの「問題を報告する」や「ファミリー共有」には反映されません。
- 「子ども向け」カテゴリのアプリと13歳未満のユーザーには、Webサイトでの購入を案内できません。18歳未満のユーザーに代替決済を見せる前には、ペアレンタルゲートが必要です。

法律や税務の助言ではありません。契約と申告の判断は、最新の条件を読んだうえで、必要なら専門家に相談してください。

## 売上と収益をAppMeta Pulseで見る

当スタジオのアプリ[AppMeta Pulse](/ja/apps/appmeta-pulse/)は、Appleの日次の売上レポートを読み、「金額を表示」の設定で、売上（手数料を引く前）と収益（Appleの手数料と、Appleが徴収する税を引いた額）を切り替えます。料率を自分で掛けなくても、手数料を引いた後の額を国別、アプリ別に追えます。代替決済の手数料の計算や、Small Business Programの申し込みはできません。公式アプリとの違いは[App Store Connectアプリの比較](/ja/alternatives/app-store-connect-app/)をご覧ください。

## 出典

2026年12月24日に確認。

- [Apple Developer：日本におけるiOSの変更](https://developer.apple.com/jp/support/app-distribution-in-japan/)
- [Apple Developer：日本のApp Storeにおける決済オプション](https://developer.apple.com/jp/support/payment-options-on-the-app-store-in-japan/)
- [Apple Developer：App Store Small Business Program](https://developer.apple.com/jp/app-store/small-business-program/)
- [Apple Developer：自動更新サブスクリプション](https://developer.apple.com/jp/app-store/subscriptions/)
- [Apple：日本でのiOSにおける変更を発表](https://www.apple.com/jp/newsroom/2025/12/apple-announces-changes-to-ios-in-japan/)
- [e-Gov法令検索：スマートフォンにおいて利用される特定ソフトウェアに係る競争の促進に関する法律](https://laws.e-gov.go.jp/law/506AC0000000058)
