---
lang: es-mx
layout: journal
slug: extraer-audio-de-un-video
permalink: /es-mx/journal/extraer-audio-de-un-video/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "Cómo extraer el audio de un video en Mac, Windows y iPhone"
seo:
  title: "Extraer audio de un video: Mac, iPhone y Windows"
  description: "Cómo extraer el audio de un video gratis: QuickTime Player en la Mac (M4A), VLC en Windows (MP3) y qué opciones tienes en el iPhone."
  keywords:
    - extraer audio de un video
    - extraer audio de un video gratis
    - extraer audio de un video en iphone
    - extraer audio de un video mp3
    - extraer audio de un video con vlc
    - extraer audio de un video mp4
    - cómo extraer el audio de un video en mac
lede: "La Mac ya trae lo necesario: QuickTime Player guarda el audio de un video en un archivo aparte. El resultado es un M4A. Si necesitas MP3 o usas Windows, VLC lo hace gratis."
quick_answer: "Para extraer el audio de un video en la Mac, ábrelo en QuickTime Player y elige Archivo > Exportar como > Sólo audio. Obtienes un archivo M4A con audio AAC. Si necesitas MP3, conviértelo con Apple Music o usa el perfil Audio - MP3 de VLC, que también funciona en Windows y Linux. En el iPhone, usa una app que extraiga el audio o manda el video a tu computadora."
excerpt: "Cómo sacar el audio de tus videos en Mac, Windows y iPhone, qué formato obtienes con cada método y cómo pasarlo a MP3."
faq:
  - q: "¿Cómo extraer el audio de un video gratis?"
    a: "En la Mac, con QuickTime Player, que ya viene con el sistema. En Windows, Mac y Linux también puedes usar VLC, que es gratis y de código abierto."
  - q: "¿Cómo extraer el audio de un video en MP3?"
    a: "Convierte el video con VLC y elige el perfil “Audio - MP3”. En la Mac también puedes exportar el audio con QuickTime Player y pasar el M4A a MP3 con Apple Music o GarageBand."
  - q: "¿Cómo extraer el audio de un video en iPhone?"
    a: "Usa una app que guarde el sonido en un archivo aparte. MediaKit, nuestra app, lo hace en el dispositivo, aunque no crea MP3. La otra opción es mandar el video a una Mac por AirDrop y exportarlo con QuickTime Player."
  - q: "¿Se pierde calidad al pasar de M4A a MP3?"
    a: "Es posible. Apple advierte que la calidad del sonido puede bajar al convertir entre formatos comprimidos, como AAC y MP3. Convierte a MP3 solo si te piden ese formato y guarda el M4A."
  - q: "¿Puedo usar el audio de un video de otra persona?"
    a: "Solo si tienes permiso para copiarlo. Si no sabes si puedes copiar un material, Apple recomienda consultar a un asesor legal."
mentioned_apps:
  - mediakit
