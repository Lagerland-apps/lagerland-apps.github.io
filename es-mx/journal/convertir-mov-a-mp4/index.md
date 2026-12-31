---
lang: es-mx
layout: journal
slug: convertir-mov-a-mp4
permalink: /es-mx/journal/convertir-mov-a-mp4/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "Cómo convertir MOV a MP4 sin perder calidad"
seo:
  title: "Convertir MOV a MP4 gratis y sin perder calidad"
  description: "Convertir MOV a MP4 en la Mac es tan simple como cambiar la extensión si el video usa H.264. Si es HEVC, copia las pistas con FFmpeg o usa iMovie."
  keywords:
    - convertir mov a mp4
    - convertir mov a mp4 gratis
    - convertir mov a mp4 sin perder calidad
    - convertir video de iphone a mp4
    - convertir mov a mp4 en mac
    - convertir mov a mp4 archivos grandes
    - mov a mp4
lede: "Antes de instalar un convertidor, revisa el códec de tu MOV. Si es H.264, en la Mac basta con cambiar la extensión y el video queda igual. Si es HEVC, hay otra forma de conservar la calidad."
quick_answer: "Para convertir MOV a MP4 sin perder calidad en la Mac, selecciona el archivo, elige Archivo > Obtener información y revisa los códecs. Si uno es H.264, cambia la extensión de .mov a .mp4: la resolución y el tamaño quedan iguales. Si es HEVC, FFmpeg puede copiar las pistas a un MP4 sin recodificarlas. iMovie también exporta a MP4, pero crea un video nuevo y la calidad puede bajar."
excerpt: "Cómo pasar un MOV a MP4 en la Mac, en Windows y desde el iPhone, y qué métodos conservan la calidad."
faq:
  - q: "¿Cómo convierto un MOV a MP4 sin perder calidad?"
    a: "Si el video usa H.264, en la Mac cambia la extensión de .mov a .mp4: Apple indica que la resolución y el tamaño no cambian. Si usa HEVC, FFmpeg puede copiar el video y el audio a un MP4 sin recodificarlos."
  - q: "¿Cómo convierto MOV a MP4 gratis?"
    a: "En la Mac, cambia la extensión si el archivo usa H.264, o expórtalo con iMovie, que es gratis. FFmpeg y VLC también son gratis y funcionan en Windows, Mac y Linux. Ninguno te obliga a subir el video a una página."
  - q: "¿QuickTime Player convierte a MP4?"
    a: "No. Apple aclara que QuickTime Player exporta los videos como .mov. Lo que sí puede hacer es pasar un video de HEVC a H.264 con la opción “Mayor compatibilidad”."
  - q: "¿Cómo hago que mi iPhone grabe en un formato más compatible?"
    a: "Abre Configuración, toca Cámara, toca Formatos y elige “Más compatible”. Los videos nuevos se graban en H.264 y las fotos en JPEG. Los que ya tenías no cambian."
  - q: "¿Qué hago si un sitio no acepta el archivo con la extensión cambiada?"
    a: "Vuelve al MOV original y conviértelo con iMovie. Es lo que Apple recomienda cuando el video no se carga después de cambiar la extensión."
mentioned_apps:
  - mediakit
