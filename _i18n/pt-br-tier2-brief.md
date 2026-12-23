# Writer brief: Portuguese (Brazil) Tier 2 (guides and audience pages)

Never published (`_i18n` is excluded from the build). `<repo>` and `<scratch>` are given in your task.
**Read `_i18n/pt-br-writer-brief.md` first and follow all of it** (register, house rules, tokens, links, front matter, copy-editing
skill). This file adds what is different for Tier 2; where the two disagree, this file wins.

## Your inputs

- The ENGLISH source page (`guides/<slug>.html` or `for/<slug>.html`): it holds the facts and the sections.
- The SPANISH page with the same path under `es/`: STRUCTURAL template only (Liquid, JSON-LD skeleton, card and table markup, how
  links and tokens are written, `{%- include t.html -%}`). Start from a copy of it and replace every Spanish string by text written from
  the ENGLISH page. It carries Spain's prices, ratings, check dates and competitors: replace them all by Brazil's. Never open `pt/`.
- `~/Downloads/githubcode/pt-br-tier2-research-2026-12-23.md`: your page's row in « Proposed pages » (queries, notes).
- `<scratch>/src/desc/<App Store id>.txt`: name, price, Brazilian ratings, minimum iOS and full description of each competitor.
- The Brazilian app pages of our own apps your page names (`pt-br/apps/<slug>/index.md`) and their sections in
  `_i18n/pt-br-glossary.md`: reuse the reviewed wording and feature names.

## Pages

| Page (file under `pt-br/`) | Primary query | Notes |
|---|---|---|
| guides/best-chess-apps-iphone.html | melhor app de xadrez | |
| guides/best-logic-puzzle-games-iphone.html | melhores jogos de raciocínio | H1 «Os melhores jogos de raciocínio lógico para iPhone» or better |
| guides/workout-app-without-subscription.html | app de treino grátis | angle «sem mensalidade», the Brazilian way to say it |
| guides/bill-tracker-without-bank-connection.html | app para organizar contas | rewritten around Mobills and Organizze, see below |
| guides/best-xiangqi-apps-iphone.html | xadrez chinês online | |
| guides/best-shogi-apps-iphone.html | jogar shogi online | |
| for/shift-workers.html | rotina de quem trabalha à noite | YMYL |
| for/apple-health-power-users.html | melhor app de saúde apple watch | YMYL |
| for/calm-productivity.html | apps de produtividade iphone | |
| for/offline-games.html | jogos offline iphone | |
| guides/limitar-tempo-de-uso-iphone.html (local-only) | como limitar tempo de uso iphone | |
| guides/como-colocar-contagem-regressiva-no-iphone.html (local-only) | como colocar contagem regressiva no iphone | |
| guides/app-escala-de-trabalho.html (local-only) | app escala de trabalho | with «12x36» in the title |
| guides/index.html, for/index.html | hubs | second wave |

Primary queries that belong to app pages, never yours in `seo.title` or keywords: analisar partida de xadrez, app de xadrez offline, app para
aprender xadrez (Chessful); jogos de lógica para iphone, jogos sem anúncios iphone (Millrace); quebra-cabeça de lógica (Tare); app de treino
academia, app de treino sem assinatura (LiftLog); app treino apple watch (GymLogger X); lembrete de contas a pagar, controle de contas (AllPaid);
xadrez chinês, xiangqi alone (Xiangqiful); xadrez japonês, shogi alone (Shogiful); app hrv apple watch, app de sono apple watch (Observa);
como dormir de dia quem trabalha à noite (AfterShift); app para organizar rotina, planner diário (Taskful Day); app para bloquear instagram,
bloqueador de apps (EarnLock); app contagem regressiva, widget contagem regressiva iphone (Soon.); jogo de guerra civil americana (Sabres & Rails).
A mention in body text is fine. `seo.keywords`: 5 to 8 real queries from the research file's G lines, written with their accents.

## Competitors: Brazilian data only

