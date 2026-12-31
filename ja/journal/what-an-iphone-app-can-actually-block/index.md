---
lang: ja
layout: journal
slug: what-an-iphone-app-can-actually-block
ref: /journal/what-an-iphone-app-can-actually-block/
permalink: /ja/journal/what-an-iphone-app-can-actually-block/
translated_from: 2026-11-08
last_updated: 2026-12-24
date: 2026-12-24
title: "iPhoneのアプリ制限で止められるものと、仕組み上止められないもの"
seo:
  title: "iPhoneのアプリ制限：かけ方と仕組み、解除方法"
  description: "iPhoneのアプリ制限は、制限アプリを使ってもブロックするのはiOSです。アプリとSafariのサイトは止められ、通知とほかの端末は止められません。設定で許可を取り消せば約15秒で外れます。"
  keywords:
    - "iphone アプリ 制限"
    - "iphone アプリ 制限 解除"
    - "iphone アプリ 制限 パスワード"
    - "iphone アプリ 制限 時間帯"
    - "iphone アプリ 制限かける"
    - "iphone サイト ブロック"
    - "iphone アプリ 制限 設定"
lede: "App Storeの制限アプリは、自分ではアプリを1つもブロックできません。Appleが公開する3つのフレームワークを通して、iOSにブロックを頼んでいます。選んだアプリの名前が制限アプリに見えないのも、通知が届き続けるのも、解除する道が必ず残るのも、この仕組みのためです。"
quick_answer: "iPhoneのアプリ制限は、「設定」の「スクリーンタイム」か、App Storeの制限アプリでかけます。どちらも、実際にブロックするのはiOSです。止められるのは、選んだアプリやカテゴリ、Safariで開くWebサイトです。通知やほかの端末は止められず、制限アプリの許可を「設定」で取り消すと、約15秒ですべて外れます。自分で管理するiPhoneに、絶対に解除できない制限はありません。"
excerpt: "制限アプリがiPhoneで止められるものと止められないもの、制限を外す方法と、それにかかる時間を並べました。"
faq:
  - q: "iPhoneでInstagramをブロックできますか？"
    a: "できます。制限アプリはAppleのManagedSettingsを使って、Instagramを開こうとするとブロック画面が出て起動しない状態にできます。Webコンテンツも選んでおけば、Safariのinstagram.comも同じように止まります。Instagramの通知は届き続け、iPadやパソコンのInstagramも止まりません。また、「設定」で制限アプリの許可を取り消すと、すべてのブロックが一度に外れます。"
  - q: "絶対に解除できないアプリ制限アプリはありますか？"
    a: "自分のiPhoneで使うものにはありません。Appleが、許可を取り消す操作を必ず持ち主の手に残しているからです。「設定」でFamily Controlsの許可を取り消すと、制限アプリの持つトークンは無効になり、すべてのブロックが外れます。制限アプリは、自分が削除されるのを防いだり、計算問題や待ち時間を挟んだりはできますが、永久に残ることはできません。例外は、ほかの人がスクリーンタイムのパスコードを持っている端末です。それは自分での制限ではなく、ペアレンタルコントロールにあたります。"
  - q: "Family Controls APIとは何ですか？"
    a: "AppleのスクリーンタイムAPIの入口になるフレームワークです。役割は2つあります。1つは許可を求めることで、自分を制限する個人用と、ファミリー共有の保護者が子どもを管理する子ども用があります。もう1つは、アプリ、カテゴリ、Webドメインを選ぶシステムの画面FamilyActivityPickerを出すことです。選んだ結果は、中身のわからないトークンの集まり（FamilyActivitySelection）で返ります。App Storeで配信するには、Appleに申請して認められる特別な権限が必要です。"
  - q: "アプリ制限はインターネットがなくても動きますか？"
    a: "Family Controlsを使う制限アプリは動きます。ブロックの状態はiPhone内のManagedSettingsStoreにあり、iOSが適用するので、機内モードでも変わりません。DNSやVPNのフィルタは逆です。通信しか見ていないため、オフラインで動くアプリや端末に保存済みの内容には効かず、「設定」でプロファイルをオフにすると外れます。"
  - q: "制限アプリには、何をブロックしたかが見えますか？"
    a: "見えません。開発者の約束ではなく、iOSがそう作られています。Appleの選択画面が返すのはトークンだけで、Appleの開発者向け資料は、これを正体を明かさない表現だと説明しています。制限アプリはトークンを保存し、ブロックをかけるときにManagedSettingsへ渡します。アプリの識別子も表示名も受け取らないので、記録することも、売ることも、漏らすこともできません。"
  - q: "スクリーンタイムと制限アプリはどちらがいいですか？"
    a: "無料で始めるならスクリーンタイム、解除の条件を変えたいなら制限アプリが向いています。スクリーンタイムは、「デバイス間で共有」をオンにすれば同じApple Accountの端末すべてに効き、ほかの人に決めてもらったパスコードでロックもできます。弱点は、自分で決めたパスコードや、制限を無視するボタンで抜けられることです。制限アプリは同じiOSの仕組みを使いますが、解除の条件を変えられ、ブロック画面にも役立つ情報を出せます。両方を使うのがいちばん合う人も少なくありません。"
