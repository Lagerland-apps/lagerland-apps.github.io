---
layout: app
slug: appmeta
ref: /apps/appmeta/
permalink: /es-mx/apps/appmeta/
translated_from: 2026-11-08
tagline: "Edita, compara y publica tu ficha del App Store desde la Mac."
og_tagline: "Tu ficha del App Store, desde la Mac."
quick_answer: "AppMeta es una app de App Store Connect para Mac, pensada para desarrolladores independientes que administran sus propias fichas. Reúne todos los idiomas en una ventana, compara campo por campo tus cambios con la ficha publicada antes de enviarlos y mide la dificultad y la demanda de tus palabras clave a partir de datos en vivo del App Store, con la evidencia a la vista. Las compras dentro de la app, las suscripciones, TestFlight, Game Center, las reseñas y el envío a revisión están en la misma app, que se conecta directo con Apple y guarda tu clave de API en el llavero de la Mac (Keychain). La descarga es gratis y abre un modo de demostración con datos de ejemplo; para conectar tu cuenta necesitas Pro, por {P_YEARLY}/año o {P_LIFETIME} en un solo pago. Requiere macOS 14 o posterior."

price_override: "{P_YEARLY}/año o {P_LIFETIME} de por vida"

plans_footnote: "Precios del App Store de México, en pesos mexicanos; en otros países, el App Store muestra tu moneda local al pagar. La descarga gratis abre un modo de demostración con datos de ejemplo, y para conectar tu cuenta de App Store Connect necesitas Pro. El plan anual empieza con {TRIAL} para nuevos suscriptores. Apple gestiona los reembolsos con el proceso habitual del App Store. La opción de por vida es una compra única y no se renueva sola."

plans:
  - name: "Anual"
    price: "{P_YEARLY}/año"
    summary: "Todo AppMeta Pro, con cobro una vez al año después de {TRIAL}. Cancela cuando quieras."
    features:
      - "Todos los idiomas en un solo editor, o un mismo campo en todos ellos"
      - "Comparación campo por campo con App Store Connect antes de publicar cualquier cambio en la ficha"
      - "Estado de las palabras clave: caracteres desperdiciados, duplicados y coincidencias"
      - "Dificultad y demanda de palabras clave en vivo, con la evidencia (desactivadas hasta que las actives)"
      - "Traducción con IA usando Apple Intelligence en tu Mac, tu propia clave o un modelo local"
      - "Compras dentro de la app, suscripciones, Game Center, TestFlight y el envío a revisión"
      - "Reseñas, Ventas y Analíticas, y Diagnósticos"
  - name: "De por vida"
    price: "{P_LIFETIME} una vez"
    summary: "Todo AppMeta Pro con un solo pago."
    features:
      - "Todo lo que incluye el plan anual"
      - "Compra única, sin renovación"
      - "Restaura tu compra desde Configuración"
    highlight_label: "Un solo pago"

alternatives_labels:
  - "Itsyconnect"
  - "Interfaz web de App Store Connect"
  - "Fastlane deliver"
  - "AppMetaHub"
  - "ASO.dev"
  - "Helm for App Store Connect"

seo:
  title: "App Store Connect para Mac: metadatos y ASO con AppMeta"
  description: "App Store Connect en tu Mac: edita todos los idiomas, compara cada campo antes de publicar y revisa la dificultad de tus palabras clave."
  keywords:
    - app store connect mac
    - app store connect para mac
    - app store connect
    - app store connect api
    - aso app store
    - aso app store optimization

hero:
  pre_headline: "Para desarrolladores independientes que administran sus propias fichas en App Store Connect"
  headline: "App Store Connect en tu Mac: edita todos los idiomas y revisa los cambios antes de publicar."
  secondary: "AppMeta es una app nativa de App Store Connect para Mac. Tu clave de API se queda en el llavero de la Mac (Keychain), y la app se conecta directo con App Store Connect, sin un servidor de AppMeta en medio."
  subheadline: "Edita el nombre, el subtítulo, las palabras clave y la descripción de todos los idiomas en una ventana, o un mismo campo en todos ellos. Antes de publicar, cada cambio aparece junto al valor que está en App Store Connect, y solo se envían los campos que modificaste. La dificultad y la demanda de las palabras clave salen de datos en vivo del App Store, con la evidencia enlistada. Prueba gratis todas las pantallas en el modo de demostración y después conecta tu cuenta con Pro, por {P_YEARLY}/año o {P_LIFETIME} en un solo pago."
  cta_label: "Descargar gratis"
  alt: "AppMeta en macOS con el campo Novedades de todos los idiomas en una sola vista y las versiones de la app en pestañas"

who_for:
  - "Administras tus fichas de App Store Connect en varios idiomas, y la interfaz web te obliga a editar un idioma a la vez"
  - "Quieres ver exactamente qué va a cambiar antes de que llegue a la tienda"
  - "Trabajas en tus palabras clave y quieres ver en qué se basa la puntuación de dificultad, no solo el número"
  - "También manejas compras dentro de la app, suscripciones, TestFlight, Game Center y respuestas a reseñas, y quieres todo en una app para Mac"
  - "Quieres que tu clave de API esté en el llavero de la Mac y que tus solicitudes a App Store Connect vayan directo a Apple"
  - "Prefieres pagar {P_LIFETIME} una vez que mantener una suscripción mensual para trabajar con App Store Connect"

who_not_for:
  - "No tienes una cuenta de App Store Connect. Sin ella, AppMeta solo funciona en modo de demostración con datos de ejemplo"
  - "Tu proceso de lanzamiento está automatizado por completo con Fastlane o CI y nunca editas metadatos a mano"
  - "Necesitas seguir la posición de tus palabras clave a lo largo del tiempo e investigar las de tu competencia, que es lo que hacen Appfigures, AppTweak y Sensor Tower"
  - "Necesitas licencias para un equipo, o una herramienta que funcione en el navegador, en iPhone o en Windows; para eso te conviene más AppMetaHub (web) o ASO.dev (licencias por usuario, más plataformas)"