- List only apps sold in Brazil. NOT sold: Rocket Money (Truebill), Monarch, Copilot, Tiantian Xiangqi. Drop them and every sentence that
  depends on them. Never a US, Spanish or other country's number.
- Ratings: only from `desc/<id>.txt`, as «Na App Store do Brasil, tem 4,9 de 5, com 65.831 classificações». Give the check date once per page:
  «(App Store do Brasil, consulta em 23 de dezembro de 2026)». Fewer than 20 ratings: no rating sentence.
- Competitor prices: only the ones below, read on apps.apple.com/br on 2026-12-23. Type them as `R$ 12,90` with U+00A0 after `R$`. An English
  dollar figure with no Brazilian price here: drop the number, keep the qualitative fact. Never convert dollars.
  - Chess.com: Gold, Platinum and Diamond memberships, purchase rows from R$ 15,90 to R$ 399,90 (the store doesn't say which are monthly).
    Chessable: monthly membership R$ 49,90, annual R$ 309,90.
  - Hevy Pro: monthly R$ 12,90 or R$ 20,90, yearly R$ 99,90, lifetime R$ 429,90. Strong PRO: 1 month R$ 15,90 or R$ 18,90, 1 year from
    R$ 77,90 to R$ 117,90, Forever R$ 499,90 or R$ 599,90. Fitbod: Monthly Plan from R$ 29,90 to R$ 69,90, a year from R$ 199,90.
    Ten-year box: lowest monthly price × 120 for all three: Strong R$ 1.908, Hevy R$ 1.548, Fitbod R$ 3.588 (state the inputs).
  - Baba Is You R$ 29,90; Threes! R$ 39,90; Aladdin X's Suika game R$ 15,00; Good Sudoku full unlock R$ 29,90; Nonograms Katana VIP R$ 39,90;
    Flow Free unlock all packs and remove ads R$ 29,90; KAMI 2 sells hints and palettes from R$ 6,90.
  - Kakinoki Shogi R$ 29,90; Kanazawa Shogi 2 R$ 39,90. AutoSleep R$ 49,90. Gentler Streak Premium: monthly from R$ 14,90, yearly from
    R$ 99,90, lifetime from R$ 174,90.
  - Mobills Premium: rows from R$ 14,90 to R$ 199,90 (periods not stated). Organizze: Plano Mensal Manual R$ 39,00, Plano Mensal Conectado
    R$ 49,00, Conectado Plus R$ 79,00, Anual R$ 359,90. Plantãozinho: monthly R$ 24,90, yearly R$ 249,90; Rosta sells icons that remove ads from R$ 6,90;
    Supershift Pro: monthly R$ 14,90, yearly R$ 39,90, lifetime R$ 149,90; NextShift Premium rows from R$ 6,90 to R$ 79,90. Pega Plantão shows no
    purchase rows.
- No arithmetic on OUR prices, ever; those come only from tokens.
- Feature claims about a competitor: only what the English page says, or what its own Brazilian listing says (then attribute: «segundo a página do
  app na App Store»). Never describe an app as tested by us.
- Links to competitors in the store: `https://apps.apple.com/br/app/id<ID>`. Competitor names as in English; the Brazilian store title once where it
  helps a reader find it («na App Store do Brasil aparece como “Xadrez - Jogar e Aprender”»).

## Links on Tier 2 pages

- Every internal link through `{% include l.html url="/guides/…/" %}` with the `l_en` marker pattern of the Spanish page: it picks the Brazilian
  page when it exists. Comparisons and journal posts stay English this way, automatically.
- Exception: the local-only pages have no English twin: hard link `/pt-br/guides/limitar-tempo-de-uso-iphone/`,
  `/pt-br/guides/como-colocar-contagem-regressiva-no-iphone/`, `/pt-br/guides/app-escala-de-trabalho/`.
- The Spanish page may hard-link Spanish pages (`/es/alternatives/…`, local-only guides). Use the English source's own link through l.html
  instead, or the matching Brazilian local-only page above; if neither exists, drop the link.

## Known problems on the English pages: don't copy them

- Titles: no «(2026)», «honesto», «guia honesto». No typed «Updated October 2026» line. `dateModified` from `page.last_updated`; `datePublished`
  2026-12-23.
- Chess (I-0482, I-0351): leave out "and our own testing on iPhone, June 2026" (the table comes from public listings). No Chessis card.
- Xiangqi (I-0349, I-0409): Best XiangQi gets no puzzle count unless its listing gives one; check Xiangqi One's offline claim and Xiangqi.com's
  subscription against `desc/6759614712.txt` and `desc/1557911460.txt` and follow the listing.
- Logic (I-0410): Millrace levels can have several solutions; never say every Millrace level has exactly one answer. Tare's pack counts: only what
  `pt-br/apps/tare/index.md` says.
- Workout (I-0411): Caliber (1482405410) is sold in Brazil with 31 ratings; leave out the opinion on what Caliber's price pays for. LiftLog is NOT free: 7 days, then one purchase. Curly quotes in the H1.
- Shogi (I-0354): one wording for Shogi Wars and the Japan Shogi Association, and only as strong as its listing; Kanazawa gets its store link.
- Bill tracker (I-0355): platforms through `{PLATFORMS@allpaid}` / the app-facts pattern of the Spanish page; no unsourced claims about aggregators.
- Apple Health (I-0353): add one short «Isto não é aconselhamento médico» line, as the Spanish page does.
- Calm productivity, shift workers (I-0412): Taskful Day's free limit exactly as `pt-br/apps/taskful-day/index.md` words it.

## Health pages (shift-workers, apple-health-power-users, app-escala-de-trabalho)

Keep every caveat and hedge as strong as in English. No new health claims, numbers or studies; keep English citations. No labour-law statements
(adicional noturno, CLT, legality of a schedule). Apple names from `pt-br-apple-terms.md`; Observa: VFC (SDNN), never RMSSD, and NO iCloud sync.

## Bill tracker (Mobills and Organizze)

Rocket Money and the others aren't sold in Brazil. Rewrite the comparison part around Mobills (921838244) and Organizze (677699286), the two best-known
apps there, using ONLY their listings: both advertise automatic bank connection; Organizze names Open Finance, regulated by the Banco Central, where
you authorize in your bank's app, your password is never given to Organizze and you can revoke it. Be fair: Organizze also sells a Manual plan for people who
enter everything by hand. So never say these apps can't be used without a bank, never call Open Finance unsafe and never say it hands over a bank
password. AllPaid's case: no bank connection at all, no account, bills not whole budgets. Keep the English page's general points only where they
hold in Brazil (an aggregator sees all transactions you consent to share, not only bills). Drop Plaid, OAuth tokens, US banks, bill negotiation cuts.
No claim about their security, fees or data beyond the listing. «conta» can mean bill or bank account: write «contas a pagar» / «conta bancária»
where it could be misread. Structural model: the Spanish twin (it did the same with Fintonic).

## Local-only pages (TRANSLATION.md 6.7)

`local_only: true`, no `ref`, no `translated_from`, permalink `/pt-br/guides/<slug>/`, full `seo`, `quick_answer`, FAQPage + visible FAQ, WebPage +
BreadcrumbList, ItemList where the page lists apps, `datePublished` 2026-12-23. Every fact comes from a source in `<scratch>/src/`; nothing from memory.
Paraphrase; quotes under 15 words. Disclose each time that our app is ours («nosso app»). Our prices only through tokens.

- **limitar-tempo-de-uso-iphone**: structural model `es/guides/limitar-tiempo-de-pantalla-iphone.html`. Apple facts from
  `<scratch>/src/apple/iphbfa595995.txt` and `iphb0c7313c9.txt` (iOS 27 only; say the guide doesn't describe earlier versions). Quote Apple's labels
  letter by letter; one label switches a thing on, another off. Apps: 1497465230 Opal, 1532875441 one sec, 1541027222 ScreenZen, 1609960918 Jomo,
  6444819615 Cape, 866450515 Forest, 1515753232 AppBlock. Keep a listing's «can» as «can». EarnLock from `pt-br/apps/earnlock/index.md`. No parental control.
  People ask: como limitar tempo no Instagram, limite de tempo app iphone, como diminuir o tempo de tela. «Tempo de Uso» is Apple's feature, «tempo de tela»
  the general idea.
- **como-colocar-contagem-regressiva-no-iphone**: structural model `es/guides/como-poner-cuenta-atras-iphone.html`. Apple facts from
  `iphb8f1bf206.txt`, `iph4d0e6c351.txt` (widgets on Tela de Início and Tela Bloqueada). Apps: 1403367428 Contagem Regressiva ◎, 576177593 Countdown Star,
  940109775 Big Days, 917514700 Contagens, 1534850579 Countdown Buddy. Soon. from `pt-br/apps/soon/index.md`. Don't claim iOS has or lacks a countdown
  widget beyond what the Apple pages show. People ask about Enem, viagem, casamento, Natal; the searched phrase is «tela de bloqueio», Apple's name «Tela Bloqueada».
- **app-escala-de-trabalho**: no model page; use the layout of the screen-time guide (hero, quick answer, short explainer cards, comparison table, one
  card per app, our app with « Quando o AfterShift não serve », FAQ, CTA). Apps: 1292109100 Plantãozinho, 672911348 Pega Plantão, 1261610701 Rosta,
  1104165041 Supershift, 1523513035 Shifter, 6742428776 NextShift, plus AfterShift (`pt-br/apps/aftershift/index.md`). Sort by need: anotar plantões e o que
  tem a receber; grupo com coordenador e trocas; ver a escala e as folgas; horas extras e ganhos; dormir e se recuperar entre os turnos. Explain 12x36 (12 horas
  de trabalho, 36 de folga), 5x2, 6x1 and 4x2 only as patterns, without law. AfterShift: 12x36 goes in as an own 2-day cycle, the roster fills 8 weeks
  ahead, free; it has NO pay totals, no team sharing, no shift swaps: say so plainly and send those readers to the other apps. H1 and title with «app
  escala de trabalho» and «12x36». FAQ from real queries: app escala de trabalho grátis, para 12x36, para enfermagem, para iPhone, como fazer escala 12x36.
  Shifter's and Supershift's listings are partly European Portuguese: paraphrase into Brazilian.

## The most common review fixes in the other languages: avoid them

- Hedges softened or hardened; definitions and closers added; conditions dropped (iOS version, Premium, "when you turn it on").
- JSON-LD: keep the skeleton (WebPage / BreadcrumbList / ItemList / FAQPage as separate scripts). `"inLanguage": "pt-BR"`. Every FAQ `name` equals its visible
  `<summary>` letter by letter, and the schema answer says what the visible answer says. No raw " inside JSON strings.
- Tokens single-brace. No U+00A0 inside Liquid tags or tokens. U+00A0 after `R$` and before units; «30%» without a space.
- Spanish leaking in («descargar», «ficha», «valoraciones», «pantalla»). «página do app na App Store», not «ficha». European Portuguese leaking in.
- «sem assinatura» only for LiftLog, Millrace, Mockly, Tare; «sem mensalidade» follows the same rule when it describes an app.
- Gendered reader words, trailing gerunds, «Você» opening every item, one-line closers, «não é X, é Y».

## Before you hand back

`python3 <scratch>/ptbr_lint.py <path under pt-br/>` until only justified lines remain (typed competitor prices from this brief are fine). Also parse your
JSON-LD mentally: no trailing commas. Never build Jekyll, run `i18n.py map` or the stamp script, use git, or touch a file you were not given.

Reply in under 200 words: final H1, `seo.title` with length, competitor facts you dropped for lack of Brazilian data, doubts, English-side errors.
