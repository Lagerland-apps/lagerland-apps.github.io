# Keyword research: Portuguese (Brazil), Tier 1

Part of the language sheet `_i18n/pt-br.md`. Never published. 2026-12-23. Sources: G Google suggest (hl=pt-BR, gl=br), B Bing
(mkt=pt-BR), A App Store hints (storefront 143503), S iTunes Search (country=br). No search volumes; Search Console for Brazil
not read. The keyword table in `_i18n/pt-br.md` holds the final primaries and overrides this file.

# Part 1: studio pages, aftershift to goful

## Method
`kw.py`, five runs (about 200 seeds): G = Google suggest (hl=pt-BR, gl=br), B = Bing, A = App Store hints (Brazil), S = iTunes Search top apps with rating counts (competitors and title vocabulary only). Raw output: `kw1-studio.tsv`, `kw1-a.tsv` to `kw1-d.tsv` in this folder. No errors. A returned nothing for most long phrases. No volumes, no "People also ask", no Search Console. "Strength" is my judgment from suggestion depth and intent fit, not a measured number. G often returns forms without accents; write the accented form in copy. FAQ questions below are as returned (accents added), except where marked (seed), which means no source expanded it: do not count it as demand.

Listing keyword fields (`store/asc-pt-br.md`) were added as seeds.

## Home `/pt-br/`
- **Primary:** `apps sem anúncios` (G). Weak: the suffixes are about music, anime and piano apps.
- **Secondary:** `aplicativos úteis para o dia a dia` (G, B); `apps para apple watch` (G, B); `apps para mac` (G, B).
- **Not usable:** `apps sem cadastro` (dating, streaming, casino intent); `apps sem rastreamento` (nothing); `apps que respeitam a privacidade` (nothing); `apps de studio` (music and study apps).
- **FAQ:** `o que é rastreamento de apps` (seed); `como saber se um app é seguro` (leave to Transparency).
- **Competitors:** none for this intent; S shows offline games and Spotify.
- **Notes:** The brand (G `lagerland apps`) carries the page. Title hint: "Apps para iPhone e Mac sem anúncios".

## Apps hub `/pt-br/apps/`
- **Primary:** `melhores apps para iphone` (G, B). Medium: deep demand (year and model tails), but listicle intent.
- **Secondary:** `apps úteis iphone` (G); `aplicativos para iphone` (G, B, A); `melhores apps para apple watch` (G, B).
- **Not usable:** the free film, music and IPTV tails of `aplicativos para iphone`; `... duo` tails.
- **FAQ:** `aplicativos úteis para o dia a dia`; `melhores apps para macbook`; `apps gratuitos para apple watch` (say which parts are free).
- **Competitors:** none direct (listicles).
- **Notes:** "apps" in the title; "aplicativos" once in the intro or H1.

## About `/pt-br/lagerland-apps/`
- **Primary:** `desenvolvedor independente` (G). Weak; the page is really a brand page.
- **Secondary:** `apps indie` (G, mostly English tails).
- **Not usable:** `desenvolvedor de aplicativos` (career: salary, course, Android); `estúdio de apps` (study and music apps); `quem criou o app` (other brands).
- **FAQ (seed):** `quem faz os apps da Lagerland`; `o app é feito por uma pessoa`.
- **Competitors:** none.
- **Notes:** No listing words to match.

## Support `/pt-br/support/`
- **Primary:** `como cancelar assinatura no iphone` (G, B). Strong demand; Apple's own pages will outrank us.
- **Secondary:** `como pedir reembolso app store` (G, B); `como ver assinaturas no iphone` (G, B); `apple.com/bill o que é` (G, B).
- **Not usable:** `como restaurar compras` (Toca Life, Play Store; keep only as a support FAQ, `restaurar compras iphone` is a G echo); Play Store tails; Globoplay and other brand tails.
- **FAQ:** `como cancelar assinatura no ipad`; `como cancelar assinatura no mac`; `como pedir reembolso assinatura app store`; `como ver assinaturas ativas no iphone`; `apple com bill o que é na fatura`; `como restaurar compras no iphone`; `não consigo cancelar assinatura app store`.
- **Competitors:** Apple Support (web), app "Suporte da Apple" (S).
- **Notes:** "assinatura", never "subscrição".

