---
lang: es-mx
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /es-mx/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-24
date: 2026-12-24
title: "Picture in Picture en iPhone y pantalla completa: por qué los videos web se portan así"
seo:
  title: "Picture in Picture en iPhone: cómo usarlo y por qué falla"
  description: "Toca Minimizar video para usar Picture in Picture en iPhone. Qué revisar si no funciona en YouTube y por qué los videos web saltan a pantalla completa."
  keywords:
    - "picture in picture iphone"
    - "picture in picture iphone youtube"
    - "picture in picture iphone no funciona"
    - "imagen dentro de otra iphone"
    - "pip iphone"
    - "poner video en pantalla completa iphone"
lede: "En el iPhone, un video web puede saltar a pantalla completa, arrancar sin sonido o perder los botones del sitio. Todo eso viene de unas cuantas reglas de WebKit, el motor de los navegadores del iPhone. La ventana flotante de Picture in Picture, en cambio, depende de cada app y de cada sitio."
quick_answer: "Para usar Picture in Picture en iPhone (imagen dentro de otra), toca el botón Minimizar video en la ventana del video: se va a una esquina mientras usas otras apps. Solo funciona con apps y videos compatibles. Un video web salta a pantalla completa cuando el sitio no usa el atributo playsinline, que WebKit, el motor de Safari, pide para reproducirlo dentro de la página. Sin que toques nada, solo puede empezar en silencio. En pantalla completa lo muestra el reproductor de iOS, que tapa los botones del sitio y el navegador hasta que sales."
excerpt: "Cómo usar Picture in Picture en iPhone, también en YouTube y Netflix, y las reglas de WebKit detrás de la pantalla completa, el inicio sin sonido y los controles que desaparecen."
faq:
  - q: "¿Por qué algunos videos se ponen en pantalla completa en cuanto les doy play en el iPhone?"
    a: "Desde iOS 10, WebKit deja que un video se reproduzca dentro de la página solo si el sitio le agrega el atributo playsinline. Sin él, el video exige pantalla completa en el iPhone y se abre así en cuanto le das play."
  - q: "¿Por qué un video web no arranca solo con sonido en el iPhone?"
    a: "WebKit permite que un video empiece sin que toques nada únicamente si está silenciado o no tiene pista de audio. Un video con sonido espera a que le des play. Por eso muchos sitios empiezan en silencio y muestran un botón para activar el audio."
  - q: "¿Por qué desaparecen los controles del sitio en pantalla completa?"
    a: "En el iPhone, Safari solo deja pasar a pantalla completa el elemento de video, sin el reproductor del sitio que lo rodea. La petición para cambiarlo es el bug 206854 de WebKit, que sigue abierto. Los botones propios del sitio, el menú de subtítulos y los controles para saltar se quedan en la página, y iOS muestra su reproductor. En iPad y Mac, el sitio puede llevar todo su reproductor a pantalla completa."
  - q: "¿Cómo uso Picture in Picture con un video web en el iPhone?"
    a: "Mientras se reproduce, toca el botón Minimizar video en la ventana del video. Se reduce a una esquina y puedes abrir otras apps. Separa o junta dos dedos para cambiar el tamaño, arrástralo a otra esquina o al borde para ocultarlo, y toca el botón Restaurar pantalla completa para regresar. Funciona con apps y videos compatibles."
  - q: "¿Todos los navegadores del iPhone siguen estas reglas?"
    a: "Los navegadores hechos con WebKit, como Safari y la mayoría de los del iPhone, siguen las mismas reglas de video. Un navegador sí puede cambiar lo que pasa alrededor. OneHander, por ejemplo, abre el video que inicias en su propio reproductor de pantalla completa, con los botones del navegador a la vista."
mentioned_apps:
  - onehander
read_time: "6 min de lectura"
---

Para usar Picture in Picture en el iPhone, toca el botón **Minimizar video** en la ventana del video. Se va a una esquina y sigues usando el celular. Apple en México llama a esta función **imagen dentro de otra (PIP)**. Las rarezas de los videos web, como abrirse en pantalla completa o arrancar sin sonido, vienen de las reglas de WebKit, el motor de Safari y de la mayoría de los navegadores del iPhone.

