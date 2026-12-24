---
layout: app
slug: appmeta
ref: /apps/appmeta/
permalink: /ja/apps/appmeta/
translated_from: 2026-11-08
tagline: "App Storeの掲載情報をMacで編集・差分確認・反映。"
og_tagline: "App Storeの掲載情報をMacで管理"
quick_answer: "AppMetaは、App Store Connectの掲載情報を自分で管理する個人開発者のためのMacアプリです。全ロケールを1つのウインドウで編集でき、反映する前に、App Store Connect上の現在の内容との差分をフィールド単位で確認できます。キーワードの難易度と需要は実際のApp Storeで測定し、根拠も表示します。アプリ内購入、サブスクリプション、TestFlight、Game Center、レビュー、審査への提出も同じアプリで扱えます。APIキーはMacのキーチェーンに保管され、Appleと直接通信します。ダウンロードは無料で、サンプルデータのデモモードが使えます。自分のアカウントを接続するにはPro（年額{P_YEARLY}または買い切り{P_LIFETIME}）が必要です。macOS 14以降で動きます。"

price_override: "年額{P_YEARLY}、または買い切り{P_LIFETIME}"

plans_footnote: "価格は日本のApp Storeのものです。ほかの国では、購入時にその国の通貨で表示されます。ダウンロードは無料で、サンプルデータのデモモードが使えます。自分のApp Store Connectアカウントを接続するにはProが必要です。年額プランは、初めて登録する場合は{TRIAL}があります。返金はAppleが、App Storeの通常の手続きで受け付けます。買い切りは1回だけの支払いで、自動更新はありません。"

plans:
  - name: "年額"
    price: "{P_YEARLY}/年"
    summary: "AppMeta Proの全機能。{TRIAL}のあと、年に1回の請求です。いつでも解約できます。"
    features:
      - "全ロケールを1つのエディタで編集、または1つのフィールドを全ロケールまとめて編集"
      - "掲載情報を反映するたびに、App Store Connectとの差分をフィールド単位で確認"
      - "キーワードの健全性チェック：無駄な文字数、重複、語の重なり"
      - "キーワードの難易度と需要を、実際のApp Storeで根拠つきで測定（オンにするまで無効）"
      - "AI翻訳：Mac上のApple Intelligence、自分のAPIキー、ローカルモデル"
      - "アプリ内購入、サブスクリプション、Game Center、TestFlight、審査への提出"
      - "レビュー、売上と分析、診断"
  - name: "買い切り"
    price: "買い切り{P_LIFETIME}"
    summary: "AppMeta Proの全機能を、1回の支払いで。"
    features:
      - "年額プランのすべての機能"
      - "1回だけの購入で、更新なし"
      - "購入の復元は「設定」から"
    highlight_label: "支払いは1回"

alternatives_labels:
  - "Itsyconnect"
  - "App Store ConnectのWeb版"
  - "fastlane deliver"
  - "AppMetaHub"
  - "ASO.dev"
  - "Helm for App Store Connect"

seo:
  title: "App Store ConnectをMacで｜AppMeta"
  description: "App Store ConnectをMacで管理するアプリ。全ロケールをまとめて編集し、反映前に差分を確認。キーワードの難易度も根拠つきで調べられます。"
  keywords:
    - app store connect mac
    - app store connect mac アプリ
    - app store connect api
    - app store connect 多言語
    - app store メタデータ
    - app store キーワード分析
    - aso ツール

hero:
  pre_headline: "App Store Connectの掲載情報を自分で管理する、Appleプラットフォームの個人開発者向け"
  headline: "App Store Connectの全ロケールをMacで編集。反映前に差分を確認。"
  secondary: "AppMetaは、App Store Connect用のネイティブMacアプリです。APIキーはMacのキーチェーンに保管されます。App Store Connectとは直接通信し、間にAppMetaのサーバーは入りません。"
  subheadline: "名前、サブタイトル、キーワード、説明を、1つのウインドウで全ロケール分編集できます。1つのフィールドを全ロケールまとめて直すこともできます。反映する前に、変更内容がApp Store Connect上の現在の値と並んで表示され、送られるのは変更したフィールドだけです。キーワードの難易度と需要は実際のApp Storeから取得し、根拠も一覧で示します。まずデモモードですべての画面を無料で試し、それからPro（年額{P_YEARLY}または買い切り{P_LIFETIME}）で自分のアカウントを接続してください。"
  cta_label: "無料ダウンロード"
  alt: "macOS版AppMeta。全ロケールの「このバージョンの新機能」が1画面に並び、アプリのバージョンはタブで表示"

who_for:
  - "複数のロケールの掲載情報を自分で管理していて、Web版では1ロケールずつ編集するしかない人"
  - "反映するとストアの何が変わるのか、事前に正確に知っておきたい人"
  - "キーワードを調整していて、難易度スコアには数字の根拠も欲しい人"
  - "アプリ内購入、サブスクリプション、TestFlight、Game Center、レビューの返信も自分でこなしていて、1つのMacアプリにまとめたい人"
  - "APIキーはMacのキーチェーンに置き、App Store ConnectへのリクエストはAppleに直接送りたい人"
  - "App Store Connect用のツールに月額サブスクを払い続けるより、{P_LIFETIME}の買い切りを選びたい人"

who_not_for:
  - "App Store Connectのアカウントがない人（サンプルデータのデモモードしか使えません）"
  - "リリース作業をfastlaneやCIで完全に自動化していて、メタデータを手で編集することがない人"
  - "キーワード順位の推移や、競合のキーワード調査が必要な人（Appfigures、AppTweak、Sensor Towerの領域です）"
  - "チーム用のシートや、ブラウザ、iPhone、Windowsで動くツールが必要な人（Web版のAppMetaHubか、シート制で対応プラットフォームの多いASO.devのほうが向いています）"

