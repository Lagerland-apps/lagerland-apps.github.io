---
lang: es
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /es/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Por qué el vídeo web cambia en el iPhone: pantalla completa, vídeo en la página e imagen dentro de imagen"
seo:
  title: "Vídeo a pantalla completa en iPhone: por qué va distinto"
  description: "Por qué en el iPhone los vídeos de la web saltan a pantalla completa, no empiezan con sonido y pierden sus botones, y cómo va la imagen dentro de imagen."
  keywords:
    - "video pantalla completa iphone"
    - "videos pantalla completa iphone"
    - "pantalla completa safari iphone"
    - "imagen dentro de imagen iphone"
    - "playsinline"
    - "playsinline video html"
lede: "La misma web de vídeos puede parecer otro producto en el iPhone. Los vídeos saltan a pantalla completa, se niegan a empezar con sonido o pierden los botones de la web en cuanto llenan la pantalla. Todo eso sale de unas pocas reglas de WebKit, el motor que usan los navegadores del iPhone, y cuando las conoces, el comportamiento raro tiene sentido."
quick_answer: "Los vídeos de la web se comportan distinto en el iPhone por las reglas de WebKit, el motor de navegador de Safari y de la mayoría de los navegadores del iPhone. Un vídeo solo se reproduce dentro de la página cuando la web lo marca con el atributo playsinline; sin él, la reproducción pasa directamente a pantalla completa. Un vídeo solo puede empezar solo cuando está silenciado o no tiene sonido. Y en el iPhone solo el propio elemento de vídeo puede pasar a pantalla completa, así que una web no puede llevar a pantalla completa todo su reproductor, con sus botones propios, como sí puede en un iPad o un Mac. Por eso el vídeo a pantalla completa se reproduce en el reproductor propio de iOS, que tapa el navegador hasta que sales. Imagen dentro de imagen encoge el vídeo a una esquina de la pantalla: toca el botón de imagen dentro de imagen en la ventana del vídeo, en las apps y los vídeos que lo admiten."
excerpt: "La reproducción dentro de la página, la reproducción automática silenciada, la pantalla completa solo para el vídeo e imagen dentro de imagen: las reglas de WebKit detrás de las rarezas del vídeo web en el iPhone, con fuentes de Apple y de WebKit, y lo que un navegador de vídeo puede cambiar y lo que no."
faq:
  - q: "¿Por qué algunos vídeos pasan a pantalla completa en cuanto toco reproducir en el iPhone?"
    a: "Desde iOS 10, WebKit solo deja que un vídeo se reproduzca dentro de la página si la web añade el atributo playsinline. Un vídeo sin él sigue necesitando la pantalla completa para reproducirse en el iPhone, así que al tocar reproducir se abre a pantalla completa de inmediato."
  - q: "¿Por qué un vídeo de la web no se reproduce solo con sonido en el iPhone?"
    a: "WebKit solo deja que un vídeo empiece sin que lo toques cuando está silenciado o su fuente no tiene pista de audio. Un vídeo con sonido espera a que toques reproducir. Por eso muchas webs empiezan sin sonido y muestran un botón para activarlo."
  - q: "¿Por qué desaparecen los controles de la web cuando el vídeo pasa a pantalla completa en el iPhone?"
    a: "En el iPhone, Safari solo deja pasar a pantalla completa al elemento de vídeo, no al reproductor de la web que lo rodea. El error 206854 de WebKit, todavía abierto, recoge la petición de cambiarlo. Los botones propios de la web, los menús de subtítulos y los controles para saltar se quedan en la página, y iOS muestra su propio reproductor. En el iPad y el Mac, las webs sí pueden llevar a pantalla completa todo su reproductor."
  - q: "¿Cómo uso la imagen dentro de imagen con un vídeo de la web en el iPhone?"
    a: "Mientras se reproduce un vídeo, toca el botón de imagen dentro de imagen en la ventana del vídeo. El vídeo se reduce a una esquina de la pantalla para que puedas abrir otras apps. Separa o junta los dedos para cambiar su tamaño, arrástralo a otra esquina o sácalo por el borde para ocultarlo, y toca el botón de pantalla completa de la ventana pequeña para volver. Funciona con las apps y los vídeos que lo admiten."
  - q: "¿Siguen estas reglas todos los navegadores del iPhone?"
    a: "Los navegadores basados en WebKit, entre ellos Safari y la mayoría de los navegadores del iPhone, siguen las mismas reglas de vídeo. Aun así, un navegador puede cambiar lo que pasa alrededor. OneHander, por ejemplo, abre el vídeo que inicias en su propio reproductor a pantalla completa, con los botones del navegador todavía en pantalla."
mentioned_apps:
  - onehander
read_time: "5 min de lectura"
---

El vídeo de la web en el iPhone sigue unas pocas reglas que pone WebKit, el motor de Safari y de la mayoría de los navegadores del iPhone. Cada una explica un comportamiento que parece un fallo.

