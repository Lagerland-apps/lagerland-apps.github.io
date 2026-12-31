---
lang: es-mx
layout: journal
slug: what-an-iphone-app-can-actually-block
ref: /journal/what-an-iphone-app-can-actually-block/
permalink: /es-mx/journal/what-an-iphone-app-can-actually-block/
translated_from: 2026-11-08
last_updated: 2026-12-24
date: 2026-12-24
title: "Cómo bloquear apps en iPhone: qué puede bloquear una app y qué queda fuera de su alcance"
seo:
  title: "Cómo bloquear apps en iPhone y qué no se puede bloquear"
  description: "Cómo bloquear apps en iPhone: pon un límite en Tiempo en pantalla o usa un bloqueador. Las notificaciones siguen llegando y siempre hay una salida."
  keywords:
    - "cómo bloquear apps en iphone"
    - "como bloquear apps en iphone"
    - "bloquear apps en iphone con contraseña"
    - "bloquear apps en iphone con face id"
    - "cómo bloquear instagram en iphone"
    - "bloquear apps en iphone sin descargar nada"
lede: "Ninguna app de terceros bloquea algo por sí sola en el iPhone. Le pide a iOS que lo haga, por medio de tres frameworks de Apple con límites publicados. Por esos límites, el bloqueador no sabe cómo se llaman las apps que elegiste, las notificaciones siguen llegando y la respuesta honesta a “¿se puede saltar?” siempre es sí."
quick_answer: "Para bloquear apps en iPhone, abre Configuración > Tiempo en pantalla y pon un límite de tiempo o un horario, o instala un bloqueador. El bloqueador le pide a iOS que cubra las apps, categorías y sitios de Safari que elijas, y nunca se entera de cuáles son. No silencia las notificaciones, no actúa en tus otros dispositivos y deja de funcionar si le quitas la autorización en Configuración. En tu propio iPhone ningún bloqueo es imposible de saltar: lo que cambia es cuánto tardas en quitarlo."
excerpt: "Una app de terceros no ve qué abres en tu iPhone, no corre todo el tiempo en segundo plano y no puede ponerse encima de otra app: esto es lo que sí permite la API de Tiempo en pantalla y todas las formas de salir de un bloqueo, ordenadas por esfuerzo."
faq:
  - q: "¿Una app puede bloquear Instagram en el iPhone?"
    a: "Sí. Con el framework ManagedSettings de Apple, una app de terceros puede hacer que, al tocar Instagram, aparezca una pantalla de restricción en lugar de la app, y también puede cubrir instagram.com en Safari si incluyes contenido web en la selección. Lo que no puede hacer es detener las notificaciones de Instagram, bloquearlo en tu iPad o tu laptop, ni evitar que revoques su autorización en Configuración, lo que quita todos los bloqueos de una vez."
  - q: "¿Hay un bloqueador de apps que no se pueda saltar?"
    a: "En tu propio iPhone, no. Apple deja a propósito la revocación en manos de quien usa el teléfono: siempre puedes retirar la autorización de Family Controls en Configuración, lo que anula los tokens del bloqueador y quita todos los bloqueos. Un bloqueador puede impedir que lo borres y agregar fricción, como un problema de matemáticas o una espera, pero no puede volverse permanente. El único caso difícil es un dispositivo donde otra persona tiene el código de Tiempo en pantalla, y eso ya es control parental, no un límite que te pones por tu cuenta."
  - q: "¿Qué es la API Family Controls?"
    a: "FamilyControls es el framework de Apple que controla el acceso a toda la API de Tiempo en pantalla. Hace dos cosas: le pide autorización a quien usa el teléfono, en modo individual (para ponerse límites) o en modo para menores (cuando un padre, una madre o un tutor administra el dispositivo de un menor con Compartir en familia), y muestra FamilyActivityPicker, la pantalla del sistema donde se eligen apps, categorías y dominios web. Devuelve un FamilyActivitySelection de tokens opacos. Para publicar una app así en el App Store hace falta un permiso restringido que Apple otorga a quien lo solicita."
  - q: "¿Los bloqueadores de apps funcionan sin internet?"
    a: "Los de Family Controls sí. El bloqueo se guarda en el propio iPhone, en un ManagedSettingsStore, y lo aplica iOS, así que el modo de vuelo no cambia nada. Con los filtros de contenido por DNS o VPN pasa lo contrario: solo ven el tráfico de red, no hacen nada contra una app que funciona sin internet ni contra lo que ya está guardado en el dispositivo, y se quitan por completo si desactivas el perfil en Configuración. Es una de las diferencias más claras entre los dos métodos."
  - q: "¿El bloqueador puede ver qué apps bloqueé?"
    a: "No. Lo impide iOS, así que no dependes de la promesa del desarrollador. El selector de Apple entrega tokens que, según la documentación de Apple, no revelan la identidad de la actividad. El bloqueador guarda un token, se lo devuelve a ManagedSettings para aplicar el bloqueo y nunca recibe el identificador del paquete ni el nombre de la app. No puede registrar, vender ni filtrar tu selección, porque nunca la tuvo."
  - q: "¿Qué conviene más: Tiempo en pantalla o un bloqueador de terceros?"
    a: "Tiempo en pantalla es gratis, abarca todos los dispositivos con la misma cuenta de Apple si activas “Compartir entre dispositivos” y se puede proteger con un código que guarde otra persona. Su punto débil es la salida: tu propio código o el botón para ignorar el límite. Un bloqueador de terceros usa el mismo mecanismo de iOS, pero puede cambiar lo que cuesta desbloquear y mostrar una pantalla de restricción mucho más útil. A mucha gente le va mejor con los dos."