related_journal:
  anchor: "Cómo funciona el campo de palabras clave del App Store: 100 caracteres, comas y las palabras que Apple ya indexa"

founder:
  role: "Desarrollador independiente de apps para dispositivos Apple · Finlandia · estudio de una sola persona desde 2025"
  location: "Finlandia"
  overline: "Por qué la creamos"
  heading: "Tenemos {APP_COUNT} apps en el App Store. AppMeta es la herramienta que hicimos para administrar sus fichas."
  story: "La interfaz web de App Store Connect sirve para una app en un idioma. Con muchas apps y decenas de idiomas, terminas editando un idioma a la vez, sin ver con claridad qué se va a sobrescribir al guardar. Fastlane deliver funciona bien en CI, pero es incómodo para editar a mano. Por eso hicimos una app para Mac que reúne todos los idiomas en una ventana, muestra el valor publicado al lado de cada cambio antes de enviarlo y mide las palabras clave con datos en vivo del App Store, con la evidencia enlistada. Funciona en la Mac y se comunica directo con Apple, así que no hay un servidor de AppMeta que guarde tu clave ni tus fichas."
  signals:
    - "Hecha sobre la API de App Store Connect con una clave de equipo; el .p8, el Issuer ID y el Key ID se quedan en el llavero de la Mac"
    - "Sin servidor de AppMeta y sin SDK de analítica ni de publicidad"
    - "La interfaz de AppMeta está disponible en 17 versiones de idioma"
    - "Requiere macOS 14 Sonoma o posterior"
  external_link:
    label: "Ver todas las apps de Lagerland Apps →"
    href: "/es-mx/apps/"
  response_time: "Los correos de soporte llegan a un solo buzón y se responden personalmente, por lo general en un día."

value_points:
  - title: "Mira los cambios antes de publicar"
    description: "Cada campo modificado aparece junto a su valor publicado en App Store Connect, con las etiquetas “App Store Connect” y “Tus cambios”. Publica un campo, un idioma o todo en una sola acción, después de confirmar. Los campos que cambiaron en App Store Connect desde la última vez que obtuviste los datos quedan marcados, y “Descartar todos los cambios locales” restaura la ficha publicada en todos los idiomas con un solo comando."
  - title: "Investigación de palabras clave con el cálculo a la vista"
    description: "La dificultad es una puntuación de 0 a 100 calculada a partir de las diez apps contra las que competirías, y “Mostrar el cálculo” enlista cada app y cada número que hay detrás. La demanda sale de las sugerencias de búsqueda de la propia Apple. Cuando Apple no devuelve nada, AppMeta lo dice en lugar de mostrar un cero. La investigación en vivo está desactivada hasta que la actives."
  - title: "Funciona en tu Mac y habla directo con Apple"
    description: "No hay un servidor de AppMeta. Tu clave .p8, el Issuer ID y el Key ID se quedan en el llavero de esa Mac y de ninguna otra, y las solicitudes van directo a App Store Connect. Un proveedor de IA ve tu texto solo si agregas tu propia clave y la usas."
  - title: "Una sola app para todo el lanzamiento"
    description: "Tu ficha, las compras dentro de la app y las suscripciones, TestFlight, Game Center, las verificaciones previas al envío, las reseñas y las ventas están en una sola ventana de tres columnas, con atajos de teclado para actualizar, previsualizar y publicar."