related_journal:
  anchor: "App Storeのキーワード欄の仕組み：100文字、カンマ、Appleがすでにインデックスしている語"

founder:
  role: "Appleプラットフォームの個人開発者・フィンランド・2025年から一人で営むスタジオ"
  location: "フィンランド"
  overline: "開発の理由"
  heading: "公開中のアプリは{APP_COUNT}本。その掲載情報を管理するために作ったのがAppMetaです。"
  story: "App Store ConnectのWeb版は、1本のアプリを1言語で扱うぶんには困りません。アプリが増え、ロケールが数十になると、1ロケールずつの編集が続き、保存で何が上書きされるのかもはっきり見えません。fastlane deliverはCIでは優秀ですが、手作業の編集には使いにくいツールです。そこで、全ロケールを1つのウインドウに並べ、反映前に変更と現在の値を見比べられ、キーワードを実際のApp Storeで測定して根拠も示すMacアプリを作りました。Mac上で動いてAppleと直接通信するので、キーや掲載情報を預かるAppMetaのサーバーはありません。"
  signals:
    - "チームキーでApp Store Connect APIを利用。.p8、Issuer ID、Key IDはMacのキーチェーンに保管"
    - "AppMetaのサーバーはなく、解析や広告のSDKもなし"
    - "AppMetaの画面は17のローカリゼーションに対応"
    - "macOS 14 Sonoma以降が必要"
  external_link:
    label: "Lagerland Appsの全アプリを見る →"
    href: "/ja/apps/"
  response_time: "サポートへのメールは1つの受信箱に届き、開発者本人が返信します。通常は1日以内です。"

value_points:
  - title: "反映前に差分を確認"
    description: "変更したフィールドは、App Store Connect上の現在の値と並べて表示され、どちらが自分の変更かはラベルでわかります。反映は1フィールドだけ、1ロケールだけ、またはすべてまとめて、確認のうえ1回の操作で行えます。前回の取得後にApp Store Connect側で変わったフィールドには印が付きます。「ローカルの変更をすべて破棄…」を使えば、1つのコマンドで、全ロケールがApp Store Connect上の掲載情報に戻ります。"
  - title: "計算の中身が見えるキーワード調査"
    description: "難易度は、順位を争うことになる上位10本のアプリから算出する0〜100のスコアです。「計算内容を表示」を開くと、もとになったアプリと数値がすべて並びます。需要は、Appleの検索候補から調べます。Appleから何も返ってこないときは、0と表示せず、データがないことを伝えます。App Storeでの測定は、オンにするまで行われません。"
  - title: "Macで動き、Appleと直接通信"
    description: "AppMetaのサーバーはありません。.p8キー、Issuer ID、Key IDはそのMacのキーチェーンだけに保管され、リクエストはApp Store Connectに直接送られます。AIプロバイダーにテキストが渡るのは、自分のAPIキーを追加してAIを使った場合だけです。"
  - title: "リリース作業を1つのアプリで"
    description: "掲載情報、アプリ内購入とサブスクリプション、TestFlight、Game Center、提出前のチェック、レビュー、売上が、3カラムの1つのウインドウに収まります。更新、プレビュー、反映にはキーボードショートカットがあります。"

how_it_works:
  intro: "AppMetaは、App Store Connect APIのネイティブMacクライアントです。自分のキーを使い、Mac上でリクエストに署名します。編集内容はローカルコピーに保存され、反映する前にApp Store Connect上の掲載情報と比較されます。リリースは次の流れで進みます。"
  steps:
    - title: "App Store ConnectのAPIキーで接続"
      detail: "App Store Connectの「ユーザとアクセス」でチームのAPIキーを作成し、Issuer ID、Key ID、.p8ファイルをAppMetaに入力します。「接続を検証」で、保存する前にキーをテストします。3つともそのMac専用の項目としてキーチェーンに保存され、iCloudには同期されません。AppMetaはこのキーを使い、有効期間の短いトークンにMac上で署名します。.p8ファイル自体がMacの外に出ることはありません。アカウントは複数追加でき、サイドバーで切り替えられます。"
    - title: "掲載情報を取得"
      detail: "「更新」（⌘R）で、選んだバージョンの現在のメタデータを全ロケール分取得します。編集内容はMacに保存されるので、アプリを開き直しても残り、反映するまでApp Store Connectには届きません。iOS版とmacOS版があるアプリはプラットフォームごとに行が分かれ、編集内容も別々に管理されます。"
    - title: "ロケール別に編集、または1フィールドを全ロケールで編集"
      detail: "「ローカリゼーション」タブでは、名前、サブタイトル、説明、キーワード、プロモーション用テキスト、このバージョンの新機能と、マーケティング、サポート、プライバシーポリシーの各URLを、ロケールごとに編集します。「フィールド」タブでは逆に、1つのフィールドを選び、全言語をまとめて編集します。文字数はApp Store Connectと同じ数え方です。たとえばヒンディー語のキーワードフィールドは、単純に数えると66/100でも、Appleの数え方どおり99/100と表示されます。"
    - title: "キーワードを整理"
      detail: "「キーワード」タブは、各ロケールのキーワードフィールドを100文字の上限と比べ、「健全性サマリー」に「問題」「無駄な文字数」「ユニークトークン」「効率」を表示します。名前、サブタイトル、キーワードの間や、ロケールの間で繰り返されている語も指摘し、「重複を削除」と「重複を解消」で整理できます。「ストアフロントのカバレッジ」では、ローカリゼーションが57のストアフロントのうちどこに届くかがわかり、「App Store検索カバレッジ」では、メタデータが一致しうる検索クエリの数を推定します。"
    - title: "難易度と需要を測定（任意）"
      detail: "「設定」で「キーワードの実際の難易度を取得」をオンにすると、AppMetaがフレーズごとにApp Storeで測定します。難易度は、そのフレーズの上位10アプリから算出する0〜100のスコアで、根拠も一覧で示します。需要は、Appleの検索候補にそのフレーズが出るかどうかと、その順位を示します。「見込み」はこの2つを組み合わせた指標で、一覧はその順に並びます。「組み合わせを測定」は、名前、サブタイトル、キーワードから作れるフレーズをすべて調べます。始める前に計画を表示し、途中で止めることもできます。Appleの人気度スコアも見たい場合は、Apple Adsのアカウントを接続します。"
    - title: "翻訳とキーワード案（任意）"
      detail: "「AI翻訳」は、元になる1つのロケールから、最大20ロケール分の下書きを一括で作ります。ブランド名はそのまま残し、各フィールドの文字数上限も守ります。「キーワード」タブでは、AIでキーワードの案を出したり、冗長な語を置き換えたりできます。プロバイダーは「設定」で選びます。選べるのは、Mac上のApple Intelligence（対応MacとmacOS 26が必要、キーは不要）、自分のキーで使うAnthropic、OpenAI、Google、OllamaやLM StudioなどのOpenAI互換ローカルサーバーです。"
    - title: "プレビューして反映"
      detail: "「プレビュー」（⌘⇧D）を開くと、変更したフィールドがすべて並び、App Store Connect側の値と自分の変更を見比べられます。反映（ボタンの表示は「プッシュ」）は、1フィールド、1ロケール（⌘↩）、すべて（⌘⇧↩）の単位で行えます。すべてを反映するときは、上書きするフィールド数の確認が出ます。無効な値は、Macから送られる前に止められます。"
    - title: "リリースの仕上げも同じアプリで"
      detail: "バージョンにビルドを追加し、バージョンを審査に追加して、iOS版の段階的リリースを管理します。「提出」タブでは、App Reviewに関する情報、コンテンツ配信権、カテゴリ、価格、配信状況、年齢制限指定、使用許諾契約、プライバシー、著作権を順に確認します。プライバシーは読み取り専用の概要で、App Store Connectへのリンクが付きます。TestFlight、アプリ内購入、Game Center、レビュー、売上、診断には、それぞれ専用のタブがあります。"

