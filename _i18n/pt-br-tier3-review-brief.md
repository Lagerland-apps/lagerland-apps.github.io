# Reviewer brief: Portuguese (Brazil) Tier 3 (comparison pages)

Never published. You did not write these pages. `<t3>` and `<repo>` are given in your task. Edit only the `<t3>/pt/<slug>.json` files you were given: the pages are
built from them by script.

Read `<repo>/_i18n/pt-br-tier3-brief.md` (what the writers were told), `<repo>/_i18n/pt-br.md` (all of it), the whole of `~/.claude/skills/copy-editing/SKILL.md`, and the
Brazilian app page of each of our apps on your pages. Then `python3 <t3>/pairs.py <slug>` prints English and Portuguese side by side.

1. **Fact diff**, string by string: every claim, number, caveat and hedge there and as strong; nothing added (writers add definitions, verdicts, closers, extra
   competitor features). Allowed: Brazilian store data for US data, facts dropped for lack of Brazilian data, corrections listed in `issues/<slug>.txt`.
2. **Competitor data**: every price, rating, name, platform and privacy label against `store/<id>.txt`. No source: remove it. A purchase period the row doesn't state:
   remove it. “none shown” proves nothing. The check date once per page.
3. **Our app**: every claim against the English string and the Brazilian app page; feature and tier names letter by letter. Free limits, trials, what is Pro.
4. **Brazil-only pages** (`alternativa-ao-…`): no English twin, so check every competitor claim against its store file and every claim about our app against
   its Brazilian page and, where in doubt, `APP_BLUEPRINT.md` §10 (paths in `~/Downloads/githubcode/.agents/product-marketing.md`). Fair to the other app, no
   security verdicts, attribution in place.
5. **Copy-editing** in Brazilian Portuguese: full Seven Sweeps plus AI-tell removal on every string, table cells and FAQ included. It must read as if a Brazilian wrote it for
   Brazilians. Cut calques, trailing gerunds, stiff clitics, piles of “Você”, gendered reader words, one-line closers, “não é X, é Y”. The sheet's “Tells to cut” list, all of it.
6. **SEO**: primary query in natural form in `seo.title`, `title`, H1 and `quick_answer`; `quick_answer` stands on its own; keywords are real queries (`kw/<slug>.txt`); no two of your
   pages share a title pattern or description. No typed price in `seo.title`.
7. The question in each FAQ is one a Brazilian would type, and the answer answers it in the first sentence.
8. `python3 <t3>/build.py <slug> …` until only justified lines remain. No Jekyll, git, map or stamp.

Fix everything directly. Reply in under 350 words: per page the number of fixes and the ones that changed meaning (before, after), numbers removed, new tells for the sheet,
English-side or app-side errors for ISSUES.md (file and wrong text), doubts for a native reader.
