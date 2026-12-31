---
lang: es-mx
layout: journal
slug: convertir-mkv-a-mp4
permalink: /es-mx/journal/convertir-mkv-a-mp4/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "Cómo convertir MKV a MP4 sin perder calidad"
seo:
  title: "Convertir MKV a MP4 sin perder calidad: cómo hacerlo"
  description: "Convertir MKV a MP4 sin perder calidad se puede si copias las pistas en vez de recodificarlas. Pasos con FFmpeg y VLC, gratis y sin subir el archivo."
  keywords:
    - convertir mkv a mp4
    - convertir mkv a mp4 sin perder calidad
    - convertir mkv a mp4 con vlc
    - convertir mkv a mp4 gratis
    - convertir mkv a mp4 archivos grandes
    - mkv a mp4
lede: "Un MKV y un MP4 pueden guardar exactamente el mismo video. Si solo cambias el contenedor, la imagen y el sonido quedan intactos. Si recodificas, casi siempre se pierde algo."
quick_answer: "Para convertir MKV a MP4 sin perder calidad, cambia solo el contenedor (remux): el video y el audio se copian tal cual, sin recodificarlos. En FFmpeg se hace con la opción -c copy, y en VLC, con un perfil MP4 que conserve las pistas originales. Funciona si MP4 admite los códecs de tu archivo, como H.264 o HEVC con audio AAC. Si no los admite, tienes que recodificar y puedes perder calidad."
excerpt: "Cómo pasar un MKV a MP4 con FFmpeg o VLC, cuándo se conserva la calidad y qué hacer con el audio y los subtítulos que no son compatibles."
faq:
  - q: "¿Se puede convertir MKV a MP4 sin perder calidad?"
    a: "Sí, con un remux, que copia el video y el audio a un MP4 sin recodificarlos. Solo funciona si MP4 admite los códecs que trae el MKV. Si hay que recodificar, en la mayoría de los casos se pierde algo de calidad."
  - q: "¿Cómo convierto MKV a MP4 gratis?"
    a: "Con FFmpeg o con VLC, que son gratis y pueden copiar las pistas sin recodificarlas. HandBrake también es gratis y guarda en MP4, pero siempre vuelve a codificar el video."
  - q: "¿Qué hago con un MKV muy grande?"
    a: "Haz el remux en tu computadora: es mucho más rápido que recodificar y no tienes que subir nada. El MP4 pesa casi lo mismo que el MKV. Si necesitas que pese menos, hay que recodificar o comprimir."
  - q: "¿Por qué mi MP4 salió sin sonido?"
    a: "Revisa el códec de audio del MKV. Si el programa no lo admite, o no es compatible con MP4, el audio se puede quedar fuera. MediaKit, nuestra app, descarta el audio DTS, E-AC-3 y MP3 que viene dentro de un MKV y te avisa. No borres el original hasta comprobar el sonido."
  - q: "¿HandBrake convierte MKV a MP4 sin recodificar?"
    a: "No. Su documentación aclara que el video siempre se convierte. Puede conservar sin cambios algunos tipos de audio, pero no la pista de video."
mentioned_apps:
  - mediakit
read_time: "6 min de lectura"
---
Para convertir un MKV a MP4 sin perder calidad, cambia solo el contenedor y deja el video y el audio como están. Esa operación se llama **remux** y puedes hacerla gratis con FFmpeg o con VLC, siempre que MP4 admita los códecs de tu archivo. Si no los admite, hay que recodificar.

| Método | ¿Recodifica? | Cuándo usarlo |
|---|---|---|
| FFmpeg con `-c copy` | No | Quieres la calidad original y no te molesta escribir un comando |
| VLC con las pistas originales | No | Prefieres ventanas y botones |
| VLC con un perfil de video sin modificar | Sí | MP4 no admite los códecs de tu MKV |
| HandBrake | Sí, siempre el video | También quieres recortar el encuadre o cambiar el tamaño |

## ¿Cuándo es cierto que no se pierde calidad?