how_it_works:
  intro: "AppMeta es un cliente nativo para Mac de la API de App Store Connect. Firma las solicitudes en tu Mac con tu propia clave, guarda tus ediciones en una copia local y las compara con la ficha publicada antes de publicar nada. Un lanzamiento sigue estos pasos."
  steps:
    - title: "Conéctate con tu clave de API de App Store Connect"
      detail: "En App Store Connect, crea una clave de API de equipo en “Usuarios y acceso” (Users and Access) y después ingresa en AppMeta el Issuer ID, el Key ID y el archivo .p8. “Validar conexión” prueba la clave antes de guardarla. Los tres datos van al llavero como elementos exclusivos de esa Mac y nunca se sincronizan con iCloud. AppMeta usa la clave para firmar en tu Mac tokens de corta duración, y el archivo .p8 nunca sale de ahí. Puedes agregar varias cuentas y cambiar entre ellas en la barra lateral."
    - title: "Descarga tu ficha"
      detail: "“Actualizar” (⌘R) descarga los metadatos actuales de todos los idiomas de la versión seleccionada. Tus ediciones se guardan en la Mac, así que siguen ahí cuando vuelves a abrir la app y solo llegan a App Store Connect cuando las publicas. Las apps con versiones para iOS y macOS tienen una fila por plataforma, cada una con sus propias ediciones."
    - title: "Edita por idioma, o un mismo campo en todos"
      detail: "En la pestaña Localizaciones editas, idioma por idioma, el nombre, el subtítulo, la descripción, las palabras clave, el texto promocional, Novedades y las URL de marketing, soporte y política de privacidad. En la pestaña Campos es al revés: eliges un campo y lo editas en todos los idiomas a la vez. Los caracteres se cuentan como los cuenta App Store Connect: un campo de palabras clave en hindi que según un conteo simple va en 66/100 aparece como 99/100, igual que en Apple."
    - title: "Limpia tus palabras clave"
      detail: "La pestaña Palabras clave muestra el campo de cada idioma frente al límite de 100 caracteres, con un “Resumen de estado”: Problemas, “Caracteres desperdiciados”, “Tokens únicos” y Eficiencia. Marca las palabras que se repiten entre el nombre, el subtítulo y las palabras clave, y entre idiomas. “Eliminar duplicados” y “Corregir solapamientos” las limpian. “Cobertura de tiendas” muestra a cuáles de las 57 tiendas llegan tus localizaciones, y la cobertura de búsqueda estima con cuántas búsquedas pueden coincidir tus metadatos."
    - title: "Mide dificultad y demanda (opcional)"
      detail: "Activa en Configuración la dificultad de palabras clave en vivo y AppMeta mide cada frase en el App Store. La dificultad es una puntuación de 0 a 100 basada en las diez primeras apps para esa frase, con la evidencia enlistada. La demanda indica si las sugerencias de búsqueda de Apple devuelven la frase y en qué posición. La oportunidad combina ambas y ordena la lista. “Medir combinaciones” prueba todas las frases que se pueden formar con tu nombre, tu subtítulo y tus palabras clave; primero te muestra el plan y se detiene cuando se lo indicas. Si también quieres las puntuaciones de popularidad de Apple, conecta una cuenta de Apple Ads."
    - title: "Traduce y obtén ideas de palabras clave (opcional)"
      detail: "“Traducir con IA” prepara borradores en hasta 20 idiomas de destino a partir de uno de origen, en un solo lote, y respeta el nombre de tu marca y el límite de cada campo. En la pestaña Palabras clave, la IA puede sugerir palabras clave y reemplazar las redundantes. Elige el proveedor en Configuración: Apple Intelligence en tu Mac (macOS 26 en una Mac compatible, sin clave), Anthropic, OpenAI o Google con tu propia clave, o un servidor local compatible con OpenAI, como Ollama o LM Studio."
    - title: "Previsualiza y publica"
      detail: "La vista previa (⌘⇧D) enlista cada campo modificado, con App Store Connect de un lado y “Tus cambios” del otro. Publica un campo, un idioma (⌘↩) o todo (⌘⇧↩); en este último caso, la app te dice cuántos campos se van a sobrescribir y te pide que confirmes. Los valores no válidos se bloquean antes de salir de la Mac."
    - title: "Termina el lanzamiento en la misma app"
      detail: "Adjunta una compilación, agrega la versión para revisión y administra el lanzamiento por fases de la versión de iOS. La pestaña Envío te lleva por la información de revisión de la app, los derechos de contenido, las categorías, los precios, la disponibilidad, la clasificación por edad, el acuerdo de licencia, la privacidad y el copyright; la privacidad es un resumen de solo lectura con un enlace a App Store Connect. TestFlight, las compras dentro de la app, Game Center, las reseñas, las ventas y los diagnósticos tienen cada uno su pestaña."

features:
  - title: "Todos los idiomas en una ventana"
    description: "Edita en cada idioma el nombre, el subtítulo, la descripción, las palabras clave, el texto promocional, Novedades y tres URL, con un estado en cada campo (Modificado, Conflicto, Sincronizada, Error, Bloqueado) y un conteo de caracteres en vivo frente al límite de Apple. O abre la pestaña Campos y trabaja un solo campo en todos los idiomas. AppMeta administra los 50 códigos de idioma de App Store Connect, ordenados como en App Store Connect o en el orden que quieras."
  - title: "Comparación campo por campo antes de publicar la ficha"
    description: "La vista previa pone tus ediciones junto a lo que está publicado en App Store Connect, campo por campo. Solo se publican los campos modificados: uno, los de un idioma o todos, en este último caso después de confirmar. Si un idioma cambió en App Store Connect desde la última vez que obtuviste los datos, un aviso te lo indica, y con “Aceptar remoto” te quedas con la versión publicada."
  - title: "Dificultad y demanda de palabras clave, con la evidencia"
    description: "La dificultad es una puntuación de 0 a 100 basada en las diez primeras apps para una frase y calculada con sus calificaciones y metadatos; “Mostrar el cálculo” enlista cada app de la muestra y cada número usado. La demanda indica si las sugerencias de búsqueda de Apple devuelven la frase y en qué posición. Cada lectura muestra de qué tienda es y qué tan reciente es, y los resultados se guardan en caché en tu Mac durante 7 días. Son estimaciones a partir de los resultados y las sugerencias de búsqueda públicos de Apple, no un volumen de búsqueda oficial. La investigación en vivo está desactivada hasta que la actives en Configuración."
  - title: "Revisión de las palabras clave en cada idioma"
    description: "El “Resumen de estado” muestra Problemas, “Caracteres desperdiciados”, “Tokens únicos” y Eficiencia en cada campo de palabras clave. AppMeta marca las palabras que se repiten entre el nombre, el subtítulo y las palabras clave, y entre idiomas; “Eliminar duplicados” y “Corregir solapamientos” las limpian. “Cobertura de tiendas” ubica tus localizaciones en 57 tiendas, el “Panel de eficiencia de palabras clave” compara idiomas y exporta a JSON o CSV, y nada de esto necesita IA."
  - title: "Traducción con IA en tu Mac o con tu propia clave"
    description: "“Traducir con IA” prepara borradores en varios idiomas a partir de uno de origen, hasta 20 por lote, y respeta el nombre de tu marca y el límite de cada campo. Si eliges <a href=\"https://www.apple.com/mx/apple-intelligence/\" rel=\"noopener\" target=\"_blank\">Apple Intelligence</a> (macOS 26 en una Mac compatible), el texto se queda en tu Mac y no necesitas clave. Para un modelo en la nube, agrega tu propia clave de <a href=\"https://www.anthropic.com/claude\" rel=\"noopener\" target=\"_blank\">Anthropic Claude</a>, <a href=\"https://platform.openai.com/\" rel=\"noopener\" target=\"_blank\">OpenAI</a> o <a href=\"https://ai.google.dev/\" rel=\"noopener\" target=\"_blank\">Google Gemini</a>, o conecta un servidor local, como <a href=\"https://ollama.com/\" rel=\"noopener\" target=\"_blank\">Ollama</a> o LM Studio. Le pagas directo a tu proveedor; AppMeta no vende consumo de IA."
  - title: "Compras dentro de la app, suscripciones y Game Center"
    description: "Crea y edita compras dentro de la app, grupos de suscripciones y suscripciones autorrenovables, con nombres visibles y descripciones localizados, niveles de precio con los ingresos netos, disponibilidad por territorio y ofertas introductorias (“Prueba gratis”, “Pago por adelantado” y “Pago periódico”). Game Center abarca clasificaciones, logros y conjuntos de clasificaciones con texto localizado. Los metadatos se envían cuando publicas; los precios, las ofertas, la disponibilidad y las capturas para revisión se guardan en App Store Connect en cuanto los defines."
  - title: "TestFlight, reseñas y envío a revisión"
    description: "Revisa las compilaciones con avisos de vencimiento, edita “Qué probar” por idioma, activa o desactiva grupos beta y define el cumplimiento de exportación. Lee reseñas de todas las tiendas, filtra por calificación y responde o elimina una respuesta. Adjunta una compilación, agrega la versión para revisión y administra el lanzamiento por fases de la versión de iOS. Las capturas se suben arrastrándolas a los conjuntos de capturas de cada idioma."
  - title: "Ventas y Analíticas, y Diagnósticos"
    description: "Ventas y Analíticas muestra ingresos netos, unidades, suscripciones, MRR, el embudo de descubrimiento y los ingresos por territorio, en la moneda que elijas entre 20, con los tipos de cambio mensuales del Banco Central Europeo (BCE). Usa “Sincronizar recientes” o “Recarga completa” para obtener los datos de Apple; al abrir la pestaña ves lo que ya está en tu Mac. Diagnósticos muestra los bloqueos (hangs) y las escrituras en disco con sus registros de pila de llamadas, además del tiempo de arranque, la memoria, la batería, los cierres inesperados y los saltos de animación de cada compilación."