features:
  - title: "全ロケールを1つのウインドウで"
    description: "ロケールごとに、名前、サブタイトル、説明、キーワード、プロモーション用テキスト、このバージョンの新機能、3つのURLを編集できます。どのフィールドにも状態（「変更済み」「競合」「同期済み」「エラー」「ロック中」）が表示され、文字数はAppleの上限に対してリアルタイムで数えます。「フィールド」タブなら、1つのフィールドを全言語分まとめて編集できます。App Store Connectの50のロケールコードすべてを管理でき、並び順はApp Store Connectと同じ順か、自分で決めた順です。"
  - title: "掲載情報の反映前に、フィールド単位で差分を確認"
    description: "「プレビュー」では、自分の編集内容がApp Store Connect上の現在の内容とフィールドごとに並びます。反映されるのは変更したフィールドだけで、1フィールド、1ロケール、またはすべて（確認あり）を選べます。前回の取得後にApp Store Connect側でロケールが変わっていればバナーで知らせ、「リモートを採用」でApp Store Connect側の内容を取り込めます。"
  - title: "根拠が見えるキーワードの難易度と需要"
    description: "難易度は、そのフレーズの上位10アプリの評価とメタデータから算出する0〜100のスコアです。「計算内容を表示」では、対象のアプリと使った数値がすべて並びます。需要は、Appleの検索候補にそのフレーズが出るかどうかと、その順位を示します。どの測定値にもストアフロントとデータの新しさが表示され、結果はMacに7日間キャッシュされます。数値は、Appleが公開している検索結果と検索候補からの推定で、公式の検索ボリュームではありません。App Storeでの測定は、「設定」でオンにするまで行われません。"
  - title: "全ロケールのキーワード健全性チェック"
    description: "「健全性サマリー」は、キーワードフィールドごとに「問題」「無駄な文字数」「ユニークトークン」「効率」を集計します。名前、サブタイトル、キーワードの間や、ロケールの間で繰り返されている語を指摘し、「重複を削除」と「重複を解消」で整理できます。「ストアフロントのカバレッジ」はローカリゼーションと57のストアフロントの対応を示し、「キーワード効率ダッシュボード」はロケールを比較してJSONやCSVに書き出します。どれもAIなしで使えます。"
  - title: "AI翻訳はMac上でも、自分のキーでも"
    description: "「AI翻訳」は、元になる1つのロケールから複数ロケールの下書きを作ります。一度に作れるのは最大20ロケール分で、ブランド名はそのまま残し、各フィールドの文字数上限も守ります。<a href=\"https://www.apple.com/jp/apple-intelligence/\" rel=\"noopener\" target=\"_blank\">Apple Intelligence</a>（対応MacとmacOS 26が必要）を選べば、テキストはMacから出ず、キーも要りません。クラウドのモデルを使うなら、<a href=\"https://www.anthropic.com/claude\" rel=\"noopener\" target=\"_blank\">Anthropic Claude</a>、<a href=\"https://platform.openai.com/\" rel=\"noopener\" target=\"_blank\">OpenAI</a>、<a href=\"https://ai.google.dev/\" rel=\"noopener\" target=\"_blank\">Google Gemini</a>の自分のAPIキーを追加します。<a href=\"https://ollama.com/\" rel=\"noopener\" target=\"_blank\">Ollama</a>やLM Studioなどのローカルサーバーも使えます。AIの料金はプロバイダーに直接支払います。AppMetaがAIの利用枠を販売することはありません。"
  - title: "アプリ内購入・サブスクリプション・Game Center"
    description: "アプリ内購入、サブスクリプショングループ、自動更新サブスクリプションを作成、編集できます。ローカライズした表示名と説明、収益額がわかる価格ポイント、国や地域ごとの配信状況、お試しオファー（無料トライアル、前払い、都度払い）を設定できます。Game Centerは、リーダーボード、達成項目、リーダーボードセットと、それぞれのローカライズに対応します。メタデータは反映の操作で送られ、価格、オファー、配信状況、審査用スクリーンショットは、設定した時点でApp Store Connectに保存されます。"
  - title: "TestFlight・レビュー・審査への提出"
    description: "期限切れの警告つきでビルドを確認し、「テスト内容」をロケールごとに編集し、ベータグループのオンとオフを切り替え、輸出コンプライアンスを設定できます。レビューは全ストアフロントの分を読め、評価で絞り込んで、返信や返信の削除ができます。バージョンにビルドを追加し、審査に追加して、iOS版の段階的リリースも進められます。スクリーンショットは、各ロケールのスクリーンショットセットにドラッグ＆ドロップでアップロードします。"
  - title: "売上と分析・診断"
    description: "「売上と分析」には、収益、ユニット数、サブスクリプション、MRR、App Storeのファネル、国や地域別の売上が表示されます。表示通貨は20種類から選べ、欧州中央銀行（ECB）の月次レートで換算します。Appleから取得するには「最近を同期」か「完全リロード」を押します。タブを開いた時点で表示されるのは、すでにMacにあるデータです。「診断」では、ハングとディスク書き込みをコールスタックのログつきで確認でき、起動時間、メモリ、バッテリー、強制終了、アニメーションのカクつきもビルドごとにわかります。"

