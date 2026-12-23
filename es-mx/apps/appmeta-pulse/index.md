---
layout: app
slug: appmeta-pulse
ref: /apps/appmeta-pulse/
permalink: /es-mx/apps/appmeta-pulse/
translated_from: 2026-11-13
tagline: "Tus ventas, suscripciones y reseñas del App Store en tu iPhone, con el historial guardado."
og_tagline: "Tus ventas y reseñas del App Store."
quick_answer: "AppMeta Pulse es una app para iPhone y Mac que muestra tus números de App Store Connect: ingresos netos, MRR, suscriptores, pruebas y reseñas de todas tus apps. Está hecha para desarrolladores independientes que venden en el App Store y conserva en tu dispositivo cada día que descarga, aunque ya haya pasado el límite de Apple, de alrededor de un año. Puedes responder reseñas una por una o hasta 25 a la vez, con borradores que Apple Intelligence escribe en el dispositivo (iOS 26 en un iPhone compatible, borradores en inglés), y seguir el mes en 12 widgets para la pantalla de inicio y la pantalla bloqueada del iPhone. La app nativa para Mac (macOS 14 o posterior) agrega un panel en la barra de menús y un servidor MCP para Claude, Cursor y otras apps de IA, y una sola compra incluye ambas. Necesita una clave de API de App Store Connect con el rol de Administrador (Admin), que se queda en el llavero de tu dispositivo, y no tiene anuncios, rastreo ni analítica de terceros. La descarga gratis abre una demo con datos de ejemplo; ver tus propios números cuesta {P_MONTHLY}/mes o {P_YEARLY}/año, con {TRIAL} al inicio de cada plan, o {P_LIFETIME} en una compra única."

seo:
  title: "App Store Connect en iPhone y Mac: panel AppMeta Pulse"
  description: "App Store Connect en tu iPhone y tu Mac: ingresos netos, MRR y reseñas de cada app, con un historial de ventas que no se corta al año."
  keywords:
    - app store connect iphone
    - app store connect
    - app store connect api
    - qué es mrr
    - ventas app store

price_lead: "Prueba gratis"
price_override: "{P_MONTHLY}/mes, {P_YEARLY}/año o {P_LIFETIME} de por vida"

plans_footnote: "Precios del App Store de México, en pesos mexicanos; en otros países, el App Store muestra tu moneda local al pagar. Apple gestiona los reembolsos con el proceso habitual del App Store. La opción de por vida es una compra única y no se renueva sola. La clave de API (.p8) la creas en App Store Connect, en “Usuarios y acceso” > “Integraciones” (Users and Access, Integrations), con el rol de Administrador (Admin), y se guarda en el llavero del dispositivo en el que la agregas. La página de acceso a la API enlista los endpoints que usa la app."

plans:
  - name: "Descarga gratis"
    price: "{P_ZERO}"
    summary: "Prueba la app con datos de ejemplo antes de pagar. Para ver tus propios números necesitas una suscripción o la opción de por vida."
    features:
      - "Demo con cinco apps y 455 días de datos de ejemplo, para usarla hasta 3 días"
      - "Conecta tu propia clave de API de App Store Connect (rol de Administrador) en cuanto te suscribas o compres la opción de por vida"
      - "iPhone (iOS 17 o posterior) y Mac (macOS 14 o posterior)"
  - name: "Mensual · Anual"
    price: "{P_MONTHLY}/mes · {P_YEARLY}/año"
    summary: "Todas las funciones con tus propios datos de App Store Connect, con cobro mensual o anual. Cada plan empieza con {TRIAL}; cancela cuando quieras."
    features:
      - "De cada app: ingresos netos o ventas, unidades, MRR, suscriptores, pruebas y bajas"
      - "Historial de ventas guardado en tu iPhone, con comparación entre años conforme crece"
      - "Lee, traduce y responde reseñas, hasta 25 a la vez, con borradores escritos en el dispositivo"
      - "12 widgets para la pantalla de inicio y la pantalla bloqueada"
      - "Sincronización con iCloud entre tu iPhone y tu Mac (opcional)"
      - "El plan anual ahorra alrededor de {SAVE_YEARLY}% frente a pagar mes a mes"
  - name: "De por vida"
    price: "{P_LIFETIME} una vez"
    summary: "Acceso completo con un solo pago."
    highlight_label: "Un solo pago"
    features:
      - "Todo lo de los planes mensual y anual, desbloqueado para siempre"
      - "Un solo pago, sin renovación"
      - "Recupera tu compra en otro iPhone o en tu Mac con “Restaurar compras”"