| Lo que ves | La regla que hay detrás | Fuente |
|---|---|---|
| Un vídeo salta a pantalla completa en cuanto tocas reproducir | Sin el atributo `playsinline`, el vídeo necesita la pantalla completa en el iPhone | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en inglés) |
| Un vídeo empieza solo, pero sin sonido | La reproducción automática sin tocar nada solo se permite con vídeo silenciado o sin audio | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en inglés) |
| Los botones de la web desaparecen en pantalla completa | En el iPhone solo el elemento de vídeo pasa a pantalla completa, no el reproductor de la web | [Error 206854 de WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (en inglés) |
| Atrás y pestañas desaparecen en pantalla completa | El reproductor propio de iOS tapa el navegador | |
| Un vídeo sigue en una ventana pequeña | Imagen dentro de imagen, que se inicia con su botón en la ventana del vídeo | [Apple](https://support.apple.com/es-es/guide/iphone/iphcc3587b5d/ios) |

## Dentro de la página o a pantalla completa: la regla playsinline

Antes de iOS 10, Safari reproducía a pantalla completa los vídeos de la web en el iPhone. En 2016, Jer Noble, ingeniero de WebKit, describió el cambio en [New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (en inglés): un vídeo marcado con el atributo `playsinline` puede reproducirse dentro de la página, mientras que uno sin él sigue necesitando la pantalla completa para reproducirse en el iPhone.

Por eso dos webs se comportan de forma tan distinta. Una marca sus vídeos para reproducirse en la página, así que se ven ahí, con los controles de la web. La otra no, así que cada toque en reproducir te lanza a pantalla completa. Las dos cumplen las reglas; cada web eligió lo suyo.

## Por qué la reproducción automática empieza sin sonido

El mismo artículo fijó la regla de la reproducción automática. Un vídeo puede empezar sin que lo toques si su fuente no tiene pista de audio o si está marcado como `muted`. Un vídeo con sonido te espera. Las webs que quieren movimiento en la página, como avances, banners o listas de vídeos, empiezan sin sonido y ofrecen un botón para activarlo. Por eso un avance se reproduce en silencio hasta que lo tocas.

## Por qué los controles de la web desaparecen en pantalla completa

En un Mac o un iPad, una web puede llevar a pantalla completa todo su reproductor: el vídeo y sus propios botones para saltar, los subtítulos, la calidad y el siguiente episodio. En el iPhone, Safari solo deja pasar a pantalla completa al elemento de vídeo. La petición de añadir la Fullscreen API en el iPhone es el [error 206854 de WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (en inglés), abierto en enero de 2020 y todavía abierto el 3 de diciembre de 2026.

Así que, cuando el botón de pantalla completa de una web se ejecuta en el iPhone, el navegador pasa el vídeo solo al reproductor propio de iOS. Los controles propios de la web se quedan en la página. Lo que tienes son los controles de iOS, con la barra de progreso a lo ancho de la parte inferior de la imagen, y el navegador que lo rodea desaparece: atrás, pestañas y la barra de direcciones quedan ocultos hasta que sales de la pantalla completa.

## Dónde encaja la imagen dentro de imagen

Imagen dentro de imagen es la forma que tiene iOS de mantener un vídeo en marcha mientras haces otra cosa. La [guía de Apple sobre imagen dentro de imagen](https://support.apple.com/es-es/guide/iphone/iphcc3587b5d/ios) indica que toques su botón en la ventana del vídeo; el vídeo se reduce a una esquina de la pantalla para que puedas abrir otras apps. Separa o junta los dedos para cambiar su tamaño, arrástralo a otra esquina, sácalo por el borde izquierdo o derecho para ocultarlo, y toca el botón de pantalla completa de la ventana pequeña para volver. Según Apple, funciona con las apps y los vídeos compatibles, así que algunas webs no la ofrecen.

## Lo que un navegador puede cambiar y lo que no

Todos los navegadores basados en WebKit siguen estas reglas. Lo que pueden cambiar es lo que pasa alrededor del vídeo.

[OneHander](/es/apps/onehander/), el navegador de vídeo que hacemos para iPhone, funciona dentro de esas reglas. Cuando tocas reproducir en un vídeo, OneHander lo abre a pantalla completa en su propio reproductor, no en el de iOS, con retroceder y avanzar 10 segundos, reproducir y pausar, ajustar o llenar la pantalla y silenciar junto a los botones de atrás, pestañas y recargar. El botón de pantalla completa de la propia web abre el mismo reproductor. Los vídeos que se reproducen solos sin sonido y las vistas previas diminutas se quedan en la página, así que un banner silencioso no se apodera de la pantalla. Una cinta en el borde de la pantalla sustituye a la barra de progreso que cruza la parte inferior de la imagen.

Algunos límites siguen ahí. OneHander no tiene un botón propio de imagen dentro de imagen, porque WebKit solo la inicia con un toque dentro de la página; el reproductor de la web todavía puede iniciarla. Los reproductores que usan DRM y los que esconden su elemento de vídeo no se pueden controlar. Si una web funciona mejor con su propio reproductor, desactiva «Open Videos in Player» en los ajustes.

Para la parte práctica, lee [cómo ver vídeos de la web con una mano en el iPhone](/es/journal/watch-web-video-one-handed-iphone/). Si la imagen dentro de imagen es lo que más te importa, nuestra comparativa con [YubePiP](/es/alternatives/yubepip/) trata de un navegador construido alrededor de ella, y [OneHander y Video Lite](/es/alternatives/video-lite/) compara dos navegadores de vídeo.
