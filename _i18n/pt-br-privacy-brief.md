# Privacy and terms brief: Portuguese (Brazil), writers and reviewers

Legal texts. Read `_i18n/pt-br-writer-brief.md`, `_i18n/pt-br.md` and `_i18n/pt-br-apple-terms.md` first. English source `apps/<slug>/privacy/index.html`
(Clippet also `apps/clippet/terms/index.html`), structure from the `es/` twin, never open `pt/`.

- Sentence by sentence, exact meaning: every obligation, permission, qualifier («may», «only», «not», «if», «optional», «on your
  device», «knowingly»), list item and section, in the same order and scope. Nothing added, softened or strengthened. Precision
  beats style; of the copy-editing skill apply only clarity, grammar and AI tells. No legal reference (LGPD) the English lacks.
- `last_updated` and `translated_from` = the ENGLISH policy's `last_updated`. Never `app_name`, `contact_email`, `back_url`. Goful keeps
  `sitemap: false`, `noindex: true`.
- One term per concept on every page: «Política de Privacidade» (title «Política de privacidade»), «dados pessoais», «coletar / coleta», «tratar / tratamento»,
  «compartilhar», «rastreamento», «no seu dispositivo», «conscientemente» (knowingly), «Conta Apple», «backup do iCloud»,
  «banco de dados privado do iCloud», «compra dentro do app», «reembolso», «crianças menores de 13 anos», «não se destina a» (not directed at),
  «de tempos em tempos», «Pedir para Comprar» only if pt-br-apple-terms.md confirms Apple's label, «Compartilhamento Familiar», «Tempo de Uso».
- você throughout («seus dados», «se você ativar»). «nós / a Lagerland Apps» for the studio.
- Refund section: «Ao fazer uma compra, você concorda que podemos responder com as seguintes informações sobre essa compra:»; closing «A Apple toma a decisão final sobre cada reembolso.»
- `seo.title`: «Privacidade do <App>: …» (60 or fewer, unique, no «sem assinatura»); description 70 to 155; 5 to 7 lowercase keywords.
- Run `python3 <scratch>/ptbr_lint.py <files>` before handing back. No build, map, stamp or git.

Reviewers compare each page with the English sentence by sentence and fix every drift; reply in under 200 words with meaning fixes
(before, after), terms standardized, legal terms a Brazilian lawyer should see, English-side issues.