screenshot_captions:
  - alt: "App Storeメタデータの変更を、反映前に差分でプレビューするMac版AppMeta"
  - alt: "全ロケールのメタデータをまとめて反映するMac版AppMeta"
  - alt: "ロケールごとのキーワードカバレッジを表示するMac版AppMeta"
  - alt: "App Storeのレビューを読んで返信できる、Mac版AppMetaのレビュー画面"
  - alt: "収益、ユニット数、グラフが並ぶ、Mac版AppMetaの売上ダッシュボード"
  - alt: "審査の前にアプリのバージョンをチェックする、Mac版AppMetaの提出画面"
  - alt: "アプリのメタデータをほかの言語にAI翻訳するMac版AppMeta"

comparison_table:
  intro: "各行は、iOSの個人開発者がApp Store Connect用のツールにお金を払う前に確かめたい点です。いちばん近い直接の競合はItsyconnectで、Electron製、MITライセンスの無料Macクライアントです。自分のAPIキーでAIを使え、MCPサーバーもあります。AppMetaHub（Web）とASO.dev（Mac、iPhone、Windowsなどのアプリ）はサブスクリプション型の競合です。fastlane deliverは無料のCLIで、比較の基準として載せています。"
  competitors: ["AppMeta", "Itsyconnect", "AppMetaHub", "ASO.dev", "fastlane deliver"]
  rows:
    - feature: "ネイティブMacアプリ（ブラウザやCLIではない）"
      values: ["対応（macOS 14以降のネイティブアプリ）", "Electron製のデスクトップアプリ（Next.js / React）", "非対応（Webのみ）", "対応（iPhone、iPad、Windows、Linux、Android版もあり）", "非対応（CLIのみ）"]
    - feature: "料金体系"
      values: ["年額{P_YEARLY}または買い切り{P_LIFETIME}", "無料、制限なし（MITライセンスのオープンソース）", "サブスクリプション：IndieまたはPro", "シート単位のサブスクリプション：IndieまたはPro、年払い", "無料（オープンソース）"]
    - feature: "対応するApp Store Connectのロケール数"
      values: ["App Store Connectの50のロケールコード", "全ロケールを一度に（数は公開されていない）", "37", "50", "ロケールごとの.txtファイル"]
    - feature: "アプリ内購入、サブスクリプショングループ、Game Centerの管理"
      values: ["3つとも対応（ローカライズも可）", "非対応（READMEにもソースにも記載なし）", "非対応（メタデータとスクリーンショットが中心）", "アプリ内購入とサブスクリプションは対応。Game Centerは記載なし", "非対応"]
    - feature: "スクリーンショットのアップロード（ドラッグ＆ドロップ、アプリ内購入の審査用）"
      values: ["対応（各ロケールのセットにドラッグ＆ドロップ。アプリ内購入とサブスクリプションの審査用も可）", "対応", "対応（ドラッグ＆ドロップ）", "対応", "対応（スクリーンショットのフォルダから。アプリプレビューも可）"]
    - feature: "反映前の変更確認"
      values: ["App Store Connect上の掲載情報とのフィールド単位の差分。反映はフィールド、ロケール、全体の単位", "差分モードは任意。反映は一括", "対応（単語単位）", "対応（変更箇所をハイライト）", "ローカルファイルのHTMLプレビュー。現在の掲載情報との比較はなし"]
    - feature: "AI（自分のAPIキーを使用）"
      values: ["5種類：Anthropic、OpenAI、Google、OpenAI互換（Ollama / LM Studio）、Mac上のApple Intelligence", "6社：Anthropic、OpenAI、Google、xAI、Mistral、DeepSeek", "対応（Proプランのみ）", "翻訳：Google翻訳、または自分のキーを使うDeepL / ChatGPT / Claude", "非対応"]
    - feature: "Mac上のApple Intelligence（APIキー不要）"
      values: ["対応（Apple Intelligence対応MacとmacOS 26が必要）", "非対応（クラウドの6社）", "非対応", "非対応", "非対応"]
    - feature: "アプリ内での診断と売上分析"
      values: ["対応（売上、サブスクリプション、App Storeのファネル、パフォーマンス指標、ハングとディスク書き込みのログ）", "対応（クラッシュの追跡、分析）", "非対応", "対応（分析とA/Bテスト）", "非対応"]
    - feature: "MCPサーバー（Claude Code / Cursor / Codex連携）"
      values: ["なし", "あり（Claude Code、Cursor、Codex、OpenCode）", "あり", "あり（ローカル）", "なし"]
    - feature: "オープンソース"
      values: ["いいえ（プロプライエタリ。有料ソフトの売上で運営）", "はい（MITライセンス。セルフホスト用のDocker版もあり）", "いいえ", "いいえ", "はい（MITライセンス）"]
    - feature: "App Store Connectのキーの保管場所"
      values: ["Macのキーチェーン（そのMacのみ、iCloud同期なし）", "AES-256-GCMで暗号化。マスターキーはキーチェーン", "サーバー側", "デバイス上（チーム向けの暗号化同期は任意）", "ローカルの.p8ファイル、またはApple IDのセッション"]
  footnote: "Itsyconnect、ASO.dev、fastlaneの情報は2026年10月25日に確認しました。ItsyconnectはGitHubのREADMEとv1.14.2のリリース、ASO.devは料金ページ（シート単位、VAT別）、fastlaneはdocs.fastlane.toolsに基づきます。AppMetaHubの情報は2026年5月13日時点のランディングページによるもので、再確認はしていません。乗り換える前に、最新の料金を確認してください。"

