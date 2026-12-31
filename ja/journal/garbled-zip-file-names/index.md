---
lang: ja
layout: journal
slug: garbled-zip-file-names
permalink: /ja/journal/garbled-zip-file-names/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "Macで作ったzipがWindowsで文字化けする原因と防ぎ方"
seo:
  title: "Macのzip文字化けの原因と直し方｜Windows"
  description: "MacのzipがWindowsで文字化けするのは、ファイル名にUTF-8だと示す印が付かないためです。圧縮前に半角英数字の名前にすれば防げ、届いたzipは7-ZipやCubeICEで開き直せます。"
  keywords:
    - zip 文字化け mac
    - mac zip windows 文字化け
    - mac zip 解凍 文字化け
    - mac で作成した zip 文字化け
    - zip 文字化け解凍 mac
    - mac zip windows 文字化けしない
    - mac zip windows 文字化け 7zip
lede: "Macで圧縮したzipを送ったら、相手のWindowsでファイル名が読めなくなることがあります。化けるのは名前だけなので、送る側でも受け取る側でも手が打てます。"
quick_answer: "Macで作ったzipがWindowsで文字化けするのは、ファイル名をUTF-8で記録しながら、UTF-8だと示す印を付けないためです。送る側は、圧縮する前にファイル名とフォルダ名を半角英数字にすれば防げます。届いたzipが化けたときは、無料の7-ZipかCubeICEで開き直します。化けるのは名前だけで、中身は変わりません。"
excerpt: "zipの文字化けが起きる仕組みと、Macから送るとき、Windowsで受け取ったときの対処をまとめました。"
faq:
  - q: "Macで作ったzipが文字化けするのはなぜですか？"
    a: "ファイル名をUTF-8で記録しながら、UTF-8だと示す印を付けないためです。macOS 27.3で作ったzipでも、この印は付いていませんでした。印のない名前をShift_JISとして読むソフトで開くと化けます。"
  - q: "文字化けしないzipをMacから送るには？"
    a: "圧縮する前に、ファイル名とフォルダ名を半角の英数字と「-」「_」だけにします。UTF-8でもShift_JISでも同じデータになるため、どちらで読まれても化けません。"
  - q: "Macから届いたzipがWindowsで文字化けしたら？"
    a: "7-ZipかCubeICEで開き直します。どちらも無料で、印のないUTF-8のファイル名を読めるように作られています。送り主に、半角英数字の名前で圧縮し直してもらう方法もあります。"
  - q: "文字化けしたzipの中身は壊れていますか？"
    a: "化けているのはファイル名だけで、中身は変わっていません。文字コードに合ったソフトで解凍し直せば、元の名前で取り出せます。"
  - q: "Windowsで作ったzipがMacで文字化けするときは？"
    a: "The Unarchiverで開きます。圧縮ファイル内の名前の文字コードを判別して展開する、無料のMacアプリです。"
mentioned_apps:
  - mediakit
read_time: "約5分で読めます"
---

Macで作ったzipがWindowsで化けるのは、ファイル名の文字コードが食い違うからです。送る側は、圧縮する前にファイル名とフォルダ名を半角の英数字にすれば防げます。受け取った側は、7-ZipかCubeICEで開き直してみてください。化けるのは名前だけで、ファイルの中身は変わりません。

| 状況 | 対処 |
|---|---|
| これからMacで圧縮する | ファイル名とフォルダ名を半角英数字にしてから圧縮 |
| 日本語の名前のまま送りたい | Windows向けのzipを作るアプリを使うか、zipにせずに送信 |
| Macから届いたzipがWindowsで化ける | 7-ZipかCubeICE（どちらも無料）で開き直す |
| Windowsから届いたzipがMacで化ける | The Unarchiver（無料）で開く |

## 原因はUTF-8の「印」がないこと

zipの[仕様書](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT){: hreflang="en"}（英語）には、ファイル名がUTF-8だと示すための印（汎用目的のビットフラグの11番）があります。印がないzipの名前は、IBMのコードページ437という昔からの文字コードに従うことになっていて、日本語は想定されていません。

2026年12月24日にmacOS 27.3で、Finderの「圧縮」と同じようなzipを作るコマンド（ditto）と、zipコマンドの両方を試しました。どちらも日本語のファイル名をUTF-8で記録していましたが、印は付いていません。「ガイド資料.txt」のデータをShift_JISとして読むと、「繧ｬ繧､繝芽ｳ」で始まる意味のない文字列になります。

