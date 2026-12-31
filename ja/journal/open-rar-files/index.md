---
lang: ja
layout: journal
slug: open-rar-files
permalink: /ja/journal/open-rar-files/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "MacでRARを解凍する方法：無料アプリとiPhone、Windowsの手順"
seo:
  title: "MacでRARを解凍する無料の方法｜iPhoneも"
  description: "MacでRARを解凍するなら、無料のThe Unarchiverを入れてファイルを開きます。パスワード付きや分割されたRAR、7z、iPhoneとWindowsでの開き方もまとめました。"
  keywords:
    - rar 解凍 mac
    - rar 解凍 mac フリー
    - rar 解凍 mac コマンド
    - rar 解凍 iphone
    - iphone rar 解凍 できない
    - 分割 rar 解凍 iphone
lede: "Appleが案内しているMacの解凍方法はzip向けで、届いた.rarファイルには別の手段が要ります。無料で足りるのか、パスワード付きや分割ファイルはどう開くのかを順に見ていきます。"
quick_answer: "MacでRARを解凍するには、無料のThe Unarchiverを入れて、RARファイルをそのアプリで開きます。RAR5にも、パスワード付きや分割されたRARにも対応しています。iPhoneではKekaやiZipなどのアプリを使います。Windows 11は、バージョン24H2以降ならパスワードのないRARを標準機能で開けます。"
excerpt: "MacでRARを解凍する無料アプリと手順、iPhoneやWindowsでの開き方、解凍できないときの対処をまとめました。"
faq:
  - q: "MacでRARを無料で解凍できますか？"
    a: "できます。The Unarchiverは無料のMacアプリで、RAR（バージョン5を含む）や7zに対応しています。Kekaも、公式サイトから無料でダウンロードできます。"
  - q: "iPhoneでRARを解凍するには？"
    a: "RARに対応したアプリを使います。KekaやiZip、当スタジオのMediaKitがあります。届いたRARを「ファイル」アプリに保存し、「共有」から解凍アプリに渡します。"
  - q: "パスワード付きのRARは開けますか？"
    a: "パスワードがわかれば、The UnarchiverやKekaで開けます。わからない場合は、作った人に聞くしかありません。MediaKitは暗号化されたRARに対応していません。"
  - q: "分割されたRAR（part1.rarなど）の解凍方法は？"
    a: "すべてのファイルを同じフォルダに置き、番号がいちばん小さいファイルから解凍します。1つでも欠けていると、全体を取り出せません。"
  - q: "7zファイルも同じアプリで解凍できますか？"
    a: "The Unarchiver、Keka、iZipは7zに対応しています。MediaKitは7zを開けません。"
mentioned_apps:
  - mediakit
read_time: "約5分で読めます"
---

