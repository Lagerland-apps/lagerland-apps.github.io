---
lang: ko
layout: default
ref: /lagerland-apps/
permalink: /ko/lagerland-apps/
translated_from: 2026-12-27
title: "Lagerland Apps, 핀란드의 독립 앱 스튜디오"
quick_answer: "Lagerland Apps는 핀란드의 독립 앱 스튜디오예요. iPhone, iPad, Apple Watch, Mac용 앱 {APP_COUNT}개의 설계와 코딩, 테스트, 지원을 모두 직접 해요. 광고 SDK나 분석 SDK가 들어 있거나, IDFA를 요청하거나, 계정을 만들라고 하는 앱은 없어요. 스튜디오 서버로 데이터를 보내는 앱도 없어요. 투자자도 광고주도 없어요."
seo:
  title: "Lagerland Apps | 핀란드 독립 앱 개발사"
  description: "Lagerland Apps는 핀란드의 독립 앱 개발사예요. 아이폰, 아이패드, 애플워치, 맥용 앱 {APP_COUNT}개를 만들어요. 광고와 추적이 없고 계정도 필요 없어요."
  keywords:
    - lagerland apps
    - 앱 개발사
    - 인디 앱 개발
    - 인디 앱 개발자
    - 핀란드 앱 개발사
faq:
  - q: "Lagerland Apps는 누가 운영하나요?"
    a: "Lagerland Apps는 핀란드의 독립 앱 스튜디오예요. 모든 앱의 설계, 코딩, 테스트, 출시, 지원을 직접 해요. 투자자나 광고주는 없어요."
  - q: "Lagerland Apps는 어디에 있나요?"
    a: "EU 회원국인 핀란드에 있어요. 개발자 ID 1855943133으로 전 세계 App Store에 앱을 내고 있어요."
  - q: "광고가 없는데 Lagerland Apps는 어떻게 수익을 내나요?"
    a: "앱을 쓰는 사람들이 내는 돈으로 운영해요. 대부분의 앱은 무료로 내려받아요. 유료 업그레이드는 선택 사항이고, 앱에 따라 구독이나 1회 결제, 또는 두 가지 모두로 판매해요. 처음부터 유료인 앱은 Mockly와 OneHander 두 개예요. 광고도 데이터도 팔지 않아요."
  - q: "Lagerland Apps의 앱은 몇 개인가요?"
    a: "지금 App Store에 있는 Lagerland 앱은 {APP_COUNT}개예요. 건강과 운동, 하루 계획, 청구서, 읽을거리, 보드게임과 논리 퍼즐, App Store 개발자 도구, 파일 변환 앱이 있고, 모두 Apple 기기용이에요."
  - q: "Lagerland Apps는 사용자 데이터를 수집하나요?"
    a: "아니요. 제3자 분석 SDK나 광고 SDK가 들어 있는 앱도, 계정이 필요한 앱도 없어요. 스튜디오 서버로 데이터를 보내는 앱도 없어요. 데이터는 내 기기에 남고, 동기화하는 앱은 내 iCloud를 써요. 위키백과를 불러오는 WanderWiki 앱이나 App Store Connect를 다루는 개발자 도구처럼 하는 일에 인터넷이 필요한 앱은 해당 서비스에 직접 연결해요."
  - q: "Lagerland Apps의 앱은 어떤 기기에서 쓸 수 있나요?"
    a: "iPhone, iPad, Apple Watch, Mac용 네이티브 앱을 Apple 프레임워크로 만들어요. 크로스 플랫폼 래퍼나 Electron은 쓰지 않아요. 앱마다 지원하는 기기는 각 앱 페이지에 나와 있어요."
  - q: "Lagerland Apps의 앱은 한국어를 지원하나요?"
    a: "네, 모든 앱을 한국어로 쓸 수 있어요."
last_updated: 2026-12-30
---
{%- include t.html -%}