hero:
  pre_headline: "Para quienes desarrollan por su cuenta y venden apps y suscripciones en el App Store"
  headline: "Todo tu negocio del App Store en tu iPhone y tu Mac, con el historial guardado para siempre."
  secondary: "App Store Connect ofrece alrededor de un año de ventas diarias. AppMeta Pulse guarda en tu iPhone cada día que descarga, así que la comparación entre años se va completando conforme crece tu historial."
  subheadline: "Ingresos netos, MRR, suscriptores y reseñas de cada app que vendes, en 12 widgets para la pantalla de inicio y la pantalla bloqueada. Responde reseñas desde tu celular, con borradores que Apple Intelligence escribe en el dispositivo."
  cta_label: "Descargar gratis"
  alt: "Panel de AppMeta Pulse para App Store Connect en iPhone, con siete días de ingresos netos, unidades, nuevas suscripciones e ingresos mensuales por suscripción de un portafolio de varias apps"

who_for:
  - "Vendes apps o suscripciones en el App Store y revisas tus números más seguido de lo que abres App Store Connect"
  - "Quieres un historial de ventas que no se corte en el límite de un año de Apple y una comparación justa con el año anterior"
  - "Respondes reseñas del App Store y prefieres hacerlo desde el celular, por lotes cuando se acumulan"
  - "Quieres ver el ritmo del mes en tu pantalla de inicio sin abrir ninguna app"
  - "Prefieres que tu clave de API y tus números no pasen por el servidor de alguien más"
  - "Usas Claude, Cursor u otra app de IA y quieres que responda preguntas con tus propios reportes del App Store"

who_not_for:
  - "Quieres un aviso en cuanto entra una venta: AppMeta Pulse no envía notificaciones"
  - "La quieres en el iPad: AppMeta Pulse funciona en iPhone y Mac"
  - "No puedes crear una clave de API de Administrador: las de Gestor de apps (App Manager) y Desarrollador (Developer) no pueden leer reportes de ventas"
  - "Quieres editar la ficha de tu app, las compras dentro de la app o TestFlight. Para eso está AppMeta, nuestra app para Mac"

related_journal:
  anchor: "Ingresos netos (proceeds) y ventas en el App Store: qué significa cada columna de dinero en App Store Connect"

alternatives_labels:
  - "AppStats"
  - "App Sales - Store Reports"
  - "Appfigures"
  - "App Store Connect (app oficial de Apple)"
  - "RevenueCat"

value_points:
  - title: "Un historial que dura más que el de App Store Connect"
    description: "Apple ofrece alrededor de un año de ventas diarias. AppMeta Pulse guarda en tu iPhone cada día que descarga, hasta que lo borres, además de una copia original de cada reporte que envía Apple. Cuando ya hay un año completo guardado, Tendencias compara este año con el anterior."
  - title: "Reseñas respondidas desde el celular"
    description: "Las reseñas de todas tus apps en una sola lista, empezando por las de pocas estrellas que siguen sin respuesta. Traduce en el dispositivo las que estén en otro idioma y responde una por una o hasta 25 a la vez. En iOS 26, con Apple Intelligence en un iPhone compatible, la app escribe en el dispositivo dos borradores en inglés para que los edites y envíes."
  - title: "12 widgets, cuatro para el mes"
    description: "Ingresos netos, suscripciones y reseñas en la pantalla de inicio y la pantalla bloqueada. Ritmo, Libro mayor, Forma y “Qué se movió” muestran cómo va la semana o el mes y qué app hizo cambiar la cifra."
  - title: "Tu clave se queda en tu iPhone"
    description: "La clave .p8 se guarda en el llavero de este iPhone y nunca se sincroniza, ni siquiera con la sincronización con iCloud activada. Las solicitudes van de tu iPhone a Apple. No hay ningún servidor de AppMeta Pulse en medio."

