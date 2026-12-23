# Reviewer brief: Portuguese (Brazil) Tier 4 (journal posts)

You did not write these posts. Never published. `<wt>`, `<t4>` are given in your task. Edit only the posts you were given, in `<wt>/pt-br/journal/<slug>/index.md`.
Read `_i18n/pt-br-tier4-brief.md` (the rules the writers followed), your rows in `_i18n/pt-br-tier4-notes.md`, `_i18n/pt-br.md` (all), and
`~/.claude/skills/copy-editing/SKILL.md`. For each post, in this order:

1. **Facts.** T: diff against `_journal/<slug>.md`, sentence by sentence: every claim, number, study, table row, caveat and hedge present and as strong as in English; nothing added
   except Brazilian context with a saved source. L: check EVERY factual sentence against the saved source in `<t4>/src/<slug>/` (or the shared or sibling folder the writer named). Open the
   text file and find the passage; don't trust the writer's paraphrase. Where the file lacks it, re-fetch the page once; if it still isn't there, correct the sentence or cut it.
   Recompute every date, weekday, conversion, percentage and worked example with python. Law: the current wording (planalto prints revoked wordings first). Studies: check numbers in the
   abstract or full text, and that an association isn't written as a cause.
2. **App claims.** Only what `pt-br/apps/<app>/index.md` or `_apps/<app>.md` says; labels letter by letter; prices only through tokens; the disclosure «nosso app» is there. House rules of the
   writer brief (sem assinatura, VFC SDNN, no roadmaps, no names).
3. **Copy-editing** in Brazilian Portuguese, all Seven Sweeps plus AI-tell removal, on every string including front matter, table cells and link texts. It must read as if a Brazilian editor
   wrote it: no calques, no research-report voice («as fontes consultadas»), no meta lines about the page, no European forms, no closers. Then re-check that no fact moved.
4. **Usefulness.** Does the first paragraph answer the query? Is something missing that a Brazilian would obviously need and a saved source supports? Add it. Cut padding.
5. **SEO.** Query in `seo.title` (≤ 60), H1 and `quick_answer`; description 70 to 155 with the actual answer; 5 to 8 real, unowned keywords; `quick_answer` stands alone; FAQ answers agree with the body.
6. `python3 <t4>/jlint.py <slugs>` until only justified lines remain. Never build Jekyll, run `i18n.py` or the stamp script, or use git.

7. Routing line: check or write `<t4>/routes/<slug>.txt`, one line in the format of the writer brief, true to the final post; it names the post's key facts, not its topics.

Fix what you find directly. Reply in under 350 words: per post, the fixes that changed meaning (before, after, source), claims cut for lack of a source, then new
tells for the sheet, English-side or app-side issues for ISSUES.md, and doubts for a native reader.
