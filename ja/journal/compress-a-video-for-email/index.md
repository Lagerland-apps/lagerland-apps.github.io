---
lang: ja
layout: journal
slug: compress-a-video-for-email
ref: /journal/compress-a-video-for-email/
permalink: /ja/journal/compress-a-video-for-email/
translated_from: 2026-12-20
last_updated: 2026-12-24
date: 2026-12-24
title: "動画をメールで送る方法：添付の上限と、収めるための圧縮の計算"
seo:
  title: "動画をメールで送る方法｜上限と圧縮"
  description: "動画をメールで送るには、添付の上限の4分の3ほどまで小さくします。上限25MBのGmailなら約18MBです。キャリアメールの上限と、ビットレートの計算も載せました。"
  keywords:
    - "動画 メール 送る"
    - "動画 メール 送れない"
    - "動画 容量 大きい 送る"
    - "動画 を メール で 送る gmail"
    - "動画 を メール で 送る 方法 iphone"
    - "au メール 動画 送れない"
lede: "メールには1通ごとの容量の上限があり、動画はすぐに超えてしまいます。どこまで小さくすれば届くかと、圧縮では追いつかない長さが分かれば、添付かリンクかを決められます。"
quick_answer: "動画をメールで送るには、添付の上限の4分の3ほどまで小さくします。個人のGmailは上限25MBなので約18MB、OutlookとiCloudメールは20MBなので約15MBが目安です。auのメールは3MB、ドコモメールは約10MBまでです。収まらない長さの動画は、5GBまで送れるMail Dropなどのリンクで渡します。"
excerpt: "メールごとの添付の上限と、30秒から5分の動画に使えるビットレートを表にまとめました。"
faq:
  - q: "Gmailで送れる動画の大きさは最大どれくらいですか？"
    a: "個人のGmailアカウントは、1通の添付ファイルの合計が25MBまでです。仕事用や学校用のアカウントでは、Google Workspaceの管理者が上限を決めます。上限を超えた添付は外され、Googleドライブのリンクに変わります。添付は送信時に大きくなるので、ファイルのまま届けたいなら約18MBを目安にしてください。"
  - q: "上限より小さいのに、動画が送れないのはなぜですか？"
    a: "よくある理由は3つです。添付ファイルは送る前にBase64に変換され、MicrosoftのExchangeの資料によると約33%大きくなります。Outlookの20MBのように、上限にメール本文の分が含まれることもあります。受け取る側のサーバーの上限が自分の側より小さい場合もあり、Exchangeの既定値は10MBです。"
  - q: "目標の容量に合わせたビットレートはどう計算しますか？"
    a: "目標の容量（MB）に8,000を掛けてキロビットにし、動画の秒数で割ると、全体のビットレート（kbps）が出ます。そこから音声の分を引いた残りが映像の分です。90秒の動画を18MBにするなら、144,000÷90で1,600kbps、音声の128kbpsを引いて約1,470kbpsになります。"
  - q: "メールで送る動画はH.264とHEVCのどちらがいいですか？"
    a: "相手が新しいAppleのデバイスを使っていると分かっている場合を除き、H.264のMP4が無難です。HEVCはH.264より圧縮率が高く、同じ容量ならきれいに見えますが、添付を何で開くかは送る側には選べません。H.264なら、ほとんどの環境で再生できます。"
  - q: "長すぎて小さくしきれない動画はどうすればいいですか？"
    a: "リンクで送ります。AppleのMail Dropは5GBまで対応し、リンクの期限は30日です。Gmailは、25MBを超える添付を自動でGoogleドライブのリンクに変えます。5分の動画を15MBに収めると映像は約270kbpsしか使えず、YouTubeが360pに推奨する値の4分の1ほどです。"
  - q: "MediaKitは動画を指定の容量に圧縮できますか？"
    a: "できます。「圧縮」のモードで「目標サイズ」を選び、KB、MB、GBで入力します。MediaKitは長さと音声の分からビットレートを計算し、書き出したファイルの容量を測って、外れていれば補正してもう一度書き出します。目標まで小さくできないときは、エラーを出して停止します。処理はiPhone、iPad、Macの中で行われ、動画の圧縮は、最初の3日間が過ぎても無料で使える5つのツールの1つです。"
