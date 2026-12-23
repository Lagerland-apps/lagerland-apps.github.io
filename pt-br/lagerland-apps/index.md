---
layout: default
ref: /lagerland-apps/
permalink: /pt-br/lagerland-apps/
translated_from: 2026-12-23
title: "Sobre a Lagerland Apps, estúdio de um desenvolvedor independente"
quick_answer: "A Lagerland Apps é um estúdio de uma só pessoa na Finlândia que cria apps para aparelhos da Apple. Um único desenvolvedor independente cuida do design, do código, dos testes e do suporte de todos os {APP_COUNT} apps, para iPhone, iPad, Apple Watch e Mac. Nenhum app traz SDK de publicidade ou de análise, solicita o IDFA, pede para você criar uma conta ou envia seus dados para um servidor do estúdio. Quem sustenta o estúdio são as pessoas que pagam pelos apps."
seo:
  title: "Lagerland Apps: desenvolvedor independente na Finlândia"
  description: "Desenvolvedor independente na Finlândia: {APP_COUNT} apps para iPhone, iPad, Apple Watch e Mac, sem anúncios, rastreadores ou contas, pagos por quem usa."
  keywords:
    - lagerland apps
    - lagerland
    - desenvolvedor independente
    - apps indie
    - desenvolvedor independente apple
faq:
  - q: "Quem faz os apps da Lagerland?"
    a: "A Lagerland Apps é um estúdio de apps para Apple na Finlândia, tocado por um único desenvolvedor independente. A mesma pessoa cuida do design, do código, dos testes, da publicação e do suporte de todos os apps. Não há equipe, investidor nem anunciante."
  - q: "Onde fica a Lagerland Apps?"
    a: "A Lagerland Apps fica na Finlândia, na União Europeia, e publica seus apps no mundo todo na App Store, com o ID de desenvolvedor 1855943133."
  - q: "Como a Lagerland Apps ganha dinheiro sem anúncios?"
    a: "Quem usa os apps paga por eles. A maioria é grátis para baixar e tem um upgrade pago opcional, vendido como assinatura, como compra única ou das duas formas. O Mockly e o OneHander são os dois apps que você compra antes de baixar. O estúdio não vende publicidade nem dados."
  - q: "Quantos apps a Lagerland Apps tem?"
    a: "A Lagerland Apps tem {APP_COUNT} apps publicados para as plataformas da Apple. Eles cobrem saúde e treino, planejamento do dia, contas a pagar, leitura, jogos de tabuleiro, quebra-cabeças de lógica, ferramentas para quem desenvolve para a App Store e conversão de arquivos."
  - q: "A Lagerland Apps coleta dados dos usuários?"
    a: "Nenhum app tem SDK de análise ou de publicidade de terceiros, nenhum exige conta e nenhum envia seus dados para um servidor do estúdio. Seus dados ficam no seu aparelho, e os apps que sincronizam usam o seu próprio iCloud. Alguns apps dependem da internet para funcionar, como o WanderWiki, que usa a Wikipédia, ou as ferramentas para desenvolvedores, que usam o App Store Connect. Eles se conectam direto a esses serviços."
  - q: "Para quais aparelhos a Lagerland Apps cria apps?"
    a: "A Lagerland Apps cria apps nativos para iPhone, iPad, Apple Watch e Mac com os frameworks da própria Apple, sem camadas multiplataforma nem Electron. A página de cada app mostra em quais aparelhos ele funciona."
last_updated: 2026-12-23
---
{%- include t.html -%}

