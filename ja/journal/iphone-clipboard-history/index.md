---
lang: ja
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /ja/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-24
date: 2026-12-24
title: "iPhoneのクリップボードはどこ？中身の見方とコピー履歴の残し方"
seo:
  title: "iPhoneのクリップボードはどこ？見方と履歴の残し方"
  description: "iPhoneのクリップボードに残るのは最後のコピー1つだけで、履歴の画面はありません。中身は入力欄で「ペースト」すると分かります。過去のコピーも残したいなら、専用アプリを使います。"
  keywords:
    - iphone クリップボード どこ
    - iphone クリップボード どこで見る
    - クリップボード に コピー どこ iphone
    - クリップボードとは iphone
    - iphone コピー 履歴 どこ
    - iphone コピー 履歴 復元
    - iphone クリップボードはどこにある
lede: "電話番号をコピーしたあとに住所をコピーすると、電話番号は消えてしまいます。iPhoneで過去のコピーをさかのぼれない理由と、それでも履歴を残せる4つの方法が分かります。"
quick_answer: "iPhoneのクリップボードに残るのは最後にコピーしたもの1つだけで、履歴を一覧で見る画面はありません。中身は、入力欄を長押しして「ペースト」をタップすると確かめられます。上書きされたコピーは、アプリが保存していない限り戻せません。履歴を残すには、コピーのたびにクリップボード管理アプリを開くか、共有シートやウィジェットから保存します。"
excerpt: "iPhoneのクリップボードにコピーが1つしか残らない理由と、「ペーストを許可」の設定、履歴を残す4つの方法。"
faq:
  - q: "iPhoneにクリップボードの履歴はありますか？"
    a: "ありません。クリップボードに入るのは一度に1つだけで、新しくコピーすると前の内容は置き換わります。履歴を残すにはクリップボード管理アプリが必要です。iOSはバックグラウンドでの読み取りを許可していないため、iPhoneのアプリが保存できるのは、アプリを開いたときか、アプリに内容を送ったときです。"
  - q: "前にコピーしたものを見るには？"
    a: "見られるのは最後のコピーだけで、入力欄を長押しして「ペースト」を選ぶと中身が分かります。それより前のコピーは、その時点でクリップボード管理アプリが保存していなければ残っていません。あとで使いそうなものは、コピーした直後にアプリを開いて保存しておきます。"
  - q: "「ペーストを許可」の確認が出るのはなぜですか？"
    a: "ほかのアプリでコピーしたものを、アプリが読み取ろうとしたからです。iOS 16から許可を求めるようになりました。自分で「ペースト」やシステムのペーストボタンをタップした場合は出ません。クリップボードを勝手に読まれないようにするための仕組みで、iOS 14から15までは通知が表示されるだけでした。"
  - q: "特定のアプリで確認が出ないようにするには？"
    a: "「設定」でそのアプリのページを開き、「ほかのアプリからペースト」を「許可」にします。選択肢は「確認」「拒否」「許可」の3つです。「許可」にするのは、コピーした内容を任せられるアプリだけにしてください。"
  - q: "クリップボードアプリはバックグラウンドで保存できますか？"
    a: "iPhoneではできません。アプリから離れるとiOSがバックグラウンドに移して停止させるので、ほかのアプリでコピーしたときには動いていません。操作なしでほかのアプリのコピーを読み取ると、通知や確認も出ます。Macのクリップボードアプリなら、バックグラウンドですべてのコピーを保存できます。"
  - q: "iPhoneのコピーをMacに渡すには？"
    a: "Appleのユニバーサルクリップボードを使うと、同じApple Accountでサインインした近くのMacやiPadに、最後のコピーをペーストできます。両方でWi-Fi、Bluetooth、Handoffをオンにし、約10m以内に置きます。渡せるのは1つだけで、残るのもしばらくの間です。あとから別のデバイスで履歴を見たい場合は、Clippetのように自分のiCloudで同期するアプリを使います。"
mentioned_apps:
  - clippet
read_time: "約6分で読めます"
---

iPhoneには、クリップボードの中身を一覧で見る場所がありません。残るのは最後にコピーしたもの1つだけで、入力欄を長押しして「ペースト」をタップすると中身が分かります。次に何かをコピーすると、前の内容は置き換わります。

