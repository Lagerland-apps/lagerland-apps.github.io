# Language sheet: Portuguese (pt-br), Brazil

Never published (`_i18n` is excluded from the build). Rulebook: TRANSLATION.md. Read this sheet before writing or
reviewing any Brazilian page. Every decision a translator would otherwise make differently per page lives here.
Brazil is its own market: these pages are written from the ENGLISH pages, never converted from `/pt/` (Portugal).

## Status

| Item | Status |
|---|---|
| Setup (config default, locales.yml block, `_data/i18n/pt-br.yml`, sitemap and feed stubs) | done 2026-12-23 (pt-br.yml written by one agent, reviewed and copy-edited by another: 45 of 371 values changed) |
| Keyword research (Tier 1) | 2026-12-23: Google suggest (hl=pt-BR, gl=br), Bing, App Store hints (storefront 143503) and iTunes Search (country=br); Search Console filtered to Brazil read 2026-12-23 (see Keyword research) |
| Tier 1 pages | written (Sonnet, one writer per page) and reviewed 2026-12-23, no native review yet: home, apps hub, 26 app pages (Goful unlisted), 26 support pages, 26 privacy policies + Clippet terms, about, support hub, transparency (+ `_data/i18n_transparency/pt-br.yml`), llms.txt, llms-full.txt, 26 OG cards. Home, app pages, about and support hub had a blind back-translation check |
| Tier 2 pages | written (Sonnet, one writer per page) and reviewed 2026-12-23, no native review yet: 6 guides, 3 local-only guides (limitar-tempo-de-uso-iphone, como-colocar-contagem-regressiva-no-iphone, app-escala-de-trabalho), 4 audience pages, both hubs, 13 llms.txt lines. for/indie-ios-developers English-only by choice. Tier 2 complete |
| Tier 3 pages | written (Sonnet, two to four pages per writer) and reviewed 2026-12-23, no native review yet: hub and 81 comparisons in batches 1 to 4 (16, 17, 19, 29), incl. 8 Brazil-only: alternativa-ao-sleep-cycle, alternativa-ao-supershift, alternativa-ao-appblock, alternativa-ao-todoist, alternativa-ao-structured, alternativa-ao-mobills, alternativa-ao-organizze, alternativa-ao-ilovepdf. Tier 3 complete; left out for lack of demand: see the research file |
| Tier 4 pages | written (Sonnet, two to five posts per writer) and reviewed by separate agents 2026-12-23, no native review yet: journal hub and 96 posts in batches 1 to 5 (13, 20, 21, 19, 23), 77 of them Brazil-only. Tier 4 complete; 11 thinner posts were dropped by the owner and Enem 2027 waits for its exam dates: see the research file |
| Live | yes, `live: true` since 2026-12-23 (Tier 1; 81 indexable URLs; 96 with Tier 2, 178 with Tier 3) |
| Native review | none (NATIVE REVIEWER: none). Every page is logged as "no native review yet" |
| Build time | 269 s of CPU with the setup in place (1,614 audited pages, 2026-12-23); 786 s on the clock because the Mac was overloaded by other jobs; Tier 3: 265 s in Jekyll on the Mac with a second build running (1,795 audited pages) |

## Market and register

- Market: Brazil. Folder `/pt-br/`, `<html lang="pt-BR">`, hreflang `pt-BR` plus the bare `pt` (TRANSLATION.md 2),
  og:locale `pt_BR`, territory BRA, currency BRL. The go-live commit adds `pt` here AND removes it from the `pt`
  (Portugal) block in `_data/locales.yml` in the same commit; until then Portugal keeps it. No URL changes.
- Engines (TRANSLATION.md 7.4): Google first, then Bing. Tools: Search Console, Bing Webmaster Tools.
- **Formality: você** (rulebook default, confirmed by our own apps: all 26 pt-BR catalogs and the Brazilian store texts
  write você / seu, 0 use tu). Imperatives in the você form («Toque», «Abra», «Escolha», «Veja»), possessives «seu /
  sua». Drop the pronoun where the verb is enough; never open three sentences in a row with «Você». Never «tu», «te»,
  «teu»; never «o senhor / a senhora»; never the impersonal register of the `/pt/` pages.
- Brazilian Portuguese only: tela, celular, usuário, arquivo, compartilhar, baixar, senha, Ajustes, equipe, registrar,
  gerenciar, salvar, excluir / apagar, contato, cadastro, aplicativo / app, academia, treino, trem, ônibus,
  «está fazendo». Never the European forms: ecrã, telemóvel, utilizador, ficheiro, partilhar, descarregar,
  palavra-passe, Definições, equipa, registar, gerir, guardar (for "save"), contacto, receção, subscrição, ginásio,
  sesta (nap: «soneca» / «cochilo»), contagem decrescente, «estar a fazer», «connosco», «facto».
- Brazilian spelling under AO90: econômico, fenômeno, oxigênio, gênero, ideia, frequência, recepção, fato, contato.
- No gerundismo («vamos estar enviando»). The plain progressive «está fazendo» is correct.
- Clitics: proclisis is natural in Brazil («se você quiser», «me ajuda» only in quoted speech). Never open a written
  sentence with an unstressed pronoun; rephrase instead of writing a stiff «ajuda-me», and never use mesoclisis.

## Typography and punctuation

- Quotes: “…” (curly double, the Brazilian standard), inner ‘…’. Never «…» and never straight quotes in visible text.
  A one-word UI label is written bare; a multi-word label goes in “…”. Full stop after the closing quote.