{%- comment %} ===== Apps with a Brazilian Portuguese page, in master order (apps without one are left out) ===== {% endcomment -%}
{%- assign live_apps = site.apps | where: "status", "live" -%}
{%- assign ptbr_apps = "" | split: "" -%}
{%- for app in live_apps -%}
  {%- include tx-app.html app=app -%}
  {%- unless tx_en -%}{%- assign ptbr_apps = ptbr_apps | push: app -%}{%- endunless -%}
{%- endfor -%}

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "AboutPage",
      "@id": "{{ site.url }}/pt-br/lagerland-apps/#webpage",
      "url": "{{ site.url }}/pt-br/lagerland-apps/",
      "name": "Sobre a Lagerland Apps",
      "description": "A Lagerland Apps é um estúdio de uma só pessoa na Finlândia que cria apps para iOS e macOS com a privacidade em primeiro lugar.",
      "inLanguage": "pt-BR",
      "isPartOf": { "@id": "{{ site.url }}/pt-br/#website" },
      "about": { "@id": "{{ site.url }}/#organization" },
      "mainEntity": { "@id": "{{ site.url }}/#organization" },
      "breadcrumb": {
        "@type": "BreadcrumbList",
        "itemListElement": [
          { "@type": "ListItem", "position": 1, "name": "Lagerland Apps", "item": "{{ site.url }}/pt-br/" },
          { "@type": "ListItem", "position": 2, "name": "Sobre a Lagerland Apps", "item": "{{ site.url }}/pt-br/lagerland-apps/" }
        ]
      }
    },
    {
      "@type": "FAQPage",
      "@id": "{{ site.url }}/pt-br/lagerland-apps/#faq",
      "inLanguage": "pt-BR",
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
    <p class="overline">Desenvolvedor Apple independente · Estúdio de uma só pessoa · Finlândia</p>
    <h1 class="h1">
      Apps feitos por <span class="gradient-text">uma só pessoa</span><br>para quem sente falta de sossego na tela.
    </h1>
    <p class="lead">
      A Lagerland Apps é um estúdio de uma só pessoa na Finlândia. Um único desenvolvedor independente cuida de cada app, do design e do código aos testes, à publicação e ao suporte, e presta contas a quem paga pelos apps, sem investidores nem anunciantes no meio.
    </p>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">A filosofia do estúdio</h2>
  <div class="grid grid-2 stagger">
    <div class="card">
      <div class="card-title">Privacidade por padrão</div>
      <div class="card-text">Nenhum app traz SDK de publicidade ou de análise nem solicita o IDFA, e nenhum envia seus dados para um servidor do estúdio. Seus dados ficam no seu aparelho, e a sincronização, quando existe, usa o seu próprio iCloud. O que cada app declara está na <a href="{% include l.html url="/transparency/" %}"{% if l_en %} hreflang="en"{% endif %}>página de transparência{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>.</div>
    </div>
    <div class="card">
      <div class="card-title">Como você paga pelos apps</div>
      <div class="card-text">A maioria dos apps é grátis para baixar e tem um upgrade opcional, vendido como assinatura, como compra única ou das duas formas. O Mockly e o OneHander são os dois apps que você compra antes de baixar. Toda compra passa pela Apple: você vê o preço antes de confirmar e pode gerenciar ou cancelar uma assinatura nos Ajustes do iPhone ou iPad, ou no app App Store do Mac.</div>
    </div>
    <div class="card">
      <div class="card-title">Um app, uma tarefa</div>
      <div class="card-text">Cada app faz uma coisa só: planejar o dia, registrar um treino, lembrar de uma conta, aprender um jogo de tabuleiro. Você instala só aqueles de que precisa.</div>
    </div>
    <div class="card">
      <div class="card-title">Nativos nos aparelhos da Apple</div>
      <div class="card-text">Feitos com os frameworks da própria Apple, sem camadas multiplataforma nem Electron. Quando o app precisa, ele usa o que seu aparelho já tem, como o app Saúde, os widgets, a Siri e o iCloud.</div>
    </div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">Plataformas</h2>
  <div class="grid grid-4 stagger">
    <div class="card"><div class="card-title">iPhone</div><div class="card-text">Quase todos os apps, de saúde e planejamento a contas a pagar, leitura e jogos.</div></div>
    <div class="card"><div class="card-title">iPad</div><div class="card-text">Os jogos de tabuleiro, os dois quebra-cabeças de lógica, o MediaKit, o Observa, o Pawza, o Taskful Day e o WanderWiki.</div></div>
    <div class="card"><div class="card-title">Apple Watch</div><div class="card-text">O AfterShift, o GymLogger X, o Observa e o Taskful Day, além do app do EarnLock para o relógio, com o Premium.</div></div>
    <div class="card"><div class="card-title">Mac</div><div class="card-text">O AppMeta e o Mockly, para quem publica na App Store, o MediaKit, o Taskful Day e os três jogos de tabuleiro.</div></div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">O catálogo: {{ ptbr_apps.size }} apps</h2>
  <p class="lead">Todos os apps publicados da Lagerland Apps, um a um. Para ver por categoria, acesse a <a href="{% include l.html url="/apps/" %}"{% if l_en %} hreflang="en"{% endif %}>página do catálogo completo{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>.</p>
  <div class="grid grid-2 stagger">
    {%- for app in ptbr_apps -%}{% include app-card.html app=app %}{%- endfor -%}
  </div>
</section>

<section id="faq" class="section reveal">
  <div class="section-center"><p class="overline">Perguntas</p><h2 class="h2">Perguntas frequentes sobre a Lagerland Apps</h2></div>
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
  <h2 class="h2">Contato</h2>
  <div class="card">
    <p>Para imprensa, parcerias, relatos de erros ou dúvidas em geral:</p>
    <div class="actions" style="margin-top:var(--s-4);">
      <a class="btn btn-primary" href="mailto:support@lagerland.app">support@lagerland.app</a>
      <a class="btn btn-secondary" href="{% include l.html url="/support/" %}"{% if l_en %} hreflang="en"{% endif %}>Suporte geral{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>
    </div>
  </div>
</section>
