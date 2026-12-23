# Language sheet: Spanish (es-mx), Mexico

Never published (`_i18n` is excluded from the build). Rulebook: TRANSLATION.md. Read this sheet before writing or
reviewing any Mexican page. Every decision a translator would otherwise make differently per page lives here.
Mexico is its own market: these pages are written from the ENGLISH pages, never converted from `/es/` (Spain).

## Status

| Item | Status |
|---|---|
| Setup (config default, locales.yml block, `_data/i18n/es-mx.yml`, sitemap and feed stubs) | done 2026-12-23 (es-mx.yml written by a Sonnet agent, reviewed and copy-edited by another model: 26 of 371 values changed; rendered once with two throwaway app pages: peso prices, dates, strings and `noindex` correct) |
| Keyword research (Tier 1) | 2026-12-23: Google suggest and "People also ask" (Mexico), Bing, App Store hints (storefront 143468), iTunes Search (country=mx). Search Console filtered to Mexico read 2026-12-23, second pass (see Keyword research) |
| Tier 1 pages | written (Sonnet, one writer per app page) and reviewed 2026-12-23, no native review yet: home, apps hub, 26 app pages (Goful unlisted), 26 support pages, 26 privacy policies + Clippet terms, about, support hub, transparency (+ `_data/i18n_transparency/es-mx.yml`), llms.txt, llms-full.txt, 26 OG cards. Home, hub, app pages, about and support hub had a blind back-translation check |
| Tier 2 pages | written (Sonnet, one writer per page) and reviewed 2026-12-23, no native review yet: 6 guides, 3 local-only guides (limitar-tiempo-de-pantalla-iphone, como-poner-cuenta-regresiva-en-iphone, app-calendario-de-turnos), 4 audience pages, both hubs, 13 llms.txt lines. for/indie-ios-developers English-only by choice. Tier 2 complete |
| Tier 3 pages | written (Sonnet, three to five pages per writer) and reviewed 2026-12-23, no native review yet: hub and 103 comparisons in batches 1 to 4 (24, 21, 22, 36), incl. 23 Mexico-only: alternativa-a-monefy, alternativa-a-mobills, alternativa-a-spendee, alternativa-a-wallet-budgetbakers, alternativa-a-splid, alternativa-a-duolingo-ajedrez, alternativa-a-freeletics, alternativa-a-sleep-cycle, alternativa-a-shuteye, alternativa-a-stresswatch, alternativa-a-supershift, alternativa-a-shifter, alternativa-a-appblock, alternativa-a-ilovepdf, alternativa-a-smallpdf, alternativa-a-aloha-browser, alternativa-a-todoist, alternativa-a-structured, alternativa-a-ticktick, alternativa-a-tiimo, alternativa-a-microsoft-to-do, alternativa-a-lumosity, alternativa-a-medidas-iphone. Tier 3 complete; left out for lack of demand or because the app is not sold in Mexico: see the research file |
| Tier 4 pages | written (Sonnet, two to five posts per writer) and reviewed by separate agents on another model, 2026-12-23, no native review yet: journal hub and 112 posts in batches 1 to 5 (16, 21, 26, 19, 30), 90 of them Mexico-only. Tier 4 complete; what was left out and why: see the research file |
| Live | yes, `live: true` since 2026-12-23 (Tier 1; 81 indexable URLs, 96 with Tier 2, Goful's 3 pages unlisted) |
| Native review | none (NATIVE REVIEWER: none). Every page is logged as "no native review yet" |
| Build time | 321 s for the full site with Tier 2 (1,991 audited pages, 2026-12-23); a look build without the other languages, the journal and the comparisons takes 15 s |

## Market and register

- Market: Mexico. Folder `/es-mx/`, `<html lang="es-MX">`, hreflang `es-MX` plus the bare `es` (TRANSLATION.md 2), og:locale
  `es_MX`, territory MEX, currency MXN. The go-live commit adds `es` here AND removes it from the `es` (Spain) block in
  `_data/locales.yml` in the same commit; until then Spain keeps it. No URL changes.
- With the bare `es`, readers from the rest of Latin America and Spanish speakers in the US land here too. So: Mexican
  vocabulary, but no slang that only works in Mexico City, and the currency is named once per price block (see Formats).
- Engines (TRANSLATION.md 7.4): Google first, then Bing. Tools: Search Console, Bing Webmaster Tools.
- **Formality: tú**, «ustedes» for the plural, never vosotros, never usted. Reasons: the rulebook default; Apple Mexico
  writes tú (122 support and marketing pages read 2026-12-23: tu/tus about 6,000 hits, usted practically 0); every es-MX catalog of our
  26 apps writes tú (tu/tus about 4,400, usted 0) and so do our Mexican store texts, so app strings can be quoted as they are.
- Imperatives in the tú form: «Toca», «Abre», «Elige», «Haz clic». Drop the pronoun «tú» except for contrast.
- Mexican vocabulary: celular (or simply «iPhone»), computadora, video, agregar, compartir, descargar, ingresar, reporte,
  respaldo, contraseña, correo, renta, departamento, boleto, auto, manejar, costo, gym, entrenamiento, roomies, mesero, platicar.
  Never the Spain forms: móvil, ordenador, vídeo, añadir, copia de seguridad, informe (for "report"), alquiler, piso, billete,
  coche, conducir, coste, entreno, «cuenta atrás», «pagar a escote», «vale», «coger», vosotros and its forms (podéis, vuestro).
- **Bills are «recibos», «pagos» or «servicios» (luz, agua, internet), never «facturas»**: in Mexico a «factura» is a tax
  invoice (CFDI). Restaurant receipt: «ticket» or «cuenta»; RightSplit's own label is «Recibo».
- Past tense: simple past where Mexico uses it («ya pagaste», «dormiste»), not Spain's «has pagado», «has dormido hoy».
- Diminutives, «ahorita», «padre», «chido» and similar: never.

## Typography and punctuation

- ¿…? and ¡…! always, also in headings, FAQ questions and short labels.
- Quotes: “…” (curly double, as Apple Mexico and the Mexican press), inner ‘…’. Never «…» and never straight quotes in visible
  text (some app strings use «»: change them to “…” when quoting). A one-word UI label is written bare; a multi-word label goes in “…”.
  Full stop after the closing quote.
- Menu paths: Configuración > [tu nombre] > Suscripciones (spaces around >; Apple's exact labels).
- Headings and labels in sentence case: only the first word and proper names take a capital.
- No em or en dashes (TRANSLATION.md 8.3). Ranges «de 3 a 5 kg», «entre 3 y 5». Lists «A, B y C» (no comma before y/o;
  «e» before i-/hi-, «u» before o-/ho-).
- Numbers: decimal POINT (4.8), thousands with a comma (12,500; Apple Mexico writes 5,000 and 100,000). Percent with no space:
  «30%». No-break space U+00A0 between a number and its unit (35 °C, 8 h, 5 GB). Nothing between `$` and the number.
  Metric units only.
- Times: 12-hour with «a.m.» and «p.m.» («10:30 p.m.», no-break space before), as Apple Mexico writes them in prose.
  Dates in prose «26 de octubre de 2026», months lowercase, «1 de noviembre». Templates use date.html.
- «app» is feminine: «la app», «una app». «aplicación» almost never (Apple Mexico: app 4,500 hits, aplicación 12); only in a keyword.
- Articles: «el App Store» (as on Apple's badge; Apple's guides often drop the article: «en App Store»), «la Mac» and «tu Mac» (feminine in Mexico: Apple 335 to 0), «el iPhone», «el iPad», «el Apple Watch»,
  «la Dynamic Island», «el widget», «iCloud» without an article.
- App names without an article («Observa lee tus datos», «con Pawza»); agreement is feminine, for «la app» («Soon. es gratuita»).
  «Lagerland Apps» without an article.

## Formats (checked 2026-12-23 against the Mexican App Store)

Source: iTunes lookup API (`country=mx&lang=es_mx`) for all 25 live apps and Things 3, and their apps.apple.com/mx product pages.

| What | Format seen | Where | In the site |
|---|---|---|---|
| Price | `$129.00`, `$19.00`, `$199.00`: `$` first, no space, always two decimals, no «MXN» anywhere on the page | Mockly, OneHander, Things 3; every purchase row (AfterShift Premium mensual `$39.00`) | locales.yml `MXN: position before, decimals 2, decimal ".", group ","` |
| Currency name | the App Store never shows it, and `$39.00` reads as US dollars to a reader in the US | decision of this sheet | `tech_price: "Precio (MXN)"` in the details table, and «en pesos mexicanos (MXN)» in the pricing notes and the llms.txt preamble; price lines stay in the App Store format |
| Free app | `Gratis` | every free app of ours | `strings.free: "Gratis"` |
| In-app purchases | «Compras dentro de la app» | Observa page | glossary |
| Privacy label | «No se recopilan datos», section «Privacidad de la app» | Mockly, Observa pages | glossary |
| Family Sharing | «Compartir en familia» | Mockly, Observa pages | `strings.family_sharing` |
| Ratings / reviews | «calificaciones» / «reseñas» | Observa page | glossary |
| Dates on the store | «14 dic» | version rows | date.html prints the long form |

Price line pattern: `Gratis, Premium desde $39.00/mes, $179.00/año o $399.00 de por vida`. Trial label `7 días de prueba gratis`.
Zero price: `{P_ZERO}` prints `$0`.
Note: the App Store shows the developer's personal name and address. That never goes on the site: "Lagerland Apps".

## Glossary

Companion files: `_i18n/es-mx-glossary.md` (per app: verbatim es-MX strings, App Store name, subtitle and keyword field) and
`_i18n/es-mx-apple-terms.md` (Apple Mexico's own names with sources). A feature name is written exactly as the app's es-MX
interface shows it unless the glossary flags it as defective; an Apple name exactly as Apple Mexico writes it.

**Language claims.** 25 of our 26 apps have a complete or near-complete es-MX catalog in their source (98 to 100% of keys).
Clippet, Sabres & Rails and Whileback carry it
under the code `es-419` (Latin America), which a Mexican iPhone uses. LiftLog has no es-MX catalog: a Mexican iPhone shows its plain Spanish (`es`, 99.7% of keys), so its page may say the app is in
Spanish, and its labels are quoted from the `es` strings. OneHander's live version (1.2.3, checked 2026-12-23) is English only,
so its page says so until the localized build ships. Siri phrases are English only in AppMeta Pulse, LiftLog, MediaKit,
RightSplit and Whileback: never print a Spanish Siri command for them, even where the app's own help text shows one (Whileback).

**Spain forms inside our es-MX catalogs.** Several apps still show «añadir», «copia de seguridad», «informe», «entreno», «ID de Apple»
or «cuenta atrás» (flags per app in the glossary, ISSUES.md I-0548). The site writes the Mexican word in prose and quotes such a label
only when a reader must find that exact button.

The terms that matter most across the site:

| English | Mexican Spanish on the site | Source |
|---|---|---|
| (address) you | tú, imperatives «Toca», «Abre»; plural ustedes | this sheet |
| Download on the App Store (badge) | Descárgalo en el / App Store (Mac: Descárgalo en el / Mac App Store) | Apple badge artwork es-mx, read 2026-12-23 |
| Free / In-App Purchases | Gratis / Compras dentro de la app | Mexican App Store |
| subscription / cancel | suscripción / “Cancelar suscripción”: Configuración > [tu nombre] > Suscripciones | support.apple.com/es-mx/118428 |
| request a refund | reportaproblem.apple.com: “Me gustaría” > “Solicitar un reembolso” | support.apple.com/es-mx/118223 |
| lifetime (purchase) | «de por vida»; «compra única» in prose and where the store product is called that | app catalogs, Mexican purchase rows |
| free trial | prueba gratis everywhere on the site («gratuita» only inside a quoted app string) | catalogs (split 36 to 29), Mexican usage |
| Family Sharing | Compartir en familia | Apple Mexico |
| Settings (iPhone / Mac) | Configuración / Configuración del Sistema, never «Ajustes» for Apple's app; an app's own screen by its label: «Ajustes» in AfterShift, Chessful, Does It Fit?, EarnLock, LiftLog, MediaKit, Mockly, Observa, Pawza, Soon., Taskful Day and Xiangqiful, «Configuración» in the others | Apple Mexico, catalogs |
| Apple Account | cuenta de Apple | Apple Mexico |
| Health app / Apple Health | la app Salud; «Salud de Apple» where the brand is needed (www.apple.com/mx/health). «Apple Health» only in a keyword or a quoted app string | Apple Mexico |
| HRV | VFC in the app and body text; «VFC (HRV)» at first mention because people search HRV; always SDNN for Apple Health | Observa catalog (VFC 235, HRV 0), Apple Mexico, keywords |
| heart rate | frecuencia cardiaca, without the accent (Apple Mexico 212 to 0); app labels that write «cardíaca» are quoted as they are | Apple Mexico |
| Screen Time | Tiempo en pantalla for Apple's feature; «tiempo de pantalla» only as the searched phrase | Apple Mexico, keywords |
| Focus / Sleep Focus | enfoque («un enfoque») / enfoque Sueño | Apple Mexico |
| Home Screen / Lock Screen | pantalla de inicio / pantalla bloqueada (lowercase) | Apple Mexico |
| Live Activities / Smart Stack | actividades en vivo / pila inteligente | Apple Mexico |
| iCloud sync | sincronización con iCloud | catalogs, Apple Mexico |
| Shortcuts / Wallet | Atajos / Wallet | Apple Mexico |
| backup | respaldo | Apple Mexico |
| VO2 max / Cardio Fitness | VO2 máx. in labels, «VO2 máximo» in sentences (Apple uses both) / capacidad aeróbica | Apple Mexico |
| Sleep stages | Despierto, REM, Ligero, Profundo (Core is «Ligero», never «Esencial» as in Spain); «etapas de sueño» | support.apple.com/es-mx, Observa, AfterShift |
| Activity rings | círculos de Actividad, never «anillos» | Apple Mexico |
| readiness (Observa, AfterShift, GymLogger X) | preparación; Apple's own Watch app is «Disposición»: use that only when Apple's app is meant | app catalogs, Apple Mexico |
| score | puntuación, never «puntaje» | app catalogs (163 to 0), Apple Mexico |
| workout / set / rep | entrenamiento / serie / repetición | GymLogger X, LiftLog |
| gym | gym in titles, keywords and body; «gimnasio» for variety | keywords |
| shift / roster / on call | turno / rol de turnos, calendario de turnos / guardia | AfterShift store listing, keywords |
| nap | siesta | AfterShift |
| vaccination record | cartilla de vacunación | Pawza, keywords |
| countdown | cuenta regresiva, never «cuenta atrás» | Soon., keywords |
| bill (AllPaid) | recibo; «pagos» and «servicios» in prose | AllPaid catalog (es-MX «Recibo», es «Factura») |
| split the bill | dividir la cuenta | RightSplit, keywords |
| to-dos | pendientes, tareas | keywords |
| puzzle | rompecabezas; chess exercises «problemas» (not «puzzles»), shogi and xiangqi exercises by the app's label | catalogs |
| Civil War | Guerra Civil estadounidense in prose; «guerra civil americana» in the title and once in the text (searched) | keywords, Sabres & Rails |
| transparency report | reporte de transparencia (page name; Apple Mexico writes «informe», we keep one word for "report") | strings review |
| tracking / on device | rastreo, «sin rastreo» / en tu dispositivo; iOS setting “Permitir solicitar rastreo”, button “Solicitar a la app no rastrear” | support.apple.com/es-mx/102420, catalogs |
| Data Not Collected / App Privacy | No se recopilan datos / Privacidad de la app | Mexican App Store |
| clipboard | portapapeles; Universal Clipboard «portapapeles universal» | Clippet, Apple Mexico |
| ratings / reviews | calificaciones / reseñas | Mexican App Store |
| Journal (section) | Blog; URLs stay `/es-mx/journal/` | as for es and pt-br |
| stamp sheet (design metaphor) | hoja (de estampillas), «Hoja 2025-{year} · Emitida en Finlandia»; a stamp is a «estampilla» or «timbre», never «sello» or «pliego» | this sheet; for a native reader |
| developer | desarrollador («desarrollador independiente») | keywords |
| independent Apple developer / Apple studio | desarrollador independiente de apps para dispositivos Apple; never «desarrollador Apple» or «apps para Apple» (reads as working for Apple) | strings review 2026-12-23 |
| privacy-first | «que cuida tu privacidad»; as a label «respetuosa de la privacidad» (Mexican «respetuoso de», not «con»); never «que pone la privacidad primero» | strings review 2026-12-23 |
| comparison pages | comparativas (navigation); a table heading «{name} frente a otras apps», never «cómo se compara» | strings review 2026-12-23 |

## Keyword research

Raw suggestions and the reasoning per page: `_i18n/es-mx-keywords.md`. This table is final. Strength is a judgment from suggestion
depth, intent fit and App Store hints: there are no search volumes.

| Page | Primary query | Secondary queries | Strength |
|---|---|---|---|
| Home (/es-mx/) | `apps sin anuncios` | `apps para mac`, `apps sin publicidad`, `apps útiles para iphone` | weak |
| Apps hub (/es-mx/apps/) | `mejores apps para iphone` | `apps más útiles para iphone`, `mejores apps para ipad` | medium |
| About | `desarrollador independiente` (brand page) | `desarrollador de software independiente` | weak |
| Support hub | `cómo cancelar una suscripción en iphone` | `reembolso app store`, `cómo ver mis suscripciones en iphone`, `apple.com/bill qué es` | strong |
| Transparency | `cómo saber si una app es segura` | `rastreo de apps iphone`, `app tracking transparency`, `qué es un sdk` | medium |
| AfterShift | `app para turnos de trabajo` | `dormir de día y trabajar de noche`, `rol de turnos`, `deuda de sueño` | strong |
| AllPaid | `recordatorio de pagos` | `app para recordar pagos`, `control de pagos`, `recordatorio de pago de servicios` | strong |
| AppMeta | `app store connect mac` | `app store connect api`, `aso app store` | medium |
| AppMeta Pulse | `app store connect iphone` | `app store connect`, `qué es mrr` | weak |
| Chessful | `analizar partidas de ajedrez` | `app de ajedrez`, `tácticas de ajedrez`, `problemas de ajedrez` | strong |
| Clippet | `portapapeles iphone` | `historial del portapapeles iphone`, `historial de copiar y pegar`, `historial del portapapeles mac` | strong |
| Does It Fit? | `app para medir muebles` | `cinta métrica digital`, `medir con el iphone`, `regla digital` | weak |
| EarnLock | `app para bloquear apps` | `bloquear apps iphone`, `bloquear instagram`, `app para dejar de usar el celular` | strong |
| GymLogger X | `app gym apple watch` | `app entrenamiento apple watch`, `registro de entrenamiento gym` | medium |
| LiftLog | `app para rutinas de gym` | `app para el gym`, `diario de entrenamiento gym`, `app de pesas` | strong |
| MediaKit | `comprimir video iphone` | `app para comprimir videos`, `unir pdf`, `convertir video a mp4` (MediaKit writes no MP3) | strong |
| Millrace (never the number title) | `juegos de lógica` | `juegos de lógica para adultos`, `juegos mentales para adultos` | strong |
| Mockly | `mockup iphone` | `mockup app store`, `generador de mockups`, `mockup app` | weak |
| Observa | `hrv apple watch` | `app de sueño para apple watch`, `variabilidad de la frecuencia cardiaca`, `qué es vfc` | medium |
| OneHander | `navegador de videos` | `navegador para iphone`, `usar iphone con una mano` | weak |
| Pawza | `cartilla de vacunación para perros` | `cartilla de vacunación digital`, `app para mascotas`, `carnet de vacunación mascotas` | medium |
| RightSplit | `app para dividir cuentas` | `app para dividir gastos`, `dividir gastos entre amigos`, `calculadora de propinas` | strong |
| Sabres & Rails | `juego guerra civil americana` | `juegos de estrategia por turnos`, `juegos de estrategia sin internet` | weak |
| Shogiful | `ajedrez japonés` | `shogi`, `cómo jugar shogi` | medium |
| Soon. | `app cuenta regresiva` | `widget cuenta regresiva iphone`, `contador de días`, `cuenta regresiva para boda` | strong |
| Tare | `rompecabezas de lógica` | `juegos de ingenio`, `acertijos mentales`, `juego de balanza` | medium |
| Taskful Day | `app para organizar el día` | `agenda diaria`, `lista de pendientes`, `app lista de tareas` | strong |
| WanderWiki | `app datos curiosos` | `datos curiosos`, `wikipedia aleatoria`, `app de cultura general` | weak |
| Whileback | `app tareas del hogar` (`cuándo fue la última vez` returns football and earthquake news; keep the phrase as the copy hook) | `app para organizar la limpieza del hogar`, `recordatorio cambio de aceite` | medium |
| Xiangqiful | `ajedrez chino` | `xiangqi`, `xiangqi cómo se juega` | medium |
| Goful (unreleased, unlisted) | `go juego de mesa` | `baduk`, `cómo jugar go` | medium |

Search Console, country Mexico (read 2026-12-23): lagerland.app had 1 click and 72 impressions (29.10 to 21.12), the old github.io
property 11 clicks and 4.53k impressions (14.4 to 21.12, 144 queries). Almost all of it is English: wikiwand (about 2,900
impressions, «wikiwand vs wikipedia» 1,989), appmeta domains, shogi pieces, habitnow, bevel, welltory. The few Spanish ones are
`mejor juego de ajedrez` (1 click), `app para recordar pagos` and fragments of AI chat prompts («y que significa?», «no jalo»).
Nothing changes a Tier 1 primary. For Tier 3 they point at Wikiwand, HabitNow, Bevel, Welltory, WHOOP and Lichess.

## Tier 2 keywords (2026-12-23)

Research, store data and raw suggestions: `~/Downloads/githubcode/es-mx-tier2-research-2026-12-23.md`. Briefs: `_i18n/es-mx-tier2-brief.md`, `-review-brief.md`.

| Page | Primary query | Notes |
|---|---|---|
| guides/best-chess-apps-iphone | `mejor app de ajedrez` | Chess.com ★54,828 in Mexico |
| guides/best-logic-puzzle-games-iphone | `mejores juegos de lógica` | |
| guides/workout-app-without-subscription | `app para el gym gratis` | LiftLog is never «gratis» beyond the 7 days |
| guides/bill-tracker-without-bank-connection | `app para organizar pagos` | compares AllPaid with Wallet and Spendee: Rocket Money, Monarch, Copilot and Fintonic aren't sold in Mexico |
| guides/best-xiangqi-apps-iphone | `ajedrez chino online` | |
| guides/best-shogi-apps-iphone | `shogi online` | |
| guides/limitar-tiempo-de-pantalla-iphone (local-only) | `cómo limitar el tiempo de pantalla en iphone` | Apple's feature is «Tiempo en pantalla» |
| guides/como-poner-cuenta-regresiva-en-iphone (local-only) | `cómo poner cuenta regresiva en iphone` | |
| guides/app-calendario-de-turnos (local-only) | `app calendario de turnos` | Mexican patterns 24x48, 24x72, 12x12, 4x3, 4x4 |
| for/shift-workers | `trabajar de noche` | no labour-law statements |
| for/apple-health-power-users | `mejores apps de salud para apple watch` | |
| for/calm-productivity | `mejores apps de productividad` | the page shows only our apps, so title and H1 don't say «mejores» |
| for/offline-games | `juegos sin internet para iphone` | |

Competitor prices on guides: typed as in the Mexican store (`$1,499.00`), read 2026-12-23; a period only where the purchase row names it.

## Tier 3 keywords (2026-12-23)

Research and Mexican store data: `~/Downloads/githubcode/es-mx-tier3-research-2026-12-23.md`. Briefs: `_i18n/es-mx-tier3-brief.md`, `-review-brief.md`. Comparisons own the queries with another app's name;
app pages and guides keep theirs. `*` = Mexico-only page. Method: the English pages' text was extracted to string files, writers and reviewers edited only the strings, and a script built the
pages (`~/Downloads/githubcode/tools-translation/es-mx/tier3/`).

| Page | App | Primary query | Secondary queries |
|---|---|---|---|
| alternatives/bobby | AllPaid | `bobby app` | `bobby app for iphone`, `bobby app para iphone`, `alternativa a bobby app` |
| alternatives/alternativa-a-monefy* | AllPaid | `monefy es gratis` | `monefy precio`, `monefy cómo funciona`, `monefy premium` |
| alternatives/alternativa-a-mobills* | AllPaid | `mobills qué es` | `mobills es seguro`, `mobills precio`, `mobills alternativa` |
| alternatives/alternativa-a-spendee* | AllPaid | `spendee es gratis` | `spendee app`, `spendee precio`, `spendee premium` |
| alternatives/alternativa-a-wallet-budgetbakers* | AllPaid | `wallet by budgetbakers es gratis` | `wallet budgetbakers`, `wallet budgetbakers precio`, `wallet budgetbakers premium` |
| alternatives/splitwise | RightSplit | `alternativa a splitwise` | `splitwise alternativas`, `alternativas gratis a splitwise`, `apps como splitwise` |
| alternatives/tricount | RightSplit | `tricount cómo funciona` | `qué es tricount y cómo funciona`, `app tricount cómo funciona`, `tricount es gratis` |
| alternatives/settle-up | RightSplit | `settle up en español` | `settle up español`, `settle up cómo funciona`, `settle up app` |
| alternatives/alternativa-a-splid* | RightSplit | `splid app` | `splid app gratis`, `splid app vs splitwise`, `splid vs splitwise` |
| alternatives/chess-com | Chessful | `alternativa a chess.com` | `alternativa a chess com`, `chess com alternativas`, `chess.com es gratis` |
| alternatives/lichess | Chessful | `lichess es gratis` | `lichess en español`, `lichess iphone app`, `lichess es seguro` |
| alternatives/chessable | Chessful | `chessable en español` | `chessable cursos en español`, `chessable es gratis`, `chessable precio` |
| alternatives/magnus-trainer | Chessful | `magnus trainer` | `magnus trainer app`, `magnus trainer premium`, `magnus trainer aprende ajedrez` |
| alternatives/chessis | Chessful | `chessis para iphone` | `qué es chessis`, `chessis iphone`, `chessis analizador de ajedrez` |
| alternatives/chessly | Chessful | `chessly es gratis` | `chessly qué es`, `chessly app`, `chessly gothamchess` |
| alternatives/alternativa-a-duolingo-ajedrez* | Chessful | `duolingo ajedrez es gratis` | `duolingo ajedrez opiniones`, `duolingo ajedrez es bueno`, `ajedrez duolingo cómo jugar` |
| alternatives/hevy | LiftLog | `hevy es gratis` | `hevy precio`, `precio hevy pro`, `hevy app para que sirve` |
| alternatives/ladder | LiftLog | `ladder app precio` | `ladder app`, `ladder app vs hevy app`, `ladder app reviews` |
| alternatives/alternativa-a-freeletics* | LiftLog | `alternativa a freeletics` | `alternativas a freeletics`, `freeletics precio mexico`, `freeletics precio` |
| alternatives/strong-workout-app | GymLogger X | `strong app gym` | `strong app gratis`, `strong app precio`, `app strong en español` |
| alternatives/fitbod | GymLogger X | `fitbod es gratis` | `fitbod precio`, `fitbod gratis`, `fitbod en español` |
| alternatives/jefit | GymLogger X | `jefit en español` | `jefit es gratis`, `jefit precio`, `jefit opiniones` |
| alternatives/stronglifts-5x5 | GymLogger X | `stronglifts 5x5 español` | `stronglifts 5x5 que es`, `stronglifts 5x5`, `stronglifts 5x5 app` |
| alternatives/alpha-progression | GymLogger X | `alpha progression opiniones` | `alpha progression gratis`, `alpha progression`, `alpha progression app` |
| alternatives/whoop | Observa | `alternativa a whoop` | `mejor alternativa a whoop`, `alternativa a pulsera whoop`, `whoop sin suscripción` |
| alternatives/oura | Observa | `alternativa a oura ring` | `oura ring alternativas`, `oura ring sin suscripción`, `oura ring o apple watch` |
| alternatives/bevel | Observa | `bevel app qué es` | `bevel app es gratis`, `bevel app precio`, `bevel app iphone` |
| alternatives/autosleep | Observa | `autosleep apple watch` | `autosleep app`, `autosleep iphone`, `auto sleep en español` |
| alternatives/welltory | Observa | `welltory es gratis` | `welltory precio`, `welltory es de pago`, `welltory en español` |
| alternatives/gentler-streak | Observa | `gentler streak app` | `qué es gentler streak`, `gentler streak gratis`, `gentler streak apple watch` |
| alternatives/athlytic | Observa | `athlytic en español` | `athlytic precio`, `athlytic app`, `athlytic apple watch` |
| alternatives/hrv4training | Observa | `hrv4training qué es` | `hrv4training cómo funciona`, `hrv4training precio`, `hrv4training apple watch` |
| alternatives/alternativa-a-sleep-cycle* | Observa | `sleep cycle es gratis` | `sleep cycle cómo funciona`, `sleep cycle para qué sirve`, `sleep cycle qué es` |
| alternatives/alternativa-a-shuteye* | Observa | `shuteye qué es` | `shuteye gratis`, `shuteye app opiniones`, `shuteye en español` |
| alternatives/alternativa-a-stresswatch* | Observa | `stresswatch es gratis` | `qué es stresswatch`, `stresswatch precio`, `stresswatch opiniones` |
| alternatives/rise-sleep-tracker | AfterShift | `rise app sueño` | `rise sleep tracker`, `alternativa a rise`, `rise deuda de sueño` |
| alternatives/alternativa-a-supershift* | AfterShift | `supershift es gratis` | `supershift app`, `supershift pro`, `supershift qué es` |
| alternatives/alternativa-a-shifter* | AfterShift | `shifter app` | `shifter app cómo funciona`, `shifter app gratis`, `shifter app qué es` |
| alternatives/opal | EarnLock | `opal app es gratis` | `opal app precio`, `opal app para qué sirve`, `opal app cómo funciona` |
| alternatives/forest | EarnLock | `forest app para qué sirve` | `forest app es gratis`, `forest app cómo funciona`, `forest app para estudiar` |
| alternatives/one-sec | EarnLock | `one sec app` | `one sec app gratis`, `one sec app es segura`, `one sec app para qué sirve` |
| alternatives/screenzen | EarnLock | `screenzen es seguro` | `screenzen es gratis`, `screenzen en español`, `screenzen opiniones` |
| alternatives/jomo | EarnLock | `jomo app` | `jomo app iphone`, `jomo app blocker`, `jomo app cost` |
| alternatives/brick | EarnLock | `brick app cómo funciona` | `brick app qué es`, `brick app`, `brick app iphone` |
| alternatives/alternativa-a-appblock* | EarnLock | `appblock es gratis` | `appblock es seguro`, `appblock para iphone`, `appblock precio` |
| alternatives/pdf-expert | MediaKit | `alternativa a pdf expert` | `pdf expert es gratis`, `pdf expert precio`, `pdf expert gratis mac` |
| alternatives/documents-by-readdle | MediaKit | `documents by readdle` | `documents by readdle gratis`, `documents by readdle iphone`, `documents by readdle app` |
| alternatives/izip | MediaKit | `izip iphone` | `izip gratis`, `qué es izip`, `alternativa a izip` |
| alternatives/image-size | MediaKit | `image size app` | `image size app iphone`, `image size app gratis`, `alternativa a image size` |
| alternatives/compress-videos-resize-video | MediaKit | `mejor app para comprimir videos gratis` | `app comprimir videos iphone`, `comprimir videos app gratis`, `app para comprimir videos iphone gratis` |
| alternatives/cloudconvert | MediaKit | `cloudconvert es seguro` | `cloudconvert es gratis`, `cloudconvert cómo funciona`, `cloudconvert o convertio` |
| alternatives/convertio | MediaKit | `convertio es seguro` | `convertio es gratis`, `convertio alternativa`, `para qué sirve convertio` |
| alternatives/handbrake | MediaKit | `alternativa a handbrake` | `handbrake alternativas`, `handbrake para qué sirve`, `handbrake comprimir video` |
| alternatives/wondershare-uniconverter | MediaKit | `uniconverter es gratis` | `wondershare uniconverter`, `uniconverter precio`, `uniconverter gratis` |
| alternatives/xnconvert | MediaKit | `xnconvert para qué sirve` | `xnconvert qué es`, `xnconvert mac`, `xnconvert iphone` |
| alternatives/hitpaw-video-converter | MediaKit | `hitpaw video converter qué es` | `hitpaw video converter para qué sirve`, `hitpaw video converter`, `hitpaw video converter gratis` |
| alternatives/alternativa-a-ilovepdf* | MediaKit | `alternativa a ilovepdf` | `ilovepdf es seguro`, `ilovepdf es gratis`, `ilovepdf es confiable` |
| alternatives/alternativa-a-smallpdf* | MediaKit | `smallpdf es gratis` | `smallpdf es seguro`, `alternativa a smallpdf`, `como funciona smallpdf` |
| alternatives/paste-app | Clippet | `paste app mac` | `paste app iphone`, `paste app`, `paste app ios` |
| alternatives/maccy | Clippet | `maccy qué es` | `maccy mac`, `maccy gratis`, `descargar maccy gratis` |
| alternatives/raycast | Clippet | `raycast qué es` | `raycast para qué sirve`, `raycast es gratis`, `raycast en español` |
| alternatives/pastebot | Clippet | `pastebot` | `pastebot iphone`, `pastebot mac`, `pastebot alternative` |
| alternatives/safari-video | OneHander | `video safari iphone` | `ver videos en safari iphone`, `pantalla completa safari iphone`, `controles de video safari iphone` |
| alternatives/brave-browser | OneHander | `brave navegador es seguro` | `brave navegador es gratis`, `brave navegador cómo funciona`, `brave navegador es confiable` |
| alternatives/video-lite | OneHander | `video lite para qué sirve` | `video lite es seguro`, `video lite cómo funciona`, `video lite iphone` |
| alternatives/yubepip | OneHander | `yubepip` | `yubepip app`, `yubepip iphone`, `yubepip ios` |
| alternatives/alternativa-a-aloha-browser* | OneHander | `aloha browser es seguro` | `aloha browser qué es`, `aloha browser para qué sirve`, `aloha browser gratis` |
| alternatives/habitica | Taskful Day | `habitica en español` | `habitica es gratis`, `habitica que es`, `habitica para que sirve` |
| alternatives/productive | Taskful Day | `productive app` | `productive app premium`, `productive app free`, `productive app for iphone` |
| alternatives/streaks-app | Taskful Day | `streaks app` | `streaks app iphone`, `streaks app free`, `streaks app ios` |
| alternatives/way-of-life | Taskful Day | `way of life app` | `way of life app premium`, `way of life app free`, `way of life app cost` |
| alternatives/habitnow | Taskful Day | `habitnow para iphone` | `habitnow iphone`, `habitnow ios`, `habitnow es gratis` |
| alternatives/alternativa-a-todoist* | Taskful Day | `alternativa a todoist` | `alternativa gratis a todoist`, `todoist es gratis`, `todoist para qué sirve` |
| alternatives/alternativa-a-structured* | Taskful Day | `structured app es gratis` | `structured app precio`, `structured app cómo funciona`, `structured app en español` |
| alternatives/alternativa-a-ticktick* | Taskful Day | `ticktick es gratis` | `ticktick precio`, `ticktick cómo funciona`, `ticktick en español` |
| alternatives/alternativa-a-tiimo* | Taskful Day | `tiimo es gratis` | `tiimo es de paga`, `tiimo precio`, `tiimo opiniones` |
| alternatives/alternativa-a-microsoft-to-do* | Taskful Day | `alternativa a microsoft to do` | `microsoft to do alternativas`, `microsoft to do es gratis`, `microsoft to do para qué sirve` |
| alternatives/countdown-star | Soon. | `countdown star app` | `countdown star widget iphone`, `alternativa a countdown star`, `countdown app iphone` |
| alternatives/tody | Whileback | `tody app` | `tody app gratis`, `tody app premium`, `tody app iphone` |
| alternatives/sweepy | Whileback | `sweepy en español` | `que es sweepy`, `sweepy gratis`, `sweepy app en español` |
| alternatives/days-since-app | Whileback | `days since app` | `days since app iphone`, `days since app alternative`, `days since app widget` |
| alternatives/last-time-tracker | Whileback | `last time tracker app` | `last time tracker`, `alternativa a last time`, `last time app` |
| alternatives/flow-free | Millrace | `flow free juego` | `flow free gratis`, `juego flow free gratis`, `flow free qué es` |
| alternatives/two-dots | Millrace | `two dots juego` | `two dots gratis`, `juego two dots`, `two dots conecta colores` |
| alternatives/kami-2 | Millrace | `kami 2` | `kami 2 game`, `kami 2 juego`, `kami 2 gratis` |
| alternatives/suika-game | Millrace | `suika game para iphone` | `suika game iphone`, `suika game gratis`, `suika game precio` |
| alternatives/threes | Millrace | `threes juego` | `juego threes`, `threes gratis`, `alternativa a threes` |
| alternatives/nonograms-katana | Tare | `nonogramas katana` | `nonograms katana`, `nonograms katana online`, `alternativa a nonogramas katana` |
| alternatives/baba-is-you | Tare | `baba is you iphone` | `baba is you free iphone`, `baba is you iphone review`, `alternativa a baba is you` |
| alternatives/dragonbox-algebra | Tare | `dragonbox qué es` | `dragonbox gratis`, `dragonbox español`, `dragonbox algebra` |
| alternatives/alternativa-a-lumosity* | Tare | `lumosity es gratis` | `lumosity precio`, `lumosity en español`, `lumosity para qué sirve` |
| alternatives/risk-global-domination | Sabres & Rails | `risk global domination` | `alternativa a risk global domination`, `juegos como risk para iphone`, `juego de estrategia sin internet` |
| alternatives/polytopia | Sabres & Rails | `polytopia en español` | `polytopia es gratis`, `polytopia qué es`, `polytopia precio` |
| alternatives/war-and-peace-civil-war | Sabres & Rails | `war and peace civil war` | `war and peace civil war app`, `war and peace civil war game`, `alternativa a war and peace civil war` |
| alternatives/civil-war-1863 | Sabres & Rails | `civil war 1863` | `civil war 1863 game`, `alternativa a civil war 1863`, `juego de la guerra civil por turnos` |
| alternatives/wikipedia-app | WanderWiki | `app wikipedia` | `app wikipedia sin internet`, `app wikipedia español`, `app wikipedia gratis` |
| alternatives/kiwix | WanderWiki | `kiwix en español` | `descargar kiwix en español`, `qué es kiwix`, `kiwix cómo funciona` |
| alternatives/wikiwand | WanderWiki | `wikiwand qué es` | `wikiwand`, `wikiwand app`, `wikiwand español` |
| alternatives/11pets | Pawza | `11pets app` | `11pets`, `11pets pet care`, `11pets pet care app` |
| alternatives/app-store-connect-web | AppMeta | `app store connect qué es` | `app store connect apple developer`, `app store connect login`, `app store connect api key` |
| alternatives/app-store-connect-app | AppMeta Pulse | `app store connect app` | `app store connect app analytics`, `app store connect app review`, `app store connect sales vs proceeds` |
| alternatives/revenuecat | AppMeta Pulse | `revenuecat qué es` | `revenuecat para qué sirve`, `revenuecat es gratis`, `revenuecat` |
| alternatives/alternativa-a-medidas-iphone* | Does It Fit? | `app medidas iphone` | `app medidas iphone cómo usar`, `para qué sirve la app medidas`, `medir con iphone cámara` |

## Tier 4 keywords (2026-12-23)

Research: `~/Downloads/githubcode/es-mx-tier4-research-2026-12-23.md` (Bing Mexico; Google suggest was blocked that day). Briefs: `_i18n/es-mx-tier4-brief.md`, `-review-brief.md`, `-notes.md`. `*` = Mexico-only post.
Queries that moved to a post: `frecuencia cardiaca en reposo` (from the Observa page), `cuántos días faltan para navidad` (countdown guide), `juegos de estrategia sin internet` (Sabres & Rails page), `tácticas de ajedrez` (Chessful page).

| Post | App | Primary query | Secondary queries |
|---|---|---|---|
| journal/how-many-steps-a-day-to-aim-for | EarnLock | `cuántos pasos al día` | `cuántos pasos al día hay que dar`, `cuántos pasos al día son recomendables`, `cuántos pasos al día para bajar de peso` |
| journal/how-long-to-rest-between-sets | LiftLog | `cuánto descansar entre series` | `cuánto tiempo descansar entre series`, `descanso entre series hipertrofia`, `tiempo de descanso entre series` |
| journal/choosing-a-strength-program-you-will-finish | LiftLog | `rutina push pull legs` | `rutina upper lower`, `rutina torso pierna`, `rutina push pull legs upper lower` |
| journal/when-to-deload | GymLogger X | `semana de descarga gym` | `semana de descarga gym como se hace`, `qué es la semana de descarga en el gym`, `cada cuánto hacer semana de descarga` |
| journal/rpe-and-rir-explained | GymLogger X | `rir gym` | `qué es rir en gym`, `qué significa rir en gym`, `rir en el gym` |
| journal/how-to-estimate-your-one-rep-max | GymLogger X | `calculadora 1rm` | `calcular 1rm`, `cómo calcular 1rm`, `calcular rm` |
| journal/sobrecarga-progresiva* | LiftLog | `sobrecarga progresiva` | `sobrecarga progresiva gym`, `sobrecarga progresiva ejemplos`, `sobrecarga progresiva en fuerza` |
| journal/cuantas-series-por-musculo-a-la-semana* | GymLogger X | `cuántas series por músculo a la semana` | `series semanales por grupo muscular`, `series efectivas por grupo muscular`, `tabla de series semanales por grupo muscular` |
| journal/cuantas-repeticiones-para-hipertrofia* | GymLogger X | `cuántas repeticiones para hipertrofia` | `número de repeticiones para hipertrofia`, `cuántas repeticiones hacer en el gym`, `repeticiones para fuerza` |
| journal/cuantos-dias-ir-al-gym* | GymLogger X | `cuántos días ir al gym` | `cuántos días a la semana ir al gym`, `cuántos días es recomendable ir al gym`, `cuántas veces entrenar a la semana` |
| journal/rutina-full-body* | LiftLog | `rutina full body` | `rutina full body gym`, `rutina full body 3 días`, `rutina full body principiantes` |
| journal/calentamiento-antes-de-entrenar* | GymLogger X | `calentamiento antes de entrenar` | `ejercicios de calentamiento antes de entrenar`, `calentamiento en casa antes de entrenar`, `calentamiento gym` |
| journal/dolor-muscular-despues-de-entrenar* | LiftLog | `dolor muscular después de entrenar` | `dolor muscular después del ejercicio`, `entrenar con dolor muscular`, `cuánto dura el dolor muscular por ejercicio` |
| journal/entrenar-al-fallo* | GymLogger X | `entrenar al fallo` | `qué es el fallo muscular`, `entrenar al fallo muscular`, `fallo muscular hipertrofia` |
| journal/cardio-antes-o-despues-de-pesas* | GymLogger X | `cardio antes o después de pesas` | `cardio antes o después de las pesas`, `hacer cardio antes o después de pesas`, `cardio antes o después de entrenar` |
| journal/10000-pasos-cuantos-km* | EarnLock | `10000 pasos cuántos km` | `cuántos km son 10000 pasos`, `cuántos pasos son un kilómetro`, `cuántos pasos son 5 km` |
| journal/apple-watch-hrv-without-a-baseline | Observa | `hrv bajo` | `hrv valor bajo`, `hrv bajo qué significa`, `vfc baja` |
| journal/how-to-sleep-after-a-night-shift | AfterShift | `cómo dormir de día` | `dormir de día después de trabajar de noche`, `cómo dormir después de un turno de noche`, `siesta antes del turno de noche` |
| journal/frecuencia-cardiaca-en-reposo* | Observa | `frecuencia cardiaca en reposo` | `frecuencia cardiaca en reposo normal`, `frecuencia cardiaca normal en adultos`, `frecuencia cardiaca en reposo por edad` |
| journal/frecuencia-cardiaca-al-dormir* | Observa | `frecuencia cardiaca al dormir` | `frecuencia cardiaca normal al dormir`, `frecuencia cardiaca dormido`, `frecuencia cardiaca baja al dormir` |
| journal/frecuencia-respiratoria-normal* | Observa | `frecuencia respiratoria normal` | `frecuencia respiratoria normal en adultos`, `frecuencia respiratoria normal en niños`, `frecuencia respiratoria normal por edad` |
| journal/oxigenacion-normal* | Observa | `oxigenación normal` | `oxigenación normal adulto`, `oxigenación normal en niños`, `oxigenación normal en adultos mayores` |
| journal/vo2-max* | Observa | `vo2 max tabla` | `vo2 max por edad`, `tabla de vo2 max`, `tabla de vo2 max hombres` |
| journal/zonas-de-frecuencia-cardiaca* | Observa | `zonas de frecuencia cardiaca` | `zona 2 cardio`, `frecuencia cardiaca máxima`, `zonas de frecuencia cardiaca por edad` |
| journal/sueno-profundo* | Observa | `cuántas horas de sueño profundo` | `cuántas horas de sueño profundo necesitamos`, `cuántas horas de sueño profundo es lo normal`, `sueño profundo y sueño ligero` |
| journal/sueno-rem* | Observa | `sueño rem` | `sueño rem significado`, `qué es el sueño rem`, `sueño rem y no rem` |
| journal/ciclos-del-sueno* | Observa | `ciclos del sueño` | `ciclos del sueño calcular`, `ciclos del sueño cuánto dura`, `qué son los ciclos del sueño` |
| journal/cuantas-horas-dormir-por-edad* | Observa | `cuántas horas dormir por edad` | `cuántas horas debemos dormir según la edad`, `cuántas horas debe dormir un adulto`, `dormir 6 horas es suficiente` |
| journal/apple-watch-presion-arterial* | Observa | `el apple watch mide la presión arterial` | `apple watch presión arterial`, `medir presión arterial apple watch`, `apple watch mide glucosa` |
| journal/consecuencias-de-trabajar-de-noche* | AfterShift | `trabajar de noche consecuencias` | `consecuencias de trabajar de noche`, `es malo trabajar de noche`, `trabajar de noche hace daño` |
| journal/ritmo-circadiano* | AfterShift | `ritmo circadiano` | `ritmo circadiano definición`, `ritmo circadiano humano`, `ritmo circadiano y sueño` |
| journal/cuanto-dura-el-efecto-de-la-cafeina* | AfterShift | `cuánto dura el efecto de la cafeína` | `cuánto dura la cafeína en el cuerpo`, `en cuánto tiempo hace efecto la cafeína`, `cuánto tarda en hacer efecto la cafeína` |
| journal/cuanto-debe-durar-una-siesta* | AfterShift | `cuánto debe durar una siesta` | `cuánto debe durar una siesta reparadora`, `cuánto tiempo debe durar una siesta`, `siesta de 20 minutos` |
| journal/turnos-rotativos* | AfterShift | `turnos rotativos` | `turnos rotativos que significa`, `turnos rotativos de 12 horas`, `turnos rotativos de 8 horas` |
| journal/jornada-nocturna* | AfterShift | `jornada nocturna` | `jornada nocturna en méxico`, `jornada nocturna ley federal del trabajo`, `jornada nocturna horas` |
| journal/reforma-40-horas* | AfterShift | `reforma 40 horas` | `reforma 40 horas cuando entra en vigor`, `reforma 40 horas dof`, `reforma 40 horas laborales méxico` |
| journal/jornada-acumulada* | AfterShift | `jornada acumulada` | `jornada acumulada imss`, `jornada acumulada fin de semana`, `jornada acumulada ley federal del trabajo` |
| journal/puppy-and-kitten-vaccination-schedule | Pawza | `calendario de vacunación perros` | `calendario de vacunación perros y gatos`, `vacunas para cachorros`, `primera vacuna de un perro` |
| journal/how-often-to-change-sheets-and-air-filters | Whileback | `cada cuánto cambiar las sábanas` | `cada cuánto se lavan las sábanas`, `cada cuánto cambiar las toallas`, `cada cuánto cambiar el cepillo de dientes` |
| journal/vacuna-quintuple-o-sextuple-perro* | Pawza | `vacuna séxtuple perro` | `vacuna quíntuple perro`, `vacuna puppy perros`, `que contiene la vacuna sextuple para perros` |
| journal/vacuna-triple-felina* | Pawza | `vacuna triple felina` | `vacuna triple felina para que sirve`, `vacuna triple felina con rabia`, `vacuna leucemia felina` |
| journal/vacuna-antirrabica-perros-y-gatos* | Pawza | `vacuna antirrábica para perros` | `vacuna antirrábica para perros y gatos`, `vacuna antirrábica gatos`, `cada cuánto vacunar a un perro contra la rabia` |
| journal/cada-cuanto-se-desparasita-un-perro* | Pawza | `cada cuánto se desparasita un perro` | `cada cuánto desparasitar a un perro`, `a qué edad se desparasitan los perros`, `desparasitar cachorros` |
| journal/cada-cuanto-desparasitar-a-un-gato* | Pawza | `cada cuánto desparasitar a un gato` | `cada cuánto se debe desparasitar un gato`, `a qué edad se desparasitan los gatos`, `cómo desparasitar a un gato` |
| journal/pulgas-y-garrapatas-en-perros* | Pawza | `garrapatas en perros` | `cómo quitar garrapatas a un perro`, `cómo eliminar garrapatas en perros`, `garrapatas en perros se pegan a los humanos` |
| journal/ehrlichia-en-perros* | Pawza | `ehrlichia en perros` | `ehrlichia en perros síntomas`, `ehrlichia en perros tiene cura`, `tratamiento ehrlichia perros` |
| journal/viajar-con-perro-en-avion* | Pawza | `viajar con perro en avión` | `requisitos para viajar con perro en avión`, `viajar con perro en avión volaris`, `viajar con gato en avión` |
| journal/registro-de-mascotas-cdmx-ruac* | Pawza | `registro de mascotas cdmx` | `registro de mascotas cdmx ruac`, `registro de mascotas cdmx es obligatorio`, `registro de perros cdmx` |
| journal/dias-festivos-2027* | Soon. | `días festivos 2027` | `días festivos 2027 méxico oficiales`, `días festivos 2027 méxico dof`, `días feriados 2027 méxico` |
| journal/calendario-escolar-2026-2027* | Soon. | `calendario escolar 2026-2027` | `calendario escolar 2026 2027 sep`, `calendario sep 2026 a 2027`, `calendario escolar 2026 2027 pdf` |
| journal/semana-santa-2027* | Soon. | `semana santa 2027` | `semana santa 2027 méxico`, `semana santa 2027 fechas`, `vacaciones semana santa 2027` |
| journal/cuantos-dias-faltan-para-navidad* | Soon. | `cuántos días faltan para navidad` | `cuántos días faltan para navidad en méxico`, `cuántos días faltan para navidad 2027`, `cuántas semanas faltan para navidad` |
| journal/lista-para-organizar-una-boda* | Soon. | `lista para organizar una boda` | `pasos para organizar una boda`, `lista para organizar una boda sencilla`, `checklist para organizar una boda` |
| journal/lista-de-maleta-para-viaje* | Soon. | `lista de maleta para viaje` | `lista para hacer la maleta`, `lista de viaje para hacer la maleta`, `lista de maleta de viaje` |
| journal/como-lavar-el-tinaco* | Whileback | `cómo lavar el tinaco` | `cómo lavar un tinaco`, `cada cuánto se lava un tinaco`, `cómo lavar una cisterna` |
| journal/rol-de-limpieza* | Whileback | `rol de limpieza` | `rol de limpieza de la casa`, `rol de limpieza semanal`, `rol de limpieza formato` |
| journal/cada-cuanto-cambiar-el-aceite-del-carro* | Whileback | `cuántos kilómetros cambio de aceite` | `cada cuánto se cambia el aceite`, `cambio de aceite sintético cada cuántos km`, `cada cuánto cambiar aceite del auto` |
| journal/mantenimiento-minisplit* | Whileback | `cada cuánto limpiar minisplit` | `cómo limpiar un minisplit sin desmontarlo`, `mantenimiento de minisplit`, `cómo dar mantenimiento a minisplit` |
| journal/cuanto-dura-un-tanque-de-gas* | Whileback | `cuánto dura un tanque de gas de 30 kilos` | `cuánto dura un tanque de gas de 10 kilos`, `cuánto dura un tanque de gas de 20 kilos`, `cuánto dura un tanque de gas estacionario` |
| journal/medidas-de-colchones* | Does It Fit? | `medidas de colchones` | `medidas de colchones en méxico`, `medidas de colchones en cm`, `medidas cama matrimonial` |
| journal/medidas-de-tv-en-cm* | Does It Fit? | `medidas de tv en cm` | `medidas de las tv en cm`, `medidas de una tv de 50 pulgadas en cm`, `tv de 65 pulgadas medidas en cm` |
| journal/medidas-de-puertas* | Does It Fit? | `medidas de puertas` | `medidas de puertas estándar`, `medidas de puertas de baño`, `medidas de puertas principales` |
| journal/como-medir-con-el-iphone* | Does It Fit? | `cómo medir con el iphone` | `medir distancia con iphone`, `medir altura con iphone`, `tomar medidas con iphone` |
| journal/find-every-recurring-charge | AllPaid | `cómo cancelar suscripciones` | `cómo cancelar suscripciones de mi tarjeta`, `cómo cancelar suscripciones de google play`, `cómo cancelar suscripciones de amazon` |
| journal/how-to-organize-bills-each-month | AllPaid | `cómo organizar mis pagos` | `organizador de pagos mensuales`, `tabla para organizar pagos`, `cómo hacer un plan de pagos` |
| journal/how-much-to-tip-in-the-us | RightSplit | `propina en estados unidos` | `cuánto dejar de propina en estados unidos`, `la propina en estados unidos es obligatoria`, `propina en restaurantes en estados unidos` |
| journal/what-an-iphone-app-can-actually-block | EarnLock | `cómo bloquear apps en iphone` | `como bloquear apps en iphone`, `bloquear apps en iphone con contraseña`, `bloquear apps en iphone con face id` |
| journal/resolutions-and-the-fitness-app-trap | Taskful Day | `propósitos de año nuevo` | `propósitos de año nuevo ejemplos`, `lista de propósitos de año nuevo`, `por qué no cumplimos los propósitos de año nuevo` |
| journal/cargo-apple-com-bill* | AllPaid | `apple.com/bill` | `cargo apple.com/bill`, `apple.com bill que es ese cobro`, `apple com bill cargo no reconocido` |
| journal/cancelar-domiciliacion* | AllPaid | `cancelar domiciliación` | `cancelar domiciliación bbva`, `cancelar domiciliación banamex`, `cómo cancelar una domiciliación` |
| journal/fecha-de-corte-y-fecha-de-pago* | AllPaid | `fecha de corte y fecha de pago` | `qué es la fecha de corte`, `fecha límite de pago`, `pago para no generar intereses` |
| journal/dias-inhabiles-bancarios-2027* | AllPaid | `días inhábiles bancarios 2027` | `días inhábiles bancarios 2027 méxico`, `días inhábiles cnbv 2027`, `cuándo no abren los bancos 2027` |
| journal/cuando-es-quincena* | AllPaid | `cuándo es quincena` | `cuando es quincena este mes`, `cuando es quincena 30 o 31`, `calendario de quincenas 2027` |
| journal/cada-cuanto-llega-el-recibo-de-luz* | AllPaid | `cada cuánto llega el recibo de luz` | `cada cuánto llega el recibo de luz cfe`, `qué meses llega el recibo de luz`, `cómo saber cuándo llega el recibo de luz` |
| journal/cuanto-se-deja-de-propina-en-mexico* | RightSplit | `cuánto se deja de propina en méxico` | `cuánto se deja de propina`, `es obligatoria la propina en méxico`, `propina 10 o 15` |
| journal/dividir-gastos-en-pareja* | RightSplit | `dividir gastos en pareja` | `cómo dividir los gastos en pareja`, `dividir gastos en pareja excel`, `cómo dividir gastos proporcionalmente` |
| journal/nomofobia* | EarnLock | `nomofobia` | `nomofobia significado`, `nomofobia consecuencias`, `adicción al celular` |
| journal/tiempo-de-pantalla-por-edad* | EarnLock | `tiempo de pantalla recomendado por edad` | `tiempo de pantalla niños`, `tiempo de pantallas en niños oms`, `tiempo de pantalla en bebés` |
| journal/codigo-de-tiempo-en-pantalla* | EarnLock | `código de tiempo en pantalla` | `código de tiempo en pantalla iphone`, `olvidé el código de tiempo en pantalla`, `cuál es el código de tiempo en pantalla` |
| journal/como-hacer-una-lista-de-pendientes* | Taskful Day | `cómo hacer una lista de pendientes` | `formato de lista de pendientes`, `cómo priorizar pendientes`, `lista de pendientes del trabajo` |
| journal/matriz-de-eisenhower* | Taskful Day | `matriz de eisenhower` | `matriz de eisenhower plantilla`, `matriz de eisenhower ejemplos`, `qué es la matriz de eisenhower` |
| journal/21-dias-para-crear-un-habito* | Taskful Day | `21 días para crear un hábito` | `en cuántos días se crea un hábito`, `en cuánto tiempo se crea un hábito`, `cómo crear un hábito` |
| journal/compress-a-video-for-email | MediaKit | `comprimir video para correo` | `comprimir video para enviar por correo`, `comprimir un video para mandarlo por correo`, `cómo enviar un video pesado por correo` |
| journal/iphone-clipboard-history | Clippet | `dónde está el portapapeles en iphone` | `cómo ver el portapapeles en iphone`, `cómo ver lo que copié en iphone`, `permitir pegar iphone` |
| journal/mac-clipboard-history | Clippet | `ver portapapeles en mac` | `cómo ver el portapapeles en mac`, `historial de portapapeles en mac`, `dónde está el portapapeles en mac` |
| journal/fullscreen-web-video-on-iphone | OneHander | `picture in picture iphone` | `picture in picture iphone youtube`, `picture in picture iphone no funciona`, `imagen dentro de otra iphone` |
| journal/puzzle-games-without-ads-or-lives | Millrace | `juegos sin anuncios` | `juegos sin anuncios gratis`, `juegos sin vidas`, `juegos de rompecabezas sin anuncios` |
| journal/offline-strategy-games-iphone-no-ads | Sabres & Rails | `juegos de estrategia sin internet` | `juegos de estrategia gratis sin internet`, `juegos de estrategia para iphone sin anuncios`, `juegos por turnos sin internet` |
| journal/30-chess-mistake-motifs | Chessful | `tácticas de ajedrez` | `tácticas de ajedrez para principiantes`, `ajedrez tácticas y estrategias`, `técnicas de ajedrez` |
| journal/comprimir-video-para-whatsapp* | MediaKit | `comprimir video para whatsapp` | `comprimir video para whatsapp gratis`, `comprimir video para enviar por whatsapp`, `cómo mandar un video pesado por whatsapp` |
| journal/cuanto-pesa-un-video-de-un-minuto* | MediaKit | `cuánto pesa un video de un minuto` | `cuánto pesa un video de 5 minutos`, `cuánto pesa un video de 10 minutos`, `cuánto pesa un video de 1 hora` |
| journal/convertir-mkv-a-mp4* | MediaKit | `convertir mkv a mp4` | `convertir mkv a mp4 sin perder calidad`, `convertir mkv a mp4 con vlc`, `convertir mkv a mp4 gratis` |
| journal/convertir-mov-a-mp4* | MediaKit | `convertir mov a mp4` | `convertir mov a mp4 gratis`, `convertir mov a mp4 sin perder calidad`, `convertir video de iphone a mp4` |
| journal/convertir-heic-a-jpg* | MediaKit | `convertir heic a jpg` | `convertir heic a jpg gratis`, `qué es un archivo heic`, `convertir heic a jpg windows` |
| journal/extraer-audio-de-un-video* | MediaKit | `extraer audio de un video` | `extraer audio de un video gratis`, `extraer audio de un video en iphone`, `extraer audio de un video mp3` |
| journal/unir-pdf-iphone-y-mac* | MediaKit | `unir pdf en mac` | `unir pdf en iphone`, `unir pdf con mac`, `cómo unir un pdf` |
| journal/reducir-tamano-de-pdf* | MediaKit | `reducir tamaño de pdf` | `reducir tamaño de pdf sin perder calidad`, `reducir tamaño de pdf a 2 mb`, `reducir tamaño de pdf gratis` |
| journal/abrir-archivo-rar* | MediaKit | `abrir archivo rar` | `abrir archivo rar en iphone`, `abrir archivo rar en mac`, `cómo abrir un archivo rar` |
| journal/convertir-foto-a-pdf-iphone* | MediaKit | `convertir foto a pdf iphone` | `pasar foto a pdf iphone`, `convertir imagen a pdf en iphone`, `cómo convertir una foto a pdf en iphone` |
| journal/reducir-peso-de-imagen* | MediaKit | `reducir peso de imagen` | `reducir peso de imagen jpg`, `reducir peso de imagen png`, `reducir peso de imagen sin perder calidad` |
| journal/quitar-metadatos-de-una-foto* | MediaKit | `quitar metadatos de una foto` | `cómo quitar metadatos de una foto`, `quitar metadatos foto`, `quitar metadatos a fotos` |
| journal/copiar-en-iphone-y-pegar-en-mac* | Clippet | `copiar en iphone y pegar en mac` | `portapapeles universal`, `portapapeles universal no funciona`, `cómo activar el portapapeles universal` |
| journal/pegar-sin-formato-en-mac* | Clippet | `pegar sin formato mac` | `cómo pegar sin formato en mac`, `comando pegar sin formato`, `atajo pegar sin formato mac` |
| journal/reglas-del-ajedrez* | Chessful | `reglas del ajedrez` | `reglas del ajedrez básicas`, `cómo jugar ajedrez`, `cómo se mueven las piezas de ajedrez` |
| journal/enroque-y-captura-al-paso* | Chessful | `captura al paso` | `captura al paso ajedrez es legal`, `comer al paso en ajedrez`, `enroque en ajedrez` |
| journal/jaque-pastor* | Chessful | `jaque pastor` | `jaque mate pastor`, `mate pastor ajedrez`, `jaque mate pastor paso a paso` |
| journal/aperturas-de-ajedrez* | Chessful | `aperturas de ajedrez` | `aperturas de ajedrez para principiantes`, `aperturas de ajedrez con blancas`, `aperturas de ajedrez con negras` |
| journal/tablas-en-ajedrez* | Chessful | `tablas en ajedrez` | `cuándo es tablas en ajedrez`, `tablas en ajedrez significado`, `rey ahogado` |
| journal/notacion-de-ajedrez* | Chessful | `notación de ajedrez` | `notación algebraica ajedrez`, `notación algebraica de ajedrez`, `notación de ajedrez en español` |
| journal/elo-en-ajedrez* | Chessful | `qué es el elo en ajedrez` | `elo ajedrez`, `elo en ajedrez y cómo se mide`, `elo ajedrez niveles` |
| journal/acertijos-de-logica-con-respuestas* | Tare | `acertijos de lógica con respuestas` | `acertijos de lógica`, `acertijos de lógica difíciles`, `acertijos de lógica matemática con respuesta` |
| journal/guerra-civil-estadounidense* | Sabres & Rails | `guerra civil estadounidense resumen` | `guerra civil estadounidense causas`, `cuándo fue la guerra civil estadounidense`, `guerra civil de estados unidos` |

## Screenshots

es-MX sets are already in the repo for 23 apps. MediaKit, Mockly and OneHander show the English set.

## Tells to cut in Mexican Spanish (TRANSLATION.md 8.2, plus what reviews find)

Stock phrasing: «En el mundo actual», «En la era digital», «Sumérgete», «Adentrémonos», «Es importante destacar que», «Cabe
mencionar», «juega un papel fundamental», «sin lugar a dudas», «En resumen», «no solo … sino también», «Ya sea que … o …»,
«Descubre cómo», «lleva tu … al siguiente nivel», «potencia tu», «optimiza tu rutina», «solución integral», «experiencia fluida»,
«sin complicaciones», «de manera eficiente», «al alcance de tu mano», «dile adiós a», «robusto», «todo en un solo lugar».
Translationese: chains of gerunds from English -ing («permitiendo», «ofreciendo»); «hacer sentido» (popular in Mexico, avoid:
«tener sentido»); «tu/tus» before every noun where Spanish uses the article; passive «es sincronizado» for «se sincroniza»;
«realizar» for «hacer»; «poseer» for «tener»; «el mismo» as a pronoun; «aplicar» for "apply" in "does not apply"; «eventualmente»
for "eventually"; «removido» for "removed" («eliminado»); «accesar»; any Spain form from the list above.

From the home, hub, about, support and transparency review (2026-12-23): «hacer su trabajo» for "for their job" («para lo que hacen»);
«cubren» for "cover" («hay apps de…»); «una X a la vez»; «recibos» alone in a list reads as receipts («control de pagos»); «análisis»
for analytics SDKs («analítica»; «análisis» is for app features); «se pagan desde el principio» for paid up front («antes de
descargarlas»); «pasa solo» («pasa automáticamente»); a title that answers "best apps?" with our own name (a claim the English lacks).
From the privacy review: «únicamente» («solo»); «como» for "including" («incluidos»).
From the utility and developer app reviews: «vivir en» for "live, sit in"; «trae de vuelta»; «cambia de punto» for seek; «a un atajo de
distancia»; «lado por lado» for "for each side" («medida por medida»); «sale» for "expires" («se borra»); «localizaciones» for
localizations («versiones de idioma»; AppMeta and Mockly keep it as Apple's developer term); «lleva X a tu iPhone».
From the puzzle and strategy reviews: «sobre el tablero» for "above" («arriba del tablero»); «te gana» for "earns you"; «pesos» for hung
weights (reads as money: «pesas»); «calculado por ti» (reads "calculated by you"); «cuarto» near a number or «móvil».
From the health reviews: «medir contra» («comparar con»); «llamadas de red propias» («no se conecta a internet por su cuenta»); «con 14
días por delante» («los próximos 14 días»); «capaces» for "capable"; «se importa solo» («automáticamente»); «plataforma» (airport ramp).
From the everyday, money and board-game reviews: «cada pocas semanas» («cada tantas semanas»); «dónde viven tus datos»; «equipo» for
device; «Soon.:» and «Soon.,» (rebuild the sentence); «claves del banco» (sounds like CLABE: «contraseña»); «mazo» for a card deck;
«Sabe por qué perdiste» («Entiende»); «muy fuerte» for "strong" engine («potente»); «apenas» (in Mexico also "only just").

From the Tier 2 reviews (2026-12-23): «lo toma» for an app (feminine); «ir con atraso»; «el conjunto» for "the stack"; «cómo te sienta» (Spain); «suma X» for "adds X"
(«agrega»); «frente a tu línea base» («comparado con»); «una vez que lo permites»; «adivinanzas» for guessing («adivinar»: adivinanzas are riddles); «cada pocos minutos»; «la versión corta»;
«zona sin cobertura»; «el mejor de sudoku» («para»); «Soon.,» and «Soon.:» («Soon. (nuestra app)»); «durante los tiempos que definas» («en los horarios»); «citan» («mencionan»);
«app configurada» («que configuraste»); «avanzan solos» («automáticamente»).
«lado a lado»; «uno a uno»; «cuesta menos» for "easier"; «como invitado» («en modo invitado»); «tiene problemas sin conexión» for puzzles (reads "has faults offline").

From the Tier 3 reviews (2026-12-23): «SDK de analíticas» («analítica»); «el corazón de tu Apple Watch» (reads as the watch's heart); «construida alrededor»; «alimentar a
un coach»; «alternativa cercana»; «va detrás de una membresía»; «no se ha comprobado con» («no está probada con»); «filas» for purchase rows; «llegan llenas»; «coaches
con nombre»; «decida tu programación»; «cubre el registro»; «por tu cuenta, sin cuenta»; «X, mientras que Y» in every llms reason; «grabar DVD» (Mexico: «quemar»);
«límite de peso» for file size («tamaño»); «le queda a quien»; «quedan parejas»; «para ti» tacked onto a keyword; «te lleva ahí»; «Manifiesto» with a capital; «tocas
quién pidió» («marcas»); «cuenta suelta», «cenas sueltas»; «Sin cuenta» next to «cuenta» meaning the bill («sin registro»); «saldos continuos»; «por defecto» («de forma
predeterminada»); bare «registro» for a ledger («registro compartido», «registro de gastos»); «Según su página» opening every card (say it once in the section lead);
«gratis de descargar»; «app pulida»; «duermes siestas» («tomas»); «empieza donde termina el calendario»; «cargar» for carrying a device («llevar», «traer»); «semana de
prueba» beside a free trial; «no hay cuenta» («no necesitas cuenta»); «X sí es privada» after a competitor (implies a verdict); «por omisión»; «dejar atrás» for leave
behind; «cueste una caminata» without «le»; «Registro gratis» for free logging (reads "free sign-up": «Anotar es gratis»); «No se anuncia» for "not advertised" («No lo
menciona»); «descarga» alone for a deload week («descarga (deload)» at first mention); «proveedores» for vets («profesionales»); «ideas de programación» for training
plans; «te queda mejor»; «pasa solo a hoy» for carry over (reads "only": «pasa automáticamente»); «fuera de Apple» for non-Apple devices («dispositivos que no son de
Apple»); «según la fila de compra»; «se queda con el plan»; «Gratis permite…»; «[app] planea tu día» (the app plans for you: «con [app] planeas el día»); «día fallado»;
«Vida social» for "Social"; «vistas visuales»; «responden a las rachas»; «capa de RPG»; «se categorizan solos», «llegan solas» («automáticamente»); «vinculados a tu
identidad» («asociados con tu identidad», Apple's label); «más parecida» for "closest fit"; «la computadora responde» for "fights back" («contraataca»); «El modo X juega
la guerra»; «Los desarrolladores declaran estas etiquetas y pueden cambiar» (ambiguous subject); «se guarda sola»; «gente lejos»; «cubren eso»; «La Tody app» («la app
Tody»); «suma puntos» for extra credit; «lista» as a verb; «Nada de…/Cero…» after «si quieres…»; «datos asociados contigo» («con tu identidad»); «dedicado» for
specialized; «utilidad» for an app; «reproductor de contenido» («multimedia»); «sincronización profunda»; «por diseño»; «Extraer archivos» (add «comprimidos»); «escaneos»
(«documentos escaneados»); «para descubrir» without an object; «cuestionar» for "ask questions" («hacerle preguntas»); «archivo» for "archive" («copia»); «sin conexión de
verdad»; «App App Store Connect»; «alternativa privada»; «Grandes Maestros con nombre»; «entrenador fuerte»; «diagnosticar» a weakness; «va más allá en la
retroalimentación»; «lecciones en forma de juego de Magnus Carlsen»; «comprobado por máquina» («un programa comprueba»); «colección cerrada» («completa»); «plan de
estudios» for a puzzle game («temario»); «tú mismo» (gendered); «pistas» for both hints and clue cards («tarjetas ilustradas»); «pilas» for Stacks (batteries); «listas
negras» («listas de bloqueo»); «hasta diciembre de 2026» for "as of" (ambiguous); «usuarios intensivos»; «se llenan solos»; «profundidad en la Mac»; «teclas» for
on-screen keys («botones»); «a pantalla completa» («en pantalla completa»); «video de la web» («videos de internet»); «deja atrás y pestañas» (reads "leaves behind": name
the buttons); «quita el video de tu camino»; «sin conexión» («sin internet»); «los menos movimientos»; «casi fallos» for near misses; «caída con física»; «y contando»;
«Cambia…» for "they differ in"; «para que» for a consequence («con lo que»); «frente a tu línea base» («comparado con»); «pondera»; «detrás de una suscripción»; «se
explica sola»; «su página no lo anuncia» said of our own app.

From the Tier 4 reviews (2026-12-23 and 24), by topic (wrong → right):

Strength and steps: «miles altos» for "high thousands" → «antes de los 10,000 o cerca de esa cifra»; «pasar pasos a distancia» → «estimar la distancia»; «día de
escritorio» → «día de oficina»; «una meta que … no hace nada» → «no cambia nada»; «se siente como un precio justo o como un muro» → «que el bloqueo te parezca un precio
justo o un muro»; «a paso veloz» for a brisk walk → «a paso rápido»; «declaración de posición» for "position stand" → «posicionamiento»; «los curls se recuperan rápido» →
«de una serie de curls te recuperas rápido»; «el crecimiento siguió al volumen» → «dependió del volumen»; «descansos cortos y largos desarrollan músculo» → «se gana
músculo con descansos cortos y con largos»; «para que la siguiente serie no salga recortada» → «para completar la siguiente serie»; «En pocas palabras:» → cut; «cuatro
huecos seguros» for slots → «cuatro días seguros»; «tiempo entrenando» for training age → «el tiempo que llevas con cada ejercicio»; «muro social» → «feed social»; «somos
el estudio equivocado» → «no somos para ti»; «siempre que ya hayas cumplido 6 días antes» (reads six days ago) → «siempre que alguna vez ya hayas sostenido seis días por
semana»; «yo» in one paragraph and «nuestra app» in the next → «nosotros» throughout; "atletas de fuerza y físico" → "de fuerza y fisicoculturismo" (strength and
physique); "no frenó el músculo" → "no frenó el crecimiento muscular"; "Para quién encaja" (where it fits) → "Cuándo conviene"; "terreno perdido" (lost ground) → "un
retroceso"; "es una señal de recuperación" (recovery signal, reads as "you have recovered") → "te falta recuperación"; "topes de seguridad" (safety arms) → "barras de
seguridad"; "ataron el número a algo" (tied the number) → "ligaron el número"; "al 10 redondo" (flat 10) → "al 10 cerrado"; "va formando un registro de cuánto te cuesta
en kilos" → "con el tiempo sabes cuántos kilos mueves"; "elige un registro que tenga un campo" (a log) → "una app o un diario"; "topes de seguridad" → "barras de
seguridad"; "ayudante" (spotter) → "alguien que te asista"; "toma prestada una curva ajena, y el préstamo empeora" → "usa una curva ajena, y el error crece"; "fabrica un
progreso" (manufactures progress) → "verás progresos que nunca pasaron"; "Dale series" (feed it sets) → "Usa series"; «subir de peso» for the bar (also means gaining body
weight) → «subir la carga» or «subir el peso», in H1, FAQ and headings; «apenas 2 kg» → «unos 2 kg»; «mantenerte sano» (gendered) → cut; «Colegio Estadounidense» →
«Colegio Americano de Medicina del Deporte (ACSM)», «el ACSM»; “meta-análisis”, “meta-regresión” → “metaanálisis”, “metarregresión”; “el retorno de cada serie”, “sumar
series” (add) → “cada serie extra aporta menos”, “agregar series”; “un volumen bajo o moderado” suelto y “la carga manda sobre todo cuando” → frases con el dato; “Hay un
piso” → “hay un mínimo”; “La respuesta corta:”, “Escucha cómo te recuperas”, “si eres nuevo” → fuera; «Colegio Estadounidense de Medicina del Deporte» → «Colegio
Americano de Medicina del Deporte (ACSM)», masculine «el ACSM», as in the sibling posts; «repeticiones de sobra» → «en reserva»; «cabe en cualquier rincón» → «no pide
equipo»; «Ahora sí, el peso del día» → «ya con el peso del día»; «no inflan tu total» (which total?) → «no inflan ese número» after «volumen semanal de series»; «agujetas
leves» as the condition for training has no source → give what to lower and for how long; “Una lectura razonable:”, “Lo que sí importa es…” → frases directas; «el orden
pesa mucho menos» (pun beside «pesas») → «no encontraron que un orden sea mejor que otro»; «Diez mil pasos no miden lo mismo para todos, porque…» → open with the reason
(«El paso crece con la estatura, así que…»); «Para medir el tuyo» without a referent → «Si quieres saber tu cifra»; «el Apple Watch … marca» a question answered without
«Porque» → start with «Porque».

Health, sleep and shift work: «entrenar resistencia» for endurance (reads as resistance training) → «resistencia aeróbica»; «Para quien experimenta consigo» → «Si haces
experimentos contigo»; «quédate despierto hasta», «mantenerte dormido» (gendered) → «acuéstate a las 3 o 4 a.m.», «seguir durmiendo»; «pone la vara en» (sets the bar) →
«la referencia del NIOSH es»; «room-darkening shades»: «cortinas blackout» is what people buy in Mexico; «baja respecto del día y puede quedar bajo 60» → «puede bajar de
60»; «mira el HRV bajo» → «lee qué significa un HRV bajo»; «describe que», «calcula que» for a source that only states something → «según …» at the end of the sentence;
«apenas 6 horas» → «suman 6 horas»; «acertarle a» → «atinarle a»; one name per organisation: «National Sleep Foundation», never also «Fundación del Sueño»; «más
probabilidad» for an odds ratio → «más posibilidades»; «frente a quienes» → «la diferencia con quienes»; «cambios de conducta» → «de comportamiento» (NIGMS's own
Spanish); «sitúa el inicio», «el tamaño de la taza pesa mucho» → «empieza», «el tamaño del vaso cambia la cuenta»; «es la apuesta más segura», «un punto medio incómodo»,
«Un truco:» → plain statements.

Pets, dates and home: «cada pocas semanas» → «cada 2 a 4 semanas»; «se llenan solos» → «se llenan automáticamente»; «va fuera de la cuadrícula» → «de la tabla»; «sigue su
propio camino» → «va aparte»; «suma una nota» → «agrega una nota»; «Con la fecha enfrente» → «Con la fecha a la vista»; «lo que se recorre» → «lo que se va recorriendo»;
«combinar enfermedades» por «proteger contra»; «es otra historia» (muletilla); «gripe felina» (España) → «enfermarse de las vías respiratorias»; «lo decidirá él» (género
del veterinario); «se sale a buscarlos»; «dos momentos fuertes»; «SENASICA señala que», «el texto habla de» → verbo directo con la fuente enlazada; «La ley admite dos
lecturas», «Es nuestra lectura de la ley» → lo que dice la ley y lo que dice la autoridad, con fecha; "¿Fin de semana largo?" as a column heading → "¿Hace puente?" (the
word Mexicans search); "Aplica para las escuelas" → "Vale para las escuelas"; "descansos largos" → "puentes" / "descansos de tres días o más"; "arranca con el Domingo de
Ramos" → "empieza"; "fin de semana largo previo" → "fin de semana largo"; "Nochevieja" (Spain) → "fin de año"; "compras navideñas, cuenta con esa fecha como límite legal"
→ cut; «Con base en la NOM» repetido, «tómalo como referencia», «no una regla» → frase directa; «imprégnala en el cepillo» → «moja el cepillo en la cubeta»; «Las tres
filas que más se apoyan en fuentes» → «Tres de estas tareas tienen un plazo recomendado»; «De dónde sale: Propuesta» → «Sugerencia»; «sube a dos» → «dos si lo usan varias
personas»; «Hay un matiz en Mazda» → «Mazda agrega dos detalles»; «el sintético no autoriza por sí mismo a estirar el plazo» → «El sintético no siempre alarga el plazo»;
«aceite sintético completo» (calque of full synthetic in the manual) → «totalmente sintético»; «Las fuentes dan plazos parecidos…» (research voice) → cut; «cada pocas
semanas» → cut; «Hay dos avisos. El primero… El segundo…» → say each fact where it changes the estimate; «Es la cocina sola» → «si solo cocinas»; two sections with nearly
the same heading («Cómo medir un mueble antes de comprarlo», «Si vas a comprar un mueble») → one.

Money, screen time and planning: «cada quien cobra la suya y se cancela ahí» → «se cancela donde se cobra»; «(ejemplo)» after a figure → «Por ejemplo, …» / «Digamos que
…»; «El barrido» for "the sweep" → «para encontrar lo que falta»; “diga lo que diga el calendario”, “cada cobro entrega” → “de cada cobro salen”; “tratar el vencimiento
como la meta” (due date as the target) → “dejar el pago para el día del vencimiento”; “guarda el lado de los recibos” (holds the bill side) → “lleva la parte de los
recibos”; con las cuentas (the arithmetic) → con ejemplos; por reflejo (reflexive) → por costumbre; la propina sigue a la comida → cada quien aplica el mismo porcentaje a
lo que pidió; quien sostiene el celular → solo una persona necesita tener la app; «el estado del bloqueo vive en» → «el bloqueo se guarda en»; «levantar la pantalla» →
«activar la pantalla de restricción»; «la mitad equivocada del ciclo» → «no toca esa parte del problema»; «la escalera» for the ladder of exits → «las salidas»; «bloque
opaco» → «dato opaco»; «app de otra empresa» in every sentence → «app de terceros»; «no es una promesa de no hacerlo: no puede»; «la pared no es el producto. El precio
sí»; «dispositivo que dejaste atrás» → «que guardaste»; «más pulidas» → «acabado más cuidado»; never «pantalla de bloqueo» for the shield (reads as the Lock Screen) →
«pantalla de restricción»; “apretar tuercas” → “hacerte sentir mal al siguiente”; “Lo que publica este estudio” (estudio se lee como investigación) → “Qué hacemos
nosotros”; “No me burlo”, “mi queja”, “mi mejor consejo” → plural “nosotros”; «El monto no cuadra» kept; «Los sospechosos se reenvían» → «Los correos sospechosos» (reads
as suspects); «¿Con quién se cancela?» table header → «Quién lo cancela»; “tu estado de cuenta manda” → “la que cuenta es la de tu estado de cuenta”; “corren la fecha” →
“se recorre”; “No se indica” repetido en una tabla → quitar la columna; “dejar un pago en el aire” → “que un pago te caiga en día inhábil”; “La quincena se amarra al
calendario” → “sigue el calendario”; “Quien no cumplió el año” → “Si llevas menos de un año en ese trabajo”; qué meses te toca → qué meses te tocan; “Vale platicarlo” →
“Mejor platicarlo”; “No te pide registro, pero el registro vive en un solo iPhone” → “No necesitas crear una cuenta. … todo se queda en un solo iPhone”; «usar o alcanzar
tu celular» (calque of "use or access") → «usar tu celular o tenerlo a la mano»; «renunciar a la comodidad» → «perder»; «separar lo que se ha medido de lo que se repite»;
«cambian el entorno sin prometer curar nada»; «Las cifras pierden peso»; «mirar lo que desplaza» → «ver qué te está quitando»; «armar un plan»; «los ajustes» for iPhone
settings → «la configuración»; «momento de flaqueza»; «olvidado o por quitar» in a title → «qué hacer si lo olvidaste»; “Archivar las recibos” → “Archivar los recibos”;
“pasa solo a hoy” → “pasa automáticamente a hoy”; “Carro” (ejemplo) → “Auto”.

Files, clipboard, video and games: «Gmail cambia solo un adjunto» (reads "only") → «cambia automáticamente»; «un límite no recibe un archivo» → «no cabe un archivo en un
límite»; «una tasa holgada o apretada según el cuadro que debe llenar» → «que una tasa alcance o no depende de la resolución»; «así que manda el más bajo» next to «mandar
un correo» → «cuenta el más bajo»; «si no le atinó» for a program → «si no quedó como debía»; "una copia a la vez" → "solo la última copia"; "lo arme por ti" → "lo haga
por ti"; "el aviso de “Permitir pegar”" → "el aviso “Permitir pegar”"; "una búsqueda encuentra lo de la semana pasada" → "con una búsqueda encuentras lo que copiaste la
semana pasada"; "los atajos que llegan más lejos" (go further) → "los atajos para copiar y pegar"; "sumar un administrador" → "agregar"; "Más memoria" (reads as RAM) →
"Un historial más largo"; "Tu iPhone también" → "Lo que copias en el iPhone"; "Una rutina con el teclado" → "¿Cómo se usa un administrador con el teclado?"; «pone lado a
lado dos navegadores» → «compara dos navegadores»; «pensado alrededor de ella» → «hecho para eso»; «La causa son unas cuantas reglas» → «Todo eso viene de unas cuantas
reglas»; «a pantalla completa» → «en pantalla completa»; «quedaron fuera por diseño» → «los descartamos desde el diseño del juego»; «no las regresa» → «no las recupera»;
«Una partida falla» → «Cuando pierdes»; «ruta ganadora» → «un movimiento que lleva a ganar»; «juegos que juegan por turnos» → «son por turnos»; «Los seis de un vistazo» →
a question heading; «va a detalle»; «El modo Estrategia juega toda la guerra» → «En el modo Estrategia, toda la guerra se juega…»; skewer → "enfilada" (the app says
"Pinchos", so "también se le dice pincho" once), never "rayos X": in the app that is another theme, "Ataques de rayos X" (attack through a piece); back-rank mate → "mate
del pasillo" (once "o de última fila"); smothered mate → "mate de la coz" (the app says "Mate ahogado", which gets confused with "rey ahogado"); fork → "horquilla", with
"tenedor" at first mention; pin → "clavada" (absoluta / relativa); discovered attack → "ataque a la descubierta", "jaque a la descubierta"; deflection → "desviación";
overload → "sobrecarga"; outpost → "puesto avanzado"; pawn break → "ruptura"; passed pawn → "peón pasado"; promotion → "coronación", "casilla de coronación"; stalemate →
"(rey) ahogado"; "fila" for queue in a chess text (reads as a rank) → "lista"; "los más fáciles de atacar" for mistakes → "de corregir"; "la salida del motor" (engine
output) → "el motor por sí solo"; "te comiste el reloj" → "gastaste demasiado tiempo"; «la ayuda no se pone de acuerdo» as an opening → give the usable rule first; «no
hay una cifra de Apple en esas páginas», «la columna reproduce lo que publica Apple» (research-report voice) → state the fact and link it; «se crea solo», «se guardan
solos» → «automáticamente»; «el camino pasa por» → «se hace en»; «la guía de Apple no describe una función para» → give the steps; «El precio suele pagarse en la nitidez»
→ «Las imágenes pueden perder nitidez»; «achicar pensando en leerlo» → «reduce»; «Que lo puedas abrir sin instalar nada depende del aparato en el que lo recibiste» → say
which devices; «No promete borrar la fecha» → «Eso quita solo el lugar»; «conservan lo suyo» → «conservan su ubicación»; "das Comando + V" → "presionas"; "equipo" for a
device → "dispositivo"; "No es una app ni una pantalla…: …" (not X but Y) → "No tiene app ni pantalla propia"; "La tecla Alt hace de Opción" → "presiona Alt en lugar de
Opción"; "que … sobrevivan" cut; "la columna va de la a a la h" → letters in bold; "Dama" → "Dama o reina" once, then dama; "I adjust" → "compongo" (Spanish text of the
Laws), not "acomodo"; moves without a space after the number (1.f3 e5 2.g4 Dh4#), as in the other chess posts; "el derecho se pierde" → "pierdes el derecho"; "solo lo
frenan por ahora" → "solo lo impiden mientras duren"; "aunque den pie a discusiones" (unsourced filler) → cut; “el patrón sigue vivo” → “ha ocurrido”; “el alfil mira a
f7” → “apunta a f7”; “el rival gana tiempo mientras la persigue” → “saca piezas mientras la ataca”; “10 ideas” en seo.title → “10 para empezar”; “disputar d4 desde un
costado” → “pelear por d4 con el peón c”; “jugada silenciosa” → “jugada que no dé jaque”; “se aplica sola” → “es automática”; “sin capturas ni peones” → “sin capturas ni
movimientos de peón”; "a.p." is the FIDE Spanish abbreviation for en passant; "e.p." is the English one (enroque-y-captura-al-paso writes "e.p."); ellipsis before a Black
move: "5…Ah5" (as in jaque-pastor and aperturas), not "5... Ah5"; "ganar la calidad" = win the exchange; "si eres nuevo", "eres adulto" (gendered) → "cuando acabas de
entrar a la lista", "más de 18 años"; "puntuación" is the word, "rating" allowed after "puntuación, o rating"; Chessful's label is "rating"; "móvil" is allowed for the
hanging mobile (Tare's own page); at first mention "móvil colgante"; «hizo de prohibir la esclavitud su bandera» → «con la prohibición de la esclavitud… como tema
principal»; «Juega la guerra en el mapa» as the heading after a history of the war → «Un juego ambientado en la Guerra Civil»; millas → km.

Decisions shared by all posts: Colegio Americano de Medicina del Deporte (ACSM), masculine «el ACSM»; tinaco «al menos cada 6 meses»; chess: horquilla (tenedor at first mention), clavada, enfilada
(pincho once), ataque a la descubierta, desviación, mate del pasillo, mate de la coz, rey ahogado, «a.p.», moves in Spanish letters without a space after the number; the app Medición (not Medidas, which is
Spain's name); a site that refuses automated requests (cdc.gov, cfe.gob.mx, imss.gob.mx, lichess.org …) is never a source, not even through a copy: a Mexico-only post that needs it uses another source or drops the claim.

**Shared sentences, one form on every app page:** one-time price on a plan card «{P_LIFETIME} una vez» (longer labels push the last card past the page margin) · «Precios del App Store de México, en pesos mexicanos; en otros países, el App
Store muestra tu moneda local al pagar.» (no «MXN» on a page: `i18n.py check` treats a currency code as a typed price; the label «Precio (MXN)» carries it) · «Apple gestiona los reembolsos con el proceso habitual del App Store.» · «modo de vuelo» ·
«sin internet» · «versión gratis» · App Store labels «No se recopilan datos», «Datos usados para rastrearte», «Datos no asociados con tu
identidad» · App Store Connect: «Usuarios y acceso», «Integraciones» (English in parentheses at first mention).

## For a native reader

- «API con motivo obligatorio»; «Reporte de transparencia, con pruebas» (for "Receipts"); «software tranquilo».
- «hoja de estampillas» for the stamp sheet, and whether «timbre» (the everyday Mexican word) reads better than «estampilla».
- «jalón» for pull, «colocación» for a shogi drop, «sets» of board and stones, «Acoplar» for Flatten, «directriz 2.3.3», «exigirte» for push,
  «despintado», «se te antoja», «folios», «Dale seguimiento», «próximo vencimiento», Observa's eight «(en inglés)» in a row.
- «preparación» for readiness; «rol de turnos» versus «calendario de turnos».
- Whether «Precio (MXN)» in the details table looks natural next to «Gratis».
- Tier 2: «cuando algo rebasa su tiempo habitual», «cuando traes muchas cosas encima», «captura inicial», «se te va», «dar seguimiento a mi recuperación», «enlazar» for pairing,
  «rompecabezas de fichas» (could suggest a jigsaw), «despejar la caja», «El detalle es que…», «ganarte tus apps», «saltártelo», «regulador» (Apple's word).
- Tier 2 board games: «última fila débil», «horquillas de colocación», «partidas clasificatorias», «se brinca»; «La edición para México», «Para sacarle provecho a la app Salud».
- Tier 3: «asesoría en la nube que gire en torno a ella», «¿hoy te exiges o te recuperas?», «sale más barata», «rendirle cuentas» (community accountability), «dale un
  vistazo a», «Ya te hartaste de las suscripciones», «empareja los nombres de los ejercicios», «ajustar a detalle», «en privacidad empatan», «opción perpetua», «el súper
  de las fiestas» (holiday grocery run), «quedar a mano», «no tiene caso meterla», «deja saldada una sola», «próxima entrada» for shift start, «bajones de energía»,
  «Desbloqueo con movimiento», «la llave es moverte», «en lo que toca a apps», «descarga (deload)», «bloque de pico de forma», «te baja la carga», «échale un vistazo»,
  «de pago» or «de paga»; «Ahí promedia 4.9 de 5», «te sabe a pequeño fracaso», «te juegan en contra», «un día se te va», «palomear», «recibos de única vez», «Los
  recurrentes se repiten desde cada semana hasta cada año», «pay to win» in English, «partidas clasificatorias», «mosquete estriado», «Una guerra conocida», «Pass &
  Play», «app tipo last time tracker», «qué tanta falta hace cada tarea», «Juego o calma», «gestor» or «administrador de archivos», «censurar» for redact, «aplicar OCR»,
  «no le encontramos app», «permisos de acceso (entitlements)», «ingresos registrados», «descargas ya sin reembolsos», «mazo», «te vuelve a poner los que fallas»,
  «ajedrecistas con título», «te sales de la teoría», «brazos nivelados», «temario», «recorte» for a Pastebot clipping, «lanzador (launcher)», «Pide macOS 26», «poner a
  flotar», «temporizador de sueño», «vista de lectura», «activada de inicio», «calcomanía “Perfecto”», «aspectos (skins)», «para rato», «cruzar los dedos», «¿Cuánto sueño
  debo?», «¿Voy dentro de lo saludable?», «si el estrés te rebasa», «le salen muy bien».
- Tier 4: «por qué pagar con movimiento» (link text): does it read naturally?; «fondos» for dips and «compuestos» as a noun for compound lifts: do
  both read naturally in a Mexican gym?; «con todo y el martes en que sales de la oficina», «plan chueco», «a duras penas», «cortar a la segunda»;
  "volver a apretar" (push again), "sentir el cuerpo molido" (beaten up), "recórrela una semana"; "sacó a duras penas la última", "al 10 cerrado",
  "número borroso"; "bloque de puesta a punto" for a peaking block; "llegar con descanso"; «se atoran antes», «acabar sin poder moverte», «te salen
  mal» for sets with poor form; “se enciman” para filas que se traslapan; “volumen adaptativo máximo” para MAV; “castiga más las articulaciones”;
  “ardor molesto”; “torso y pierna” o “tren superior e inferior” para el reparto de 4 días; «se queda abajo a propósito», «ponerle peso a la barra»,
  «el ardor normal del músculo»; «series de aproximación» and «las aproximaciones» for warm-up sets; «Toques de talón al frente» for heel digs;
  «quedan bajo más esfuerzo los ligamentos y tendones»; «orina café rojiza o color té»; “si le atinaste”; “se te quede a medio camino”; «andar en
  bicicleta» and «al correr» for cycling vs running; «Dos momentos libres en el día»; «zancada» = two steps, «paso» = one: does a Mexican reader keep
  them apart as the post explains?; «compara tu día de hoy con tu propio valor normal»; «se viene una enfermedad»; «guardapolvo» for a draft stopper;
  «siesta profiláctica»; «Eso se platica con tu médico»; «un pulso acelerado» as a synonym of «frecuencia cardiaca acelerada»; «95% central» for the
  2.5th to 97.5th percentile; « polipnea » next to « respiración rápida »; « ventilan en promedio 29% más » ; « hace un quejido al respirar » for
  grunting in a child; «zonas de frecuencia cardiaca a detalle», «quema de grasa» for fat oxidation; «atinarle al minuto de la alarma»; « baumanómetro
  » without explaining it; « refresco de cola »; «tomar un camión» for the bus; «hubo que detenerlos antes por seguridad»; «pega más hacia el este»;
  «desfasados»; «ocho conductores de tráiler»; «se quedan con 30»; “razón de momios”; “desvelarse”; “el personal de jornada de 8 horas que la acumula
  de noche”; «piquete», «pensión» y «estética canina» para boarding y grooming; «piquete» para la inyección; «renglón de la cartilla»; «escurrimiento
  nasal»; «piquete»; «rasguñó con los colmillos» (la fuente dice «arañazos con colmillos»); «zorrillo»; «estética canina» for the groomer; «le bastan
  1 o 2 desparasitaciones al año»; «lo limpie otra persona»; «gato de interior»; «cacharros», «pegado a la piel», «avisa al veterinario»; «un curso de
  varias semanas» for a course of treatment; «le dicen “la enfermedad de la garrapata”»; «que te pueden dejar en tierra», «deslinde de
  responsabilidad», «perros chatos»; «escáner pegado al pelaje», «dar de baja el registro»; "la ley no da el viernes 17", "te da el día por su
  cuenta"; "quedan justo los 185 días", "descarga administrativa"; "remonta al Concilio de Nicea", "El Viernes Santo también se ayuna"; "no te da
  puente", "resta la fecha a 25"; «Dejar a una persona de confianza a cargo de los proveedores»; «Ojo con el desodorante en aerosol», «rastrillo»,
  «curitas»; fuentes: la página de la UMA del INEGI y sirme.sre.gob.mx respondieron con captcha; no se usan. La del INEGI se reintentó una vez con
  --js antes de ver el captcha. sirme.sre.gob.mx quedó en refused.txt; el boletín EMAT del INEGI (post de boda) se había abierto sin captcha; «por
  ratos», «temporada de secas», «medio vacía»; «lo que junte agua», «zoclos»; «ralentí» or «marcha en vacío» (the manuals use both); «cochera»; «a
  cada rato»; «el interruptor se bota seguido»; H1 changed so it holds the query: «Cada cuánto limpiar el minisplit y qué mantenimiento puedes hacer
  tú»; «prendidos» for burners, «hornillas» next to «quemador», «a ras del suelo», «cargar el estacionario»; «el queen», «el king» (colchón) y «la
  queen», «la king» (cama) conviven en la página: ¿suena natural?; “paso libre” y “hoja” (de la puerta): ¿se entienden sin explicación?; jlint's
  «piso» lines are the floor, as Apple Mexico writes it («desde el piso hasta su cabeza»); «parejo con el piso», «jaladeras»; «una cancelación que no
  quedó»; “cobro” para el día en que te pagan; “recibos domiciliados”; «A quien batalla a una hora y en un lugar concretos», «lo que te jala», «en
  pleno antojo»; “te va a pesar en febrero”, “por muy poco no llegaste a tu meta”; «De entrada muestra los últimos 90 días»; «exige tu acuse», «Ojo
  con el último punto»; “se recorre al siguiente día hábil” para una fecha límite; “cierran once fechas”; “el hábil anterior” en la tabla; “ir a la
  mitad” para 50/50; «pila» and «saldo» for a phone in a health text; «echarle toda la culpa al teléfono»; «subir de peso», «te topas con» for risks
  teenagers meet online; «háblenlo» in a table cell; “te atoras en el tercer renglón”; “reacomodar carpetas”, “espera callado”; “palomear”, “papitas”;
  "el pegado" as a noun; «darle play» as the running verb, and «arrancar sin sonido» for muted autoplay; «de paga» and «de pago» both appear on our
  Mexican pages (themes, games); this post uses «de paga»; "pincho" for a skewer and "mate del pasillo" (es.wikipedia also gives "del tubo", "de
  casita"): which one does a Mexican club player say?; «cómo bajarle el peso a un video», «un archivo chico»; H1 «de un minuto, de 5, de 10 y de 1
  hora»; "recodificar" and "remux" as the working terms (bold at first use): natural for a Mexican reader?; “Piénsalo dos veces si es una
  identificación o una foto familiar”; “Un extractor en línea” for an online audio extractor: natural?; «páginas salteadas»; «la casa de WinRAR»; «te
  ahorras la foto»; «se comió una orilla»; “si no exageras” for moderate compression; «Eso borra el lugar» for location data; the remapping was not
  tried on a Mac; jlint's "Todas las aplicaciones" is Apple's own label; "brincar" for a knight jumping over pieces: natural in Mexico, or "saltar"?;
  “posiciones agudas” (en México también se oye “filosas”); “reclamo” para “claim” (el texto de la FIDE en español dice “reclamación”); "las negras se
  la comen" next to "capturan": same register as reglas-del-ajedrez; "Clase A, Clase B" for Elo's 1978 categories: does a Mexican club player say
  "primera, segunda fuerza"?; "pasa a él tres del lado ligero", "la balanza la señala" in the 12-coin steps: clear when read aloud?; «Guerra Civil
  estadounidense» with capitals in prose as the sheet says; lowercase in the keywords only.