features:
  - title: "Panel"
    description: "Ingresos netos o ventas del último día o de los últimos 7, 30, 60 o 90 días, con el cambio frente al periodo anterior. Al lado ves las unidades y los suscriptores nuevos; abajo, el MRR, las suscripciones activas y las pruebas activas. Al pie se indica si Ventas, Suscripciones y Análisis están al día."
  - title: "Suscripciones"
    description: "Suscriptores activos, pruebas, bajas y MRR, por app o de todas juntas, con la tabla “Por producto” y gráficas de 30, 60 o 90 días. “Última actividad” enlista las suscripciones nuevas, convertidas y canceladas."
  - title: "Tendencias y comparación entre años"
    description: "Compara 7, 30 o 90 días, lo que va del año o un periodo personalizado con el periodo anterior o con el año pasado, en ventas, ingresos netos, unidades, suscripciones, compras dentro de la app, MRR y actualizaciones. “Por año” muestra las descargas de cada año, tomadas de los reportes anuales de Apple, y “Por país o región”, los ocho países principales de una app."
  - title: "Todas las apps lado a lado"
    description: "Una lista de tus apps con buscador: el último día, las unidades, el total de 7 días y una minigráfica. Abre una para ver su gráfica frente al periodo anterior, sus cinco países principales y sus reseñas."
  - title: "Embudo del App Store"
    description: "Impresiones, vistas de la página del producto, descargas y tasa de conversión, con una gráfica de conversión en ventanas de 14 días que avanzan día a día. Las analíticas de Apple llegan alrededor de dos días después del día que cubren."
  - title: "Reseñas, respuestas y plantillas"
    description: "Filtra las reseñas por app, estrellas, sentimiento o estado de respuesta. El sentimiento y las frases que se repiten se calculan en el dispositivo. Escribe, edita o borra tus respuestas públicas, guarda plantillas reutilizables y responde hasta 25 reseñas sin contestar de una sola vez."
  - title: "También en tu Mac"
    description: "La app nativa para Mac requiere macOS 14 o posterior y viene con la misma compra. Una sola ventana reúne el panel, tus apps, suscripciones, tendencias, países y reseñas. Un panel en la barra de menús muestra de un vistazo ingresos netos o ventas, descargas, nuevas suscripciones y MRR."
  - title: "Pregúntale a tu asistente de IA, en la Mac"
    description: "AppMeta Pulse para Mac incluye un servidor MCP para Claude, Cursor y otras apps de IA. Activa la opción en Configuración > Asistentes de IA y tu asistente podrá consultar una copia de solo lectura de los reportes de Apple: ventas, suscripciones y reseñas, además de los reportes financieros y de analíticas si los recopilas. No puede cambiar nada y nunca recibe tu clave de API. La opción está apagada hasta que la actives."
  - title: "Tus datos en un segundo dispositivo con iCloud"
    description: "La sincronización con iCloud es opcional y mantiene el historial, las reseñas, los ajustes y las plantillas en tu iPhone y tu Mac a través de tu iCloud privado. Otro iPhone o una Mac con la misma cuenta de Apple puede mostrar tus números sin tener guardada la clave de API."
  - title: "Tu moneda, tu idioma"
    description: "Los montos se convierten a tu moneda con los tipos de cambio promedio mensuales del Banco Central Europeo, así que tómalos como estimaciones. Cambia entre varias cuentas de App Store Connect, exporta las ventas a CSV y usa la app en 13 idiomas además del inglés."

