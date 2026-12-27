# Language sheet: Portuguese (pt), Portugal

Never published (`_i18n` is excluded from the build). Rulebook: TRANSLATION.md. Read this sheet before writing or
reviewing any Portuguese page. Every decision a translator would otherwise make differently per page lives here.

## Status

| Item | Status |
|---|---|
| Setup (config default, locales.yml block, `_data/i18n/pt.yml`, sitemap and feed stubs) | done 2026-11-19 (pt.yml written by one agent, reviewed and copy-edited by another: 38 values changed) |
| Keyword research (Tier 1) | done 2026-11-19 from Google suggest, Bing, App Store hints and the iTunes Search API; Search Console for Portugal not read (Claude in Chrome not connected, built-in browser not signed in, no export on disk) |
| Tier 1 pages | written and reviewed 2026-11-19, no native review yet: home, apps hub, 21 app pages (Clippet unlisted), 21 support pages, 21 privacy policies + Clippet terms, about, support hub, transparency (+ `_data/i18n_transparency/pt.yml`). AI files and OG cards in batch 6 (/pt/llms.txt, /pt/llms-full.txt, 21 OG cards) |
| Live | yes, `live: true` since 2026-11-19 (Tier 1; go-live commit not yet pushed) |
| Tier 2 | batch 1 written and reviewed 2026-11-19, no native review yet: both hubs, chess, logic, workout and xiangqi guides, 3 /for/ pages, local-only /pt/guides/limitar-tempo-de-ecra-iphone/. Batch 2 (same day): shogi guide, bill tracker rewritten around Wallet (BudgetBakers) and Spendee (the two apps sold in Portugal whose own listing says they connect to the bank; Portugal has no single default like Fintonic), local-only /pt/guides/como-fazer-contagem-decrescente-iphone/. Tier 2 complete; for/indie-ios-developers stays English-only. Research: ~/Downloads/githubcode/pt-tier2-research-2026-11-19.md; briefs `_i18n/pt-tier2-brief.md`, `_i18n/pt-tier2-review-brief.md` |
| Tier 3 | batch 1 written and reviewed 2026-11-19, no native review yet: hub /pt/alternatives/ and 10 comparisons (WHOOP, Oura, Splitwise, Tricount, Hevy, Chess.com, Lichess, PDF Expert, Forest, Opal). No local-only comparison: no Portugal-born competitor has demand (the gap found is a guide, `app para dividir despesas`). Research: ~/Downloads/githubcode/pt-tier3-research-2026-11-19.md; store data ~/Downloads/githubcode/pt-tier3-store-2026-11-19.md; briefs `_i18n/pt-tier3-brief.md`, `_i18n/pt-tier3-review-brief.md`. Batch 2 (same day): Documents by Readdle, Bevel, AutoSleep, Gentler Streak, Strong, Fitbod, one sec, ScreenZen, RISE, Habitica; hub now 20; store data ~/Downloads/githubcode/pt-tier3-store-batch2-2026-11-19.md; brief `_i18n/pt-tier3-batch2-brief.md`. Batch 3 (same day): Flow Free, Two Dots, KAMI 2 (first Millrace comparisons), Productive, Streaks, HandBrake, CloudConvert, Welltory, Jefit, Settle Up; hub now 30; store data ~/Downloads/githubcode/pt-tier3-store-batch3-2026-11-19.md; brief `_i18n/pt-tier3-batch3-brief.md`. Batch 4 (same day), the must-have comparisons left after a scan of the 64 consumer-facing English comparisons still untranslated: Athlytic, HRV4Training (Observa), StrongLifts 5x5 (GymLogger X), LADDER (LiftLog), Countdown Star (Soon., its first), iZip, Image Size («Tamanho da Imagem»), Convertio, Wondershare UniConverter (MediaKit), Magnus Trainer, Chessable (Chessful), Nonograms Katana, Baba Is You (Tare, its first), Wikipedia app, Kiwix (WanderWiki, its first), Jomo (EarnLock); hub now 46 with new sections «Contagem decrescente» and «Wikipédia e leitura»; store data ~/Downloads/githubcode/pt-tier3-store-batch4-2026-11-19.md (Convertio's only Portuguese listing is a third-party app: not used); briefs `_i18n/pt-tier3-batch4-brief.md`, `_i18n/pt-tier3-batch4-review-brief.md`. The remaining English comparisons have little or no Portuguese demand (skip list in the research file § Batch 4). Tier 3 complete for now |
| Tier 4 | batch 1 written and reviewed 2026-11-19, no native review yet: hub /pt/journal/ («Blog») and 10 posts: how-many-steps-a-day-to-aim-for, how-long-to-rest-between-sets, choosing-a-strength-program-you-will-finish, when-to-deload, apple-watch-hrv-without-a-baseline, puppy-and-kitten-vaccination-schedule (Portugal rabies rule from DGAV, EU travel rule from Your Europe), how-much-to-tip-in-the-us, find-every-recurring-charge (Rocket Money replaced with Wallet and Spendee from their Portuguese listings), puzzle-games-without-ads-or-lives and the local-only /pt/journal/converter-mkv-para-mp4/. Inbound links from the workout, bill-tracker, logic-puzzle and screen-time guides, /pt/for/apple-health-power-users/ and /pt/alternatives/handbrake/. Research: ~/Downloads/githubcode/pt-tier4-research-2026-11-19.md (next candidates there); briefs `_i18n/pt-tier4-brief.md`, `_i18n/pt-tier4-review-brief.md`. Batch 2 (same day): the 1RM translation and 9 local-only posts: frequencia-cardiaca-em-repouso, sono-profundo, sono-rem (SNS 24, Fundação Portuguesa de Cardiologia, NHLBI, Manual MSD, Associação Portuguesa do Sono), feriados-2027 (Código do Trabalho arts. 234–236, names from the MNE consular list), sobrecarga-progressiva, series-por-musculo-por-semana (ACSM 2009 and 2026, Schoenfeld 2017), turnos-rotativos (Código do Trabalho arts. 214, 220–225), desparasitar-gato-e-cao (ESCCAP Portugal and the current English ESCCAP schemes, DGAV) and extrair-audio-de-video; hub now 20. Brief `_i18n/pt-tier4-batch2-brief.md`. Batch 3 (same day): translations rpe-and-rir-explained, compress-a-video-for-email (with «e-mail» in prose), double-progression-explained (Plotkin 2022 and ACSM 2009 figures stated as the sources give them, I-0438), and 7 local-only posts: aquecimento-antes-do-treino, pulgas-e-carracas (ESCCAP GL3, DGAV), passaporte-animal-de-companhia (Your Europe, DGAV), reduzir-tamanho-pdf-mac, abrir-ficheiro-rar, vo2-max (Apple pt-pt, Apple white paper, JAMA 2018) and gorjeta-em-portugal (DGC/AHRESP guide 2023); hub now 30. Brief `_i18n/pt-tier4-batch3-brief.md`. Batch 4 (same day): 10 local-only posts: frequencia-respiratoria-normal, saturacao-de-oxigenio-normal, zonas-de-frequencia-cardiaca (MedlinePlus, SNS 24, AHA, Tanaka 2001, Apple pt-pt), leishmaniose-cao (DGAV, ESCCAP GL5), vacina-raiva-gato (DGAV, Your Europe, AAHA/AAFP), regras-do-xadrez (FIDE Laws 2023, FPX terms), juntar-pdf-mac, cafeina-quanto-tempo-dura (EFSA, DGS), ciclo-circadiano (NIGMS, APS, AASM, NHS, CDC) and quantos-dias-faltam-para-o-natal; hub now 40. Brief `_i18n/pt-tier4-batch4-brief.md` |
| Native review | none (NATIVE REVIEWER: none). Every page is logged as "no native review yet" |
| Build time | 72 s before Portuguese (main at the setup, 2026-11-19, other sessions' agents running); 85 s with Portuguese Tier 1 (762 audited pages) |

## Market and register

- Market: Portugal. Folder `/pt/`, `<html lang="pt-PT">`, hreflang `pt-PT` (the bare `pt` moved to `/pt-br/` on 2026-12-23)
  (TRANSLATION.md 2: moving the bare tag later changes only hreflang, never a URL), og:locale `pt_PT`, territory PRT,
  currency EUR. Brazilian readers who land here see EUR prices; the App Store link opens their own storefront.
- Engines (TRANSLATION.md 7.4): Google first, then Bing (also feeds DuckDuckGo, Ecosia, Copilot). Tools: Search
  Console, Bing Webmaster Tools. IndexNow covers Bing and the engines that use it.
- **Formality: impersonal, as Apple Portugal writes (proposed 2026-11-19, to confirm with the owner).** Third-person
  imperatives without a pronoun where an instruction is needed («Toque em», «Abra», «Descarregue», «Contacte»),
  infinitives on buttons and labels («Ver todas as apps», «Restaurar compras»), impersonal sentences otherwise
  («os dados ficam no iPhone»). «o seu / a sua» only where a possessive can't be avoided. Never «você», never «tu».
  Reasons:
  1. TRANSLATION.md 13 for pt: «tu, or impersonal phrasing; avoid você». This is the impersonal option.
  2. Apple Portugal never writes tu or você: 0 hits in 51 iPhone guide pages, the Watch and Mac guides, 15 support
     articles and apple.com/pt marketing. It writes «Toque» (620 in the iPhone guide), «Vá», «Abra», «Clique» and
     «o seu / a sua» (348) (pt-apple-terms.md, Register).
  3. Our own apps split: tu in AfterShift, Chessful (lessons; its paywall mixes), EarnLock, LiftLog, Millrace,
     Soon. (main app), Pawza and Clippet; formal third person in AllPaid, AppMeta, AppMeta Pulse, MediaKit, Observa,
     RightSplit, Shogiful, Tare, Taskful Day, WanderWiki and Xiangqiful, and in most of our Portuguese store texts
     (pt-glossary.md, register counts per app). A tu site would contradict Apple and most of the apps; impersonal copy
     reads naturally next to both.
  Consequence: quote app UI nouns and labels, not whole UI sentences (a quoted sentence would carry the app's own
  register).
- European Portuguese only, AO90 spelling: ecrã, telemóvel, utilizador, ficheiro, partilhar, descarregar,
  palavra-passe, Definições, equipa, registar, gerir, guardar, apagar, contacto, receção, ativo, ótimo,
  «estar a fazer». Never the Brazilian forms: tela, celular, usuário, arquivo, compartilhar, baixar, senha, Ajustes,
  equipe, registrar, gerenciar, salvar, contato, cadastro, aplicativo, academia (for gym: ginásio), gerund
  progressives («está fazendo»), clitic before the verb at a sentence start («Me ajuda»).

## Typography and punctuation

House rules (TRANSLATION.md 8.3), with the characters to type:

- Quotes: «…» (Portuguese press style; TRANSLATION.md lets pt choose), no inner spaces; inner quotes “…”. Apple
  Portugal's guides use “…” for UI labels; the site uses «…» throughout for consistency. A one-word UI label is
  written bare; a multi-word label goes in «…». Full stop after the closing quote.
- Menu paths: Definições > [o seu nome] > Assinaturas (spaces around >; Apple's exact labels).
- Headings and labels in sentence case: only the first word and proper names take a capital (Apple Portugal's
  title case on feature names, «Partilha com a família» excepted as written, is not a model for headings).
- No em or en dashes. Apple Portugal uses a spaced em dash; the site does not. Ranges «de 3 a 5 kg» or «entre 3 e 5».
  Lists «A, B e C» (no comma before e/ou).
- Numbers: decimal comma (4,8); thousands with a no-break space from five digits on (12 500), four digits without a
  separator (6005), as Apple Portugal writes them. Percent with NO space: «30%» (Apple Portugal, 576 to 0). No-break
  space U+00A0 between a number and €, units: `3,99 €`, `35 °C`, `8 h`, `5 GB`. Metric units only.
- Times: 24-hour, «22:30». Dates in prose: «26 de outubro de 2026», months lowercase, «1 de novembro» (no ordinal).
  Templates use date.html.
- «app» in body copy, feminine («a app», «as apps»; Apple Portugal's articles, marketing and App Store text write
  app, its user guides «aplicação»). «aplicação» in titles and H1s where the search phrase uses it.
- Gender: «a App Store» (feminine, Apple Portugal 38 to 0), «a Mac App Store», «o Apple Watch», «o iPhone», «o iPad»,
  «o Mac», «a Apple», «o iCloud».
- App names take the masculine article, as Apple Portugal writes its own apps («o Safari», «o Pages»): «o Observa»,
  «o AllPaid», «o Pawza», «o Soon.», «do Chessful», «no MediaKit». The common noun stays feminine: «a app», «esta app».
  Decision 2026-11-19, the same on every Portuguese page.
- Anglicisms: Portuguese word where Apple Portugal or common use has one (subscrição, Definições, cópia de segurança,
  captura de ecrã, descarregar). English where Portuguese searchers and Apple keep it: App Store, App Store Connect,
  widget, Dynamic Island, Apple Watch, iCloud, Siri, ASO, privacy manifest, puzzle.

## Formats (checked 2026-11-19 against the Portuguese App Store)

Source: the iTunes lookup API (`itunes.apple.com/lookup?country=pt&lang=pt_pt`) and the apps.apple.com/pt product
pages for Mockly (id6756589122, paid), Things 3 (id904237743), Observa and LiftLog (pt-apple-terms.md, storefront
section; raw bytes read).

| What | Format seen | Where | In the site |
|---|---|---|---|
| Price | `14,99 €`, `9,99 €` (U+00A0 before €), IAP rows `24,99 €` | Mockly, Things 3 | locales.yml `EUR: position after, space U+00A0, decimal ",", group U+00A0` |
| Free app | `Grátis` (web page; the API says «Gratuito»), «Compras integradas» | product pages | `strings.free: "Grátis"` |
| Get button | Obter | product pages | badge text is Apple's artwork wording, see below |
| Thousands | `2 000 000:1` (U+00A0); `1000 nits` | Apple Portugal | `group: U+00A0` |
| Rating | `4,8`, «298 classificações», «425 mil classificações» | App Store | `strings.decimal: ","` |
| Dates | «29 de setembro de 2026» in running text | support.apple.com/pt-pt | `date_long "{d} de {month} de {Y}"` |

Price line pattern: `Grátis, Premium desde 3,99 €/mês, 24,99 €/ano ou 59,99 € vitalício` (strings.from «desde»,
per_month «/mês», per_year «/ano», lifetime «vitalício», or «ou»). Zero price on plan cards: `{P_ZERO}` → `0 €`.

Note: the Portuguese App Store shows the developer's personal name and address (seller line). That name never goes
on the site; attribute to "Lagerland Apps".

## Glossary

Companion files: `_i18n/pt-glossary.md` (per app: Portugal coverage, feature names verbatim from the string catalogs,
Portuguese App Store name and subtitle, tier names, register, flags) and `_i18n/pt-apple-terms.md` (Apple Portugal's
own names, each with its Apple source URL). Rule: a feature name is written exactly as the app's pt-PT interface shows
it, unless the glossary flags it as Brazilian or defective; an Apple product or feature name exactly as Apple Portugal
writes it.

**Language claims.** Never say **Mockly** is in Portuguese (Portugal): it is pt-BR only, and its Portuguese store listing
is Brazilian too. **GymLogger X** supports European Portuguese (owner decision 2026-11-19: pt-PT devices get its base
`pt` strings), so its page may say it is in Portuguese; its text is still largely Brazilian (2737 of 2923 strings equal
pt-BR, I-0341), so never quote its UI sentences. The other 19 (18 live plus Clippet) have a pt-PT catalog (99 to 100 % of
keys); AllPaid, AppMeta, Pulse,
Chessful, Observa, Shogiful and Xiangqiful carry a large share of Brazilian text inside pt-PT (46 to 90 % of values
identical to pt-BR), so never quote their UI sentences, and check every UI noun from them against the flags. Gaps to
keep off the pages: AllPaid's Siri phrases and AfterShift's calendar prompt are English only; Pawza's camera and photo
prompts are English only; LiftLog has 8 untranslated statistics labels.

The terms that matter most across the site:

| English | Portuguese on the site | Source |
|---|---|---|
| (address) you | impersonal; third-person imperative without pronoun; never você or tu | this sheet |
| Download on the App Store (badge) | Descarregar na / App Store (Mac: Descarregar na / Mac App Store) | Apple badge artwork pt-pt (tools.applemediaservices.com) |
| Free (price) | Grátis | Portuguese App Store |
| In-App Purchases | Compras integradas | Portuguese App Store |
| subscription / cancel | «subscrição» in prose (the searched word: «cancelar subscrição iphone»; most apps' word); Apple's own labels quoted exactly: Definições > [o seu nome] > Assinaturas > «Cancelar assinatura» | keyword research; support.apple.com/pt-pt/118428 |
| request a refund | «Pedir um reembolso» (reportaproblem.apple.com) | support.apple.com/pt-pt |
| lifetime (purchase) | «vitalício / vitalícia» (all pt-PT catalogs); «compra única» in prose | app catalogs |
| Family Sharing | Partilha com a família | Apple Portugal |
| Data Not Collected | Dados não recolhidos (section «Privacidade da app») | Portuguese App Store |
| Health app / Apple Health | a app Saúde (Apple Portugal has no «Apple Health» name; «a app Saúde da Apple» where the brand is needed) | Apple Portugal |
| Heart Rate Variability (HRV) | variabilidade da frequência cardíaca (VFC); always SDNN for Apple Health; «VFC (SDNN)» on Observa. Portugal keeps the accent in «cardíaca» | Apple Portugal, Observa catalog |
| Resting heart rate | frequência cardíaca em repouso | Apple Portugal |
| Sleep stages | Acordado, REM, essencial, profundo | Apple Portugal |
| Screen Time | Tempo de ecrã | Apple Portugal |
| Focus / Sleep Focus | modo de concentração / modo de concentração «Dormir» | Apple Portugal |
| Home Screen / Lock Screen / widgets | ecrã principal / ecrã bloqueado / widgets | Apple Portugal |
| Live Activities / Smart Stack / StandBy | atividades em tempo real / pilha inteligente / Em espera | Apple Portugal |
| iCloud sync | sincronização com o iCloud | Apple Portugal, app catalogs |
| Settings (iOS) | Definições (Mac: Definições do Sistema) | Apple Portugal |
| Shortcuts / Wallet / Weather | Atalhos / Carteira / Meteorologia | Apple Portugal |
| Workout (Apple) | Treino | Apple Portugal |
| VO2 max / Cardio Fitness | VO2 máx. / cardiofitness | Apple Portugal |
| Sign in with Apple | Iniciar sessão com a Apple | Apple Portugal |
| Apple Account | conta Apple | Apple Portugal |
| App Tracking Transparency / tracking | «Permitir pedidos de seguimento das aplicações»; tracking = seguimento | Apple Portugal |
| Universal Clipboard | Clipboard universal; clipboard in general «área de transferência» (Clippet's word) | Apple Portugal, Clippet catalog |
| countdown | contagem decrescente (Soon.'s word; «contagem regressiva» is Brazilian) | Soon. catalog |
| Journal (section) | Blog (hub title, nav, feed); URLs stay `/pt/journal/` | as decided for Spanish |
| stamp sheet (design metaphor) | folha (de selos), «Folha 2025-{year} · Emitida na Finlândia» | proposed |
| privacy manifest | «manifesto de privacidade» in prose, «manifesto de privacidade (privacy manifest)» at the first mention on home and transparency | as for Spanish |
| reviews / ratings (App Store) | críticas / classificações | Portuguese App Store |

## Keyword research

Full notes, sources and FAQ-style questions per page: `_i18n/pt-keywords.md` (Google suggest hl=pt-PT gl=pt, Bing
qsonhs mkt=pt-PT, App Store search hints for the Portugal storefront 143453-2, iTunes Search API country=pt,
2026-11-19). Every query below came from one of those sources. Google's Portugal suggest mixes in Brazilian and
Spanish phrasing; the picks are phrases natural in Portugal.

Search Console for Portugal: not read in this session. Revisit 4 to 6 weeks after go-live with the page filter
`/pt/` and the country filter Portugal.

`seo.title`, the H1 and `quick_answer` of each page are written for its primary query.

| Page | Primary query | Secondary queries |
|---|---|---|
| Home (/pt/): studio of privacy-first Apple apps | `apps sem anúncios` (weak: B and A only; the privacy angle has no Portuguese demand) | `aplicações para iphone` (`melhores apps iphone` is the hub's) |
| Apps hub (/pt/apps/) | `melhores apps iphone` | `melhores aplicações para iphone`, `melhores aplicações apple watch`, `aplicações para mac` |
| About (/pt/lagerland-apps/) | none with demand: brand-led («Lagerland Apps» + «programador independente») | `desenvolvedor de aplicações para ios` (the searched form; the page says «programador») |
| Support hub (/pt/support/) | `cancelar subscrição iphone` | `reembolso app store`, `cancelar subscrição app store`, `restaurar compras app store` |
| Transparency (/pt/transparency/) | `app tracking transparency` (Portuguese searchers type the English) | `privacy manifest`, `app tracking transparency iphone` |
| AfterShift | `como dormir de dia quem trabalha à noite` | `como recuperar o sono de quem trabalha à noite`, `dívida de sono`, `distúrbio do sono trabalho por turnos` |
| AllPaid | `app lembrete de pagamento` (weak) | `app para lembrar pagamentos`, `app lembrete de contas a pagar` |
| AppMeta | `app store connect mac app` (developers search in English) | `aso app store optimization`, `criar conta app store connect` |
| AppMeta Pulse | `app store connect iphone` | `app store connect api`, `app store connect ios` |
| Chessful | `app xadrez` | `melhor app de xadrez`, `app para aprender xadrez`, `análise de partidas de xadrez` |
| EarnLock | `bloquear apps iphone` | `tempo de ecrã iphone`, `limite de apps iphone`, `bloquear instagram iphone` |
| GymLogger X | `app treino apple watch` | `app treino de força`, `app musculação apple watch` |
| LiftLog | `app treino ginásio` («sem subscrição» has no demand; kept in the copy as the differentiator) | `plano de treino ginásio`, `diário de treino app` |
| MediaKit | `comprimir vídeo iphone` | `comprimir pdf iphone`, `converter heic para jpg`, `reduzir tamanho vídeo whatsapp` |
| Millrace (never write the number title) | `jogos de lógica iphone` | `jogos de raciocínio lógico iphone`, `jogos sem anúncios iphone` |
| Mockly | `screenshots app store` (developers type the English) | `app store screenshot generator`, `app store screenshot maker`, `mockup app store` |
| Observa | `hrv apple watch` | `variabilidade da frequência cardíaca`, `app sono apple watch`, `qualidade do sono apple watch` |
| Pawza | `boletim sanitário de cães e gatos` (always pair «boletim» with cão/gato: alone it returns livestock or the SNS 24 human booklet) | `boletim de vacinas cão`, `boletim de vacinas gato`, `calendário de vacinação para cães e gatos` |
| RightSplit | `dividir conta restaurante` | `app para dividir contas`, `app para dividir despesas com amigos`, `calculadora dividir conta` |
| Shogiful | `shogi` | `xadrez japonês`, `shogi regras`, `como jogar shogi` |
| Soon. | `contagem decrescente iphone` (small; the Brazilian «contagem regressiva» is stronger but wrong here) | `app contador de dias`, `contagem decrescente casamento`, `contagem decrescente widget` |
| Tare | `melhores jogos de puzzle iphone` (moved off Millrace's query) | `jogos de puzzle iphone`, `jogos offline iphone` |
| Taskful Day | `app lista de tarefas` | `app tarefas diárias`, `app para organizar o dia`, `app to do list` («planeador diário» in body text) |
| WanderWiki | `wikipedia aleatória` (tiny demand) | `wikipedia página aleatória`, `artigo aleatório wikipedia`, `app wikipédia` |
| Xiangqiful | `xadrez chinês` (title carries «xiangqi» too: «xadrez chinês» also means Chinese checkers) | `xiangqi`, `xadrez chinês como jogar`, `xadrez chinês regras` |
| Clippet (unreleased, unlisted) | `histórico área de transferência iphone` | `histórico área de transferência mac`, `como ver a área de transferência no mac`, `copiar e colar iphone mac` |

## Tier 2 keywords (2026-11-19)

| Page | Primary | Notes |
|---|---|---|
| /pt/guides/best-chess-apps-iphone/ | `melhor app de xadrez` | taken from Chessful (which keeps `app xadrez`) |
| /pt/guides/best-logic-puzzle-games-iphone/ | `melhores jogos de lógica para iphone` | Millrace keeps `jogos de lógica iphone`, Tare `melhores jogos de puzzle iphone` |
| /pt/guides/workout-app-without-subscription/ | `app de treino grátis` (angle «sem subscrição») | GymLogger X keeps `app treino ginásio grátis` |
| /pt/guides/best-xiangqi-apps-iphone/ | `xadrez chinês online` (seo.title only; H1 without «online», the apps are mostly offline) | Xiangqiful keeps `xadrez chinês` |
| /pt/guides/limitar-tempo-de-ecra-iphone/ (local-only) | `limitar tempo de ecrã iphone` | takes `tempo de ecrã iphone`, `limite de apps iphone` from EarnLock |
| /pt/for/shift-workers/ | `trabalho por turnos saúde` | AfterShift keeps its sleep queries |
| /pt/for/apple-health-power-users/ | `apps para apple watch` + `melhor app saúde iphone` | Observa keeps `hrv apple watch`, `app sono apple watch` |
| /pt/for/calm-productivity/ | `apps de produtividade iphone` | Taskful Day keeps its to-do queries |
| /pt/guides/best-shogi-apps-iphone/ | `shogi online` | Shogiful keeps `shogi`, `xadrez japonês`, `como jogar shogi` |
| /pt/guides/bill-tracker-without-bank-connection/ | `app para gerir subscrições` | AllPaid keeps `app lembrete de pagamento`, `app lembrete de contas a pagar` |
| /pt/guides/como-fazer-contagem-decrescente-iphone/ (local-only) | `como fazer contagem decrescente no iphone` | Soon. keeps `contagem decrescente iphone`, `contagem decrescente widget`, `app contador de dias` |

## Tier 3 keywords (2026-11-19)

| Page | Primary | Notes |
|---|---|---|
| /pt/alternatives/whoop/ | `alternativa a whoop` (prose «alternativa à Whoop», Whoop feminine) | + `whoop sem subscrição` (answered with facts, I-0369), `oura ou whoop` shared with oura |
| /pt/alternatives/oura/ | `oura ring ou apple watch` | + `oura ring tem subscrição` |
| /pt/alternatives/splitwise/ | `alternativa ao splitwise` | `tricount ou splitwise` shared with tricount |
| /pt/alternatives/tricount/ | `alternativa a tricount` (prose «alternativa ao Tricount») | + `tricount como funciona` |
| /pt/alternatives/hevy/ | `hevy como funciona` | + `hevy pro preço`, `hevy ou strong` |
| /pt/alternatives/chess-com/ | `chess.com premium preço` | + `chess com alternativas`, `chess com grátis análise` |
| /pt/alternatives/lichess/ | `chess.com ou lichess` | + `lichess grátis`, `lichess xadrez` |
| /pt/alternatives/pdf-expert/ | `pdf expert grátis mac` | `comprimir pdf iphone` stays with MediaKit |
| /pt/alternatives/forest/ | `forest app como funciona` | + `forest app preço`, `forest app apple watch` |
| /pt/alternatives/opal/ | `opal app como funciona` | `bloquear apps iphone` stays with EarnLock |
| /pt/alternatives/documents-by-readdle/ | `documents by readdle` | 4 keywords only (no fifth real query) |
| /pt/alternatives/bevel/ | `bevel app` | + `bevel apple watch`, `bevel vs gentler streak` |
| /pt/alternatives/autosleep/ | `autosleep apple watch` | `qualidade do sono apple watch` stays with Observa |
| /pt/alternatives/gentler-streak/ | `gentler streak` | + `gentler streak premium` |
| /pt/alternatives/strong-workout-app/ | `strong workout tracker` | `hevy ou strong` shared with hevy; 4 keywords |
| /pt/alternatives/fitbod/ | `fitbod é pago` | + `fitbod é bom`, `fitbod em português` |
| /pt/alternatives/one-sec/ | `one sec app` | 3 keywords (no more real queries) |
| /pt/alternatives/screenzen/ | `screenzen` | + `screenzen em português`, `screenzen vs opal` |
| /pt/alternatives/rise-sleep-tracker/ | `rise sleep tracker` | + `rise sleep funciona` |
| /pt/alternatives/habitica/ | `habitica em português` | + `habitica como funciona` |
| /pt/alternatives/flow-free/ | `flow free` | + `flow free grátis` (the «free flow» suggestions are tolls) |
| /pt/alternatives/two-dots/ | `two dots` | + `two dots grátis` |
| /pt/alternatives/kami-2/ | `kami 2` | brand query only |
| /pt/alternatives/productive/ | `productive app` | 3 keywords |
| /pt/alternatives/streaks-app/ | `streaks app` | + `streaks apple watch` |
| /pt/alternatives/handbrake/ | `alternativa handbrake` | + `handbrake como funciona` |
| /pt/alternatives/cloudconvert/ | `cloudconvert grátis` | + `cloudconvert como funciona`; `cloudconvert ou convertio` left for a future Convertio page |
| /pt/alternatives/welltory/ | `welltory` | + `welltory português` |
| /pt/alternatives/jefit/ | `jefit em português` | + `hevy ou jefit` |
| /pt/alternatives/settle-up/ | `settle up como funciona` | + `settle up vs splitwise` |
| /pt/alternatives/athlytic/ | `athlytic` | + `athlytic vs oura`, `athlytic vs bevel`, `athlytic app vs whoop` |
| /pt/alternatives/hrv4training/ | `hrv4training como funciona` | + `hrv4training grátis`, `hrv4training oura` |
| /pt/alternatives/stronglifts-5x5/ | `stronglifts 5x5` | + `stronglifts app`, `stronglifts apple watch` (English-form suggest queries kept) |
| /pt/alternatives/ladder/ | `ladder app` | «ladder» alone means ladders; 3 keywords |
| /pt/alternatives/countdown-star/ | `countdown star` | Soon. keeps every `contagem decrescente` query |
| /pt/alternatives/izip/ | `izip` | + `izip grátis` |
| /pt/alternatives/image-size/ | `tamanho da imagem` (the competitor's Portuguese store name) | generic phrase: watch Search Console |
| /pt/alternatives/convertio/ | `convertio grátis` | owns `convertio ou cloudconvert` |
| /pt/alternatives/wondershare-uniconverter/ | `uniconverter grátis` | + `wondershare uniconverter preço`, `uniconverter é seguro` |
| /pt/alternatives/magnus-trainer/ | `magnus trainer` | + `magnus trainer preço` |
| /pt/alternatives/chessable/ | `chessable` | + `chessable grátis`, `chessable pro` |
| /pt/alternatives/nonograms-katana/ | `nonogramas katana` | store name; English name kept in the H1 |
| /pt/alternatives/baba-is-you/ | `baba is you` | + `baba is you português`, `baba is you preço` |
| /pt/alternatives/wikipedia-app/ | `app da wikipédia` | 2 keywords; offline-copy queries belong to kiwix; `app wikipédia` stays with the app page |
| /pt/alternatives/kiwix/ | `kiwix como funciona` | + `kiwix o que é`, `kiwix offline` |
| /pt/alternatives/jomo/ | `jomo app` | + `jomo como funciona` |

Store facts per competitor: ~/Downloads/githubcode/pt-tier3-store-2026-11-19.md. «IAP rows: none shown» there means the
listing flags in-app purchases but renders no rows: never write «sem compras integradas» from it.

Google Portugal suggest returns Brazilian forms (iniciantes, academia, «os apps», celular, tela): never use them as keywords.

## Tier 4 keywords (2026-11-19)

| Page | Primary | Notes |
|---|---|---|
| /pt/journal/ (hub) | none of its own | keywords borrow the posts' primaries, as on fr |
| /pt/journal/how-many-steps-a-day-to-aim-for/ | `quantos passos por dia` | + `quantos passos devemos dar por dia`, `… segundo a oms` (the WHO fact sheet gives 150 minutes a week, not steps), `10000 passos por dia` |
| /pt/journal/how-long-to-rest-between-sets/ | `quanto tempo descansar entre séries` | + `descanso entre séries hipertrofia`, `intervalo entre séries`; «descanso entre séries força» returns nothing |
| /pt/journal/choosing-a-strength-program-you-will-finish/ | `treino ppl` | + `treino upper lower`, `treino upper lower 4 dias`, `treino 5/3/1`, `quantos dias por semana devo treinar` |
| /pt/journal/when-to-deload/ | `semana de deload` | + `quando fazer deload`; «semana de descarga» returns Spanish suggestions |
| /pt/journal/apple-watch-hrv-without-a-baseline/ | `vfc baixa` | + `vfc baixa o que significa`, `vfc valores normais`; Observa keeps `hrv apple watch`, `variabilidade da frequência cardíaca` |
| /pt/journal/puppy-and-kitten-vaccination-schedule/ | `vacinas gatos` + `vacinas cachorro` | «cachorro» = puppy in Portugal; Pawza keeps the «boletim» queries |
| /pt/journal/how-much-to-tip-in-the-us/ | `gorjeta nos estados unidos` | + `gorjeta eua`, `gorjeta é obrigatória nos eua` |
| /pt/journal/find-every-recurring-charge/ | `como ver subscrições no iphone` | + `como ver subscrições`, `… no paypal`, `… google`; support hub keeps `cancelar subscrição iphone` |
| /pt/journal/puzzle-games-without-ads-or-lives/ | `jogos sem anúncios` | Millrace keeps `jogos sem anúncios iphone` |
| /pt/journal/converter-mkv-para-mp4/ (local-only) | `converter mkv para mp4` | + `… sem perder qualidade`, `… vlc`, `… grátis` |
| /pt/journal/how-to-estimate-your-one-rep-max/ | `como calcular 1rm` | + `calculadora 1rm`, `fórmula brzycki`, `1rm o que é` |
| /pt/journal/frequencia-cardiaca-em-repouso/ (local-only) | `frequência cardíaca em repouso` | + `… normal`, `… atletas`, `… abaixo de 60`, `batimentos por minuto normal` |
| /pt/journal/sono-profundo/ (local-only) | `sono profundo` | + `quantas horas de sono profundo`, `sono profundo tempo ideal`, `sono profundo apple watch`; sono rem keeps its own |
| /pt/journal/sono-rem/ (local-only) | `sono rem` | + `sono rem significado`, `sono rem vs sono profundo`, `apple watch sono rem` |
| /pt/journal/feriados-2027/ (local-only) | `feriados 2027 portugal` | + `feriados 2027`, `pontes 2027`, `feriados 2027 carnaval`; municipal and regional holidays not covered |
| /pt/journal/sobrecarga-progressiva/ (local-only) | `sobrecarga progressiva` | + `… como fazer`, `princípio da sobrecarga progressiva`, `progressão de carga treino` |
| /pt/journal/series-por-musculo-por-semana/ (local-only) | `quantas séries por músculo por semana` | + `… para hipertrofia`, `séries por grupo muscular por semana` |
| /pt/journal/turnos-rotativos/ (local-only) | `turnos rotativos` | + `… de 8 horas`, `… de 12 horas`, `trabalho por turnos código do trabalho`; /pt/for/shift-workers/ keeps `trabalho por turnos saúde` |
| /pt/journal/desparasitar-gato-e-cao/ (local-only) | `desparasitar gato` + `desparasitar cão` | + `desparasitar gatos de quanto em quanto tempo`, `desparasitação interna e externa` |
| /pt/journal/extrair-audio-de-video/ (local-only) | `extrair áudio de vídeo` | + `… iphone`, `… grátis`, `extrair som de vídeo` |
| /pt/journal/rpe-and-rir-explained/ | `rir treino` | + `rir treino significado`, `o que significa rir no treino`, `repetições em reserva`; «rpe e rir» returns only Italian and English |
| /pt/journal/compress-a-video-for-email/ | `enviar vídeo grande por email` | + `comprimir vídeo para email`, `limite anexo outlook`; keywords keep «email» as typed, prose writes «e-mail» |
| /pt/journal/double-progression-explained/ | `dupla progressão` | + `progressão dupla`, `método progressão dupla` |
| /pt/journal/aquecimento-antes-do-treino/ (local-only) | `aquecimento antes do treino` | + `devo fazer aquecimento antes do treino`, `quantas séries de aquecimento fazer` |
| /pt/journal/pulgas-e-carracas/ (local-only) | `pulgas e carraças` | + `carraça cão como tirar`, `pulgas e carraças gatos`, `desparasitante pulgas e carraças` |
| /pt/journal/passaporte-animal-de-companhia/ (local-only) | `passaporte cão portugal` | + `passaporte animal de companhia`, `passaporte gato` |
| /pt/journal/reduzir-tamanho-pdf-mac/ (local-only) | `reduzir tamanho pdf mac` | + `reduzir tamanho pdf`, `filtro quartz pdf mac`; MediaKit's page keeps `reduzir tamanho pdf sem perder qualidade` |
| /pt/journal/abrir-ficheiro-rar/ (local-only) | `abrir ficheiro rar` | + `abrir rar mac`, `abrir rar iphone` |
| /pt/journal/vo2-max/ (local-only) | `vo2 max` | + `vo2 max o que é`, `vo2 max apple watch`, `vo2 max como melhorar` |
| /pt/journal/gorjeta-em-portugal/ (local-only) | `gorjeta em portugal` | + `gorjeta em portugal é obrigatório` (the suggested form), `tem gorjeta em portugal` |
| /pt/journal/frequencia-respiratoria-normal/ (local-only) | `frequência respiratória normal` | + `… adulto`, `… durante o sono`, `frequência respiratória apple watch` |
| /pt/journal/saturacao-de-oxigenio-normal/ (local-only) | `saturação de oxigénio normal` | + `… valores normais`, `… baixa`; secondary keywords as typed («oxigenio» unaccented), never «oxigênio» |
| /pt/journal/zonas-de-frequencia-cardiaca/ (local-only) | `zonas de frequência cardíaca` | + `… por idade`, `frequência cardíaca máxima por idade`, `… apple watch` |
| /pt/journal/leishmaniose-cao/ (local-only) | `leishmaniose cão` | + `… sintomas`, `leishmaniose cães vacina`, `leishmaniose cães tem cura` |
| /pt/journal/vacina-raiva-gato/ (local-only) | `vacina raiva gato` | + `… gratuita`, `vacina raiva gatos idade`, `… quanto tempo` |
| /pt/journal/regras-do-xadrez/ (local-only) | `regras do xadrez` | + `… movimento das peças`, `como jogar xadrez`; Chessful keeps `app xadrez` |
| /pt/journal/juntar-pdf-mac/ (local-only) | `juntar pdf mac` | + `juntar pdf`, `como juntar vários pdf mac` |
| /pt/journal/cafeina-quanto-tempo-dura/ (local-only) | `cafeína quanto tempo dura` | + `… no corpo`, `quanto tempo dura o efeito da cafeína` |
| /pt/journal/ciclo-circadiano/ (local-only) | `ciclo circadiano` | + `ritmo circadiano`, `ciclo circadiano como regular` |
| /pt/journal/quantos-dias-faltam-para-o-natal/ (local-only) | `quantos dias faltam para o natal` | + `… de 2026`, `… 24 de dezembro`; the countdown guide keeps `contagem decrescente para o natal` |

## Decisions from the Tier 1 reviews (2026-11-19)

- App names take the masculine article on every page and in the interface strings («o Observa», «do Pawza», «ao
  Tare»; pt.yml strings with {name} carry it too).
- Tracking: «seguimento» as the noun, «seguir a sua atividade» as the verb phrase (Apple Portugal); never «rastreio»,
  «rastreamento», «rastreadores», never «fazer seguimento».
- «Wikipédia» in Portuguese prose (the app, the Portuguese store listing and the Portuguese edition write it so);
  «Wikipedia (oficial)» only as the competitor app's name; URLs unchanged.
- Mistake cards on Chessful, Shogiful and Xiangqiful: «cartão»; «ficha» only for an App Store listing.
- Bills (AllPaid): «contas a pagar» where «conta» could mean an account; tip: «gorjeta».
- Support pages: one title pattern «<App>: suporte e contacto». Privacy pages: «Privacidade do <App>: sem seguimento
  nem conta» (Tare: «sem recolha de dados nem conta»; Mockly adds «anúncios»).
- The advertising clause mirrors the English ambiguity, as in Spanish: «não vende, não partilha nem utiliza … para
  fins publicitários».
- «App Store de Portugal» where the English says "Prices in USD" (footnotes, price FAQs).
- (Superseded 2026-12-27: never « one person » in any form; the founder line is only the « independent studio »
  form, see TRANSLATION.md 6.3.)
- Founder lines: «Programador Apple independente · Estúdio de uma só pessoa desde 2025 · Finlândia» (English order).
- GymLogger X counts as available in Portuguese (owner, 2026-11-19); Mockly never does.
- Open, for a native reader: the gender of Apple Intelligence (the apps' catalogs write both; the site writes «a Apple
  Intelligence»); «o ecrã de bloqueio (shield)» for EarnLock's shield; trial phrase «teste grátis».
- Legal terms for a Portuguese lawyer: «tratar/tratamento», «recolher conscientemente», «Ao efetuar uma compra, o
  utilizador aceita que possamos responder…» (consent by purchase), «responsável» (controller), «Provedor de Proteção
  de Dados da Finlândia» (working name), «crianças com menos de 13 anos» (Portugal's digital-consent age is 13, Lei
  58/2019), «dados pessoais sensíveis» (GDPR: «categorias especiais de dados pessoais»), «data de entrada em vigor»,
  and in Clippet's terms «tal como está» / «conforme disponível», «comerciabilidade», «adequação a um fim específico»,
  «danos indiretos, acidentais, especiais, consequenciais ou punitivos», «normas de conflitos de leis», «leis
  imperativas de defesa do consumidor», «alterações substanciais».

## Local competitors (for Tier 3)

Researched 2026-11-19 (pt-tier3-research-2026-11-19.md): no Portugal-born competitor with search demand for any of our
apps. Bill splitting is Splitwise and Tricount; budgeting is Wallet (BudgetBakers), Spendee and Money Lover (covered by
the bill-tracker guide); app blocking is Opal, Forest, one sec and AppBlock.

## Tells to cut in Portuguese (TRANSLATION.md 8.2, plus what reviews find)

Stock phrasing: «No mundo acelerado de hoje», «Na era digital», «Vamos mergulhar», «É importante ressaltar que»,
«Vale a pena notar que», «desempenha um papel crucial», «não apenas … mas também», «Em suma», «Em resumo»,
«Quer seja … quer …», «descubra como», «leve o seu … ao próximo nível», «potenciar», «solução», «uma experiência
fluida», «sem complicações», «revolucionário», «de forma eficiente».

Found in the interface-strings review (2026-11-19): «fazer seguimento» for tracking (reads as "follow up": write
«seguir a atividade», keep «seguimento» for the label noun); «Mais do mesmo …» at a line start (the "more of the
same" idiom); «alternativa face a» (write «alternativa a»); one object shared by verbs with different complements
(«lê e responde a todas»); «constam da» (stiff: «estão indicados na»); «site em linha» («site publicado»); «Isto é
uma tradução» («Esta é»); «datadas» for "dated" (reads "outdated"); double «para» («para aqui para»); «Também pode
gostar» without «de» and an object.
From the batch 1 review (home, hub): «de que mais gente se muda» (calque of "switching from": «que mais gente está a
trocar»); pre-AO90 «revêem», «lêem», «vêem» (AO90: reveem, leem, veem); «Acesso às Chaves» (Brazilian macOS: pt-PT
«porta-chaves»); «obriga a» for "asks you to" (strengthens the claim); «dar o suporte» («dar apoio»); «segue a
atividade» with no owner (Apple Portugal: «seguir a sua atividade»); «ficha» for a card («cartão»; «ficha» is the App
Store listing).
From the privacy and batch 5 reviews: «opera servidores» («tem servidores»); passives that drop the user as agent («se
forem utilizadas», «a menos que seja traduzido»: name «o utilizador»); «a nível do dispositivo»; «preferimos que aprove»
for "would prefer" (conditional: «preferiríamos que aprovasse»); trailing gerunds («analisando… oferecendo»); «dos
mesmos» as a stiff pronoun; «faz seguimento de quem a usa» («segue a sua atividade»); «rastreio», «rastreadores»
(Brazilian: «seguimento»); «em local» («localmente»); «liga um SDK» («integra»); «nem … ou» mixed in one negated list;
«exige» for "asks you to"; «tomas de cafeína» (medicine word: «consumos»); «desenho da app» («conceção»).
Privacy pages standard lines: «tratar/tratamento», «recolher», «conscientemente», «dados pessoais», «crianças com
menos de 13 anos», «não se dirige a» (directed at) / «não se destina a» (intended for), «que opções o utilizador tem»,
«Ao efetuar uma compra, o utilizador aceita que possamos responder…», «A Apple toma a decisão final sobre cada
reembolso.», «data de entrada em vigor», «framework» feminine.

From the Tier 2 batch 1 reviews (2026-11-19): «deixa em paz o resto do tempo» for "leaves you alone" (reads as the reverse:
«não incomoda no resto do tempo»); subjectless «quando falha um dia» («quando se falha»); «no próprio iCloud» for "your own
iCloud" («no iCloud de cada pessoa»); «melhorias» for paid upgrades («compras opcionais do Pro»); «deixa-se o sono ser
importado»; «Quem quer que … tem no X»; «está a tratar o corpo»; «dá para» in prose and «Dá para…?» in questions («é
possível»); gendered «farto», «atrasado», «Ser guiado»; «utilização» / «consoante o uso» for "job" («objetivo», «tarefa»);
Spanish leaks «Comparativas», «frente ao» (write «vs»), «caráter» (pt-PT «carácter»); «compará-la» after a masculine app
name; «etiqueta de privacidade» (Apple Portugal: «Privacidade da app»); «À primeira vez» inventing a condition Apple doesn't
state; quoting one's own translation of an English-only listing as if it were the app's text; dropping «inteiramente» /
«nunca» from a competitor's privacy claim; «estruturas de trabalho» («frameworks»); «seguimento do progresso» (privacy word:
«acompanhamento»); «combina com» for "suits" («presta-se a»); «dar nome a» a value («determinar»); «destacado» for Editors'
Choice («escolhido pelos editores»); «o editor deste guia» next to «a Lagerland Apps» («que publica este guia»); «cópias na
nuvem» for cloud saves; «inundar» for colour-flood; «ambos jogam-se» («ambos se jogam»); added «com frequência»; dropped
"instead" and "we built"; competitor names replaced by their Portuguese store titles (store title once at most).
From the Tier 2 batch 2 reviews: «convém» as the default piece of advice (five on one page: «vale a pena», «o melhor é»,
or say it plainly); «ao alcance de ganhar»; «travado» (gendered); «metem logo» with no object; «espera que se aprenda a jogar»
for "learn by playing"; «feitos em torno de» for "built around"; «uma só vez» for lifetime («vitalício»); «artigo do diário»
(«blog»); «repete partidas» for replays («revê»); «contas» meaning bills, bank accounts and in-app accounts on one page
(«contas a pagar», «contas bancárias», «sem criar conta»); bare «o Wallet» next to Apple's Wallet («o Wallet (da
BudgetBakers)»); puns («à mão»); a listing's «adicionar» turned into «registo manual»; a meta clause tacked onto a
disclosure; «widgets circular» (agreement); «Central de Notificações» capitalised (Apple Portugal: lowercase in prose);
one-word UI labels in «»; «junto com» («a par de»); our own app's facts credited to «a ficha».
apps.apple.com sometimes returns an empty 1 KB app shell: check the saved file's size (an `Accept-Language: pt-PT` header
returned the full page).
Apple Portugal's own Screen Time guide switches the schedule on with «Programação» and off with «Horário», and writes
«Limites de tempo» on one page, «Limites de tempo permitido» on another: quote each step as written.

From the Tier 3 batch 1 reviews (2026-11-19): infinitive bullets or a second «se» under a card title ending «… se»
(«Não ser preciso que…», «se quer…»): write «serve para quem…» + a verb, or an indicative clause; «se se» doubles;
impersonal-se bullets («Quer-se ver…», «Escolha-se o X»): third person without pronoun as on the app pages; «a
alternativa» for "an alternative"; «alternativa a X» in prose where the page writes «o X» (keywords stay as typed);
«compras na app» / «compras dentro da app» (Apple Portugal: «compras integradas»); «listagem» («ficha»); «opção de
compra única vitalícia» («opção vitalícia»); «contrata-se» for a lifetime purchase («vende-se»); «entram» with no
complement («entram no grupo»); «quem o lê» for a service; gerund progressives «vão-se registando», «vai preenchendo»;
«copia-se» with no object; «confirmem-se», «confira» («confirme»); «por X por ano»; «Fazem trabalhos diferentes»
(«Servem para coisas diferentes»); «fica melhor servido» (gendered); «frente a» (Spanish: «comparado com», «vs»);
«uma pulseira que se usa no pulso»; «verificado com dados» («testado com»); one Portuguese name for two competing
scores (qualify the competitor's: «pontuação diária de esforço (Strain) da Whoop»); «uma categoria em seis» («uma das
seis categorias»); ratings with two decimals (one, as the store shows); hardening a competitor fact with «só»;
invented popularity closers («muita gente usa ambos»); editorial summaries no source makes («a diferença está
sobretudo em…»); «treino de hoje» for "daily training" outside the UI label; «revê» for "checks» («verifica»); one
gender per competitor feature across sibling pages («a Game Review»); «tokens opacos» («identificadores opacos»);
«bloco» for a focus session («sessão»); «versão grátis» where the app page says «plano grátis»; «Não indicado» against
a feminine label; a sentence that opens with its verb and holds the subject back; meta clauses about where a fact came
from («vem da verificação feita para a página em inglês»).
From the Tier 3 hub and llms review: «ninguém mais» (Brazilian order: «mais ninguém»); «X face ao Y» as "vs" in lists
(«o X comparado com o Y»); «tira do Apple Watch» for scores computed from Health data; «por agora em inglês» (an implied
roadmap: «estão em inglês»); «quando fica melhor a app conhecida»; competitor names without their article in titles and
descriptions («ao Splitwise, à Whoop»; keywords stay as typed).
From the Tier 3 batch 2 reviews: «numa só compra», «só se paga por subscrição», «uma só vez» for lifetime («opção
vitalícia»); «face ao/à» piled up for "against your baseline" («em relação a»); «ecrã principal» for an app's own home
screen («ecrã inicial da app»); «Ambas» for two masculine app names («As duas apps»); verdicts added to quick_answer;
«revista a» for "checked" («verificada a»); unclear «o seu / a sua» («a política de privacidade do Bevel»); «não há uso
para»; a writer's wording quoted as a UI string; footnote meta sentences («os preços são os dessa ficha»); «a AutoSleep»
(masculine app name); store titles with an en dash; «pede registo» where «registo» also means logging; «não há nada
para criar» ("nothing to sign up for": «sem registo»); «gere» (gerar or gerir: «crie»); «antes de mudar» («antes de trocar
de app»); «a do X corre» for "X's can"; a bare multi-word UI label as a subject (put it in «»); «encontra no X a app mais
completa»; guessed competitor UI labels; «nível grátis» where the app page says «versão grátis»; invented causal links
in competitor summaries; «Confirme os preços … do seu país» on a Portugal page; «entre os» hedging a full privacy list;
«funciona muito bem» for "works well"; a trial tied to one IAP row; a clause whose object reads as the subject («atrasa
a abertura de uma app que distrai com uma respiração»); «ao lado do» for "compared with"; «quem se contenta com»;
«Não consta» as a table value («Nenhuma indicada»); «quem o desenvolve» («o programador»); a second H1 line copied from a
sibling page; trailing participle after a price list; «um muito bom X» («um X muito bom»); «sincronizar nuvens».
From the Tier 3 batch 3 reviews: dropping an English fact because the store is silent (silence is not a contradiction);
«vive de anúncios» («tem anúncios»); «na cloud» («na nuvem»); «uma boa candidata» for a masculine app; «a escolher onde…»
(«para quem escolhe»); a language list repeated after the quick_answer said it; a bare «livro» for a ledger («livro de
contas»); «é o assunto todo»; «servem de lembrete para» («lembram de»); «uma conta» where account and bill both fit;
«a Productive» (masculine app names); anacoluthon «Quem …, o X serve melhor» («Para quem …»); «pesam um contra o outro»;
«cria hábitos à volta de»; «divulgações» («declarações de privacidade»); gerund chains for input methods; «pagar uma só vez»
for a competitor («preço único»); «quando for oportuno»; trial terms read into IAP row names; elliptical table cells with
no noun.
From the batch 3 Millrace and hub reviews: «tira os anúncios» right after «remove os anúncios»; «o guardado automático»
(«guardar o progresso»); «se se» in table cells; «O que se vê vir»; «classificações» for ranks (clashes with store
ratings); «avaliações» for App Store reviews (the store says «críticas»); a footnote widening its source list beyond the
English one; «se quiser» breaking the impersonal register; «para computador» where the page names the systems; «cobrar
uma só conta» next to «livro de contas»; a list of three whose last item changes the subject; «ainda não existem em
português» (implied roadmap: «sem versão em português»); card wording drifting from the page.

From the Tier 4 batch 1 reviews (2026-11-19): «ajuste» for an app setting («definição»); a drifting object pronoun
(«querem-no dado» after «comprovativo»); «precisar» without «de» in questions; a noun dropped after a number («cerca de um»);
indicative after «garantir que»; typos in copied source URLs (diff every external URL against English); «a curva dobra» for
"bends" (reads "doubles": «inflete»); «inferior à de 2000» after step counts (reads as the year); «com mais de 30 anos» for
"from 30 years earlier"; «quadro» for "frame" («referência»); «saúde de consumo»; «estou avariado» as the reader's thought;
«Moderadamente ativo» for "somewhat active" («Algo ativo»); «um objetivo que se mantém» for "a goal you'll keep" («que se
consiga manter»); an H1 that inverts "means nothing without X"; «se está encalhado» (gendered: «quando não se vê saída»);
«descomprime» for unpacking a container («desempacota»); «segundo a ficha da app» for our own page; a quick_answer opener that
hardens a hedge («basta ler» for "most can be spotted"); «Execute a ferramenta» (name the button: Executar); «manobrista»
(Brazilian: «valet (quem estaciona o carro)»; «arrumador» is a different job); «a IRS» for the US agency (in Portugal «o IRS» is
the Portuguese income tax: «o fisco dos Estados Unidos (IRS)»); «quem serve ao balcão» («barman»); «recolha à porta» for
curbside; «está na maioria» («faz parte da maioria»); «varrimento» («revisão»); «por conceção» for "by design" («de
propósito»); «contas» for arithmetic on a bills page («cálculos»); «predefinição» for a training default («ponto de partida»);
«ganhar volume» for muscle size where «volume» means training volume; «competidores» in a survey («atletas de competição»); an
invented gloss for an English term («taper (período de afinação)»); «escritos à mão» for "self-written"; «tomam partidos
diferentes»; «fizeram N adultos seguir» («puseram N adultos a seguir»); «entre 1 e 12» for a range; turning the English first
person into «tanto quanto se sabe» (the posts keep the first person, never gendered). Process: writers who skip the copy-editing
skill or the fact diff leave twice the fixes; writers extend the English with extra facts from localized Apple/PayPal pages (a
Portugal source may replace US context, never add to it); a local-only post written line by line from the French model.

From the Tier 3 batch 4 reviews (2026-11-19): «corre muitos programas» (calque of "runs": «tem»); pre-AO90 «pára»;
«a solo» for self-coached («por conta própria»); «coaching» («treinador»); «responsabilização» for accountability; «um só
pagamento» («um único pagamento», «compra única»); «se se quiser» («opcionalmente»); «buscar artigos» («obter»); «faz outro
trabalho» («serve para outra coisa»); «offline a sério» / «partidas a sério»; «Para que serve X que Y não faça?»; «o que for
aparecendo»; «Exige conta» as a cell («Conta obrigatória»); «quando o dia está a uma semana» («quando falta uma semana»);
English verbs left in prose («zip e unzip»: «comprimir e descomprimir»); «grátis popular» without «e»; MediaKit tool names
capitalised as bare subjects («a ferramenta para redimensionar imagens»); «cifrado/cifra» on MediaKit pages («encriptado/
encriptação»); «e mais» closing a list («entre outras funções»); «descarga(s)» for downloads (reads as deload or discharge:
«descarregamento»); «Qual é uma alternativa…?» («Que alternativa … existe?»); «aproxima-se bastante» with no complement;
«são só software»; «juntar» for add («acrescentar»); one-word Apple labels quoted («sessão Respirar» bare); «decisão de treino»
next to «recomendação de treino»; «feita por si» («feita pessoalmente»); «puzzle de balança» for Tare («puzzle de
equilíbrio»); «conquistas» for Game Center («proezas»); «de A Montagem a A Antologia» («entre … e …»); «antes de sair» for
"ships" («antes de ser publicado»); «pistas de sequências» («pistas numéricas»); «Quando se fica preso» (gendered: «quando não
se vê saída»); «que dobram as regras»; «se diferencia de» («é diferente de»); «grandes mestres com nome» («assinadas por»);
«os que falham» for missed puzzles («os puzzles falhados»); «a Chess.com» (masculine «o Chess.com», as chess-com.html);
«linha que o castiga» («variante»); «os valores estão na nota sob a tabela» (give the price where English does); IAP row
syntax pasted into prose; a meta description opening «Alternativa ao X sem anúncios» (reads as X without ads); «Mac com chip
da Apple» vs «com processador Apple» (store: «processador … da Apple»). Facts: writers again added store claims the English
page doesn't make (Ladder's euro tiers, Countdown Star's widget sizes, tip and weekly rows, macOS/M1 detail): cut on review.
Hub and llms review: an adjective agreeing with a mixed-gender pair («aumentos e descargas automáticos»: use verbs); the
store name in a card whose title uses the English name; «só converte» narrowing our own app; a verdict tacked on as an
appositive («…, a escolha para viajar»); a subject switch inside one sentence; «a cada X» followed by an item that isn't per
item; an llms query invented from the brand name («izip app»).

From the Tier 4 batch 2 reviews (2026-11-19): app claims taken from a blueprint's §4 or the code instead of §10, `_apps` or
the pt app page (MediaKit's free audio route and Mute, GymLogger X «possível na versão grátis»); another country's older national
version of a guideline used to settle definitions (ESCCAP Spanish dog scheme); «em repouso» put on a source that gives heart rate in
general; hedges hardened («may also have» → «sobretudo com», «especially if» → required, «normalmente», «may act out», «parece» →
«tudo indica que sim», «normalmente» → «quase sempre»); editorial verdicts no source makes («o que pesa são os sintomas», «a
comparação mais útil»); «mas» setting two official sources against each other; near-verbatim paraphrase of a Brazilian source;
«tão ativo como» for "semelhante a"; a hedge moved from the threshold to the claim; one item of a source's list silently dropped;
another source's gloss inside a table credited to one source; cross-post pointers that summarise what another post says (check the
target: one was false); facts summarised from a linked post that is not a source; «a ACSM» («o ACSM»); «séries de recuo» («séries
de back-off»); «Leia-se como…»; «achatam» without «-se»; «pesa de forma diferente» («representa um salto diferente»); «gesto» for a
task (French calque); «Sem X / Sem Y / Sem Z» bullets; a «| Brand» suffix in seo.title; colon reveals that disclaim a claim; «a
editora deste site» («que publica este site»); «dá nome ao sentido» («distingue»); dropping «nomeadamente» (closes an open legal
list); «quando a infestação se confirma» for "established" («instalada»); «não suficientemente cozinhada» for "heated"; a UI option
list stated for one picker when another picker offers a subset (check the code); a local-only post that translates a long English
post wholesale (rotating shifts: 4200 words cut to 2600); our own arithmetic in seo.description without its «cálculo nosso» label
(keep only the sourced figure there). Apple Portugal names the Watch heart-rate app «Ritmo cardíaco» in support articles 120277 and
120276 but «Frequência cardíaca» in the Watch guide: the site follows the guide.

From the Tier 4 batch 3 reviews (2026-11-19): «e-mail» in prose (Apple Portugal, the MediaKit catalog and pt/apps/mediakit);
keywords keep «email» as people type it. «o VO2 máx.» (masculine, Apple Portugal). Observa's VO2 card is «Condição cardiovascular»
(check every brief-supplied UI name in the code). Dropped «normalmente» on a population share; invented absolutes («só as pulgas adultas
se encontram no animal»); a warning about one drug class widened to «os produtos para cães»; «depois do pôr do sol» for "after dusk"
(«depois do anoitecer»); «agregado» for a household of pets; «pergunte-se ao veterinário»; «sem o dono» that drops «nem uma pessoa
autorizada»; an Apple «como por exemplo» list made complete; unsourced symptom advice in a YMYL intro; «ao colo» added to a source;
headings that announce an absence («porque não há tabela»); a joint guide credited to one author; «o texto é direto»; «as outras
páginas oficiais que consultei» when one was saved; staged openers («Duas perguntas levam as pessoas a esta página»); meta lines about
what the page refuses to do; one condition stated for a list whose items differ; «número de contribuinte» where the source says NIF;
«que corre no próprio iPhone»; «o caminho mais simples é…»; «obriga a visar», «deve ficar» for "aim for"; a dropped "about" in a table
header; «manda fazer duplo clique»; one-word Apple buttons quoted; U+00A0 before «>» in menu paths; «lêem»; a gloss added to a product
name; «no Terminal» for "command line"; «reparte… por o dobro»; «Vale a pena ter isto em conta» filler; «arrancou a última» for "ground
out"; «single / double / triplo» gym jargon; «moviam-se com força em sentidos opostos» for a strong inverse correlation; «à vontade» as a
noun («à-vontade»); «a contar com + infinitive» for "expect"; «custa dor»; «a 1RM» («o 1RM»); one hedge applied to two results when the
source attaches it to one; «prática corrente» to slip in unsourced how-to steps; a medical-advice claim for an app with no such claim.
Translations may drop English app claims that have no §10 row (video by email: 3% headroom, Advanced options), and report them.

From the Tier 4 batch 4 reviews (2026-11-19): «o MedlinePlus» (masculine); «valores» and «intervalos», never «cifras»,
«tramos», «bandas»; «normalmente» for "usually", never «por regra / em regra»; ranges «50% a 70%»; two pages of one source
merged into one figure (attribute each range to its page); a cross-reference («a secção seguinte») that points to the wrong section;
an Apple guide's broken legal wording copied as is; «±X%» inferred from a general ±Arms statement; a source abstract rendered
sentence by sentence; «fale com» on a YMYL page («deve falar-se com»); «aplicação» for a treatment dose on a page that says «a app»
(«tratamento»); «quimioterapia» for anti-parasitic drugs; «mas se resolvem» (no proclisis after «mas»); «estão» for "may be";
two source lists merged under «nos casos mais graves»; a test caveat for one vaccine type stated for every vaccinated dog; risk groups
stated as fact where the source ties them to exposure; a "these measures worked" result extended to later list items; an «as fontes
não dizem» that contradicts the source; near-verbatim DGAV sentences repeated in quick_answer, FAQ and body; a qualifier dropped from
an official rule («em território nacional»); «na maioria dos produtos» when every product does; a dog-only note applied to cats; a
conditional footnote made unconditional; "include some of" turned into «é o conjunto de»; a method credited to a source that only
gives a number; «X diz o mesmo por outras palavras»; a tip under the wrong heading in a do/don't list; «deitar / levantar» without
the reflexive; two sources' tables merged (one table per source, source in the header); «no fundo do ecrã» for Apple's «no fundo»
(background); an article range cited when one article states the rule; an unlabelled extra reading of a legal text («leitura nossa»
for every derived statement); «vale logo»; plural after an «A, B ou C» list of alternatives; «a partir de 5» for "more than 5";
«calculados em Python para esta página» («cálculo nosso»); verdict headings («Porque evitar…»); «de Apple Portugal» without the
article; our own example in «» so it reads as a UI string. Apple Portugal's support pages and guides disagree on labels («Pesquisar»
vs «Explorar», «Oxigénio no Sangue» vs «no sangue», D/W vs D/S): follow the guide and attribute.

Translationese: title case headings; gerund chains copied from English -ing («oferecendo», «permitindo»); passive
«é … por» where Portuguese uses «se»; possessives on body parts and devices copied from English; «utilizador»
everywhere where Portuguese says «quem»; Brazilian vocabulary and grammar on this Portugal site (see Market and
register); «você» or tu forms slipping in; clitic placement copied from Brazil.

## House rules carried over

- No public roadmaps or dated promises. Describe what an app does today.
- Prices only through tokens. No arithmetic on our prices.
- «Sem subscrição» only for LiftLog, Millrace, Mockly and Tare. For the others «sem subscrição obrigatória» or
  «opção vitalícia», where true.
- «calmas» and «que respeitam a privacidade» once, where they state positioning.
- Never the owner's personal name. Attribute to "Lagerland Apps".
- Millrace's copy never mentions the number title it replaced; Observa's HRV is SDNN, never RMSSD (RMSSD only for
  Observa's ECG-based Premium feature, as on the English page).
- App names, competitor names and "Lagerland Apps" as written in English.

## Review log

| Pages | Writer | Reviewer | Back-translation | Native |
|---|---|---|---|---|
| `_data/i18n/pt.yml` (323 strings) | 1 writer | 1 reviewer (copy-editing skill, fact diff, glossary): 38 changed; later 38 strings given the masculine article, 2 support keyword stems widened | n/a | no native review yet |
| /pt/, /pt/apps/ | 2 writers | 1 reviewer (24 fixes) | home: 8 meaning shifts fixed | no native review yet |
| 21 app pages | 21 writers | 4 reviewers (3 to 6 pages each), then one fixer for the who_for/who_not_for bullets on 8 pages | all 21: meaning shifts fixed on 14 pages (dropped "exact", "signed in", "your own key", "about", softened "scraped", added sentences), none on 7 | no native review yet |
| 21 support pages | 7 writers | 1 reviewer: every description rewritten to promise only topics the page shows | n/a | no native review yet |
| 21 privacy policies + Clippet terms | 6 writers | 4 reviewers, sentence by sentence: about 12 meaning fixes (contact vs contacts, HealthKit "transmitted", Apple IDs, plain marker, warranties, "would prefer", "was available") | n/a | no native review yet |
| about, support hub, transparency | 3 writers | 1 reviewer | about: 3 meaning shifts fixed | no native review yet |
| /pt/llms.txt, /pt/llms-full.txt | 1 writer | 1 reviewer (every reason checked against the app's Portuguese page; one invented query replaced) | n/a | no native review yet |
| Tier 2 batch 1: chess, logic, workout, xiangqi guides; 3 /for/ pages; local-only screen-time guide (2026-11-19) | 8 Sonnet writers | 4 reviewers (for pages; chess + xiangqi; workout + local, Apple pages re-fetched live; logic): about 150 fixes, incl. double-brace tokens, a wrong Apple label, a translated quote, «Nonogramas Katana» renamed, hedges restored | n/a | no native review yet |
| Tier 2 batch 2: shogi, bill tracker (Portugal rewrite), local-only countdown guide (2026-11-19) | 3 Sonnet writers | 3 reviewers (Apple pages re-fetched live; every competitor sentence against its Portuguese listing): about 50 fixes, incl. Big Days' in-app purchases, Soon.'s free task list, Shogi Wars offline play per its listing | n/a | no native review yet |
| Tier 3 batch 1: 10 comparisons (2026-11-19) | 10 Sonnet writers | 6 reviewers (Splitwise + Tricount; WHOOP + Oura; Hevy; Chess.com + Lichess; PDF Expert; Forest + Opal; raw Portuguese store pages re-read for Opal and Forest): about 150 fixes, incl. US-store references and US privacy and Family Sharing data replaced by Portuguese store data, Forest's Apple Vision restored, Opal's lifetime row, hardened «só para Mac», added Hevy Pro list and lichess community claims cut, colliding keywords replaced | n/a | no native review yet |
| Tier 3 batch 2: 10 comparisons (2026-11-19) | 10 Sonnet writers | 6 reviewers (Bevel + AutoSleep + Gentler Streak; Strong + Fitbod; one sec + ScreenZen; RISE + Habitica; Documents; raw Portuguese store pages and the iTunes lookup re-read): about 160 fixes, incl. colliding and invented keywords removed, added verdicts and store claims cut, RISE privacy list completed and its language FAQ cut, Documents' Mac, MP3 and ZIP/RAR rows corrected from the store, Gentler Streak rating 4,7 | n/a | no native review yet |
| Tier 3 batch 3: 10 comparisons (2026-11-19) | 10 Sonnet writers | 6 reviewers (Flow Free + Two Dots + KAMI 2; Productive + Streaks; HandBrake + CloudConvert; Welltory; Jefit; Settle Up): invented keywords dropped, Jefit's «Elite removes ads» restored, «a Productive» → «o Productive», meta footnotes and an unrequested language line cut | n/a | no native review yet |
| Tier 3 batch 4: 16 must-have comparisons (2026-11-19) | 16 Sonnet writers | 7 reviewers (Countdown Star + Wikipedia app + Kiwix; Athlytic + HRV4Training; StrongLifts + LADDER; iZip + Image Size; Convertio + UniConverter; Magnus Trainer + Chessable + Jomo; Nonograms Katana + Baba Is You; raw Portuguese product pages re-read): about 200 fixes, incl. added store claims cut (Ladder euro tiers, Countdown Star widget sizes and Watch app, tip, weekly and five-year rows, macOS/M1 lines), offline keywords moved off the Wikipedia page, HRV4Training Pro worded as an optional in-app purchase from the store, US-listing attributions removed, «descarga(s)» → «descarregamento» | n/a | no native review yet |
| Tier 3 batch 4 hub (46 cards, sections «Contagem decrescente» and «Wikipédia e leitura»), 16 /pt/llms.txt lines, Observa FAQ links (2026-11-19) | 1 Sonnet writer | 1 reviewer (10 hub strings and 10 llms lines rewritten: «só» hardening, subject switches, mixed-gender agreement, an invented «izip app» query removed) | n/a | no native review yet |
| Tier 3 hub /pt/alternatives/, /pt/llms.txt lines, Observa and RightSplit FAQ links | 1 Sonnet writer | 1 reviewer (ItemList names and llms titles synced to final page titles; colliding queries removed) | n/a | no native review yet |
| Tier 2 hubs, /pt/llms.txt lines, 6 inbound links | 1 Sonnet writer | 1 reviewer (ItemList names and llms titles synced to final page titles, two unrouted queries routed) | n/a | no native review yet |
| Tier 4 batch 1: hub and 10 journal posts incl. local-only converter-mkv-para-mp4 (2026-11-19) | 10 Sonnet writers (hub by the main session) | 5 reviewers (gym ×3; steps + HRV; vaccines; tipping + subscriptions; games + MKV; DGAV, Your Europe, WHO, Apple pt-pt, PayPal, Matroska, VideoLAN and the iTunes lookup re-fetched live; app catalogs read): about 250 fixes, incl. an inverted HRV H1, invented keywords replaced with suggest-confirmed ones, a broken AAHA/AAFP link, writer-added facts from localized pages removed, «manobrista» and «a IRS», hedges restored («a maioria», "mostly agree", "instead") | n/a | no native review yet |
| Tier 4 batch 2: 1RM translation and 9 local-only posts (2026-11-19) | 10 Sonnet writers | 6 reviewers (gym ×3; health ×3; rotating shifts; deworming; holidays; audio; every source re-fetched live, app catalogs and code read): about 300 fixes, incl. ESCCAP dog risk groups rebuilt from the current scheme, holiday names and Easter-rule sources added, the MSD deep-sleep share added, MediaKit claims outside §10 cut, the rotating-shifts post cut from 4200 to 2600 words, two Código do Trabalho citations corrected | n/a | no native review yet |
| Tier 4 batch 3: 3 translations and 7 local-only posts (2026-11-19) | 10 Sonnet writers | 6 reviewers (gym ×3; MediaKit ×3; pets ×2; VO2 max; tipping; every source re-fetched live, app catalogs and code read): about 250 fixes, incl. Plotkin 2022 and ACSM 2009 figures corrected against the full text, unsourced warm-up steps replaced with a study protocol, the fleas post cut from 2700 to 2000 words, the Observa VO2 card name taken from the code, the tipping guide credited to DGC and AHRESP | n/a | no native review yet |
| Tier 4 batch 4: 10 local-only posts (2026-11-19) | 10 Sonnet writers | 4 reviewers (health ×3; pets ×2 plus one passage of the vaccines post; shift work ×2; chess, PDF and Christmas; every source re-fetched live, app catalogs and code read): about 220 fixes, incl. hedges restored across the health posts, MedlinePlus ranges attributed per page, the leishmaniasis vaccine limited to seronegative dogs over six months, near-verbatim DGAV sentences paraphrased, the EFSA and DGS caffeine tables separated, an unsourced body-clock claim cut, «leitura nossa» labels on derived chess rules, an overstated AAHA/AAFP sentence in the vaccines post corrected | n/a | no native review yet |

Points for a native reader: the trial phrase «teste grátis» (Apple's support pages say «período experimental»);
«segue a sua atividade» for "tracks you"; «Direitos do utilizador» as the privacy heading; «é para si?»; category
«empresas» for business.

## Apps still on English screenshots

MediaKit and Mockly (2026-11-19, `scripts/i18n.py check`). The other 19 apps already had complete `pt` sets in
`assets/screenshots/<slug>/pt/` from commit 763463c («localized sets for 16 languages»), so their pages and OG cards
show Portuguese screenshots. Their headlines speak tu («Sabes ao certo…»), while the site copy is impersonal.
