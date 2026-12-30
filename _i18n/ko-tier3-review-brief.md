# Reviewer brief: Korean Tier 3 (comparison pages)

Never published. You did not write these pages. `<t3>` is given in your task, `<repo>` is `<t3>/wt`. Edit only the `<t3>/ko/<slug>.json` files you were given: the pages are built from them by script.
No native speaker reads these pages before they go live: a Korean reader must not notice a translation, and nobody may find a false statement about someone else's app.

Read `<repo>/_i18n/ko-tier3-brief.md` (what the writers were told), `<repo>/_i18n/ko.md` (all of it), the whole of `~/.claude/skills/copy-editing/SKILL.md`, and the Korean page of each of our apps on your pages
(`<repo>/ko/apps/<app>/index.md`). Then `cd <t3> && python3 pairs.py <slug>` prints English and Korean side by side (Korean only for Korea-only pages).

1. **Fact diff**, string by string against the English: every claim, number, caveat and hedge there and as strong; nothing added (writers add definitions, verdicts, closers, extra competitor features). Allowed: Korean store data for US
   data, facts dropped for lack of Korean data, corrections listed in `issues/<slug>.txt`.
2. **Competitor data**: open `store/<id>.txt` (ids in `sid.json`, `sidx.json`) and `web/<slug>-*.txt` for every price, rating, name, device, language, privacy statement and feature. No source: remove it. A purchase period the row doesn't state: remove it.
   “none shown” proves nothing. Never “~할 수 없어요” or “~이 없어요” from a listing's silence. The check date once a page.
3. **Our app**: every claim against the English string and the Korean app page; feature and tier names letter by letter; free limits, trials, what is Pro or 프리미엄. In doubt: `APP_BLUEPRINT.md` §10 (paths in `~/Downloads/githubcode/.agents/product-marketing.md`).
4. **Korea-only pages**: no English twin, so check every sentence against its file. Fair to the other app; no security verdict; attribution in place; nothing copied from the listing. Similar pages must not share sentences, headings or structure: rewrite the weaker one.
5. **Copy-editing** in Korean: full Seven Sweeps plus AI-tell removal on every string, table cells, titles and FAQ included. Rebuild sentences with English order, stacked relative clauses, 의 chains, wrong collocations, wrong particles, wrong spacing (`ko.md` has the fixed forms), five ~해요 in a row, “~하고 싶은 사람에게”
   repeated, vague abstractions, textbook tone. 해요체 throughout, `llms.reason` in 합니다체. Chess, strength training, sleep, shift work, finance and developer vocabulary must be right for people who know the subject. H1 lines break between phrases.
6. **SEO**: the primary query (first line of `kw/<slug>.txt`) in natural form in `seo.title` (30 or fewer), `title`, H1 and `quick_answer`; `quick_answer` stands on its own and answers the query in its first sentence; keywords are real queries; no two of your pages share a title
   pattern, a description or an FAQ set.
7. Each FAQ question is one a Korean reader would type, and the first sentence of its answer answers it.
8. `cd <t3> && python3 build.py <slug> …` until only justified “check” lines remain. No Jekyll, git, map or stamp. Helper scripts in `<t3>/w/r-<first slug>/`.

Fix everything directly. Write `<t3>/log/<slug>.txt` for each page: lines starting `F ` (fix that changed meaning: before → after), `T ` (new tell for the sheet), `I ` (error on the English page, in our app or on another page: file and wrong text), `N ` (doubt for a native
reader). A page without its log file counts as unreviewed. Reply in under 200 words: pages done, the meaning changes that matter most, anything you could not settle.
