---
lang: ja
layout: journal
slug: extract-audio-from-video
permalink: /ja/journal/extract-audio-from-video/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "動画から音声を抽出する方法：iPhone・Mac・WindowsでMP3、WAV、M4Aに"
seo:
  title: "動画の音声抽出｜iPhone・Mac・Windows"
  description: "動画の音声抽出は、MacならQuickTime Playerの「オーディオのみ」でM4Aに、WindowsならVLCでMP3やWAVにできます。iPhoneでの方法もまとめました。"
  keywords:
    - 動画 音声 抽出
    - 動画 音声 抽出 無料
    - 動画 音声 抽出 iphone
    - 動画 音声 抽出 wav
    - 動画 音声 抽出 mp3
    - 動画の音声だけを取り出す iphone
lede: "動画の音だけ欲しいとき、使う道具は手元の機器と保存したい形式で決まります。Macの標準アプリで取り出せるのはM4Aで、MP3にするにはもう一手間かかります。"
quick_answer: "動画から音声を抽出するには、MacならQuickTime Playerで動画を開き、「ファイル」＞「書き出す」＞「オーディオのみ」を選びます。できるのはAAC音声のM4Aで、MP3にするときはApple Musicアプリで変換します。Windowsでは無料のVLCでMP3やWAVに書き出せます。iPhoneでは抽出できるアプリを使うか、動画をMacに送って書き出します。"
excerpt: "QuickTime PlayerやVLC、iPhoneのアプリで動画の音声だけを取り出し、MP3やWAVにする手順です。"
faq:
  - q: "動画の音声抽出は無料でできますか？"
    a: "できます。Macでは標準のQuickTime Playerで「オーディオのみ」を選んで書き出し、WindowsやLinuxでは無料のVLCでMP3やWAVに変換します。"
  - q: "iPhoneだけで音声を抽出できますか？"
    a: "音声を抽出できるアプリを使えば、iPhoneの中で音声ファイルを作れます。Macがあるなら、動画を送ってQuickTime Playerの「オーディオのみ」で書き出す方法もあります。"
  - q: "抽出した音声をMP3にできますか？"
    a: "できます。QuickTime Playerが書き出すのはM4Aなので、MacのApple MusicアプリかGarageBandでMP3に変換します。VLCなら動画から直接MP3を作れます。"
  - q: "音声を抽出すると音質は落ちますか？"
    a: "方法によります。FFmpegで再圧縮せずに取り出せば、音質は変わりません。AACからMP3のように圧縮形式どうしで変換すると、音質の変化が目立つことがあります。"
mentioned_apps:
  - mediakit
read_time: "約6分で読めます"
---

MacならQuickTime Playerで動画を開き、「ファイル」＞「書き出す」＞「オーディオのみ」を選ぶと、音声がM4Aファイルになります。MP3やWAVが必要なら、Apple Musicアプリで変換するか、VLCで動画から直接作ります。iPhoneでは、抽出できるアプリを使うか、動画をMacに送ります。

| 機器 | 使うアプリ | できるファイル |
|---|---|---|
| Mac | QuickTime Player | M4A（AAC） |
| Mac | Apple Music（M4Aから変換） | MP3、WAVなど |
| Windows、Mac、Linux | VLC | MP3、WAV、FLACなど |
| Windows、Mac、Linux | FFmpeg（コマンド） | 元の音声のまま（再圧縮なし） |
| iPhone、iPad、Mac | MediaKit（当スタジオのアプリ） | M4A、WAVなど（MP3は不可） |

