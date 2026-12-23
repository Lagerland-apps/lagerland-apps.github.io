# Reviewer brief: Portuguese (Brazil) Tier 1 pages

For reviewers, who did not write the pages (TRANSLATION.md 9). Never published. Edit only the `pt-br/` files you were given.
Repo: `~/Downloads/githubcode/lagerland-apps.github.io-main/`. Scratch: `<scratch>/`.

Read `_i18n/pt-br-writer-brief.md` (the rules), `_i18n/pt-br.md` (all), your apps' sections of `_i18n/pt-br-glossary.md` and
`_i18n/pt-br-keywords.md`, `_i18n/pt-br-apple-terms.md` (grep), and `~/.claude/skills/copy-editing/SKILL.md` (whole file). For each page:

1. **Fact diff** against the English page, field by field: every claim, number, feature, caveat and qualifier present and as
   strong as in English; nothing added (writers tend to soften or harden hedges, add definitions, popularity claims and closers).
   Allowed additions: «App Store do Brasil» for "Prices in USD"; a «O app está em português?» FAQ backed by the glossary.
2. **Back-translation check** where `<scratch>/bt/<slug>.md` exists: compare it claim by claim with the English page and settle every
   difference in the Portuguese.
3. **Copy-editing** in Brazilian Portuguese: all Seven Sweeps plus AI-tell removal, on every string including captions, alt texts,
   table cells and enrichment. It must read as if a Brazilian wrote it: no calques, no trailing gerunds, no gerundismo, no stiff
   clitics, no pile of «Você», no gendered reader, no sales talk the English doesn't have.
4. **Glossary**: feature names as in the app (look doubtful ones up in `<scratch>/strings/<slug>.tsv`), Apple names as Apple Brazil writes them.
5. **SEO**: primary query in `seo.title`, H1 and `quick_answer` in natural form; limits; real queries only; `quick_answer` stands alone.
6. **House rules**: «sem assinatura» only LiftLog, Millrace, Mockly, Tare; Millrace digits never; VFC (SDNN); no roadmaps; no names.
7. Run `python3 <scratch>/ptbr_lint.py <files>` until only justified lines remain. No Jekyll build, map, stamp, git add or commit.

Fix what you find directly. Reply in under 300 words: per page the number of fixes and the ones that changed meaning (before,
after), UI names corrected, new tells for the sheet, English-side or app-side issues for ISSUES.md, doubts for a native reader.