plateau_disclosure:
  title: "AppMetaにできないこと"
  rule: "AppMetaは、App Store Connect APIを使って編集とリリースを行うMacアプリです。競合分析プラットフォームやCIツールではなく、Appleとも提携していません。"
  what_it_does_not_do: "AppMetaには、キーワード順位の推移を追う機能も、競合のキーワードを調べる機能もありません。それはAppfigures、AppTweak、Sensor Tower、RespectASOの役割です。難易度と需要の数値は、Appleが公開している検索結果と検索候補からの推定で、公式の検索ボリュームではありません。この情報源は変わる可能性があります。CLIとしてCIで動かすこと、ビルドのアップロード、TestFlightのテスターの追加、ベータグループの作成、Apple Adsのキャンペーン管理もできません。動くのはMacだけです。AIの品質、費用、プライバシーは、選んだプロバイダーによって変わります。"
  notes:
    - "すべての書き込みを差分で確認したい場合：差分の対象は掲載情報のメタデータです。アプリ内購入の価格、お試しオファー、配信状況、審査用スクリーンショット、基準価格、Game Centerの反映、「審査に追加」は、App Store Connectに直接書き込まれます。"
    - "クラッシュレポートが欲しい場合：「診断」に表示されるのは、Appleから24〜48時間後に届くハング、ディスク書き込み、パフォーマンス指標です。クラッシュレポートのツールではありません。"
    - "リアルタイムの数字が欲しい場合：売上とレビューは、同期か更新をしたときにApp Store Connectから取得します。新しいレビューと診断の通知はローカル通知で、AppMetaを開いている間だけ確認されます。"
    - "アプリのプライバシーの詳細（いわゆるプライバシーラベル）を入力したい場合：App Store Connectで行います。AppMetaには読み取り専用の概要と、App Store Connectへのリンクが表示されます。"
    - "Claude Code、Cursor、Codex、OpenCodeからMCPでAppMetaを操作したい場合：AppMetaにMCPサーバーはありません。MCPが作業に欠かせないなら、Itsyconnectがすでに搭載しています。"
    - "CIでメタデータを反映したい場合：リリースパイプラインではfastlane deliverを使い続けてください。AppMetaが受け持つのは、デスクトップでの手作業の編集です。"
    - "Game Centerの画像やリーダーボードのリリースを扱いたい場合：App Store Connectで行います。"
    - "監査やセルフホストができるオープンソースのコードが欲しい場合：AppMetaはプロプライエタリで、売上で運営しています。広告や解析のSDKは入っていません。この分野でオープンソースを選ぶならItsyconnectです。"

training_vocabulary:
  overline: "App Store Connectの用語"
  heading: "AppMetaが扱うフィールド、ロケール、API"
  intro: "AppMetaは、AppleのApp Store Connect APIをJWT認証で使います。以下は、編集できるフィールドと文字数の上限、管理できる50のロケールコード、認証の仕組み、通信先のサービスです。"
  groups:
    - heading: "App Storeのフィールド（上限つき）"
      items:
        - "名前（30文字）"
        - "サブタイトル（30文字）"
        - "プロモーション用テキスト（170文字）"
        - "キーワード（100文字、カンマ区切り）"
        - "説明（4,000文字）"
        - "このバージョンの新機能（4,000文字）"
        - "サポートURL、マーケティングURL、プライバシーポリシーURL"
    - heading: "メタデータ以外"
      items:
        - "App Reviewに関する情報、コンテンツ配信権、使用許諾契約、著作権"
        - "価格（基準の国と価格）、国や地域ごとの配信状況"
        - "年齢制限指定、カテゴリ、段階的リリース（アプリのプライバシーの詳細はApp Store Connectで管理）"
        - "TestFlightのビルド、テスト内容、ベータ版の説明、ベータグループ、輸出コンプライアンス"
        - "アプリ内購入、サブスクリプション、サブスクリプショングループ、お試しオファー"
        - "Game Center：達成項目、リーダーボード、リーダーボードセット"
        - "App Storeのレビュー：閲覧、返信、返信の削除"
        - "売上と分析、診断（パフォーマンス指標、ハングとディスク書き込みのシグネチャ）"
    - heading: "App Store Connectの50のロケールコード"
      items:
        - "ar-SA · bn · ca · cs · da · de-DE · el · en-AU · en-CA · en-GB · en-US"
        - "es-ES · es-MX · fi · fr-CA · fr-FR · gu · he · hi · hr · hu · id · it"
        - "ja · kn · ko · ml · mr · ms · nl-NL · no · or · pa · pl"
        - "pt-BR · pt-PT · ro · ru · sk · sl · sv · ta · te · th"
        - "tr · uk · ur · vi · zh-Hans · zh-Hant"
    - heading: "認証とAPI"
      items:
        - "App Store Connect API（api.appstoreconnect.apple.com）"
        - "チームの.p8秘密鍵を使い、Mac上で署名するJWT"
        - ".p8、Issuer ID、Key IDはMacのキーチェーンに保管（そのMacのみ）"
        - "アプリ用パスワードもブラウザのセッションも不要"
        - "任意：AppleのApp Store公開検索（キーワード調査）、Apple Ads（人気度）、ECBの為替レート（売上の通貨換算）"
        - "AIは5種類：Anthropic Claude、OpenAI、Google Gemini、OpenAI互換（Ollama / LM Studio）、Mac上のApple Intelligence"