- Menu paths: Ajustes > [seu nome] > Assinaturas (spaces around >; Apple's exact labels).
- Headings and labels in sentence case: only the first word and proper names take a capital.
- No em or en dashes (TRANSLATION.md 8.3). Ranges «de 3 a 5 kg», «entre 3 e 5». Lists «A, B e C» (no comma before e/ou).
- Numbers: decimal comma (4,8), thousands with a dot (12.500, 6.005). Percent with no space: «30%». No-break space
  U+00A0 between a number and its unit (35 °C, 8 h, 5 GB) and after `R$`. Metric units only.
- Times: 24-hour, «22h30» in prose (Brazilian press style), «22:30» when quoting an app's screen. Dates in prose
  «26 de outubro de 2026», months lowercase, first of the month «1º de novembro». Templates use date.html.
- «app» is MASCULINE in Brazil: «o app», «os apps», «este app». «aplicativo» only in a title, H1 or keyword where the
  search phrase uses it, or once for variety.
- Gender: «a App Store», «a Mac App Store», «o Apple Watch», «o iPhone», «o iPad», «o Mac», «a Apple», «o iCloud».
- App names take the masculine article («o Observa», «do Pawza», «no MediaKit», «o Soon.»), on every page and in every
  interface string that prints {name}.
- «Lagerland Apps»: feminine when an article is needed («a Lagerland Apps»), as on the other Portuguese site.

## Formats (checked 2026-12-23 against the Brazilian App Store)

Source: iTunes lookup API (`country=br&lang=pt_br`) and the apps.apple.com/br product pages (raw bytes read).

| What | Format seen | Where | In the site |
|---|---|---|---|
| Price | `R$ 39,90` (U+00A0 after `R$`), `R$ 6,90`, `R$ 129,90` | Mockly, OneHander, Observa rows, Things 3 `R$ 59,90` | locales.yml `BRL: position before_space, space U+00A0, decimal ",", group "."` |
| Free app | `Grátis` | every free app of ours | `strings.free: "Grátis"` |
| In-app purchases | «Compras dentro do app» | Observa page | glossary |
| Privacy label | «Dados não coletados» | Mockly, Observa pages | glossary |
| Family Sharing | «Compartilhamento Familiar» | Mockly page | `strings.family_sharing` |
| Ratings / reviews | «classificações» / «avaliações» | page meta text | glossary |

Price line pattern: `Grátis, Premium a partir de R$ 9,90/mês, … /ano ou … vitalício`. Zero price: `{P_ZERO}` → `R$ 0`.
Note: the App Store shows the developer's personal name and address. That never goes on the site: "Lagerland Apps".

## Glossary

Companion files: `_i18n/pt-br-glossary.md` (per app: verbatim pt-BR strings, App Store name, subtitle and keyword field) and
`_i18n/pt-br-apple-terms.md` (Apple Brazil's own names with sources). A feature name is written exactly as the app's
pt-BR interface shows it unless the glossary flags it as defective; an Apple name exactly as Apple Brazil writes it,
with Apple's capitals (Tempo de Uso, Tela Bloqueada) even though our own headings are sentence case.

**Language claims.** All 26 apps have a complete or near-complete pt-BR catalog in their source (99 to 100 % of keys). The
exception is what is RELEASED: OneHander's live version (1.2.3, checked 2026-12-23) is still English only, so its page
says so, as in English, until the localized build ships. Siri phrases are English only in AppMeta Pulse, LiftLog,
MediaKit and Whileback: never print a Portuguese Siri command for them. Mockly may be described as available in
Brazilian Portuguese (its Portuguese is pt-BR).

The terms that matter most across the site:

| English | Brazilian Portuguese on the site | Source |
|---|---|---|
| (address) you | você / seu, imperatives «Toque», «Abra» | this sheet |
| Download on the App Store (badge) | Baixar na / App Store (Mac: Baixar na / Mac App Store) | Apple badge artwork pt-br, read 2026-12-23 |
| Free / In-App Purchases | Grátis / Compras dentro do app | Brazilian App Store |
| subscription / cancel | assinatura / «Cancelar assinatura»: Ajustes > [seu nome] > Assinaturas | support.apple.com/pt-br/118428 |
| request a refund | «Solicitar um reembolso» (reportaproblem.apple.com: «Eu gostaria de» > «Solicitar um reembolso») | support.apple.com/pt-br/118223 |
| lifetime (purchase) | vitalício; «compra única» in prose | app catalogs (Does It Fit? labels it «Único») |
| free trial | teste grátis (never «avaliação gratuita»: «avaliação» is a review) | most catalogs; AppMeta, Pulse and EarnLock differ |
| Family Sharing | Compartilhamento Familiar | Apple Brazil |
| Settings (iPhone / Mac) | Ajustes / Ajustes do Sistema; an app's own screen by its label (GymLogger X, WanderWiki, Xiangqiful: «Configurações») | Apple Brazil, catalogs |
| Apple Account | Conta Apple (capital C) | Apple Brazil |
| Health app / Apple Health | app Saúde; «app Saúde da Apple» where the brand is needed (Apple Brazil has no «Apple Health» name) | Apple Brazil |
| HRV | VFC in the app and body text; «VFC (HRV)» at first mention because people search HRV; always SDNN for Apple Health | Observa catalog (VFC 235, HRV 0), Apple Brazil, keywords |
| Sleep stages | Acordado, REM, Essencial, Profundo; «Fases do sono» for Observa's own screen, «estágios do sono» for Apple's | Apple Brazil, Observa |
| Screen Time | Tempo de Uso for Apple's feature; «tempo de tela» for the general idea (the searched phrase) | Apple Brazil, keywords |
| Focus / Sleep Focus | Foco / Foco Sono | Apple Brazil |
| Home Screen / Lock Screen | Tela de Início / Tela Bloqueada | Apple Brazil |
| Live Activities / Smart Stack / StandBy | Atividades ao Vivo / Conjunto Inteligente / Em Espera | Apple Brazil |
| iCloud Sync (feature) | Sincronização do iCloud; prose «sincronização pelo iCloud» | app catalogs |
| VO2 max / Cardio Fitness | VO2 máximo / preparo cardiovascular | Apple Brazil |
| Activity rings | círculos de Atividade (never «anéis») | Apple Brazil |
| readiness (Observa, AfterShift, GymLogger X) | prontidão | app catalogs |
| workout / set / rep | treino / série / repetição | GymLogger X, LiftLog |
| roster, shift schedule | escala (de plantão, de turnos); «Turnos» only for the widget | AfterShift |
| nap | cochilo; «soneca» where the AfterShift screen says so | keywords, store listing |
| vaccination record | carteira de vacinação; «carteirinha» in titles and queries | Pawza, keywords |
| countdown | contagem regressiva | Soon., keywords |
| split the bill | dividir a conta; «rachar» in informal lines | RightSplit, keywords |
| puzzle | quebra-cabeça(s); chess, shogi and xiangqi exercises: «problemas» or the app's label | catalogs |
| Civil War | Guerra Civil Americana in titles (searched); «Guerra de Secessão» as in the app | keywords, Sabres & Rails |
| tracking / on device | rastreamento, «sem rastreamento» / no próprio aparelho, no dispositivo | catalogs, Apple Brazil |
| Data Not Collected / App Privacy | Dados não coletados / Privacidade do App | Brazilian App Store |
| clipboard | área de transferência; Universal Clipboard «Área de Transferência Universal» | Clippet, Apple Brazil |
| ratings / reviews | classificações / avaliações | Brazilian App Store |
| Journal (section) | Blog; URLs stay `/pt-br/journal/` | as for es and pt |
| stamp sheet (design metaphor) | folha (de selos), «Folha 2025-{year} · Emitida na Finlândia» | as for pt |
| developer | desenvolvedor («desenvolvedor independente») | keywords |

## Keyword research

Full notes per page: `_i18n/pt-br-keywords.md`. This table is final and overrides that file. Strength is a judgment from
suggestion counts and competitor ratings: there are no search volumes.

| Page | Primary query | Secondary queries | Strength |
|---|---|---|---|
| Home (/pt-br/) | `apps sem anúncios` | `aplicativos úteis para o dia a dia`, `apps para apple watch`, `apps para mac` | weak |
| Apps hub (/pt-br/apps/) | `melhores apps para iphone` | `apps úteis iphone`, `aplicativos para iphone` | medium |
| About | `desenvolvedor independente` (brand page) | `apps indie` | weak |
| Support hub | `como cancelar assinatura no iphone` | `como pedir reembolso app store`, `como ver assinaturas no iphone` | strong |
| Transparency | `como saber se um app é seguro` | `relatório de privacidade dos apps iphone`, `rastreamento de apps iphone` | weak |
| AfterShift | `como dormir de dia quem trabalha à noite` | `app escala 12x36`, `trabalho noturno e sono`, `app escala de plantão` | medium |
| AllPaid | `lembrete de contas a pagar` | `app para controlar contas a pagar`, `controle de contas`, `lembrete de vencimento` | strong |
| AppMeta | `app store connect mac` | `app store connect api`, `aso app store` | medium |
| AppMeta Pulse | `app store connect iphone` | `app store connect dashboard`, `o que é mrr` | weak |
| Chessful | `analisar partida de xadrez` | `treinar xadrez`, `app para aprender xadrez`, `problemas de xadrez` | strong |
| Clippet | `área de transferência iphone` | `histórico de copiar e colar`, `gerenciador de área de transferência mac` | strong |
| Does It Fit? | `aplicativo para medir móveis` | `medir com iphone`, `trena digital`, `app de medidas` | weak |
| EarnLock | `app para bloquear instagram` | `bloqueador de apps`, `app para ficar menos no celular`, `como diminuir o tempo de tela` | medium |
| GymLogger X | `app treino apple watch` | `treino de força apple watch`, `app de musculação para apple watch` | medium |
| LiftLog | `app de treino academia` | `ficha de treino academia`, `diário de treino` | strong |
| MediaKit | `comprimir vídeo iphone` | `app para comprimir vídeo`, `juntar pdf` (not `converter vídeo em mp3`: MediaKit writes no MP3) | strong |
| Millrace (never the number title) | `jogos de lógica para iphone` | `jogo de raciocínio lógico para adultos`, `jogos sem internet iphone` | medium |
| Mockly | `mockup de app` | `mockup iphone`, `gerador de mockup`, `screenshots app store` | weak |
| Observa | `app hrv apple watch` | `variabilidade da frequência cardíaca`, `app de sono apple watch` | medium |
| OneHander | `navegador de vídeo` | `como usar iphone com uma mão`, `navegador para iphone` | weak |
| Pawza | `carteirinha de vacinação pet` | `carteira de vacinação cachorro digital`, `carteira de vacinação gato` | medium |
| RightSplit | `app para dividir contas` | `rachar a conta`, `dividir despesas de viagem` | strong |
| Sabres & Rails | `jogo de guerra civil americana` | `jogo de estratégia offline`, `jogos de estratégia para iphone` | weak |
| Shogiful | `xadrez japonês` | `shogi`, `como jogar shogi` | medium |
| Soon. | `app contagem regressiva` | `widget contagem regressiva iphone`, `contagem regressiva casamento` | strong |
| Tare | `quebra-cabeça de lógica` | `jogo de equilíbrio`, `jogo de dedução lógica` | medium |
| Taskful Day | `app para organizar rotina` | `planner diário`, `lista de tarefas diárias` | strong |
| WanderWiki | `app de curiosidades` | `wikipedia aleatória`, `curiosidades aleatórias` | weak |
| Whileback | `app organizador de tarefas domésticas` (the researcher's `quando foi a última vez` returns sports trivia; keep that phrase as the copy hook) | `app para organizar limpeza da casa`, `cronograma de limpeza da casa` | weak |
| Xiangqiful | `xadrez chinês` | `xiangqi`, `como jogar xadrez chinês` | medium |
| Goful (unreleased, unlisted) | `jogo de tabuleiro go` | `como jogar go`, `baduk` | medium |

Search Console, country Brazil (read 2026-12-23): lagerland.app had 1 click and 773 impressions (29.10 to 21.12), the old
github.io property 38 clicks and 12.7k impressions (22.6 to 21.12). Of its 269 queries almost all are English (wikiwand 8k+
impressions, habitnow, shogi pieces, chessis, screenzen, bevel); the few Portuguese ones read like AI chat prompts
(«qual aplicativo», «e para ios?», HEIC price questions). Nothing there changes a Tier 1 primary. For Tier 3 they point at
Wikiwand, HabitNow, Chessis, ScreenZen, Bevel and Jefit («alternativa jefit», 7 impressions).

## Tier 2 keywords (2026-12-23)

Research and Brazilian store data: `~/Downloads/githubcode/pt-br-tier2-research-2026-12-23.md`. Guides own the «melhor / melhores»
list queries; app pages keep the app queries.

| Page | Primary query | Secondary queries |
|---|---|---|
| guides/best-chess-apps-iphone | `melhor app de xadrez` | `melhor app de xadrez para iphone`, `chess.com ou lichess` |
| guides/best-logic-puzzle-games-iphone | `melhores jogos de raciocínio` | `melhores jogos de raciocínio lógico`, `jogos para pensar` |
| guides/workout-app-without-subscription | `app de treino grátis` | `app de treino sem mensalidade`, `hevy ou strong` |
| guides/bill-tracker-without-bank-connection | `app para organizar contas` | `app controle financeiro pessoal`, `open finance é seguro` |
| guides/best-xiangqi-apps-iphone | `xadrez chinês online` | `xiangqi online`, `jogar xadrez chinês` |
| guides/best-shogi-apps-iphone | `jogar shogi online` | `shogi online português` |
| for/shift-workers | `rotina de quem trabalha à noite` | `sono de quem trabalha à noite`, `app para enfermeiros` |
| for/apple-health-power-users | `melhor app de saúde apple watch` | `apps para apple watch` (from the home page), `app para monitorar saúde` |
| for/calm-productivity | `apps de produtividade iphone` | `apps para organizar a vida` |
| for/offline-games | `jogos offline iphone` | `jogos offline sem anúncios`, `jogos para jogar no avião` |
| guides/limitar-tempo-de-uso-iphone (local) | `como limitar tempo de uso iphone` | `como limitar tempo no instagram iphone`, `app para diminuir tempo de tela` |
| guides/como-colocar-contagem-regressiva-no-iphone (local) | `como colocar contagem regressiva no iphone` | `… na tela de bloqueio`, `como fazer contagem regressiva no iphone` |
| guides/app-escala-de-trabalho (local) | `app escala de trabalho` | `app escala de trabalho 12x36`, `app de plantão enfermagem`, `app escala de plantão` (from AfterShift) |

Moved: AfterShift gave up `app escala 12x36` and `app escala de plantão`, the apps hub `melhores apps para apple watch`, the home page
`apps para apple watch` (now `aplicativos sem anúncios`).

Bill tracker: Rocket Money, Monarch and Copilot aren't sold in Brazil; the guide compares AllPaid with Mobills and Organizze from their own
listings. Candidates for Tier 3 from the same research: Hevy, Mobills and Organizze (local-only), Splitwise, tricount, Opal, Forest,
ScreenZen, one sec, AppBlock (local-only), Plantãozinho and Supershift (local-only), Countdown Star, WHOOP, Welltory, Chess.com.

## Tier 3 keywords (2026-12-23)

Research and Brazilian store data: `~/Downloads/githubcode/pt-br-tier3-research-2026-12-23.md`. Comparisons own the queries with another app's name; app pages
and guides keep theirs. `*` = Brazil-only page. Method: the English pages' text was extracted to string files, writers and reviewers edited only the
strings, and a script built the pages (`~/Downloads/githubcode/tools-translation/tier3/`).

| Page | App | Primary query | Secondary queries |
|---|---|---|---|
| alternatives/whoop | Observa | `alternativa ao whoop` | `alternativa whoop`, `pulseira whoop alternativa`, `melhores alternativas whoop` |
| alternatives/oura | Observa | `alternativa ao oura ring` | `oura ring alternativas`, `oura ring tem que pagar mensalidade`, `oura ring ou apple watch` |
| alternatives/bevel | Observa | `bevel app apple watch` | `alternativa ao bevel`, `bevel app`, `bevel app iphone` |
| alternatives/autosleep | Observa | `autosleep` | `autosleep iphone`, `iphone autosleep app`, `alternativa ao autosleep` |
| alternatives/welltory | Observa | `welltory` | `welltory app`, `welltory grátis`, `welltory iphone` |
| alternatives/gentler-streak | Observa | `gentler streak` | `gentler streak app`, `alternativa ao gentler streak`, `gentler streak vs apple health` |
| alternatives/athlytic | Observa | `athlytic` | `athlytic app iphone`, `athlytic iphone`, `athlytic apple watch` |
| alternatives/hrv4training | Observa | `hrv4training como funciona` | `hrv4training`, `hrv4training grátis`, `hrv4training price` |
| alternatives/alternativa-ao-sleep-cycle* | Observa | `sleep cycle é pago` | `sleep cycle como funciona`, `sleep cycle app`, `sleep cycle para que serve` |
| alternatives/rise-sleep-tracker | AfterShift | `rise app sono` | `rise sleep tracker app`, `rise sleep tracker app review`, `alternativa ao rise` |
| alternatives/alternativa-ao-supershift* | AfterShift | `supershift como funciona` | `supershift como usar`, `supershift app`, `supershift grátis` |
| alternatives/hevy | LiftLog | `hevy é pago` | `hevy é gratuito`, `hevy preço`, `hevy pro preço` |
| alternatives/strong-workout-app | GymLogger X | `strong app treino` | `alternativa ao app strong`, `strong app apple watch`, `strong app grátis` |
| alternatives/fitbod | GymLogger X | `fitbod é pago` | `fitbod preço`, `fitbod é gratuito`, `fitbod é bom` |
| alternatives/jefit | GymLogger X | `alternativa ao jefit` | `alternativa jefit`, `jefit grátis`, `jefit iphone` |
| alternatives/stronglifts-5x5 | GymLogger X | `stronglifts 5x5` | `stronglifts`, `alternativa ao stronglifts`, `stronglifts o que é` |
| alternatives/opal | EarnLock | `opal app é pago` | `opal app preço`, `opal app como funciona`, `opal app gratuito` |
| alternatives/forest | EarnLock | `forest app como funciona` | `forest app é pago`, `forest app o que é`, `forest app grátis` |
| alternatives/one-sec | EarnLock | `one sec app` | `one sec app alternativa`, `one sec app premium`, `one sec app instagram` |
| alternatives/screenzen | EarnLock | `screenzen como funciona` | `screenzen`, `screenzen em português`, `screenzen é pago` |
| alternatives/jomo | EarnLock | `jomo app` | `jomo app blocker`, `jomo app review`, `jomo app android` |
| alternatives/alternativa-ao-appblock* | EarnLock | `appblock é seguro` | `appblock é pago`, `appblock para iphone`, `appblock é gratuito` |
| alternatives/habitica | Taskful Day | `habitica como funciona` | `habitica é pago`, `habitica é bom`, `habitica app` |
| alternatives/productive | Taskful Day | `productive app` | `productive app free vs premium`, `productive iphone app`, `app de hábitos` |
| alternatives/streaks-app | Taskful Day | `streaks app` | `aplicativo streaks`, `streaks app iphone`, `streaks app ios` |
| alternatives/way-of-life | Taskful Day | `way of life app` | `way of life app premium`, `alternativa ao way of life`, `app de hábitos` |
| alternatives/habitnow | Taskful Day | `habitnow para iphone` | `habitnow iphone`, `habitnow ios`, `habitnow app` |
| alternatives/alternativa-ao-todoist* | Taskful Day | `alternativa ao todoist` | `todoist é pago ou gratuito`, `alternativa gratuita ao todoist`, `todoist preço` |
| alternatives/alternativa-ao-structured* | Taskful Day | `structured app como funciona` | `structured app`, `structured app grátis`, `structured planejador diário` |
| alternatives/countdown-star | Soon. | `countdown star` | `alternativa ao countdown star`, `countdown star app`, `countdown star widget iphone` |
| alternatives/last-time-tracker | Whileback | `last time tracker` | `last time tracker app`, `alternativa ao last time tracker`, `app last time iphone` |
| alternatives/days-since-app | Whileback | `days since app` | `days since app free`, `days since app iphone`, `days since app widget` |
| alternatives/tody | Whileback | `tody app` | `tody`, `tody vs sweepy`, `alternativa ao tody` |
| alternatives/sweepy | Whileback | `sweepy` | `sweepy app`, `sweepy vs tody`, `sweepy grátis` |
| alternatives/bobby | AllPaid | `bobby app` | `bobby app iphone`, `alternativa ao bobby`, `app para controlar assinaturas` |
| alternatives/alternativa-ao-mobills* | AllPaid | `alternativa ao mobills` | `mobills é pago ou gratuito`, `mobills é seguro`, `mobills premium` |
| alternatives/alternativa-ao-organizze* | AllPaid | `organizze é pago` | `organizze é pago ou gratuito`, `organizze preço`, `organizze mensalidade` |
| alternatives/splitwise | RightSplit | `alternativa ao splitwise` | `splitwise alternativa`, `splitwise como funciona`, `splitwise é pago` |
| alternatives/tricount | RightSplit | `tricount como funciona` | `tricount o que é`, `tricount é pago`, `tricount é gratuito` |
| alternatives/settle-up | RightSplit | `settle up como funciona` | `settle up app como funciona`, `settle up app`, `settle up em português` |
| alternatives/pdf-expert | MediaKit | `pdf expert preço` | `alternativa a pdf expert`, `pdf expert premium`, `pdf expert grátis` |
| alternatives/documents-by-readdle | MediaKit | `documents by readdle` | `documents by readdle app`, `documents by readdle iphone`, `documents by readdle grátis` |
| alternatives/izip | MediaKit | `izip iphone` | `izip download iphone`, `zip iphone`, `zip grátis` |
| alternatives/image-size | MediaKit | `tamanho da imagem app` | `image size app`, `image size app iphone`, `app para redimensionar foto` |
| alternatives/compress-videos-resize-video | MediaKit | `app comprimir vídeos iphone` | `app para comprimir vídeo iphone grátis`, `comprimir vídeos app grátis`, `comprimir vídeos app` |
| alternatives/cloudconvert | MediaKit | `cloudconvert é confiável` | `como funciona cloudconvert`, `cloudconvert o que é`, `cloudconvert é gratuito` |
| alternatives/convertio | MediaKit | `convertio alternativa` | `convertio ou cloudconvert`, `como funciona convertio`, `convertio o que é` |
| alternatives/handbrake | MediaKit | `alternativa ao handbrake` | `alternativas handbrake`, `handbrake iphone`, `handbrake para iphone` |
| alternatives/wondershare-uniconverter | MediaKit | `uniconverter é gratuito` | `uniconverter é pago`, `wondershare uniconverter preço`, `o que é uniconverter` |
| alternatives/xnconvert | MediaKit | `xnconvert o que é` | `xnconvert iphone`, `xnconvert mac`, `xnconvert windows` |
| alternatives/alternativa-ao-ilovepdf* | MediaKit | `alternativa ao ilovepdf` | `alternativas ilovepdf`, `ilovepdf é seguro`, `ilovepdf é seguro para documentos` |
| alternatives/paste-app | Clippet | `paste app mac` | `paste app iphone`, `paste app alternative`, `alternativa ao paste` |
| alternatives/maccy | Clippet | `maccy como usar` | `maccy mac`, `maccy iphone`, `baixar maccy` |
| alternatives/pastebot | Clippet | `pastebot` | `pastebot mac`, `pastebot iphone`, `pastebot ios` |
| alternatives/raycast | Clippet | `raycast como funciona` | `raycast o que é`, `raycast para que serve`, `raycast mac` |
| alternatives/safari-video | OneHander | `vídeo no safari iphone` | `vídeo safari iphone`, `picture in picture iphone`, `alternativa ao safari` |
| alternatives/brave-browser | OneHander | `brave picture in picture iphone` | `brave navegador iphone`, `brave navegador é pago`, `navegador brave é gratuito` |
| alternatives/video-lite | OneHander | `video lite como funciona` | `video lite para que serve`, `video lite iphone`, `video lite app` |
| alternatives/yubepip | OneHander | `yubepip` | `yubepip app`, `yubepip pro`, `yubepip iphone` |
| alternatives/chess-com | Chessful | `alternativa ao chess.com` | `chess.com é pago`, `analisar partida chess.com grátis`, `chess.com alternativas` |
| alternatives/lichess | Chessful | `lichess como funciona` | `lichess vs chess.com`, `lichess é pago`, `lichess é gratuito` |
| alternatives/magnus-trainer | Chessful | `magnus trainer` | `magnus trainer app`, `magnus trainer chess app`, `magnus carlsen trainer app` |
| alternatives/chessable | Chessful | `chessable gratis` | `chessable grátis`, `chessable`, `chessable pro` |
| alternatives/chessis | Chessful | `chessis para iphone` | `chessis`, `chessis analisador de xadrez`, `chessis analysis` |
| alternatives/two-dots | Millrace | `two dots` | `two dots iphone`, `two dots grátis`, `alternativa ao two dots` |
| alternatives/flow-free | Millrace | `flow free jogo` | `flow free`, `flow free app`, `flow free grátis` |
| alternatives/kami-2 | Millrace | `kami 2` | `kami 2 app`, `kami 2 no ads`, `alternativa ao kami 2` |
| alternatives/suika-game | Millrace | `suika game para iphone` | `suika game iphone`, `suika game`, `jogo da melancia` |
| alternatives/nonograms-katana | Tare | `nonogramas katana` | `nonograms katana`, `alternativa ao nonogramas katana`, `nonograma sem anúncios` |
| alternatives/baba-is-you | Tare | `baba is you preço` | `baba is you iphone`, `baba is you grátis`, `alternativa ao baba is you` |
| alternatives/risk-global-domination | Sabres & Rails | `risk global domination` | `alternativa ao risk global domination`, `jogos parecidos com risk`, `jogo de conquistar território` |
| alternatives/polytopia | Sabres & Rails | `polytopia como jogar` | `polytopia o que é`, `polytopia iphone`, `polytopia jogo` |
| alternatives/war-and-peace-civil-war | Sabres & Rails | `war and peace civil war` | `war and peace civil war app`, `alternativa ao war and peace civil war`, `jogos de guerra offline para iphone` |
| alternatives/civil-war-1863 | Sabres & Rails | `civil war 1863` | `alternativa ao civil war 1863`, `jogo de estratégia por turnos`, `jogos de estratégia para iphone` |
| alternatives/wikipedia-app | WanderWiki | `app wikipédia` | `app da wikipédia`, `wikipédia app iphone`, `wikipédia app grátis` |
| alternatives/kiwix | WanderWiki | `kiwix como funciona` | `kiwix o que é`, `kiwix como usar`, `kiwix é pago` |
| alternatives/wikiwand | WanderWiki | `wikiwand` | `wikiwand vs wikipédia`, `wikiwand app`, `alternativa ao wikiwand` |
| alternatives/medika | Pawza | `medika carteirinha do pet` | `alternativa ao medika`, `medika app`, `app de saúde pet sem anúncios` |
| alternatives/app-store-connect-web | AppMeta | `app store connect web` | `app store connect na web`, `app store connect site`, `app store connect navegador` |
| alternatives/app-store-connect-app | AppMeta Pulse | `app store connect app` | `app store connect para que serve`, `app store connect download iphone`, `app store connect widget` |
| alternatives/revenuecat | AppMeta Pulse | `revenuecat como funciona` | `revenuecat o que é`, `revenuecat é pago`, `revenuecat para que serve` |

## Tier 4 keywords (2026-12-23)

Research: `~/Downloads/githubcode/pt-br-tier4-research-2026-12-23.md`. `*` = Brazil-only post. Queries that moved to a post: `cronograma de limpeza da casa` (from the
Whileback page), `open finance é seguro` (bill guide), `jogos de estratégia offline` (offline games page), `área de transferência mac` (Paste comparison),
`converter heic para jpg` (XnConvert comparison).

| Post | App | Primary query | Secondary queries |
|---|---|---|---|
| journal/how-many-steps-a-day-to-aim-for | EarnLock | `quantos passos por dia` | `quantos passos por dia é o ideal`, `quantos passos por dia a oms recomenda`, `quantos passos por dia para não ser sedentário` |
| journal/how-long-to-rest-between-sets | LiftLog | `quanto tempo descansar entre séries` | `quanto tempo descansar entre séries para hipertrofia`, `descanso entre séries para hipertrofia`, `tempo de descanso entre séries na academia` |
| journal/choosing-a-strength-program-you-will-finish | LiftLog | `treino upper lower` | `treino upper lower 4 dias`, `treino ppl`, `treino push pull legs` |
| journal/when-to-deload | GymLogger X | `semana de deload` | `como fazer uma semana de deload`, `semana de deload academia`, `semana de deload musculação` |
| journal/how-to-estimate-your-one-rep-max | GymLogger X | `como calcular 1rm` | `como calcular 1rm na musculação`, `como calcular a repetição máxima 1rm`, `calculadora 1rm supino` |
| journal/progressao-de-carga* | LiftLog | `progressão de carga` | `progressão de carga academia`, `progressão de carga na musculação`, `progressão de carga como fazer` |
| journal/quantas-series-por-musculo-por-semana* | GymLogger X | `quantas séries por músculo por semana` | `quantas series por musculo por semana para hipertrofia`, `quantas series cada musculo por semana`, `quantas series semanais por musculo low volume` |
| journal/quantas-repeticoes-para-hipertrofia* | GymLogger X | `quantas repetições para hipertrofia` | `quantas repetições fazer`, `quantas repetições é ideal para hipertrofia`, `quantas repetições fazer para ganhar massa muscular` |
| journal/divisao-de-treino-abc* | LiftLog | `divisão de treino` | `melhor divisão de treino para 4 dias`, `melhor divisão de treino para 3 dias`, `melhor divisão de treino para hipertrofia` |
| journal/quantas-vezes-treinar-por-semana* | GymLogger X | `quantas vezes treinar por semana` | `quantas vezes treinar por semana para ganhar massa muscular`, `quantas vezes treinar por semana para hipertrofia`, `quantas vezes treinar por semana para emagrecer` |
| journal/aquecimento-antes-do-treino* | GymLogger X | `aquecimento antes do treino` | `aquecimento antes do treino de musculação`, `aquecimento antes do treino de pernas`, `aquecimento antes do treino de costas` |
| journal/dor-muscular-depois-do-treino* | LiftLog | `dor muscular depois do treino` | `dor muscular depois do treino o que fazer`, `dor muscular tardia`, `dor muscular tardia quanto tempo dura` |
| journal/treinar-ate-a-falha* | GymLogger X | `treinar até a falha` | `treinar até a falha é bom`, `treinar até a falha hipertrofia`, `treinar até a falha faz mal` |
| journal/apple-watch-hrv-without-a-baseline | Observa | `hrv baixo` | `hrv baixo o que significa`, `vfc baixa`, `vfc baixa o que fazer` |
| journal/frequencia-cardiaca-em-repouso* | Observa | `frequência cardíaca em repouso` | `frequência cardíaca em repouso ideal`, `batimentos por minuto normal`, `frequência cardíaca em repouso abaixo de 60` |
| journal/frequencia-cardiaca-dormindo* | Observa | `frequência cardíaca dormindo` | `frequência cardíaca dormindo normal`, `frequência cardíaca dormindo adulto`, `frequência cardíaca mínima dormindo` |
| journal/frequencia-respiratoria-normal* | Observa | `frequência respiratória normal` | `frequência respiratória normal adulto`, `frequência respiratória normal por idade`, `frequência respiratória normal idoso` |
| journal/saturacao-de-oxigenio-normal* | Observa | `saturação de oxigênio normal` | `saturação de oxigênio normal em idoso`, `saturação de oxigênio normal em crianças`, `saturação de oxigênio durante o sono` |
| journal/vo2-maximo* | Observa | `vo2 max tabela` | `vo2 máximo`, `vo2 max por idade`, `vo2 max ideal` |
| journal/zonas-de-frequencia-cardiaca* | Observa | `zonas de frequência cardíaca` | `zonas de frequência cardíaca por idade`, `frequência cardíaca máxima`, `zona 2 cardio` |
| journal/sono-profundo* | Observa | `sono profundo` | `sono profundo quantas horas`, `quanto de sono profundo é normal`, `quanto tempo de sono profundo é normal por noite` |
| journal/sono-rem* | Observa | `sono rem` | `o que é sono rem`, `sono rem o que significa`, `sono rem quanto tempo` |
| journal/ciclo-do-sono* | Observa | `ciclo do sono` | `ciclo do sono calcular`, `ciclo do sono dura quanto tempo`, `ciclo do sono para acordar as 6` |
| journal/quantas-horas-de-sono-por-idade* | Observa | `quantas horas de sono por idade` | `quantas horas de sono por dia`, `quantas horas de sono adulto`, `quantas horas de sono criança` |
| journal/trabalhar-a-noite-faz-mal* | AfterShift | `trabalhar de madrugada faz mal` | `trabalhar à noite faz mal`, `trabalhar de madrugada faz mal à saúde`, `trabalhar a noite faz mal pro coração` |
| journal/ciclo-circadiano* | AfterShift | `ciclo circadiano` | `ciclo circadiano do sono como regular`, `ciclo circadiano desregulado sintomas`, `ciclo circadiano para quem trabalha a noite` |
| journal/cafeina-quanto-tempo-dura* | AfterShift | `cafeína quanto tempo dura` | `cafeina quanto tempo dura no corpo`, `cafeina quanto tempo dura o efeito`, `cafeina quanto tempo para fazer efeito` |
| journal/quanto-tempo-deve-durar-um-cochilo* | AfterShift | `cochilo quanto tempo` | `cochilo de quanto tempo faz bem`, `cochilo reparador quanto tempo`, `cochilo da tarde quanto tempo` |
| journal/escala-12x36* | AfterShift | `escala 12x36` | `escala 12x36 quantas horas semanais`, `escala 12x36 tem direito a feriado`, `escala 12x36 intervalo` |
| journal/fim-da-escala-6x1* | AfterShift | `fim da escala 6x1` | `escala 6x1 quando entra em vigor`, `escala 5x2 como funciona`, `fim da escala 6x1 quem fica de fora` |
| journal/turno-de-revezamento* | AfterShift | `turno de revezamento` | `turno ininterrupto de revezamento`, `turno de revezamento clt`, `turno de revezamento 8 horas` |
| journal/adicional-noturno* | AfterShift | `adicional noturno` | `adicional noturno como calcular`, `adicional noturno é quantos por cento`, `adicional noturno é de que horas a que horas` |
| journal/intervalo-entre-jornadas* | AfterShift | `intervalo entre jornadas` | `intervalo entre jornadas clt`, `intervalo entre jornadas 11 horas`, `intervalo interjornada e intrajornada` |
| journal/puppy-and-kitten-vaccination-schedule | Pawza | `vacinas para cachorro filhote` | `vacinas para gatos filhotes`, `calendário de vacinas cachorro filhote`, `primeira vacina cachorro` |
| journal/vermifugo-para-cachorro* | Pawza | `vermífugo para cachorro` | `vermífugo para cachorro filhote`, `vermífugo para cachorro adulto`, `vermífugo cachorro de quanto em quanto tempo` |
| journal/vermifugo-para-gato* | Pawza | `vermífugo para gato` | `vermífugo para gato filhote`, `vermífugo para gatos filhotes quando dar`, `vermífugo para gatos de quanto em quanto tempo` |
| journal/pulgas-e-carrapatos* | Pawza | `pulgas e carrapatos` | `como tirar carrapato do cachorro`, `como tirar carrapato do cachorro sem pinça`, `como acabar com pulgas em casa` |
| journal/doenca-do-carrapato* | Pawza | `doença do carrapato` | `doença do carrapato em cachorro`, `doença do carrapato em cachorro sintomas`, `doença do carrapato em cachorro tem cura` |
| journal/leishmaniose-canina* | Pawza | `leishmaniose canina` | `leishmaniose canina sintomas`, `leishmaniose canina tem cura`, `leishmaniose visceral canina` |
| journal/vacina-antirrabica* | Pawza | `vacina antirrábica` | `vacina antirrábica cachorro`, `vacina antirrábica gato`, `vacina raiva gratuita` |
| journal/vacina-v8-ou-v10* | Pawza | `vacina v8 ou v10` | `diferença entre vacina v8 e v10`, `vacina v10 para que serve`, `vacina v8 para que serve` |
| journal/vacina-v3-v4-v5-gato* | Pawza | `vacina v4 gato` | `vacina v5 gato`, `vacina v3 v4 v5 gato`, `vacina v4 gato para que serve` |
| journal/viajar-com-cachorro* | Pawza | `viajar com cachorro de avião` | `viajar com cachorro de carro`, `viajar com cachorro de ônibus`, `documentos para viajar com cachorro` |
| journal/passaporte-pet* | Pawza | `passaporte pet` | `passaporte pet brasileiro`, `passaporte pet europa`, `passaporte pet união europeia` |
| journal/sinpatinhas-rg-animal* | Pawza | `sinpatinhas` | `sinpatinhas rg animal`, `rg animal`, `rg do pet` |
| journal/feriados-2027* | Soon. | `feriados 2027` | `feriados prolongados 2027`, `feriados nacionais 2027`, `calendário de feriados 2027` |
| journal/carnaval-2027* | Soon. | `carnaval 2027` | `quando é o carnaval 2027`, `carnaval 2027 é feriado`, `quantos dias faltam para o carnaval` |
| journal/quantos-dias-faltam-para-o-natal* | Soon. | `quantos dias faltam para o natal` | `quantos dias faltam para o natal de 2027`, `quantos dias faltam para o natal e ano novo`, `quantas semanas faltam para o natal` |
| journal/how-often-to-change-sheets-and-air-filters | Whileback | `de quanto em quanto tempo trocar lençol` | `quantas vezes trocar roupa de cama`, `quantas vezes lavar a toalha de banho`, `de quanto em quanto tempo trocar escova de dente` |
| journal/cronograma-de-limpeza-da-casa* | Whileback | `cronograma de limpeza da casa` | `cronograma de limpeza semanal`, `cronograma de limpeza para quem trabalha fora`, `cronograma de limpeza mensal` |
| journal/sofa-passa-na-porta* | Does It Fit? | `sofá passa na porta` | `sofá retrátil passa na porta de 80 cm`, `sofá retrátil passa na porta de 70 cm`, `sofá não passa na porta o que fazer` |
| journal/como-medir-com-o-iphone* | Does It Fit? | `como medir com iphone` | `app medida iphone`, `como medir parede com iphone`, `como medir tamanho com iphone` |
| journal/medidas-de-colchao-e-cama* | Does It Fit? | `medida de colchão` | `tamanho de cama`, `medida de colchão casal`, `medidas de colchão queen` |
| journal/tamanho-de-tv-em-cm* | Does It Fit? | `tamanho tv 50 polegadas em cm` | `tamanho de tv em cm`, `tv 55 polegadas em cm`, `tv 65 polegadas largura` |
| journal/find-every-recurring-charge | AllPaid | `como cancelar assinaturas` | `como cancelar assinaturas no google play`, `como cancelar assinaturas no cartão de crédito`, `como cancelar assinaturas no nubank` |
| journal/how-to-organize-bills-each-month | AllPaid | `como organizar contas a pagar` | `como organizar as contas do mês`, `como organizar as contas do mês no caderno`, `como organizar minhas contas do mês` |
| journal/cobranca-apple-com-bill* | AllPaid | `cobrança apple.com/bill` | `apple com bill o que é`, `apple com bill o que é na fatura`, `cobrança apple com bill como cancelar` |
| journal/pix-automatico* | AllPaid | `pix automático` | `pix automático o que é`, `pix automático como funciona`, `pix automático como cancelar` |
| journal/cancelar-debito-automatico* | AllPaid | `como cancelar débito automático` | `cancelar débito automático itaú`, `cancelar débito automático nubank`, `como cancelar débito automático no banco do brasil` |
| journal/boleto-vencido* | AllPaid | `boleto vencido` | `boleto vencido como pagar`, `boleto vencido pode ser pago em qualquer banco`, `boleto vencido suja nome` |
| journal/o-que-e-dda* | AllPaid | `o que é dda` | `o que é dda boleto`, `o que é dda do banco`, `dda débito direto autorizado` |
| journal/open-finance-e-seguro* | AllPaid | `open finance é seguro` | `open finance o que é`, `open finance vale a pena`, `open finance como cancelar` |
| journal/ipva-2027* | AllPaid | `ipva 2027` | `calendário ipva 2027`, `ipva 2027 sp`, `ipva 2027 desconto` |
| journal/how-much-to-tip-in-the-us | RightSplit | `gorjeta nos estados unidos` | `quanto dar de gorjeta nos estados unidos`, `gorjeta nos estados unidos é obrigatório`, `porcentagem de gorjeta nos estados unidos` |
| journal/taxa-de-servico-10-por-cento* | RightSplit | `taxa de serviço 10% é obrigatória` | `10% do garçom é obrigatório`, `é obrigatório pagar 10% de taxa de serviço`, `gorjeta no brasil` |
| journal/what-an-iphone-app-can-actually-block | EarnLock | `bloquear aplicativos iphone` | `como bloquear app no iphone`, `como bloquear app no iphone com senha`, `bloquear aplicativos por horario iphone` |
| journal/10-mil-passos-quantos-km* | EarnLock | `10 mil passos quantos km` | `quantos passos tem 1 km`, `quantos metros são 10 mil passos`, `10 mil passos em quanto tempo` |
| journal/nomofobia* | EarnLock | `nomofobia` | `nomofobia o que é`, `nomofobia sintomas`, `nomofobia é uma doença` |
| journal/tempo-de-tela-por-idade* | EarnLock | `tempo de tela por idade` | `tempo de tela por idade oms`, `tempo de tela por idade sbp`, `tempo de tela por idade adulto` |
| journal/senha-do-tempo-de-uso-iphone* | EarnLock | `senha tempo de uso iphone` | `esqueci a senha do tempo de uso iphone`, `redefinir senha tempo de uso iphone`, `esqueci a senha do tempo de uso e agora` |
| journal/como-fazer-lista-de-tarefas* | Taskful Day | `como fazer lista de tarefas` | `como fazer uma lista de tarefas`, `como priorizar tarefas`, `como fazer lista de tarefas no iphone` |
| journal/matriz-de-eisenhower* | Taskful Day | `matriz de eisenhower` | `matriz de eisenhower exemplo`, `matriz de eisenhower como usar`, `matriz de eisenhower quem criou` |
| journal/21-dias-para-criar-um-habito* | Taskful Day | `21 dias para criar um hábito` | `quantos dias para criar um hábito`, `quanto tempo para criar um hábito`, `como criar um hábito` |
| journal/compress-a-video-for-email | MediaKit | `comprimir vídeo para email` | `comprimir video para enviar email`, `comprimir video para email gratis`, `comprimir video iphone para enviar por email` |
| journal/comprimir-video-para-whatsapp* | MediaKit | `comprimir vídeo para whatsapp` | `comprimir video para whatsapp sem perder qualidade`, `comprimir vídeo para whatsapp online grátis`, `limite de tamanho vídeo whatsapp` |
| journal/converter-mkv-para-mp4* | MediaKit | `converter mkv para mp4` | `converter mkv para mp4 sem perder qualidade`, `converter mkv para mp4 arquivo grande`, `converter mkv para mp4 online grátis` |
| journal/converter-mov-para-mp4* | MediaKit | `converter mov para mp4` | `converter mov para mp4 no iphone`, `converter mov para mp4 sem perder qualidade`, `converter mov para mp4 gratuito` |
| journal/converter-heic-para-jpg* | MediaKit | `converter heic para jpg` | `heic para jpg iphone`, `converter heic para jpg no windows`, `converter heic para jpg grátis` |
| journal/extrair-audio-de-video* | MediaKit | `extrair áudio de vídeo` | `extrair audio de video iphone`, `extrair áudio de vídeo para mp3`, `extrair áudio de vídeo grátis` |
| journal/juntar-pdf-iphone-e-mac* | MediaKit | `juntar pdf iphone` | `juntar pdf mac`, `como juntar pdf no iphone grátis`, `juntar fotos em pdf iphone` |
| journal/diminuir-tamanho-do-pdf* | MediaKit | `diminuir tamanho pdf` | `diminuir tamanho pdf iphone`, `diminuir tamanho pdf no mac`, `diminuir tamanho pdf para 1mb` |
| journal/abrir-arquivo-rar* | MediaKit | `abrir arquivo rar` | `abrir arquivo rar no mac`, `abrir arquivo rar no iphone`, `abrir arquivo rar com senha` |
| journal/transformar-foto-em-pdf-iphone* | MediaKit | `transformar foto em pdf iphone` | `converter foto em pdf iphone`, `jpg para pdf iphone`, `como alterar jpg para pdf no iphone` |
| journal/iphone-clipboard-history | Clippet | `onde fica a área de transferência do iphone` | `área de transferência iphone onde fica`, `como ver histórico da área de transferência iphone`, `onde fica o histórico de copiar e colar no iphone` |
| journal/mac-clipboard-history | Clippet | `área de transferência mac` | `área de transferência mac atalho`, `acessar área de transferência mac`, `limpar área de transferência mac` |
| journal/copiar-no-iphone-e-colar-no-mac* | Clippet | `copiar no iphone e colar no mac` | `copiar no iphone e colar no mac não funciona`, `copiar no iphone e colar no mac parou de funcionar`, `copiar texto no iphone e colar no mac` |
| journal/fullscreen-web-video-on-iphone | OneHander | `pip iphone` | `pip iphone youtube`, `pip iphone netflix`, `pip iphone não funciona` |
| journal/puzzle-games-without-ads-or-lives | Millrace | `jogos sem anúncios` | `jogos sem anúncios grátis`, `jogos sem anúncios app store`, `jogos sem anúncios para celular` |
| journal/offline-strategy-games-iphone-no-ads | Sabres & Rails | `jogos de estratégia offline` | `jogos de estratégia offline para ios`, `melhores jogos de estratégia offline`, `jogos de estratégia por turnos` |
| journal/30-chess-mistake-motifs | Chessful | `táticas de xadrez` | `garfo xadrez`, `cravada xadrez`, `táticas de xadrez para iniciantes` |
| journal/regras-do-xadrez* | Chessful | `regras do xadrez` | `como jogar xadrez`, `movimento das peças de xadrez`, `como jogar xadrez para iniciantes` |
| journal/roque-e-en-passant* | Chessful | `roque xadrez` | `regras do roque no xadrez`, `roque grande e pequeno`, `como fazer roque no xadrez` |
| journal/xeque-pastor* | Chessful | `xeque pastor` | `xeque mate pastor passo a passo`, `como fazer xeque pastor`, `como se defender do xeque pastor` |
| journal/aberturas-de-xadrez* | Chessful | `aberturas de xadrez` | `aberturas de xadrez para iniciantes`, `aberturas de xadrez brancas`, `aberturas de xadrez pretas` |
| journal/empate-no-xadrez-e-afogamento* | Chessful | `afogamento xadrez` | `afogamento no xadrez quem ganha`, `afogamento no xadrez como evitar`, `afogamento no xadrez o que significa` |
| journal/notacao-do-xadrez* | Chessful | `notação do xadrez` | `notação algébrica do xadrez`, `notação algébrica do xadrez em inglês`, `notação xadrez inglês` |

## Screenshots

pt-BR sets are already in the repo for 23 apps. MediaKit, Mockly and OneHander show the English set.

## Tells to cut in Brazilian Portuguese (TRANSLATION.md 8.2, plus what reviews find)

Stock phrasing: «No mundo acelerado de hoje», «Na era digital», «Vamos mergulhar», «É importante ressaltar que», «Vale
ressaltar», «desempenha um papel crucial», «não apenas … mas também», «Em suma», «Em resumo», «Seja você … ou …»,
«descubra como», «leve seu … para o próximo nível», «potencialize», «otimize sua rotina», «solução completa»,
«experiência fluida», «sem complicações», «de forma eficiente», «na palma da mão», «diga adeus a», «robusto».
Translationese: gerundismo; trailing gerunds copied from English -ing («permitindo que», «garantindo»); «fazer sentido»
overuse; «através de» for "by / with" («por», «com»); «realizar» for «fazer»; «possuir» for «ter»; «o mesmo» as a pronoun;
«aplicação» for app; any European form from the list above.
Found in the interface-strings review (2026-12-23): «se compara» without an object («se sai na comparação»); «tratado por»
for "handled by" («quem cuida é»); «Obter suporte» («pedir ajuda»); «desbloqueio vitalício» («acesso vitalício»);
«economia dos dados» for the data trade (reads as data saver: «mercado de dados pessoais»); «na íntegra» for "verbatim"
(«palavra por palavra»); object clitics before a verb at a sentence start («O recria», «A rastreia»); «o URL» («a URL»).

From the home, hub, OneHander and Mockly review (2026-12-23): «estúdio Apple» (sounds like Apple's own studio: «estúdio
independente de apps Apple»); «exige» for "asks you to" («pede»); «num relance» («de uma olhada só», «rapidamente»); «os usa»
(clitic: repeat the noun); «passar para a frente» for carry forward; «Toque em reproduzir» («Dê play»); «faz capturas» for an app
that designs screenshots («cria screenshots»); a local detail the English lacks («no ônibus»); «comparações» («comparativos», as in
the navigation).

From the about, support and lifestyle app reviews (2026-12-23): «projeta, programa e dá suporte a» (mixed verb
government: «cuida do design, do código…»); «Envie erros»; «Privacidade como padrão» («por padrão»); «pagos já na hora
de baixar» («que você compra antes de baixar»); «o em inglês» without a noun; «Dê a um momento uma data»; «até você
chegar lá»; «modelo» for template (reads as AI model); «cartão de memória» for a memories card; «quando a introdução
termina» for first-run setup; «da manhã toda» for "every morning"; support descriptions promising topics the page
doesn't show.
From the money and developer app reviews: «cadastrar» for adding items (reads as opening an account); «à vista» for
"in sight" (paid in full); «reembolsos ficam com a Apple» (Apple keeps the money); «janela de um ano»; «Você mesmo»
(gendered); «rastreador» for a payment tracker («acompanhamento de pagamentos»); «gravação» for a write to App Store
Connect («envio de alterações»); «Você» opening every list item; clock times «9h», not «9:00».
From the health and fitness reviews: «analytics» («ferramentas de análise»); «você nunca cria uma conta»; «apps para
Apple» («para iPhone, iPad…»); «levantamento» for "lift" («exercício», «carga»); «séries difíceis» for hard sets
(«séries efetivas»); «coração se recuperar» («frequência cardíaca»); hedges in health lines hardened («com segurança»
for "the literature allows").
From the board-game and transparency reviews: «localizações» for localizations («versões de idioma»); «partidas ao
vivo» for in-app games; «você recebe o que jogou»; «executa a linha»; «É isto que acontece»; «não declara
rastreamento» for "declares no tracking" («declara que não há»); «Nenhuma própria»; «si mesmo» (gendered); «ficar por
conta de / por conta da Apple» (reads as "Apple pays": «a Apple cuida de»); chess moves with the Portuguese letters R, D, T, B, C (the app itself shows piece symbols).
From the utility app reviews: «à vista» near prices (cash payment); «lado a lado» for "per side" («lado por lado»);
«Quem…» items under a heading that ends in «se…» («Você…»); «contatar» a site; «começando com {TRIAL}»; «mede a
chave».
From the puzzle and AI-file review: «turbinadores» for boosters (doubtful); «quedas» for "drops" on a map («barrancos»); a possessive before a
token that prints a price («compra do {P_IAP…}»: «compra de»); reasons in llms.txt that don't name their app.
From the Tier 2 reviews (2026-12-23): «sem cobrança de sequências» for "no streak pressure" (reads as free of charge: «sem a pressão de manter
a sequência»); «Some o Observa» as "add" (reads as disappear: «Acrescente»); «levar adiante» for "carry forward" («passa para hoje»); «usar a
fundo» («explorar a fundo»); «pede conta» («exige cadastro»); «apps privados»; «frequência cardíaca de repouso» («em repouso», Apple Brazil);
«se paga uma vez só» (reads as pays for itself); «registro de treino» for the app («app de treino», «diário de treino»); «A conta» for "the math"
(«Na ponta do lápis»); «conta de servidor»; «em solitário» (Spanish); «currículo assinado» (subscribed); «associação paga» for membership;
«a parte funda da piscina», «A versão curta»; «quebra-cabeças de imagem» (jigsaw); «grátis por inteiro»; «contas a pagar à mão»;
`{PLATFORMS}` in the middle of a sentence (prints iOS, iPadOS: put it in brackets); «o que há a receber» («o que você tem a receber»); «A página
registra» with the page as the subject of what the app does. «ser lembrado» (gendered); «Fechar o app» for blocking one. English "streak", "roster" and "membership" are the words to watch.
From the Tier 3 reviews (2026-12-23). chess: «currículo» for curriculum (reads as CV: «programa de estudos»); «grandes mestres com nome»;
«treina cursos»; «ler tudo bem»; «vai além no retorno»; «compra universal» («uma só compra»). habits: «só passa para hoje na próxima vez»
(reads as "only when"); «responde a correntes / à gamificação» («se motiva com»); «como eu atravesso o meu dia»; «manter vivo» for keep
alive; «o deixa de fora»; «passa adiante» alone in table cells; «sequência» beside the app name Streaks («dias seguidos»). planners:
«sequência recorde» (app: «Melhor sequência»); «ligar calendários», «temporizador» (Structured's European listing: «conectar», «timer»);
«dia perdido» for missed day; «se compara ao» in price questions; «em torno dele». screen time: «Baseado em movimento», «Bloqueio por
movimento» (reads as movement causing the block); «é privado?» about an app («coleta meus dados?»); «construído / pensado em torno de»;
«coloca uma respiração antes de abrir»; «caem quando o prazo termina». money: «saldos que continuam»; «fazem trabalhos diferentes»; «gira em
torno de»; «só lembra das contas» («avisa antes»); «mensagem com o seu valor» (whose?); «Exige conta» on AllPaid pages (reads as a bill:
«exige cadastro»); «ser avisado» (gendered); «uma conta só» in titles (bank account). strength: «atrás de uma conta» («com conta
obrigatória»); «baseado em conta» («funciona com conta»); «usa os amigos»; «por conta própria» beside «conta» («treina solo»); «semanas de
descarga» for a load reset; «Selo da App Store» («Rótulo de privacidade»). observa: «orientação na nuvem» («coach na nuvem»); «o WHOOP
vende…» (a device that sells); «coração do Apple Watch»; «entrega» for gives; «nomeia»; «vestíveis» («wearables»). files: «tarefas
utilitárias» («práticas»); «editor profundo» («completo»); «companheiro» («complemento»); «arquivar» for "file" («guardar»); «clipe»
(«vídeo»); «links» for cloud connections («conexão»); «Quem deve escolher X ou Y?» («X ou Y: qual escolher?»). recovery: «leitura matinal
feita de propósito» («medição pela manhã»); «marca marcos» («sinaliza»); «pesa sono, VFC» («considera»); «monitor» for a tracker
(«dispositivo»); list items starting with a bare «Quer…». clipboard: «mínima» for minimal («minimalista»); «sem marca» for unmarked;
«grátis, mostrando…»; «vive de»; «os dois caminhos» for two ways to buy. converters: «ou de valor maior»; «Conversão principal» («básica»);
«{preço} uma vez» («em pagamento único»); «conversão única» («avulsa»); «ao lado de» for "next to"; «o adoram»; hub cards that don't name
our app; «Alcance» for Scope («O que cobre»). wiki/dev: «App App Store Connect» («app da Apple»); «Espere que os dois sejam diferentes»;
«alternados pelo ajuste»; «comparar à mão»; «Segurança» for Safety («proteção contra erros»); «redesenha com IA». web video: «teclas» for
on-screen buttons («botões»); «layout para canhotos» («para a mão esquerda»); «soma uma linha do tempo» for adds; «ganha com folga»;
«off-line / on-line». strategy: «você mesmo luta» (gendered); «Dados do RISK» (reads as dice); «o modo Estratégia joga a guerra» («permite
jogar»); «são downloads grátis» («grátis para baixar»); «compras no app» («dentro do app»); «multijogador» («multiplayer»); «como eles se
comparam?». whileback/pets: «parar um hábito» («largar»); «comece o Whileback» («comece a usar»); «etapas» for milestones («marcos»); «faz o
mesmo trabalho»; «você mesmo zera». puzzles: «bônus» for boosters («boosters»); «ao vivo» for events; «tombo», «junção»; «dá um limite»
(«traz»). Every group: store averages rounded twice (4,7459 is 4,7, not 4,8).
From the Tier 4 reviews (2026-12-23), by topic:
- money: «notas de crédito» for a score («pontuação de crédito»); «somar» for successive discounts («acumular»)
- money: «cadastrar» for adding a bill; «ser avisado» (gendered)
- home: «toalhinha de rosto» for washcloth; «cobranças» for streak pressure; «névoa» for blur; raw ___ in Markdown (renders as italics: escape it)
- vaccines: «validade» for how long a vaccine lasts (reads as expiry date); «vale a partir dos 3 meses» («é dada»); «gatil» for boarding («hotel para gatos»)
- pets: «A consequência prática é simples:»; «as fontes divergem»
- files: vague buttons («o botão ao lado do nome»: use Apple's name); «tecla Controle» («Control»); steps without the iOS version
- labour law: «com folga» (comfortably) beside «folga» (day off); «dado pela metade» for partial
- chess: «conferem com a base» (report voice); «qualquer guia» linked to one page; «prende o cavalo à dama» («crava»)
- chess: unattributed «os que mais…», «as mais jogadas»; «Há três…» when a source only picks three
- files: «no Pré-Visualização» («na» / «no app Pré-Visualização»); «O que liga»; «feito em torno dessas regras»
- bills: «alisar»; «colchão»; «calendário torto»; «saem da tabela»; «um doze avos das vezes»; «projete para a frente»; «cadastrar» for bills
- files: «entrega» for "gives"; «orçamento» for bitrate budget
- vitals: «limite anaeróbico» («limiar anaeróbico»); citing a study for a WHO number; a hospital test's indications presented as home use
- sleep: «não levanta preocupação de segurança»; «menos 45 minutos de sono»
- money: «n.º» («nº»); «taxa da gorjeta» («porcentagem»); «sobre» for adding one percentage to another
- screen time: «com as contas à vista»; «A conta leva» for a duration; «projeto» for design; «no ciclo» for "in the loop"; «dá sempre para» (European order: «sempre dá para»)
- screen time: «o CID-11» («a CID-11», Ministério da Saúde); «está longe de ser» for "is not"; «não mede o tempo de tela de outra pessoa» (implies the app measures yours)
- planning: «cobrança» for streak pressure; «pesa» for importante; «média» for a median
- pets: «outra doença transmitida por um inseto» after ticks (ticks aren't insects); bare «A eutanásia» or «Pega em humanos?» as an H2
- web video and games: «Privacidade do app» (Apple: «do App»); «modo Avião» («Modo Avião»); «ao vivo» for in-game; «de uma olhada»
- dates: «deste ano» and «faltam» counted from the writing date; «não conheceu a ação» («da ação»); «Ano Novo» («Ano-Novo»)
- measuring: «zerar» the level (Apple: «redefinir»); «moldura branca» (Apple: «caixa branca»); «ícone da lista» for a named button
- strength: «some uma série» (reads as disappear: «acrescente»); «parado» (gendered); «a 1RM» («o 1RM»); «dupla progressão» only as LiftLog's label («progressão dupla» in prose)
- health: «canto errado da internet»; «treina resistência» for endurance; «acordado», «sentado» to the reader (gendered); «mediu pelo relógio» (reads as the watch)
- strength: «mais ou menos vezes» (reads as "roughly"); «piso» for a recommended minimum; «de sobra» for RIR («em reserva»)
- strength: «rastrear o número até»; «predefinições» (EarnLock: «opções prontas»); «deixa você de fora»; «parte proposital»; «estudos reunidos» («meta-análises»); «os dois retratos»; «repetições boas»
- pets: «até ao» (European: «até o»); «acabar na casa»; «coriza» for a cat's nasal discharge («secreção nasal»)
- sleep: «são a nossa conta» («calculamos»); «para menores» for children; «sonolento» to the reader (gendered); «amígdala» alone («amígdala cerebral»); «Às 0h» («À 0h»); «dormir pouco antes de» (ambiguous)
- strength: «valor de face»; «número honesto»; «âncora»; «levantamentos» for lifts («exercícios», «cargas»); «estar moído» / «você está ótimo» (gendered); «repetições de reserva» («em reserva»); «levantamento de potência» alone («powerlifting»)

Privacy pages: the binding term list is `_i18n/pt-br-privacy-terms.md`.

## For a native reader

- «Apps tranquilos» for "calm apps"; «A folha» as the breadcrumb for the stamp sheet.
- «Código QR» or «QR Code» (both are used in Brazil; the site writes «Código QR»).
- «Para treinadores» or «Para personal trainers» (footer link for coaches).
- «folha de selos» in the home lede; «um deslize por vez» (OneHander, WanderWiki); the question-style H1 on the apps hub.
- Tier 2: «explora a fundo o app Saúde» (power user); «sem a pressão de manter a sequência»; the workout guide's H1; «na 12x36» without
  «escala»; «skins opcionais»; «sem valer ranking»; «uma parte gratuita de verdade».
- Tier 3: «registro da última vez»; «nível de necessidade de cada tarefa»; «leva o crédito»; «patentes» (ranks); «fichas» (RISK tokens); «Pass
  & Play»; «ciclo 4X»; «jogos tipo War» as a query; «modo Leitor»; «timer para dormir»; «entitlements» in English; «receita mensal rastreada»;
  «vs» in the Wikiwand title; «quando bate o tédio»; «cada passagem» (encoder pass); «Só o veredito não basta»; «encorajador, com foco em
  evitar o esgotamento»; «lançador de apps» or «launcher»; «pilhas (stacks)»; «versão grátis que não expira»; «treina solo»; «deload» beside
  «descarga»; «O deload automático cuida das estagnações»; «strain» left in English; «Tem que pagar mensalidade no Oura Ring?»; «Padrões
  ranqueados»; «path traversal»; «Só o básico»; «encerra o assunto»; «joga a favor dele»; «contas avulsas»; «deixou o foco mais gostoso»
  (Forest); «põe outra chave na fechadura» (Opal); «Forest app» / «Jomo app» word order; «simples e estiloso»; «as tarefas passam para hoje»;
  «corrente de hábitos»; «O embalo vem das sequências»; «alternativa mais tranquila»; «O que você tira de cada erro»; «vitórias
  desperdiçadas»; «a versão do Chessis é madura»; «patentes», «boosters», «raciocinar um nível até o fim» (puzzles).
- Tier 4: «corta o acesso a dados novos»; «perde o acordo»; «piso para esse máximo»; «declaração de anuência»; «paninhos usados para lavar o rosto e o corpo»; «ronda de água parada»; «uso severo»; «inchaço na cara» or «no focinho»; «moleza»; «chancela»; «tosa inu»; «até em MP3» (title); «Com senha, muda o app»; «cobre a noite inteira»; «Sistema London (Londres)»; «a Dragão»; «reivindicar» beside «reclamação» (both CBX); «lance especulativo» for !?; «xeque pastor» (searched) against «mate pastor» (Chess.com); «espeto» against «raio X» (Lichess pt-BR); «Pergunta a cada vez / Bloqueio / Autorização» as table labels; «vale» for the mid-month advance; «dia de pagar»; «trilha» (VLC) beside «faixa»; «Quem se vira bem com o Terminal»; «tem mais fôlego»; «o quinto mais baixo» (quintile); «Opas» or «OPAS»; «grogue»; «pegar no sono»; «se der»; «casos mais chatos»; «fast casual»; «só um atrito»; «desenho de um bloqueador»; «a vontade aperta»; «nos momentos parados»; «põe o teto em 1 h»; «toque fantasma»; «picotar o resto do dia»; «se dá preguiça de escrever de novo»; «O passo 2 é o que mais destrava»; «tem que ser sacrificado» (FAQ, real query) beside «eutanásia» in the body; «vira portadora»; «os grátis ganham dinheiro» (H1); «premia a espera mais do que o raciocínio»; «janela pequena» for the PIP window; «feriadão» in body text; «rendem quatro dias»; «tombado sobre o encosto»; «passa raspando»; «quina» for a sofa's edge; «régua de parede»; «esforço arrastado» (grinder); «série efetiva»; «erre para o lado mais leve»; «Nem isso serve de régua»; «saúde parassimpática perfeita para a idade»; «Treino low volume»; «usou outra régua»; the MEV/MAV/MRV glosses; «razoavelmente ativo» (somewhat active); «toques de calcanhar» (heel digs); «caprichar no aquecimento»; «gato caseiro»; «malpassada» or «malcozida»; «bolinhas na pele»; «moleza» for grogginess; «trechos» for 30-second epochs; «A idade pesa bastante»; «corpo moído»; «Calculadora de 1RM em tabela»; «bloco de pico».