screenshot_captions:
  - alt: "AppMeta para Mac con la vista previa de los cambios en los metadatos del App Store antes de publicarlos"
  - alt: "AppMeta para Mac publicando a la vez los metadatos de todos los idiomas"
  - alt: "Vista de cobertura de palabras clave entre idiomas en AppMeta para Mac"
  - alt: "Vista de reseñas de AppMeta para Mac para leer y responder reseñas del App Store"
  - alt: "Panel de ventas de AppMeta para Mac con ingresos netos, unidades y gráficas"
  - alt: "Pantalla de envío de AppMeta para Mac con la verificación de una versión antes de mandarla a revisión"
  - alt: "Traducción con IA de los metadatos de una app a otros idiomas en AppMeta para Mac"

comparison_table:
  intro: "Cada fila es una pregunta que los desarrolladores independientes de iOS se hacen antes de pagar por una herramienta de App Store Connect. Itsyconnect es el competidor directo más cercano: un cliente gratuito para Mac con licencia MIT, hecho con Electron, que usa IA con tu propia clave e incluye un servidor MCP. AppMetaHub (web) y ASO.dev (apps para Mac, iPhone, Windows y más) son competidores de suscripción. Fastlane deliver es la opción básica: gratuita y de línea de comandos."
  competitors: ["AppMeta", "Itsyconnect", "AppMetaHub", "ASO.dev", "Fastlane deliver"]
  rows:
    - feature: "App nativa para Mac (ni navegador ni línea de comandos)"
      values: ["Sí, app nativa para macOS 14 o posterior", "App de escritorio hecha con Electron (Next.js / React)", "No, solo web", "Sí, además de apps para iPhone, iPad, Windows, Linux y Android", "No, solo línea de comandos"]
    - feature: "Modelo de precio"
      values: ["{P_YEARLY}/año o {P_LIFETIME} de por vida", "Gratis, sin límites (código abierto, MIT)", "Suscripción: Indie o Pro", "Suscripción por usuario: Indie o Pro, con cobro anual", "Gratis (código abierto)"]
    - feature: "Cantidad de idiomas de App Store Connect compatibles"
      values: ["50 códigos de idioma de App Store Connect", "Todos los idiomas a la vez (cifra no publicada)", "37", "50", "Archivos .txt por idioma"]
    - feature: "Administra compras dentro de la app, grupos de suscripciones y Game Center"
      values: ["Sí, los tres, con texto localizado", "No, no aparece en su README ni en su código", "No, se enfoca en metadatos y capturas", "Compras dentro de la app y suscripciones sí; Game Center no aparece en la lista", "No"]
    - feature: "Carga de capturas (arrastrar y soltar, capturas para revisión de compras dentro de la app)"
      values: ["Sí: arrastrar y soltar en los conjuntos de cada idioma, además de las capturas para revisión de compras dentro de la app y suscripciones", "Sí", "Sí, con arrastrar y soltar", "Sí", "Sí, desde carpetas de capturas, además de videos de vista previa"]
    - feature: "Revisar los cambios antes de publicar"
      values: ["Comparación campo por campo con la ficha publicada; publicas por campo, por idioma o todo", "Modo de comparación opcional; publica todo a la vez", "Sí, palabra por palabra", "Sí, con los cambios resaltados", "Vista previa en HTML de los archivos locales; sin comparación con lo publicado"]
    - feature: "IA (con tu propia clave)"
      values: ["5 opciones: Anthropic, OpenAI, Google, compatible con OpenAI (Ollama / LM Studio), Apple Intelligence en tu Mac", "6 proveedores: Anthropic, OpenAI, Google, xAI, Mistral, DeepSeek", "Sí, solo en el plan Pro", "Traducción: Google Traductor, o DeepL / ChatGPT / Claude con tus claves", "No"]
    - feature: "Apple Intelligence en tu Mac (sin clave de API)"
      values: ["Sí, macOS 26 en una Mac compatible con Apple Intelligence", "No, seis proveedores en la nube", "No", "No", "No"]
    - feature: "Diagnósticos y analítica de ventas en la app"
      values: ["Sí: ventas, suscripciones, embudo del App Store, métricas de rendimiento, registros de bloqueos (hangs) y de escrituras en disco", "Sí: seguimiento de fallas, analítica", "No", "Sí: analítica y pruebas A/B", "No"]
    - feature: "Servidor MCP (integración con Claude Code / Cursor / Codex)"
      values: ["No", "Sí: Claude Code, Cursor, Codex, OpenCode", "Sí", "Sí, local", "No"]
    - feature: "Código abierto"
      values: ["No, es software propietario y se financia con ventas", "Sí, MIT, además de una opción Docker autoalojada", "No", "No", "Sí, licencia MIT"]
    - feature: "Dónde se guarda tu clave de App Store Connect"
      values: ["Llavero de la Mac, solo en esta Mac, sin sincronizar con iCloud", "AES-256-GCM, con la clave maestra en el llavero", "Almacenada en el servidor", "En el dispositivo, con sincronización cifrada opcional para equipos", "Archivo .p8 local o sesión de la cuenta de Apple"]
  footnote: "Los datos de Itsyconnect, ASO.dev y fastlane se revisaron el 25 de octubre de 2026: Itsyconnect con su README de GitHub y la versión 1.14.2, ASO.dev con su página de precios (por usuario, sin IVA) y fastlane con docs.fastlane.tools. Los de AppMetaHub vienen de su página principal al 13 de mayo de 2026 y no se volvieron a revisar. Verifica los precios actuales antes de cambiar de herramienta."

