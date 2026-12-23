---
layout: default
ref: /lagerland-apps/
permalink: /es-mx/lagerland-apps/
translated_from: 2026-12-23
title: "Acerca de Lagerland Apps, estudio de un desarrollador independiente"
quick_answer: "Lagerland Apps es un estudio de una sola persona en Finlandia que crea apps para dispositivos Apple. Un solo desarrollador independiente diseña, programa, prueba y da soporte a sus {APP_COUNT} apps para iPhone, iPad, Apple Watch y Mac. Ninguna app incluye SDK de publicidad o de analítica, solicita el IDFA ni te pide crear una cuenta, y ninguna envía tus datos a un servidor del estudio. El estudio se sostiene con lo que pagan quienes usan las apps."
seo:
  title: "Desarrollador independiente en Finlandia | Lagerland Apps"
  description: "Desarrollador independiente en Finlandia con {APP_COUNT} apps para iPhone, iPad, Apple Watch y Mac, sin anuncios, rastreadores ni cuentas. Vive de vender sus apps."
  keywords:
    - lagerland apps
    - lagerland
    - desarrollador independiente
    - desarrollador de software independiente
    - desarrollador independiente de apps
faq:
  - q: "¿Quién está detrás de Lagerland Apps?"
    a: "Lagerland Apps es un estudio de una sola persona en Finlandia, a cargo de un solo desarrollador independiente de apps para dispositivos Apple. La misma persona diseña, programa, prueba, publica y da soporte a todas las apps. No tiene equipo, inversionistas ni anunciantes."
  - q: "¿Dónde está Lagerland Apps?"
    a: "Lagerland Apps está en Finlandia, en la Unión Europea, y publica sus apps en todo el mundo en el App Store con el ID de desarrollador 1855943133."
  - q: "¿Cómo se financia Lagerland Apps si no hay anuncios?"
    a: "Quienes usan las apps pagan por ellas. La mayoría se descarga gratis y tiene una mejora de pago opcional, que se vende como suscripción, como compra única o de las dos formas. Mockly y OneHander son las dos apps que se pagan antes de descargarlas. El estudio no vende publicidad ni datos."
  - q: "¿Cuántas apps tiene Lagerland Apps?"
    a: "Lagerland Apps tiene {APP_COUNT} apps publicadas para las plataformas de Apple. Hay apps de salud, entrenamiento, planeación del día, control de pagos, lectura y conversión de archivos, además de juegos de mesa, rompecabezas de lógica y herramientas para desarrolladores del App Store."
  - q: "¿Lagerland Apps recopila datos de los usuarios?"
    a: "Ninguna app incluye un SDK de analítica o de publicidad de terceros, ninguna requiere una cuenta y ninguna envía tus datos a un servidor del estudio. Tus datos se quedan en tu dispositivo, y las apps que se sincronizan usan tu propio iCloud. Las apps que necesitan internet para lo que hacen, como WanderWiki con Wikipedia o las herramientas para desarrolladores con App Store Connect, se conectan directamente a ese servicio."
  - q: "¿Para qué plataformas son las apps de Lagerland?"
    a: "Lagerland Apps crea apps nativas para iPhone, iPad, Apple Watch y Mac con los frameworks de Apple, sin capas multiplataforma ni Electron. La página de cada app indica en qué dispositivos funciona."
last_updated: 2026-12-23
---
{%- include t.html -%}

