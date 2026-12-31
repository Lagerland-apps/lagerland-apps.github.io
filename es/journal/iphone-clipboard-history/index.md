---
lang: es
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /es/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "¿Tiene el iPhone historial del portapapeles? Por qué ninguna app guarda copias en segundo plano y qué usar"
seo:
  title: "Portapapeles del iPhone: por qué no hay historial y qué usar"
  description: "El portapapeles del iPhone guarda una sola copia y iOS no deja que una app guarde copias en segundo plano. Por qué, «Permitir pegar» y qué funciona."
  keywords:
    - "portapapeles iphone"
    - "como ver el historial del portapapeles en iphone"
    - "portapapeles iphone donde esta"
    - "permitir pegar iphone"
    - "quitar permitir pegar iphone"
    - "pegar desde otras apps iphone"
    - "que significa pegar desde otras apps"
lede: "Copias un número de teléfono, después una dirección, y el número ha desaparecido. El iPhone no trae historial del portapapeles, y una app de portapapeles no puede quedarse en segundo plano guardándolo por ti por dos reglas que Apple escribió a propósito. Este artículo explica las dos, el ajuste que quita la pregunta «Permitir pegar» y las cuatro formas en que una app sí puede reunir lo que copias."
quick_answer: "No. El portapapeles del iPhone guarda una sola copia, y cada copia nueva sustituye a la anterior; iOS 26 no tiene ninguna pantalla con las copias anteriores. Una app de portapapeles tampoco puede suplirlo vigilando en segundo plano, por dos motivos que Apple documenta: cuando sales de una app, iOS la pasa a segundo plano y después la suspende, así que no está en marcha cuando copias; y desde iOS 14 el sistema avisa cuando una app lee algo que copió otra app sin que tú lo pidas, y desde iOS 16 te pide permiso antes. Lo que sí funciona: abre la app de portapapeles después de copiar y guardará tu última copia, y en Ajustes pon su opción «Pegar desde otras apps» en Permitir para que iOS deje de preguntar. Enviar algo con el menú Compartir, tocar un botón de un widget o tocar Guardar en un teclado de portapapeles también guarda una copia sin pasar por la app. El Mac es distinto: Spotlight muestra el historial del portapapeles desde macOS 26, y las apps de portapapeles del Mac guardan cada copia en segundo plano."
excerpt: "Por qué el iPhone guarda una sola copia, las dos reglas de Apple que impiden a las apps de portapapeles guardar en segundo plano, el ajuste «Pegar desde otras apps» y las cuatro formas de tener igualmente un historial del portapapeles en el iPhone."
faq:
  - q: "¿Tiene el iPhone historial del portapapeles?"
    a: "No. El portapapeles del iPhone guarda una sola copia, y cada copia nueva sustituye a la anterior. iOS 26 no trae ninguna lista de copias anteriores. Para tener un historial necesitas una app de portapapeles, y en el iPhone esa app guarda una copia cuando la abres o cuando le envías algo, porque iOS no deja que las apps lean el portapapeles en segundo plano."
  - q: "¿Cómo veo lo que copié antes en el iPhone?"
    a: "Solo está tu última copia: toca un campo de texto y elige Pegar para verla. Todo lo que copiaste antes se sustituyó, salvo que una app de portapapeles lo guardara en su momento. A partir de ahí, la app conserva cada copia que guarda, así que ábrela después de copiar algo que vayas a necesitar más tarde, o configúrala para que guarde sin preguntar."
  - q: "¿Por qué el iPhone me pregunta «Permitir pegar»?"
    a: "Desde iOS 16, iOS te pide permiso cuando una app lee algo que copió otra app, salvo que hayas empezado tú a pegar, por ejemplo tocando Pegar o un botón de pegar del sistema. Apple lo añadió para que las apps no puedan leer tu portapapeles sin que lo sepas. Desde iOS 14, el sistema ya mostraba un aviso cuando ocurría."
  - q: "¿Cómo quito la pregunta «Permitir pegar» para una app?"
    a: "Abre Ajustes, busca la app y pon «Pegar desde otras apps» en Permitir. Las opciones son Preguntar, Denegar y Permitir. Permitir deja que esa app lea lo que copiaste en otras apps sin preguntarte cada vez; Denegar se lo impide. Elige Permitir solo para una app a la que confiarías todo lo que copias."
  - q: "¿Puede una app de portapapeles guardar mis copias en segundo plano en el iPhone?"
    a: "No. Cuando sales de una app, iOS la pasa a segundo plano y después la suspende, así que no está en marcha cuando copias en otra app, y leer la copia de otra app sin que hagas nada provoca un aviso o una pregunta. En el iPhone, una app de portapapeles guarda cuando la abres o cuando le pasas una copia con el menú Compartir, un widget o su teclado. En el Mac, las apps de portapapeles sí pueden guardar cada copia en segundo plano."
  - q: "¿Cómo paso el portapapeles del iPhone al Mac?"
    a: "El Portapapeles Universal de Apple pega tu última copia en un Mac o un iPad cercano con la misma cuenta de Apple, con wifi, Bluetooth y Handoff activados y los dispositivos a menos de 10 m. Conserva la copia poco tiempo y lleva un solo elemento. Para un historial al que puedas volver más tarde desde otro dispositivo, usa una app de portapapeles que sincronice, como Clippet con tu propio iCloud."
