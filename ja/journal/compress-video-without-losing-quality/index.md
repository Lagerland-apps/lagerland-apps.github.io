---
layout: journal
slug: compress-video-without-losing-quality
permalink: /ja/journal/compress-video-without-losing-quality/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "動画の圧縮で画質を落とさないコツ：HEVC、解像度、ビットレート"
seo:
  title: "動画の圧縮で画質を落とさない方法"
  description: "動画の圧縮では画質が多少落ちます。差を目立たなくするには、不要な部分を切り、見る画面に合う解像度にし、HEVCで書き出します。4Kと1080pの容量の目安つき。"
  keywords:
    - "動画 圧縮 画質"
    - "動画 圧縮 画質落とさず"
    - "動画 圧縮 画質落とさず iphone"
    - "動画 圧縮 画質そのまま"
    - "動画 圧縮 画質落ちる"
    - "動画 圧縮 画質 そのまま 無料"
lede: "動画の容量を減らすと、映像の情報もいくらか失われます。どこから削ると見た目に響きにくいのかを知っておけば、送る前や保存する前に設定で迷いません。"
quick_answer: "動画を圧縮すると、画質は多少なりとも落ちます。差を目立たなくするには、不要な部分を先に切り、見る画面に合う解像度まで下げ、HEVCで書き出します。Appleの資料では4K/30fpsの動画は1分で175MB以上になることがあり、1080pの8Mbpsで書き出せば計算上は約61MBになります。"
excerpt: "画質の差が目立ちにくい圧縮の順番と、1分の動画がどこまで小さくなるかの計算をまとめました。"
faq:
  - q: "画質をまったく落とさずに動画を圧縮できますか？"
    a: "容量を大きく減らす圧縮では、画質も多少は落ちます。HandBrakeの公式資料は、DVDを劣化のない設定で書き出すと、かえって元より大きくなると説明しています。画質の設定を変えずに容量を減らせるのは、不要な場面を切って動画を短くする方法です。"
  - q: "iPhoneで画質を落とさず圧縮するには？"
    a: "不要な部分を写真アプリで切ってから、iMovieで1080pや720に書き出すか、圧縮アプリで目標サイズや画質を指定します。「高効率」で撮った動画は初めからHEVCなので、容量を減らすには解像度かビットレートを下げます。書き出したら、元の動画と同じ場面を見比べてください。"
  - q: "圧縮すると画質が落ちるのはなぜですか？"
    a: "1秒あたりのデータ量（ビットレート）を減らすと、映像の細部が捨てられるためです。ざらつきや細かい模様の多い映像ほど、画質を保つのに多くのデータが必要になります。"
  - q: "無料で圧縮できますか？"
    a: "できます。iPhoneではiMovie、MacではQuickTime Player、WindowsとMacではHandBrakeが無料です。MediaKitの動画の圧縮も、1ファイルずつならずっと無料で使えます。"
  - q: "H.264とHEVCはどちらが画質がいいですか？"
    a: "同じ容量なら、圧縮率の高いHEVCが有利です。AppleもHEVCはH.264より圧縮率が高く、容量を抑えながら同等の画質になるとしています。ただし、古い機器では再生できないことがあります。"
mentioned_apps:
  - mediakit
read_time: "約5分で読めます"
---

動画の画質を完全に保ったまま、容量だけを大きく減らすことは普通の圧縮ではできません。目標は、見比べても差が分からない程度に抑えることです。不要な部分を切る、解像度を見る画面に合わせる、効率のよいコーデックを選ぶ、ビットレートや品質を下げる、の順に試すと、画質への影響を小さくできます。

## 画質を落とさず圧縮する手順