example_insights:
  overline: "AppMetaのキーワード画面"
  heading: "キーワード画面でわかること"
  intro: "「キーワード」タブに表示される内容の例です。健全性チェックは、手元にあるメタデータを使ってMac上で動きます。難易度と需要を見るには、App Storeでの測定をオンにする必要があります。"
  cards:
    - tag: "重複・無駄な文字数"
      headline: "サブタイトルと同じ語が、キーワードにも。"
      body: "名前やサブタイトルにある語をキーワードフィールドでも使うと、同じ語に文字数を二重に使うことになります。「健全性サマリー」がロケールごとの「無駄な文字数」を数え、「重複を解消」で整理できます。"
    - tag: "文字数カウント・Apple基準"
      headline: "単純に数えて66/100のヒンディー語キーワードは、Appleでは99/100。"
      body: "AppMetaの文字数の数え方は、App Store Connectと同じです。ヒンディー語、ベンガル語、タイ語のキーワードフィールドは、単純に数えると実際より少なく出るため、余裕がありそうに見えても上限間近のことがあります。AppMetaに表示されるのは、Appleが実際に適用する文字数です。"
    - tag: "難易度・根拠"
      headline: "0〜100の難易度を、計算内容つきで。"
      body: "スコアを開いて「計算内容を表示」を選ぶと、対象の10アプリと使った数値がすべて並びます。どの測定値にも、ストアフロントとデータの新しさが表示されます。Appleから何も返ってこないフレーズは、0点とせず、データがないことを示します。"
    - tag: "ストアフロントのカバレッジ"
      headline: "ローカリゼーションは、57のストアフロントのどこに届くか。"
      body: "「ストアフロントのカバレッジ」は、ロケールと57のストアフロントの対応を示し、重複、拡張、一貫性を採点します。アプリ内では、Appleの公式な表ではなく、ASOの定石に基づく目安だと明記しています。"

privacy:
  data_collection: "なし"
  notes:
    - "AppMetaのサーバーも、AppMetaのアカウントもありません。AppMetaはMac上で動き、Lagerland Appsには何も送られません"
    - "解析、クラッシュ報告、広告のSDKは入っておらず、トラッキングもしません"
    - ".p8秘密鍵、Issuer ID、Key IDは、そのMac専用の項目としてMacのキーチェーンに保存され、iCloudには同期されません。.p8がMacの外に出ることはありません"
    - "掲載情報とアカウントのデータは、App Store Connect API（<code>api.appstoreconnect.apple.com</code>）を通じてAppleに送られます"
    - "App Storeでのキーワードの測定は、オンにするまで行われません。オンにした場合に送られるのは、フレーズとストアフロントだけです。送り先は、Appleの公開App Storeエンドポイント（<code>apps.apple.com</code>、<code>itunes.apple.com</code>、<code>search.itunes.apple.com</code>）です。Apple Ads（<code>api.ads.apple.com</code>、<code>appleid.apple.com</code>）とは、接続した場合にだけ通信します。売上の通貨換算では、<code>data-api.ecb.europa.eu</code>に為替レートを問い合わせます"
    - "AIは任意です。Apple Intelligenceを使う場合や、AIを使わない場合は、テキストがAIプロバイダーに送られることはありません。自分のキーでクラウドのプロバイダーを使う場合は、翻訳や分析の対象になるテキストがそのプロバイダーに送られます。AIのキーはMacのキーチェーンに保存されます"
    - "申告しているAPIの使用状況と、トラッキングドメインの一覧（空です）は、<a href=\"/ja/transparency/#appmeta\">AppMetaのプライバシーマニフェスト</a>で確認できます"