read_time: "5 min de lectura"
---
Para extraer el audio de un video en la Mac, ábrelo en QuickTime Player y elige **Archivo > Exportar como > Sólo audio**. Obtienes [un archivo de audio MPEG-4 con una pista AAC](https://support.apple.com/es-mx/guide/quicktime-player/qtp20e395859/mac), es decir, un M4A. En Windows puedes usar VLC, que guarda en MP3. En el iPhone puedes usar una app que lo extraiga o pasar el video a la computadora.

| Dónde | Con qué | Qué obtienes |
|---|---|---|
| Mac | QuickTime Player | M4A (AAC) |
| Mac, para tener MP3 | Apple Music, a partir del M4A | MP3 |
| Windows, Mac o Linux | VLC | MP3 o FLAC, según el perfil |
| Windows, Mac o Linux | FFmpeg | El audio original, sin recodificar |
| iPhone o iPad | MediaKit | M4A, WAV y otros, pero no MP3 |

Usa estos métodos con videos que grabaste o que tienes permiso de copiar. Si publicaste el video en una red social, parte del archivo original que guardaste en tu celular o computadora.

## ¿Cómo extraer el audio de un video en la Mac?

1. Abre el video en QuickTime Player.
2. Elige **Archivo > Exportar como > Sólo audio**.
3. Escribe un nombre, elige dónde guardarlo y haz clic en **Guardar**.

Si el video es largo, revisa el avance en **Ventana > Mostrar progreso de la exportación**. Cuando el menú no muestra ninguna opción, Apple explica que la grabación puede estar protegida por derechos de autor.

El Finder también puede hacerlo. Haz Control-clic en el video y elige [“Codificar los archivos de video seleccionados”](https://support.apple.com/es-mx/guide/quicktime-player/qtp797f6599f/mac), que en algunos casos aparece dentro de Servicios. Entre las opciones está extraer la pista de audio.

## ¿Cómo sacar el audio en MP3 con VLC?

[VLC](https://www.videolan.org/vlc/) es gratis y funciona en Windows, Mac y Linux. Estos son los pasos de su [guía para computadora](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (en inglés). Entre paréntesis va el nombre de cada opción en inglés; tu VLC puede mostrarla en español.

1. En el primer menú, elige la opción para convertir (Media > Convert/Save).
2. Agrega tu video (Add) y continúa a la ventana de conversión.
3. En el perfil (Profile), elige “Audio - MP3”.
4. Indica dónde guardar el archivo (Destination file), con la extensión .mp3.
5. Inicia la conversión (Start).

La lista de [perfiles de VLC](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"} (en inglés) incluye también “Audio - FLAC”. En la Mac la ventana es distinta, pero igual te pide el archivo, el perfil y el destino.

## ¿Cómo pasar el M4A a MP3 en la Mac?

QuickTime Player no guarda en MP3, pero [Apple Music sí puede convertirlo](https://support.apple.com/es-mx/120493):

1. En la app Apple Music, elige **Música > Configuración**, haz clic en **Archivos** y luego en **Configuración de importación**.
2. En “Importar usando”, selecciona **Codificador MP3** y haz clic en **OK**.
3. Arrastra el M4A desde el Finder hasta Apple Music y selecciónalo.
4. En **Archivo > Convertir**, elige la opción para crear una versión MP3.
5. Para encontrar el archivo nuevo, selecciónalo y elige **Archivo > Mostrar en el Finder**.

GarageBand también exporta a MP3.

## ¿Se pierde calidad al extraer el audio?

Depende de si el audio se vuelve a comprimir. Apple advierte que, al convertir [entre formatos comprimidos](https://support.apple.com/es-mx/guide/music/musfb0cea9fa/mac), como AAC y MP3, la calidad puede bajar. Pasarlo después a un formato sin compresión, como AIFF, [no la recupera](https://support.apple.com/es-mx/108961): el archivo solo ocupa más espacio.

Para guardar el audio tal como viene en el video, [FFmpeg](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (en inglés) puede copiar la pista sin recodificarla. Es un programa de línea de comandos para Windows, Mac y Linux. Si el audio del video es AAC, escribe:

```
ffmpeg -i video.mp4 -vn -c copy audio.m4a
```

La opción `-vn` deja fuera el video y `-c copy` evita recodificar el sonido.

## ¿Cómo extraer el audio de un video en iPhone?

En la app Fotos puedes [recortar un video](https://support.apple.com/es-mx/guide/iphone/iph1d1344a2d/ios), pero la guía de Apple no describe ninguna opción para guardar solo el sonido. Para tener un archivo de audio, usa una app que lo extraiga o pasa el video a la Mac:

1. En Fotos, abre el video y toca el botón Compartir.
2. Toca **Opciones** y elige **Actual** para que [el video no se convierta](https://support.apple.com/es-mx/guide/iphone/iphf28f17237/ios).
3. Mándalo por AirDrop y, en la Mac, expórtalo con QuickTime Player como **Sólo audio**.

Si solo te interesa una parte, recórtala antes en Fotos: toca el botón Editar, arrastra los extremos del visor de fotogramas, toca **Listo** y elige **Guardar como video nuevo** para conservar el original.

Para usar el sonido en otro video no hace falta crear un archivo. En un proyecto de [iMovie para iPhone](https://support.apple.com/es-mx/guide/imovie-iphone/kna60516e1c7/ios), toca el botón Agregar contenido, elige **Video**, selecciona el clip, toca el botón Más y elige **Sólo audio**.

## ¿Cómo hacerlo en el iPhone sin subir el video?

[MediaKit](/es-mx/apps/mediakit/), nuestra app para iPhone, iPad y Mac, extrae el audio de un video en tu dispositivo. Guarda en M4A (AAC), WAV, AIFF, ALAC o CAF, y también puede recortar el audio o convertirlo en un tono para iPhone. No crea archivos MP3. Un extractor en línea, en cambio, necesita que subas el video completo a su servidor.

Extraer audio no es una de las cinco herramientas gratis para siempre. Puedes usarla sin pagar los primeros 3 días, un archivo a la vez. Después necesitas Pro, que cuesta {P_MONTHLY@mediakit} al mes, {P_YEARLY@mediakit} al año o {P_LIFETIME@mediakit} una sola vez. Convertir un audio a otro formato sigue siendo gratis.

Si el problema es que tu video no abre, mira cómo [convertir MOV a MP4](/es-mx/journal/convertir-mov-a-mp4/) o [convertir MKV a MP4](/es-mx/journal/convertir-mkv-a-mp4/).

## Fuentes

Consultadas el 23 de diciembre de 2026.

- [Apple: exportar videos con QuickTime Player](https://support.apple.com/es-mx/guide/quicktime-player/qtp20e395859/mac)
- [Apple: consejos de automatización en QuickTime Player](https://support.apple.com/es-mx/guide/quicktime-player/qtp797f6599f/mac)
- [Apple: contenido en formato HEIF o HEVC](https://support.apple.com/es-mx/116944)
- [Apple: convertir un archivo M4A en MP3 en la Mac](https://support.apple.com/es-mx/120493)
- [Apple: convertir formatos de música en Música para Mac](https://support.apple.com/es-mx/guide/music/musfb0cea9fa/mac)
- [Apple: convertir una canción con la app Apple Music](https://support.apple.com/es-mx/108961)
- [Apple: recortar un video en el iPhone](https://support.apple.com/es-mx/guide/iphone/iph1d1344a2d/ios)
- [Apple: compartir fotos y videos en el iPhone](https://support.apple.com/es-mx/guide/iphone/iphf28f17237/ios)
- [Apple: agregar el audio de un clip en iMovie para iPhone](https://support.apple.com/es-mx/guide/imovie-iphone/kna60516e1c7/ios)
- [VLC: descarga oficial](https://www.videolan.org/vlc/)
- [VLC: convertir un archivo](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (en inglés)
- [VLC: perfiles de conversión](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"} (en inglés)
- [FFmpeg: documentación](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (en inglés)
