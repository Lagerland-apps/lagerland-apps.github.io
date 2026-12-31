---
lang: es-mx
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /es-mx/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-24
date: 2026-12-24
title: "¿Dónde está el portapapeles en iPhone y por qué no tiene historial?"
seo:
  title: "Dónde está el portapapeles en iPhone y cómo verlo"
  description: "El portapapeles en iPhone no tiene pantalla propia: guarda solo tu última copia y la ves al pegar. Por qué no hay historial y qué sí funciona."
  keywords:
    - dónde está el portapapeles en iphone
    - cómo ver el portapapeles en iphone
    - cómo ver lo que copié en iphone
    - permitir pegar iphone
    - quitar el aviso de permitir pegar
    - pegar desde otras apps
lede: "Copias un teléfono, luego una dirección, y el teléfono desaparece. El iPhone no trae historial del portapapeles, y dos reglas que Apple puso a propósito impiden que una app lo guarde en segundo plano. Aun así, hay un ajuste que quita el aviso “Permitir pegar” y cuatro formas de conservar lo que copias."
quick_answer: "El portapapeles en iPhone no está en ningún menú ni app. Para ver lo que contiene, mantén presionado un campo de texto y toca Pegar. Guarda una sola copia, la siguiente la reemplaza y ni iOS 26 ni iOS 27 tienen una lista de las anteriores. Para tener historial necesitas una app de portapapeles, que en iPhone guarda la copia cuando la abres o le mandas algo."
excerpt: "Dónde está el portapapeles en iPhone, las dos reglas de Apple que impiden guardar copias en segundo plano, el ajuste “Pegar desde otras apps” y cuatro formas de tener historial."
faq:
  - q: "¿El iPhone tiene historial del portapapeles?"
    a: "No. El portapapeles del iPhone guarda solo la última copia, y cada copia nueva reemplaza a la anterior. Ni iOS 26 ni iOS 27 traen una lista de las anteriores. Para tener historial necesitas una app de portapapeles, y en iPhone esa app guarda una copia cuando la abres o cuando le mandas algo, porque iOS no deja que las apps lean el portapapeles en segundo plano."
  - q: "¿Cómo veo lo que copié antes en mi iPhone?"
    a: "Solo está tu copia más reciente: toca un campo de texto y elige Pegar para verla. Lo que copiaste antes ya se reemplazó, a menos que una app de portapapeles lo haya guardado en su momento. Si instalas una, conserva cada copia que guarda: ábrela después de copiar algo que vayas a necesitar, o configúrala para que guarde sin preguntar."
  - q: "¿Por qué mi iPhone me pide “Permitir pegar”?"
    a: "Desde iOS 16, el sistema pide tu aprobación cuando una app lee algo que copiaste en otra, salvo que tú hayas iniciado el pegado, por ejemplo al tocar Pegar o un botón de pegar del sistema. Apple lo agregó para que las apps no lean tu portapapeles sin que lo sepas. Desde iOS 14, el sistema ya mostraba un aviso cuando eso pasaba."
  - q: "¿Cómo quito el aviso “Permitir pegar” en una app?"
    a: "Abre Configuración, busca la app y en “Pegar desde otras apps” elige Permitir. Las opciones son Preguntar, Denegar y Permitir. Permitir deja que esa app lea lo que copiaste en otras sin preguntar cada vez, y Denegar lo bloquea. Elige Permitir solo en una app a la que le confíes lo que copias."
  - q: "¿Una app de portapapeles puede guardar mis copias en segundo plano en iPhone?"
    a: "No. Cuando sales de una app, iOS la pasa a segundo plano y luego la suspende, así que no está funcionando cuando copias en otra, y leer la copia de otra app sin que tú lo pidas genera un aviso o una solicitud de permiso. En iPhone, una app de portapapeles guarda cuando la abres o cuando le entregas la copia desde el menú de compartir, un widget o su teclado. En la Mac, este tipo de apps puede guardar todas las copias en segundo plano."
  - q: "¿Cómo paso el portapapeles de mi iPhone a mi Mac?"
    a: "Con el portapapeles universal de Apple: copias en el iPhone y pegas en una Mac o un iPad que esté a menos de 10 metros, con la misma cuenta de Apple y con Wi-Fi, Bluetooth y Handoff activados. Lleva una sola copia, disponible por un periodo corto. Para consultar un historial más tarde en otro dispositivo, usa una app de portapapeles que sincronice, como Clippet con tu propio iCloud."