mentioned_apps:
  - mediakit
read_time: "約9分で読めます"
---

動画をメールで送るには、添付の上限の4分の3ほどまで小さくしてから添付します。個人のGmailなら約18MB、OutlookとiCloudメールなら約15MBが目安です。YouTubeが1080pのアップロードに推奨する8Mbpsでは1分の映像が60MBになり、Gmailに添付できる量の2倍を超えます。上限を確かめ、そこに収まるビットレートを計算し、書き出し直すという順に進めます。

## メールで送れる動画の上限は？

| サービス | 上限 | 数える範囲 | 超えた場合 |
|---|---|---|---|
| Gmail（個人） | 25MB | 1通の添付の合計 | Googleドライブのリンクに置き換え |
| Yahoo!メール | 25MB | 本文と添付の合計 | ストレージサービスの共有を案内 |
| Outlook（Outlook.comなど） | 20MB | 添付とメール本体 | 圧縮かクラウドの共有リンクを案内 |
| Exchange（会社のメール） | 既定は10MB | メール全体（管理者が変更可） | 圧縮かクラウドの共有リンクを案内 |
| iCloudメール | 20MB | 送受信するメール | Mail Dropなら5GBまで |
| Mail Drop | 5GB | 添付を含むメール全体 | 送信不可 |
| ドコモメール | 約10MB | 本文や添付など | 送信不可 |
| auメール | 3MB | 本文を含む1通 | 送信不可 |
| ソフトバンクのEメール（i） | 3MB（MMSは2MB） | 1通の最大容量 | 送信不可 |