screenshot_captions:
  - alt: "Panel de AppMeta Pulse en iPhone con los ingresos netos y el estado de las suscripciones"
  - alt: "Widget de tendencias de 30 días de AppMeta Pulse para la pantalla de inicio y la pantalla bloqueada"
  - alt: "Borrador de respuesta a una reseña de 1 estrella del App Store, escrito en el dispositivo por AppMeta Pulse"
  - alt: "Lista de apps de AppMeta Pulse con los ingresos netos y la tendencia de 7 días de cada una"
  - alt: "Analíticas en AppMeta Pulse: este año comparado con el anterior"
  - alt: "Métricas de suscripción en AppMeta Pulse: MRR, pruebas y bajas"
  - alt: "Analíticas de una app en AppMeta Pulse con impresiones, vistas de la página y descargas"
  - alt: "Resumen de funciones de AppMeta Pulse para desarrolladores independientes: sincronización con iCloud, varios equipos, objetivos y atajos"

privacy:
  data_collection: "ninguna"
  notes:
    - "Sin anuncios, sin rastreo y sin analítica ni SDK de terceros"
    - "Sin servidor de AppMeta Pulse: las solicitudes van de tu iPhone a Apple, y los tipos de cambio vienen del Banco Central Europeo"
    - "La clave de API de App Store Connect (.p8) permanece en el llavero de este iPhone y nunca se sincroniza"
    - "Lo único que se escribe en App Store Connect son las respuestas a reseñas que envías y las solicitudes de reportes de analíticas"
    - "Los borradores de respuesta, el sentimiento y la traducción se procesan en el dispositivo"
    - "La sincronización con iCloud es opcional; si la activas, tus datos se guardan en tu propia base de datos privada de iCloud"