過去のコピーを残すには、クリップボード管理アプリを使います。ただしiOSには2つの決まりがあり、iPhoneではどのアプリも、閉じている間のコピーを保存できません。

## iPhoneのクリップボードでできること

クリップボードは、コピーしたものを一時的に置いておく場所です。Appleの開発者向け資料には[UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"}（英語）という名前で載っています。

iOS 26に、過去のコピーを並べて見る機能はありません。iOS 27の[テキスト編集のガイド](https://support.apple.com/ja-jp/guide/iphone/iph1a9cae52c/ios)でも、Appleが案内しているのはカット、コピー、ペーストの操作までです。

| 知りたいこと | 答え |
|---|---|
| いくつ保持できる？ | 1つ。新しいコピーで置き換わる |
| 過去のコピーの一覧は？ | なし |
| 中身を確かめる方法は？ | 入力欄で「ペースト」する |
| Macでもペーストできる？ | ユニバーサルクリップボードで可能。約10m以内、短い間だけ |
| ほかのアプリのコピーをアプリが読める？ | iOS 14以降は通知、iOS 16以降は許可の確認が出る（自分でペーストした場合を除く） |
| 閉じているアプリがコピーを保存できる？ | できない |
| Macに履歴はある？ | macOS 26以降のSpotlightにある。macOS 27は最長7日間 |

「クリップボードにコピーしました」と表示されたら、次に何かをコピーする前にペーストしておくと安心です。置き換わったコピーは、アプリが保存していない限り復元できません。反対に、クリップボードの中身を消したいときは、別の文字をコピーすれば上書きされます。

## 1つ目の決まり：離れたアプリは止まる

別のアプリに切り替えると、iOSは元のアプリをバックグラウンドに移し、まもなく停止させます。Appleの[ライフサイクルの資料](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"}（英語）は、バックグラウンドのアプリに対し、処理をできるだけ減らし、できれば何もしないよう求めています。停止中のアプリはコードを実行しないので、Safariやメールで何かをコピーしても気づけません。

バックグラウンドで動き続けられるのは、音声の再生やナビの位置情報など、[決められた目的](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"}（英語）がある場合だけです。クリップボードの監視はそこに含まれず、どんな作りのアプリでも、閉じている間のコピーは拾えません。

## 2つ目の決まり：ほかのアプリのコピーを読むには許可がいる

クリップボードには、パスワードや住所、送る前のメッセージなど、人に見られたくないものがよく入ります。Appleは2段階で読み取りを制限しました。

- **iOS 14**：ペーストの操作をしていないのに、アプリがほかのアプリのコピーを読み取ると、通知が出る。[UIPasteboardの資料](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"}（英語）では、システムが用意したボタンのタップやCommand＋Vが、本人の意思による操作とみなされる
- **iOS 16**：アプリが自分からペーストしようとすると、先に許可を求める確認が出る。[UIPasteControlの資料](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"}（英語）にあるシステムのペーストボタンを使えば、確認なしでペーストできる

この確認が「ペーストを許可」です。クリップボードを守ってくれる一方、許可がない限り、iPhoneのクリップボードアプリは確認なしでコピーを保存できません。

## 「ペーストを許可」が出ないようにする設定

クリップボードを読み取るアプリには、アプリごとの設定があります。「設定」でそのアプリのページを開き、「ほかのアプリからペースト」をタップします。

| 選択肢 | 動き |
|---|---|
| 確認 | ほかのアプリのコピーを読み取るたびに確認する |
| 拒否 | ほかのアプリのコピーを読み取らせない |
| 許可 | 確認なしで読み取る |

クリップボードアプリを「許可」にすると、開くだけで最新のコピーが保存されます。「許可」にするのは、コピーした内容をすべて預けてもよいアプリだけにしてください。

## iPhoneでコピー履歴を残す4つの方法

どの方法でも、アプリを開くか、内容を渡す操作を自分でします。

1. **コピーしたあとにアプリを開く**。アプリは前面に出たときに、クリップボードの内容を保存します。「ほかのアプリからペースト」が「許可」なら、開くだけで済みます。
2. **共有シートから送る**。どのアプリからでも、リンクや写真、ファイルの共有先にクリップボードアプリを選べます。先にコピーする必要はありません。
3. **ウィジェットのボタンをタップする**。ホーム画面のウィジェットからアプリを短時間だけ開き、最新のコピーを保存します。
4. **クリップボード用のキーボードを使う**。保存したクリップをキーボードに表示し、どのアプリにも入力できます。多くは「フルアクセスを許可」をオンにする必要があります。キーボードと本体のアプリがデータを共有するためのスイッチで、ほかに何が許可されるかは[Appleの資料](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"}（英語）に載っています。パスワード欄では[システムのキーボードに自動で切り替わる](https://developer.apple.com/library/archive/documentation/General/Conceptual/ExtensibilityPG/CustomKeyboard.html){: hreflang="en"}（英語）ため、入力したパスワードが追加のキーボードに渡ることはありません。

Macでは、こうした手間はかかりません。クリップボードアプリがメニューバーで動き続け、コピーするたびに保存します。macOS 26以降なら、Spotlightにも短い期間の履歴が残ります。手順は[Macのコピー履歴の見方](/ja/journal/mac-clipboard-history/)にまとめました。

## ユニバーサルクリップボードでMacやiPadに渡す

iPhoneでコピーしたものをMacやiPadでペーストするだけなら、[ユニバーサルクリップボード](https://support.apple.com/ja-jp/102430)で足ります。同じApple Accountでサインインし、Bluetooth、Wi-Fi、Handoffをオンにしたデバイスを、[約10m以内](https://support.apple.com/ja-jp/guide/iphone/iph220ea8dca/ios)に置きます。コピーが残るのはしばらくの間か、どちらかのデバイスで別のものをコピーするまでです。うまくいかないときは、[ユニバーサルクリップボードの設定と対処法](/ja/journal/universal-clipboard/)を確認してください。

## Clippetにできること、できないこと

[Clippet](/ja/apps/clippet/)は、iPhone、iPad、Macで使える当スタジオのクリップボードアプリです。iPhoneとiPadでは、開くたびに最新のコピーを保存します。「最新のクリップ」ウィジェットの「最後のコピーをペースト」か、Clippetキーボードの「保存」をタップすれば、ライブラリを開かずに残せます。共有シートなら、どのアプリからでも送れます。Macではウインドウを閉じていてもすべてのコピーを保存し、iCloud同期でiPhoneとiPadにも届けます。

テキスト、リンク、画像、動画、PDF、音声、ファイル、コードをプレビュー付きで残すので、先週のコピーも検索で見つかります。無料版に表示されるのは、ピン留めしたクリップと直近30日分です。iPhoneで閉じている間のコピーは、ほかのアプリと同じく保存できません。

コピーした内容をアプリに預ける前に、[パスワードやカード番号の扱い](/journal/clipboard-manager-passwords-privacy/){: hreflang="en"}（英語）も確かめておいてください。ほかのアプリと迷っているなら、[Paste](/ja/alternatives/paste-app/)、[Maccy](/ja/alternatives/maccy/)、[Pastebot](/ja/alternatives/pastebot/)、[Raycast](/ja/alternatives/raycast/)との比較で、どんな人にどれが合うかが分かります。

## 出典

2026年12月24日に確認。

- [iPhoneでテキストを選択する/編集する/移動する](https://support.apple.com/ja-jp/guide/iphone/iph1a9cae52c/ios)
- [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"}（英語）、[UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"}（英語）
- [アプリのライフサイクル](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"}（英語）、[バックグラウンド実行モード](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"}（英語）
- [キーボードのオープンアクセス](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"}（英語）、[カスタムキーボード](https://developer.apple.com/library/archive/documentation/General/Conceptual/ExtensibilityPG/CustomKeyboard.html){: hreflang="en"}（英語）
- [ユニバーサルクリップボードを使ってAppleデバイス間でコピー＆ペーストする](https://support.apple.com/ja-jp/102430)、[iPhoneとほかのAppleデバイス間でコピー&ペーストする](https://support.apple.com/ja-jp/guide/iphone/iph220ea8dca/ios)
- [MacのSpotlightでクリップボードの履歴を検索する](https://support.apple.com/ja-jp/guide/mac-help/mchl40d5b86b/mac)、[Macの「Spotlight」設定](https://support.apple.com/ja-jp/guide/mac-help/mchl54d95e8a/mac)
