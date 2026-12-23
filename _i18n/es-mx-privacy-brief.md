# Privacy and terms brief: Spanish (Mexico), writers and reviewers

Legal texts. Read `_i18n/es-mx-writer-brief.md`, `_i18n/es-mx.md`, `_i18n/es-mx-privacy-terms.md` (binding) and
`_i18n/es-mx-apple-terms.md` first. English source `apps/<slug>/privacy/index.html` (Clippet also `apps/clippet/terms/index.html`), structure
from the `pt-br/` twin, never open `es/`.

- Sentence by sentence, exact meaning: every obligation, permission, qualifier («may», «only», «not», «if», «optional», «on your
  device», «knowingly»), list item and section, in the same order and scope. Nothing added, softened or strengthened. Precision
  beats style; of the copy-editing skill apply only clarity, grammar and AI tells. No legal reference (LFPDPPP, INAI, ARCO) the English lacks.
- `last_updated` and `translated_from` = the ENGLISH policy's `last_updated`. Never `app_name`, `contact_email`, `back_url`. Goful keeps
  `sitemap: false`, `noindex: true`.
- One term per concept on every page: the table in `es-mx-privacy-terms.md`.
- tú throughout («tus datos», «si activas»). «nosotros / Lagerland Apps» for the studio.
- `seo.title`: «Privacidad de <App>: …» (60 or fewer, unique, no «sin suscripción»); description 70 to 155; 5 to 7 lowercase keywords.
- Run `python3 <scratch>/tools/lint.py <files>` before handing back. No build, map, stamp or git.

Reviewers compare each page with the English sentence by sentence and fix every drift; reply in under 200 words with meaning fixes
(before, after), terms standardized, legal terms a Mexican lawyer should see, English-side issues.
