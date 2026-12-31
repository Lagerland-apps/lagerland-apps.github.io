---
lang: ja
layout: journal
slug: h264-or-h265
permalink: /ja/journal/h264-or-h265/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "H.264とH.265（HEVC）の違いとiPhoneでの選び方"
seo:
  title: "H264とH265の違い｜画質・容量・再生環境"
  description: "H.265（HEVC）はH.264の半分のビットレートで足りるとされる圧縮方式です。容量を抑えるならH.265、相手の環境が分からないならH.264。iPhoneの設定とYouTubeの推奨も。"
  keywords:
    - h264 h265 違い
    - h264 h265 違い 画質
    - h264 h265 違い youtube
    - h264 h265 av1 違い
    - hevcとは
lede: "同じ動画でも、H.264とH.265のどちらで保存するかで、容量と再生できる機器が変わります。手元に残す動画と人に渡す動画では、向く方式が違います。"
quick_answer: "H264とH265の違いは圧縮効率です。国際電気通信連合（ITU）は、H.265（HEVC）ならH.264の半分のビットレートで足りると発表しています。同じくらいの画質で容量を抑えたいならH.265、相手の機器が分からないならH.264が無難です。YouTubeがアップロード用に勧めているのもH.264です。"
excerpt: "H.264とH.265（HEVC）の違いを、画質、容量、再生できる機器、iPhoneの設定で比べます。"
faq:
  - q: "H.264とH.265は画質が違いますか？"
    a: "同じビットレートならH.265が有利です。H.265は圧縮効率が高く、同等の画質をより少ない容量で保存できます。H.264の動画をH.265に変換しても、画質は上がりません。"
  - q: "HEVCとは何ですか？"
    a: "H.265の別名で、High Efficiency Video Codingの略です。iPhoneの「高効率」で撮ったビデオはこの形式になります。"
  - q: "YouTubeにはどちらでアップロードすればいいですか？"
    a: "H.264です。YouTubeヘルプは、MP4にH.264の映像とAAC-LCなどの音声を入れた形を勧めています。"
  - q: "AV1とは何ですか？"
    a: "Alliance for Open Mediaが開発した、特許使用料のかからない方針の新しいコーデックです。同団体は、ほかの方式より圧縮効率が30%高いとしています。"
mentioned_apps:
  - mediakit
read_time: "約4分で読めます"
---
H.264とH.265（HEVC）は、どちらも動画の圧縮方式（コーデック）です。H.265のほうが圧縮効率が高く、同じくらいの画質なら容量が小さくなります。その代わり、古い機器やソフトでは再生できないことがあります。

| | H.264 | H.265 |
|---|---|---|
| 別名 | AVC | HEVC |
| 必要なビットレート | 基準 | H.264の半分（ITUの発表） |
| Apple製品での再生 | 対応 | iOS 11以降、macOS High Sierra 10.13以降 |
| Windowsメディアプレーヤー | 標準で対応 | 拡張機能を追加 |
| iPhoneのカメラ設定 | 「互換性優先」 | 「高効率」 |
| 向く用途 | 人に渡す動画、投稿 | 手元に残す動画 |

## HEVCとは？H.265との関係