届いたRARをMacで解凍するなら、無料の[The Unarchiver](https://apps.apple.com/jp/app/the-unarchiver/id425424353)を入れるのが早道です。Appleが案内しているダブルクリックでの解凍は[zipが対象](https://support.apple.com/ja-jp/guide/mac-help/mchlp2528/mac)なので、RARには専用のアプリを使います。

| 使う場所 | アプリや機能 | 料金 |
|---|---|---|
| Mac | The Unarchiver | 無料 |
| Mac | Keka | 公式サイト版は無料、App Store版は1,000円 |
| iPhone、iPad | Keka | 600円 |
| iPhone、iPad | iZip | 無料（アプリ内購入のPremiumは1,300円） |
| iPhone、iPad、Mac | MediaKit（当スタジオのアプリ） | 3日間は1ファイルずつ支払いなし、その後はPro |
| Windows 11（24H2以降） | エクスプローラー | 標準機能 |

価格は2026年12月24日に日本のApp Storeで確認したものです。

## MacでRARを解凍する手順

1. [The Unarchiver](https://apps.apple.com/jp/app/the-unarchiver/id425424353)か[Keka](https://www.keka.io/ja/)をインストールします。
2. RARファイルを、Controlキーを押しながらクリックします。
3. [「このアプリケーションで開く」](https://support.apple.com/ja-jp/guide/mac-help/mh35597/mac)からアプリを選びます。

次からダブルクリックで開くには、ファイルを選んで「ファイル」＞「情報を見る」を選び、「このアプリケーションで開く」でアプリを指定して「すべてを変更」をクリックします。画面の流れは[The Unarchiverの使い方](/ja/alternatives/the-unarchiver/)にもあります。

## アプリを入れずにターミナルで解凍する

会社のMacなどでアプリを追加できないときは、標準の`tar`コマンドを試す手があります。ターミナルで`tar -xf`と半角スペースを入力し、RARファイルをウインドウにドラッグしてReturnキーを押すと、ターミナルで開いているフォルダ（最初はホームフォルダ）に展開されます。

2026年12月24日にmacOS 27.3で試したところ、RAR4、RAR5、5つに分割されたRARを解凍できました。暗号化されたRARはエラーになりました。`tar`のマニュアルにある対応形式の一覧にRARは入っていないので、うまくいかないときはアプリを使ってください。

## パスワード付きや分割されたRAR

The UnarchiverもKekaも、暗号化されたRARと分割されたRARを開けます。パスワードは、ファイルを作った人に聞いて入力します。忘れた場合の抜け道はなく、WinRARの開発元は[作者でも取り出せない](https://www.win-rar.com/password-recover.html){: hreflang="en"}（英語）と説明しています。

「part001.rar」「part002.rar」のように番号が続くファイルは、[1つのRARを分割したもの](https://www.win-rar.com/split-files-archive.html){: hreflang="en"}（英語）です。全部を同じフォルダに置き、最初のファイルから解凍します。

## iPhoneでRARを解凍する

「ファイル」アプリの解凍機能としてAppleが案内しているのは[zip](https://support.apple.com/ja-jp/102532)です。RARは、対応したアプリに渡して開きます。

1. 届いたRARを「ファイル」アプリに保存します。
2. ファイルを長押しして[「共有」](https://support.apple.com/ja-jp/guide/iphone/iphf2746307f/ios)をタップし、解凍アプリを選びます。
3. アプリで展開し、保存先を選びます。

[iZip](https://apps.apple.com/jp/app/izip-zip-unzip-unrar/id413971331)は無料でRARと7zを解凍でき、iOS 15以降で動きます。[Keka](https://apps.apple.com/jp/app/keka/id6443677513)はiOS 18.5以降が必要で、暗号化されたファイルや分割されたファイルも開けます。iPhoneで分割RARを開くときも、全部を同じフォルダに保存してから最初のファイルを選びます。MediaKitとの違いは[iZipとの比較](/ja/alternatives/izip/)にまとめています。

## WindowsでRARを解凍する

[Windows 11のバージョン24H2以降](https://support.microsoft.com/ja-jp/windows/experience/storage-filemanagement/zip-and-unzip-files)は、RAR、7z、TARに標準で対応しています。暗号化されたファイルは扱えないため、パスワード付きのRARには無料の[7-Zip](https://www.7-zip.org/){: hreflang="en"}（英語）や、試用版のある[WinRAR](https://www.rarlab.com/){: hreflang="en"}（英語）を使います。Windows 10以前でも、7-Zipで開けます。

## RARが解凍できないとき

- **分割ファイル**：番号が抜けていないか、全部が同じフォルダにあるかを確かめます。
- **パスワード**：大文字と小文字、全角と半角の違いを確かめます。
- **空き容量**：展開後のファイルは、たいてい元のRARより大きくなります。
- **ファイルの破損**：別のアプリでも開けなければ、送り主にもう一度送ってもらいます。zipにしてもらえば、アプリを追加しなくても開けます。

ブラウザで使えるオンラインの解凍サイトもありますが、ファイルをアップロードするサイトでは、中の書類や写真が他社のサーバーに渡ります。仕事のファイルや個人情報を含むファイルには、デバイス内で解凍できるアプリを使ってください。

ファイル名が読めない文字になっているときは、[zipの文字化けの原因と防ぎ方](/ja/journal/garbled-zip-file-names/)が参考になります。

## MediaKitでRARを解凍する

[MediaKit](/ja/apps/mediakit/)は当スタジオのアプリで、iPhone、iPad、MacでRAR4とRAR5を解凍できます。解凍の前に中身を確認でき、ファイルがアップロードされることはありません。インストールから3日間は1ファイルずつ支払いなしで使えて、その後はProが必要です。

暗号化されたRARと7zには対応していません。RARファイルを作ることもできません。

## 出典

2026年12月24日に確認。

- Apple：[Macでファイルやフォルダを圧縮する/解凍する](https://support.apple.com/ja-jp/guide/mac-help/mchlp2528/mac)、[Macでファイルを開くアプリを選択する](https://support.apple.com/ja-jp/guide/mac-help/mh35597/mac)
- Apple：[ZIPファイルを作成する／開く](https://support.apple.com/ja-jp/102532)、[iPhoneのファイルアプリからファイルを送信する](https://support.apple.com/ja-jp/guide/iphone/iphf2746307f/ios)
- Microsoft：[ファイルを圧縮および展開する](https://support.microsoft.com/ja-jp/windows/experience/storage-filemanagement/zip-and-unzip-files)
- The Unarchiver：[公式サイト](https://theunarchiver.com/){: hreflang="en"}（英語）、[App Store](https://apps.apple.com/jp/app/the-unarchiver/id425424353)
- Keka：[公式サイト](https://www.keka.io/ja/)、App Store（[Mac](https://apps.apple.com/jp/app/keka/id470158793)、[iPhone](https://apps.apple.com/jp/app/keka/id6443677513)）
- iZip：[App Store](https://apps.apple.com/jp/app/izip-zip-unzip-unrar/id413971331)
- [7-Zip](https://www.7-zip.org/){: hreflang="en"}（英語）、[RARLAB](https://www.rarlab.com/){: hreflang="en"}（英語）
- WinRAR：[分割されたRARの作り方と解凍](https://www.win-rar.com/split-files-archive.html){: hreflang="en"}（英語）、[パスワードを忘れた場合](https://www.win-rar.com/password-recover.html){: hreflang="en"}（英語）