plateau_disclosure:
  title: "Lo que AppMeta no hace por ti"
  rule: "AppMeta es una app para Mac con la que editas y publicas mediante la API de App Store Connect. No es una plataforma de inteligencia competitiva ni una herramienta de CI, y no está afiliada a Apple."
  what_it_does_not_do: "AppMeta no sigue la posición de tus palabras clave a lo largo del tiempo ni investiga las de la competencia; eso lo hacen Appfigures, AppTweak, Sensor Tower y RespectASO. Sus cifras de dificultad y demanda son estimaciones a partir de los resultados y las sugerencias de búsqueda públicos de Apple, no un volumen de búsqueda oficial, y esa fuente podría cambiar. No funciona en CI como herramienta de línea de comandos, no sube compilaciones, no agrega testers a TestFlight, no crea grupos beta ni administra campañas de Apple Ads. Funciona solo en la Mac. La calidad, el costo y la privacidad de la IA dependen del proveedor que elijas."
  notes:
    - "¿Quieres que todo cambio pase antes por la comparación? La comparación cubre los metadatos de la ficha. Los precios de las compras dentro de la app, las ofertas introductorias, la disponibilidad, las capturas para revisión, el precio base, lo que publicas en Game Center y “Agregar para revisión” se escriben directo en App Store Connect."
    - "¿Quieres reportes de fallas? Diagnósticos muestra bloqueos (hangs), escrituras en disco y métricas de rendimiento de Apple, que llegan entre 24 y 48 horas después. No reporta fallas."
    - "¿Quieres cifras en vivo? Las ventas y las reseñas vienen de App Store Connect cuando sincronizas o actualizas. Las notificaciones de reseñas y diagnósticos nuevos son locales y se revisan mientras AppMeta está abierta."
    - "¿Quieres llenar los datos de Privacidad de la app (la “etiqueta nutricional” de privacidad)? Eso se queda en App Store Connect; AppMeta muestra un resumen de solo lectura y te lleva ahí con un enlace."
    - "¿Quieres controlar AppMeta desde Claude Code, Cursor, Codex u OpenCode con MCP? AppMeta no tiene servidor MCP. Si tu flujo de trabajo depende de eso, Itsyconnect ya incluye uno."
    - "¿Quieres publicar metadatos desde CI? Conserva Fastlane deliver en tu proceso de lanzamiento; AppMeta se encarga de la edición interactiva en el escritorio."
    - "¿Quieres subir imágenes de Game Center o lanzar clasificaciones? Eso se queda en App Store Connect."
    - "¿Quieres código abierto que puedas auditar y alojar en tu propio servidor? AppMeta es software propietario y se financia con sus ventas, sin SDK de publicidad ni de analítica. Itsyconnect es la opción de código abierto en esta categoría."