1. 不要な前後を切る。長さが半分になれば、同じ設定のままで容量もほぼ半分になります。iPhoneの写真アプリでは、動画の「編集」で[両端をドラッグ](https://support.apple.com/ja-jp/guide/iphone/iph1d1344a2d/ios)して切れます
2. 解像度を下げる。HandBrakeの[資料](https://handbrake.fr/docs/en/latest/workflow/adjust-quality.html){: hreflang="en"}（英語）によると、画質の粗は大きい画面で近くから見るほど目立ちます。スマホで見るだけなら、4Kでなくても十分です
3. コーデックをHEVC（H.265）にする。AppleによるとHEVCは[H.264より圧縮率が高く](https://support.apple.com/ja-jp/116944)、容量を抑えながら同等の画質になります。相手の端末が対応しているかを先に確かめます
4. 品質やビットレートを少しずつ下げる。短い部分だけを書き出し、元の動画と同じ場面を見比べます

iPhoneの「高効率」で撮った動画は、初めからHEVCです。コーデックを変えても小さくならないので、解像度かビットレートを下げます。

## 1分の動画はどれくらい小さくなる？

| 圧縮前（1分） | 書き出しの設定 | 圧縮後（計算値） | 減る割合 |
|---|---|---|---|
| 4K/30fps、175MB以上 | 1080p、8Mbps | 約61MB | 約65%以上 |
| 4K/30fps、175MB以上 | 720p、5Mbps | 約38MB | 約78%以上 |
| 1080p、70〜105MB | 1080p、8Mbps | 約61MB | 約13〜42% |
| 1080p、70〜105MB | 720p、5Mbps | 約38MB | 約45〜63% |

圧縮前はAppleが公表している値で、1080pは[iPhoneの圧縮の案内](https://support.apple.com/ja-jp/127765)、4KはHEVCで撮った場合の[Final Cut Cameraの案内](https://support.apple.com/ja-jp/guide/final-cut-camera/dev14d309a3f/ios)から取りました。圧縮後は実測ではありません。映像のビットレートに音声の128kbpsを足して60秒を掛け、1MBを1,000,000バイトとして計算しています。

映像のビットレートは、[YouTubeがアップロード用に推奨する値](https://support.google.com/youtube/answer/1722171?hl=ja)です。H.264を前提にした設定なので、HEVCならもっと下げても画質を保ちやすくなります。iMovieで[720に書き出した場合](https://support.apple.com/ja-jp/127765)、Appleの目安は1分19〜27MBです。

## 圧縮すると画質が落ちるのはなぜ？

動画の圧縮は、映像の細部を捨てて容量を減らします。HandBrakeの[公式資料](https://handbrake.fr/docs/en/latest/technical/video-cq-vs-abr.html){: hreflang="en"}（英語）によると、DVDを細部を捨てない設定（RF 0）で書き出しても、元よりずっと大きくなるだけで見た目は変わりません。ざらつきの多い映像は、画質を保つのに高いビットレートが必要で、ファイルも大きくなりがちです。

容量と画質は、どちらかを決めるともう一方が動きます。送れる上限があるときは容量を指定し、手元に残す動画は画質を指定すると選びやすくなります。

## iPhoneで圧縮するには

Appleが案内しているのは、無料のiMovieに動画を入れ、[低い解像度で書き出す方法](https://support.apple.com/ja-jp/127765)です。撮影時の設定によっては画質が下がる場合があるとも書かれています。

これから撮る動画を小さくしたいときは、「設定」の「カメラ」で1080p HDより低い解像度にし、「HDRビデオ」をオフにして「高効率」を選びます。設定ごとの容量は[iPhoneの動画の容量](/ja/journal/iphone-video-file-size/)にまとめました。

## MacとWindowsで圧縮するには

MacのQuickTime Playerでは、[「ファイル」＞「書き出す」](https://support.apple.com/ja-jp/guide/quicktime-player/qtp20e395859/mac)で解像度を選びます。4Kか1080pなら、「ファイルサイズ重視」でHEVC、「互換性重視」でH.264になります。720pと480pはH.264だけです。書き出したファイルはMOVで、MP4にはできません。

画質を細かく調整したいときは、WindowsとMacで使える無料の[HandBrake](https://handbrake.fr/docs/en/latest/introduction/about.html){: hreflang="en"}（英語）があります。公式の説明が勧めるのは、画質を一定に保つ固定品質（RF）です。x264とx265では値が低いほど高画質で、推奨の範囲は1080pがRF 20〜24、4KがRF 22〜28です。まずプリセットの初期値で書き出し、物足りなければ値を少しずつ下げます。MediaKitとの違いは[HandBrakeとの比較](/ja/alternatives/handbrake/)にまとめました。

## H.264とHEVCの使い分け

相手の端末がHEVCに対応していると分かっているならHEVC、分からなければH.264が無難です。再生できる機器と容量の差は[H.264とH.265の違い](/ja/journal/h264-or-h265/)で、メールに添付できる大きさは[動画をメールで送る方法](/ja/journal/compress-a-video-for-email/)で説明しています。

## MediaKitで画質を確かめながら圧縮する

当スタジオのアプリ[MediaKit](/ja/apps/mediakit/)では、動画の圧縮を画質プリセットか目標サイズで指定します。実行前に出力サイズの予測が表示され、実行後は元の動画と左右に並べて画質を比べられます。処理はiPhone、iPad、Macの中で行われ、動画はアップロードされません。動画の圧縮は、最初の3日間が過ぎても1ファイルずつなら無料です。WebMには対応していません。

## 出典

2026年12月24日に確認。

- [Apple：iPhoneでビデオを圧縮する](https://support.apple.com/ja-jp/127765)、[HEIF／HEVCメディアを扱う](https://support.apple.com/ja-jp/116944)、[ビデオのトリミング](https://support.apple.com/ja-jp/guide/iphone/iph1d1344a2d/ios)
- [Apple：Final Cut Cameraのビデオフォーマット](https://support.apple.com/ja-jp/guide/final-cut-camera/dev14d309a3f/ios)
- [Apple：QuickTime Playerで書き出す](https://support.apple.com/ja-jp/guide/quicktime-player/qtp20e395859/mac)
- [YouTubeヘルプ：おすすめのエンコード設定](https://support.google.com/youtube/answer/1722171?hl=ja)
- [HandBrake：画質の調整](https://handbrake.fr/docs/en/latest/workflow/adjust-quality.html){: hreflang="en"}（英語）、[固定品質と平均ビットレート](https://handbrake.fr/docs/en/latest/technical/video-cq-vs-abr.html){: hreflang="en"}（英語）
