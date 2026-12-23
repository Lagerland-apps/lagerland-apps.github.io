# Reviewer brief: Spanish (Mexico) Tier 1 pages

For reviewers, who did not write the pages (TRANSLATION.md 9). Never published. Edit only the `es-mx/` files you were given.
Repo worktree: `<scratch>/wt/`. Scratch: `<scratch>/`.

Read `_i18n/es-mx-writer-brief.md` (the rules), `_i18n/es-mx.md` (all), your apps' sections of `_i18n/es-mx-glossary.md` and
`_i18n/es-mx-keywords.md`, `_i18n/es-mx-apple-terms.md` (grep), and `~/.claude/skills/copy-editing/SKILL.md` (whole file). For each page:

1. **Fact diff** against the English page, field by field: every claim, number, feature, caveat and qualifier present and as
   strong as in English; nothing added (writers tend to soften or harden hedges, add definitions, popularity claims and closers).
   Allowed additions: «App Store de México» for "Prices in USD"; a «¿La app está en español?» FAQ backed by the glossary.
2. **Back-translation check** where `<scratch>/bt/<slug>.md` exists: compare it claim by claim with the English page and settle every
   difference in the Spanish.
3. **Copy-editing** in Mexican Spanish: all Seven Sweeps plus AI-tell removal, on every string including captions, alt texts,
   table cells and enrichment. It must read as if a Mexican wrote it: no calques, no trailing gerunds, no stacked «tu», no
   gendered reader, no Spain vocabulary or «has + participio», no sales talk the English doesn't have. Portuguese leaks too: check
   for false friends and Portuguese word order.
4. **Glossary**: feature names as in the app (look doubtful ones up in `<scratch>/strings/<slug>.tsv`), Apple names as Apple Mexico writes them.
5. **SEO**: primary query in `seo.title`, H1 and `quick_answer` in natural form; limits; real queries only; `quick_answer` stands alone.
6. **House rules**: «sin suscripción» only LiftLog, Millrace, Mockly, Tare; Millrace digits never; VFC (SDNN); no roadmaps; no names.
7. Run `python3 <scratch>/tools/lint.py <files>` until only justified lines remain. No Jekyll build, map, stamp, git add or commit.
   Helper scripts go in `<scratch>/w/<your name>/`.

You may open the `es/` page of the same app ONLY at the very end, to make sure ours does not repeat its sentences; never copy from it.

Fix what you find directly. Reply in under 300 words: per page the number of fixes and the ones that changed meaning (before,
after), UI names corrected, new tells for the sheet, English-side or app-side issues for ISSUES.md, doubts for a native reader.
