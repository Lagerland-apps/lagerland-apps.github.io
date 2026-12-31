---
lang: es-mx
layout: journal
slug: compress-a-video-for-email
ref: /journal/compress-a-video-for-email/
permalink: /es-mx/journal/compress-a-video-for-email/
translated_from: 2026-12-20
last_updated: 2026-12-24
date: 2026-12-24
title: "Cómo comprimir un video para correo: límites de tamaño y tasa de bits"
seo:
  title: "Comprimir video para correo: límites y tasa de bits"
  description: "Para comprimir un video para correo, apunta a 18 MB en Gmail (acepta 25) y a 15 MB en Outlook o iCloud (aceptan 20). Tabla de tasas de bits por duración."
  keywords:
    - "comprimir video para correo"
    - "comprimir video para enviar por correo"
    - "comprimir un video para mandarlo por correo"
    - "cómo enviar un video pesado por correo"
    - "enviar video pesado por correo"
    - "comprimir video para enviar por gmail"
    - "cómo enviar un video por gmail"
lede: "Todos los proveedores de correo limitan el tamaño de los mensajes, y un video llega muy rápido a ese tope. En un límite de 25 MB no cabe un archivo de 25 MB, porque el adjunto crece al codificarse para el envío. Con una división sabes a qué tasa de bits comprimirlo."
quick_answer: "Para comprimir un video para correo, déjalo en tres cuartas partes del límite: unos 18 MB en Gmail personal (acepta 25 MB), 15 MB en Outlook.com o Mail de iCloud (20 MB) y 7.5 MB en Exchange (10 MB de forma predeterminada). El adjunto viaja en Base64, que agrega cerca de 33%. La tasa de bits total, en kbps, es MB × 8,000 entre los segundos del video; resta 128 del audio y baja la resolución si queda poco. Usa H.264 y, si no alcanza, manda un enlace: Mail Drop admite hasta 5 GB."
excerpt: "Límites de adjuntos en Gmail, Outlook, Exchange, Mail de iCloud y Mail Drop, por qué conviene quedarse en tres cuartas partes y qué tasa de bits cabe en videos de 30 segundos a 5 minutos."
faq:
  - q: "¿Cuál es el tamaño máximo de video que puedo enviar por Gmail?"
    a: "Una cuenta personal de Gmail envía hasta 25 MB de adjuntos en un mensaje, sumados; en cuentas de trabajo o escolares, el administrador de Google Workspace fija los límites. Si te pasas, Gmail quita el adjunto y pone en su lugar un enlace de Google Drive. Como los adjuntos viajan codificados en Base64, apunta a un video de unos 18 MB si tiene que llegar como adjunto."
  - q: "¿Por qué rebota mi video si pesa menos que el límite de adjuntos?"
    a: "Hay tres causas comunes. Los adjuntos se codifican en Base64 antes de viajar y, según la documentación de Exchange de Microsoft, eso agrega cerca de 33% al mensaje, así que un archivo cercano al límite puede superarlo ya codificado. Algunos límites cuentan el mensaje completo: Microsoft dice que los 20 MB de Outlook incluyen el correo. Y el servidor de quien recibe tiene su propio límite, que puede ser menor que el tuyo, como los 10 MB predeterminados de Exchange."
  - q: "¿Cómo calculo la tasa de bits para un tamaño de archivo?"
    a: "Multiplica el tamaño objetivo en megabytes por 8,000 para obtener kilobits, divide entre la duración en segundos para tener la tasa total en kbps y resta la tasa del audio. Lo que queda es la tasa del video. Con un objetivo de 18 MB y un clip de 90 segundos: 18 × 8,000 = 144,000 kilobits, entre 90 son 1,600 kbps y, al restar 128 kbps de audio, quedan unos 1,470 kbps para la imagen."
  - q: "¿Uso H.264 o HEVC en un video que voy a mandar por correo?"
    a: "H.264 en MP4, a menos que sepas que la otra persona usa un dispositivo reciente de Apple. Apple dice que HEVC comprime mejor que H.264, así que un archivo HEVC se ve mejor con el mismo tamaño. Pero no sabes en qué se va a abrir el adjunto, y H.264 se reproduce en casi cualquier dispositivo. Si quien lo recibe usa un iPhone, iPad o Mac actual, HEVC da más calidad con el mismo tamaño."
  - q: "¿Qué hago si el video es demasiado largo para comprimirlo lo suficiente?"
    a: "Manda un enlace. Mail Drop, en la app Mail de Apple y en Mail de iCloud, envía archivos de hasta 5 GB como un enlace de descarga que vence a los 30 días, y Mail te lo ofrece cuando el mensaje supera el límite de tu proveedor. Gmail cambia automáticamente un adjunto demasiado grande por un enlace de Google Drive. En 15 MB, a un clip de cinco minutos le quedan unos 270 kbps para la imagen, cerca de la cuarta parte de lo que YouTube sugiere para 360p."
  - q: "¿MediaKit puede comprimir un video a un tamaño específico?"
    a: "Sí. Al comprimir un video puedes fijar un tamaño objetivo en KB, MB o GB. MediaKit, nuestra app, divide ese objetivo entre la duración del clip, resta la tasa de bits de audio que elegiste, reserva 3%, codifica, mide el archivo y, si no quedó como debía, vuelve a codificar con una tasa corregida. Si aun así no logra bajar del objetivo, se detiene con un error en lugar de entregarte un archivo demasiado grande. Todo ocurre en tu iPhone, iPad o Mac, y Comprimir video es una de las cinco herramientas que siguen gratis para siempre después de los primeros 3 días."
