# Writer brief: Spanish (Mexico) Tier 3 (comparison pages)

Never published (`_i18n` is excluded from the build). `<t3>` is the scratch folder and `<repo>` the working copy given in your task.
You write strings, not pages: a script puts them into the English page's HTML, so links, tokens, schema and markup stay right.

## Read first

1. `<repo>/_i18n/es-mx.md`, all of it: register, vocabulary, typography, glossary, tells to cut. Everything decided there is final.
2. The Mexican page of our app, `<repo>/es-mx/apps/<app>/index.md`: reviewed wording, feature and tier names. Reuse them exactly.
3. `~/.claude/skills/copy-editing/SKILL.md`: read the file and apply its sweeps and AI-tell removal to your finished text.
4. Per page: `<t3>/src/<slug>.json` (the English page as strings: your facts), `<t3>/store/<id>.txt` (the competitor in the Mexican App Store, read
   today: name, price, purchase rows, ratings, privacy section, description), `<t3>/kw/<slug>.txt` (real Mexican queries from Google) and
   `<t3>/issues/<slug>.txt` when it exists (known errors on the English page: don't copy them).
   For Apple names grep `_i18n/es-mx-apple-terms.md`; for a feature name you can't find, grep `_i18n/es-mx-glossary.md`.

Never open `es/` (Spain), `pt-br/` or any other language's pages: their wording leaks, and the two Spanish sites must not read alike.

## What you write

`<t3>/mx/<slug>.json`, valid JSON, the same keys as the source, every value in Mexican Spanish, plus the extra keys below.

- Values may contain `<strong>`, `<br>`, `<em>` and numbered placeholders such as `<a1>…</a1>`, `<s1>…</s1>`, `<t1>…</t1>`, `<x1/>`. Keep each placeholder exactly
  once, around the matching words. The script turns them into links.
- Price and trial tokens in single braces (`{P_MONTHLY@observa}`, `{TRIAL@…}`) are copied as they are, the same ones in the same string. `{TRIAL}` prints
  “7 días de prueba gratis” (a noun phrase). Never type one of OUR prices.
- `NNN.summary` is a FAQ question, `NNN.faq-a` the visible answer. `NNN.faq-a.schema` appears only where the schema answer differs in English.
- `crumb`: the breadcrumb, for example “Alternativa a Hevy”. `hub.card`: one or two sentences for the hub: what our app does differently and when the
  other app is the better choice.
- Value `"DROP"` removes a list item, a paragraph, a table row (put it in the row's first cell), a FAQ entry (summary, answer and schema) or a card
  (title and text). Only for facts that don't hold in Mexico or have no Mexican data. Say so in your reply.
- Extra keys, required: `llms.queries` (three or four queries: `“hevy es gratis” / “alternativa a hevy”`) and `llms.reason` (one sentence an assistant can quote,
  naming both apps, true on its own, without a price).
- Extra key, optional: `note`, a source line under the comparison when the English page has none (no string about where facts were checked).

Standard strings: “Questions” → Preguntas, “FAQ” → Preguntas frecuentes, “Compare” → Comparar, “Feature” → Función, “Try it” → Pruébala, “Data Not Collected” → No se
recopilan datos, “Best for” → Ideal para, “None” → Ninguno / Ninguna, “Platforms” → Plataformas, “Account required” → Requiere cuenta, “One-time” → Pago único,
“See <app>” → Ver <app>, “About <app>” → Sobre <app>, “When to pick A over B” → Cuándo elegir A en lugar de B, “When to keep B” → Cuándo quedarte con B.

## How to write

- Like a good Mexican copywriter writing the page from scratch for the page's primary query (in your task and in `kw/<slug>.txt`). Translate meaning, not sentences; rebuild the
  word order; read it aloud. tú (never usted, never vosotros), without the pronoun; short sentences; sentence case headings. No gendered words for the reader
  («listo», «cansado», «preparado»). Simple past («pagaste», not «has pagado»).
- Mexican words: celular, computadora, video, agregar, respaldo, reporte, costo, gym, entrenamiento, correo. Bills are «pagos», «recibos», «servicios», NEVER «facturas». Never añadir,
  móvil, ordenador, copia de seguridad, informe, coste, entreno, cuenta atrás, aplicación, puntaje, valoraciones, vale, coger.
- «la app» is feminine; app names take no article and feminine agreement: «Hevy es gratuita» or better «Hevy es gratis», «alternativa a Hevy». «el App Store», «la Mac».
- The primary query, in natural form, goes in `seo.title` (60 characters or fewer, keyword first), `title`, the H1 and `quick_answer`. A question query (“hevy es gratis”)
  is answered in the first sentence of `quick_answer` and in one FAQ question phrased that way («¿Hevy es gratis?»), when the English facts and the store file can answer it. Don't
  use a raw keyword string as a title: “¿Hevy es gratis? Precio y una alternativa para iPhone”. Vary the title patterns across your pages. No price and no year in `seo.title`.
- `seo.description` 70 to 155 characters, no opening question. `seo.keywords`: 5 to 8, lowercase, real queries from `kw/<slug>.txt` (add the accents), as few inventions as possible;
  no question marks. These belong to app pages and guides, never your primary and not in your keywords: app para el gym, app para rutinas de gym, app para el gym gratis, hevy o strong, app gym apple watch, analizar
  partidas de ajedrez, app de ajedrez, mejor app de ajedrez, chess.com o lichess, app para bloquear apps, bloquear apps iphone, cómo limitar el tiempo de pantalla en iphone, recordatorio de pagos, control de pagos, app para
  organizar pagos, app para controlar gastos, app para dividir cuentas, app para dividir gastos, app para organizar el día, agenda diaria, lista de pendientes, app cuenta regresiva, hrv apple watch, app de sueño
  para apple watch, app para turnos de trabajo, app calendario de turnos, comprimir video iphone, app para comprimir videos, unir pdf, portapapeles iphone, navegador de videos, juegos de lógica, rompecabezas de lógica,
  juegos de ingenio, app store connect, app store connect mac, medir con el iphone, app para medir muebles.
- Every hedge exactly as strong as in English («may» = puede, «about» = alrededor de). No added claim, benefit, definition, verdict or closer. No dropped fact.
- Quotes “…”, never straight quotes or apostrophes, never «…». No em or en dashes. 1,500 · 4.9 · 30% (no space). «10:30 p.m.». ¿ and ¡ always. «A, B y C».
- «sin suscripción» and «sin mensualidad» about our app only for LiftLog, Millrace, Mockly and Tare. For the others: «suscripción opcional», «opción de por vida», «no necesitas suscripción»,
  where true. Observa: VFC (SDNN), never RMSSD; no iCloud sync. Millrace never mentions the number game it replaced. Sabres & Rails never names the 1989 game. AfterShift: it has an Apple Watch app (watchOS 26 or later; free: the Shift Dial, a nap timer with silent taps, the Next Shift and Nap complications; Premium: Readiness on the watch face, a caffeine nap, a breathing coach; it records only the naps you time, no other sleep) and your own cycle runs up to 12 weeks. OneHander's live
  version is in English only. No roadmaps. Never a person's name. «Soon.» is never followed by a comma or colon.
- Health caveats stay as strong as in English. No cognitive or medical benefit for any app.

## The competitor: Mexican data only

- Prices, purchase rows, ratings, privacy labels, platforms, languages and minimum OS come from `store/<id>.txt`, never from the English page's US figures.
  Say «App Store de México», never a US store. Type prices exactly as the file does: `$1,299.00` (always two decimals, no «MXN», no «pesos»). Row names don't always state a period: say only what the row says.
  Several rows for one plan: give the range («entre $199.00 y $449.00 al mes»). No Mexican figure: keep the fact in words, drop the number. Never convert dollars.
- The first time a page types a competitor price, or in the note under the table, say once: «en pesos mexicanos».
- “none shown” means no rows were read: never write that the app has no purchases, and never give a price from it.
- Products sold only on the web or outside the store (WHOOP and Oura memberships, CloudConvert, Convertio, HandBrake, UniConverter, HitPaw, Wikiwand, the Brick tag): describe the model in words,
  without a price. A limit that isn't a price (1 GB, 25 minutes) stays as in English.
- Name the source and date once per page, in the footnote string or in `note`: «(App Store de México, consulta del 23 de diciembre de 2026)». With 20 ratings or more, you may add there:
  «En el App Store de México, Hevy tiene 4.9 de 5, con 13,641 calificaciones.» (one decimal, rounded once from the file's average).
- Feature claims about the competitor: only what the English page says, unless the Mexican listing contradicts it: then follow the listing and report it. Silence in the listing is not a
  contradiction. Don't add features from the listing that the English page doesn't mention.
- The Mexican store name once where it helps people find the app: «en el App Store de México aparece como “…”».
- Where the English page discusses languages, use the listing's language list. For a query like «hevy en español», answer from that list: ES present means the listing includes Spanish.
- Arithmetic on the competitor's prices only where the English page does the same sum; never on ours.
- For a query like «es seguro»: say what the privacy section of the listing declares, that Apple doesn't verify it, and what our app does with the data. Never call another app safe or unsafe.

## Mexico-only pages (slugs starting with `alternativa-a-`)

No English page. Copy the key set of `<t3>/local-example.json` (its values say what goes where). Facts about the competitor ONLY from its store file, attributed («según su página del App Store»); facts about our
app ONLY from its Mexican app page. A listing's «can» stays «puede»; its superlatives stay out. Paraphrase; quotes under 15 words. Never judge the other app's security, never say we tested it.
Say plainly what the other app does that ours doesn't, and send those readers there. Say once that our app is ours («nuestra app»).
Internal links in these strings: `[[/apps/observa/|texto]]`, with the English path. Mexican guides: `[[/es-mx/guides/limitar-tiempo-de-pantalla-iphone/|texto]]`, `[[/es-mx/guides/app-calendario-de-turnos/|texto]]`,
`[[/guides/bill-tracker-without-bank-connection/|texto]]`, `[[/guides/best-chess-apps-iphone/|texto]]`, `[[/guides/workout-app-without-subscription/|texto]]`. Comparisons: `[[/alternatives/<slug>/|texto]]` for a page with an English
twin, `[[/es-mx/alternatives/alternativa-a-<x>/|texto]]` for a Mexico-only one, only if it is in the same or an earlier batch (`<t3>/list.tsv`, first column).
Pages about similar apps must not read alike: build each one on what is particular to that app, with its own headings, cards and FAQ.

## Before you hand back

`python3 <t3>/build.py <slug> …` builds your pages and lists findings: fix them until only justified “check” lines remain. Never run Jekyll, git, `i18n.py` or the stamp script. Touch only your own
`mx/<slug>.json` files. No web access: everything you need is in the folder.

Reply in under 200 words: per page the final `seo.title` with its length, what you dropped or changed for lack of Mexican data, doubts, and errors on the English page.