HEVCはH.265の別名で、2つは同じ規格です。ITUは2013年1月の[発表](https://www.itu.int/net/pressoffice/press_releases/2013/01.aspx){: hreflang="en"}（英語）で、前の世代のH.264に比べて半分のビットレートで足りると説明しました。Appleも、HEVCはH.264より圧縮率が高く、同等の画質で[容量を抑えられる](https://support.apple.com/ja-jp/116944)としています。

「mp4」や「mov」は映像を入れるファイルの形式で、圧縮方式とは別のものです。拡張子が同じmp4でも、中の映像はH.264のこともH.265のこともあります。

## 画質と容量はどう変わる？

同じ画質を目指すなら、H.265のほうがビットレートを低くでき、容量が減ります。同じビットレートなら、画質はH.265が有利です。

すでにH.264で撮った動画をH.265に変換すると容量は減らせますが、画質は良くなりません。映像を作り直す変換は、多くの場合[画質が下がります](https://ffmpeg.org/ffmpeg.html){: hreflang="en"}（英語）。元のファイルは残しておくと安心です。

解像度ごとの容量は[iPhoneの動画の容量の目安](/ja/journal/iphone-video-file-size/)、変換で画質を保つ設定は[動画の圧縮で画質を落とさないコツ](/ja/journal/compress-video-without-losing-quality/)で説明しています。

## iPhoneのH.264とH.265の設定

「設定」＞「カメラ」＞「フォーマット」で切り替えます。「高効率」ならHEVC、「互換性優先」ならH.264で撮影します。HEVCで撮れるのは、[iPhone 7以降](https://support.apple.com/ja-jp/116944)などです。

再生と編集は、iOS 11以降とmacOS High Sierra 10.13以降が対応しています。一部の古い機器では解像度とフレームレートによって制約がありますが、1080p、60fps以下なら幅広く再生できます。

HEVCで撮った動画をあとからH.264にするなら、MacのQuickTime Playerで開き、「ファイル」＞「書き出す」で「互換性重視（H.264）」を選びます。

## WindowsでH.265を再生するには

Windowsメディアプレーヤーは、H.264に標準で対応しています。H.265はMicrosoft Storeの[HEVCビデオ拡張機能](https://support.microsoft.com/ja-jp/windows/codecs-in-media-player-d5c2cdcd-83a2-4805-abb0-c6888138e456)を追加すると再生できます。相手がWindowsを使っているかもしれないなら、H.264で渡すほうが確実です。

## YouTubeに投稿するならどちら？

[YouTubeヘルプ](https://support.google.com/youtube/answer/1722171?hl=ja)が勧めるのは、MP4にH.264（ハイプロファイル）の映像と、AAC-LCやOpusなどの音声を入れたファイルです。推奨ビットレートは、1080pの24〜30fpsで8Mbps、4Kの24〜30fpsで35〜45Mbpsです（SDRの場合）。

## AV1との違い

AV1は、[Alliance for Open Media](https://aomedia.org/av1-features/){: hreflang="en"}（英語）が開発したコーデックです。特許使用料を取らない方針で、同団体はほかの方式より圧縮効率が30%高いとしています。

対応は機器やソフトによって違います。iPhone 15 Proは[仕様](https://support.apple.com/ja-jp/111829)でAV1の再生に対応していますが、撮影のフォーマットはHEVC、H.264、ProResです。Windowsメディアプレーヤーでは、AV1ビデオ拡張機能の追加が必要です。

## MediaKitでH.264とH.265を変換する

当スタジオのアプリ[MediaKit](/ja/apps/mediakit/)は、iPhone、iPad、Macの中で動画をH.264、HEVC、ProResに変換します。動画の変換は最初の3日間なら支払いなしで使え（1回の実行につき書き出し1件）、その後はPro（月額{P_MONTHLY@mediakit}、年額{P_YEARLY@mediakit}、買い切り{P_LIFETIME@mediakit}）が必要です。AV1での書き出しには対応していません。

入れ物だけを変えたいなら、[MOVをMP4に変換する方法](/ja/journal/mov-to-mp4/)で足ります。

## 出典

2026年12月24日に確認。

- [New video codec to ease pressure on global networks（ITU）](https://www.itu.int/net/pressoffice/press_releases/2013/01.aspx){: hreflang="en"}（英語）
- [Apple製のデバイスでHEIF／HEVCメディアを扱う（Apple）](https://support.apple.com/ja-jp/116944)
- [iPhone 15 Proの仕様（Apple）](https://support.apple.com/ja-jp/111829)
- [Windowsメディアプレーヤーのエラーのトラブルシューティング（Microsoft）](https://support.microsoft.com/ja-jp/windows/codecs-in-media-player-d5c2cdcd-83a2-4805-abb0-c6888138e456)
- [YouTubeにアップロードする動画におすすめのエンコード設定（YouTubeヘルプ）](https://support.google.com/youtube/answer/1722171?hl=ja)
- [AV1 Features（Alliance for Open Media）](https://aomedia.org/av1-features/){: hreflang="en"}（英語）
- [ffmpeg Documentation（FFmpeg）](https://ffmpeg.org/ffmpeg.html){: hreflang="en"}（英語）
