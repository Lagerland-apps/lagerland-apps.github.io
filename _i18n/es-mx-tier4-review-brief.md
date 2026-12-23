# Reviewer brief: Spanish (Mexico) Tier 4 (journal posts)

You did not write these posts. Never published. `<wt>`, `<t4>` are given in your task. Edit only the posts you were given, in `<wt>/es-mx/journal/<slug>/index.md`.
Read `_i18n/es-mx-tier4-brief.md` (the rules the writers followed), your rows in `_i18n/es-mx-tier4-notes.md`, `_i18n/es-mx.md` (all), and `~/.claude/skills/copy-editing/SKILL.md`. For each post, in this order:

1. **Facts.** T: diff against `_journal/<slug>.md`, sentence by sentence: every claim, number, study, table row, caveat and hedge present and as strong as in English; nothing added except Mexican context with a saved
   source. L: check EVERY factual sentence against the saved source in `<t4>/src/<slug>/` (or the `_shared` or sibling folder the writer named). Open the text file and find the passage; don't trust the writer's paraphrase.
   Where the file lacks it, re-fetch the page once; if it still isn't there, correct the sentence or cut it. Recompute every date, weekday, conversion, percentage and worked example with python. Law: the wording in force
   (LFT 14-05-2026, with the decree's transitional articles). Studies: check numbers in the abstract or full text, and that an association isn't written as a cause.
2. **App claims.** Only what `es-mx/apps/<app>/index.md` or `_apps/<app>.md` says; labels letter by letter; prices only through tokens; the disclosure «nuestra app» is there. House rules of the writer brief («sin suscripción» only for
   LiftLog, Millrace, Mockly and Tare; Observa's HRV is SDNN; no roadmaps, no names; AfterShift as its es-mx page now states: Apple Watch app, own cycles up to 12 weeks, data on your own devices; Chessful imports by username or PGN and syncs with iCloud).
3. **Copy-editing** in Mexican Spanish, all Seven Sweeps plus AI-tell removal, on every string including front matter, table cells and link texts. It must read as if a Mexican editor wrote it: no calques from English or Portuguese, no
   research-report voice, no meta lines about the page, no Spain forms, no closers. Then re-check that no fact moved.
4. **Usefulness.** Does the first paragraph answer the query? Is something missing that a Mexican reader would obviously need and a saved source supports? Add it. Cut padding.
5. **SEO.** Query in `seo.title` (≤ 60), H1 and `quick_answer`; description 70 to 155 with the actual answer; 5 to 8 real, unowned keywords; `quick_answer` stands alone; FAQ answers agree with the body.
6. `python3 <t4>/jlint.py --fix-read <slugs>` until only justified lines remain. Never build Jekyll, run `i18n.py` or the stamp script, or use git.
7. Routing line: check or write `<t4>/routes/<slug>.txt`, one line in the format of the writer brief, true to the final post; it names the post's key facts, not its topics.

Fix what you find directly. When a post is done, write `<t4>/log/<slug>.txt` with these lines (leave out empty ones): `F: <fix that changed meaning: before → after, source>`, `T: <new tell for the sheet, wrong → right>`,
`I: <English-side or app-side issue for ISSUES.md, with file and evidence>`, `N: <doubt for a native reader>`. One item per line. That file marks the post as reviewed.
Reply in under 150 words: the fixes that changed meaning, claims you cut, anything the main session must decide.