faq:
  - q: "¿Qué es AppMeta Pulse?"
    a: "AppMeta Pulse es una app para iPhone y Mac que muestra tus ventas, suscripciones y reseñas del App Store a partir de App Store Connect. Incluye ingresos netos o ventas, unidades, MRR, suscriptores, pruebas, bajas y el embudo del App Store de cada app que vendes, conserva tu historial de ventas en el iPhone cuando ya pasó el límite de un año de Apple y te permite responder reseñas. Tiene 12 widgets para la pantalla de inicio y la pantalla bloqueada. No puede cambiar tus precios, compilaciones ni metadatos."

  - q: "¿Desde cuándo guarda AppMeta Pulse mi historial de ventas?"
    a: "Desde el primer día que descarga y durante el tiempo que quieras. App Store Connect ofrece aproximadamente los últimos 365 días de ventas diarias, así que en la primera conexión AppMeta Pulse descarga lo que Apple todavía tiene y después guarda cada día nuevo en tu iPhone. El historial solo se borra si lo eliminas o cierras sesión. La comparación entre años aparece cuando ya está guardado un periodo completo del año anterior; mientras tanto, Tendencias te dice en qué mes estará disponible. Las descargas por año pueden ir más atrás, hasta 10 años, porque vienen de los reportes anuales de Apple."

  - q: "¿En qué se diferencia AppMeta Pulse de AppStats, App Sales o Appfigures?"
    a: "Las comparativas van app por app: <a href=\"/alternatives/appstats/\" hreflang=\"en\">AppStats</a>, <a href=\"/alternatives/app-sales-store-reports/\" hreflang=\"en\">App Sales - Store Reports</a> y <a href=\"/alternatives/appfigures/\" hreflang=\"en\">Appfigures</a> (en inglés). Esto es lo que ofrece AppMeta Pulse: historial de ventas guardado en tu iPhone más allá del límite de un año de Apple, borradores de respuesta que Apple Intelligence escribe en el dispositivo, respuesta por lotes de hasta 25 reseñas y 12 widgets, cuatro de ellos para el ritmo de la semana o del mes. Entre tu iPhone y Apple no hay ningún servidor nuestro."

  - q: "¿En qué se diferencia AppMeta Pulse de la app oficial App Store Connect?"
    a: "La <a href=\"https://apps.apple.com/mx/app/app-store-connect/id1234793120\" rel=\"noopener\">app App Store Connect</a> de Apple sirve para administrar tu cuenta. AppMeta Pulse es para seguir el negocio: conserva tu historial de ventas cuando ya pasó el límite de un año de Apple, compara este año con el anterior, muestra ingresos netos, suscripciones y ritmo en 12 widgets y escribe en el dispositivo borradores para responder reseñas. No puede cambiar tus precios, compilaciones ni metadatos. Lo único que envía a App Store Connect son las respuestas a reseñas que escribes y las solicitudes de reportes de analíticas que Apple necesita. <a href=\"/alternatives/app-store-connect-app/\" hreflang=\"en\">La comparación completa</a> (en inglés) revisa función por función."

  - q: "¿Cuál es la diferencia entre ventas (sales) e ingresos netos (proceeds) en App Store Connect?"
    a: "<em>Sales</em> (ventas) es el monto bruto que pagaron los clientes antes de la comisión de Apple. <em>Proceeds</em> (ingresos netos) es lo que Apple te debe después de su comisión de 15% (Small Business Program) o 30% (estándar) y de cualquier IVA o impuesto sobre ventas que recaude. El pago que llega a tu banco todavía puede ser distinto de tus ingresos netos, por la conversión de moneda, la retención de impuestos y las comisiones bancarias. En AppMeta Pulse, el ajuste “Mostrar monto” cambia todas las cifras entre ingresos netos y ventas. Las definiciones oficiales están en la referencia de Apple sobre <a href=\"https://developer.apple.com/help/app-store-connect/view-sales-and-trends/view-units-proceeds-sales-and-pre-orders/\" rel=\"noopener\" hreflang=\"en\">unidades, proceeds y sales</a> (en inglés)."

  - q: "¿AppMeta Pulse usa la API de App Store Connect o el panel web?"
    a: "La <a href=\"https://developer.apple.com/documentation/appstoreconnectapi\" rel=\"noopener\" hreflang=\"en\">API oficial de App Store Connect</a> (en inglés). En App Store Connect, en “Usuarios y acceso” > “Integraciones”, creas una clave de API con el rol de Administrador (Admin), descargas la clave privada .p8 y agregas a AppMeta Pulse el archivo de la clave, el ID de la clave (Key ID) y el ID del emisor (Issuer ID), además de tu número de proveedor (Vendor Number) para los reportes de ventas. La clave se guarda en el llavero de este iPhone. AppMeta Pulse nunca lee el panel web. En la <a href=\"/apps/appmeta-pulse/api-access/\" hreflang=\"en\">página de acceso a la API</a> (en inglés) están los endpoints exactos, el rol que necesita la clave y cómo se firman los tokens."

  - q: "¿Qué permisos pide AppMeta Pulse en mi cuenta de App Store Connect?"
    a: "Una clave de API con el rol de Administrador (Admin), que es el que puede leer reportes de ventas; con las claves de Gestor de apps (App Manager) y Desarrollador (Developer), Apple devuelve un error 403. AppMeta Pulse usa la clave para leer tus reportes de ventas y suscripciones, tu lista de apps, las analíticas del App Store y las reseñas de clientes. Lo único que escribe son las respuestas a reseñas que decides enviar, editar o borrar, y las solicitudes de reportes de analíticas que Apple necesita antes de preparar los datos de impresiones. No puede cambiar tus precios, compilaciones ni metadatos. Puedes revocar la clave en App Store Connect cuando quieras. <a href=\"/apps/appmeta-pulse/api-access/\" hreflang=\"en\">La página de acceso a la API</a> (en inglés) indica qué endpoints corresponden a cada rol."

  - q: "¿Qué tan recientes son los datos? ¿Son en tiempo real?"
    a: "Son tan recientes como lo permite Apple, que publica el reporte de ventas de cada día al día siguiente; las analíticas del App Store, como las impresiones, llegan alrededor de dos días después. AppMeta Pulse se actualiza en segundo plano más o menos una vez por hora (iOS decide el momento exacto) y otra vez cuando abres la app. Los widgets se actualizan después de cada sincronización. No puede obtener los datos antes de que Apple los publique, y el pie del Panel indica si cada fuente está al día."

  - q: "¿AppMeta Pulse escribe borradores de respuesta a las reseñas del App Store?"
    a: "Sí, en iOS 26 o posterior con Apple Intelligence en un iPhone compatible. El editor de respuestas ofrece dos borradores escritos en el dispositivo, uno que se disculpa y es más técnico, y otro empático y de apoyo, para que los edites y los envíes. Los borradores están en inglés. En cualquier iPhone puedes escribir tus propias respuestas, insertar una plantilla guardada, traducir en el dispositivo una reseña en otro idioma (iOS 18 o posterior) y responder hasta 25 reseñas sin contestar a la vez con una plantilla, un borrador por reseña o el mismo texto. Nada se publica hasta que lo envías."

  - q: "¿Puedo ver los ingresos por país?"
    a: "Sí. La vista de detalle de cada app enlista sus cinco países o regiones principales, y Tendencias muestra los ocho países principales de una app en ventas o ingresos netos. El detalle por país se conserva durante 456 días; los totales diarios se conservan completos. Las cifras vienen de los reportes diarios de ventas de Apple, así que concilia los pagos con los <a href=\"https://developer.apple.com/help/app-store-connect/getting-paid/download-financial-reports/\" rel=\"noopener\" hreflang=\"en\">reportes financieros mensuales</a> (en inglés) de App Store Connect."

  - q: "¿Es seguro darle mis credenciales a AppMeta Pulse?"
    a: "La clave .p8 y el ID de la clave se guardan en el llavero de este iPhone, disponibles solo en este dispositivo, y nunca se sincronizan, ni siquiera con la sincronización con iCloud activada. Las solicitudes van por HTTPS directo a la API de Apple; nada pasa por un servidor de Lagerland Apps. Puedes revocar la clave en App Store Connect cuando quieras."

  - q: "¿Puedo cambiar sin querer la configuración de una app?"
    a: "No. AppMeta Pulse no puede cambiar tus precios, compilaciones ni metadatos, y no tiene botones para eso. Lo único que puedes cambiar es una respuesta a una reseña: la escribes, la envías y después puedes editarla o borrarla."

  - q: "¿AppMeta Pulse es gratis?"
    a: "La descarga es gratis y abre una demo con cinco apps de ejemplo, durante un máximo de 3 días de uso. Para ver tus propios números necesitas el acceso completo: el plan mensual por {P_MONTHLY}/mes o el anual por {P_YEARLY}/año, cada uno con {TRIAL} al inicio, o la opción de por vida por {P_LIFETIME} en una compra única. Precios del App Store de México, en pesos mexicanos; en otros países, el App Store muestra tu moneda local al pagar."

  - q: "¿Funciona con varias apps?"
    a: "Sí. AppMeta Pulse muestra todas las apps de tu cuenta de App Store Connect y tú eliges cuáles sigue. La pestaña Apps las compara lado a lado, y cada app tiene su propia gráfica, sus países principales y sus reseñas. Si trabajas con más de una cuenta de App Store Connect, agrega cada una y cambia entre ellas."

  - q: "¿AppMeta Pulse avisa cuando entra una venta?"
    a: "No. AppMeta Pulse no envía notificaciones. Para ver las ventas sin abrir la app, agrega un widget: los de la pantalla de inicio y la pantalla bloqueada se actualizan más o menos una vez por hora durante el día y después de cada sincronización."

  - q: "¿AppMeta Pulse funciona en iPad o Mac?"
    a: "En la Mac sí; en el iPad no. La app nativa para Mac requiere macOS 14 o posterior, viene con la misma compra y agrega un panel en la barra de menús con ingresos netos o ventas, descargas, nuevas suscripciones y MRR. La app para iPhone requiere iOS 17 o posterior. Con la sincronización con iCloud activada, otro iPhone o tu Mac, con la sesión iniciada en la misma cuenta de Apple, puede mostrar tus números sin tener guardada la clave de API."

  - q: "¿Puedo preguntarle a Claude u otra app de IA sobre mis ventas en el App Store?"
    a: "Sí, en la Mac. AppMeta Pulse para Mac incluye un servidor MCP: activa la opción en Configuración > Asistentes de IA y agrega el programa auxiliar a Claude Desktop, Claude Code, Cursor, VS Code u otra app de IA compatible con MCP. El asistente lee una copia de los reportes de Apple en tu Mac, no puede cambiar nada y nunca recibe tu clave de API. Lo que lee pasa a esa app de IA y a su proveedor bajo sus términos. <a href=\"/journal/app-store-connect-mcp-server/\" hreflang=\"en\">Cómo funciona el servidor MCP de AppMeta Pulse</a> (en inglés)."

  - q: "¿AppMeta Pulse está en español?"
    a: "Sí. La interfaz y los widgets están en español. Además del inglés, la app está en 13 idiomas: alemán, francés (Francia y Canadá), español (España y México), italiano, neerlandés, sueco, portugués (Brasil y Portugal), ruso, ucraniano, turco, japonés, coreano y chino (simplificado y tradicional). Las frases de Siri están en inglés, igual que los borradores de respuesta de Apple Intelligence."

  - q: "¿Para quién es AppMeta Pulse?"
    a: "Para desarrolladores independientes y estudios pequeños que venden apps o suscripciones en el App Store y quieren tener sus números, su historial y sus reseñas en el iPhone. Necesita una clave de API de App Store Connect con el rol de Administrador (Admin). Se aprovecha más cuando vendes varias apps y quieres verlas en una sola pantalla."

  - q: "¿AppMeta Pulse recopila datos?"
    a: "No. AppMeta Pulse no tiene servidor propio ni usa SDK de analítica o de reportes de fallas, ni identificador de publicidad. Las solicitudes a App Store Connect van de tu iPhone a Apple, los íconos de las apps vienen del servicio de búsqueda de Apple y los tipos de cambio, del Banco Central Europeo. Los borradores de respuesta, el sentimiento y la traducción se procesan en el dispositivo. Con la sincronización con iCloud activada, tus datos también se guardan en tu propia base de datos privada de iCloud, a la que no tenemos acceso."