日本語版Windowsが使ってきた文字コードは、[コードページ932（Shift_JIS）](https://learn.microsoft.com/ja-jp/windows/win32/intl/code-page-identifiers)です。Windows標準の機能を含め、印だけを見て文字コードを決める解凍ソフトでは[名前が化ける](https://clown.cube-soft.jp/entry/2023/04/27/zip-utf8)と、CubeICEの開発元が説明しています。

## Macから文字化けしないzipを送る

1. 送るファイルとフォルダの名前を、半角の英数字と「-」「_」にします。
2. Finderで対象を選び、Controlキーを押しながらクリックして[「圧縮」](https://support.apple.com/ja-jp/guide/mac-help/mchlp2528/mac)を選びます。
3. できたzipをメールやクラウドで送ります。

圧縮する前に、フォルダの中のファイル名まで確かめてください。全角の英数字や空白、丸数字も化ける原因になるので、半角に直します。

名前を変えられないときは、[WinZipper](https://apps.apple.com/jp/app/winzipper/id1509109186)（1,000円）のように、Windowsで文字化けしないzipを作るためのMacアプリがあります。パスワード付きのzipにも対応しています。数が少なければ、zipにせずファイルをそのまま送ってもかまいません。

### 「__MACOSX」フォルダが入っているとき

dittoで作ったzipには、「__MACOSX」というフォルダと「._」で始まるファイルも入っていました。Macが付ける補助的な情報で、文字化けとは関係ありません。[Keka](https://www.keka.io/ja/)で圧縮すると、[最初からオンになっている設定](https://raw.githubusercontent.com/wiki/aonez/Keka/Compressing-with-Keka.md){: hreflang="en"}（英語）がこうしたMac特有の情報を除きます。

## Macから届いたzipをWindowsで開く

- **[7-Zip](https://www.7-zip.org/){: hreflang="en"}（英語）**：Macを含むUNIX系で作られたzipは、印がなくてもファイル名をUTF-8として[読もうとします](https://clown.cube-soft.jp/entry/2023/04/27/zip-utf8)。
- **[CubeICE](https://www.cube-soft.jp/cubeice/)**：ファイル名の文字列から文字コードを自動で判別します。インストールの途中でほかのソフトを勧められることがありますが、[チェックを入れなければ追加されません](https://clown.cube-soft.jp/entry/cubeice/faq/basic)。

会社のパソコンなどでソフトを追加できないときは、送り主に半角英数字の名前で圧縮し直してもらいます。

## WindowsのzipをMacで開くと化けるとき

逆向きの文字化けもあります。Shift_JISの「見積書」というフォルダ名が入ったzipをmacOS 27.3のdittoで展開すると、読めない文字になりました。[The Unarchiver](https://apps.apple.com/jp/app/the-unarchiver/id425424353)は、圧縮ファイル内の名前の文字コードを判別して展開する無料のMacアプリです。設定の手順は[The Unarchiverの使い方](/ja/alternatives/the-unarchiver/)にあります。

RAR形式のファイルが届いたときは、[MacでRARを解凍する方法](/ja/journal/open-rar-files/)をご覧ください。

## 「ガ」が「カ」と濁点に分かれるとき

文字化けとは別に、「ガ」が「カ」と濁点に分かれて見えることがあります。Unicodeには、1文字の「ガ」（NFC）と、「カ」に結合用の濁点を足した形（NFD）の[2通りの表し方](https://www.unicode.org/reports/tr15/){: hreflang="en"}（英語）があるためです。今のMacのファイルシステムAPFSは、[名前をどちらかの形にそろえず、元の形のまま保存します](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html){: hreflang="en"}（英語）。分かれた形の名前は、試したzipにもそのまま入りました。半角英数字の名前なら、この問題も起きません。

## MediaKitでzipを作る、開く

[MediaKit](/ja/apps/mediakit/)は当スタジオのアプリで、iPhone、iPad、MacでZIPやTARを作成し、解凍もできます。解凍する前に中身を確認でき、ファイルがアップロードされることはありません。インストールから3日間は1ファイルずつ支払いなしで使えて、その後はProが必要です。RARは解凍だけに対応し、作成はできません。

## 出典

2026年12月24日に確認。

- PKWARE：[APPNOTE（zipの仕様書）](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT){: hreflang="en"}（英語）
- キューブ・ソフト：[zipファイル解凍時の文字化けに関する情報](https://clown.cube-soft.jp/entry/2023/04/27/zip-utf8)、[CubeICE](https://www.cube-soft.jp/cubeice/)、[CubeICEのよくある質問](https://clown.cube-soft.jp/entry/cubeice/faq/basic)
- Microsoft：[コードページ識別子](https://learn.microsoft.com/ja-jp/windows/win32/intl/code-page-identifiers)
- Unicode：[Unicode正規化](https://www.unicode.org/reports/tr15/){: hreflang="en"}（英語）
- Apple：[Macでファイルやフォルダを圧縮する/解凍する](https://support.apple.com/ja-jp/guide/mac-help/mchlp2528/mac)、[APFSのよくある質問](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html){: hreflang="en"}（英語）
- [7-Zip](https://www.7-zip.org/){: hreflang="en"}（英語）
- Keka：[公式サイト](https://www.keka.io/ja/)、[圧縮の解説](https://raw.githubusercontent.com/wiki/aonez/Keka/Compressing-with-Keka.md){: hreflang="en"}（英語）
- App Store：[The Unarchiver](https://apps.apple.com/jp/app/the-unarchiver/id425424353)、[WinZipper](https://apps.apple.com/jp/app/winzipper/id1509109186)
