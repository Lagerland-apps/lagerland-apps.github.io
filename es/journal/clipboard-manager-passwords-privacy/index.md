---
lang: es
layout: journal
slug: clipboard-manager-passwords-privacy
ref: /journal/clipboard-manager-passwords-privacy/
permalink: /es/journal/clipboard-manager-passwords-privacy/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "¿Es seguro un gestor de portapapeles? Contraseñas, números de tarjeta y lo que guarda su historial"
seo:
  title: "¿Es seguro un gestor de portapapeles? Contraseñas y tarjetas"
  description: "Un gestor de portapapeles guarda lo que copias, contraseñas incluidas si no las omite. Cómo funciona esa omisión, dónde falla y seis cosas que comprobar."
  keywords:
    - "gestor de portapapeles"
    - "historial del portapapeles"
    - "borrar portapapeles iphone"
    - "borrar historial portapapeles"
    - "copiar contraseña"
    - "portapapeles universal para que sirve"
lede: "El único trabajo de un gestor de portapapeles es guardar lo que copias, y parte de lo que copias es una contraseña o un número de tarjeta. Que sea seguro depende de lo que la app omite, de dónde guarda el resto y de quién puede abrirla. Este artículo explica cómo marcan sus copias los gestores de contraseñas, dónde se queda corta esa marca y seis cosas que comprobar antes de dejar que una app lo guarde todo."
quick_answer: "La seguridad de un gestor de portapapeles depende de lo que omite, de dónde guarda tus copias y de quién puede abrirlo. En el Mac, los gestores de contraseñas marcan las contraseñas que copian con una etiqueta compartida, documentada en nspasteboard.org como org.nspasteboard.ConcealedType, y un gestor de portapapeles bien hecho omite cualquier copia que la lleve. La marca solo funciona cuando alguien la pone: el personal de 1Password ha confirmado en su foro que las contraseñas copiadas desde su extensión del navegador no la llevan, así que un gestor de portapapeles puede guardarlas. Antes de fiarte de uno, comprueba seis cosas: que omita las copias marcadas, dónde guarda y sincroniza tus elementos, si la sección «Privacidad de la app» del App Store dice que recopila datos, si puedes bloquearlo, si puedes hacer que los elementos sensibles se borren solos y si sus copias de seguridad incluyen elementos sensibles. Después, copia las contraseñas desde la app del gestor de contraseñas y no desde una extensión del navegador, o deja que el autorrelleno las escriba para que nunca pasen por el portapapeles."
excerpt: "Cómo marcan los gestores de contraseñas sus copias como confidenciales, por qué una contraseña copiada desde una extensión del navegador puede acabar en tu historial del portapapeles, qué hace el Portapapeles Universal con una copia y seis comprobaciones antes de confiar contraseñas y números de tarjeta a un gestor de portapapeles."
faq:
  - q: "¿Son seguros los gestores de portapapeles?"
    a: "Pueden serlo. Un gestor de portapapeles guarda todo lo que copias, así que comprueba qué omite (las copias que los gestores de contraseñas marcan como confidenciales), dónde guarda y sincroniza tus elementos, si recopila datos, si puedes bloquearlo y si los elementos sensibles pueden borrarse solos. Una app que guarda los elementos en tus dispositivos y en tu propio iCloud, no tiene cuenta ni analíticas y omite las copias marcadas mantiene el riesgo cerca del que ya tiene el propio portapapeles."
  - q: "¿Guardan contraseñas los gestores de portapapeles?"
    a: "Solo si la copia no está marcada. Los gestores de contraseñas marcan las contraseñas que copian con una etiqueta documentada en nspasteboard.org (org.nspasteboard.ConcealedType), y los gestores de portapapeles bien hechos omiten esas copias. Una contraseña copiada sin la marca, como la de una extensión del navegador que no puede ponerla, puede guardarse como cualquier otro texto."
  - q: "¿Guarda contraseñas el historial del portapapeles de Spotlight en el Mac?"
    a: "La guía de Apple no dice qué copias deja fuera Spotlight. Avisa de que en el portapapeles puede aparecer información sensible y te deja borrar el historial desde Spotlight. En macOS 27, Ajustes del Sistema también te deja borrarlo y elegir conservarlo 30 minutos, 8 horas o 7 días."
  - q: "¿Es seguro copiar un número de tarjeta en el iPhone?"
    a: "La copia se queda en el portapapeles hasta que copias otra cosa, y el Portapapeles Universal puede pegarla durante poco tiempo en tus dispositivos Apple cercanos. Cualquier app a la que dejes leer el portapapeles puede leerla. Si un gestor de portapapeles la guarda, se queda ahí hasta que la borres, así que usa uno que reconozca los números de tarjeta y te proponga borrarlos, o borra tú el elemento después de pegarlo."
  - q: "¿Pueden otras apps ver mi portapapeles en el iPhone?"
    a: "No sin que lo sepas. Desde iOS 14 el sistema muestra un aviso cuando una app lee algo que copió otra app sin que tú lo pidas, y desde iOS 16 te pide permiso antes, salvo que en Ajustes hayas puesto en Permitir la opción «Pegar desde otras apps» de esa app."
  - q: "¿Debo usar un gestor de portapapeles si ya uso un gestor de contraseñas?"
    a: "Sí, si el gestor de portapapeles omite las copias que tu gestor de contraseñas marca como confidenciales. Copia las contraseñas desde la app o el menú del propio gestor de contraseñas y no desde una extensión del navegador, o deja que el autorrelleno las escriba para que nunca lleguen al portapapeles. Guarda las contraseñas en el gestor de contraseñas: un gestor de portapapeles no está hecho para custodiarlas."
