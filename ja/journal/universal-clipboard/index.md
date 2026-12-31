---
lang: ja
layout: journal
slug: universal-clipboard
permalink: /ja/journal/universal-clipboard/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "ユニバーサルクリップボードの設定と、できないときの対処法"
seo:
  title: "ユニバーサルクリップボードの設定と対処法"
  description: "ユニバーサルクリップボードは、同じApple Accountを使う近くのデバイスで、Bluetooth、Wi-Fi、Handoffをオンにすると使えます。できないときの確認手順も順番に説明します。"
  keywords:
    - ユニバーサルクリップボード
    - ユニバーサルクリップボード できない
    - ユニバーサルクリップボード 設定
    - iphone mac コピペ
    - iphone mac コピペ できない
    - ユニバーサルクリップボード windows
    - ユニバーサルクリップボード オフ
lede: "iPhoneでコピーしたURLを、Macでそのままペーストできる機能です。専用の画面もスイッチもないため、急に使えなくなると、どこを見ればよいか迷います。"
quick_answer: "ユニバーサルクリップボードは、近くにあるAppleデバイスで同じApple Accountにサインインし、Bluetooth、Wi-Fi、Handoffをオンにしておくと使えます。片方でコピーし、もう片方でペーストするだけです。できないときは、両方をアップデートして再起動し、同じ条件をもう一度確かめます。"
excerpt: "iPhoneとMacでコピペするための条件と手順、できないときに確かめる順番をまとめました。"
faq:
  - q: "ユニバーサルクリップボードの設定方法は？"
    a: "専用のスイッチはありません。両方のデバイスで同じApple Accountにサインインし、Bluetooth、Wi-Fi、Handoffをオンにします。Handoffは最初からオンになっています。"
  - q: "iPhoneとMacでコピペできないのはなぜですか？"
    a: "2台が離れている、Apple Accountが違う、Bluetooth、Wi-Fi、Handoffのどれかがオフになっている、といった原因が考えられます。Appleは、ソフトウェアのアップデート、再起動、設定と距離の確認の順に案内しています。"
  - q: "コピーした内容はいつまで使えますか？"
    a: "しばらくの間、またはどちらかのデバイスで別のものをコピーするまでです。Appleは具体的な時間を示していません。"
  - q: "Windowsでも使えますか？"
    a: "使えません。対応するのはMac、iPhone、iPad、Apple Vision Proです。"
  - q: "ユニバーサルクリップボードをオフにするには？"
    a: "Handoffをオフにします。ユニバーサルクリップボードはHandoffを必要とするため、コピーした内容が別のデバイスに渡らなくなります。アプリの作業を引き継ぐ機能やSidecar、ユニバーサルコントロールも使えなくなります。"
mentioned_apps:
  - clippet
read_time: "約5分で読めます"
---

