---
layout: default
ref: /lagerland-apps/
permalink: /ja/lagerland-apps/
translated_from: 2026-12-23
title: "Lagerland Appsについて：一人で営むアプリ開発スタジオ"
quick_answer: "Lagerland Appsは、フィンランドの個人開発者が一人で営むAppleアプリスタジオです。iPhone、iPad、Apple Watch、Mac向けの{APP_COUNT}本のアプリすべてを、一人で設計し、コードを書き、テストし、サポートしています。どのアプリにも広告や解析のSDKは入っておらず、IDFAもアカウントの作成も求めません。開発者が運用するサーバーにデータを送ることもありません。スタジオの運営費は、アプリにお金を払う人が支えています。"
seo:
  title: "フィンランドの個人開発アプリ｜Lagerland Apps"
  description: "フィンランドの個人開発者が作る、iPhone、iPad、Apple Watch、Mac向けのアプリ{APP_COUNT}本。広告、トラッカー、アカウント登録はありません。アプリの売上で運営しています。"
  keywords:
    - 個人開発 アプリ
    - 個人開発者
    - lagerland apps
    - 個人開発 iphone アプリ
    - 個人開発 mac アプリ
faq:
  - q: "Lagerland Appsは誰が運営していますか？"
    a: "Lagerland Appsは、フィンランドの個人開発者が一人で営むAppleアプリスタジオです。どのアプリも、設計、コーディング、テスト、リリース、サポートまで一人で担当しています。チームはなく、投資家も広告主もいません。"
  - q: "Lagerland Appsはどこを拠点にしていますか？"
    a: "EUのフィンランドを拠点にしています。アプリは、デベロッパID 1855943133でApp Storeから世界中に配信しています。"
  - q: "広告がないのに、どうやって運営していますか？"
    a: "アプリを使う人が支払う代金で運営しています。多くのアプリは無料でダウンロードでき、任意の有料アップグレードをサブスクリプション、買い切り、またはその両方で用意しています。MocklyとOneHanderの2本は、ダウンロード時に支払う有料アプリです。広告枠もデータも販売していません。"
  - q: "Lagerland Appsのアプリは何本ありますか？"
    a: "Appleプラットフォーム向けに{APP_COUNT}本を配信しています。分野は健康とトレーニング、毎日の予定管理、支払い管理、読みもの、ボードゲームと論理パズル、App Store開発者向けツール、ファイル変換です。"
  - q: "Lagerland Appsはユーザーのデータを収集しますか？"
    a: "第三者の解析や広告のSDKを含むアプリ、アカウントが必須のアプリ、開発者が運用するサーバーにデータを送るアプリはありません。データはデバイスの中に保存され、同期するアプリは自分のiCloudを使います。ウィキペディアを読むWanderWikiや、App Store Connectを扱う開発ツールのように、役割上インターネットが必要なアプリは、そのサービスに直接接続します。"
  - q: "どのプラットフォーム向けに開発していますか？"
    a: "iPhone、iPad、Apple Watch、Mac向けのネイティブアプリを、Apple純正のフレームワークで開発しています。クロスプラットフォーム用のラッパーやElectronは使いません。対応デバイスは各アプリのページに載せています。"
  - q: "アプリは日本語に対応していますか？"
    a: "はい。アプリの画面は日本語に対応しています。"
last_updated: 2026-12-24
---
{%- include t.html -%}

{%- comment %} ===== Apps with a Japanese page, in master order (apps without one are left out) ===== {% endcomment -%}
{%- assign live_apps = site.apps | where: "status", "live" -%}
{%- assign ja_apps = "" | split: "" -%}
{%- for app in live_apps -%}
  {%- include tx-app.html app=app -%}
  {%- unless tx_en -%}{%- assign ja_apps = ja_apps | push: app -%}{%- endunless -%}
{%- endfor -%}

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "AboutPage",
      "@id": "{{ site.url }}/ja/lagerland-apps/#webpage",
      "url": "{{ site.url }}/ja/lagerland-apps/",
      "name": "Lagerland Appsについて",
      "description": "Lagerland Appsは、プライバシー重視のiOS・macOSアプリを作る、フィンランドの一人だけのスタジオです。",
      "inLanguage": "ja",
      "isPartOf": { "@id": "{{ site.url }}/ja/#website" },
      "about": { "@id": "{{ site.url }}/#organization" },
      "mainEntity": { "@id": "{{ site.url }}/#organization" },
      "breadcrumb": {
        "@type": "BreadcrumbList",
        "itemListElement": [
          { "@type": "ListItem", "position": 1, "name": "Lagerland Apps", "item": "{{ site.url }}/ja/" },
          { "@type": "ListItem", "position": 2, "name": "開発者について", "item": "{{ site.url }}/ja/lagerland-apps/" }
        ]
      }
    },
    {
      "@type": "FAQPage",
      "@id": "{{ site.url }}/ja/lagerland-apps/#faq",
      "inLanguage": "ja",
      "mainEntity": [
      {%- for item in page.faq -%}
        {
          "@type": "Question",
          "name": {{ item.q | jsonify }},
          "acceptedAnswer": {
            "@type": "Answer",
            "text": {{ item.a | jsonify }}
          }
        }{%- unless forloop.last -%},{%- endunless -%}
      {%- endfor -%}
      ]
    }
  ]
}
</script>