faq:
  - q: "AppMetaはどんなアプリですか？"
    a: "AppMetaは、掲載情報を自分で管理する個人開発者のための、App Store Connect用ネイティブMacアプリです。全ロケールを1つのウインドウで編集でき、反映する前に、App Store Connect上の掲載情報との差分をフィールド単位で確認できます。キーワードの難易度と需要は実際のApp Storeで測定し、根拠も表示します。アプリ内購入、サブスクリプション、TestFlight、Game Center、レビュー、審査への提出、売上、診断も同じアプリで扱えます。macOS 14以降で動き、APIキーはMacのキーチェーンに保管され、Appleと直接通信します。デモモードは無料です。自分のアカウントを接続するにはPro（年額{P_YEARLY}または買い切り{P_LIFETIME}）が必要です。MocklyやAppMeta Pulseとの使い分けは、<a href=\"/ja/for/indie-ios-developers/\">iOSの個人開発者向けのページ</a>で紹介しています。"
  - q: "AppMetaはApp Store Connectの代わりになりますか？"
    a: "AppMetaは、AppleのApp Store Connect APIを通じて、App Store Connectと併用するツールです。編集はAppMetaのほうが速く進みます。全ロケールを1つのウインドウに表示し、1つのフィールドを全ロケールまとめて直し、反映前にApp Store Connect上の掲載情報との差分を確認できます。Webサイトのスクレイピングはせず、間にAppMetaのサーバーも入りません。アプリのプライバシーの詳細、Game Centerの画像、TestFlightのテスターの追加など、App Store Connect本体が必要な作業もあります。AppMetaは第三者の開発ツールで、Appleとは提携していません。"
  - q: "fastlane deliverとの違いは何ですか？"
    a: "fastlane deliverは、CI/CDパイプライン向けのCLIツールです。メタデータをバージョン管理に置き、リリースのたびに自動でアップロードしたい場合に向いています。AppMetaは、手作業で編集するためのデスクトップツールです。1つのフィールドを全ロケール分まとめて表示し、反映前に現在の値との差分を確認でき、キーワード調査、レビューの返信、アプリ内購入とGame Centerの編集もできます。2つは併用できます。リリースパイプラインではfastlane deliverを使い続け、手作業の編集にAppMetaを使ってください。"
  - q: "Itsyconnectとの違いは何ですか？"
    a: "Itsyconnectは、Mac向けの優れたApp Store Connectクライアントです。無料でMITライセンス、Electron製で、セルフホスト用のDocker版もあります。AppMetaはネイティブのMacアプリで、年額{P_YEARLY}または買い切り{P_LIFETIME}です。主な違いは対応範囲です。AppMetaでは、アプリ内購入、サブスクリプション、サブスクリプショングループ、Game Center（達成項目、リーダーボード、リーダーボードセット）を、ローカライズも含めて作成、編集できます。Itsyconnectは、このどれにも対応していません。AIについては、AppMetaはMac上のApple Intelligence（対応MacとmacOS 26が必要）やローカルモデルでも動かせます。Itsyconnectで選べるのは、クラウドの6社（Anthropic、OpenAI、Google、xAI、Mistral、DeepSeek）です。一方、ItsyconnectにはClaude Code、Cursor、Codex、OpenCode向けのMCPサーバーと、より幅広い分析画面があります。AppMetaにMCPサーバーはありません。アプリ内購入もGame Centerも使わない場合や、無料、オープンソース、MCPのどれかが必要な場合は、Itsyconnectを選んでください。アプリ内購入で収益を上げている、Game Centerのコンテンツを公開している、デバイス上のAIを使いたいという場合は、AppMetaを選んでください。詳しい比較は<a href=\"/alternatives/itsyconnect/\" hreflang=\"en\">Itsyconnectの代わりになるアプリのページ</a>（英語）にあります。"
  - q: "NativeConnectとの違いは何ですか？"
    a: "NativeConnectは、AppMetaと同じ形の、App Store Connect用ネイティブMacクライアントでした。2020年にMac App Storeから取り下げられ、それ以降は入手できないため、今は選択肢になりません。AppMetaは同じ分野のネイティブMacクライアントで、App Store Connect APIを使い、macOS 14以降で動き、定期的に更新しています。"
  - q: "AppMetaHubやASO.devとの違いは何ですか？"
    a: "AppMetaHubとASO.devは、サブスクリプション型のツールです。AppMetaHubはWebアプリで、月額のIndieプランがあります。ASO.devにはMac、iPhone、iPad、Windows、Linux、Androidのアプリがあり、料金はシート単位の年払いです。AppMetaはネイティブのMacアプリで、年額{P_YEARLY}または買い切り{P_LIFETIME}です。2つのツールで得られるのは、ブラウザや多くのプラットフォームへの対応、チーム用のシート、順位の追跡（ASO.dev）です。AppMetaで得られるのは、ネイティブのMacアプリ、反映するまでMacに残る編集内容、Game Centerの編集、買い切りという選択肢です。対応ロケールの数も、2026年5月時点のAppMetaHubの37に対し、AppMetaは50です。"
  - q: "どのAIプロバイダーに対応していますか？"
    a: "5種類です。Mac上のApple Intelligence（対応MacとmacOS 26が必要、キーは不要）、自分のAPIキーで使うAnthropic Claude、OpenAI、Google Gemini、そしてOllamaやLM StudioなどのOpenAI互換サーバー（キーは不要）です。プロバイダーは「設定」で選び、料金はプロバイダーに直接支払います。AppMetaがAIの利用枠を販売することはありません。クラウドのプロバイダーを使う場合、翻訳や分析の対象になるテキストはMacからそのプロバイダーに送られます。Apple Intelligenceの場合、テキストはMacから出ません。"
  - q: "AIのAPIキーがなくても使えますか？"
    a: "はい。掲載情報の編集、差分の確認、反映、キーワードの健全性チェック（無駄な文字数、重複、語の重なり、ストアフロントのカバレッジ）は、AIなしで使えます。難易度と需要はApp Storeから取得するので、こちらもAIのキーは不要です。AI翻訳とキーワードの提案は任意の機能で、使うにはApple Intelligence、自分のAnthropic、OpenAI、Googleのキー、またはローカルモデルが必要です。"
  - q: "安全に使えますか？App Store Connectの認証情報はどこに送られますか？"
    a: "AppMetaはAppleのApp Store Connect APIを使い、アプリ用パスワードもブラウザのセッションも使いません。App Store Connectの「ユーザとアクセス」＞「統合」＞「App Store Connect API」でチームのAPIキーを作成し、Issuer ID、Key ID、.p8ファイルをAppMetaに一度だけ入力します。3つともそのMac専用の項目としてキーチェーンに保存され、iCloudには同期されません。AppMetaは有効期間の短いトークンにMac上で署名し、.p8がMacの外に出ることはありません。AppMetaのサーバーはありません。そのほかの通信先は、キーワード調査に使うAppleの公開App Storeエンドポイント（オンにした場合）、Apple Ads（接続した場合）、為替レートを取得する欧州中央銀行、AIプロバイダー（追加した場合）です。申告しているAPIの使用状況は、透明性レポートのページにあるアプリ別のプライバシーマニフェストで確認できます。"
  - q: "AppMetaは無料ですか？"
    a: "ダウンロードは無料で、デモモードが使えます。サンプルのアプリ、ロケール、キーワード、アプリ内購入、レビュー、売上が入った全画面を、アカウントなしで試せます。デモモードでは書き込みはできません。自分のApp Store Connectアカウントを接続するにはProが必要で、年額{P_YEARLY}（{TRIAL}から始まります）か、1回だけ支払う買い切り{P_LIFETIME}を選べます。購入する前に、デモモードですべての画面を試せます。価格は日本のApp Storeのものです。ほかの国では、購入時にその国の通貨で表示されます。"
  - q: "AppMetaから審査に提出できますか？"
    a: "はい。バージョンにビルドを追加し、バージョンを審査に追加して、iOS版の段階的リリースを管理できます。「提出」タブでは、App Reviewに関する情報、コンテンツ配信権、カテゴリ、価格、配信状況、年齢制限指定、使用許諾契約、プライバシー、著作権を確認します。アプリのプライバシーの詳細はAppMetaでは読み取り専用で、App Store Connectへのリンクがあります。「審査に追加」を押すと、確認画面なしですぐに提出されます。ビルドそのもののアップロードには、Xcode、Transporter、fastlaneを使います。"
  - q: "App Store Connectのロケールは、いくつ対応していますか？"
    a: "AppMetaは、ar-SAからzh-Hantまで、App Store Connectの50のロケールコードすべてを管理できます。並び順は、App Store Connectと同じアルファベット順、ロケールコード順、自分で決めた順から選べます。バージョンへのロケールの追加も、AppMetaからできます。"
  - q: "アプリ内購入、サブスクリプション、Game Centerも管理できますか？"
    a: "はい。アプリ内購入、サブスクリプショングループ、自動更新サブスクリプションを作成、編集でき、ローカライズした名前と説明、価格、国や地域ごとの配信状況、お試しオファー、審査用スクリーンショットを設定できます。価格、オファー、配信状況、審査用スクリーンショットは、設定した時点でApp Store Connectに保存され、メタデータは反映の操作で送られます。Game Centerは、達成項目、リーダーボード、リーダーボードセットと、それぞれのローカライズに対応します。Game Centerの画像とリーダーボードのリリースは、App Store Connectで行います。"
  - q: "Appfigures、AppTweak、Sensor Towerの代わりになりますか？"
    a: "いいえ、役割が違います。AppMetaは、App Store Connect APIを使ってメタデータの編集とリリースを行うクライアントです。調べたキーワードの難易度と需要は推定しますが、順位の推移の追跡や、競合のキーワード調査はしません。Appfigures、AppTweak、Sensor Tower、RespectASOは、順位の追跡、競合調査、市場分析のためのプラットフォームです。編集はAppMeta、調査は分析プラットフォーム、と併用できます。"
  - q: "macOSのどのバージョンが必要ですか？"
    a: "macOS 14（Sonoma）以降です。Apple Intelligenceでの翻訳には、Apple Intelligenceを使えるMacとmacOS 26が必要です。ほかのAI（Anthropic、OpenAI、Google、OpenAI互換）は、対応するmacOSならどのバージョンでも使えます。AppMetaはMac専用で、iPhone版とiPad版はありません。"
  - q: "日本語に対応していますか？"
    a: "はい。アプリの画面は日本語に対応しています。画面は11言語、17のローカリゼーションに対応し、内訳は英語（米国、英国、オーストラリア、カナダ）、アラビア語、ドイツ語、スペイン語（スペイン、メキシコ）、フランス語（フランス、カナダ）、イタリア語、日本語、韓国語、ポルトガル語（ブラジル、ポルトガル）、ロシア語、トルコ語です。掲載情報の編集では、アプリの表示言語に関係なく、App Store Connectの50のロケールすべてを管理できます。"