mentioned_apps:
  - clippet
read_time: "5 min de lectura"
---

El iPhone no tiene historial del portapapeles. Su portapapeles guarda una copia, y la siguiente la sustituye. iOS está diseñado así, y dos de sus reglas impiden además que una app de portapapeles te lleve el historial en segundo plano. Esto es lo que hace cada regla y lo que sigue funcionando.

## Lo que puede y no puede hacer el portapapeles del iPhone

| Pregunta | Respuesta en iOS 26 | Fuente |
|---|---|---|
| ¿Cuántas copias guarda el portapapeles? | Una. Cada copia nueva sustituye a la anterior | [Documentación de UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} de Apple (en inglés) |
| ¿Hay una lista de copias anteriores? | No | |
| ¿Puedo pegar en el Mac lo que copié en el iPhone? | Sí, con el Portapapeles Universal, durante poco tiempo y a menos de 10 m | [Soporte de Apple](https://support.apple.com/es-es/guide/iphone/iph220ea8dca/ios) |
| ¿Puede una app leer lo que copié en otra app? | Solo con un aviso (iOS 14) o con tu permiso (iOS 16), salvo que hayas empezado tú a pegar | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} y [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (en inglés) |
| ¿Puede una app de portapapeles guardar copias mientras está cerrada? | No | [Ciclo de vida de una app](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (en inglés) |
| ¿Tiene el Mac historial del portapapeles? | Sí, en Spotlight desde macOS 26; macOS 27 lo guarda hasta 7 días | [Soporte de Apple](https://support.apple.com/es-es/guide/mac-help/mchl40d5b86b/mac) |

## Primera regla: la app que dejas deja de ejecutarse

Cuando cambias de app, iOS pasa la que dejas a segundo plano y, poco después, la suspende. La [documentación de Apple sobre el ciclo de vida](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (en inglés) pide que una app en segundo plano haga el menor trabajo posible, y a ser posible ninguno. Una app suspendida no ejecuta código, así que no puede enterarse de que has copiado algo en Safari o en Mail.

iOS deja que una app siga funcionando en segundo plano solo para [fines concretos](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (en inglés), como reproducir audio o seguir la ubicación para la navegación. Vigilar el portapapeles no es uno de ellos. Así que en el iPhone ninguna app de portapapeles ve tus copias mientras está cerrada, da igual cómo esté hecha.

## Segunda regla: leer la copia de otra app necesita tu visto bueno

El portapapeles suele guardar cosas privadas: una contraseña, una dirección, un mensaje que ibas a enviar. Apple restringió el acceso en dos pasos:

- **iOS 14** muestra un aviso cuando una app lee algo que copió otra app, salvo que hayas pedido tú el pegado. Según la [página de UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} de Apple (en inglés), el sistema deduce que lo pediste por tus acciones, como tocar un control del sistema o pulsar Comando + V.
- **iOS 16** va más allá: si la app empieza a pegar por su cuenta, aparece una alerta que te pide permiso antes. La [página de UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} de Apple (en inglés) la describe, y el botón de pegar del sistema es la forma de pegar sin esa pregunta.

Esa alerta es la pregunta «Permitir pegar» que ves. Te protege, y también es la razón por la que una app de portapapeles no puede guardar copias en el iPhone sin decírtelo, salvo que se lo permitas.

## El ajuste que quita la pregunta «Permitir pegar»

Cada app que lee el portapapeles tiene su propio ajuste: abre Ajustes, busca la app y localiza **«Pegar desde otras apps»**. Las opciones son:

| Opción | Qué pasa |
|---|---|
| Preguntar | iOS pregunta cada vez que la app lee algo que copió otra app |
| Denegar | La app no puede leer lo que copian otras apps |
| Permitir | La app lo lee sin preguntar |

En una app de portapapeles de confianza, Permitir es el ajuste que hace que guardar parezca automático: abres la app y tu última copia ya está dentro. Dale Permitir solo a las apps a las que confiarías todo lo que copias.

## Cuatro formas de tener igualmente un historial en el iPhone

Todas funcionan porque abres tú la app o le das tú la copia.

1. **Abre la app después de copiar.** La app guarda lo que haya en el portapapeles cuando pasa a primer plano. Con «Pegar desde otras apps» en Permitir, no hace falta nada más.
2. **Usa el menú Compartir.** Comparte un enlace, una foto o un archivo desde cualquier app y elige la app de portapapeles; guarda el elemento sin que tengas que copiarlo antes.
3. **Toca un botón de un widget.** Un widget de la pantalla de inicio puede abrir la app el tiempo justo para guardar la última copia.
4. **Usa un teclado de portapapeles.** Un teclado personalizado puede mostrar lo que has guardado y escribirlo en cualquier app. La mayoría te pide activar **«Permitir acceso completo»**, que deja que el teclado y su app compartan datos; la [guía de Apple sobre el acceso completo](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (en inglés) enumera lo que permite ese ajuste. En los campos de contraseña el iPhone pasa siempre al teclado del sistema, así que un teclado personalizado nunca ve lo que escribes ahí.

En el Mac no hace falta nada de esto. macOS deja que una app de portapapeles siga funcionando desde la barra de menús y guarde cada copia en cuanto la haces, y macOS 26 puede guardar por sí mismo un historial corto en Spotlight. El lado del Mac lo cuenta [cómo ver el historial del portapapeles en el Mac](/es/journal/mac-clipboard-history/).

## Cómo funciona Clippet con estas reglas

[Clippet](/es/apps/clippet/) es nuestra app de portapapeles para iPhone, iPad y Mac, y está hecha en torno a las reglas anteriores:

- En iPhone y iPad guarda tu última copia cada vez que la abres. Pon «Pegar desde otras apps» en Permitir y iOS deja de preguntar.
- El botón **«Pegar última copia»** del widget «Último elemento» y el botón **Guardar** del teclado de Clippet guardan una copia sin abrir la biblioteca, y el menú Compartir envía cualquier cosa a Clippet desde cualquier app.
- En el Mac guarda cada copia en segundo plano, incluso con la ventana cerrada, y la sincronización con iCloud lleva esos elementos a tu iPhone y tu iPad a través de tu propio iCloud.

Conserva textos, enlaces, imágenes, vídeos, PDF, audio, archivos y código, cada uno con su vista previa, y lo que copiaste la semana pasada está a una búsqueda. No puede guardar copias en el iPhone mientras está cerrada, porque ninguna app puede.

Si estás eligiendo entre apps de portapapeles, las comparativas con [Paste](/es/alternatives/paste-app/), [Maccy](/es/alternatives/maccy/), [Pastebot](/es/alternatives/pastebot/) y [Raycast](/es/alternatives/raycast/) dicen en qué casos conviene más cada una. Y antes de dejar que una app guarde todo lo que copias, lee [qué hace un gestor de portapapeles con las contraseñas y los números de tarjeta](/es/journal/clipboard-manager-passwords-privacy/).
