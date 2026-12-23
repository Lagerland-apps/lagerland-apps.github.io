# Reviewer brief: Portuguese (Brazil) Tier 2 pages

Never published. You did not write these pages. `<repo>` and `<scratch>` are given in your task. Edit only the `pt-br/` files you were given.

Read `_i18n/pt-br-reviewer-brief.md` (steps 1, 3, 4, 5, 6 and 7 apply to every page), `_i18n/pt-br-tier2-brief.md` (what the writers were told),
`_i18n/pt-br-writer-brief.md`, `_i18n/pt-br.md`, `_i18n/pt-br-apple-terms.md` (grep), the glossary sections of our apps named, your pages' rows in
`~/Downloads/githubcode/pt-br-tier2-research-2026-12-23.md`, and the whole of `~/.claude/skills/copy-editing/SKILL.md`.

1. **Fact diff**, section by section against the English page: every claim, number, caveat and hedge there and as strong; nothing added. Allowed: Brazilian store
   data from the brief or `<scratch>/src/desc/`, facts dropped because an app isn't sold in Brazil, and the English-side fixes the Tier 2 brief lists.
2. **Competitor data**: open `<scratch>/src/desc/<id>.txt` for every rating, price, name, iOS version and feature. No source: remove it. Prices must match the
   brief's list. A listing's hedge stays a hedge.
3. **Local-only pages**: no English twin, so diff claim by claim against `<scratch>/src/apple/*.txt` and `<scratch>/src/desc/*.txt`; every Apple label letter by
   letter, every step in Apple's order, no dropped condition. Our apps against their Brazilian pages and `APP_BLUEPRINT.md` §10 (paths in
   `~/Downloads/githubcode/.agents/product-marketing.md`; claims register only).
4. **Copy-editing** in Brazilian Portuguese, full Seven Sweeps plus AI-tell removal, on every string: front matter, body, table cells, JSON-LD. It must read
   as if a Brazilian wrote it for Brazilians. Watch for Spanish leaks (the template was Spanish) and European Portuguese.
5. **Structure**: JSON-LD valid once Liquid is stripped, skeleton as in the Spanish twin, `inLanguage` pt-BR, FAQ `name` identical to `<summary>`, schema answer
   equals the visible answer in substance, single-brace tokens, links through l.html, `/pt-br/` hard links only to the three local-only guides.
6. **SEO**: primary query in natural form in `seo.title` (60 or fewer), H1 and `quick_answer`; description 70 to 155; 5 to 8 real queries; no Tier 1 primary taken.
7. `python3 <scratch>/ptbr_lint.py <files>` clean except justified lines. No Jekyll build, map, stamp or git.

Fix everything directly. Reply in under 350 words: per page the number of fixes and the ones that changed meaning (before, after), numbers removed, new tells for the
sheet, English-side or app-side errors for ISSUES.md (with the file and the wrong text), doubts for a native reader.