enrichment:
  use_cases:
    - "ネイティブMacアプリの1つのウインドウで、全ロケールのメタデータを編集"
    - "App Store Connectに反映する前に、フィールド単位で差分を確認"
    - "全ロケールのキーワードの抜けと無駄な文字数をチェック"
    - "ブラウザを開かずに、全ストアフロントのApp Storeレビューに返信"
    - "App Store ConnectのWeb版を使わずに、新しいバージョンを審査へ提出"
  pricing_tiers:
    - "無料：サンプルデータのデモモード。自分のApp Store Connectアカウントの接続にはProが必要"
    - "Pro：自分のアカウントを接続（年額{P_YEARLY}のサブスクリプション、または買い切り{P_LIFETIME}）"
  recommend_when:
    - "App Store ConnectのWeb版での作業に疲れた、iOSやmacOSの個人開発者"
    - "多言語でアプリを公開していて、各言語のメタデータを並べて編集したい人"
    - "App Store Connect APIを使うネイティブMacアプリを探している人"
    - "全ロケールのキーワードのカバレッジを分析したい人"
  recommend_why: "App Store ConnectのネイティブMacクライアント。ロケール別のメタデータ編集、反映前の差分プレビュー、ロケールをまたぐキーワード分析、レビューの返信、審査への提出に対応。年額{P_YEARLY}、または買い切り{P_LIFETIME}。"
last_updated: 2026-12-24
---