read_time: "6 min de lectura"
---
Para convertir un MOV a MP4 sin perder calidad, revisa primero qué códec usa. Si es H.264, en la Mac basta con [cambiar la extensión](https://support.apple.com/es-mx/120755) de .mov a .mp4. Si es HEVC, uno de los códecs con que graba el iPhone, FFmpeg puede pasarlo a MP4 sin recodificarlo. Los dos métodos son gratis.

| Tu caso | Qué hacer | ¿Se conserva la calidad? |
|---|---|---|
| MOV con H.264, en la Mac | Cambiar la extensión a .mp4 | Sí, el video es el mismo |
| MOV con H.264 o HEVC, en Mac o Windows | Copiar las pistas con FFmpeg | Sí, no se recodifica |
| Un sitio rechaza el archivo | Exportar el MOV original con iMovie | Puede bajar, porque se crea un video nuevo |
| Video que está en el iPhone o iPad | Convertirlo con una app o pasarlo a la computadora | Depende del método |

## ¿Cómo convertir MOV a MP4 en la Mac sin instalar nada?

Este método es para archivos MOV con H.264:

1. En el Finder, selecciona el archivo.
2. Elige **Archivo > Obtener información**. En “Más información”, confirma que uno de los códecs sea H.264.
3. Para conservar el original, haz Control-clic en el archivo y elige **Duplicar**.
4. Haz Control-clic en el archivo que vas a convertir y elige **Cambiar nombre**.
5. Cambia “mov” por “mp4” después del punto y presiona Enter.
6. En la ventana que aparece, elige “Usar .mp4”.

La resolución y el tamaño quedan iguales. Tampoco tienes que esperar una exportación, así que es lo más práctico para archivos grandes. Si quieres que el video pese menos, usa iMovie o mira cómo [comprimir un video para WhatsApp](/es-mx/journal/comprimir-video-para-whatsapp/).

## ¿Por qué cambiar la extensión no baja la calidad?

MOV y MP4 son contenedores: guardan el video y el audio, que ya están comprimidos con un códec. El formato MP4 se basa en el de QuickTime, que es el de los archivos .mov, según la [guía de contenedores de MDN](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (en inglés). Al cambiar la extensión no tocas lo que hay adentro.

La misma guía advierte que los dos formatos no son del todo intercambiables. Si un sitio o una app rechaza el archivo, copia las pistas a un MP4 nuevo con FFmpeg o conviértelo con iMovie.

## ¿Cómo convertir un MOV con HEVC sin recodificar?

FFmpeg copia el video y el audio a un MP4 sin decodificarlos ni volver a codificarlos, y por eso [no hay pérdida de calidad](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (en inglés). MP4 [admite HEVC](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs){: hreflang="en"} (en inglés), igual que H.264. FFmpeg se usa desde la línea de comandos y su [página de descargas](https://ffmpeg.org/download.html){: hreflang="en"} (en inglés) enlaza versiones para Windows, Mac y Linux. Abre la línea de comandos en la carpeta del video y escribe:

```
ffmpeg -i video.mov -c copy video.mp4
```

La copia directa puede fallar con algunos archivos, así que revisa la imagen y el sonido del MP4 antes de borrar el MOV. Además, el video sigue en HEVC: si el problema es que otro equipo no lee ese códec, tienes que recodificar a H.264.

Si prefieres ventanas y botones, [VLC](https://www.videolan.org/vlc/) también puede conservar las pistas originales. Los pasos son los mismos que para [convertir MKV a MP4](/es-mx/journal/convertir-mkv-a-mp4/).

## ¿Cómo convertir MOV a MP4 con iMovie?

[iMovie es gratis](https://www.apple.com/mx/imovie/). Apple lo recomienda para los MOV que no usan H.264 y para cambiar el tamaño o la resolución:

1. En la vista de Proyectos de iMovie para Mac, haz clic en **Crear nuevo** y elige **Película**.
2. Haz clic en el botón Importar, busca el MOV e impórtalo.
3. Selecciónalo y elige **Editar > Agregar a película**, o presiona la tecla E.
4. Haz clic en el botón Compartir y elige **Exportar archivo**.
5. Para que pese menos, elige calidad Media o Baja, o una resolución menor. El tamaño estimado aparece debajo de la miniatura.
6. Haz clic en **Siguiente**, elige dónde guardar el MP4 y haz clic en **Guardar**.

iMovie crea un video nuevo, por lo que la calidad puede bajar, sobre todo con las opciones Media y Baja.

## ¿QuickTime Player convierte MOV a MP4?

No. [Exporta los videos como .mov](https://support.apple.com/es-mx/guide/quicktime-player/qtp20e395859/mac), con H.264 o HEVC. Te sirve si solo necesitas que un video HEVC se abra en más equipos: elige **Archivo > Exportar como**, después 4K o 1080p, y en el menú Formato selecciona “Mayor compatibilidad”. El resultado es un MOV con H.264, al que ya puedes cambiarle la extensión, aunque el paso por QuickTime sí recodifica.

## ¿Cómo convertir un video del iPhone a MP4?

Desde el iPhone 7, el teléfono puede grabar en HEVC, que [ocupa menos espacio que H.264](https://support.apple.com/es-mx/116944) con la misma calidad de imagen. Para que los próximos videos se graben en H.264, abre **Configuración**, toca **Cámara**, toca **Formatos** y elige **Más compatible**. Si después los pasas a la Mac, solo tendrás que cambiarles la extensión, como se explica arriba.

Con los videos que ya grabaste, el menú de compartir no resuelve el problema: Apple explica que, en Opciones, el formato “Más compatible” puede convertirlos [a MOV](https://support.apple.com/es-mx/guide/iphone/iphf28f17237/ios), no a MP4. Tienes dos salidas:

- **Pasarlo a la computadora.** Si lo mandas por AirDrop, elige “Actual” en Opciones para que no se convierta. Si conectas el iPhone por cable, el video puede llegar convertido a H.264; para evitarlo, ve a **Configuración > Apps > Fotos** y toca **Mantener originales**.
- **Convertirlo en el iPhone** con una app que guarde en MP4.

## ¿Cómo convertirlo en el iPhone sin subirlo a internet?

[MediaKit](/es-mx/apps/mediakit/), nuestra app para iPhone, iPad y Mac, convierte un MOV a MP4 en tu dispositivo y te deja elegir H.264 o HEVC. Si lo que más te importa es no recodificar, usa los métodos de la tabla que conservan el video original. Un convertidor en línea, en cambio, necesita que subas el video a su servidor y luego lo descargues, lo que se nota con archivos grandes.

Convertir video no es una de las cinco herramientas gratis para siempre de MediaKit. Puedes usarla sin pagar los primeros 3 días, un archivo a la vez. Después necesitas Pro, que cuesta {P_MONTHLY@mediakit} al mes, {P_YEARLY@mediakit} al año o {P_LIFETIME@mediakit} una sola vez.

Si solo necesitas el sonido, mira cómo [extraer el audio de un video](/es-mx/journal/extraer-audio-de-un-video/).

## Fuentes

Consultadas el 23 de diciembre de 2026.

- [Apple: convertir un archivo MOV a MP4 en la Mac](https://support.apple.com/es-mx/120755)
- [Apple: contenido en formato HEIF o HEVC](https://support.apple.com/es-mx/116944)
- [Apple: exportar videos con QuickTime Player](https://support.apple.com/es-mx/guide/quicktime-player/qtp20e395859/mac)
- [Apple: compartir fotos y videos en el iPhone](https://support.apple.com/es-mx/guide/iphone/iphf28f17237/ios)
- [Apple: iMovie](https://www.apple.com/mx/imovie/)
- [MDN: contenedores multimedia](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (en inglés)
- [MDN: códecs de video](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs){: hreflang="en"} (en inglés)
- [FFmpeg: documentación](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (en inglés)
- [FFmpeg: descargas](https://ffmpeg.org/download.html){: hreflang="en"} (en inglés)
- [VLC: descarga oficial](https://www.videolan.org/vlc/)