Los archivos .mkv usan [Matroska](https://www.matroska.org/what_is_matroska.html){: hreflang="en"} (en inglés), un contenedor que reúne en un solo archivo varias pistas de video, audio y subtítulos. MP4 es otro contenedor. La calidad está en las pistas y en el códec con que se comprimieron, por ejemplo H.264 o HEVC.

Un remux copia esas pistas sin decodificarlas ni volver a codificarlas. Por eso, según la [documentación de FFmpeg](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (en inglés), es muy rápido y no hay pérdida de calidad. Al recodificar, el programa decodifica el video y lo comprime otra vez, y en la mayoría de los casos eso le quita calidad.

## ¿Mi MKV se puede pasar a MP4 sin recodificar?

Depende de sus códecs. Estos son compatibles con MP4, según las guías de MDN sobre [contenedores](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (en inglés) y [códecs de video](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs){: hreflang="en"} (en inglés):

- **Video:** H.264, HEVC (H.265), AV1 y VP9.
- **Audio:** AAC, MP3, FLAC y Opus.

La lista no es completa, pero cubre los más usados en la web. Para saber cuáles trae tu archivo, reprodúcelo en VLC y abre la información del códec en el menú de herramientas (Tools > Codec Information).

## ¿Cómo convertir MKV a MP4 con FFmpeg?

FFmpeg es software libre y se usa desde la línea de comandos.

1. Descárgalo desde su [página oficial](https://ffmpeg.org/download.html){: hreflang="en"} (en inglés), que enlaza versiones listas para Windows, Mac y Linux.
2. Abre la línea de comandos en la carpeta donde está tu MKV.
3. Escribe este comando con el nombre de tu archivo:

```
ffmpeg -i entrada.mkv -c copy salida.mp4
```

La opción `-c copy` es la que evita recodificar. Si la quitas, FFmpeg vuelve a codificar el video y el audio. La copia directa puede fallar en algunos casos, por ejemplo si el MP4 necesita un dato que el MKV no trae.

Guarda el MKV hasta comprobar que el MP4 se ve y se oye bien.

## ¿Qué pasa con los subtítulos y los otros idiomas?

El comando anterior toma una sola pista de cada tipo. De audio elige la que tenga más canales, que no siempre es la del idioma que quieres. Para copiar todas las pistas, agrega `-map 0`:

```
ffmpeg -i entrada.mkv -map 0 -c copy salida.mp4
```

Si el MKV trae una pista que MP4 no admite, como pasa con algunos subtítulos, FFmpeg cancela todo el proceso. Agrega `-sn` para dejar fuera los subtítulos y conservar todos los audios:

```
ffmpeg -i entrada.mkv -map 0 -c copy -sn salida.mp4
```

## ¿Cómo convertir MKV a MP4 con VLC?

[VLC](https://www.videolan.org/vlc/) es gratis, de código abierto y funciona en Windows, Mac y Linux. Estos son los pasos de su [guía para computadora](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (en inglés). Entre paréntesis va el nombre de cada opción en inglés; tu VLC puede mostrarla en español.

1. En el primer menú, elige la opción para convertir (Media > Convert/Save).
2. Agrega el MKV (Add) y continúa a la ventana de conversión.
3. En el perfil (Profile), elige uno de MP4.
4. Indica dónde guardar el archivo (Destination file), con la extensión .mp4.
5. Inicia la conversión (Start).

Ojo con el paso 3: el perfil “Video - H.264 + MP3 (MP4)” recodifica el video y el audio. Para hacer un remux, edita el perfil antes de iniciar, deja MP4 como contenedor y marca las casillas que conservan la pista de video y la de audio originales. La [wiki de VLC](https://wiki.videolan.org/Transcode/){: hreflang="en"} (en inglés) advierte que, si un códec no es compatible con el contenedor, la conversión puede fallar sin avisarte. Reproduce el MP4 completo antes de borrar nada.

En la Mac la ventana es distinta, pero también te pide el archivo, el perfil y el destino, y te deja personalizar el perfil para conservar las pistas originales.

## ¿Cómo convertir un MKV grande?

Haz un remux en tu computadora. VLC explica que es [mucho más rápido que recodificar](https://docs.videolan.me/vlc-user/desktop/3.0/en/advanced/streaming/remuxing.html){: hreflang="en"} (en inglés), porque codificar es lo que más exige al procesador, y que el tamaño queda casi igual. Un convertidor en línea, en cambio, necesita que subas el archivo completo a un servidor y luego descargues el resultado.

Un remux no sirve para que el video pese menos. Para eso hay que recodificarlo; si lo vas a mandar por chat, revisa cómo [comprimir un video para WhatsApp](/es-mx/journal/comprimir-video-para-whatsapp/).

## ¿HandBrake sirve para esto?

HandBrake es gratis y convierte casi cualquier video a MP4, pero [siempre recodifica la imagen](https://handbrake.fr/docs/en/latest/introduction/about.html){: hreflang="en"} (en inglés). Úsalo cuando también quieras recortar el encuadre, cambiar el tamaño o bajar el peso. Si dudas entre los dos programas, lee nuestra comparativa de [HandBrake y MediaKit](/es-mx/alternatives/handbrake/).

## ¿Y si solo quiero ver el MKV en mi iPhone o mi Mac?

Quizá no necesites convertirlo. [Apple recomienda](https://support.apple.com/es-mx/102644) actualizar el software y, si el archivo sigue sin abrir, buscar otra app que admita el formato. VLC reproduce MKV y también tiene versión para iPhone.

Convierte el archivo cuando un sitio, un editor o la persona que lo va a recibir te pida MP4.

## ¿Cómo convertir MKV a MP4 en iPhone, iPad o Mac?

[MediaKit](/es-mx/apps/mediakit/), nuestra app, abre los MKV directamente y los convierte a MP4, MOV o M4V en tu dispositivo, sin subirlos. Si el MKV trae audio DTS, E-AC-3 o MP3, la app descarta esa pista y te avisa. No admite WebM. Si quieres estar seguro de que nada se recodifica, usa el comando de FFmpeg de arriba.

Convertir video no es una de sus cinco herramientas gratis para siempre. Puedes usarla sin pagar los primeros 3 días, un archivo a la vez. Después necesitas Pro, que cuesta {P_MONTHLY@mediakit} al mes, {P_YEARLY@mediakit} al año o {P_LIFETIME@mediakit} una sola vez.

Si tu archivo es de otro tipo, mira cómo [convertir MOV a MP4](/es-mx/journal/convertir-mov-a-mp4/) o [extraer el audio de un video](/es-mx/journal/extraer-audio-de-un-video/).

## Fuentes

Consultadas el 23 de diciembre de 2026.

- [Matroska: qué es](https://www.matroska.org/what_is_matroska.html){: hreflang="en"} (en inglés)
- [FFmpeg: documentación](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (en inglés)
- [FFmpeg: descargas](https://ffmpeg.org/download.html){: hreflang="en"} (en inglés)
- [MDN: contenedores multimedia](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (en inglés)
- [MDN: códecs de video](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs){: hreflang="en"} (en inglés)
- [VLC: descarga oficial](https://www.videolan.org/vlc/)
- [VLC: convertir un archivo](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (en inglés)
- [VLC: remux](https://docs.videolan.me/vlc-user/desktop/3.0/en/advanced/streaming/remuxing.html){: hreflang="en"} (en inglés)
- [VLC: wiki sobre transcodificación](https://wiki.videolan.org/Transcode/){: hreflang="en"} (en inglés)
- [VLC: textos de la interfaz](https://github.com/videolan/vlc/blob/3.0.x/po/es_MX.po)
- [HandBrake: qué hace y qué no](https://handbrake.fr/docs/en/latest/introduction/about.html){: hreflang="en"} (en inglés)
- [Apple: si un archivo no se abre o no se reproduce](https://support.apple.com/es-mx/102644)