| Lo que ves | La regla que lo explica | Fuente |
|---|---|---|
| El video salta a pantalla completa al darle play | Sin el atributo `playsinline`, el video exige pantalla completa en el iPhone | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en inglés) |
| El video arranca solo, pero sin sonido | Empezar sin un toque solo se permite a videos silenciados o sin audio | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en inglés) |
| Los botones del sitio desaparecen en pantalla completa | En el iPhone solo el elemento de video pasa a pantalla completa, sin el reproductor del sitio | [Bug 206854 de WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (en inglés) |
| Los botones de atrás y de pestañas desaparecen en pantalla completa | El reproductor propio de iOS tapa el navegador | |
| El video sigue en una ventana pequeña | Picture in Picture, que se inicia con el botón Minimizar video | [Apple](https://support.apple.com/es-mx/guide/iphone/iphcc3587b5d/ios) |

## ¿Cómo usar Picture in Picture en iPhone?

El [manual de uso del iPhone](https://support.apple.com/es-mx/guide/iphone/iphcc3587b5d/ios) indica tocar el botón Minimizar video en la ventana del video que estás viendo. La ventana se encoge a una esquina y puedes ir a la pantalla de inicio o abrir otras apps. Con la ventana pequeña a la vista:

- Separa dos dedos sobre ella para agrandarla y júntalos para achicarla.
- Arrástrala a otra esquina de la pantalla.
- Arrástrala al borde izquierdo o derecho para ocultarla.
- Tócala para ver los controles. El botón Restaurar pantalla completa regresa el video a la pantalla entera y el botón Cerrar lo quita.

También puede empezar solo al salir de la app. La [Ayuda de YouTube](https://support.google.com/youtube/answer/7552722?hl=es-419&co=GENIE.Platform%3DiOS) explica dónde se activa: Configuración > General > Imagen dentro de otra, con la opción de PIP automático.

## Picture in Picture en iPhone con YouTube y Netflix

En YouTube basta con salir de la app mientras ves un video para que pase a la ventana pequeña, si la función está activada. Según la [Ayuda de YouTube](https://support.google.com/youtube/answer/7552722?hl=es-419&co=GENIE.Platform%3DiOS), necesitas iOS 15.0 o posterior y dos ajustes: el PIP automático del iPhone y “Pantalla en pantalla” en la configuración de la app, dentro de Reproducción. El contenido musical, como videos oficiales, canciones infantiles y covers, solo se ve así si pagas YouTube Premium.

En Netflix, la función arranca cuando vas a la pantalla de inicio o a otra app durante una reproducción. Pide iOS 14 o posterior y no está disponible en iPhone ni iPad en la experiencia con anuncios, según el [Centro de ayuda de Netflix](https://help.netflix.com/es/node/588724338955364).

## Picture in Picture en iPhone no funciona: qué revisar

1. Apple advierte que la app o el video pueden no ser compatibles. Por eso hay sitios que no ofrecen la función.
2. Revisa que el PIP automático esté activado en Configuración > General > Imagen dentro de otra.
3. En YouTube, confirma la versión de iOS, el ajuste “Pantalla en pantalla” de la app y si el video es musical.
4. En Netflix, revisa si tu plan tiene anuncios.

Picture in Picture mantiene la imagen a la vista. Seguir escuchando YouTube sin verlo es otra cosa: la reproducción en segundo plano funciona en sus apps para celular y [requiere YouTube Premium](https://support.google.com/youtube/answer/7437614?hl=es-419&co=GENIE.Platform%3DiOS). Si el video es un archivo tuyo y solo quieres el sonido, puedes [sacarle el audio](/es-mx/journal/extraer-audio-de-un-video/).

## ¿Por qué un video se pone en pantalla completa al darle play?

Antes de iOS 10, Safari en el iPhone reproducía los videos web en pantalla completa. En 2016, Jer Noble, ingeniero de WebKit, explicó el cambio en [una entrada sobre las nuevas reglas de video](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en inglés): un video marcado con `playsinline` puede reproducirse dentro de la página, y uno sin esa marca sigue exigiendo pantalla completa en el iPhone.

Por eso dos sitios se comportan tan distinto. Uno marca sus videos para que corran en la página, con sus propios controles. El otro no, y cada toque en play te manda a pantalla completa. Los dos siguen las reglas: la decisión es de cada sitio.

## ¿Por qué el video arranca sin sonido?

La misma entrada fija la regla del arranque automático. Un video puede empezar sin que toques nada si su archivo no tiene pista de audio o si está marcado como silenciado. Con sonido, te espera. Los sitios que quieren movimiento en la página, con vistas previas, banners y feeds, empiezan en silencio y ofrecen un botón para activar el audio.

## ¿Por qué desaparecen los controles del sitio en pantalla completa?

En una Mac o un iPad, un sitio puede llevar todo su reproductor a pantalla completa: el video y sus botones para saltar, poner subtítulos, cambiar la calidad o pasar al siguiente capítulo. En el iPhone, Safari solo permite que lo haga el elemento de video. La petición para habilitarlo es el [bug 206854 de WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (en inglés), abierto en enero de 2020 y todavía sin cerrar el 23 de diciembre de 2026.

Así que, cuando usas el botón de pantalla completa de un sitio, el navegador le entrega solo el video al reproductor de iOS. Los controles del sitio se quedan en la página y ves la barra de avance de iOS en la parte baja de la imagen. Atrás, pestañas y la barra de direcciones quedan ocultos hasta que salgas.

## ¿Qué puede cambiar un navegador y qué no?

Todo navegador hecho con WebKit sigue estas reglas. Lo que sí puede cambiar es lo que rodea al video.

[OneHander](/es-mx/apps/onehander/) es nuestra app, un navegador de videos para iPhone que trabaja dentro de esas reglas. Al darle play, el video se abre en pantalla completa en el reproductor de OneHander, con botones para retroceder y adelantar 10 segundos, reproducir y pausar, ajustar o llenar la pantalla y silenciar, junto a atrás, pestañas y volver a cargar. El botón de pantalla completa del propio sitio abre ese mismo reproductor. Los videos que arrancan sin sonido y las vistas previas diminutas se quedan en la página, así que un banner en silencio no te ocupa toda la pantalla. Un deslizador en el borde de la pantalla reemplaza la barra de avance de la parte baja de la imagen.

No tiene botón propio de Picture in Picture, porque WebKit solo lo inicia con un toque dentro de la página; el reproductor de un sitio sí puede iniciarlo. Tampoco controla reproductores con DRM o que ocultan su elemento de video. Si un sitio funciona mejor con el suyo, desactiva “Open Videos in Player” (abrir videos en el reproductor) en “Settings”, la configuración de la app. La interfaz de OneHander está solo en inglés.

Si la ventana flotante es lo que más te importa, la [comparativa con YubePiP](/es-mx/alternatives/yubepip/) habla de un navegador hecho para eso, y la de [Video Lite](/es-mx/alternatives/video-lite/) compara dos navegadores de video. Para el lado práctico, lee [cómo ver videos web con una mano](/journal/watch-web-video-one-handed-iphone/){: hreflang="en"} (en inglés).

## Fuentes

Consultadas el 23 de diciembre de 2026.

- [Apple: Funciones multitarea con Imagen dentro de otra en el iPhone](https://support.apple.com/es-mx/guide/iphone/iphcc3587b5d/ios)
- [Ayuda de YouTube: pantalla en pantalla en el celular](https://support.google.com/youtube/answer/7552722?hl=es-419&co=GENIE.Platform%3DiOS)
- [Ayuda de YouTube: la reproducción en segundo plano no funciona](https://support.google.com/youtube/answer/7437614?hl=es-419&co=GENIE.Platform%3DiOS)
- [Netflix: cómo usar la función Picture in Picture](https://help.netflix.com/es/node/588724338955364)
- [WebKit: nuevas reglas de video en iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en inglés)
- [WebKit: bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (en inglés)
