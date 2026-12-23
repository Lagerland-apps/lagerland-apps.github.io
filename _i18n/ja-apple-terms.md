# Apple's own Japanese names (ja, Japan)

Part of the language sheet `_i18n/ja.md`. Checked 2026-12-24 on 117 Apple Japan pages saved as text (`support.apple.com/ja-jp/...`: guides for iOS 27, watchOS 27, macOS 27, plus support articles; `www.apple.com/jp/...`), 4 extra pages fetched the same day with curl (iOS 26 Screen Time guides, Back Tap guide, one unknown ID that returned the guide's front page) and the saved Japanese product pages of our own apps (developer and seller names not recorded). Use these exactly; never invent an Apple name. Rows marked **not verified** have no Apple Japan source.

**URL shorthand:** `ig/ID` = https://support.apple.com/ja-jp/guide/iphone/ID/ios ; `ig26/ID` = https://support.apple.com/ja-jp/guide/iphone/ID/26/ios/26 ; `wg/ID` = https://support.apple.com/ja-jp/guide/watch/ID/watchos ; `mg/ID` = https://support.apple.com/ja-jp/guide/mac-help/ID/mac ; `a/NNNNNN` = https://support.apple.com/ja-jp/NNNNNN ; `jp/x` = https://www.apple.com/jp/x/ ; `store` = saved apps.apple.com/jp product pages.

## Things to know first

Counts are on the saved pages, repeated lines counted once; figures are guides (88) / support articles (22) / marketing (7).

1. **Address:** です・ます (ます。 2202 / 1059 / 353; である。 0). Steps say 「〜をタップします」 (422 / 96 / 0; 「タップしてください」 1 / 3 / 0); 「〜してください」 (212 / 72 / 2) for requests. Steps drop the pronoun. **Apple does write あなた** (29 / 11 / 218, mostly marketing); the sheet's rule of no あなた still stands. お客様 (0 / 15 / 4) is Apple's company voice in articles.
2. **No space between Japanese and Latin letters or digits:** after Japanese, unspaced 1150 / 497 / 746 vs spaced 2 / 113 / 3; after Latin, 2728 / 1169 / 1199 vs 91 / 234 / 0. The spaced hits in articles are largely older text such as a/102399.
3. **「」 around UI labels** (1740 / 649 / 112); built-in app names often take them too (「ヘルスケア」, 「ショートカット」), but 「ヘルスケアアプリ」, 「設定アプリ」 also appear bare. Curly “ ” (9 / 0 / 0) only nests inside 「」.
4. **Menu paths:** full-width ＞ with each part in 「」: 「設定」＞「プライバシーとセキュリティ」＞「トラッキング」 (」＞「 43 / 15 / 0; half-width 0 / 4 / 0).
5. **No final long vowel:** ユーザ 45 / 63 / 0 (ユーザー 0 / 1 / 8), デベロッパ 3 / 15 / 2 (デベロッパー 0), ブラウザ, サーバ, フォルダ, コンピュータ, ウインドウ (big イ; ウィンドウ 0).
6. **Full-width （）** (248 / 122 / 128); ！ almost never (0 / 0 / 1); no em or en dash (0 / 1 / 0); ranges use 〜 (9 / 2 / 0) and ～ (3 / 2 / 1).
7. **Web:** guides and marketing write ウェブ (103 / 6 / 15); support articles write Web (0 / 25 / 0).
8. **Traps:** **ビデオ**, never 動画 (0 hits); **ペースト** and コピー&ペースト; サブスクリプション, never サブスク (0); 心拍数範囲, not 心拍ゾーン (0); 心肺機能レベル (Cardio Fitness); 準備度 (Readiness); さまたげ低減 (Reduce Interruptions focus); おやすみモード (Do Not Disturb); 簡易アクセス (Reachability); 即時通知 (Time Sensitive); 時刻指定要約 (not 時間指定); 視差効果を減らす (Reduce Motion); 低電力モード; 心の状態 (State of Mind); iOS 27 Screen Time is スクリーンタイムのスケジュール and 許容時間, while iOS 26 was 休止時間 and アプリ使用時間の制限; App Store rows say アプリ内購入, support prose also アプリ内課金.

## Health and fitness

| English | Japanese as Apple writes it | Source | Note |
|---|---|---|---|
| Health (app) | **ヘルスケア**; ヘルスケアアプリ | ig/iphcae7451f3 ; a/108906 | |
| Apple Health | **Appleのヘルスケア** | jp/health | "Apple Health": 0 hits |
| Health tabs | **概要**, **ブラウズ** | ig/iphe3d379c32 ; a/108906 | Guide: 「概要」（「概要」が表示されていない場合は「ブラウズ」） |
| Pinned / Quick log | **ピン留め**, 「ピンで固定」, 「編集」; **クイック記録** | ig/iphe3d379c32 | a/108906 also has older 「よく使う項目」 |
| Highlights / Trends | ハイライト, トレンド | ig/iphe3d379c32 | |
| Health data / profile | ヘルスケアデータ; **ヘルスケアの詳細** | ig/iphcae7451f3 | |
| Health categories | **ヘルスケアのカテゴリ** | ig/iphe3d379c32 | |
| Health records | **ヘルスケアレコード** | ig/iphcae7451f3 | Not 診療記録 |
| Medical ID / Emergency SOS | **メディカルID** / **緊急SOS** | ig/iph08022b192 ; wg/apd58cd0b3f4 | |
| Sleep | **睡眠**; 睡眠スケジュール, 睡眠目標, 就寝準備 | a/108906 | |
| Sleep Focus | **「睡眠」集中モード** | a/108906 ; wg/crpxel1lvun9 | |
| Sleep Score | **睡眠スコア**（0～100）. Levels: **非常に低い** (0-40), **低い** (41-60), **普通** (61-80), **高い** (81-95), **非常に高い** (96+) | wg/apded441a669 ; a/108906 | |
| Sleep stages Awake / REM / Core / Deep | **覚醒 / レム睡眠 / コア睡眠 / 深い睡眠**; 睡眠ステージ | a/108906 ; wg/crpxel1lvun9 | |
| Sleep apnea notifications | 睡眠時無呼吸の通知 | wg/apd4e7713562 | |
| Heart rate / resting | **心拍数**; **安静時心拍数**; app 心拍数アプリ | a/120277 ; wg/apda88aefe4c ; ig/iphe3d379c32 | |
| Heart Rate Variability | **心拍変動（HRV）**; 回復時HRV (recovery) | jp/health ; a/120277 | |
| Heart rate zones | **心拍数範囲** | wg/apd897dccddf | |
| Respiratory rate | 呼吸数 | wg/apd15aa7ed96 | |
| ECG | **心電図アプリ**; 心電図 | a/120277 ; jp/health | |
| AFib History | **心房細動履歴**; 心房細動 | jp/health | |
| Irregular rhythm notifications | **不規則な心拍の通知**; high/low: 高心拍数／低心拍数の通知 | a/120276 | |
| Vitals | **バイタル** (バイタルアプリ) | wg/apd15aa7ed96 | |
| Readiness | **準備度** (準備度アプリ, 準備度スコア) | wg/flx4gnzby346 | Apple's feature; our apps keep their own labels |
| Training Load | **トレーニングの負荷** | wg/apde4c07a6cf | |
| Cardio Fitness | **心肺機能**; 心肺機能レベル | a/108790 | |
| VO2 max | **最大酸素摂取量（VO2 max）** | a/108790 ; jp/health | |
| Blood Oxygen | app **血中酸素ウェルネス** | wg/apdaf17aa5ef | |
| Wrist temperature | **手首皮膚温** | a/102674 ; wg/apd526d20feb | No の |
| Cycle Tracking | **周期記録** | wg/apd26429adf0 | |
| Mindfulness | app **マインドフルネス**; **リフレクト**, **呼吸** | wg/apd371dfe3d7 | |
| State of Mind | **心の状態** (category 心の健康状態) | ig/iph6a6decb13 | |
| Medications | **服薬** | ig/iph811670c81 ; wg/apd3dd24d78b | Button 「薬を追加」 |
| Walking Steadiness | **歩行安定性** | ig/iphff1bf03ed | |
| Mobility | 歩行データ | ig/iphbb8259c61 | Category label 歩行 (ig/iphe3d379c32 example) |
| Hearing / headphone levels | **聴覚**; ヘッドフォンの音量 | ig/iph0596a9152 | ヘッドフォン, not ヘッドホン |
| Noise | app **ノイズ** | wg/apd00a43a9cb | |
| Activity rings | **アクティビティリング** | ig/iph4c34a8a95 ; wg/apd3bf6d85a6 | |
| Move / Exercise / Stand | **ムーブ / エクササイズ / スタンド**; ムーブリング etc. | ig/iph4c34a8a95 | |
| Activity app (Watch) / Fitness app (iPhone) / Workout app | **アクティビティ** / **フィットネス** / **ワークアウト** | wg/apd3bf6d85a6 ; ig/ipha5dddb411 ; wg/apdd16e8761a | |
| Active calories / steps / flights | アクティブカロリー / 歩数 / 上った階数 | ig/iph4c34a8a95 | ig/iphbb8259c61: 上った階段の数 |
| Journal app | app **ジャーナル** | ig/iph9824e83ce | |
| Apple Fitness+ | Apple Fitness+ | jp/apple-fitness-plus | |

## System features

| English | Japanese as Apple writes it | Source | Note |
|---|---|---|---|
| Settings (iPhone) | **「設定」**; 設定アプリ | a/118428 ; ig/iph7c3d96bab | |
| System Settings (Mac) | **「システム設定」** | mg/mchlp1119 ; a/102426 | 「アップルメニュー ＞「システム設定」」 (guide), 「Appleメニュー」 also |
| Screen Time | **スクリーンタイム** | ig/iphbfa595995 | |
| Schedules (iOS 27) | **「スクリーンタイムのスケジュール」**; 「スケジュールを追加」, 「時間枠」 | ig/iphb0c7313c9 | |
| Time limits (iOS 27) | **「許容時間」**; 「カテゴリを管理」, 「アプリとウェブサイトのアクティビティ」, 「デバイス間で共有」, 「1日の平均」, 「スクリーンタイムを管理」 | ig/iphbfa595995 ; ig/iphb0c7313c9 | |
| Downtime (iOS 26) | **「休止時間」** | ig26/iphb0c7313c9 ; ig26/iphbfa595995 | |
| App Limits (iOS 26) | **「アプリ使用時間の制限」**, 「制限を追加」 | ig26/iphb0c7313c9 | iOS 26 writes 「アプリとWebサイトのアクティビティ」 |
| Always Allowed | **「常に許可」** | ig/iphb0c7313c9 ; ig26 pages | |
| Content restrictions / Screen Distance / passcode | 「コンテンツとプライバシーの制限」; 「画面との距離」; スクリーンタイムパスコード | ig/iph0596a9152 ; ig26 pages ; ig/iphb0c7313c9 | |
| Focus | **集中モード**; options 「仕事」, 「パーソナル」, 「睡眠」, 「おやすみモード」 | ig/iphd6288a67f | |
| Do Not Disturb | **おやすみモード** | ig/iphd6288a67f | |
| Reduce Interruptions | **「さまたげ低減」集中モード** | ig/iphd6288a67f ; ig/iph1fbe7d2b9 | |
| Home Screen / Lock Screen | **ホーム画面** / **ロック画面** | ig/iphd2fc8ce30 ; ig/iph4d0e6c351 | |
| Today View | **「今日の表示」** | ig/iphb8f1bf206 | |
| Widgets | **ウィジェット**; 「ウィジェットを追加」, ウィジェットギャラリー | ig/iphb8f1bf206 | |
| Smart Stack | **スマートスタック** | ig/iphb8f1bf206 ; wg/apdecf142fb9 | |
| Live Activities | **ライブアクティビティ** | ig/iph28f50d10d | |
| Dynamic Island | Dynamic Island | ig/iph28f50d10d | English |
| StandBy | **スタンバイ** | ig/iph878d77632 | |
| Control Center | **コントロールセンター** | ig/iph59095ec58 | |
| Notification Center | **通知センター** | ig/iph6534c01bc | |
| Notifications | **通知**; 「通知を許可」; 「優先度の高い通知」; 「時刻指定要約」; 「即時配信」; 通知の要約 | ig/iph7c3d96bab ; ig/iph1fbe7d2b9 | |
| Time Sensitive | **「即時通知」** | ig/iph7c3d96bab | |
| Complications / watch face | **コンプリケーション** ; **文字盤** | wg/apd00a43a9cb | |
| Action button | **アクションボタン** | ig/iphe89d61d66 ; wg/apda005904ef | |
| Siri | **Siri**; 「Hey Siri」; Siri AI（ベータ版） | a/105020 ; ig/iph83aad8922 | |
| Siri tips | not verified | | No 「Siriのヒント」 / 「Siriからの提案」 on any page |
| Apple Intelligence | Apple Intelligence | ig/iph1fbe7d2b9 ; jp/apple-intelligence | |
| Shortcuts | app **「ショートカット」** | ig/iph47e1c9d7d | |
| Back Tap | **背面タップ**（「設定」＞「アクセシビリティ」＞「タッチ」＞「背面タップ」）; 「ダブルタップ」「トリプルタップ」 | ig/iphaa57e7885 (fetched) | |
| Spotlight | Spotlight | ig/iph3c511548 ; mg/mh26783 | |
| Universal Clipboard | **ユニバーサルクリップボード** | a/102430 | |
| Copy / Paste | **コピー / ペースト**; コピー&ペースト | ig/iph220ea8dca | a/102430 title uses full-width ＆. 貼り付け appears only in a/102650 (4 hits); prefer ペースト |
| Handoff / AirDrop | Handoff; AirDrop | a/102426 ; ig/iphcd8b9f0af | |
| Share sheet | not verified as a name | ig/iphcd8b9f0af | Guides say: 共有アイコン, 「共有」 |
| Picture in Picture | **ピクチャインピクチャ** | ig/iphcc3587b5d | |
| Reachability | **簡易アクセス** | ig/iph145eba8e9 | |
| Safari tab bar layouts | **「コンパクト」, 「下」, 「上」** | ig/ipha9ffea1a3 | タブバー |
| Airplane Mode | **機内モード** | ig/iph59095ec58 ; wg/apdc22c9d320 | |
| Low Power Mode | **低電力モード**; 電力モード, 適応型電力制御 | ig/iphcab9aecd1 ; a/120276 | |
| Dark Mode | **ダークモード**; 「外観」, 「ダーク」 | a/108350 | iOS 26 and earlier: 「画面表示と明るさ」 |
| Text size (Dynamic Type) | **テキストサイズ**; 「さらに大きな文字」 (「設定」＞「アクセシビリティ」＞「画面表示とテキストサイズ」) | ig/iph3c076905a ; ig/iphd6804774e | "Dynamic Type" as a name: not verified |
| Accessibility | **アクセシビリティ** | ig/iph3e2e4367 | |
| VoiceOver / Voice Control | VoiceOver; **音声コントロール** | ig/iph3e2e415f ; ig/iph2c21a3c88 | |
| Reduce Motion | **視差効果を減らす** (「アクセシビリティ」＞「動き」) | a/111781 ; ig/iph0b691d3ed | |
| Face ID / Touch ID | Face ID; Touch ID; パスコード | ig/iph6d162927a ; ig/iph672384a0b | |
| Offline | **オフライン** | ig/iph0596a9152 | |
| Privacy & Security | **「プライバシーとセキュリティ」** | ig/iph4f4cbd242 ; a/102420 | |
| App tracking | **トラッキング**; toggle **「アプリからのトラッキング要求を許可」**; alert buttons **「アプリにトラッキングしないように要求」** / **「許可」** | ig/iph4f4cbd242 ; a/102420 | Path: 「設定」＞「プライバシーとセキュリティ」＞「トラッキング」. 追跡 is used in the alert question and prose |
| App Tracking Transparency | prose: アプリによるトラッキングの透明性 | a/102420 | The English name does not appear; system prompt's full title: not verified |
| Analytics sharing | 「プライバシーとセキュリティ」＞「解析」 or 「解析および改善」; 「iPhoneとWatch解析を共有」 | a/108971 | |
| Background App Refresh | not verified | | |

## Accounts, iCloud, family, purchases

| English | Japanese | Source | Note |
|---|---|---|---|
| Apple Account (ex Apple ID) | **Apple Account** | ig/iph76e54c61e ; a/118223 | "Apple ID" left once, in an old link on ig/iph238921d37. Never use |
| Sign in / Sign in with Apple | **サインイン**; **「Appleでサインイン」** | ig/iph238921d37 | |
| iCloud / iCloud+ | iCloud; iCloud+ | ig/iphde0f868fd ; jp/icloud | |
| iCloud Drive | iCloud Drive | ig/iphbbcf8827d | |
| iCloud Photos | **iCloud写真** | a/108782 ; a/108922 | |
| Keychain / Passwords | **iCloudキーチェーン**; app **パスワード**; **パスキー** | a/102651 ; ig/iphd18e98624 | |
| Backup | **iCloudバックアップ**; バックアップ | ig/iph3ecf67d29 ; a/108922 | |
| Advanced Data Protection | **高度なデータ保護** (iCloudの高度なデータ保護); **標準のデータ保護** | a/108756 ; a/102651 | |
| Sync | **同期**; デバイス間で同期; 「iCloudに同期」 | ig/iphde0f868fd ; a/108782 | |
| Family Sharing | **ファミリー共有**; ファミリー共有グループ, ファミリー管理者, ファミリーメンバー | ig/iph223f61318 | 家族共有: 0 hits |
| Family Sharing on a product page | 「ファミリー共有を有効にすると、一部のアプリ内購入およびサブスクリプションは、ファミリーグループと共有できる場合があります。」 / paid app: 「ファミリー共有を有効にすると、6名までこのアプリを使用することができます。」 | store | |
| Family Sharing, guide sentence | 「ファミリー共有では、あなたと最大5人のファミリーメンバーがAppleのサービスへのアクセス、対象となる購入済みアイテム、iCloud+ストレージなどを共有できます。」 | ig/iph223f61318 | |
| Purchase Sharing / Ask to Buy | **「購入アイテムの共有」** / **「承認と購入のリクエスト」** | ig/iph4cd8953e2 ; a/105055 | |
| Parental controls | **ペアレンタルコントロール** | ig/iph223f61318 | |
| Manage / cancel a subscription (iPhone) | 「設定」でユーザ名をタップ → **「サブスクリプション」** → サブスクリプション → **「サブスクリプションをキャンセル」** | a/118428 | Article title 「Appleのサブスクリプションを解約する」. ig/iph4e3e7324f writes 「サブスクリプションをキャンセルする」 / 「すべてのサービスをキャンセルする」. Trial: 「トライアルが終了する24時間以上前に解約してください」 |
| Cancel on Mac | App Store → サイドバー下部の自分の名前 → 自分の名前 → 「サブスクリプション」 → 「サブスクリプションをキャンセル」 | a/118428 | |
| Refund request | **返金手続き**; reportaproblem.apple.com → 「項目を選択してください」 → **「返金をリクエストする」** → 理由 → 「次へ」 → 「送信」; 「24〜48時間お待ちください」 | a/118223 | Promise no refund |
| Purchase history | 「アプリと購入履歴」 → **「購入履歴」** | ig/iph4e3e7324f | |
| Re-download / restore | **再ダウンロード**; 「〜を復元」 | a/102417 ; ig/iph4e3e7324f | In-app "Restore Purchases" button: not verified (use the app's own string) |

## Built-in apps

| English | Japanese | Source |
|---|---|---|
| Files | **「ファイル」** | ig/iphbbcf8827d |
| Photos / Camera | **「写真」** / **「カメラ」** | a/108782 ; ig/iph9bbc8619e |
| Calendar | **「カレンダー」** | ig/iph3d110f84 |
| Reminders | **「リマインダー」** | ig/iphc7880ecd6 |
| Notes | **「メモ」** | a/108922 |
| Clock / alarm | **「時計」**; アラーム | ig/iph2909d3a74 |
| Weather | **「天気」** | ig/iph1ac0b35f |
| Safari | Safari | ig/iphb3100d149 |
| Wallet / Apple Pay | **ウォレット** / Apple Pay | ig/iph9b7f53382 ; ig/iphbd4cf42b4 |
| Voice Memos | **ボイスメモ** | ig/iph28f50d10d |
| Stocks | **「株価」** | ig/iphb8f1bf206 |
| Watch app on iPhone | **Watchアプリ** (also Apple Watchアプリ) | a/102674 ; a/102426 |
| Find My | **「探す」** | ig/iph223f61318 |
| Games / Game Center | **ゲームアプリ**, Apple Games; Game Center | ig/iph3aed54d2e ; a/102417 |

## Devices and Mac

| English | Japanese | Source | Note |
|---|---|---|---|
| iPhone, iPad, Mac, Apple Watch, Apple Vision Pro | unchanged | guides | |
| Menu bar | **メニューバー** | mg/mchlp1446 | |
| Finder / Dock | Finder / Dock | mg/mchlp2605 ; mg/mh35859 | |
| Desktop / Trash | **デスクトップ** (「デスクトップとDock」) / ゴミ箱 | mg/mchlp1119 ; mg/mh35859 | |
| Quick Look | **クイックルック** | a/102650 | |
| Launchpad | **アプリ** (macOS Tahoe 26以降); Launchpad for older | a/102650 | |
| Downloads folder | 「ダウンロード」フォルダ | a/102650 | |
| Buttons | Digital Crown; サイドボタン | a/105020 | |

## App Store and developer

| English | Japanese | Source | Note |
|---|---|---|---|
| App Store | App Store | guides ; store | |
| Get button | **「入手」** | ig/iphc90580097 | |
| Free | **無料**; row 「無料 · アプリ内購入」 | store | |
| In-App Purchases | **アプリ内購入** | store | Support prose also アプリ内課金 |
| Ratings and reviews | **評価とレビュー**; 「1件の評価」; empty: 「このアプリは、概要を表示するには評価件数やレビュー件数が不十分です。」 | store | ig/iphc90580097 writes 評価およびレビュー |
| Age rating | **年齢制限指定** | store | |
| App Privacy | **アプリのプライバシー** | store ; a/102399 | |
| Data Not Collected | **データの収集なし** (「デベロッパはこのアプリからデータを収集しません。」) | store | |
| Data Used to Track You | **ユーザのトラッキングに使用されるデータ** | a/102399 | |
| Data Linked / Not Linked to You | **ユーザに関連付けられたデータ** ; **ユーザに関連付けられないデータ** | store ; a/102399 | |
| Privacy label (noun) | プライバシー情報 | a/102399 | |
| Accessibility labels | アクセシビリティ: VoiceOver, 音声コントロール, さらに大きな文字, ダークインターフェイス, 視差効果を減らす, 十分なコントラスト | store | |
| Other page sections | 新機能; バージョン履歴; 情報; 販売元; サイズ; カテゴリ; 互換性; 言語; サポート; デベロッパウェブサイト; プライバシーポリシー; その他のおすすめ | store | |
| Compatibility line | 「iOS 18.0以降が必要です。」 「macOS 14.0以降が必要です。」 「watchOS 10.0以降が必要です。」 | store | Version differs per app |
| Developer | **デベロッパ** | a/102399 ; store | The sheet writes 開発者 except when quoting |
| App Store Connect, TestFlight, Xcode, CloudKit | English, unchanged | only CloudKit seen (a/102651) | No Japanese page read for the others |
| Universal Purchase | not verified | 0 hits of ユニバーサル購入 | Do not invent |

### Official badge wording

| Badge | Line 1 / line 2 | Source |
|---|---|---|
| Download on the App Store | **App Store / からダウンロード** | recorded in `ja.md` (Apple badge artwork ja-jp); not re-read here |
| Download on the Mac App Store | not verified | |

## App Store category names (Japan)

From the saved iTunes lookup (`country=jp&lang=ja_jp`).

| English | Japan | English | Japan |
|---|---|---|---|
| Business | ビジネス | Games | ゲーム |
| Developer Tools | 開発ツール | Action | アクション |
| Education | 教育 | Board | ボード |
| Finance | ファイナンス | Casual | カジュアル |
| Food & Drink | フード／ドリンク | Puzzle | パズル |
| Graphics & Design | グラフィック／デザイン | Strategy | ストラテジー |
| Health & Fitness | ヘルスケア／フィットネス | Photo & Video | 写真／ビデオ |
| Lifestyle | ライフスタイル | Productivity | 仕事効率化 |
| Medical | メディカル | Reference | 辞書／辞典／その他 |
| Shopping | ショッピング | Utilities | ユーティリティ |

## Not verified

Siri tips, share sheet (as a name), "Dynamic Type", the ATT prompt's full title, Background App Refresh, the in-app "Restore Purchases" button, Universal Purchase, App Store Connect / TestFlight / Xcode Japanese wording, the Mac App Store badge, categories not listed above.

## Differences from the sheet

1. **Video:** Apple writes ビデオ only. The sheet's keywords use 動画 (that is what people search): keep 動画 in search-facing copy, ビデオ only when naming Apple's features or labels.
2. **サブスク:** Apple never uses it; the sheet allows it in titles and light prose.
3. **貼り付け:** the sheet allows it in prose; Apple's usual word is ペースト (貼り付け only 4 hits, all on a/102650).
4. **あなた:** Apple's marketing uses it heavily; the sheet's ban is a house choice, not Apple's practice.
5. **解約 / キャンセル:** prose says 解約, the button says キャンセル (as the sheet has it).