{%- comment %} ===== Apps with a Mexican Spanish page, in master order (apps without one are left out) ===== {% endcomment -%}
{%- assign live_apps = site.apps | where: "status", "live" -%}
{%- assign esmx_apps = "" | split: "" -%}
{%- for app in live_apps -%}
  {%- include tx-app.html app=app -%}
  {%- unless tx_en -%}{%- assign esmx_apps = esmx_apps | push: app -%}{%- endunless -%}
{%- endfor -%}

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "AboutPage",
      "@id": "{{ site.url }}/es-mx/lagerland-apps/#webpage",
      "url": "{{ site.url }}/es-mx/lagerland-apps/",
      "name": "Acerca de Lagerland Apps",
      "description": "Lagerland Apps es un estudio de una sola persona en Finlandia que crea apps para iOS y macOS que cuidan tu privacidad.",
      "inLanguage": "es-MX",
      "isPartOf": { "@id": "{{ site.url }}/es-mx/#website" },
      "about": { "@id": "{{ site.url }}/#organization" },
      "mainEntity": { "@id": "{{ site.url }}/#organization" },
      "breadcrumb": {
        "@type": "BreadcrumbList",
        "itemListElement": [
          { "@type": "ListItem", "position": 1, "name": "Lagerland Apps", "item": "{{ site.url }}/es-mx/" },
          { "@type": "ListItem", "position": 2, "name": "Acerca de Lagerland Apps", "item": "{{ site.url }}/es-mx/lagerland-apps/" }
        ]
      }
    },
    {
      "@type": "FAQPage",
      "@id": "{{ site.url }}/es-mx/lagerland-apps/#faq",
      "inLanguage": "es-MX",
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
    <p class="overline">Desarrollador independiente de apps para dispositivos Apple · Estudio de una sola persona · Finlandia</p>
    <h1 class="h1">
      Apps hechas por <span class="gradient-text">una sola persona</span><br>para quienes extrañan el software tranquilo.
    </h1>
    <p class="lead">
      Lagerland Apps es un estudio de una sola persona en Finlandia. Un solo desarrollador independiente diseña, programa, prueba, publica y da soporte a cada app. Responde ante quienes pagan por las apps, sin inversionistas ni anunciantes de por medio.
    </p>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">La filosofía del estudio</h2>
  <div class="grid grid-2 stagger">
    <div class="card">
      <div class="card-title">Privacidad desde el inicio</div>
      <div class="card-text">Ninguna app incluye SDK de publicidad o de analítica ni solicita el IDFA, y ninguna envía tus datos a un servidor nuestro. Tus datos se quedan en tu dispositivo, y cualquier sincronización usa tu propio iCloud. El <a href="{% include l.html url="/transparency/" %}"{% if l_en %} hreflang="en"{% endif %}>reporte de transparencia{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a> muestra lo que declara cada app.</div>
    </div>
    <div class="card">
      <div class="card-title">Cómo se pagan las apps</div>
      <div class="card-text">La mayoría de las apps se descarga gratis y tiene una mejora opcional, que se vende como suscripción, como compra única o de las dos formas. Mockly y OneHander son las dos apps que se pagan antes de descargarlas. Todas las compras pasan por Apple: ves el precio antes de confirmar, y administras o cancelas una suscripción en Configuración en el iPhone o iPad, o en la app App Store de la Mac.</div>
    </div>
    <div class="card">
      <div class="card-title">Una app, una tarea</div>
      <div class="card-text">Cada app sirve para una sola cosa: planear el día, registrar un entrenamiento, acordarte de un pago o aprender un juego de mesa. Instalas las que necesitas y nada más.</div>
    </div>
    <div class="card">
      <div class="card-title">Nativas para dispositivos Apple</div>
      <div class="card-text">Están hechas con los frameworks de Apple, sin capas multiplataforma ni Electron. Cuando lo necesitan, usan lo que tu dispositivo ya tiene, como la app Salud, los widgets, Siri e iCloud.</div>
    </div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">Plataformas</h2>
  <div class="grid grid-4 stagger">
    <div class="card"><div class="card-title">iPhone</div><div class="card-text">Casi todas las apps, desde salud y planeación hasta pagos, lectura y juegos.</div></div>
    <div class="card"><div class="card-title">iPad</div><div class="card-text">Los juegos de mesa, los dos rompecabezas de lógica, MediaKit, Observa, Pawza, Taskful Day y WanderWiki.</div></div>
    <div class="card"><div class="card-title">Apple Watch</div><div class="card-text">AfterShift, GymLogger X, Observa y Taskful Day, además de la app de EarnLock para el reloj con Premium.</div></div>
    <div class="card"><div class="card-title">Mac</div><div class="card-text">AppMeta y Mockly, para desarrolladores del App Store; además, MediaKit, Taskful Day y los tres juegos de mesa.</div></div>
  </div>
</section>

<section class="section reveal">
  <h2 class="h2">El catálogo: {{ esmx_apps.size }} apps</h2>
  <p class="lead">Todas las apps publicadas de Lagerland Apps. Explóralas por categoría en la <a href="{% include l.html url="/apps/" %}"{% if l_en %} hreflang="en"{% endif %}>página del catálogo completo{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a> o una por una aquí abajo.</p>
  <div class="grid grid-2 stagger">
    {%- for app in esmx_apps -%}{% include app-card.html app=app %}{%- endfor -%}
  </div>
</section>

<section id="faq" class="section reveal">
  <div class="section-center"><p class="overline">Preguntas</p><h2 class="h2">Preguntas frecuentes sobre Lagerland Apps</h2></div>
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
  <h2 class="h2">Contacto</h2>
  <div class="card">
    <p>Para prensa, colaboraciones, reportes de errores o dudas generales:</p>
    <div class="actions" style="margin-top:var(--s-4);">
      <a class="btn btn-primary" href="mailto:support@lagerland.app">support@lagerland.app</a>
      <a class="btn btn-secondary" href="{% include l.html url="/support/" %}"{% if l_en %} hreflang="en"{% endif %}>Soporte general{% if l_en %} <span class="en-marker">{{ t.english_marker }}</span>{% endif %}</a>
    </div>
  </div>
</section>
