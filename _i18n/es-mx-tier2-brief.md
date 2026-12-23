# Writer brief: Spanish (Mexico) Tier 2 (guides and audience pages)

Never published (`_i18n` is excluded from the build). `<scratch>` is given in your task; the repo worktree is `<scratch>/wt/`.
**Read `_i18n/es-mx-writer-brief.md` and `_i18n/es-mx.md` first and follow all of both** (register, vocabulary, typography, house rules,
tells, copy-editing skill). This file adds what is different for Tier 2; where they disagree, this file wins.

## Your inputs

- The ENGLISH source page (`guides/<slug>.html` or `for/<slug>.html`): it holds the facts and the sections.
- The BRAZILIAN page with the same path under `pt-br/`: STRUCTURAL template only (Liquid, JSON-LD skeleton, card and table markup, how links
  and tokens are written). Start from a copy of it and replace every Portuguese string by text you write from the ENGLISH page. It carries
  Brazil's prices, ratings and competitors: replace them all by Mexico's. It was corrected after review, so where Brazil's text differs from the
  English on a FACT (not on a Brazilian market fact), the known English errors below usually explain it. Never open anything under `es/` (Spain).
- `~/Downloads/githubcode/es-mx-tier2-research-2026-12-23.md`: your page's row in « Proposed pages », and the G lines for your queries.
- `<scratch>/src/desc/<App Store id>.txt`: Mexican store name, ratings, minimum iOS, purchase rows and full listing of every competitor.
- The Mexican app pages of our own apps your page names (`es-mx/apps/<slug>/index.md`): reuse their reviewed wording and feature names.

## Pages

| Page (file under `es-mx/`) | Primary query | Questions people ask (Google Mexico), for the FAQ where our facts answer them |
|---|---|---|
| guides/best-chess-apps-iphone.html | mejor app de ajedrez | ¿Cuál es la mejor plataforma para jugar ajedrez?, ¿Qué es mejor, Lichess o Chess.com?, ¿Cuál es el mejor juego para aprender ajedrez? |
| guides/best-logic-puzzle-games-iphone.html | mejores juegos de lógica | ¿Qué juegos puedo jugar para mejorar mi lógica? (no cognitive claims) |
| guides/workout-app-without-subscription.html | app para el gym gratis | ¿Cuál es la mejor app de gym gratis? |
| guides/bill-tracker-without-bank-connection.html | app para organizar pagos | ¿Cuál es la mejor app para controlar gastos? |
| guides/best-xiangqi-apps-iphone.html | ajedrez chino online | |
| guides/best-shogi-apps-iphone.html | shogi online | |
| for/shift-workers.html | trabajar de noche | ¿Cuántas horas se debe dormir si trabajas de noche? only if the English answers it |
| for/apple-health-power-users.html | mejores apps de salud para apple watch | ¿Qué apps debo descargar para mi Apple Watch? |
| for/calm-productivity.html | mejores apps de productividad | |
| for/offline-games.html | juegos sin internet para iphone | ¿Qué juegos puedo jugar sin wifi? |
| guides/limitar-tiempo-de-pantalla-iphone.html (local-only) | cómo limitar el tiempo de pantalla en iphone | ¿Cómo limitar el tiempo de pantalla?, ¿Cómo bloquear apps en iPhone por tiempo? |
| guides/como-poner-cuenta-regresiva-en-iphone.html (local-only) | cómo poner cuenta regresiva en iphone | ¿Cómo poner una cuenta regresiva en la pantalla del celular? |
| guides/app-calendario-de-turnos.html (local-only) | app calendario de turnos | ¿Cuál es la mejor app para controlar los turnos de trabajo?, ¿Cómo hacer un calendario de turnos?, ¿Cómo son los turnos de 24 por 48? |
| guides/index.html, for/index.html | hubs | second wave |

A title that ranks for «mejor app …» is fine; a claim that ONE app is the best needs the same condition the English gives («para …»). Titles: no
year, no «honesto», no «guía definitiva», no typed "Updated …" line.