mentioned_apps:
  - clippet
read_time: "6 min de lectura"
---

El portapapeles en iPhone no aparece en ningún menú ni app. Para ver lo que tiene dentro, mantén presionado un campo de texto (una nota nueva sirve) y toca Pegar. Guarda una sola copia, la siguiente la reemplaza y no hay historial, porque así se diseñó iOS. Además, dos reglas del sistema impiden que una app lo haga por ti en segundo plano.

## ¿Qué puede y qué no puede hacer el portapapeles del iPhone?

| Pregunta | Respuesta en iOS 26 y 27 | Fuente |
|---|---|---|
| ¿Cuántas copias guarda? | Una. La nueva reemplaza a la anterior | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (en inglés) |
| ¿Hay una lista de las copias anteriores? | No | |
| ¿Puedo pegar en mi Mac lo que copié en el iPhone? | Sí, con el portapapeles universal, a menos de 10 metros y por un periodo corto | [Apple](https://support.apple.com/es-mx/guide/iphone/iph220ea8dca/ios) |
| ¿Puede una app leer lo que copié en otra? | Solo con un aviso (desde iOS 14) o tu aprobación (desde iOS 16), salvo que tú inicies el pegado | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (en inglés), [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (en inglés) |
| ¿Puede una app guardar copias mientras está cerrada? | No | [Ciclo de vida de una app](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (en inglés) |
| ¿La Mac tiene historial del portapapeles? | Sí, en Spotlight desde macOS 26; macOS 27 puede conservarlo hasta 7 días | [Apple](https://support.apple.com/es-mx/guide/mac-help/mchl40d5b86b/mac), [configuración de Spotlight](https://support.apple.com/es-mx/guide/mac-help/mchl54d95e8a/mac) |

## ¿Por qué una app no guarda lo que copias cuando está cerrada?

Cuando cambias de app, iOS pasa la anterior a segundo plano y poco después la suspende. La [documentación de Apple sobre el ciclo de vida](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (en inglés) dice que una app en segundo plano debe trabajar lo menos posible, de preferencia nada. Suspendida, no ejecuta nada, así que no se entera de que copiaste algo en Safari o en Mail.

iOS solo permite seguir trabajando en segundo plano para [fines específicos](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (en inglés), como reproducir audio o seguir tu ubicación durante la navegación. Vigilar el portapapeles no está entre ellos. Por eso, en iPhone ninguna app de portapapeles ve tus copias mientras está cerrada, sin importar cómo esté hecha.

## ¿Por qué aparece “Permitir pegar”?

En el portapapeles suele haber cosas privadas: una contraseña, una dirección, un mensaje que ibas a mandar. Apple restringió el acceso en dos pasos:

- **iOS 14** muestra un aviso cuando una app lee algo que otra copió, a menos que tú hayas pedido pegar. La [página de UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (en inglés) explica que el sistema reconoce tu intención por acciones como tocar un control del propio sistema o presionar Comando + V.
- **iOS 16** fue más lejos: si la app pega por su cuenta, una alerta te pide aprobación antes de darle acceso. La [página de UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (en inglés) la describe y presenta el botón de pegar del sistema, que permite pegar sin esa pregunta.

En esa alerta aparece el botón “Permitir pegar”. Te protege y es también la razón por la que una app de portapapeles en iPhone no puede guardar copias en silencio sin tu permiso.

## ¿Cómo quito el aviso “Permitir pegar”?

Cada app que lee el portapapeles tiene su propio ajuste: abre Configuración, busca la app y entra a **“Pegar desde otras apps”**. Hay tres opciones:

| Opción | Qué pasa |
|---|---|
| Preguntar | iOS pregunta cada vez que la app quiere leer algo copiado en otra |
| Denegar | La app no puede leer las copias de otras apps |
| Permitir | La app las lee sin preguntar |

En una app de portapapeles en la que confías, con Permitir el guardado parece automático: la abres y tu copia más reciente ya está ahí. Dale ese permiso solo a una app a la que le confiarías todo lo que copias.

## ¿Cómo tener historial del portapapeles en iPhone?

Hay cuatro formas, y todas funcionan porque tú abres la app o le entregas la copia.

1. **Abre la app después de copiar.** Al pasar al frente, guarda lo que haya en el portapapeles. Con “Pegar desde otras apps” en Permitir, no tienes que hacer nada más.
2. **Usa el menú de compartir.** Comparte un enlace, una foto o un archivo desde cualquier app y elige la app de portapapeles; guarda el elemento sin que lo copies antes.
3. **Toca un botón de widget.** Un widget en la pantalla de inicio puede abrir la app el tiempo justo para guardar la copia más reciente.
4. **Usa un teclado de portapapeles.** Un teclado de terceros puede mostrar tus elementos guardados y escribirlos en cualquier app. La mayoría te pide activar **“Permitir acceso completo”**, que deja que el teclado y su app compartan datos. La [guía de Apple sobre el acceso completo de los teclados](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (en inglés) detalla qué más permite. En los campos de contraseña, iOS [cambia al teclado del sistema](https://developer.apple.com/library/archive/documentation/General/Conceptual/ExtensibilityPG/CustomKeyboard.html){: hreflang="en"} (en inglés), así que el otro teclado no ve lo que escribes ahí.

En la Mac no hace falta nada de esto. macOS deja que una app de portapapeles siga activa en la barra de menús y guarde cada copia al momento. Además, desde macOS 26, Spotlight puede conservar un historial corto. Los pasos están en [cómo ver el historial del portapapeles en la Mac](/es-mx/journal/mac-clipboard-history/). Para llevar una copia de un dispositivo a otro, revisa [cómo copiar en iPhone y pegar en Mac](/es-mx/journal/copiar-en-iphone-y-pegar-en-mac/).

## ¿Cómo funciona Clippet dentro de estas reglas?

[Clippet](/es-mx/apps/clippet/) es nuestra app de portapapeles para iPhone, iPad y Mac, y funciona dentro de esas dos reglas:

- En iPhone y iPad guarda tu copia más reciente cada vez que la abres. Configura “Pegar desde otras apps” como Permitir y iOS deja de preguntar.
- El botón “Pegar última copia” del widget Último elemento y el botón Guardar del teclado Clippet guardan una copia sin abrir la biblioteca, y el menú de compartir manda lo que sea a Clippet desde cualquier app.
- En la Mac guarda cada copia en segundo plano, incluso con la ventana cerrada, y la sincronización lleva esos elementos a tu iPhone y tu iPad a través de tu propio iCloud.

Guarda texto, enlaces, imágenes, videos, PDF, audio, archivos y código, cada uno con vista previa, y con una búsqueda encuentras lo que copiaste la semana pasada. En iPhone no puede guardar copias mientras está cerrada, porque ninguna app puede.

Si estás comparando apps, las páginas sobre [Paste](/es-mx/alternatives/paste-app/), [Maccy](/es-mx/alternatives/maccy/), [Pastebot](/es-mx/alternatives/pastebot/) y [Raycast](/es-mx/alternatives/raycast/) dicen en qué casos conviene cada una. Antes de dejar que una app guarde todo lo que copias, lee [qué hace un administrador de portapapeles con contraseñas y números de tarjeta](/journal/clipboard-manager-passwords-privacy/){: hreflang="en"} (en inglés).

## Fuentes

Consultadas el 23 de diciembre de 2026.

- Apple: [Copiar y pegar contenido entre el iPhone y otros dispositivos](https://support.apple.com/es-mx/guide/iphone/iph220ea8dca/ios)
- Apple: [Buscar en el historial del portapapeles con Spotlight en la Mac](https://support.apple.com/es-mx/guide/mac-help/mchl40d5b86b/mac) y [Configuración de Spotlight en la Mac](https://support.apple.com/es-mx/guide/mac-help/mchl54d95e8a/mac)
- Apple Developer: [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (en inglés) y [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (en inglés)
- Apple Developer: [Managing your app’s life cycle](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (en inglés) y [Configuring background execution modes](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (en inglés)
- Apple Developer: [Configuring open access for a custom keyboard](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (en inglés) y [Custom Keyboard](https://developer.apple.com/library/archive/documentation/General/Conceptual/ExtensibilityPG/CustomKeyboard.html){: hreflang="en"} (en inglés)