mentioned_apps:
  - mediakit
read_time: "7 min de lectura"
---

Para mandar un video por correo, comprímelo a unos 18 MB si usas Gmail o a unos 15 MB si usas Outlook.com o Mail de iCloud. Eso se logra en tres pasos: elige un tamaño por debajo del límite de tu proveedor, calcula la tasa de bits que cabe y vuelve a codificar el video con esa tasa. A los 8 Mbps que YouTube recomienda para subir en 1080p, un minuto de video pesa 60 MB, más del doble de lo que Gmail adjunta. Puedes hacerlo con nuestra app, [MediaKit](/es-mx/apps/mediakit/), en iPhone, iPad o Mac, sin subir el clip a ningún servidor.

## ¿De qué tamaño puede ser un video por correo?

| Servicio | Límite | Qué cuenta | Si te pasas |
|---|---|---|---|
| Gmail, cuenta personal | 25 MB | Todos los adjuntos del mensaje, sumados | Gmail cambia el adjunto por un enlace de Google Drive |
| App de Outlook, cuentas de internet como Outlook.com | 20 MB | Los adjuntos más el correo | Microsoft sugiere comprimir o compartir un enlace de la nube |
| Exchange, cuentas de trabajo | 10 MB de forma predeterminada | El mensaje completo; el administrador puede cambiarlo | Lo mismo que en Outlook |
| Mail de iCloud | 20 MB | Mensajes enviados y recibidos | Hasta 5 GB con Mail Drop activado |
| Mail Drop (app Mail de Apple, Mail de iCloud) | 5 GB | El mensaje con sus adjuntos; cada enlace vence a los 30 días | Mail Drop no puede enviarlo |