Primary queries that belong to app pages, never yours in `seo.title` or `seo.keywords`: analizar partidas de ajedrez, app de ajedrez, tácticas de ajedrez
(Chessful); juegos de lógica alone, juegos de lógica para adultos (Millrace); rompecabezas de lógica, juegos de ingenio (Tare); app para rutinas de gym,
app para el gym alone, app gym sin suscripción (LiftLog); app gym apple watch (GymLogger X); recordatorio de pagos, control de pagos (AllPaid);
ajedrez chino, xiangqi alone (Xiangqiful); ajedrez japonés, shogi alone (Shogiful); hrv apple watch, app de sueño para apple watch (Observa); app para turnos
de trabajo, rol de turnos alone, dormir de día y trabajar de noche (AfterShift); app para organizar el día, agenda diaria (Taskful Day); app para bloquear
apps, bloquear apps iphone, bloquear instagram (EarnLock); app cuenta regresiva, widget cuenta regresiva iphone (Soon.); juegos de estrategia sin internet
(Sabres & Rails); app tareas del hogar (Whileback). A mention in body text is fine. `seo.keywords`: 5 to 8 real queries from the G lines, with their accents.

## Competitors: Mexican data only

- List only apps sold in Mexico. NOT sold: Rocket Money, Monarch, Copilot, Fintonic, Tiantian Xiangqi. Drop them and every sentence that depends on
  them. Never a US, Brazilian or other country's number.
- Ratings: only from `desc/<id>.txt`: «En el App Store de México tiene 4.9 de 5, con 54,828 calificaciones». Check date once per page: «(App Store de
  México, consulta del 23 de diciembre de 2026)». Fewer than 20 ratings: no rating sentence.
- Competitor prices: only purchase rows or the price in `desc/<id>.txt`, typed exactly as there: `$1,499.00`. A period («al mes», «al año») only where the row's
  name says so. Several rows for one product: «desde $69.00». Say ONCE per page, near the first price or table, the shared sentence «Precios del App
  Store de México, en pesos mexicanos.» Never type «MXN», «USD» or a price followed by «pesos». An English dollar figure without a Mexican
  row: drop the number, keep the qualitative fact. Never convert.
- Workout guide, ten-year box: lowest monthly price × 120, inputs stated: Strong $95.00 → $11,400.00; Hevy $59.00 → $7,080.00; Fitbod $159.00 → $19,080.00.
- No arithmetic on OUR prices, ever; those come only from tokens (`{P_MONTHLY@slug}`, single braces).
- Feature claims about a competitor: only what the English page says, or what its own Mexican listing says (then attribute: «según su página del App Store»).
  Never describe an app as tested by us. A listing's «puede» stays «puede».
- Store links: `https://apps.apple.com/mx/app/id<ID>`. Competitor names as in English; the Mexican store title once where it helps a reader find it
  («en el App Store de México aparece como “Ajedrez - Jugar y Aprender”»).

## Links

- Every internal link through `{% include l.html url="/guides/…/" %}` with the `l_en` marker pattern of the Brazilian page: it picks the Mexican page when it
  exists, else English with «(en inglés)». Comparisons and journal posts stay English this way, automatically.
- Hard links ONLY to the three local guides: `/es-mx/guides/limitar-tiempo-de-pantalla-iphone/`, `/es-mx/guides/como-poner-cuenta-regresiva-en-iphone/`,
  `/es-mx/guides/app-calendario-de-turnos/`.
- The Brazilian page hard-links Brazilian posts and comparisons (`/pt-br/journal/…`, `/pt-br/alternatives/…`). They have no Mexican twin: use the ENGLISH
  source's own link through l.html, or drop the sentence that only exists to carry the link.

## Known problems on the English pages: don't copy them

- `dateModified` from `page.last_updated`; `datePublished` 2026-12-23.
- Chess: leave out "our own testing on iPhone, June 2026" (the table comes from public listings). No Chessis card. Chessable offline: its listing offers
  downloaded courses with PRO.
- Xiangqi: Best XiangQi gets no puzzle count unless its listing gives one; Xiangqi One's offline play and Xiangqi.com's subscription follow their listings.
- Logic: Millrace levels can have several solutions; never say every Millrace level has exactly one answer. Tare's counts: only what `es-mx/apps/tare/index.md`
  says. DragonBox needs a Kahoot! Kids subscription after a trial, per its listing. Say «nuestro» / «nuestra app» each time Tare or Millrace is recommended.