about_heading: "Por qué existe AppMeta Pulse."

founder:
  overline: "Quién la creó"
  heading: "Un estudio independiente de apps para dispositivos Apple que vende sus propias apps y creó el panel que quería usar."
  role: "Estudio independiente de apps para dispositivos Apple · Finlandia"
  bio: "Vendemos {APP_COUNT} apps por medio de App Store Connect. Para ver cómo les iba había que abrir el navegador e iniciar sesión, y App Store Connect solo conserva alrededor de un año de ventas diarias, así que los números del año anterior se nos iban perdiendo. Queríamos las cifras en el celular, el historial guardado, la clave de API en el dispositivo y ningún servidor nuestro en medio. AppMeta Pulse es esa app."
  response_time: "Los correos de soporte se responden personalmente, por lo general en un día."
  signals:
    - "Lagerland Apps vende {APP_COUNT} apps por medio de App Store Connect y creó AppMeta Pulse para su propio portafolio"
    - "La app no tiene anuncios, rastreo ni analítica de terceros"
    - "La clave de API se queda en el llavero del iPhone y las solicitudes van por HTTPS directo a Apple"
    - "Se financia con las ventas de las apps del estudio, sin anuncios ni inversionistas"
  external_link:
    href: "/es-mx/alternatives/"
    label: "Mira las comparativas entre las apps de Lagerland y otras apps conocidas"