mentioned_apps:
  - earnlock
read_time: "約16分で読めます"
---
iPhoneのアプリを制限するには、「設定」の「スクリーンタイム」を使うか、App Storeの制限アプリを入れます。どちらの場合も、実際にブロックするのはiOSです。

制限アプリが裏で見張っていて、Instagramが開いたら止める。そう思われがちですが、App Storeのアプリにそんなことはできません。ほかのアプリが開かれたことを知る手段も、見張るためにバックグラウンドで動き続ける手段もなく、ほかのアプリの上には1ピクセルも描けません。制限アプリはどれも、Appleが2021年に公開し、その後少しずつ広げてきた3つのフレームワークを通して、iOSにブロックを頼んでいます。

制限アプリに何ができるか、いくら払っても何ができないか、どうすれば解除できるか。すべてこの仕組みで決まります。最後の1つは、App Storeのスクリーンショットにはまず出てきません。

## アプリを入れずにiPhoneのアプリ制限をかけるには？

iOS 27では、「設定」＞「スクリーンタイム」の[「許容時間」と「スクリーンタイムのスケジュール」](https://support.apple.com/ja-jp/guide/iphone/iphb0c7313c9/ios)を使います。どちらも、すべてのApple端末がバージョン27以降であることが条件です。

- **使う時間を制限する：**「許容時間」で、「ゲーム」や「ソーシャルメディア」などのカテゴリごとに1日の時間を決めます。
- **使える時間帯を制限する：**「スクリーンタイムのスケジュール」で「スケジュール」をオンにし、「スケジュールを追加」から時間枠を作ります。

iOS 26では[「アプリ使用時間の制限」と「休止時間」](https://support.apple.com/ja-jp/guide/iphone/iphb0c7313c9/26/ios/26)という名前で、アプリを1つずつ選んで制限することもできます。標準の設定では、制限に達しても無視できます。休止時間中にアプリを開けないようにするには、スクリーンタイムのパスコードを設定し、「休止時間中にブロック」をオンにします。

アプリをFace IDやパスコードで守りたいなら、[ホーム画面でアプリを長押し](https://support.apple.com/ja-jp/guide/iphone/iph00f208d05/ios)して「Face IDを必要にする」を選びます（機種によってはTouch IDかパスコード）。人にiPhoneを渡すときには役立ちますが、自分の顔では開くので、使いすぎの対策にはなりません。

細かい手順は[iPhoneのスクリーンタイムを制限する方法](/ja/guides/iphone-screen-time-limits/)に、設定したのに効かないときの確認は[スクリーンタイムができないときの対処](/ja/journal/screen-time-not-working/)にあります。

## iPhoneでアプリを止めている仕組み

使われるのは3つのフレームワークで、まとめてスクリーンタイムAPIと呼ばれます。発表はWWDC21の[Meet the Screen Time API](https://developer.apple.com/videos/play/wwdc2021/10123/){: hreflang="en"}（英語）でした。4つ目のManagedSettingsUIは、ブロック画面の見た目だけを受け持ちます。

| フレームワーク | 役割 | 開発者が使う型 | できないこと |
|---|---|---|---|
| [FamilyControls](https://developer.apple.com/documentation/familycontrols){: hreflang="en"}（英語） | 許可を得て、アプリを選んでもらう | `AuthorizationCenter`、[`FamilyActivityPicker`](https://developer.apple.com/documentation/familycontrols/familyactivitypicker){: hreflang="en"}（英語）、[`FamilyActivitySelection`](https://developer.apple.com/documentation/familycontrols/familyactivityselection){: hreflang="en"}（英語） | 選ばれたアプリの名前をコードに伝えること |
| [ManagedSettings](https://developer.apple.com/documentation/managedsettings){: hreflang="en"}（英語） | 制限をかける | `ManagedSettingsStore`、[`ShieldSettings`](https://developer.apple.com/documentation/managedsettings/shieldsettings){: hreflang="en"}（英語）の`.applications`、`.applicationCategories`、`.webDomains`、[`ApplicationSettings`](https://developer.apple.com/documentation/managedsettings/applicationsettings){: hreflang="en"}（英語）の`denyAppRemoval` | 許可が取り消されたあとも制限を残すこと |
| [DeviceActivity](https://developer.apple.com/documentation/deviceactivity){: hreflang="en"}（英語） | 時間に関すること全般 | `DeviceActivityCenter`、`DeviceActivitySchedule`、[`DeviceActivityEvent`](https://developer.apple.com/documentation/deviceactivity/deviceactivityevent){: hreflang="en"}（英語）、`DeviceActivityMonitor` | コードを動かし続けること。拡張機能が動くのは、決まった出来事のときだけ |
| [ManagedSettingsUI](https://developer.apple.com/documentation/managedsettingsui/shieldconfiguration){: hreflang="en"}（英語） | ブロック画面の見た目を整える | `ShieldConfigurationDataSource`、`ShieldActionDelegate` | タイトル、サブタイトル、アイコン、最大2つのボタン以外を表示すること |

実際のアプリでの流れは短いものです。まず`AuthorizationCenter.shared`で許可を求めます。自分を制限するなら`.individual`、ファミリー共有の保護者なら`.child`です。次に選択画面を出し、返ってきたものを`ManagedSettingsStore`の`store.shield.applications`に入れます。`DeviceActivityCenter`に予定を登録しておくと、時間枠の区切りや使用時間のしきい値でiOSが`DeviceActivityMonitor`拡張機能を起こし、そこで保存内容を書き換えられます。

制限アプリの種類が見かけほど多くないのには、2つの理由があります。1つは権限です。Family Controlsを使うアプリには[`com.apple.developer.family-controls`](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls){: hreflang="en"}（英語）という権限が付き、App Storeで配信するにはAppleへの申請が必要です。もう1つは、`DeviceActivityMonitor`拡張機能が常駐しないことです。iOSが起こし、短い時間だけ動かして、また止めます。制限アプリが「常に」していると言う処理も、動く瞬間を決めているのはAppleです。

## 選んだアプリの名前は、制限アプリに伝わらない

APIの設計のうち、影響がいちばん大きいのがこの点です。アプリを選ぶ画面`FamilyActivityPicker`は、開発者のものではなくAppleのものです。別のプロセスで動き、iPhoneに入っているアプリを一覧にして、選ばれたものを`ApplicationToken`、`ActivityCategoryToken`、`WebDomainToken`というトークンにし、`FamilyActivitySelection`にまとめて返します。Appleの[`Token`](https://developer.apple.com/documentation/managedsettings/token){: hreflang="en"}（英語）の資料は、アプリやWebサイトの正体を明かさない表現だと説明しています。`ApplicationToken`のページによると、ユーザーの個人データに触れずにアプリを制限したり絞り込んだりするためのものです。

制限アプリが持つのは中身の読めないデータで、ブロックをかけるときにそれをManagedSettingsへ渡します。アプリの識別子も表示名も届かず、トークンから名前を割り出す方法もありません。トークンは受け取ったアプリでしか使えず、「設定」で許可を取り消した時点で無効になります。

だから、出会い系アプリや投資アプリをブロックしても、制限アプリはそれを記録できません。記録しないと約束しているのではなく、できない作りになっています。当スタジオがアプリを出してきたどの分野でも、これほど強いプライバシーの保証はほかにありません。

その代わり、この分野の開発者は全員、同じ不便を抱えます。

- 「よく使われるSNSをまとめてブロック」のような初期設定を用意できません。名前を指定できないからです。
- いまどのアプリをブロックしているかを、自分の画面の文章に書けません。
- 何かが選ばれているかどうかを、自分のデータから確かめられません。「ブロックされない」という問い合わせには、スクリーンショットを送ってもらいながら答えることになります。

開発者の便利さよりプライバシーを取ると決めたのはAppleです。当スタジオも、それが正しかったと考えています。

## 方法ごとに、何をブロックできる？

「アプリのブロック」として売られているものは、大きく5種類あります。止める場所がまったく違うので、価格よりもそこを見て選んでください。

| 方法 | ブロックできるもの | できないもの | 抜ける方法 | オフラインでの動作 | 向いている人 |
|---|---|---|---|---|---|
| **標準のスクリーンタイム**（[Appleの手順](https://support.apple.com/ja-jp/guide/iphone/iphbfa595995/ios)） | アプリとカテゴリの使用時間（iOS 27は「許容時間」、iOS 26以前は「アプリ使用時間の制限」）、使わない時間帯（iOS 27は「スクリーンタイムのスケジュール」、iOS 26以前は「休止時間」）、年齢制限のあるコンテンツ、Webコンテンツ。「デバイス間で共有」でほかの端末にも同期 | Appleのカテゴリにない区分での制限、独自の解除条件 | 自分のパスコードか、制限を無視するボタン | 動く | まだ試していない人。無料で、MacとiPadも対象 |
| **Family Controlsの制限アプリ**（Opal、one sec、ScreenZen、Jomo、EarnLock） | このiPhoneで選んだアプリとAppleのカテゴリ。対応アプリではSafariのWebドメインも | 通知、ほかの端末、許可を取り消したあとのすべて | アプリが用意した抜け道か、「設定」での許可の取り消し | 動く。状態は端末内にあり、iOSが適用 | 「待つ」「パスコードを入れる」以外の解除条件がほしい人 |
| **DNSやVPNのコンテンツフィルタ**（[NetworkExtension](https://developer.apple.com/documentation/networkextension){: hreflang="en"}（英語）） | システム全体のドメインや通信パターン。選んでいないアプリの通信も対象 | プロファイルがオフのときのモバイル通信、アプリ内の暗号化DNS、必要なサービスとCDNが同じもの | 「設定」でVPNをオフ（3タップほど） | 動かない。通信を見る仕組みのため | 特定のアプリより、広告や成人向けなどの種類をまとめて止めたい人 |
| **別の端末やロック箱**（ガラケー、タイマー付きの箱、BrickのNFCタグ） | 置いてきた端末のすべて | 周りにあるほかの画面 | 取りに行く | 動く | 執筆、食事、睡眠など、決まった場所と時間だけが問題の人 |
| **白黒表示とひと手間**（カラーフィルタ、集中モード、ホーム画面から外す） | なし。画面が地味になり、開くまでが遠くなるだけ | 本気で開こうとしたアプリすべて | 「設定」で3タップか、Spotlight | 動く | なんとなくアプリを開いて40分過ごしてしまう人。強い衝動には不向き |

選んでいないアプリにまで効くのは、DNSフィルタだけです。成人向けコンテンツの遮断には向きますが、「9時から17時はXを見ない」という使い方には向きません。また、VPNを使う方法にはAppleの審査ルールがかかります。[App Store Reviewガイドラインの5.4](https://developer.apple.com/jp/app-store/review/guidelines/)は、VPNアプリに`NEVPNManager`の使用と、組織として登録したデベロッパであることを求めています。コンテンツフィルタの権限も1件ずつの審査なので、この種のアプリは多くありません。

## iPhoneでInstagramをブロックできる？

できます。ただし、効く範囲は次の4つに分けて考えてください。

**アプリは確実に止まります。**選択画面でInstagramを選び、そのトークンを`store.shield.applications`に入れると、アイコンをタップしても起動せず、ブロック画面が出ます。裏で起動することも、更新することもありません。

**Webサイトもほぼ止まります。**Safariに効くのは`ShieldSettings.webDomains`です。選択画面でWebコンテンツも選んでおくと、Safariのinstagram.comもアプリと同じように止まります。ほかのブラウザや、アプリの中で開くWeb画面では効き方がまちまちなので、当てにしないほうが無難です。

**通知は止まりません。**ブロック画面が止めるのは起動で、通知は届きます。バッジやバナーを見て開いてしまうなら、集中モードのほうが合っています。両方を使う手もあります。例外はBrickで、[App Storeの説明](https://apps.apple.com/jp/app/id6448794069)には、選んだアプリとその通知を一時的にiPhoneから外すとあります。

**ほかの端末には効きません。**ブロックの情報はそのiPhoneの中だけにあり、iPadもMacも仕事用のパソコンも、そのまま使えます。Family Controlsは、macOSではこの仕組みに使える形で提供されていません。Macにも対応する制限アプリは、Macでは別の仕組みを使っています。

アプリを入れずに特定のサイトを止めるには、スクリーンタイムの[「コンテンツとプライバシーの制限」](https://support.apple.com/ja-jp/guide/iphone/iph3ff83f3b1/26/ios/26)を使います。iOS 26では、「Webコンテンツ」で「成人向けWebサイトを制限」を選び、「常に許可しない」にサイトを追加します。

## 絶対に解除できないアプリ制限はある？

自分で持って管理しているiPhoneには、ありません。Appleがわざとそうしています。App Storeのアプリに永久の制限を許せば、悪意のあるアプリが1本出ただけで、使えなくなるiPhoneが大量に出ます。だから、出口は必ず持ち主の手に残されています。

比べる意味があるのは、出るまでに何秒かかり、その手間が自分の役に立つかどうかです。手軽なものから順に並べます。

| 抜ける方法 | かかる時間の目安 | 失うもの | アプリにわかるか |
|---|---|---|---|
| 「どうしても必要」などのボタンを押す（ある場合） | 1〜2タップ、5秒未満 | なし | わかる（アプリ内の操作） |
| タイマーや深呼吸が終わるのを待つ | 5〜60秒 | 守りたかったはずの注意力 | わかる |
| 計算問題や長い文の入力をこなす | 20〜60秒 | 集中力。それが狙い | わかる |
| 制限アプリを削除する | 約10秒（`denyAppRemoval`が有効なら不可） | 設定、履歴、連続記録 | わからない（アプリが消えるため） |
| 「設定」でFamily Controlsの許可を取り消す | 場所を知っていれば約15秒 | すべてのブロック。トークンも無効 | わかる（[`authorizationStatus`](https://developer.apple.com/documentation/familycontrols/authorizationcenter/authorizationstatus){: hreflang="en"}（英語）で確認可能） |
| スクリーンタイム自体をオフにする | 約20秒 | 制限と使用履歴 | わかる |
| 端末を消去して復元する | 30分以上 | すべて | わからない |
| ほかの人にスクリーンタイムのパスコードを持ってもらう | 自分では抜けられない | 自由。重い代償だが、見合うこともある | 該当なし |

表の`denyAppRemoval`は、端末全体でアプリの削除を禁じる設定です。制限アプリがこれを使うと、いちばん手軽な出口がふさがります。許可の取り消しはアプリから見えるので、いつ抜けたかも記録できます。その情報を、本人に見せる記録のほかに使うべきではありません。

こう並べると、「絶対に解除できない」といううたい文句には中身がありません。制限アプリの違いは、開きたいと思ってから開くまでに何秒あるか、その何秒かで何かが手に入るかにあります。

## 解除の「値段」で制限アプリを選ぶ

[解除の代償は、アプリの外に置くべきだ](/journal/unlock-cost-outside-the-app/){: hreflang="en"}（英語）と以前書きました。アプリの中で自分が決めた代償は、開きたくてたまらないときの自分が、その場で値切れてしまうからです。APIの仕組みからも同じことが言えます。許可の取り消しはいつでも約15秒でできるので、壁の高さを比べても意味がありません。比べるのは、開けるために払う値段です。

払ったものは、あとの自分に返ってくるほうが得です。待つだけの解除では、守りたかった注意力を払って、何も残りません。体を動かす解除なら、払った分が生活のほかの場面で役に立ちます。

ほかの設計が間違っているわけではありません。当スタジオの方式では解けない悩みに合うものがあります。

**[one sec](/ja/alternatives/one-sec/)**は、アプリが開く前に、呼吸や一時停止、問いかけを挟みます。考えるより先に指がアイコンを押しているなら、固いロックよりこちらが合います。狙いが反射そのものだからで、条件を満たして開いたあとのロックは、反射には何もしてくれません。Androidでも使えます。当スタジオのアプリにAndroid版はありません。

**[Brick](/ja/alternatives/brick/)**は、NFCの専用機器にiPhoneをタッチする方式です。機器を家に置いて出かければ、外では取り消せません。この分野で、解除の手間が自分の許可したソフトではなく、物の形をしているのが特徴です。その分、買って、持ち歩いて、なくさないようにする必要があります。[Unpluq](/alternatives/unpluq/){: hreflang="en"}（英語）も同じ考え方で、サブスクと組み合わせて使います。

**[ScreenZen](/ja/alternatives/screenzen/)**は無料で、待ち時間がだんだん長くなります。無料であることは確かな強みで、EarnLockに買い切り{P_LIFETIME@earnlock}があっても、その差は埋まりません。**[Opal](/ja/alternatives/opal/)**と**[Jomo](/ja/alternatives/jomo/)**は当スタジオのアプリより作り込まれていて、JomoはiPhone、iPad、Macに対応しています。

## 歩いて解除するEarnLock

当スタジオのアプリ[EarnLock](/ja/apps/earnlock/)が使うのも、ほかと同じ3つのフレームワークで、Appleが公開していないことはしていません。違うのは解除の値段です。選んだアプリは、Appleのヘルスケアから読み取る1日の活動目標を達成するまでロックされます。目標の単位は、無料版が歩数、Premiumでは運動時間とアクティブカロリーも選べます。

目標の半分まで進むと一部のアプリが1日1回、約1時間開き、達成すれば深夜0時まですべて開きます。同じ選択画面で選んだWebサイトは、達成するまで開きません。ロック中のアプリを開くと、「アンロックまで2,026歩」のように残りが出ます。Appleの標準の画面は制限中だと告げるだけですが、残りの数字があれば、あとどれだけ歩けば開くのかがわかります。PremiumのApple Watchアプリは、Watch自身のヘルスケアデータを読み取って解放までの残りを示します。ロックするのはiPhoneです。目標の決め方は、[1日何歩歩けばいいか](/ja/journal/how-many-steps-a-day-to-aim-for/)を参考にしてください。

アプリかカテゴリ1つを歩数目標でロックする機能は無料です。Premiumは月額{P_MONTHLY@earnlock}、年額{P_YEARLY@earnlock}、または買い切り{P_LIFETIME@earnlock}です。

ここまでに挙げた限界は、EarnLockにもそのまま当てはまります。何をブロックしたかは見えず、通知も止めません。iPhone向けのアプリで、PremiumにはApple Watchアプリが付きますが、iPad版とMac版はありません。計算問題を解いて使う緊急解放は、あえて1日1回用意しています。出口のない道具は、結局削除されてしまうからです。そして「設定」で許可を取り消せば、すべてのブロックが外れ、EarnLockには何もできません。ここで名前を挙げたFamily Controlsのアプリはどれも同じなので、お金を払う前に頭に入れておいてください。データの扱いは、当スタジオのほかのアプリの分も含めて[透明性レポート](/ja/transparency/)にまとめています。

## 出典

2026年12月24日に確認。

- [Apple：iPhoneのスクリーンタイムにスクリーンタイムのスケジュールと許容時間を設定する](https://support.apple.com/ja-jp/guide/iphone/iphb0c7313c9/ios)
- [Apple：iPhoneのスクリーンタイムにスケジュールを設定する（iOS 26）](https://support.apple.com/ja-jp/guide/iphone/iphb0c7313c9/26/ios/26)
- [Apple：iPhoneで自分のスクリーンタイムを設定する](https://support.apple.com/ja-jp/guide/iphone/iphbfa595995/ios)
- [Apple：iPhoneでアプリをロックする/非表示にする](https://support.apple.com/ja-jp/guide/iphone/iph00f208d05/ios)
- [Apple：iPhoneでアプリ、アプリのダウンロード、Webサイト、購入をブロックする（iOS 26）](https://support.apple.com/ja-jp/guide/iphone/iph3ff83f3b1/26/ios/26)
- [Apple：App Store Reviewガイドライン](https://developer.apple.com/jp/app-store/review/guidelines/)
- [Brickの日本のApp Storeのページ](https://apps.apple.com/jp/app/id6448794069)