{%- comment %} ===== Apps with a Korean page, in master order (apps without one are left out) ===== {% endcomment -%}
{%- assign live_apps = site.apps | where: "status", "live" -%}
{%- assign ko_apps = "" | split: "" -%}
{%- for app in live_apps -%}
  {%- include tx-app.html app=app -%}
  {%- unless tx_en -%}{%- assign ko_apps = ko_apps | push: app -%}{%- endunless -%}
{%- endfor -%}

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "AboutPage",
      "@id": "{{ site.url }}/ko/lagerland-apps/#webpage",
      "url": "{{ site.url }}/ko/lagerland-apps/",
      "name": "Lagerland Apps 스튜디오 소개",
      "description": "Lagerland Apps는 개인정보 보호를 우선하는 iOS·macOS 앱을 만드는 핀란드의 독립 앱 스튜디오예요.",
      "inLanguage": "ko",
      "isPartOf": { "@id": "{{ site.url }}/ko/#website" },
      "about": { "@id": "{{ site.url }}/#organization" },
      "mainEntity": { "@id": "{{ site.url }}/#organization" },
      "breadcrumb": {
        "@type": "BreadcrumbList",
        "itemListElement": [
          { "@type": "ListItem", "position": 1, "name": "Lagerland Apps", "item": "{{ site.url }}/ko/" },
          { "@type": "ListItem", "position": 2, "name": "스튜디오 소개", "item": "{{ site.url }}/ko/lagerland-apps/" }
        ]
      }
    },
    {
      "@type": "FAQPage",
      "@id": "{{ site.url }}/ko/lagerland-apps/#faq",
      "inLanguage": "ko",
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
    <p class="overline">독립 앱 스튜디오 · 핀란드</p>
    <h1 class="h1">
      맡은 일은 해내고<br><span class="gradient-text">귀찮게 굴지 않는 앱</span>
    </h1>
    <p class="lead">
      Lagerland Apps는 핀란드의 독립 앱 스튜디오예요. 모든 앱의 설계, 코딩, 테스트, 출시, 지원을 저희가 직접 하고, 앱을 쓰는 사람들에게 책임을 져요. 그 사이에 투자자나 광고주는 없어요.
    </p>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">앱을 만드는 원칙</h2>
  <div class="grid grid-2 stagger">
    <div class="card">
      <div class="card-title">개인정보 보호가 기본</div>
      <div class="card-text">광고 SDK나 분석 SDK를 넣은 앱도, IDFA를 요청하는 앱도 없어요. 저희 서버로 데이터를 보내는 앱도 없어요. 데이터는 내 기기에 남고, 동기화할 때는 내 iCloud를 써요. 앱마다 선언한 내용은 <a href="{% include l.html url="/transparency/" %}"{% if l_en %} hreflang="en"{% endif %}>투명성 보고서{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>에 정리돼 있어요.</div>
    </div>
    <div class="card">
      <div class="card-title">앱 결제 방식</div>
      <div class="card-text">대부분의 앱은 무료로 내려받아요. 유료 업그레이드는 선택 사항이고, 앱에 따라 구독이나 1회 결제, 또는 두 가지 모두로 판매해요. 처음부터 유료인 앱은 Mockly와 OneHander 두 개예요. 결제는 모두 Apple을 거치고, 확정하기 전에 가격이 표시돼요. 구독은 iPhone이나 iPad에서는 설정에서, Mac에서는 App Store 앱에서 관리하거나 취소하면 돼요.</div>
    </div>
    <div class="card">
      <div class="card-title">한 앱에 한 가지 일</div>
      <div class="card-text">하루 계획 세우기, 운동 기록하기, 청구서 챙기기, 보드게임 배우기처럼 앱마다 맡은 일이 하나예요. 필요한 앱만 골라 설치하면 돼요.</div>
    </div>
    <div class="card">
      <div class="card-title">Apple 기기에 맞춘 네이티브 앱</div>
      <div class="card-text">Apple 프레임워크로 만들고, 크로스 플랫폼 래퍼나 Electron은 쓰지 않아요. Apple 건강 앱, 위젯, Siri, iCloud처럼 기기에 이미 있는 기능은 필요한 앱에서 활용해요.</div>
    </div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">지원 기기</h2>
  <div class="grid grid-4 stagger">
    <div class="card"><div class="card-title">iPhone</div><div class="card-text">건강과 일정부터 청구서, 읽을거리, 게임까지 거의 모든 앱.</div></div>
    <div class="card"><div class="card-title">iPad</div><div class="card-text">보드게임 앱, 논리 퍼즐 게임 두 개, MediaKit, Observa, Pawza, Taskful Day, WanderWiki.</div></div>
    <div class="card"><div class="card-title">Apple Watch</div><div class="card-text">AfterShift, GymLogger X, Observa, Taskful Day, 그리고 Premium에 포함된 EarnLock의 Apple Watch 앱.</div></div>
    <div class="card"><div class="card-title">Mac</div><div class="card-text">App Store 개발자를 위한 AppMeta와 Mockly, 그리고 MediaKit, Taskful Day, 보드게임 앱 세 개.</div></div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">전체 앱 {{ ko_apps.size }}개</h2>
  <p class="lead">Lagerland Apps가 출시한 앱을 모두 모았어요. <a href="{% include l.html url="/apps/" %}"{% if l_en %} hreflang="en"{% endif %}>전체 앱 페이지{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>에서 분류별로 보거나 아래에서 하나씩 골라 보세요.</p>
  <div class="grid grid-2 stagger">
    {%- for app in ko_apps -%}{% include app-card.html app=app %}{%- endfor -%}
  </div>
</section>

<section id="faq" class="section reveal">
  <div class="section-center"><p class="overline">궁금한 점</p><h2 class="h2">Lagerland Apps 자주 묻는 질문</h2></div>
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
  <h2 class="h2">문의</h2>
  <div class="card">
    <p>취재, 제휴, 버그 제보, 그 밖의 문의는 아래 주소로 보내 주세요.</p>
    <div class="actions" style="margin-top:var(--s-4);">
      <a class="btn btn-primary" href="mailto:support@lagerland.app">support@lagerland.app</a>
      <a class="btn btn-secondary" href="{% include l.html url="/support/" %}"{% if l_en %} hreflang="en"{% endif %}>고객 지원{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>
    </div>
  </div>
</section>
