# Writer brief: Spanish (Mexico) Tier 1 pages

For the agents who write the Mexican pages. Never published (`_i18n` is excluded from the build).
Repo worktree: `<scratch>/wt/`. Scratch: `<scratch>/`.

## Read first (only what you need)

1. `_i18n/es-mx.md`, all of it: register, vocabulary, typography, formats, language claims, glossary and keyword tables,
   tells to cut. Everything decided there is final.
2. `TRANSLATION.md` sections 4.1 (front matter; fact fields that must NOT appear), 6.1 to 6.3, 7.2, 7.6, 8.2 and 8.3.
3. Your app's section in `_i18n/es-mx-glossary.md` (grep `^## `), flags included, and in `_i18n/es-mx-keywords.md` (real queries,
   FAQ-style questions). Look up Apple names in `_i18n/es-mx-apple-terms.md` when you need one.
4. The ENGLISH source page. It holds the facts: every fact on your page is on the English page or in the catalog that feeds it.
5. The BRAZILIAN page with the same path under `pt-br/` ONLY as the structural template: key set, list lengths, Liquid code, how
   tokens are written. Never translate from Portuguese (false friends: «exquisito», «todavía», «apagar» …). NEVER open the `es/`
   pages (Spain): their wording leaks, and the two Spanish sites must not read alike.
6. `~/.claude/skills/copy-editing/SKILL.md`: read it and apply its Seven Sweeps and AI-tell removal to your finished text.

## How to write

- As a good Mexican copywriter would write the page from scratch for the primary query in the sheet: `seo.title`, H1
  (`title`, where the page type has one) and `quick_answer` are written for it. Natural word order, short sentences, concrete
  verbs. Not sentence-by-sentence translation. If a sentence sounds translated when read aloud, rebuild it.
- tú, imperatives in the tú form («Toca», «Abre»), no «tú» pronoun unless it contrasts. Avoid gendered adjectives for the reader
  («cansado», «listo», «preparado»): rephrase. Simple past («pagaste», not «has pagado»).
- «la app» (feminine); app names without an article, feminine agreement; «el App Store»; «la Mac».
- Quotes “…”. In YAML double-quoted strings curly quotes need no escaping; never use a straight " inside a string. Sentence
  case headings. ¿ and ¡ always. No em or en dashes. «A, B y C». Decimal point, comma for thousands, «30%», no-break space (U+00A0) in units.
- `seo.title` 60 characters or fewer, keyword first, unique; `seo.description` 70 to 155 with the primary query in natural form;
  `seo.keywords` 5 to 8, lowercase, real queries from the keyword file. Count after tokens expand.
- `quick_answer`: answers the page's main question on its own, in two or three sentences where the facts allow it.
- `faq`: keep every English question's facts and the same number of questions; phrase each as Mexicans ask it. You may add
  «¿La app está en español?» only when the glossary's coverage supports it (not OneHander: its live version is English only).
- Every caption, alt text, table cell, enrichment line and JSON-LD name in Spanish. Nothing left in English except names.

## Facts and machinery (never break these)

- Prices, app counts, platforms, trials and dates ONLY through the tokens and includes the English and Brazilian pages use
  (`{P_MONTHLY}`, `{P_LIFETIME}`, `{P_IAP:<label>}` with the ENGLISH label, `{TRIAL}`, `{PLATFORMS}`, `{SAVE_YEARLY}`, `{P_ZERO}`,
  `{APP_COUNT}`, `{P_MONTHLY@slug}`). Single braces. Never type a price, «$», «MXN» or «pesos» amounts. `{SAVE_YEARLY}` prints a
  number with or without % exactly as in the English page: copy how the token is used there.
- A page that overrides `pricing_note` or `plans_footnote` where the English says "Prices in USD" / "US pricing shown" writes «Precios del App
  Store de México, en pesos mexicanos» (never the letters MXN on a page: the check treats them as a typed price).
- Keep every hedge and qualifier exactly as strong («may» = puede, «about» = alrededor de, «only», «optional», «on your device»,
  «if you turn it on»). Do not add a claim, a benefit, a definition or a closer the English page doesn't have; do not drop one.
- «Sin suscripción» only for LiftLog, Millrace, Mockly and Tare. Others: «suscripción opcional» / «no necesitas suscripción» /
  «opción de por vida», where true. Millrace never mentions the number title it replaced (never write its digits). Observa's HRV is
  SDNN: «VFC (SDNN)»; never RMSSD as Observa's HRV. Sabres & Rails never names the 1989 game. No roadmaps.
- Feature names exactly as the app's es-MX interface shows them (glossary), unless flagged there. Never print a Spanish Siri command
  for AppMeta Pulse, LiftLog, MediaKit, RightSplit or Whileback.
- App names, competitor names and "Lagerland Apps" stay as they are. Never any person's name.
- Health, money and vet wording: no advice or medical claim beyond the English; keep every "not medical advice" caveat.

## Links

Targets that will exist in Mexican Spanish: `/es-mx/`, `/es-mx/apps/`, `/es-mx/apps/<slug>/` with `support/` and `privacy/`,
`/es-mx/lagerland-apps/`, `/es-mx/support/`, `/es-mx/transparency/`. EVERY other target (journal, guides, for, alternatives, coaches) goes to the
ENGLISH URL with `hreflang="en"` and the marker, even where the Brazilian page links to a Brazilian page:
- front-matter strings and markdown body: `<a href=\"/journal/<slug>/\" hreflang=\"en\">…</a> (en inglés)` (markdown: `[…](/journal/<slug>/){: hreflang="en"} (en inglés)`);
- Liquid pages: the `l.html` pattern the Brazilian page uses (it picks the URL and the marker itself).
A Brazilian local-only page (no English twin) has no counterpart: link the page the ENGLISH source links to, or nothing.

## Front matter

`ref`, `permalink` (`/es-mx/...`), `translated_from` = the English page's current `last_updated` (plain date), `slug`, `layout` as in the
Brazilian twin, `last_updated: 2026-12-23` (privacy and terms keep the ENGLISH policy date instead). Never `lang`. Replace `pt-br` in
Liquid code, data keys and URLs with `es-mx` (data keys with a hyphen need brackets: `site.data.i18n_transparency["es-mx"]`), and
`"inLanguage": "pt-BR"` with `"es-MX"`. Goful pages keep `sitemap: false`, `noindex: true` and their comment. Keep
`og_tagline` where the Brazilian page has one: a short tagline for the share card (40 characters or fewer).

## Before you hand back

Run `python3 <scratch>/tools/lint.py <your files>` and fix everything it reports (or say why a line is right). Never build Jekyll, run
`i18n.py map` or the stamp script, git add or commit, or touch files you were not given. Put helper scripts, if any, in
`<scratch>/w/<slug>/`, never directly in `<scratch>/`. Report English-side errors, don't fix them.

Reply in under 150 words: paths, final `seo.title` with its length, sentences you left out or doubts, English-side errors.