## Transparency `/pt-br/transparency/`
- **Primary:** `como saber se um app é seguro` (G, B). Weak to medium: partly Android intent. Answer it for our apps only.
- **Secondary:** `relatório de privacidade dos apps iphone` (G; an iOS feature, explain it); `rastreamento de apps iphone` (G); `o que é sdk` (G, B).
- **Not usable:** `app de rastreamento` and `rastreador de celular` (spying on phones); `privacidade iphone` (screen protectors); `apps que coletam dados` (data-collection tools); `manifesto de privacidade apple` (nothing).
- **FAQ:** `como saber se um app é seguro`; `o que é sdk`; `o que é sdk em programação`; `o que é rastreamento de apps` (seed); `quais dados os apps coletam` (seed).
- **Competitors:** none in the store.
- **Notes:** Use Apple's labels «Dados não coletados» and the glossary wording for the tracking setting.

## AfterShift
- **Primary:** `como dormir de dia quem trabalha à noite` (G). Medium: exact intent, thin expansion.
- **Secondary:** `app escala 12x36` (G); `trabalho noturno e sono` (G); `app escala de plantão` (G, B; personal roster only); `monitor de sono` (G, B, A; broad).
- **Not usable:** `escala 12x36` alone (labor law: holidays, overtime, 6x1); `plantões` (hospital job boards, pay); `monitor de sono bebê/Garmin`; `cochilo` (word meaning); `soneca` (babies).
- **FAQ:** `como dormir bem trabalhando à noite`; `como dormir bem de dia quem trabalha à noite`; `escala 12x36 calendário`; `quanto tempo dura uma soneca ideal`; `cafeína quantas horas antes de dormir`; `o que é débito de sono`.
- **Competitors:** Plantãozinho (33.794), Pega Plantão (11.067), Rosta (5.250) are roster apps; Remly (7.778), ShutEye (29.141), Sleep Cycle (6.909) sleep; Flipside, ShiftRest (0) direct.
- **Notes:** Listing words (plantão, noturno, 12x36, enfermagem) match how people talk. "Escala de turnos" is weaker than "plantão" and "12x36". Do not promise sharing rosters or shift pay. 6x1 has no sleep demand.

## AllPaid
- **Primary:** `lembrete de contas a pagar` (G, B, A). Strong.
- **Secondary:** `app para controlar contas a pagar` (G); `controle de contas` (G, B, A); `app para lembrar de pagar contas` (G); `lembrete de vencimento` (G, B).
- **Not usable:** `contas a pagar e receber` (business accounting); `... excel`, `para pc`; `boleto vencimento sábado` (banking rules); `gerar boleto`; `fatura do cartão` (card issuers); `app de assinaturas` (e-signature apps).
- **FAQ:** `como organizar contas a pagar`; `como não esquecer de pagar as contas`; `como saber quais assinaturas estou pagando` (answer honestly: AllPaid does not detect them); `lembrete de contas a pagar iphone`; `aplicativo de controle de contas de casa`.
- **Competitors:** Mobills (171.214), MoneyNote (22.407), Minhas Economias (58.760), Lembrete de Contas a Pagar (48), Billo (30).
- **Notes:** Title "Controle de Contas" matches. "boleto" and "vencimento" are natural in body copy. No bank sync, no payment of boletos.

## AppMeta
- **Primary:** `app store connect mac` (G, B). Medium.
- **Secondary:** `app store connect api` (G, B); `aso app store` (B); `app store connect mcp` only if the page's facts support it (they are Pulse facts; skip otherwise).
- **Not usable:** `mac app store cannot connect` (error); `aso o que é` (Brazilian occupational health exam); `como publicar app na play store`; `palavras-chave app store` (no suggestions).
- **FAQ:** `o que é app store connect` (seed; G returns `o app store connect`); `como publicar app na app store`; `app store connect api key`; `app store connect criar conta`; `aso app store optimization`.
- **Competitors:** App Store Connect (2.083), Helm, AppDesk, AppDab (A).
- **Notes:** Listing's "ASO, palavras-chave e tradução" is how the store's niche titles read, but has almost no suggest demand. Keep the English term ASO and never put it first.