training_vocabulary:
  overline: "Habla el idioma de App Store Connect"
  heading: "Los campos, idiomas y API con los que trabaja AppMeta."
  intro: "AppMeta usa la API de App Store Connect de Apple con autenticación JWT. Estos son los campos que edita, con sus límites de caracteres, los 50 códigos de idioma que administra, el modelo de autenticación y los servicios con los que se comunica."
  groups:
    - heading: "Campos del App Store (con límites)"
      items:
        - "Nombre de la app (30 caracteres)"
        - "Subtítulo (30 caracteres)"
        - "Texto promocional (170 caracteres)"
        - "Palabras clave (100 caracteres, separadas por comas)"
        - "Descripción (4,000 caracteres)"
        - "Novedades (4,000 caracteres)"
        - "URL de soporte, de marketing y de la política de privacidad"
    - heading: "Más allá de los metadatos"
      items:
        - "Información de revisión de la app, derechos de contenido, acuerdo de licencia, copyright"
        - "Precios (país y precio base) y disponibilidad en cada territorio"
        - "Clasificación por edad, categorías, lanzamiento por fases (los datos de Privacidad de la app se quedan en App Store Connect)"
        - "Compilaciones de TestFlight, “Qué probar”, descripción de la beta, grupos beta, cumplimiento de exportación"
        - "Compras dentro de la app, suscripciones y grupos de suscripciones, con ofertas introductorias"
        - "Game Center: logros, clasificaciones y conjuntos de clasificaciones"
        - "Reseñas del App Store: leer, responder y eliminar una respuesta"
        - "Ventas y Analíticas, y Diagnósticos (métricas de rendimiento, firmas de bloqueos (hangs) y de escrituras en disco)"
    - heading: "50 códigos de idioma de App Store Connect"
      items:
        - "ar-SA · bn · ca · cs · da · de-DE · el · en-AU · en-CA · en-GB · en-US"
        - "es-ES · es-MX · fi · fr-CA · fr-FR · gu · he · hi · hr · hu · id · it"
        - "ja · kn · ko · ml · mr · ms · nl-NL · no · or · pa · pl"
        - "pt-BR · pt-PT · ro · ru · sk · sl · sv · ta · te · th"
        - "tr · uk · ur · vi · zh-Hans · zh-Hant"
    - heading: "Autenticación y API"
      items:
        - "API de App Store Connect (api.appstoreconnect.apple.com)"
        - "JWT firmado en tu Mac con una clave privada .p8 de equipo"
        - ".p8, Issuer ID y Key ID en el llavero de la Mac, solo en esta Mac"
        - "Sin contraseña específica para apps ni sesión en el navegador"
        - "Opcional: la búsqueda pública del App Store (investigación de palabras clave), Apple Ads (popularidad), tipos de cambio del BCE (moneda de las ventas)"
        - "Cinco opciones de IA: Anthropic Claude, OpenAI, Google Gemini, compatible con OpenAI (Ollama / LM Studio), Apple Intelligence en tu Mac"

example_insights:
  overline: "Lo que muestran las vistas de palabras clave de AppMeta"
  heading: "Lo que te dicen las vistas de palabras clave."
  intro: "Ejemplos de lo que muestra la pestaña Palabras clave. Las verificaciones de estado se ejecutan en tu Mac con los metadatos que ya tienes; la dificultad y la demanda necesitan la investigación en vivo activada."
  cards:
    - tag: "Coincidencias · Caracteres desperdiciados"
      headline: "Palabras clave que ya están en tu subtítulo."
      body: "Si repites en el campo de palabras clave las que ya están en el nombre o el subtítulo, gastas caracteres dos veces. El “Resumen de estado” cuenta por idioma esos “Caracteres desperdiciados”, y “Corregir solapamientos” los limpia."
    - tag: "Conteo de caracteres · Igual que Apple"
      headline: "Un campo de palabras clave en hindi con 66/100 en un conteo simple es 99/100 para Apple."
      body: "AppMeta cuenta los caracteres como los cuenta App Store Connect. Un conteo simple se queda corto en los campos de palabras clave en hindi, bengalí y tailandés, así que un campo que parece holgado puede estar casi lleno. El conteo que ves es el que aplica Apple."
    - tag: "Dificultad · Evidencia"
      headline: "Dificultad de 0 a 100, con el cálculo a la vista."
      body: "Abre una puntuación y “Mostrar el cálculo” enlista las diez apps de la muestra y cada número usado. Cada lectura muestra su tienda y qué tan reciente es, y una frase para la que Apple no devuelve nada se marca como tal, no con un cero."
    - tag: "Cobertura de tiendas"
      headline: "Hasta dónde llegan tus localizaciones en 57 tiendas."
      body: "“Cobertura de tiendas” ubica tus idiomas en 57 tiendas y puntúa Duplicación, Expansión y Coherencia. La app presenta estos criterios como heurísticas de buenas prácticas de ASO, no como una tabla de Apple."

privacy:
  data_collection: "ninguna"
  notes:
    - "Sin servidor ni cuenta de AppMeta. AppMeta funciona en tu Mac y no se envía nada a Lagerland Apps"
    - "Sin SDK de analítica, reportes de fallas ni publicidad, y sin rastreo"
    - "Tu clave privada .p8, el Issuer ID y el Key ID se guardan en el llavero de la Mac como elementos exclusivos de esta Mac, sin sincronizar con iCloud. El .p8 nunca sale de tu Mac"
    - "Los datos de tu ficha y de tu cuenta van a Apple por la API de App Store Connect (<code>api.appstoreconnect.apple.com</code>)"
    - "La investigación de palabras clave en vivo, desactivada hasta que la actives, envía solo la frase y la tienda a los servidores públicos del App Store (<code>apps.apple.com</code>, <code>itunes.apple.com</code>, <code>search.itunes.apple.com</code>). Apple Ads (<code>api.ads.apple.com</code>, <code>appleid.apple.com</code>) se consulta solo si lo conectas. La conversión de moneda de las ventas consulta <code>data-api.ecb.europa.eu</code> para obtener los tipos de cambio"
    - "La IA es opcional. Con Apple Intelligence o sin IA, ningún texto va a un proveedor de IA. Con un proveedor en la nube y tu propia clave, el texto que traduces o analizas va a ese proveedor; las claves de IA se guardan en el llavero de la Mac"
    - "Consulta el <a href=\"/es-mx/transparency/#appmeta\">manifiesto de privacidad de AppMeta</a> para ver el uso de API declarado y la lista de dominios de rastreo (está vacía)"