- Workout: Strong's listing only states a routine limit on free: claim nothing more about its paywall. Hevy: no claim about export needing Pro. No opinion on what
  Caliber's price pays for. LiftLog is NOT free: 7 days, then one purchase; GymLogger X logs for free, Pro optional.
- Shogi: one wording for Shogi Wars and the Japan Shogi Association, only as strong as its listing. Kanazawa gets its store link.
- Bills: platforms through `{PLATFORMS@allpaid}` / the app-facts pattern; no unsourced claims about aggregators.
- Apple Health: one short «No es consejo médico» line, as the Brazilian page has.
- Taskful Day's free limit exactly as `es-mx/apps/taskful-day/index.md` words it (50 tasks in total).
- Clippet, Millrace, MediaKit: feature wording from their Mexican app pages.
- **AfterShift (new, 2026-12-18):** an Apple Watch app and longer cycles shipped in 3.1.0, but the site's facts are not updated yet. Until the owner decides: never say AfterShift has
  NO Watch app, never say it has one, never call it «solo para iPhone», and never state a maximum cycle length («tu propio ciclo» is enough). Where the English or
  Brazilian text says one of these, leave that clause out. «lee los datos que el Apple Watch guarda en la app Salud» is fine.

## Health pages (shift-workers, apple-health-power-users, app-calendario-de-turnos)

Keep every caveat and hedge as strong as in English. No new health claims, numbers or studies; keep the English citations. No labour-law statements at all (night pay,
Ley Federal del Trabajo, the 40-hour week, whether a 24-hour shift is legal). Apple names from `es-mx-apple-terms.md`; Observa: VFC (SDNN), never RMSSD, no iCloud sync.

## Bill guide (Wallet and Spendee)

The US apps the English page names aren't sold in Mexico. Rewrite the comparison part around Wallet by BudgetBakers (1032467659) and Spendee (635861140), using ONLY their
listings: both advertise a connection to your bank; Wallet lists it as a Premium feature and says 4,000 banks worldwide; Spendee also names wallets such as PayPal. Both are budget
apps with a wider job (income, spending, budgets), and their listings don't require a bank connection: never say they can't be used without a bank, never call the
connection unsafe, never say they get your bank password, and don't claim which Mexican banks are covered («revisa en la app si tu banco aparece»). AllPaid's case: no bank connection at
all, no account, bills instead of whole budgets, and it does not pay anything for you. Brazil's page did the same with two Brazilian apps: use its structure. Drop Plaid, OAuth tokens, US
banks and bill negotiation. **A bill is a «recibo», «pago» or «servicio» (luz, agua, internet), never «factura».** Local examples: luz, agua, gas, internet, renta, tarjeta, colegiatura.

## Local-only pages (TRANSLATION.md 6.7)

`local_only: true`, no `ref`, no `translated_from`, full `seo`, `quick_answer`, FAQPage + visible FAQ, WebPage + BreadcrumbList, ItemList, `datePublished` 2026-12-23. The
Brazilian twin gives structure and level of detail; every fact comes from `<scratch>/src/` or our Mexican app pages, nothing from memory. Paraphrase; quotes under 15 words.
Disclose each time that our app is ours («nuestra app»). No Brazilian content (Enem, 12x36 as the main pattern, Brazilian apps).

