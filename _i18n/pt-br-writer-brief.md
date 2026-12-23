# Writer brief: Portuguese (Brazil) Tier 1 pages

For the agents who write the Brazilian pages. Never published (`_i18n` is excluded from the build).
Repo root: `~/Downloads/githubcode/lagerland-apps.github.io-main/`. Scratch: `<scratch>/`.

## Read first (only what you need)

1. `_i18n/pt-br.md`, all of it: register, vocabulary, typography, formats, language claims, glossary and keyword tables,
   tells to cut. Everything decided there is final.
2. `TRANSLATION.md` sections 4.1 (front matter; fact fields that must NOT appear), 6.1 to 6.3, 7.2, 7.6, 8.2 and 8.3.
3. Your app's section in `_i18n/pt-br-glossary.md` (grep `^## `) and in `_i18n/pt-br-keywords.md` (real queries, FAQ-style
   questions). Look up Apple names in `_i18n/pt-br-apple-terms.md` when you need one.
4. The ENGLISH source page. It holds the facts: every fact on your page is on the English page or in the catalog that feeds it.
5. The SPANISH page with the same path under `es/` ONLY as the structural template: key set, list lengths, Liquid code, how
   links and tokens are written. Never translate from Spanish. NEVER open the `pt/` pages (Portugal): their wording leaks.
6. `~/.claude/skills/copy-editing/SKILL.md`: read it and apply its Seven Sweeps and AI-tell removal to your finished text.

## How to write

- As a good Brazilian copywriter would write the page from scratch for the primary query in the sheet: `seo.title`, H1
  (`title`) and `quick_answer` are written for it. Natural Brazilian word order, short sentences, concrete verbs. Not
  sentence-by-sentence translation. If a sentence sounds translated when read aloud, rebuild it.
- você, imperatives in the você form, «seu / sua». Drop the pronoun where the verb is enough; never three sentences in a row
  starting with «Você». Avoid gendered adjectives for the reader («cansado», «atrasado», «preparado»): rephrase.
- «o app», «os apps» (masculine); «o Observa», «do Pawza»; «a App Store»; «a Lagerland Apps».
- Quotes “…”. In YAML double-quoted strings curly quotes need no escaping; never use a straight " inside a string. Sentence
  case headings. No em or en dashes. «A, B e C». Decimal comma, dot for thousands, «30%», no-break space (U+00A0) in units.
- `seo.title` 60 characters or fewer, keyword first, unique; `seo.description` 70 to 155 with the primary query in natural form;
  `seo.keywords` 5 to 8, lowercase, real queries from the keyword file. Count after tokens expand.
- `quick_answer`: answers the page's main question on its own, in two or three sentences where the facts allow it.
- `faq`: keep every English question's facts and the same number of questions; phrase each as Brazilians ask it. You may add
  «O app está em português?» only when the glossary's coverage supports it (not OneHander: live version is English only).
- Every caption, alt text, table cell, enrichment line and JSON-LD name in Portuguese. Nothing left in English except names.

## Facts and machinery (never break these)

- Prices, app counts, platforms, trials and dates ONLY through the tokens and includes the English and Spanish pages use
  (`{P_MONTHLY}`, `{P_LIFETIME}`, `{P_IAP:<label>}` with the ENGLISH label, `{TRIAL}`, `{PLATFORMS}`, `{SAVE_YEARLY}`, `{P_ZERO}`,
  `{APP_COUNT}`, `{P_MONTHLY@slug}`). Single braces. Never type a price or «R$».
- Keep every hedge and qualifier exactly as strong («may» = pode, «about» = cerca de, «only», «optional», «on your device»,
  «if you turn it on»). Do not add a claim, a benefit, a definition or a closer the English page doesn't have; do not drop one.
- «Sem assinatura» only for LiftLog, Millrace, Mockly and Tare. Others: «assinatura opcional» / «sem assinatura obrigatória» /
  «opção vitalícia», where true. Millrace never mentions the number title it replaced (never write its digits). Observa's HRV is
  SDNN: «VFC (SDNN)»; never RMSSD as Observa's HRV. Sabres & Rails never names the 1989 game. No roadmaps.
- Feature names exactly as the app's pt-BR interface shows them (glossary), unless flagged there. Never print a Portuguese Siri
  command for AppMeta Pulse, LiftLog, MediaKit or Whileback.
- «App Store do Brasil» where the English says "Prices in USD" / "US pricing shown".
- App names, competitor names and "Lagerland Apps" stay as they are. Never any person's name.
- Health, money and vet wording: no advice or medical claim beyond the English; keep every "not medical advice" caveat.

## Links

Targets that will exist in Brazilian Portuguese: `/pt-br/`, `/pt-br/apps/`, `/pt-br/apps/<slug>/` with `support/` and `privacy/`,
`/pt-br/lagerland-apps/`, `/pt-br/support/`, `/pt-br/transparency/`. EVERY other target (journal, guides, for, alternatives, coaches) goes to the
ENGLISH URL with `hreflang="en"` and the marker, even where the Spanish page links to a Spanish page:
- front-matter strings and markdown body: `<a href=\"/journal/<slug>/\" hreflang=\"en\">… (em inglês)</a>` (markdown: `[…](/journal/<slug>/){: hreflang="en"} (em inglês)`);
- Liquid pages: the `l.html` pattern the Spanish page uses (it picks the URL and the marker itself).
A Spanish local-only page (no English twin) has no counterpart: link the closest English page the ENGLISH source links to instead.

## Front matter

`ref`, `permalink` (`/pt-br/...`), `translated_from` = the English page's current `last_updated` (plain date), `slug`, `layout` as in the
Spanish twin, `last_updated: 2026-12-23` (privacy and terms keep the ENGLISH policy date instead). Never `lang`. Replace `es` in
Liquid code, data keys and URLs with `pt-br` (data keys with a hyphen need brackets: `site.data.i18n_transparency["pt-br"]`), and
`"inLanguage": "es-ES"` with `"pt-BR"`. Goful pages keep `sitemap: false`, `noindex: true` and their comment.

## Before you hand back

Run `python3 <scratch>/ptbr_lint.py <your files>` and fix everything it reports (or say why a line is right). Never build Jekyll, run
`i18n.py map` or the stamp script, git add or commit, or touch files you were not given. Report English-side errors, don't fix them.

Reply in under 150 words: paths, final `seo.title` with its length, sentences you left out or doubts, English-side errors.