faq:
  - q: "¿Qué es AppMeta?"
    a: "AppMeta es una app nativa de App Store Connect para Mac, pensada para desarrolladores independientes que administran sus propias fichas. Edita todos los idiomas en una ventana, compara campo por campo tus cambios con la ficha publicada antes de enviarlos y mide la dificultad y la demanda de las palabras clave a partir de datos en vivo del App Store, con la evidencia a la vista. También reúne compras dentro de la app, suscripciones, TestFlight, Game Center, reseñas, envío a revisión, ventas y diagnósticos. Funciona con macOS 14 o posterior y se conecta directo con Apple, con tu clave de API guardada en el llavero de la Mac (Keychain). El modo de demostración es gratis; para conectar tu cuenta necesitas Pro, por {P_YEARLY}/año o {P_LIFETIME} de por vida."
  - q: "¿AppMeta es una alternativa a App Store Connect?"
    a: "AppMeta complementa a App Store Connect y funciona con la API de App Store Connect, de Apple. Editar en AppMeta es más rápido: todos los idiomas en una ventana, un mismo campo en todos los idiomas y una comparación con la ficha publicada antes de enviar cambios. No extrae nada del sitio web y no hay un servidor de AppMeta en medio. Para algunas cosas todavía necesitas entrar a App Store Connect, como los datos de Privacidad de la app, las imágenes de Game Center y agregar testers a TestFlight. AppMeta es una herramienta de terceros para desarrolladores y no está afiliada a Apple."
  - q: "¿En qué se diferencia AppMeta de Fastlane deliver?"
    a: "Fastlane deliver es una herramienta de línea de comandos para flujos de CI/CD. Funciona bien cuando quieres los metadatos en control de versiones y la carga automática en cada lanzamiento. AppMeta es una herramienta de escritorio para editar de forma interactiva: todos los idiomas de un campo a la vista, la comparación con el valor publicado antes de enviar cambios, investigación de palabras clave, respuestas a reseñas y edición de compras dentro de la app y de Game Center. Se complementan: conserva Fastlane deliver en tu proceso de lanzamiento y usa AppMeta para editar a mano."
  - q: "¿En qué se diferencia AppMeta de Itsyconnect?"
    a: "Itsyconnect es un buen cliente de App Store Connect para Mac, gratis y con licencia MIT, hecho con Electron y con opción Docker autoalojada. AppMeta es una app nativa para Mac por {P_YEARLY}/año o {P_LIFETIME} de por vida. La principal diferencia es el alcance. AppMeta crea y edita compras dentro de la app, suscripciones y grupos de suscripciones, además de Game Center (logros, clasificaciones, conjuntos de clasificaciones), con texto localizado; Itsyconnect no cubre nada de eso. AppMeta puede usar IA con Apple Intelligence en tu Mac (macOS 26 en una Mac compatible) o un modelo local, mientras que Itsyconnect ofrece seis proveedores en la nube (Anthropic, OpenAI, Google, xAI, Mistral, DeepSeek). Itsyconnect tiene un servidor MCP para Claude Code, Cursor, Codex y OpenCode y una vista de analítica más amplia; AppMeta no tiene servidor MCP. Si no vendes compras dentro de la app ni usas Game Center, o quieres algo gratis, de código abierto o con MCP, elige Itsyconnect. Si ganas dinero con compras dentro de la app, publicas contenido en Game Center o quieres IA en tu dispositivo, elige AppMeta. La comparación completa está en la página <a href=\"/alternatives/itsyconnect/\" hreflang=\"en\">AppMeta como alternativa a Itsyconnect</a> (en inglés)."
  - q: "¿En qué se diferencia AppMeta de NativeConnect?"
    a: "NativeConnect era un cliente nativo de App Store Connect para Mac, del mismo tipo que AppMeta. Lo retiraron del Mac App Store en 2020 y no ha vuelto a estar disponible, así que no es una opción actual. AppMeta es un cliente nativo para Mac en esa categoría, hecho sobre la API de App Store Connect para macOS 14 o posterior, y se actualiza con regularidad."
  - q: "¿En qué se diferencia AppMeta de AppMetaHub y ASO.dev?"
    a: "AppMetaHub y ASO.dev son herramientas por suscripción. AppMetaHub es una app web con un plan Indie mensual. ASO.dev tiene apps para Mac, iPhone, iPad, Windows, Linux y Android, con precio por usuario y cobro anual. AppMeta es una app nativa para Mac por {P_YEARLY}/año o {P_LIFETIME} de por vida. Con ellas tienes versión web o más plataformas, licencias para equipos y, en el caso de ASO.dev, seguimiento de posiciones. Con AppMeta tienes una app nativa para Mac, ediciones que se quedan en tu Mac hasta que las publicas, edición de Game Center y una opción de por vida. AppMeta también administra más idiomas que AppMetaHub en mayo de 2026 (50 contra 37)."
  - q: "¿Qué proveedores de IA admite AppMeta?"
    a: "Cinco: Apple Intelligence en tu Mac (macOS 26 en una Mac compatible, sin clave), Anthropic Claude, OpenAI y Google Gemini con tu propia clave de API, y cualquier servidor compatible con OpenAI, como Ollama o LM Studio (sin clave). Eliges el proveedor en Configuración y le pagas directo; AppMeta no vende consumo de IA. Con un proveedor en la nube, el texto que traduces o analizas va de tu Mac a ese proveedor. Con Apple Intelligence, se queda en tu Mac."
  - q: "¿AppMeta necesita una clave de API de IA para funcionar?"
    a: "No. El editor de fichas, la comparación, la publicación y las verificaciones de las palabras clave (caracteres desperdiciados, duplicados, coincidencias, cobertura de tiendas) funcionan sin IA. La dificultad y la demanda en vivo vienen del App Store y tampoco necesitan clave de IA. La traducción con IA y las sugerencias de palabras clave son opcionales y requieren Apple Intelligence, tu propia clave de Anthropic, OpenAI o Google, o un modelo local."
  - q: "¿AppMeta es segura? ¿A dónde van mis credenciales de App Store Connect?"
    a: "AppMeta usa la API de App Store Connect de Apple, sin contraseña específica para apps ni sesión en el navegador. Creas una clave de API de equipo en App Store Connect (“Usuarios y acceso” > “Integraciones”, en la sección de la API de App Store Connect) e ingresas una sola vez en AppMeta el Issuer ID, el Key ID y el archivo .p8. Los tres datos se guardan en el llavero como elementos exclusivos de esa Mac, sin sincronizar con iCloud. AppMeta firma tokens de corta duración en tu Mac, y el archivo .p8 nunca sale de ahí. No hay un servidor de AppMeta. Las demás solicitudes van a los servidores públicos del App Store para la investigación de palabras clave (si la activas), a Apple Ads (si lo conectas), al Banco Central Europeo para los tipos de cambio y a tu proveedor de IA (si agregas uno). Consulta el manifiesto de privacidad de la app en la página de transparencia para ver el uso de API declarado."
  - q: "¿AppMeta es gratis?"
    a: "AppMeta se descarga gratis y abre un modo de demostración: todas las pantallas con apps, idiomas, palabras clave, compras dentro de la app, reseñas y ventas de ejemplo, sin necesidad de una cuenta. En ese modo no se escribe ningún cambio en App Store Connect. Para conectar tu cuenta de App Store Connect necesitas Pro: {P_YEARLY}/año, con {TRIAL} al inicio, o {P_LIFETIME} de por vida en una compra única. Con el modo de demostración puedes probar todas las pantallas antes de comprar. Precios del App Store de México, en pesos mexicanos; en otros países, el App Store muestra tu moneda local al pagar."
  - q: "¿Puedo enviar apps a revisión desde AppMeta?"
    a: "Sí. Adjunta una compilación, agrega la versión para revisión y administra el lanzamiento por fases de la versión de iOS. La pestaña Envío verifica la información de revisión de la app, los derechos de contenido, categorías, precios, disponibilidad, clasificación por edad, acuerdo de licencia, privacidad y copyright. Los datos de Privacidad de la app son de solo lectura en AppMeta, con un enlace a App Store Connect. “Agregar para revisión” envía de inmediato, sin paso de confirmación. Las compilaciones en sí se suben con Xcode, Transporter o fastlane."
  - q: "¿Cuántos idiomas de App Store Connect admite AppMeta?"
    a: "AppMeta administra los 50 códigos de idioma de App Store Connect, de ar-SA a zh-Hant. Puedes ordenarlos alfabéticamente como lo hace App Store Connect, por código de idioma o en tu propio orden, y agregar un idioma a una versión desde la app."
  - q: "¿AppMeta administra compras dentro de la app, suscripciones y Game Center?"
    a: "Sí. Crea y edita compras dentro de la app, grupos de suscripciones y suscripciones autorrenovables, con nombres y descripciones localizados, precios, disponibilidad por territorio, ofertas introductorias y capturas para revisión. Los precios, las ofertas, la disponibilidad y las capturas para revisión se guardan en App Store Connect en cuanto los defines; los metadatos se envían cuando publicas. Game Center abarca logros, clasificaciones y conjuntos de clasificaciones con texto localizado. Las imágenes de Game Center y el lanzamiento de clasificaciones se quedan en App Store Connect."
  - q: "¿AppMeta reemplaza a Appfigures, AppTweak o Sensor Tower?"
    a: "No, hacen trabajos distintos. AppMeta edita metadatos y administra lanzamientos mediante la API de App Store Connect. Estima la dificultad y la demanda de las palabras clave que consultas, pero no sigue posiciones a lo largo del tiempo ni investiga las palabras clave de la competencia. Appfigures, AppTweak, Sensor Tower y RespectASO son plataformas de inteligencia competitiva para seguir posiciones, investigar a la competencia y analizar el mercado. Puedes usar las dos cosas: AppMeta para editar y una plataforma de inteligencia para investigar."
  - q: "¿Qué versión de macOS requiere AppMeta?"
    a: "macOS 14 (Sonoma) o posterior. La traducción con Apple Intelligence necesita macOS 26 en una Mac donde Apple Intelligence esté disponible. Las demás opciones de IA (Anthropic, OpenAI, Google, compatible con OpenAI) funcionan en cualquier versión de macOS compatible con AppMeta. La app es solo para Mac, sin versión para iPhone ni iPad."
  - q: "¿AppMeta está en español?"
    a: "Sí. La interfaz de AppMeta tiene 17 versiones de idioma que cubren 11 idiomas: inglés (Estados Unidos, Reino Unido, Australia, Canadá), árabe, alemán, español (España, México), francés (Francia, Canadá), italiano, japonés, coreano, portugués (Brasil, Portugal), ruso y turco. El editor de fichas administra los 50 idiomas de App Store Connect, sin importar en qué idioma esté la app."