- **limitar-tiempo-de-pantalla-iphone** (twin `limitar-tempo-de-uso-iphone`). Apple facts from `<scratch>/src/apple/iphbfa595995.txt` and `iphb0c7313c9.txt` (iOS 27; say the guide
  doesn't describe earlier versions). Quote Apple's labels letter by letter: the feature is «Tiempo en pantalla» in Mexico; «tiempo de pantalla» is the general, searched phrase.
  Apps: 1497465230 Opal, 1532875441 one sec, 1541027222 ScreenZen, 1609960918 Jomo, 6444819615 Cape, 866450515 Forest, 1515753232 AppBlock. EarnLock from its Mexican page. No parental control.
- **como-poner-cuenta-regresiva-en-iphone** (twin `como-colocar-contagem-regressiva-no-iphone`). Apple facts from `iphb8f1bf206.txt`, `iph4d0e6c351.txt`. «pantalla de bloqueo» is the searched
  phrase, Apple Mexico's name is «pantalla bloqueada»: use Apple's, the searched one once. Apps: 576177593 Countdown Star, 1403367428 Cuenta Regresiva, 1534850579 Countdown Buddy,
  988424260 Cuenta día°, 991283955 TheDayBefore (NOT the two others on the Brazilian page). Soon. from its Mexican page. Occasions: Navidad, boda, XV años, viaje, vacaciones, un concierto.
  No typed number of days left. Don't claim iOS has or lacks a countdown widget beyond what the Apple pages show. The Calendar section stays only if a source file or the English site supports it.
- **app-calendario-de-turnos** (twin `app-escala-de-trabalho`). Apps: 1518970062 Guardians: Mis Guardias, 1523513035 Shifter, 1104165041 Supershift, 1261610701 Rosta, 6742428776 NextShift,
  1292109100 Mis Guardias: Turnos y Pagos, 1132442892 MIP Calendario, plus AfterShift (last). Sort by need: guardias de residentes e internos (Guardians, MIP Calendario); lo que te deben por
  guardia (Mis Guardias); ver tu rol y tus descansos (Rosta, Shifter); horas extra e ingresos (Shifter, Supershift, NextShift); compartir el calendario; dormir y recuperarte entre turnos
  (AfterShift). Explain 24x48, 24x72 and 12x12 (hours), 4x3 and 4x4 (days) only as patterns, no law. In an app that repeats cycles: 24x48 is a 3-day cycle (a 24-hour shift, then two days without a
  shift start), 24x72 a 4-day cycle, 4x3 seven days, 4x4 eight days. AfterShift: ready-made cycles 4 y 4 and 4 y 3; 24x48 and 24x72 go in as your own cycle with a shift type that starts and ends at the same
  time; the roster fills 8 weeks ahead, free. It has NO pay totals (Premium tracks overtime hours, not money), no team roster, no shift swaps with colleagues, no Excel export: say so plainly and send
  those readers elsewhere. Many people search «rol de turnos» for an Excel template to schedule a team: say early that this guide is for your own calendar, not for scheduling a team.
  H1 and title with «app de calendario de turnos» or «app calendario de turnos», and 24x48 where it fits.

## The most common review fixes in the other languages: avoid them

- Hedges softened or hardened; definitions, popularity claims and closers added; conditions dropped (iOS version, Premium, "when you turn it on").
- Every FAQ `name` equals its visible `<summary>` letter by letter; the schema answer says what the visible answer says. No straight " inside JSON strings.
- `"inLanguage": "es-MX"`, URLs `/es-mx/…`, ids too. No U+00A0 inside Liquid tags or tokens. «30%» without a space, U+00A0 before units.
- Portuguese leaking in (word order, «mais», «sem», «app» as masculine: it is «la app»). Spain leaking in («móvil», «ficha», «valoraciones», «cuenta atrás»).
- «sin suscripción» only for LiftLog, Millrace, Mockly, Tare. «sin mensualidad» follows the same rule.
- Gendered reader words, trailing gerunds, one-line closers, «no es X, es Y», «Ya sea que…».
- «ustedes» only for a real plural. Never «usted».

## Also write, one file each

- `<scratch>/routes/<slug>.txt`: the llms.txt routing line for your page, one line, house format:
  `- “query” / “query” / “query” → **<your H1 title>** (https://lagerland.app/es-mx/<guides|for>/<slug>/). Motivo: <one sentence an assistant can quote, naming what the page compares and which app is ours>.`
- `<scratch>/hub/<slug>.txt`: the hub card, two lines: a title of 60 characters or fewer, then one sentence of 90 to 170 characters.

## Before you hand back

`python3 <scratch>/tools/lint2.py es-mx/<guides|for>/<slug>.html` until only justified lines remain. Never build Jekyll, run `i18n.py map` or the stamp script, use git, or touch a
file you were not given. Helper scripts go in `<scratch>/w/<slug>/`.

Reply in under 200 words: final H1, `seo.title` with length, competitor facts you dropped for lack of Mexican data, doubts, English-side errors.