## AppMeta Pulse
- **Primary:** `app store connect iphone` (G, B). Weak to medium: part of the tails are connection errors.
- **Secondary:** `app store connect dashboard` (G, B); `o que é mrr` (G, B); `mrr app` (G, B; noisy).
- **Not usable:** `relatório de vendas` (Shopee, retail); `vendas de apps` (B `apps de vendas`: shop apps); `receita de apps` (cooking); `estatísticas app store` (nothing); `quanto ganha um desenvolvedor` (salary).
- **FAQ:** `o que é mrr em vendas`; `o que é mrr e arr`; `o que é mrr churn`; `como responder avaliações na app store` (seed); `app store connect login`.
- **Competitors:** App Store Connect, Appboard, StoreMate, Dev Log, Tillroll, Appstead (mostly 0 ratings).
- **Notes:** Name "Vendas de apps" is what the store niche uses (A hints). "Receita e avaliações com IA": reply drafts are English only, say so.

## Chessful
- **Primary:** `analisar partida de xadrez` (G, B). Strong.
- **Secondary:** `treinar xadrez` (G, B, A); `app para aprender xadrez` (G); `problemas de xadrez` (G, B, A); `como melhorar no xadrez` (G, B).
- **Not usable:** `xadrez online`, `app de xadrez para jogar com amigos`, `xadrez 2 jogadores` (no online or friend play claimed); `para android`, `para pc`; `no duolingo`; `pdf`, `livro`.
- **FAQ:** `como analisar uma partida de xadrez`; `como melhorar no xadrez iniciante`; `como aprender a jogar xadrez do zero`; `analisar partida de xadrez grátis` (say the daily limit of 2); `problemas de xadrez mate em 2`.
- **Competitors:** Xadrez - Jogar e Aprender (65.831), Magnus Trainer (1.005), Lotus Chess (350), Escola de Xadrez (227).
- **Notes:** "Táticas" and "puzzles" are fine in body; "problemas de xadrez" is the Brazilian search. "offline" is demanded (A).

## Clippet
- **Primary:** `área de transferência iphone` (G, B). Strong.
- **Secondary:** `histórico de copiar e colar` (G, B; `iphone`, `mac` tails); `histórico área de transferência mac` (G); `gerenciador de área de transferência mac` (G); `clipboard mac` (G, B).
- **Not usable:** Windows, Samsung, Android tails; `copiar e colar` alone (emoji, symbols, fonts); `transferência de dados iphone` (phone migration).
- **FAQ:** `onde fica a área de transferência do iphone`; `como ver a área de transferência do iphone`; `como ver o histórico da área de transferência do iphone` (only clips saved when the app is opened); `como limpar a área de transferência do iphone`; `como recuperar texto copiado no iphone` (cannot recover what was copied before install).
- **Competitors:** Área de transferência: Atalhos (23), Copiar e Colar Teclado (86), Paste Keyboard (80).
- **Notes:** Listing matches demand well. Never imply background capture on iPhone.