他人の動画の場合、[著作権法第30条](https://laws.e-gov.go.jp/law/345AC0000000048)が認めているのは、個人や家庭内など限られた範囲で使うための複製です。コピーガードを外して行う複製や、違法な配信と知りながら行う録音・録画は、私的使用でも対象外です。

## Macで動画の音声だけを取り出すには？

1. QuickTime Playerで動画を開きます。
2. 「ファイル」＞「書き出す」＞「[オーディオのみ](https://support.apple.com/ja-jp/guide/quicktime-player/qtp20e395859/mac)」を選びます。
3. ファイル名と保存先を決めて、「保存」をクリックします。

長い動画では、「ウインドウ」＞「書き出しの進行状況を表示」で進み具合を確認できます。「書き出す」のメニューに選べる項目が出ないときは、動画が著作権で保護されている可能性があります。

QuickTime Playerを開かずに、Finderから取り出すこともできます。動画をControlキーを押しながらクリックし、[「選択したビデオファイルをエンコード」](https://support.apple.com/ja-jp/guide/quicktime-player/qtp797f6599f/mac)を選ぶと、解像度の変更のほかに、オーディオトラックの抽出も選べます。

## 抽出した音声をMP3やWAVにするには？

MacのApple Musicアプリで、[M4AをMP3に変換できます](https://support.apple.com/ja-jp/120493)。

1. 「ミュージック」＞「設定」を選び、「ファイル」タブの「読み込み設定」をクリックします。
2. 「読み込み方法」で「MP3エンコーダ」を選び、「OK」をクリックします。
3. M4AファイルをFinderからApple Musicにドラッグし、ライブラリで選択します。
4. 「ファイル」＞「変換」＞「MP3バージョンを作成」を選びます。

元のM4Aは残り、その隣にMP3が表示されます。Finderで開くには、変換したファイルを選んで「ファイル」＞「Finderで表示」を選びます。手順2でWAVやAIFFを選ぶと、手順4の項目も[その形式の名前](https://support.apple.com/ja-jp/108961)に変わります。

## WindowsのVLCでMP3やWAVにするには？

[VLC](https://www.videolan.org/vlc/){: hreflang="en"}（英語）は、Windows、Mac、Linuxなどで使える無料のプレーヤーです。[VideoLANの手順](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"}（英語）を、[日本語版の表示名](https://github.com/videolan/vlc/blob/3.0.x/po/ja.po){: hreflang="en"}（英語）で書くと次のとおりです。

1. 「メディア」＞「変換 / 保存」を開きます。
2. 「追加」で動画を選び、「変換 / 保存」をクリックします。
3. 「出力ファイル」に、保存先とファイル名を指定します。
4. 「プロファイル」で「Audio - MP3」を選びます。WAVにするなら「Audio - CD」です。
5. 「開始」をクリックします。

初期設定の[プロファイル](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"}（英語）では、MP3は128kbps、「Audio - CD」は44.1kHzの非圧縮WAVです。

Mac版は画面が違います。「ファイル」＞「変換 / ストリーミング」を開き、動画をドラッグしてから、「プロファイルの選択」で「Audio - MP3」、「宛先の選択」で「名前を付けて保存」を選びます。保存先を決めると変換を始められます。

## 音質を落とさずに取り出すには？

AACやMP3のような圧縮形式どうしで変換すると、[音質の変化が目立つことがあります](https://support.apple.com/ja-jp/guide/music/musfb0cea9fa/mac)。M4AやMP3をWAVに変えても、[失われた音は戻らず](https://support.apple.com/ja-jp/108961)、ファイルが大きくなるだけです。

元の音声をそのまま保存したいときは、コマンドで使う[FFmpeg](https://ffmpeg.org/ffmpeg.html){: hreflang="en"}（英語）が向いています。動画の音声がAACなら、次のように入力します。

```
ffmpeg -i video.mp4 -vn -c copy audio.m4a
```

`-vn`で映像を除き、`-c copy`で音声を再圧縮せずにコピーします。処理が速く、音質も落ちません。

## iPhoneで動画の音声を抽出するには？

音声を抽出できるアプリを入れるか、動画をMacに送ってQuickTime Playerで書き出します。送るときは写真アプリで動画を開き、共有ボタン＞「オプション」で「現在」を選んでおくと、[元の形式のまま渡せます](https://support.apple.com/ja-jp/guide/iphone/iphf28f17237/ios)。

一部分だけ欲しいなら、先に写真アプリで[トリミング](https://support.apple.com/ja-jp/guide/iphone/iph1d1344a2d/ios)します。動画の「編集」を開き、下に並ぶフレームの端をドラッグして「完了」をタップし、「ビデオを新規クリップとして保存」を選べば、元の動画も残ります。

別の動画に音を重ねるだけなら、音声ファイルを作る必要はありません。[iPhoneのiMovie](https://support.apple.com/ja-jp/guide/imovie-iphone/kna60516e1c7/ios)では、クリップを追加するときに「詳細」ボタン＞「オーディオのみ」を選ぶと、音だけがタイムラインに入ります。

## MediaKitを使ってiPhoneの中だけで抽出する

[MediaKit](/ja/apps/mediakit/)は、当スタジオのiPhone、iPad、Mac用アプリです。動画をアップロードせず、デバイス上で音声を取り出します。保存できる形式はM4A（AAC）、WAV、AIFF、ALAC、CAFで、MP3は作れません。

音声の抽出は、ずっと無料の5つのツールには入っていません。インストール後3日間は、1回の実行につき書き出し1件なら支払いなしで使えます。その後はProが必要で、月額{P_MONTHLY@mediakit}、年額{P_YEARLY@mediakit}、または買い切り{P_LIFETIME@mediakit}です。

動画のまま形式を変えたいなら[MOVをMP4に変換する方法](/ja/journal/mov-to-mp4/)、容量が大きくて送れないなら[動画をメールで送る方法](/ja/journal/compress-a-video-for-email/)をどうぞ。

## 出典

2026年12月24日に確認。

- [Apple：QuickTime Playerでムービーを書き出す](https://support.apple.com/ja-jp/guide/quicktime-player/qtp20e395859/mac)
- [Apple：QuickTime Playerの自動化のヒント](https://support.apple.com/ja-jp/guide/quicktime-player/qtp797f6599f/mac)
- [Apple：MacでM4AファイルをMP3に変換する](https://support.apple.com/ja-jp/120493)
- [Apple：「ミュージック」でファイルのフォーマットを変換する](https://support.apple.com/ja-jp/guide/music/musfb0cea9fa/mac)
- [Apple：Apple Musicアプリで曲を別のファイル形式に変換する](https://support.apple.com/ja-jp/108961)
- [Apple：iPhoneで写真やビデオを共有する](https://support.apple.com/ja-jp/guide/iphone/iphf28f17237/ios)
- [Apple：iPhoneでビデオの長さをトリミングする](https://support.apple.com/ja-jp/guide/iphone/iph1d1344a2d/ios)
- [Apple：iPhoneのiMovieでビデオクリップからオーディオを追加する](https://support.apple.com/ja-jp/guide/imovie-iphone/kna60516e1c7/ios)
- [e-Gov法令検索：著作権法](https://laws.e-gov.go.jp/law/345AC0000000048)
- VideoLAN：[VLC](https://www.videolan.org/vlc/){: hreflang="en"}（英語）、[変換の手順](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"}（英語）、[変換プロファイル](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"}（英語）、[日本語版の表示名](https://github.com/videolan/vlc/blob/3.0.x/po/ja.po){: hreflang="en"}（英語）
- [FFmpegのマニュアル](https://ffmpeg.org/ffmpeg.html){: hreflang="en"}（英語）