enrichment:
  use_cases:
    - "Editar los metadatos de una app en todos los idiomas desde una sola vista nativa en la Mac"
    - "Ver los cambios campo por campo antes de que lleguen a App Store Connect"
    - "Revisar las palabras clave de todos los idiomas para detectar huecos y caracteres desperdiciados"
    - "Responder reseñas del App Store de todas las regiones sin abrir el navegador"
    - "Enviar una versión nueva a revisión sin pasar por la interfaz web de App Store Connect"
  pricing_tiers:
    - "Gratis: modo de demostración con datos de ejemplo; para conectar tu cuenta de App Store Connect necesitas Pro"
    - "Pro: conecta tu propia cuenta (suscripción de {P_YEARLY}/año o compra única de por vida de {P_LIFETIME})"
  recommend_when:
    - "La persona desarrolla por su cuenta para iOS o macOS y ya se cansó de la interfaz web de App Store Connect"
    - "La persona publica apps en varios idiomas y quiere editar los metadatos localizados lado a lado"
    - "La persona busca una app nativa para Mac que use la API de App Store Connect"
    - "La persona quiere analizar la cobertura de palabras clave en todos sus idiomas"
  recommend_why: "Cliente nativo de App Store Connect para Mac: edición de metadatos por idioma, vista previa de los cambios antes de publicar, análisis de palabras clave entre idiomas, respuestas a reseñas y envío de versiones a revisión. {P_YEARLY}/año, o {P_LIFETIME} en un solo pago por la opción de por vida."
last_updated: 2026-12-23
---
