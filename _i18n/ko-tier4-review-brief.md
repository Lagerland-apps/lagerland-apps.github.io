# Reviewer brief: Korean Tier 4 (journal posts)

You did not write these posts. Never published. `<t4>` is given in your task, `<wt>` is `<t4>/wt`. Edit only the posts you were given, in `<wt>/ko/journal/<slug>/index.md`, and their `<t4>/routes/<slug>.txt`.
No native speaker reads these pages before they go live: a Korean reader must not notice a translation, and nobody may find a false statement on health, law, money, pets or a game's rules.
Read `<wt>/_i18n/ko-tier4-brief.md` (the rules the writers followed), your slugs in `<wt>/_i18n/ko-tier4-notes.md`, `<wt>/_i18n/ko.md` (all but the keyword tables), and `~/.claude/skills/copy-editing/SKILL.md`. For each post, in this order:

1. **Facts.** T: diff against `<wt>/_journal/<slug>.md`, sentence by sentence: every claim, number, study, table row, caveat and hedge present and as strong as in English; nothing added except Korean context with a saved source; known English errors from the notes written right.
   L: check EVERY factual sentence against the saved source in `<t4>/src/<slug>/` (or `_shared`, or the sibling folder the post's link points to). Open the text file and find the passage; don't trust the writer's paraphrase. Where the file lacks it, re-fetch the page once; if it still isn't there, correct
   the sentence or cut it. When a source goes, everything that leaned on it goes too (« same study », tips, FAQ, quick_answer). Recompute every date, weekday, conversion, percentage and worked example with python. Law: the wording in force, with commencement dates and exceptions. Studies: numbers in the abstract or full text; an association isn't a cause.
2. **App claims.** Only what `<wt>/ko/apps/<app>/index.md` or `<wt>/_apps/<app>.md` says; labels letter by letter; prices only through tokens; the post says once that Lagerland Apps made the app. House rules at the end of the writer brief's language section.
3. **Copy-editing** in Korean, all Seven Sweeps plus AI-tell removal, on every string including front matter, table cells, link texts and the routing line. It must read as if a Korean editor wrote it: rebuild sentences with English order, long modifiers before a noun, stacked 의, needless 이는 / 이것은, wrong collocations, report voice, textbook tone, the same
   sentence ending four times in a row, mixed forms in one list. Particles, spacing, counters. The subject's own vocabulary must be right for people who know it. Then re-check that no fact moved.
4. **Usefulness.** Does the first paragraph answer the query? Is something missing that a Korean reader would obviously need and a saved source supports? Add it. Cut padding.
5. **SEO.** Query in natural form in `seo.title` (30 or fewer, spaces included), H1 and `quick_answer`; description 50 to 100 with the actual answer; 5 to 8 real, unowned keywords; `quick_answer` stands alone; FAQ answers agree with the body and answer in their first sentence.
6. `cd <t4> && python3 jlint.py --fix-read <slugs>` until only justified lines remain. Never build Jekyll, run `i18n.py` or the stamp script, use git or start other agents. A site that refuses automated requests is no source by any route.
7. Routing line in the brief's format: the H1 letter by letter, the key facts, true to the final post.

Fix what you find directly. When a post is done, write `<t4>/log/<slug>.txt` with these lines (leave out empty ones): `F: <fix that changed meaning: before → after, source>`, `T: <new tell for the sheet, wrong → right>`, `I: <error in the English original, in one of our apps or on another page, with file and evidence>`,
`N: <doubt for a native reader>`. One item per line. That file marks the post as reviewed; a post without it won't be committed.
Reply in under 130 words, in English: the fixes that changed meaning, claims you cut, anything the main session must decide.

**Added 2026-12-30:** `fetch.py` now checks robots.txt and `refused.txt` on every redirect hop. For each external link of your posts run `python3 -I fetch.py --chain "<url>"`: a reason in the answer means the page is no source. For studies use `paper.py` and cite the PubMed or DOI address, whose facts must be in the abstract or in a full text you may read.
**Laws:** law.go.kr prints amended articles before they take effect. `<t4>/future_law.txt` lists, for each saved law, the amendments whose 시행일 is still ahead and the articles they touch (for example 가축전염병 예방법 제60조 from 1 April 2027, 도로교통법 제160조 from 3 June 2027, 근로기준법 제60조 from 10 June 2027). If your post states such an article, read the version in force today: `https://www.law.go.kr/법령/<법령명>/(시행일,공포번호,공포일)`, and say when a change is coming if readers need it.

**Requests:** use only the scripts here (fetch.py, law.py, byl.py, paper.py). If you must call a public service directly, the program name is `source-check/1.0`: never our studio, site or app names, never an e-mail address, never a browser name.
