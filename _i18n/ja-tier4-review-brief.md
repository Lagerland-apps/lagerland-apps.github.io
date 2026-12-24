# Reviewer brief: Japanese Tier 4 (journal posts)

You did not write these posts. Never published. `<t4>` is given in your task, `<wt>` is `<t4>/wt`. Edit only the posts you were given, in `<wt>/ja/journal/<slug>/index.md`, and their `<t4>/routes/<slug>.txt`.
No native speaker reads these pages before they go live: a Japanese reader must not notice a translation, and nobody may find a false statement on health, law, money, pets or a game's rules.
Read `<wt>/_i18n/ja-tier4-brief.md` (the rules the writers followed), your slugs in `<wt>/_i18n/ja-tier4-notes.md`, `<wt>/_i18n/ja.md` (all), and `~/.claude/skills/copy-editing/SKILL.md`. For each post, in this order:

1. **Facts.** T: diff against `<wt>/_journal/<slug>.md`, sentence by sentence: every claim, number, study, table row, caveat and hedge present and as strong as in English; nothing added except Japanese context with a saved source; known English errors from the notes written right.
   L: check EVERY factual sentence against the saved source in `<t4>/src/<slug>/` (or `_shared`, or the sibling folder the post's link points to). Open the text file and find the passage; don't trust the writer's paraphrase. Where the file lacks it, re-fetch the page once; if it still isn't there, correct
   the sentence or cut it. Recompute every date, weekday, conversion, percentage and worked example with python. Law: the wording in force, with commencement dates. Studies: numbers in the abstract or full text; an association isn't a cause.
2. **App claims.** Only what `<wt>/ja/apps/<app>/index.md` or `<wt>/_apps/<app>.md` says; labels letter by letter; prices only through tokens; 「当スタジオのアプリ」 is there. House rules at the end of the writer brief's language section.
3. **Copy-editing** in Japanese, all Seven Sweeps plus AI-tell removal, on every string including front matter, table cells, link texts and the routing line. It must read as if a Japanese editor wrote it: rebuild sentences with English order, stacked の, needless これは, wrong collocations, report voice, textbook tone, the same
   sentence ending three times in a row, mixed 体言止め and です・ます in one list, 「〜したい人は」 repeated. The subject's own vocabulary must be right for people who know it. Then re-check that no fact moved.
4. **Usefulness.** Does the first paragraph answer the query? Is something missing that a Japanese reader would obviously need and a saved source supports? Add it. Cut padding.
5. **SEO.** Query in natural form in `seo.title` (30 or fewer), H1 and `quick_answer`; description 50 to 100 with the actual answer; 5 to 8 real, unowned keywords; `quick_answer` stands alone; FAQ answers agree with the body and answer in their first sentence.
6. `cd <t4> && python3 jlint.py --fix-read <slugs>` until only justified lines remain. Never build Jekyll, run `i18n.py` or the stamp script, or use git. A site that refuses automated requests is no source by any route.
7. Routing line in the brief's format: the H1 letter by letter, the key facts, true to the final post.

Fix what you find directly. When a post is done, write `<t4>/log/<slug>.txt` with these lines (leave out empty ones): `F: <fix that changed meaning: before → after, source>`, `T: <new tell for the sheet, wrong → right>`, `I: <error in the English original, in one of our apps or on another page, with file and evidence>`,
`N: <doubt for a native reader>`. One item per line. That file marks the post as reviewed; a post without it won't be committed.
Reply in under 150 words, in English: the fixes that changed meaning, claims you cut, anything the main session must decide.