2026年12月24日時点の値です。出典は[Gmailヘルプ](https://support.google.com/mail/answer/6584?hl=ja)、[Yahoo!メールヘルプ](https://support.yahoo-net.jp/PccMail/s/article/H000007380)、[Outlookの案内](https://support.microsoft.com/ja-jp/office/send-large-files-with-outlook-8c698842-b462-4a4c-8d53-5c5dd04f77ef)、[iCloudメールの制限](https://support.apple.com/ja-jp/102198)、[Mail Dropの制限](https://support.apple.com/ja-jp/108329)、[ドコモメールの仕様](https://www.docomo.ne.jp/service/docomo_mail/about/)、[auのFAQ](https://www.au.com/support/faq/details/00/0000/000025/pg00002599/)、[ソフトバンクのFAQ](https://www.softbank.jp/support/faq/view/10724)です。auとソフトバンクはiPhone向けのページの値で、MMSの2MBはiPhone 5以降が対象です。

受け取る側にも上限があります。Microsoftの[Exchangeの資料](https://learn.microsoft.com/ja-jp/exchange/mail-flow/message-size-limits)によると、メールは送信者と受信者の両方の制限に収める必要があり、経路の中でいちばん小さい上限で決まります。たとえばauのメールサーバーは、1通3MBを超えるメールを[受信できません](https://www.au.com/mobile/service/attention/specification/)。Gmailからは送れる大きさでも、3MBを超えていればauのアドレスには届きません。

## 上限が25MBでも、25MBの動画は添付できない

メールは文字をやりとりする仕組みなので、添付の動画は送る前にBase64という形式の文字に変換されます。ファイルの3バイトが4文字になり、76文字以内で改行が入ります（[RFC 2045の6.8節](https://www.rfc-editor.org/rfc/rfc2045#section-6.8){: hreflang="en"}（英語））。実際に送られるメールは、手元のファイルより約3分の1大きくなる計算です。

上限を変換の前と後のどちらで測るかはサービスによって違い、一般向けのヘルプにはほとんど書かれていません。Exchangeの資料は、Base64で約33%増えるため、上限が64MBなら実際に送れるのは約48MBだと説明しています。Outlookの20MBには、メール本文の分も含まれます。

そこで、表の上限の4分の3を目安にします。

| 上限 | 目標のファイル容量 |
|---|---|
| 25MB（Gmail、Yahoo!メール） | 約18MB |
| 20MB（Outlook、iCloudメール） | 約15MB |
| 10MB（Exchangeの既定値、ドコモメール） | 約7.5MB |
| 3MB（au、ソフトバンクのEメール（i）） | 約2.2MB |

小さめに作っても画質が少し下がるだけですが、上限を超えると送れなかったり、添付のつもりがリンクに変わったりします。

## ビットレートの計算方法

ファイルの容量は、ビットレートと時間の掛け算で決まります。目標の容量から逆算する手順は次のとおりです。

1. 目標の容量（MB）に8,000を掛けてキロビットにする（1MBは1,000,000バイトとして計算）
2. 動画の秒数で割り、全体のビットレート（kbps）を出す
3. 音声の分を引く（ステレオは128kbpsが一般的、話し声なら64kbpsで十分）
4. 残りを映像のビットレートにする（コンテナの分として数%の余裕を残す）

90秒の動画を18MBにするなら、18×8,000で144,000キロビット、90秒で割って1,600kbpsです。音声の128kbpsを引くと、映像には約1,470kbpsが残ります。

よくある長さについて、音声128kbpsを引いた映像のビットレートを計算しました（10kbps未満は切り捨て）。

| 長さ | 2.2MB | 7.5MB | 15MB | 18MB |
|---|---|---|---|---|
| 30秒 | 450kbps | 1,870kbps | 3,870kbps | 4,670kbps |
| 1分 | 160kbps | 870kbps | 1,870kbps | 2,270kbps |
| 2分 | 10kbps | 370kbps | 870kbps | 1,070kbps |
| 5分 | 音声だけで超過 | 70kbps | 270kbps | 350kbps |

## 解像度とコーデックの選び方

ビットレートが足りるかどうかは、解像度によって変わります。[YouTubeの推奨設定](https://support.google.com/youtube/answer/1722171?hl=ja)は、標準的なフレームレートで1080pが8Mbps、720pが5Mbps、480pが2.5Mbps、360pが1Mbpsです。YouTubeは受け取った動画をエンコードし直すので高めの値ですが、解像度を下げると必要な量が大きく減ることは分かります。1080pの画素数は720pの2.25倍です。

大まかな目安として、映像に使える量がその解像度の推奨値の半分をかなり下回るなら、解像度を一段下げます。1分で18MB（2,270kbps）なら1080pより720p、7.5MB（870kbps）なら480p以下が向いています。結果を左右する設定はほかに3つあります。

- 音声のビットレート：話している人を映しただけの動画なら64kbpsに下げ、浮いた分を映像に回す。5分で15MBの場合、映像の分が4分の1近く増える
- フレームレート：60fpsは30fpsの2倍のコマにデータを分ける。YouTubeの推奨値も、48〜60fpsは24〜30fpsの約1.5倍
- コーデック：Appleによると[HEVCはH.264より圧縮率が高い](https://support.apple.com/ja-jp/116944)が、添付を開く環境は選べない。ほとんどの環境で再生できるのはH.264のMP4

Appleの同じページには、HEVCに対応していないデバイスと共有するとき、H.264に自動で変換される場合があるとも書かれています。圧縮し直す動画なら、初めからH.264を選んでおくほうが確実です。

## iPhoneの標準アプリで小さくするには

Appleが[案内している方法](https://support.apple.com/ja-jp/127765)は、無料のiMovieで解像度を下げて書き出すものです。iMovieの新しいプロジェクトに動画を入れ、共有ボタンから「ビデオを保存または共有」、「オプション」と進み、「720」「540」「360」などを選びます。iOS 26以降のiPhone 12以降を対象にした手順なので、それより前の機種では画面が違うことがあります。

書き出した動画の大きさは、1分あたり720pで19〜27MB、540pで12〜16MB、360pで6〜9MBが目安です。Gmail向けに18MBに収めるなら、1分の動画で540p以下になります。解像度と画質の関係は[画質を落とさず圧縮する方法](/ja/journal/compress-video-without-losing-quality/)で説明しています。

## リンクで送るほうがいい場合

5分の動画を15MBに収めると、映像に使えるのは270kbpsです。YouTubeが360pに推奨する値の4分の1ほどで、ここまで来ると圧縮より、リンクで渡すほうが相手も見やすくなります。上限が3MBのキャリアメールでは、30秒の動画でも450kbpsしか残りません。

- Mail Drop：Appleの「メール」アプリやiCloudメールで、5GBまでのファイルをダウンロード用のリンクにして送る。提供元の上限を超えるメールを送ろうとすると、使うかどうかを尋ねられる。期限は30日
- Gmail：25MBを超える添付が自動でGoogleドライブのリンクになる
- Outlook：圧縮するか、クラウドストレージから共有する

リンクなら相手は元の画質のまま受け取れます。そのかわり、有効な間はサーバーにコピーが残ります。LINEでやりとりしている相手なら、[LINEで長い動画を送る方法](/ja/journal/send-long-videos-on-line/)もあります。

## MediaKitで目標の容量に合わせる

当スタジオのアプリ[MediaKit](/ja/apps/mediakit/)は、ここまでの計算と書き出しをiPhone、iPad、Macの中で行い、動画をアップロードしません。動画の圧縮は、最初の3日間が過ぎても無料で使える5つのツールの1つです（1ファイルずつ）。

1. 動画を追加する。Macではウインドウにドラッグし、iPhoneとiPadでは「写真」や「ファイル」から選ぶか、ほかのアプリの共有シートから送る
2. 「圧縮」を選び、「モード」を「目標サイズ」にする
3. 4分の3の表にある容量を入力する（Gmailなら18、単位はMB）。MediaKitも1MBを1,000,000バイトとして数える
4. 「詳細」を開き、ビットレートの表に合わせて「最大解像度」を選ぶ。「コーデック」はH.264のままにし、話し声が中心なら「オーディオビットレート」を「64kbps（音声）」にする
5. 「実行」を押し、添付する前に書き出した容量を確かめる

目標サイズを指定すると、MediaKitは動画の長さで割って音声の分を引き、さらに3%の余裕を残して書き出します。できたファイルの容量を測り、外れていればビットレートを補正してもう一度書き出します。目標を超えたファイルを渡すことはなく、収められないときはエラーを出して停止します。4Kや1440pの動画では「最大解像度」が初めから1080pになっているので、目標が小さいときはさらに下げてください。WebMには対応していません。

ほかのアプリと比べたいときは、[HandBrakeとの比較](/ja/alternatives/handbrake/)と、iPhone用の[Compress Videos & Resize Videoとの比較](/ja/alternatives/compress-videos-resize-video/)をご覧ください。ファイルを他人のサーバーに送らない理由は[以前の記事](/journal/your-photos-shouldnt-ride-the-elevator/){: hreflang="en"}（英語）、MediaKitのほかのツールは[こちらの記事](/journal/every-media-tool-already-on-your-mac/){: hreflang="en"}（英語）で取り上げています。

## 出典

2026年12月24日に確認。

- [Gmailヘルプ：添付ファイルの上限](https://support.google.com/mail/answer/6584?hl=ja)
- [Yahoo!メールヘルプ：メール1通の容量制限](https://support.yahoo-net.jp/PccMail/s/article/H000007380)
- [Microsoft：Outlookで大きいファイルを送る](https://support.microsoft.com/ja-jp/office/send-large-files-with-outlook-8c698842-b462-4a4c-8d53-5c5dd04f77ef)
- [Microsoft：Exchange Serverのメッセージサイズの制限](https://learn.microsoft.com/ja-jp/exchange/mail-flow/message-size-limits)
- [Apple：iCloudメールの送信制限](https://support.apple.com/ja-jp/102198)、[Mail Dropの制限](https://support.apple.com/ja-jp/108329)
- [NTTドコモ：ドコモメールのサービス仕様](https://www.docomo.ne.jp/service/docomo_mail/about/)
- [au：メールの送信ができないとき（iPhone）](https://www.au.com/support/faq/details/00/0000/000025/pg00002599/)、[メールサーバの技術仕様](https://www.au.com/mobile/service/attention/specification/)
- [ソフトバンク：「Eメール（i）」と「MMS」の違い](https://www.softbank.jp/support/faq/view/10724)
- [RFC 2045](https://www.rfc-editor.org/rfc/rfc2045#section-6.8){: hreflang="en"}（英語）
- [YouTubeヘルプ：おすすめのエンコード設定](https://support.google.com/youtube/answer/1722171?hl=ja)
- [Apple：HEIF／HEVCメディアを扱う](https://support.apple.com/ja-jp/116944)、[iPhoneでビデオを圧縮する](https://support.apple.com/ja-jp/127765)