mentioned_apps:
  - clippet
read_time: "5 min de lectura"
---

La seguridad de un gestor de portapapeles depende de lo que omite, de dónde guarda el resto y de quién puede abrirlo. La marca que los gestores de contraseñas ponen en sus copias hace casi todo el trabajo, pero solo sirve cuando está.

## Seis cosas que comprobar antes de fiarte de un gestor de portapapeles

| Comprobación | Por qué importa | Cómo es una buena respuesta |
|---|---|---|
| ¿Omite las copias marcadas? | Los gestores de contraseñas marcan las contraseñas que copian | Omite, antes de leerlas, las copias marcadas como confidenciales, transitorias o generadas automáticamente |
| ¿Dónde guarda y sincroniza los elementos? | Tu historial es un registro de todo lo que has copiado | En tus dispositivos, y sincronizado solo con tu propio iCloud, nunca con el servidor del desarrollador |
| ¿Qué dice su sección «Privacidad de la app»? | Las analíticas y las cuentas envían datos a otra parte | «No se recopilan datos» en el App Store, y ninguna cuenta que crear |
| ¿Se puede bloquear? | Cualquiera con tu móvil desbloqueado puede recorrer tu historial | Un bloqueo con Face ID, Touch ID o tu código |
| ¿Pueden borrarse solos los elementos sensibles? | Un número de tarjeta no debería pasar meses en tu historial | Un temporizador por elemento, o la propuesta de borrar el elemento cuando contiene un número de tarjeta |
| ¿Qué va en sus copias de seguridad? | Un archivo de copia de seguridad se puede copiar a cualquier parte | Los elementos sensibles se quedan fuera, o la copia va cifrada |

## Cómo marcan los gestores de contraseñas una copia como privada