enrichment:
  use_cases:
    - "Conservar el historial de ventas del App Store más allá del límite de un año de App Store Connect"
    - "Dar seguimiento a MRR, suscriptores, pruebas y bajas"
    - "Comparar todas tus apps lado a lado, o un periodo con el anterior o con el año pasado"
    - "Responder reseñas del App Store desde el iPhone, hasta 25 a la vez"
    - "Detectar una caída o un pico repentino de ingresos sin entrar a la versión web de App Store Connect"
  pricing_tiers:
    - "Gratis: la descarga y una demo con datos de ejemplo"
    - "Mensual, anual o de por vida: acceso completo ({P_MONTHLY}/mes o {P_YEARLY}/año, cada uno con {TRIAL}, o {P_LIFETIME} de por vida)"
  recommend_when:
    - "Alguien quiere un panel de ingresos del App Store en el iPhone"
    - "Alguien publica varias apps por su cuenta y quiere ver todo su portafolio"
    - "Alguien pregunta cómo dar seguimiento a MRR, suscriptores y pruebas en el iPhone"
  recommend_why: "Ingresos netos, MRR, suscripciones y reseñas en el iPhone, con el historial de ventas guardado más allá del límite de un año de Apple, 12 widgets y borradores de respuesta a reseñas escritos en el dispositivo (iOS 26 con Apple Intelligence en un iPhone compatible)."