mentioned_apps:
  - earnlock
read_time: "15 min de lectura"
---

Para bloquear apps en iPhone puedes usar Tiempo en pantalla, que ya viene en el sistema, o instalar una app bloqueadora. En los dos casos quien bloquea es iOS. Una app de terceros no ve qué apps abres, no puede quedarse en segundo plano esperando a que entres a Instagram y no puede dibujar ni un píxel encima de otra app. Todos los bloqueadores del App Store le piden a iOS que haga el trabajo, por medio de tres frameworks que Apple publicó en 2021 y que ha ampliado poco a poco.

De eso depende qué puede hacer tu bloqueador, qué no hará nunca por más que pagues y cómo se sale de él, que es la parte que nadie pone en las capturas del App Store.

## ¿Cómo bloquear apps en iPhone sin descargar nada?

En iOS 27, los [horarios y límites de Tiempo en pantalla](https://support.apple.com/es-mx/guide/iphone/iphb0c7313c9/ios) están en Configuración > Tiempo en pantalla. Para usarlos, Apple pide que todos tus dispositivos tengan la versión 27 del sistema o una posterior.

- **Por tiempo:** toca “Límites de tiempo” y define cuánto tiempo al día puedes usar cada categoría de apps, como Juegos o Redes sociales.
- **Por horario:** toca “Horario de Tiempo en pantalla”, activa Horario y toca “Agregar horario” para decidir en qué momentos del día puedes usar cada categoría.

En iOS 26, esas opciones se llaman “Límites para apps” y “Tiempo desactivado”, y en la primera también puedes limitar apps específicas. De forma predeterminada, los límites se pueden ignorar cuando se agota el tiempo. Para que las apps no se abran durante el tiempo desactivado, necesitas [un código de Tiempo en pantalla y la opción “Bloquear durante el intervalo”](https://support.apple.com/es-mx/guide/iphone/iphb0c7313c9/26/ios/26). Si no recuerdas el tuyo, revisa [cómo restablecer el código de Tiempo en pantalla](/es-mx/journal/codigo-de-tiempo-en-pantalla/). El paso a paso de los límites está en la guía para [limitar el tiempo de pantalla en iPhone](/es-mx/guides/limitar-tiempo-de-pantalla-iphone/).

Para bloquear una app con Face ID o con contraseña, [mantenla presionada en la pantalla de inicio](https://support.apple.com/es-mx/guide/iphone/iph00f208d05/ios), toca “Solicitar Face ID” (o Touch ID o código) y vuelve a tocar la misma opción. Para quitar el bloqueo, mantén presionado el ícono y toca “No solicitar Face ID”. Sirve para que otra persona no abra la app con tu celular en la mano, pero no limita tu propio uso: tú sigues entrando con tu cara o tu código.

## ¿Qué es lo que de verdad bloquea una app en el iPhone?

Tres frameworks que juntos se llaman API de Tiempo en pantalla, presentados en la sesión de la WWDC21 [Meet the Screen Time API](https://developer.apple.com/videos/play/wwdc2021/10123/){: hreflang="en"} (en inglés). Un cuarto, ManagedSettingsUI, solo controla cómo se ve la pantalla que cubre una app bloqueada.

| Framework | Su único trabajo | Los tipos que usa el desarrollador | Lo que no puede hacer |
|---|---|---|---|
| [FamilyControls](https://developer.apple.com/documentation/familycontrols){: hreflang="en"} (en inglés) | Obtener permiso y dejar que elijas apps | `AuthorizationCenter`, [`FamilyActivityPicker`](https://developer.apple.com/documentation/familycontrols/familyactivitypicker){: hreflang="en"} (en inglés), [`FamilyActivitySelection`](https://developer.apple.com/documentation/familycontrols/familyactivityselection){: hreflang="en"} (en inglés) | Decirle al código de la app qué elegiste |
| [ManagedSettings](https://developer.apple.com/documentation/managedsettings){: hreflang="en"} (en inglés) | Aplicar la restricción | `ManagedSettingsStore`, [`ShieldSettings`](https://developer.apple.com/documentation/managedsettings/shieldsettings){: hreflang="en"} (en inglés) (`.applications`, `.applicationCategories`, `.webDomains`), [`ApplicationSettings`](https://developer.apple.com/documentation/managedsettings/applicationsettings){: hreflang="en"} (en inglés) (`denyAppRemoval`) | Seguir en pie sin la autorización que la creó |
| [DeviceActivity](https://developer.apple.com/documentation/deviceactivity){: hreflang="en"} (en inglés) | Todo lo relacionado con el tiempo | `DeviceActivityCenter`, `DeviceActivitySchedule`, [`DeviceActivityEvent`](https://developer.apple.com/documentation/deviceactivity/deviceactivityevent){: hreflang="en"} (en inglés), `DeviceActivityMonitor` | Ejecutar el código de la app todo el tiempo: la extensión solo despierta con ciertos eventos |
| [ManagedSettingsUI](https://developer.apple.com/documentation/managedsettingsui/shieldconfiguration){: hreflang="en"} (en inglés) | Dar estilo a la pantalla de restricción | `ShieldConfigurationDataSource`, `ShieldActionDelegate` | Mostrar algo más que un título, un subtítulo, un ícono y hasta dos botones |

En una app real la secuencia es corta. Se pide autorización con `AuthorizationCenter.shared`, en modo `.individual` para ponerse límites o en modo `.child` para el padre, la madre o el tutor de un grupo de Compartir en familia. Se muestra el selector. Lo que devuelve se guarda en un `ManagedSettingsStore` como `store.shield.applications`. Se registra un horario con `DeviceActivityCenter`, y iOS despierta la extensión `DeviceActivityMonitor` al empezar y terminar cada intervalo y al llegar a los umbrales de uso, para que actualice lo guardado.

Dos límites prácticos hacen que la categoría sea más chica de lo que parece. La capacidad Family Controls agrega el permiso [`com.apple.developer.family-controls`](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls){: hreflang="en"} (en inglés), y para distribuirlo en el App Store hay que solicitarlo a Apple. Además, la extensión `DeviceActivityMonitor` no está corriendo siempre: iOS la despierta, le da un momento para trabajar y la suspende. Lo que un bloqueador dice hacer “continuamente” pasa en los momentos que Apple elige.

## ¿Por qué el bloqueador nunca sabe qué apps elegiste?

Porque la pantalla donde las eliges, `FamilyActivityPicker`, es de Apple y no le pasa los nombres. De todas las decisiones de diseño de la API, esta es la que más consecuencias tiene.

El selector corre fuera del proceso de la app, lista tus apps instaladas y devuelve un `FamilyActivitySelection` con conjuntos de tokens: `ApplicationToken`, `ActivityCategoryToken` y `WebDomainToken`. La documentación de Apple sobre [`Token`](https://developer.apple.com/documentation/managedsettings/token){: hreflang="en"} (en inglés) lo describe como una representación de una app o un sitio web que no revela su identidad, y la página de `ApplicationToken` dice que el objetivo es restringir y filtrar apps sin acceso a datos personales.

Lo que recibe el bloqueador es un dato opaco, que le devuelve a ManagedSettings para activar la pantalla de restricción. Nunca ve el identificador del paquete ni el nombre de la app, y no hay forma de descifrar el token. Además, un token solo significa algo para la app que lo recibió y deja de funcionar en cuanto revocas la autorización en Configuración, porque la revocación invalida los tokens junto con el permiso.

Para tu privacidad, esto significa que una app de este tipo no tiene cómo registrar que bloqueaste Grindr, una app de inversiones o la app favorita de tu ex. La privacidad viene de cómo está hecho el sistema, y es la garantía más fuerte de su tipo en todas las categorías en las que publicamos apps.

Para el producto tiene un costo real, que pagan todos los desarrolladores de esta categoría:

- No se puede ofrecer un botón que bloquee de entrada “las de siempre”, porque el bloqueador no puede llamarlas por su nombre.
- No se puede escribir en los textos de la app cuáles están bloqueadas en ese momento.
- No se puede comprobar con los datos propios si alguien eligió algo, así que un mensaje a soporte (“no bloquea nada”) termina en un ir y venir de capturas de pantalla.

La decisión la tomó Apple, no los desarrolladores, y en nuestra opinión fue la correcta.

## ¿Qué método bloquea qué?

Con el nombre de “bloqueo de apps” se venden cinco métodos que actúan en capas completamente distintas. El precio importa menos que el punto del sistema donde actúa cada uno.

| Método | Qué bloquea | Qué no puede bloquear | Cómo se salta | Funciona sin internet | A quién le sirve |
|---|---|---|---|---|---|
| **Tiempo en pantalla del sistema** ([guía de Apple](https://support.apple.com/es-mx/guide/iphone/iphbfa595995/ios)) | Límites de tiempo por app y categoría (“Límites de tiempo” en iOS 27, “Límites para apps” en iOS 26 y anteriores), horas sin pantalla (“Horario de Tiempo en pantalla” en iOS 27, tiempo desactivado en iOS 26 y anteriores), clasificaciones de contenido y contenido web; se sincroniza con “Compartir entre dispositivos” | Lo que quede fuera de las categorías de Apple; tampoco admite otra condición para desbloquear | Tu propio código o el botón para ignorar el límite | Sí | A quien no lo ha probado: es gratis y también abarca la Mac y el iPad |
| **App con Family Controls** (Opal, one sec, ScreenZen, Jomo y EarnLock, nuestra app) | Cualquier app o categoría de Apple que elijas en este iPhone, más dominios web de Safari en las apps que lo ofrecen | Notificaciones, otros dispositivos y todo después de que revocas la autorización | La salida que traiga la app y luego revocar la autorización en Configuración | Sí, porque el estado es local y lo aplica iOS | A quien quiere una condición distinta de “esperar” o “escribir el código” |
| **Filtro de contenido por DNS o VPN** ([NetworkExtension](https://developer.apple.com/documentation/networkextension){: hreflang="en"} (en inglés)) | Dominios y patrones de tráfico en todo el sistema, incluso de apps que no elegiste | Lo que pasa por datos celulares con el perfil apagado, el DNS cifrado dentro de una app o un servicio que comparte red de distribución de contenido (CDN) con algo que necesitas | Apagar la VPN en Configuración, unos tres toques | No, por definición es un mecanismo de red | Bloquear tipos completos de contenido (anuncios, sitios para adultos), no una app en particular |
| **Otro dispositivo o una caja con candado** (celular básico, caja con temporizador, la etiqueta NFC de Brick) | Todo lo que hay en el dispositivo que guardaste | Todas las demás pantallas del lugar | Ir por el objeto | Sí | A quien batalla a una hora y en un lugar concretos: al escribir, al cenar, al dormir |
| **Escala de grises y fricción** (filtros de color, modos de enfoque, apps fuera de la pantalla de inicio) | Nada; solo hace que el celular se vea más apagado y tarde más en abrirse | Cualquier cosa, si de verdad lo quieres | Tres toques en Configuración, o Spotlight | Sí | A quien se distrae, más que a quien siente compulsión: abre una app sin razón y se queda 40 minutos |

Dos notas sobre la tabla. El filtro por DNS es la única fila que alcanza apps que no pusiste en una lista, así que es lo indicado para bloquear contenido para adultos y no sirve para “no dejarme entrar a X de 9 a 5”. Además, las reglas de revisión de Apple limitan la fila de la VPN: la [directriz 5.4 del App Store](https://developer.apple.com/app-store/review/guidelines/){: hreflang="en"} (en inglés) exige que las apps de VPN usen `NEVPNManager` y vengan de un desarrollador inscrito como organización, y el permiso de filtro de contenido se otorga caso por caso. Por eso hay tan pocas.

## ¿Se puede bloquear Instagram en el iPhone?

Sí, con tres advertencias que importan más que el sí.

**La app, por completo.** Eliges Instagram en el selector, el token se guarda en `store.shield.applications` y, al tocar el ícono, aparece la pantalla de restricción en lugar de la app. Instagram no se abre en segundo plano ni se actualiza, y no te roba ni cinco segundos.

**El sitio web, casi siempre.** `ShieldSettings.webDomains` cubre Safari. Si eliges contenido web en el selector, instagram.com se comporta en Safari igual que la app. En otros navegadores y en las páginas que se abren dentro de otras apps el resultado es menos predecible, y no recomendamos confiar en eso.

**Las notificaciones, no.** El bloqueo impide abrir la app, pero las notificaciones siguen llegando. Si lo que te jala es el globo rojo o el aviso en la pantalla, el bloqueo no toca esa parte del problema: te sirve más un modo de enfoque, o las dos cosas juntas.

**Tus otras pantallas, tampoco.** El bloqueo se guarda en el iPhone, así que en tu iPad, tu Mac y la laptop del trabajo no cambia nada. En macOS, Family Controls no viene en una forma que permita este tipo de bloqueo, y una app que también cubra la Mac usa ahí otro mecanismo.

## ¿Hay un bloqueador de apps que no se pueda saltar?

En un teléfono que es tuyo y que controlas, no, y es a propósito. Si una app de terceros pudiera restringir tu teléfono para siempre, la primera app maliciosa dejaría inservibles muchos celulares. Por eso Apple deja la salida en tus manos.

Salida hay siempre. Lo útil es preguntar cuánto tarda y si el esfuerzo sirve de algo. Estas son todas, de la más barata a la más cara.

| Salida | Cuánto tarda, más o menos | Qué te cuesta | ¿La app se entera? |
|---|---|---|---|
| Botón para saltarse el bloqueo o “de verdad lo necesito”, si la app lo trae | 1 o 2 toques, menos de 5 segundos | Nada | Sí, ella lo ejecutó |
| Esperar un temporizador o una pausa para respirar | De 5 a 60 segundos | Atención, justo lo que querías proteger | Sí |
| Pasar una prueba: resolver una operación o escribir una frase larga | De 20 a 60 segundos | Concentración, que es justo la idea | Sí |
| Borrar el bloqueador | Unos 10 segundos, salvo que `denyAppRemoval` esté activado | Tu configuración, tu historial y tu racha | No, ya no existe |
| Revocar Family Controls en Configuración | Unos 15 segundos si conoces la ruta | Se quitan todos los bloqueos a la vez y los tokens se anulan | Sí, [`authorizationStatus`](https://developer.apple.com/documentation/familycontrols/authorizationcenter/authorizationstatus){: hreflang="en"} (en inglés) se puede observar |
| Desactivar Tiempo en pantalla por completo | Unos 20 segundos | Tus límites y tu historial de uso | Sí |
| Borrar y restaurar el dispositivo | 30 minutos o más | Todo | No |
| Que otra persona tenga el código de Tiempo en pantalla | No está a tu alcance | Autonomía, un costo real que a veces conviene pagar | No aplica |

Dos filas piden un comentario. `ApplicationSettings.denyAppRemoval` existe de verdad: un bloqueador puede impedir que se borren apps en todo el dispositivo y cerrar la salida más barata. Y la revocación se puede observar: una app puede vigilar su propia autorización y saber en qué momento te fuiste. Qué hace con ese dato, aparte de anotarlo para ti, es una decisión de diseño con una respuesta equivocada bastante obvia.

Vistas así las salidas, “imposible de saltar” deja de significar algo. Lo que cambia es cuántos segundos hay entre el impulso y la app, y si esos segundos te dejan algo.

## ¿Qué implica la API para el diseño?

Ya escribimos que [el costo de desbloquear tiene que estar fuera de la app](/journal/unlock-cost-outside-the-app/){: hreflang="en"} (en inglés): un costo que tú pones dentro del software es un costo que tus ganas pueden renegociar en pleno antojo. Los límites de la API llevan a la misma conclusión desde el propio sistema. Como la revocación siempre está a unos quince segundos, lo que importa de un bloqueador es el precio que le pone a la salida.

Y ese precio debería pagarse donde tu yo del futuro salga ganando. Esperar no pasa esa prueba: pagas con atención, justo lo que querías proteger, y no recibes nada a cambio. Moverte sí la pasa, porque lo que pagas te sirve en el resto de tu vida.

Los demás diseños no están mal por eso. Varios sirven para problemas que el nuestro no resuelve:

**[one sec](/es-mx/alternatives/one-sec/)** interrumpe *antes* de que se abra la app, con una respiración, una pausa o una pregunta. Si tu pulgar llega antes que tu intención, te conviene más que un bloqueo cerrado, porque ataca el reflejo. Un bloqueo que ya te ganaste el derecho de abrir no hace nada contra un reflejo. one sec además funciona en Android, cosa que ninguna de nuestras apps hace.

**[Brick](/es-mx/alternatives/brick/)** agrega una etiqueta NFC física, que se compra una vez. Dejarla en casa es un compromiso que no puedes deshacer desde el sillón, y es el único diseño de la categoría en el que la fricción es un objeto y no un software que tú autorizaste. A cambio, hay que comprarlo, llevarlo contigo y no perderlo. [Unpluq](/alternatives/unpluq/){: hreflang="en"} (en inglés) funciona con el mismo principio físico, más una suscripción.

**[ScreenZen](/es-mx/alternatives/screenzen/)** es gratis, con pausas cada vez más largas, y eso es una ventaja real frente al plan de por vida de EarnLock, que cuesta {P_LIFETIME@earnlock}. **[Opal](/es-mx/alternatives/opal/)** y **[Jomo](/es-mx/alternatives/jomo/)** tienen un acabado más cuidado que la nuestra, y Jomo funciona en iPhone, iPad y Mac.

## ¿Qué hace EarnLock?

[EarnLock](/es-mx/apps/earnlock/), nuestra app, usa exactamente los mismos tres frameworks que las demás y no hace nada que Apple no tenga documentado. Lo que cambia es el precio de la salida: las apps que eliges siguen bloqueadas hasta que cumples una meta diaria de actividad leída de Salud de Apple (pasos en el plan gratis, minutos activos o calorías activas con Premium). A la mitad de la meta, algunas se abren alrededor de una hora, una vez al día, y con la meta completa quedan abiertas hasta la medianoche. Los sitios web que bloqueas en el mismo selector se abren solo con la meta completa. En lugar de la pantalla genérica de Apple, que solo te detiene, ves lo que te falta, por ejemplo “2,026 pasos para desbloquear”. Con Premium, la app para Apple Watch lee sus propios datos de Salud y muestra cuánto falta, mientras el iPhone se encarga del bloqueo. Para elegir el número, revisa [cuántos pasos al día](/es-mx/journal/how-many-steps-a-day-to-aim-for/) respaldan los estudios. Bloquear una app es gratis; Premium cuesta {P_MONTHLY@earnlock}/mes, {P_YEARLY@earnlock}/año o {P_LIFETIME@earnlock} una sola vez.

EarnLock tiene los mismos límites que las demás. Tampoco ve qué apps bloqueaste, y no detiene las notificaciones. Es una app para iPhone, con app para Apple Watch en Premium, y no tiene versión para iPad ni Mac. A propósito incluye un desbloqueo de emergencia al día, que pide resolver una operación, porque la gente termina borrando una herramienta que no tiene salida. Y si abres Configuración y revocas su autorización, se quitan todos los bloqueos y la app no puede hacer nada. Lo mismo pasa con todas las apps de Family Controls que mencionamos, y conviene saberlo antes de pagarnos a cualquiera. (Las reglas de datos de esta y de las demás apps de Lagerland están en el [reporte de transparencia](/es-mx/transparency/).)

## Lo esencial

- **Ninguna app de terceros bloquea por sí sola en el iPhone.** Se lo pide a iOS con FamilyControls (permiso y selector), ManagedSettings (la pantalla que cubre la app) y DeviceActivity (horarios y umbrales).
- **El selector devuelve tokens opacos, no nombres.** El bloqueador no puede registrar, vender ni filtrar qué apps elegiste, porque iOS nunca le da los nombres. La misma regla le impide proponerte una lista ya llena.
- **El bloqueo impide abrir la app, pero no detiene sus notificaciones.** Cubre la app y, con los dominios web, Safari. No cubre tu iPad, tu Mac ni el aviso que te jaló.
- **Nada es imposible de saltar, porque Apple lo diseñó así.** Revocar Family Controls en Configuración tarda unos quince segundos y anula todos los bloqueos. `denyAppRemoval` cierra la salida más barata; la última no la cierra nada.
- **Compara el precio de la salida.** Lo que cambia es qué hay entre el impulso y la app (un toque, una espera, una etiqueta física o un número de pasos) y si pagarlo te deja algo.