## Does It Fit?
- **Primary:** `aplicativo para medir móveis` (G). Weak to medium: the closest app query to the job.
- **Secondary:** `trena digital` (G, B, A); `medir com iphone` (G); `app de medidas` (G, B, A); `medir parede com celular` (G).
- **Not usable:** `trena digital bosch/laser/preço` (hardware); `app para medir pressão, terreno, decibéis, anel, altura`; `medidas para móveis planejados` (carpentry); `vai caber na porta`, `como saber se cabe` (hair, engines).
- **FAQ:** `como medir espaço para geladeira` (seed; B returns `espaço para geladeira medidas`); `como usar a trena do iphone` (Apple's Measure app: say the difference); `como medir parede com celular iphone`; `qual espaço deixar para geladeira` (no clearance advice unless the English page has it).
- **Competitors:** Medida (359), Fita Métrica: Régua & Medidas (2.189), Fita Métrica: Trena (1.624), Régua: Fita de Métrica (1.311).
- **Notes:** "Trena Digital" in the name matches demand; "Régua e medidas para móveis" is weaker (the app is no ruler; do not target `régua`). Camera readings are estimates.

## EarnLock
- **Primary:** `app para bloquear instagram` (G, B). Medium to strong.
- **Secondary:** `bloqueador de apps` (G, B, A; `para iphone` in G); `bloquear apps no iphone` (G); `app para ficar menos no celular` (G); `como diminuir o tempo de tela no celular` (G, B).
- **Not usable:** `com senha`, `face id`, `do meu filho` (password lock and parental control); Android, PC, Samsung; `tempo de tela por idade`; `tempo de tela ligada` (battery); `detox digital filme/livro`.
- **FAQ:** `como largar o vício do celular`; `como bloquear apps no iphone por um tempo`; `como diminuir o tempo de tela`; `como controlar o tempo de tela no iphone`; `detox digital como fazer`.
- **Competitors:** Opal (12.944), ScreenZen (4.360), one sec (3.553), AppBlock (3.479), Jomo (520).
- **Notes:** "tempo de tela" and "vício em celular" from the listing are real demand. Walking/steps queries got nothing, so the hook is for copy, not the keyword. No medical claims about addiction.

## Goful (unreleased)
- **Primary:** `jogo de tabuleiro go` (G, B, A). Medium; small niche.
- **Secondary:** `como jogar go` (G, B); `weiqi` (G, B, A); `baduk` (G, B, A); `o que é o jogo go` (G, B).
- **Not usable:** `jogo go online` (no online play); `jogo go` alone (Google, Goiás); `aprender go` (Golang); `go estratégia` (go-to-market, state of Goiás); `problemas de go` (health); `baduk` restaurant tails.
- **FAQ:** `o que é o jogo go coreano`; `jogo de tabuleiro go regras`; `como jogar go regras`; `jogo de tabuleiro go para principiantes`; `regras do jogo go coreano`.
- **Competitors:** BadukPop (148), ™ Go (115), Tsumego Pro (16), SmartGo (17), PVGo (10).
- **Notes:** Listing "jogo de estratégia" has no Go demand; write "jogo de tabuleiro Go". "raciocínio lógico" is puzzle/school intent, not Go.

## Summary

| Page | Primary | Secondary | Strength |
|---|---|---|---|
| Home | apps sem anúncios | aplicativos úteis para o dia a dia; apps para apple watch; apps para mac | weak |
| Apps hub | melhores apps para iphone | apps úteis iphone; aplicativos para iphone | medium |
| About | desenvolvedor independente | apps indie | weak |
| Support | como cancelar assinatura no iphone | como pedir reembolso app store; como ver assinaturas no iphone; apple.com/bill o que é | strong |
| Transparency | como saber se um app é seguro | relatório de privacidade dos apps iphone; rastreamento de apps iphone | weak |
| AfterShift | como dormir de dia quem trabalha à noite | app escala 12x36; trabalho noturno e sono; app escala de plantão | medium |
| AllPaid | lembrete de contas a pagar | app para controlar contas a pagar; controle de contas; lembrete de vencimento | strong |
| AppMeta | app store connect mac | app store connect api; aso app store | medium |
| AppMeta Pulse | app store connect iphone | app store connect dashboard; o que é mrr | weak |
| Chessful | analisar partida de xadrez | treinar xadrez; app para aprender xadrez; problemas de xadrez | strong |
| Clippet | área de transferência iphone | histórico de copiar e colar; gerenciador de área de transferência mac | strong |
| Does It Fit? | aplicativo para medir móveis | trena digital; medir com iphone; app de medidas | weak |
| EarnLock | app para bloquear instagram | bloqueador de apps; app para ficar menos no celular; como diminuir o tempo de tela | medium |
| Goful | jogo de tabuleiro go | como jogar go; weiqi; baduk | medium |

# Part 2: gymlogger-x to xiangqiful

## Method

Sources: **G** = Google suggest (hl=pt-BR, gl=br), **B** = Bing (mkt=pt-BR), **A** = App Store search hints (storefront 143503), **S** = iTunes Search (country=br), used for competitors and title vocabulary. 335 seeds in six runs (`kw2-1.tsv` to `kw2-6.tsv`, seeds in `kw2/`), extra seeds taken from our live pt-BR keyword fields (`store/asc-pt-br.md`). No request errors. No search volumes: "strength" is judged from the number and fit of completions and from competitor rating counts. People also ask and Search Console were not read. Accented forms are written where Google returned the unaccented one. Rating counts are in brackets.

Across pages: "app" beats "aplicativo" in completions, so use "app" in titles and "aplicativo" at most once in body. "Sem assinatura" has no suggest demand anywhere; use it as a selling line (LiftLog, Millrace, Mockly, Tare only), never as a keyword.

## gymlogger-x
- **Primary:** `app treino apple watch` (G)
- **Secondary:** `treino de força apple watch` (G); `melhor app de treino para apple watch` (G); `app de musculação para apple watch` (G); `app para registrar treino de musculação` (G)
- **Not usable:** `treino em casa` family (bodyweight videos); `gympass` / `wellhub`; `app de treino para personal` (coach tool); running and `strava` / `garmin` tails; `no chatgpt` / `com ia`.
- **FAQ:** como montar treino de academia; como registrar treino de academia no apple watch; o que é progressão de carga na musculação; o que é 1rm na musculação; qual melhor app de treino academia; como colocar treino de força no apple watch
- **Competitors:** Hevy (27.549), SmartGym (12.372), Workout AI (4.149), Reft (225)
- **Notes:** Listing words "planilha", "hipertrofia", "5x5", "1rm" all have real demand (planilha mostly wants Excel/PDF). `cronômetro de descanso treino` has none.

## liftlog
- **Primary:** `app de treino academia` (G, B, A)
- **Secondary:** `ficha de treino academia` (G, B, A); `app para anotar treinos e cargas` (G); `diário de treino` (G, B, A)
- **Not usable:** `ficha de treino pdf / para imprimir / excel` (templates); `diário de treino smart fit` (brand); `app de treino gratuito` (the app is paid after 7 days).
- **FAQ:** qual melhor app de treino academia; como montar um treino de academia para iniciantes; o que é progressão de carga e como fazer; app para anotar cargas academia; o que é 1rm na academia
- **Competitors:** MFIT Personal (145.764), Hevy (27.549), Gym WP (24.964), Befit (18.656), GymBook (173), Ficha de Treino (8)
- **Notes:** "Academia", "Ficha" (listing) match demand well. `app academia sem assinatura` has no real demand. `calistenia` not researched as a target.

## mediakit
- **Primary:** `comprimir vídeo iphone` (G, B)
- **Secondary:** `app para comprimir vídeo` (G, B); `converter vídeo em mp3` (G, B, A); `juntar pdf` (G, B, A, S); `como converter heic para jpg no iphone` (G)
- **Not usable:** `online`, `youtube`, `flvto` tails; `no pc / windows / samsung`; `capcut`, `inshot`, `i love pdf`.
- **FAQ:** como comprimir vídeo no iphone; como diminuir tamanho de vídeo sem perder qualidade; como diminuir tamanho de vídeo para whatsapp; como comprimir pdf no iphone; como converter um arquivo no iphone para pdf; o que é heic no iphone
- **Competitors:** Comprimir Vídeo e Fotos Master (48.819), Comprimir vídeo - Encolher (11.411), conversor vídeo mp3 (7.050), Compressão de Vídeo (4.493), iLovePDF (93.741)
- **Notes:** "Comprimir Vídeo" + "Converter" in name/subtitle match demand exactly.

## millrace
- **Primary:** `jogos de lógica para iphone` (G)
- **Secondary:** `jogo de raciocínio lógico para adultos` (G); `jogos sem anúncios iphone` (G); `jogos sem internet iphone` (G); `jogo de lógica com números` (G)
- **Not usable:** `para imprimir`, `crianças`, `sala de aula`, `racha cuca`, `programação`; `jogo de blocos` (block-blast intent); `quebra-cabeça de números` (worksheets and sliding puzzles).
- **FAQ:** como melhorar o raciocínio lógico; qual o melhor jogo de raciocínio lógico; jogo para exercitar o cérebro grátis; melhores jogos sem internet iphone
- **Competitors:** Logic Puzzles: Jogos de Lógica (4.343), Numpuz (33.816), Number Match (24.998), Jogos Offline (43.503)
- **Notes:** Listing "Jogos de Lógica", "sem internet" match. `quebra-cabeça de lógica` is left to Tare. "Offline" is usable (app is offline).

## mockly
- **Primary:** `mockup de app` (G, B)
- **Secondary:** `mockup iphone` (G, B); `gerador de mockup` (G, B); `screenshots app store` (G, B); `mockup app store` (G, B)
- **Not usable:** `png`, `figma`, `photoshop`, `canva`, `caneca`, `camiseta`, `odontologia`, `online grátis` (paid Mac app); `prints app store` (no results for our intent).
- **FAQ:** o que é mockup; como fazer um mockup; como fazer mockup no celular; app para fazer mockup; screenshots app store size
- **Competitors:** Mockitup (421), Mocka3D (11), Screenly (2), Picasso App Screenshot Studio (2)
- **Notes:** Weak: developers search in English. "Capturas de tela app store" returns only screen-capture tools, so write "screenshots para a App Store" in the title and "capturas de tela" in body.

## observa
- **Primary:** `app hrv apple watch` (G)
- **Secondary:** `variabilidade da frequência cardíaca` (G, B); `app de sono apple watch` (G); `estresse apple watch` (G)
- **Not usable:** `hrv` alone (Honda HR-V); `apneia do sono` (medical); `score de recuperação pj` (business); `garmin`, `amazfit`.
- **FAQ:** o que é hrv na frequência cardíaca; o que é vfc no apple watch; variabilidade da frequência cardíaca valores normais; como melhorar hrv; como analisar o sono pelo apple watch; vo2 max apple watch
- **Competitors:** StressWatch (1.918), Welltory (1.476), Elite HRV (573), WHOOP (3.714)
- **Notes:** Use both "HRV" and "VFC". `prontidão` and `pontuação de sono` have almost no demand. No medical claims.

## onehander
- **Primary:** `navegador de vídeo` (G, B)
- **Secondary:** `como usar iphone com uma mão` (G); `navegador para iphone` (G, B, A); `navegador em tela cheia` (B)
- **Not usable:** `baixar vídeos` navigators (no downloading); `com vpn`; `bloqueador de anúncios` as a primary or title (the app blocks only common ad and tracking hosts, not a full ad blocker); `android`, `pc`.
- **FAQ:** como usar iphone com uma mão só; como ativar modo uma mão iphone; como deixar o navegador em tela cheia no iphone; como colocar um vídeo em tela cheia; como assistir vídeo em segundo plano no iphone (the app has Keep Playing in Background)
- **Competitors:** ProTube (1.119), Video Lite (103.306), Navegador de Vídeos Privado (9), Quetta (21)
- **Notes:** Weak. "Uma mão" plus video has no demand. Listing "segundo plano" is true (default on); "adblock / bloqueador" is only partly true, so always qualify it. Speed in the page facts is scrubber speed, not playback speed.

## pawza
- **Primary:** `carteirinha de vacinação pet` (G, B)
- **Secondary:** `carteira de vacinação cachorro digital` (G); `carteira de vacinação gato` (G, B); `app carteira de vacinação pet` (G); `prontuário veterinário` (G, B, weak fit: vets)
- **Not usable:** `para imprimir / pdf / modelo / personalizada` (printables); `gov` / SinPatinhas (government ID); `petlove`, `petz`, `petrobras`; `app para pet shop / sitter`.
- **FAQ:** como fazer carteirinha de vacinação pet; qual vacina cachorro precisa tomar todo ano; de quanto em quanto tempo dar antipulgas para cachorro; vermífugo cachorro de quanto em quanto tempo; perdi a carteira de vacinação do meu gato; vacina de gato v4 para que serve
- **Competitors:** PETMOOBY (120), PetCare (1), PetLife (8), Au-miau (4)
- **Notes:** Listing "carteirinha, vacina, vermífugo, pulgas, carrapatos" match demand. FAQ on schedules must send readers to a vet, not give a protocol.

## rightsplit
- **Primary:** `app para dividir contas` (G, B)
- **Secondary:** `rachar a conta` (G, A, S); `dividir despesas de viagem` (G, B); `app dividir contas com amigos` (G); `calculadora para dividir contas` (G)
- **Not usable:** `netflix / spotify / streaming / ps5 / claude` (account sharing); `conta de dividir` (school maths); `rachar a conta no primeiro encontro`, `em inglês`; `app de racha` (street racing).
- **FAQ:** como dividir a conta no restaurante; como dividir despesas entre o casal; qual app para dividir contas em viagem; app para dividir contas gratuito; rachar a conta significado
- **Competitors:** Splitwise (7.631), tricount (4.925), Splity (107), Racha Conta (9)
- **Notes:** "Dividir a Conta", "rachar", "racha conta" match demand. Gorjeta has no demand.

## sabres-and-rails
- **Primary:** `jogo de guerra civil americana` (G)
- **Secondary:** `jogo de estratégia offline` (G); `jogos de estratégia para iphone` (G); `jogo de conquistar território` (G, B); `jogos para duas pessoas no mesmo celular` (G, B)
- **Not usable:** `ps2`, `pc`, `steam`, `android`, `online` (no online play); `war` tabuleiro; `north and south` (never name); World War seeds.
- **FAQ:** melhor jogo de estratégia para celular offline; jogos de guerra offline para iphone; jogo de estratégia por turnos; quando ocorreu a guerra civil americana
- **Competitors:** none specific to the US Civil War surfaced in the store seeds
- **Notes:** Weak to medium. `guerra de secessão` has no game demand (use once in body). Subtitle says "por turnos": the English page describes real-time battles, so say turns on the map and real-time battles only if the facts support it. Listing keyword words "north,south" point at the 1989 title; worth checking.

## shogiful
- **Primary:** `xadrez japonês` (G, B, A, S)
- **Secondary:** `shogi` (G, B, A, S); `shogi online português` (G, only if the page is clear that play is against the engine); `como jogar shogi` (G, B)
- **Not usable:** `shogi online multiplayer / 81dojo`; `shogun`; `mod`; `pdf`.
- **FAQ:** o que é shogi; como jogar shogi; regras do shogi; qual a diferença entre shogi e xadrez; shogi é mais difícil que xadrez; o que é tsume shogi
- **Competitors:** Shogi (61), Shogi ™ (17), Shogi Quest Online (3)
- **Notes:** Small niche, exact intent. Title: "Shogi (xadrez japonês)". Play is against the engine, not other people.

## soon
- **Primary:** `app contagem regressiva` (G, B, A, S)
- **Secondary:** `widget contagem regressiva iphone` (G); `contagem regressiva casamento` (G, B, A); `contagem regressiva viagem` (G, B, A); `contador de dias` (G, B, A)
- **Not usable:** `gta 6`, series and film titles, `online`, `video`, `instagram`, `android`, `dias úteis`, `sem vício / sem fumar`.
- **FAQ:** como colocar contagem regressiva na tela do iphone; app de contagem regressiva que aparece na tela; quantos dias faltam para o enem; quantos dias faltam para o natal; como contar os dias desde uma data
- **Competitors:** Countdown Star (16.118), Contagem Regressiva ◎ (5.450), Big Days (983), Widget Casal (10.872)
- **Notes:** Listing "enem", "namoro", "casamento", "viagem" match real demand (contagem regressiva enem is strong seasonally).

## tare
- **Primary:** `quebra-cabeça de lógica` (G, B, S)
- **Secondary:** `jogo de equilíbrio` (G, B, A); `jogo de dedução lógica` (G, B); `quebra-cabeça sem anúncios` (G); `jogos relaxantes` (G, B, A, S)
- **Not usable:** `dinossauro`, `madeira / letron / 3d` toys; `balançar o celular e ganhar dinheiro`; car wheel balancing; `dedução social`; `jogo da balança matemática / equações` only as a FAQ angle.
- **FAQ:** jogo da balança (how it works); jogo de dedução lógica; jogos sem wifi; melhores jogos de puzzle iphone
- **Competitors:** Logic Puzzles (4.343), Playdoku (9.762), Cross Logic (1.718), Balance: Puzzle da Gangorra (0)
- **Notes:** "Balança" has no usable demand. Listing "sem internet, wifi" demand is real (offline is true). "QI" not used.

## taskful-day
- **Primary:** `app para organizar rotina` (G, B, A)
- **Secondary:** `planner diário` (G, B, A); `lista de tarefas diárias` (G, B, A); `planejador diário` (G, B, A, S)
- **Not usable:** `para imprimir / pdf / excel`, `2027` paper planners, `planner 5d`, `microsoft`, `infantil`, `para ganhar dinheiro`, `pc / android`.
- **FAQ:** como organizar tarefas do dia; como organizar o dia a dia; qual melhor app para organizar tarefas; app de organização para tdah (no health claims); app de planner para iphone
- **Competitors:** Structured (15.900), Me+ (30.279), Habit Tracker (25.016), Planwoo (310)
- **Notes:** "Planner", "rotina", "tdah" match demand. `app de tarefas apple watch` returned nothing.

## wanderwiki
- **Primary:** `app de curiosidades` (G)
- **Secondary:** `wikipedia aleatória` (G, B); `curiosidades aleatórias` (G, B); `app para aprender coisas novas` (G)
- **Not usable:** `wikipedia offline` (only saved articles); `quiz / perguntas e respostas`; `bíblicas`; `enciclopédia barsa`; `wikipedia speedrun / game`.
- **FAQ:** como ver uma página aleatória da wikipedia; app para aprender algo novo todo dia; como parar de rolar o feed; app curiosidades diárias
- **Competitors:** Wikipédia (258), Kiwix (9), WikiScroll (2), DuoFacts (9)
- **Notes:** Listing "curiosidades" matches demand; "descubra e aprenda" does not appear in suggest.

## whileback
- **Primary:** `quando foi a última vez` (G, A; G intent is mostly sports trivia)
- **Secondary:** `app para organizar limpeza da casa` (G); `app organizador de tarefas domésticas` (G); `cronograma de limpeza da casa` (G, B); `lembrete de faxina` (G)
- **Not usable:** `whatsapp última vez`, "última vez online" trackers; `quando fiz` (Bible verses); `controle de manutenção de frota / excel`; `para imprimir / pdf`; `quantos dias desde 1 de janeiro` (date maths).
- **FAQ:** quando trocar roupa de cama; de quanto em quanto tempo dar antipulgas; de quanto em quanto tempo dar antipulgas para gatos; quando fazer a troca de óleo; trocar roupa de cama a cada quanto tempo
- **Competitors:** Last: Quando fiz isso? (0), Quando foi a última vez? (1), WellDone (0), Retick (0)
- **Notes:** Weakest page. No app demand for the idea; the FAQ questions carry the traffic.

## xiangqiful
- **Primary:** `xadrez chinês` (G, B, A, S)
- **Secondary:** `xiangqi` (G, B, A); `como jogar xadrez chinês` (G); `regras do xadrez chinês` (G)
- **Not usable:** `xadrez chinês estrela` (Chinese checkers) and `go`; `tabuleiro` to buy; `online` multiplayer.
- **FAQ:** como jogar xadrez chinês; o que é xiangqi; regras do xadrez chinês; peças do xadrez chinês; xiangqi como jogar
- **Competitors:** Xadrez Chinês V+ (3), PVXiangqi (2), Xiangqi Chinese Chess Online (5)
- **Notes:** Add one line telling it apart from Chinese checkers (`dama chinesa`, not researched).

## Summary

| Page | Primary | Secondary | Strength |
|---|---|---|---|
| gymlogger-x | app treino apple watch | treino de força apple watch; app de musculação para apple watch | medium |
| liftlog | app de treino academia | ficha de treino academia; diário de treino | strong |
| mediakit | comprimir vídeo iphone | app para comprimir vídeo; juntar pdf; converter vídeo em mp3 | strong |
| millrace | jogos de lógica para iphone | jogo de raciocínio lógico para adultos; jogos sem internet iphone | medium |
| mockly | mockup de app | mockup iphone; gerador de mockup; screenshots app store | weak |
| observa | app hrv apple watch | variabilidade da frequência cardíaca; app de sono apple watch | medium |
| onehander | navegador de vídeo | como usar iphone com uma mão; navegador para iphone | weak |
| pawza | carteirinha de vacinação pet | carteira de vacinação cachorro digital; carteira de vacinação gato | medium |
| rightsplit | app para dividir contas | rachar a conta; dividir despesas de viagem | strong |
| sabres-and-rails | jogo de guerra civil americana | jogo de estratégia offline; jogos de estratégia para iphone | weak |
| shogiful | xadrez japonês | shogi; como jogar shogi | medium |
| soon | app contagem regressiva | widget contagem regressiva iphone; contagem regressiva casamento | strong |
| tare | quebra-cabeça de lógica | jogo de equilíbrio; jogo de dedução lógica | medium |
| taskful-day | app para organizar rotina | planner diário; lista de tarefas diárias | strong |
| wanderwiki | app de curiosidades | wikipedia aleatória; curiosidades aleatórias | weak |
| whileback | quando foi a última vez | app para organizar limpeza da casa; cronograma de limpeza da casa | weak |
| xiangqiful | xadrez chinês | xiangqi; como jogar xadrez chinês | medium |