iPhoneでコピーして、Macで「Command＋V」を押す。これが[ユニバーサルクリップボード](https://support.apple.com/ja-jp/102430)です。2台が近くにあり、同じApple Accountにサインインしていて、Bluetooth、Wi-Fi、Handoffがオンなら、アプリを追加しなくても使えます。

## 使うための条件

| 条件 | 内容 |
|---|---|
| 距離 | 近くにある（[約10m以内](https://support.apple.com/ja-jp/guide/iphone/iph220ea8dca/ios)） |
| アカウント | 両方で同じApple Accountにサインイン |
| 通信 | 両方でBluetoothとWi-Fiをオン |
| Handoff | 両方でオン（最初からオン） |

対応するデバイスとOSは、[Appleの一覧](https://support.apple.com/ja-jp/108046)で次のように決まっています。

| デバイス | OS |
|---|---|
| iPhone 5以降 | iOS 10以降 |
| iPad（第4世代以降）、iPad mini 2以降、iPad AirとiPad Proの全モデル | iOS 10以降、iPadOSの全バージョン |
| 2012年以降のMac（Mac Proは2013年以降） | macOS Sierra 10.12以降 |
| Apple Vision Pro | visionOSの全バージョン |

2台のMacの間でファイルを丸ごとコピーするには、両方にmacOS High Sierra 10.13以降が必要です。

## iPhoneからMacへコピペする

1. iPhoneで文字や画像を選び、「コピー」をタップします。
2. Macで、ペーストしたい場所をクリックします。
3. 「Command＋V」を押すか、「編集」＞「ペースト」を選びます。

MacからiPhoneへは、Macで「Command＋C」を押し、iPhoneでペーストしたい場所をタップして「ペースト」を選びます。iPadでも同じです。

コピーした内容は、近くにあるもう1台のクリップボードに自動で入ります。画面に専用のボタンや一覧は出ません。残っているのはしばらくの間か、どちらかで別のものをコピーするまでなので、コピーしたら早めにペーストします。

## Handoffの設定場所

| デバイス | 設定の場所 |
|---|---|
| iPhone、iPad | 「設定」＞「一般」＞「AirPlayと連係」（または「AirPlayとHandoff」）で「Handoff」をオン |
| macOS Ventura 13以降のMac | 「システム設定」＞「一般」＞[「AirDropおよび連係」](https://support.apple.com/ja-jp/guide/mac-help/mchl732d3c0a/mac)（または「AirDropとHandoff」）で「このMacとiCloudデバイス間でのHandoffを許可」をオン |
| それより前のmacOS | 「システム環境設定」＞「一般」で「このMacとiCloudデバイス間でのHandoffを許可」を選択 |

コピーした内容をほかのデバイスに渡したくないときは、Handoffをオフにします。[SidecarやユニバーサルコントロールにもHandoffが必要](https://support.apple.com/ja-jp/102426)なので、使っている場合は一緒に止まります。

## ユニバーサルクリップボードができないとき

[Appleの案内](https://support.apple.com/ja-jp/102430)は、次の順番です。

1. MacとiPhoneに、利用できるソフトウェアアップデートをインストールします。
2. 両方のデバイスを再起動します。
3. 設定と距離を確かめます。同じApple Accountでサインインしているか、Bluetooth、Wi-Fi、Handoffが両方でオンか、2台が近くにあるかを見ます。

3の確認はすぐ終わるので、アップデートに時間がかかりそうなら先に済ませてもかまいません。試すときは、短い単語をコピーし直してからペーストします。前のコピーは、時間がたって消えていることがあります。

VPNを使っているなら、その設定も見てください。[構成によっては一部の連係機能が使えない](https://support.apple.com/ja-jp/guide/iphone/iph220ea8dca/ios)ため、Appleはローカルネットワークの通信が無効になっていないか確かめるよう案内しています。

## Windowsとのコピペはできる？

ユニバーサルクリップボードはAppleデバイスのための機能で、Windowsのパソコンは対象外です。MicrosoftのキーボードSwiftKeyにはWindowsとコピーを共有する機能がありますが、[使えるのはAndroid版だけで、iOSには同期できません](https://support.microsoft.com/en-us/swiftkey-keyboard/how-to-use-microsoft-swiftkey-keyboard-to-copy-and-paste-text-between-swiftkey-and-windows){: hreflang="en"}（英語）。

## 写真やファイルをまとめて送るなら

Appleは、ユニバーサルクリップボードを[少ない量のテキストや画像の共有向き](https://support.apple.com/ja-jp/guide/iphone/iph220ea8dca/ios)としています。写真や書類を何点か送るときは[AirDrop](https://support.apple.com/ja-jp/guide/iphone/iphcd8b9f0af/ios)が便利です。読みかけのWebページや書きかけのメールは、[Handoff](https://support.apple.com/ja-jp/guide/mac-help/mchl732d3c0a/mac)で別のデバイスに引き継げます。

## コピーの履歴を残したいとき

ユニバーサルクリップボードが運ぶのは直近のコピー1つで、次をコピーすると入れ替わります。前のコピーも残す方法は、[iPhoneのクリップボード](/ja/journal/iphone-clipboard-history/)と[Macのコピー履歴](/ja/journal/mac-clipboard-history/)に分けて説明しています。

当スタジオのアプリ[Clippet](/ja/apps/clippet/)は、コピーしたテキストやリンク、画像などを履歴に残し、自分のiCloudでiPhone、iPad、Macに同期します。アカウントを作る必要はありません。無料版では、ピン留めしたクリップと直近30日分が表示されます。Macではすべてのコピーをバックグラウンドで保存します。iPhoneとiPadで保存するのは、アプリを開いたときです。iOSが、バックグラウンドでの読み取りをどのアプリにも許可していないためです。

## 出典

2026年12月24日に確認。

- Apple：[ユニバーサルクリップボードを使ってAppleデバイス間でコピー＆ペーストする](https://support.apple.com/ja-jp/102430)、[Apple製デバイスの連係機能と必要条件](https://support.apple.com/ja-jp/108046)、[Handoffを使ってほかのApple製デバイスで作業を続ける](https://support.apple.com/ja-jp/102426)
- Apple：[iPhoneとほかのデバイス間でコピー&ペーストする](https://support.apple.com/ja-jp/guide/iphone/iph220ea8dca/ios)、[AirDropを使って近くにあるAppleデバイスに項目を送信する](https://support.apple.com/ja-jp/guide/iphone/iphcd8b9f0af/ios)、[タスクをAppleデバイス間で引き継ぐ](https://support.apple.com/ja-jp/guide/mac-help/mchl732d3c0a/mac)
- Microsoft：[SwiftKeyとWindowsの間でコピー＆ペーストする](https://support.microsoft.com/en-us/swiftkey-keyboard/how-to-use-microsoft-swiftkey-keyboard-to-copy-and-paste-text-between-swiftkey-and-windows){: hreflang="en"}（英語）