Los límites vienen de las páginas de ayuda de cada proveedor, consultadas el 23 de diciembre de 2026: [Ayuda de Gmail](https://support.google.com/mail/answer/6584?hl=es-419), [soporte de Microsoft](https://support.microsoft.com/es-mx/office/8c698842-b462-4a4c-8d53-5c5dd04f77ef) y las páginas de Apple sobre [límites de Mail de iCloud](https://support.apple.com/es-mx/102198) y [Mail Drop](https://support.apple.com/es-mx/108329). En las cuentas de trabajo y escolares, el administrador puede fijar límites más bajos, y el servidor que recibe aplica el suyo. La [documentación de Exchange](https://learn.microsoft.com/es-mx/exchange/mail-flow/message-size-limits) dice que el mensaje debe respetar los límites de quien envía y de quien recibe, así que cuenta el más bajo de todo el camino.

## ¿Por qué no cabe un archivo de 25 MB en un límite de 25 MB?

El correo es un formato de texto. Antes de viajar como adjunto, el video se codifica en Base64: cada tres bytes del archivo se vuelven cuatro caracteres de texto, en líneas de máximo 76 caracteres ([RFC 2045, sección 6.8](https://www.rfc-editor.org/rfc/rfc2045#section-6.8){: hreflang="en"} (en inglés)). El mensaje que cruza la red pesa cerca de un tercio más que el archivo en tu disco.

Unos servicios miden el límite antes de codificar y otros después, y las páginas de ayuda para usuarios casi nunca lo aclaran. La documentación de Exchange sí: Base64 agrega alrededor de 33%, así que un límite de 64 MB por mensaje permite en la práctica unos 48 MB. La página de Outlook precisa que los 20 MB incluyen el correo además del adjunto.

Por eso conviene apuntar a tres cuartas partes del límite:

| Límite anunciado | Apunta a un archivo de unos |
|---|---|
| 25 MB (Gmail) | 18 MB |
| 20 MB (Outlook, Mail de iCloud) | 15 MB |
| 10 MB (predeterminado de Exchange) | 7.5 MB |

Si te quedas corto, pierdes un poco de calidad. Si te pasas, el correo rebota o llega un enlace donde querías un adjunto.

## ¿Cómo se calcula la tasa de bits que cabe?

El tamaño del archivo es la tasa de bits multiplicada por la duración. Haz la cuenta al revés:

1. **Pasa el objetivo a kilobits.** Megabytes × 8,000, contando un megabyte como 1,000,000 de bytes.
2. **Divide entre la duración del clip en segundos.** El resultado es la tasa total en kbps.
3. **Resta el audio.** 128 kbps es común para estéreo y 64 kbps bastan para voz.
4. **El resto es la tasa del video.** Deja un pequeño porcentaje de margen para el contenedor.

Un clip de 90 segundos para Gmail: 18 MB × 8,000 = 144,000 kilobits. Entre 90 segundos son 1,600 kbps. Al quitar 128 kbps de audio, quedan unos 1,470 kbps para la imagen.

La misma cuenta para duraciones comunes, después de restar 128 kbps de audio:

| Duración | Archivo de 7.5 MB | Archivo de 15 MB | Archivo de 18 MB |
|---|---|---|---|
| 30 segundos | 1,870 kbps | 3,870 kbps | 4,670 kbps |
| 1 minuto | 870 kbps | 1,870 kbps | 2,270 kbps |
| 2 minutos | 370 kbps | 870 kbps | 1,070 kbps |
| 5 minutos | 70 kbps | 270 kbps | 350 kbps |

Las cifras están redondeadas hacia abajo.

## ¿Qué resolución y qué códec conviene?

Que una tasa de bits alcance o no depende de la resolución. Como referencia, los [ajustes de subida que recomienda YouTube](https://support.google.com/youtube/answer/1722171?hl=es-419) con velocidad de fotogramas estándar piden 8 Mbps en 1080p, 5 Mbps en 720p, 2.5 Mbps en 480p y 1 Mbps en 360p. Son cifras altas, porque YouTube vuelve a codificar todo lo que recibe, pero muestran cuánto baja la tasa necesaria al reducir la resolución: 1080p tiene 2.25 veces los píxeles de 720p.

Como regla aproximada, si la tasa que te queda para el video está muy por debajo de la mitad de la cifra de YouTube para su resolución, baja un nivel. Así, a un clip de un minuto en 18 MB (2,270 kbps) le va mejor 720p que 1080p, y en 7.5 MB (870 kbps) le toca 480p o menos. Otros tres ajustes cambian el resultado:

- **Tasa de bits del audio.** Si en el video solo habla una persona, usa 64 kbps en vez de 128 kbps y la diferencia se va a la imagen. En un clip de cinco minutos en 15 MB, eso da casi una cuarta parte más de tasa de video.
- **Fotogramas por segundo.** Un clip a 60 fps reparte sus bits en el doble de cuadros que uno a 30. Las cifras de YouTube para 48 a 60 fps son alrededor de 50% más altas que las de 24 a 30.
- **Códec.** Apple dice que [HEVC comprime mejor que H.264](https://support.apple.com/es-mx/116944), y los dispositivos recientes de Apple lo reproducen. Pero no sabes en qué se va a abrir el adjunto, y H.264 en MP4 se reproduce en casi cualquier parte. La misma página señala que, al compartir con un dispositivo que no admite HEVC, es posible que el video se envíe automáticamente en H.264. Para un archivo que ya comprimiste, es más sencillo elegir H.264 desde el principio.

## ¿Cómo enviar un video pesado por correo con un enlace?

En la fila de cinco minutos de la tabla, comprimir ya no sirve: 270 kbps son cerca de la cuarta parte de lo que YouTube sugiere para 360p. Cuando la tasa baja tanto, a quien lo recibe le conviene más un enlace que un adjunto.

- **Mail Drop**, en la app Mail de Apple y en Mail de iCloud, envía archivos de hasta 5 GB como un enlace de descarga que vence a los 30 días. Mail lo ofrece cuando el mensaje es más grande de lo que permite tu proveedor.
- **Gmail** cambia automáticamente un adjunto de más de 25 MB por un enlace de Google Drive.
- **Outlook** sugiere comprimir el archivo o compartirlo desde un servicio en la nube.

Con un enlace, la otra persona recibe el original con toda su calidad, y una copia queda en un servidor mientras el enlace exista.

## ¿Cómo comprimir un video para correo con MediaKit?

[MediaKit](/es-mx/apps/mediakit/) es nuestra app y hace toda la cuenta en tu iPhone, iPad o Mac, sin subir el clip. Comprimir video es una de las cinco herramientas que siguen gratis para siempre después de los primeros 3 días, un archivo a la vez.

1. **Agrega el video.** En la Mac, arrástralo a la ventana. En iPhone o iPad, agrégalo desde Fotos o Archivos, o mándalo desde el menú de compartir de otra app.
2. **Elige Comprimir** y, en lugar de un preajuste de calidad, usa un tamaño objetivo.
3. **Escribe el tamaño** de la tabla de tres cuartas partes, por ejemplo 18, con la unidad en MB. MediaKit cuenta un megabyte como 1,000,000 de bytes.
4. **Revisa las opciones avanzadas.** Limita la resolución según la tabla de tasas, deja el códec en H.264 para correo y baja el audio a 64 kbps si el clip es casi todo hablado.
5. **Presiona Ejecutar** y revisa el tamaño del resultado antes de adjuntarlo.

Con un tamaño objetivo, MediaKit hace los cuatro pasos de la cuenta: divide el objetivo entre la duración, resta la tasa de audio que elegiste, reserva 3%, codifica, mide el archivo y, si no quedó como debía, codifica otra vez con la tasa corregida. Nunca te entrega un archivo por encima del objetivo: si no lo logra, se detiene con un error. Un original en 4K o 1440p empieza limitado a 1080p; para un objetivo pequeño, baja más la resolución. MediaKit no admite videos WebM.

Si lo vas a mandar por chat, mira cómo [comprimir un video para WhatsApp](/es-mx/journal/comprimir-video-para-whatsapp/); si el problema es el formato, cómo [convertir MOV a MP4](/es-mx/journal/convertir-mov-a-mp4/). Si ya usas HandBrake, la [comparativa con HandBrake](/es-mx/alternatives/handbrake/) explica en qué se diferencian las dos apps. Para iPhone está la [comparativa con Compress Videos & Resize Video](/es-mx/alternatives/compress-videos-resize-video/).