En el Mac, las apps se han puesto de acuerdo en unas cuantas etiquetas extra que pueden añadir a lo que ponen en el portapapeles. Están documentadas en [nspasteboard.org](http://nspasteboard.org/){: hreflang="en"} (en inglés):

| Marca | Qué significa, según el sitio |
|---|---|
| `org.nspasteboard.ConcealedType` | Contenido que debe tratarse como confidencial |
| `org.nspasteboard.TransientType` | Contenido que solo estará un momento en el portapapeles |
| `org.nspasteboard.AutoGeneratedType` | Contenido generado por una app, que el usuario no tenía intención de copiar |

Un gestor de contraseñas añade la primera marca cuando copias una contraseña. Un gestor de portapapeles que respeta el acuerdo ve la marca y deja esa copia fuera de tu historial. El sitio dirige su petición justo a estas apps: los programas que muestran un historial de lo que ha pasado por el portapapeles.

En iPhone y iPad, las apps también pueden poner una caducidad a lo que copian y evitar que la copia llegue a tus otros dispositivos. La [documentación de UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} de Apple (en inglés) describe las dos opciones.

## Dónde se queda corta la marca

La marca es una cortesía, y solo funciona cuando la pone la app que copia. El personal de 1Password confirmó en [su foro](https://www.1password.community/1password-at-home-31/passwords-copied-to-the-clipboard-from-the-browser-extensions-are-not-marked-as-concealed-19551){: hreflang="en"} (en inglés) que las contraseñas copiadas desde su extensión del navegador no se marcan como ocultas, porque los navegadores dan a las extensiones pocos controles sobre el portapapeles, y en mayo de 2025 no tenían ninguna solución que anunciar. Su consejo era copiar desde Quick Access o desde la app completa.

Un gestor de portapapeles no puede distinguir una contraseña sin marcar de cualquier otro texto, así que la guarda. Dos costumbres cierran el hueco:

- Deja que el autorrelleno o el gestor de contraseñas rellenen el campo, para que la contraseña nunca llegue al portapapeles.
- Cuando no tengas más remedio que copiar, copia desde la app del propio gestor de contraseñas.

## Adónde va una copia por su cuenta

Tu portapapeles no está solo en el dispositivo donde copiaste. La [documentación de UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} de Apple (en inglés) explica que, con la sesión de iCloud iniciada, el portapapeles pasa su contenido automáticamente a los dispositivos cercanos que usan la misma cuenta de iCloud. Es el [Portapapeles Universal](https://support.apple.com/es-es/guide/iphone/iph220ea8dca/ios): necesita wifi, Bluetooth y Handoff, funciona a menos de 10 m y mantiene la copia disponible durante poco tiempo.

En el iPhone, una app que lee la copia de otra app sin que hagas nada provoca un aviso (iOS 14) o te pide permiso (iOS 16). [¿Tiene el iPhone historial del portapapeles?](/es/journal/iphone-clipboard-history/) explica esas reglas y el ajuste «Pegar desde otras apps».

En el Mac, Spotlight guarda un historial del portapapeles desde macOS 26. La [guía de Apple](https://support.apple.com/es-es/guide/mac-help/mchl40d5b86b/mac) avisa de que «en el portapapeles puede aparecer información sensible», y en macOS 27 los [ajustes de Spotlight](https://support.apple.com/es-es/guide/mac-help/mchl54d95e8a/mac) te dejan conservarlo 30 minutos, 8 horas o 7 días, o borrarlo. [Cómo ver el historial del portapapeles en el Mac](/es/journal/mac-clipboard-history/) lo explica con detalle.

## Los números de tarjeta son la otra mitad del riesgo

Los gestores de contraseñas marcan las contraseñas. Nada marca un número de tarjeta que copias de la app del banco, de un correo o de una nota, así que un gestor de portapapeles lo guarda como cualquier otro texto. Uno cuidadoso puede reconocer el patrón de un número de tarjeta y proponerte borrar el elemento al cabo de poco tiempo. Si no lo hace, bórralo tú cuando lo hayas pegado.

## Qué hace Clippet

[Clippet](/es/apps/clippet/), nuestra app de portapapeles para iPhone, iPad y Mac, se hizo con estas comprobaciones en mente:

- **Copias marcadas:** las copias que los gestores de contraseñas marcan como privadas se omiten antes de leer nada.
- **Números de tarjeta:** cuando copias un número de tarjeta de pago, Clippet lo señala y te propone borrar ese elemento a los 30 minutos, o en otro momento que elijas. Cualquier elemento puede programarse para borrarse a los 15 minutos, a la hora, al día o en una fecha.
- **Almacenamiento:** los elementos se quedan en tus dispositivos y solo se sincronizan con tu propio iCloud privado, que Lagerland Apps no puede leer. La sincronización con iCloud se puede desactivar.
- **Datos:** su sección del App Store dice «No se recopilan datos», y no tiene cuenta, anuncios, analíticas ni código de terceros.
- **Bloqueo:** el bloqueo de la app la pone detrás de Face ID, Touch ID, Optic ID o tu código, y con el bloqueo activado los widgets no muestran ningún elemento.
- **Copias de seguridad:** los archivos de copia de seguridad no van cifrados, así que los elementos que contienen un número de tarjeta se dejan fuera.
- **Enlaces:** al guardar un enlace, Clippet pide a esa web su título y su imagen; desactiva «Obtener vistas previas de enlaces» y no la contacta nunca.

Clippet no es un gestor de contraseñas ni una caja fuerte cifrada, y no cifra tus elementos por su cuenta. Una copia que el gestor de contraseñas no marca se guarda como cualquier otra, así que guarda las contraseñas donde corresponde y cópialas desde la app del gestor de contraseñas.

Para comparar su privacidad con la de otras apps de portapapeles, consulta las comparativas con [Paste](/es/alternatives/paste-app/), [Maccy](/es/alternatives/maccy/), [Pastebot](/es/alternatives/pastebot/) y [Raycast](/es/alternatives/raycast/).