last_updated: 2026-12-23
---

App Store Connect conserva alrededor de un año de ventas diarias. Después, los días desaparecen, y con ellos cualquier respuesta honesta a “¿voy mejor que en estas fechas del año pasado?”. AppMeta Pulse descarga tus reportes de ventas y suscripciones con la API de Apple y guarda cada día en tu iPhone hasta que lo borres. También conserva una copia original de cada reporte que envía Apple. Cuando ya hay un año completo guardado, Tendencias pone este año junto al anterior, y los 12 widgets muestran el ritmo de la semana o del mes en curso.

Las reseñas están en el mismo lugar. Las de todas tus apps llegan a una sola lista, con las de pocas estrellas y sin respuesta hasta arriba. Puedes traducir en el dispositivo una reseña escrita en otro idioma, contestarla o seleccionar hasta 25 y responderlas de una sola vez. En iOS 26, con Apple Intelligence, el editor de respuestas escribe en el dispositivo dos borradores en inglés para que los edites antes de enviar.

AppMeta Pulse no puede cambiar tus precios, compilaciones ni metadatos. Escribe dos cosas en App Store Connect: las respuestas a reseñas que envías y las solicitudes de reportes de analíticas que Apple necesita antes de preparar los datos de impresiones. La clave .p8 se queda en el llavero de este iPhone y nunca se sincroniza. No hay servidor de AppMeta Pulse, así que tus números viajan entre tu iPhone y Apple y, con la sincronización con iCloud activada, a tu propio iCloud privado.

Las cifras usan los términos de Apple: <em>proceeds</em> (ingresos netos, ya descontados los impuestos y la comisión de Apple, que es de 15% en el Small Business Program o de 30% en el caso estándar), <em>sales</em> (ventas, el monto bruto antes de la comisión) y <em>units</em> (unidades), que cuentan las primeras descargas, no las actualizaciones ni las descargas repetidas. Vienen de los reportes diarios de ventas de Apple, así que llegan al día siguiente y pueden diferir de los montos finales de tus <a href="https://developer.apple.com/help/app-store-connect/getting-paid/download-financial-reports/" rel="noopener" hreflang="en">reportes financieros</a> mensuales (en inglés). Los montos convertidos usan los tipos de cambio promedio mensuales del Banco Central Europeo y son estimaciones, no las cifras de pago de Apple.
