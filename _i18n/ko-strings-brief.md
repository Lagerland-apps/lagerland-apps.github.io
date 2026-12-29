# Brief: Korean interface strings (`_data/i18n/ko.yml`)

For the writer and the reviewer. Never published. `<scratch>` = the path in your prompt, repo worktree `<scratch>/wt/`.

Read `_i18n/ko.md` (all; final) and `_data/i18n/en.yml` (the source). `_data/i18n/ja.yml` only shows how another language with no Latin grammar solved a pattern; never translate from it.
Look a string up in `_layouts/` and `_includes/` (grep `t.<key>`) whenever you can't tell where it prints or what stands next to it.

- Same keys, same order, same comments as `en.yml`; header comment adapted ("Interface strings, Korean (South Korea)"). Every value translated; placeholders ({name}, {count}, {value} ...), HTML tags and
  entities kept exactly. "Double-quoted" YAML strings on one line.
- Endings by place of printing:
  - shared strings (site_*, feed_*, header, nav, footer, dates, words, categories, series, badges, table labels): noun phrases, no 요 and no 니다;
  - app page, support page, hub, 404 and sale strings: 해요체;
  - `privacy_*` strings printed by the policy layout, `journal_*`, `lf`, `llms_*`: 합니다체 where a sentence is needed.
- {name} is an app name in Latin letters with either kind of final sound: never put a particle that depends on it right after it. Rebuild: "{name} 앱의 ...", "{name}: ...", "{name} 지원", "{name} 개인정보 처리방침", "{name}에서".
  Same for {count}, {value}, {date}, {product}, {platforms}.
- Badge: `badge_line1` "App Store에서", `badge_line2` "다운로드 하기" (Apple's own artwork, the large line first). `badge_aria` "App Store에서 {name} 다운로드".
- Dates: `date_long` and `date_dmy` "{Y}년 {month} {d}일", months "1월" to "12월", `day_one` "1".
- `support_words`: lowercase, comma-separated Korean words that mark an app FAQ question as a support question (동기화, icloud, 내보내기, 백업, 삭제, 데이터, 구독, 취소, 해지, 환불, 복원, 구입, 가격, 요금, 무료, 유료, 평생, 가족 공유, 계정, 오프라인 ...).
- Short labels stay short: nav, buttons, pills and stamps have to fit at 320 px.
- What en.yml says is what ko.yml says: no fact added, none dropped. "independent studio" = 독립 앱 스튜디오; never say one person makes the apps.
- Written the way a Korean product team would write it. Then apply `~/.claude/skills/copy-editing/SKILL.md` (Seven Sweeps, AI tells) and the tells in `ko.md`.
- Before handing back: `python3 <scratch>/tools/strcheck.py <scratch>/wt` until only justified lines remain. No Jekyll build, i18n.py, stamp or git.
