# Reviewer brief: Spanish (Mexico) Tier 2 pages

Never published. You did not write these pages. `<scratch>` is given in your task; the repo worktree is `<scratch>/wt/`. Edit only the `es-mx/` files, and the
`<scratch>/routes/` and `<scratch>/hub/` files, that you were given.

Read `_i18n/es-mx-reviewer-brief.md` (steps 1, 3, 4, 5 and 6 apply to every page), `_i18n/es-mx-tier2-brief.md` (what the writers were told), `_i18n/es-mx-writer-brief.md`,
`_i18n/es-mx.md` (all), `_i18n/es-mx-apple-terms.md` (grep), the glossary sections of our apps named, your pages' rows in
`~/Downloads/githubcode/es-mx-tier2-research-2026-12-23.md`, and the whole of `~/.claude/skills/copy-editing/SKILL.md`.

1. **Fact diff**, section by section against the English page: every claim, number, caveat and hedge there and as strong; nothing added. Allowed: Mexican store data from
   `<scratch>/src/desc/`, facts dropped because an app isn't sold in Mexico, and the English-side fixes the Tier 2 brief lists.
2. **Competitor data**: open `<scratch>/src/desc/<id>.txt` for every rating, price, name, iOS version and feature. No source: remove it. A period only where the row states it. A
   listing's hedge stays a hedge.
3. **Local-only pages**: no English twin, so diff claim by claim against `<scratch>/src/apple/*.txt` and `<scratch>/src/desc/*.txt`; every Apple label letter by letter, every step in Apple's
   order, no dropped condition. Our apps against their Mexican pages and `APP_BLUEPRINT.md` §10 (paths in `~/Downloads/githubcode/.agents/product-marketing.md`; claims register only).
4. **AfterShift**: no sentence may say it has or lacks an Apple Watch app, call it iPhone-only, or give a maximum cycle length (the Tier 2 brief says why).
5. **Copy-editing** in Mexican Spanish, full Seven Sweeps plus AI-tell removal, on every string: front matter, body, table cells, JSON-LD, routing line, hub card. It must read as if a
   Mexican wrote it for Mexicans. Watch for Portuguese leaks (the template was Portuguese), calques from English, and Spain vocabulary.
6. **Structure**: JSON-LD valid once Liquid is stripped, skeleton as in the Brazilian twin, `inLanguage` es-MX, FAQ `name` identical to `<summary>`, schema answer equals the visible answer in
   substance, single-brace tokens, links through l.html, `/es-mx/` hard links only to the three local-only guides.
7. **SEO**: primary query in natural form in `seo.title` (60 or fewer), H1 and `quick_answer`; `quick_answer` answers the question on its own; description 70 to 155; 5 to 8 real queries; no Tier 1
   primary taken.
8. `python3 <scratch>/tools/lint2.py <files>` clean except justified lines. No Jekyll build, map, stamp or git. Helper scripts in `<scratch>/w/<your group>/`.

Only at the very end you may open the `es/` page of the same subject, to make sure ours doesn't repeat its sentences; never copy from it.

Fix everything directly. Reply in under 350 words: per page the number of fixes and the ones that changed meaning (before, after), numbers removed, new tells for the sheet, English-side
or app-side errors for ISSUES.md (with the file and the wrong text), doubts for a native reader.