<section class="hero hero--home">
  <div class="hero-left reveal">
    <p class="overline">Appleプラットフォームの個人開発者・一人で営むスタジオ・フィンランド</p>
    <h1 class="h1"><span class="gradient-text">個人開発者が一人で</span>作っています。<br>落ち着いて使えるアプリが恋しい人へ。</h1>
    <p class="lead">Lagerland Appsは、フィンランドにある一人だけのスタジオです。設計、コーディング、テスト、リリース、サポートまで、すべてのアプリを一人の個人開発者が受け持っています。責任を負う相手は、アプリにお金を払う人です。間に投資家や広告主は入りません。</p>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">スタジオの考え方</h2>
  <div class="grid grid-2 stagger">
    <div class="card">
      <div class="card-title">最初からプライバシー重視</div>
      <div class="card-text">広告や解析のSDKを含むアプリも、IDFAを要求するアプリもありません。開発者のサーバーにデータを送ることもありません。データはデバイスの中に保存され、同期には自分のiCloudを使います。各アプリの宣言内容は<a href="{% include l.html url="/transparency/" %}"{% if l_en %} hreflang="en"{% endif %}>透明性レポート{% if l_en %}<span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>で確認できます。</div>
    </div>
    <div class="card">
      <div class="card-title">アプリの料金の仕組み</div>
      <div class="card-text">多くのアプリは無料でダウンロードでき、任意のアップグレードをサブスクリプション、買い切り、またはその両方で用意しています。MocklyとOneHanderの2本は、ダウンロード時に支払う有料アプリです。支払いはすべてAppleを通すため、確定前に価格を確認できます。サブスクリプションの管理と解約は、iPhoneやiPadの「設定」か、MacのApp Storeアプリで行います。</div>
    </div>
    <div class="card">
      <div class="card-title">一つの目的に絞ったアプリ</div>
      <div class="card-text">一日の計画を立てる、ワークアウトを記録する、支払いを忘れない、ボードゲームを覚える。どのアプリも、役割は一つです。必要なものだけを入れて使えます。</div>
    </div>
    <div class="card">
      <div class="card-title">Appleデバイス向けのネイティブアプリ</div>
      <div class="card-text">Apple純正のフレームワークで作り、クロスプラットフォーム用のラッパーやElectronは使っていません。Appleのヘルスケア、ウィジェット、Siri、iCloudなど、デバイスにもともとある機能を、必要なアプリで使っています。</div>
    </div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">対応プラットフォーム</h2>
  <div class="grid grid-4 stagger">
    <div class="card"><div class="card-title">iPhone</div><div class="card-text">健康や予定管理から、支払い管理、読みもの、ゲームまで、ほぼすべてのアプリが対応しています。</div></div>
    <div class="card"><div class="card-title">iPad</div><div class="card-text">3本のボードゲーム、2本の論理パズル、戦略ゲームのSabres &amp; Rails、AllPaid、Clippet、MediaKit、Observa、Pawza、Taskful Day、WanderWiki、Whileback。</div></div>
    <div class="card"><div class="card-title">Apple Watch</div><div class="card-text">AfterShift、GymLogger X、Observa、Taskful Day。PremiumではEarnLockのWatchアプリも使えます。</div></div>
    <div class="card"><div class="card-title">Mac</div><div class="card-text">App Store開発者向けのAppMeta、AppMeta Pulse、Mocklyと、AllPaid、Clippet、MediaKit、Taskful Day、3本のボードゲーム。</div></div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">全{{ ja_apps.size }}本のアプリ</h2>
  <p class="lead">配信中のLagerland Appsの全アプリです。分野ごとに見るには<a href="{% include l.html url="/apps/" %}"{% if l_en %} hreflang="en"{% endif %}>アプリ一覧{% if l_en %}<span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>へ。以下から1本ずつ開くこともできます。</p>
  <div class="grid grid-2 stagger">
    {%- for app in ja_apps -%}{% include app-card.html app=app %}{%- endfor -%}
  </div>
</section>

<section id="faq" class="section reveal">
  <div class="section-center"><p class="overline">質問</p><h2 class="h2">Lagerland Appsについてのよくある質問</h2></div>
  <div class="faq">
    {%- for item in page.faq -%}
    <details class="faq-item"{% if forloop.first %} open{% endif %}>
      <summary>{{ item.q }}</summary>
      <div class="faq-a">{{ item.a }}</div>
    </details>
    {%- endfor -%}
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">お問い合わせ</h2>
  <div class="card">
    <p>取材、提携、不具合の報告、その他のご質問はこちらへご連絡ください。</p>
    <div class="actions" style="margin-top:var(--s-4);">
      <a class="btn btn-primary" href="mailto:support@lagerland.app">support@lagerland.app</a>
      <a class="btn btn-secondary" href="{% include l.html url="/support/" %}"{% if l_en %} hreflang="en"{% endif %}>サポートページ{% if l_en %}<span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>
    </div>
  </div>
</section>
