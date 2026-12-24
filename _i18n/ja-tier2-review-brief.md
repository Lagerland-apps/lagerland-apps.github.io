# Reviewer brief: Japanese Tier 2 pages

Never published. You did not write these pages. `<scratch>` is given in your task; the repo worktree is `<scratch>/wt/`. Edit only the `ja/` files, and the `<scratch>/routes/` and
`<scratch>/hub/` files, that you were given. No native speaker reads these pages before they go live: a Japanese reader must not notice a translation.

Read `_i18n/ja-tier2-brief.md` (what the writers were told), `_i18n/ja-writer-brief.md` (rules and fixed wordings), `_i18n/ja.md` (all), and the whole of `~/.claude/skills/copy-editing/SKILL.md`. Grep
`_i18n/ja-apple-terms.md` and `_i18n/ja-glossary.md` for the names your pages use.

1. **Fact diff**, section by section against the English page: every claim, number, caveat and hedge there and as strong; nothing added. Allowed: Japanese store data from `<scratch>/src/desc/`, facts dropped because an
   app isn't sold in Japan or because the angle makes no sense here (kanji barrier), and the English-side fixes the Tier 2 brief lists.
2. **Competitor data**: open `<scratch>/src/desc/<id>.txt` for every rating, price, name, language and feature. No source: remove it. A period only where the row states it.
3. **Local-only pages**: no English twin, so diff claim by claim against `<scratch>/src/apple/*.txt`, `<scratch>/src/desc/*.txt`, our Japanese app pages and `_apps/<slug>.md`; every Apple label letter by letter, every
   step in Apple's order, no dropped condition.
4. **Copy-editing** in Japanese, full Seven Sweeps plus AI-tell removal, on every string: front matter, body, table cells, JSON-LD, routing line, hub card. Rebuild sentences with English order, stacked の, needless これは,
   mixed 体言止め and です・ます in one list, textbook tone, wrong collocations. The subject's own vocabulary must be right for people who know it.
5. **Structure**: JSON-LD valid once Liquid is stripped, `inLanguage` ja, FAQ `name` identical to `<summary>`, schema answer equals the visible answer in substance, single-brace tokens, links through l.html, `/ja/` hard links
   only to the five local-only guides.
6. **SEO**: primary query in natural form in `seo.title` (30 or fewer), H1 and `quick_answer`; `quick_answer` answers the question on its own; description 50 to 100; 5 to 8 real queries; no app page's primary taken.
7. `python3 <scratch>/tools/lint2.py <files>` clean except justified lines. No Jekyll build, i18n.py, stamp or git. Helper scripts in `<scratch>/w/<your group>/`.

Fix everything directly. Reply in under 300 words: per page the number of fixes and the ones that changed meaning (before, after), numbers removed, new tells for the sheet, English-side or app-side errors for ISSUES.md
(file and wrong text), doubts for a native reader.
