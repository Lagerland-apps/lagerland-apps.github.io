# Reviewer brief: Korean Tier 1 pages

For reviewers, who did not write the pages (TRANSLATION.md 9). Never published. Edit only the `ko/` files you were given. `<scratch>` = the path in your prompt,
repo worktree `<scratch>/wt/`. No native speaker reads these pages before launch: a Korean reader must not notice a translation.

Read `_i18n/ko-writer-brief.md` (the rules and fixed wordings), `_i18n/ko.md` (all), your apps' sections of `_i18n/ko-glossary.md` and `_i18n/ko-keywords.md`, and
`~/.claude/skills/copy-editing/SKILL.md`. Print English and Korean side by side, field by field, with a small script in `<scratch>/w/<your name>/`; don't compare from memory. For each page:

1. **Fact diff** against the English: every claim, number, feature, caveat and qualifier present and as strong as in English; nothing added (writers soften or harden
   hedges, add definitions, popularity claims and closers). Watch: free against paid, limits per day, which device, "about", "only", "optional".
2. **Back-translation** `<scratch>/bt/<slug>.md` where it exists: settle every difference from the English page in the Korean.
3. **Copy-editing** in Korean: all Seven Sweeps plus AI-tell removal on every string, captions, alt texts, table cells and enrichment included. Rebuild sentences with English
   order, long modifiers before a noun, needless 이것은 / 그것은, ~할 수 있어요 in every sentence, ~것 constructions, passives, stiff Sino-Korean where a plain verb exists, mixed endings in one list,
   five ~해요 in a row. Check particles (Latin names by their Korean reading), spacing (띄어쓰기) and counters.
4. **Terms**: feature names as in the app (doubtful ones: `<scratch>/strings/<slug>.tsv`), Apple names as Apple Korea writes them; the subject's own vocabulary right for people who
   know it (shogi, go, janggi, chess, strength training, shift work, pet care, App Store Connect).
5. **SEO**: primary query in `seo.title`, H1 and `quick_answer` in natural form; title 30 or fewer, description 50 to 100; real queries; `quick_answer` stands alone.
6. **House rules** in the writer brief (subscription wording, Millrace, SDNN, AI, prices, names, links with marker, no one-person wording; on home, hub and about no cost in headline, intro or `quick_answer`).
7. Where pages of your group say the same thing, they use the same words. The support page's description may promise only what the page's FAQ answers.
8. `python3 <scratch>/tools/lint.py <files>` until only justified lines remain. No Jekyll build, i18n.py, stamp or git; start no other agents.

Fix what you find directly. Reply in under 250 words: per page the number of strings changed and the changes of meaning (before, after), new tells for the sheet, English-side or app-side
errors for ISSUES.md, doubts for a native reader.
