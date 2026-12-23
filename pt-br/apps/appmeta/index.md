---
layout: app
slug: appmeta
ref: /apps/appmeta/
permalink: /pt-br/apps/appmeta/
translated_from: 2026-11-08
tagline: "Edite, compare e envie a ficha do seu app na App Store direto do Mac."
og_tagline: "A ficha do seu app na App Store, direto do Mac."
quick_answer: "O AppMeta é um app de App Store Connect para Mac, feito para desenvolvedores independentes que cuidam das próprias fichas. Ele reúne todos os idiomas em uma janela, mostra um diff campo a campo com a ficha publicada antes do envio e mede a dificuldade e a demanda das palavras-chave direto na App Store, com as evidências à vista. Compras dentro do app, assinaturas, TestFlight, Game Center, avaliações e envio para análise ficam no mesmo app, que fala direto com a Apple e guarda sua chave de API nas Chaves do Mac (Keychain). O download grátis roda em modo de demonstração com dados de exemplo; conectar sua conta exige o Pro, por {P_YEARLY}/ano ou {P_LIFETIME} uma única vez, no macOS 14 ou posterior."

price_override: "{P_YEARLY}/ano ou {P_LIFETIME} vitalício"

plans_footnote: "Preços da App Store do Brasil. Em outros países, a App Store mostra o valor na moeda local na hora da compra. O download grátis roda em modo de demonstração com dados de exemplo; conectar sua própria conta do App Store Connect exige o Pro. O plano anual começa com {TRIAL} para novos assinantes. Os reembolsos são feitos pela Apple, pelo processo padrão da App Store. O plano vitalício é uma compra única e não tem renovação automática."

plans:
  - name: "Anual"
    price: "{P_YEARLY}/ano"
    summary: "Todo o AppMeta Pro, cobrado uma vez por ano depois de {TRIAL}. Cancele quando quiser."
    features:
      - "Todos os idiomas em um só editor, ou um mesmo campo em todos os idiomas"
      - "Diff campo a campo com o App Store Connect antes de cada envio da ficha"
      - "Saúde das palavras-chave: caracteres desperdiçados, duplicatas e sobreposições"
      - "Dificuldade e demanda de palavras-chave ao vivo, com as evidências (desativadas até você ativar)"
      - "Tradução por IA com a Apple Intelligence no seu Mac, com sua própria chave ou com um modelo local"
      - "Compras dentro do app, assinaturas, Game Center, TestFlight e envio para análise"
      - "Avaliações, Vendas e Análises e Diagnósticos"
  - name: "Vitalício"
    price: "{P_LIFETIME} uma vez"
    summary: "Todo o AppMeta Pro, pago uma única vez."
    features:
      - "Tudo o que o plano anual inclui"
      - "Compra única, sem renovação"
      - "Restaure sua compra nos ajustes do app"
    highlight_label: "Pague uma vez"

alternatives_labels:
  - "Itsyconnect"
  - "Interface web do App Store Connect"
  - "Fastlane deliver"
  - "AppMetaHub"
  - "ASO.dev"
  - "Helm for App Store Connect"

seo:
  title: "App Store Connect no Mac: metadados e ASO com o AppMeta"
  description: "App Store Connect no Mac: edite todos os idiomas, veja o diff de cada campo antes de enviar e confira a dificuldade das palavras-chave."
  keywords:
    - app store connect mac
    - app store connect para mac
    - app store connect api
    - app store connect api key
    - aso app store
    - aso app store optimization

hero:
  pre_headline: "Para desenvolvedores independentes que cuidam das próprias fichas no App Store Connect"
  headline: "Edite todos os idiomas no Mac. Veja o diff antes de enviar."
  secondary: "O AppMeta é um app nativo de App Store Connect para Mac. Sua chave de API fica nas Chaves do Mac (Keychain), e o app fala direto com o App Store Connect, sem servidor do AppMeta no meio."
  subheadline: "Edite nome, subtítulo, palavras-chave e descrição de todos os idiomas em uma só janela, ou um mesmo campo em todos eles. Antes do envio, cada mudança aparece ao lado do valor publicado no App Store Connect, e só os campos alterados são enviados. A dificuldade e a demanda das palavras-chave vêm da App Store, com as evidências listadas. Teste todas as telas de graça no modo de demonstração e depois conecte sua conta com o Pro, por {P_YEARLY}/ano ou {P_LIFETIME} uma única vez."
  cta_label: "Baixar grátis"
  alt: "AppMeta no macOS mostrando o campo Novidades de todos os idiomas em uma única visualização, com as versões do app em abas"

who_for:
  - "Você cuida das próprias fichas no App Store Connect em vários idiomas, e a interface web obriga a editar um idioma por vez."
  - "Quer ver exatamente o que um envio vai mudar antes que chegue à loja."
  - "Trabalha com palavras-chave e quer ver as evidências por trás de uma nota de dificuldade, além do número."
  - "Também cuida de compras dentro do app, assinaturas, TestFlight, Game Center e respostas a avaliações, e quer tudo em um só app para Mac."
  - "Quer sua chave de API guardada nas Chaves do Mac e suas requisições ao App Store Connect indo direto para a Apple."
  - "Prefere pagar {P_LIFETIME} uma vez a manter uma assinatura mensal de ferramenta para o App Store Connect."

who_not_for:
  - "Você não tem uma conta do App Store Connect. Sem ela, o AppMeta só roda o modo de demonstração, com dados de exemplo."
  - "Seu processo de lançamento é todo automatizado com Fastlane ou CI, e você nunca edita metadados à mão."
  - "Precisa acompanhar o ranking das palavras-chave ao longo do tempo e pesquisar as palavras-chave dos concorrentes, que é o que fazem Appfigures, AppTweak e Sensor Tower."
  - "Precisa de licenças para uma equipe, ou de uma ferramenta que rode no navegador, no iPhone ou no Windows; AppMetaHub (web) ou ASO.dev (licenças por usuário, mais plataformas) atendem melhor."

related_journal:
  anchor: "Como funciona o campo de palavras-chave da App Store: 100 caracteres, vírgulas e as palavras que a Apple já indexa"

founder:
  role: "Desenvolvedor Apple independente · Finlândia · estúdio de uma só pessoa desde 2025"
  location: "Finlândia"
  overline: "Por que criamos o AppMeta"
  heading: "Publicamos {APP_COUNT} apps. O AppMeta é a ferramenta que criamos para cuidar das fichas deles."
  story: "A interface web do App Store Connect funciona para um app em um idioma. Com muitos apps e dezenas de idiomas, você acaba editando um idioma por vez, sem uma visão clara do que vai ser sobrescrito ao salvar. O Fastlane deliver é bom em CI e desajeitado para edições manuais. Por isso criamos um app para Mac que reúne todos os idiomas em uma janela, mostra o valor publicado ao lado de cada mudança antes do envio e mede as palavras-chave na App Store, com as evidências listadas. Ele roda no Mac e fala direto com a Apple, então não há servidor do AppMeta guardando sua chave ou suas fichas."
  signals:
    - "Feito sobre a API do App Store Connect com uma chave de equipe; o .p8, o Issuer ID e o Key ID ficam nas Chaves do Mac"
    - "Sem servidor do AppMeta e sem SDKs de analytics ou de publicidade"
    - "O próprio AppMeta está disponível em 17 localizações"
    - "Requer macOS 14 Sonoma ou posterior"
  external_link:
    label: "Ver todos os apps da Lagerland Apps →"
    href: "/pt-br/apps/"
  response_time: "Os e-mails de suporte chegam a uma única caixa de entrada e são respondidos pessoalmente, em geral em até um dia."

value_points:
  - title: "Veja o diff antes de enviar"
    description: "Cada campo alterado aparece ao lado do valor publicado no App Store Connect, com os rótulos App Store Connect e “Suas alterações”. Envie um campo, um idioma ou todos eles em uma única ação confirmada. Campos que mudaram no App Store Connect desde a última busca são sinalizados, e “Descartar todas as alterações locais” restaura a ficha publicada em todos os idiomas com um só comando."
  - title: "Pesquisa de palavras-chave que mostra o cálculo"
    description: "A dificuldade é uma nota de 0 a 100 calculada a partir dos dez apps com os quais você disputaria o ranking, e “Mostrar o cálculo” lista cada app e cada número por trás dela. A demanda vem das sugestões de busca da própria Apple. Quando a Apple não retorna nada, o AppMeta avisa em vez de mostrar zero. A pesquisa ao vivo fica desativada até você ativar."
  - title: "Roda no seu Mac e fala direto com a Apple"
    description: "Não existe servidor do AppMeta. Sua chave .p8, o Issuer ID e o Key ID ficam nas Chaves daquele Mac e só nele, e as requisições vão direto para o App Store Connect. Um provedor de IA só vê seu texto se você adicionar a própria chave e usar o recurso."
  - title: "Um app para o lançamento inteiro"
    description: "Ficha, compras dentro do app e assinaturas, TestFlight, Game Center, verificações antes do envio para análise, avaliações e vendas ficam em uma janela de três colunas, com atalhos de teclado para atualizar, pré-visualizar e enviar."

how_it_works:
  intro: "O AppMeta é um cliente nativo para Mac da API do App Store Connect. Ele assina as requisições no seu Mac com a sua chave, guarda suas edições em uma cópia local e compara tudo com a ficha publicada antes de enviar qualquer coisa. Um lançamento passa por estas etapas."
  steps:
    - title: "Conecte com sua chave de API do App Store Connect"
      detail: "Crie uma chave de API de equipe no App Store Connect, em “Users and Access”, e informe no AppMeta o Issuer ID, o Key ID e o arquivo .p8. “Validar conexão” testa a chave antes de salvar. Os três vão para as Chaves do Mac como itens só daquele Mac, nunca sincronizados com o iCloud. O AppMeta assina tokens de curta duração com a chave no seu Mac, e o .p8 em si nunca sai dele. Dá para adicionar várias contas e alternar entre elas na barra lateral."
    - title: "Busque sua ficha"
      detail: "Atualizar (⌘R) baixa os metadados atuais de todos os idiomas da versão selecionada. Suas edições ficam salvas no Mac: continuam lá depois de reabrir o app e só chegam ao App Store Connect quando você envia. Apps com versões para iOS e macOS têm uma linha por plataforma, cada uma com suas próprias edições."
    - title: "Edite por idioma, ou um mesmo campo em todos"
      detail: "A aba Localizações edita, em cada idioma, nome, subtítulo, descrição, palavras-chave, texto promocional, Novidades e as URLs de marketing, de suporte e da política de privacidade. A aba Campos faz o contrário: escolha um campo e edite em todos os idiomas de uma vez. A contagem de caracteres segue a do App Store Connect: um campo de palavras-chave em híndi que uma contagem simples marca como 66/100 aparece como 99/100, do jeito que a Apple conta."
    - title: "Arrume suas palavras-chave"
      detail: "A aba Palavras-chave mostra o campo de cada idioma em relação ao limite de 100 caracteres, com um “Resumo de saúde”: Problemas, Caracteres desperdiçados, Tokens únicos e Eficiência. Ela sinaliza palavras repetidas entre nome, subtítulo e palavras-chave, e entre idiomas. “Remover duplicatas” e “Corrigir sobreposições” fazem a limpeza. A “Cobertura de lojas” mostra quais das 57 lojas suas localizações alcançam, e a cobertura de busca estima a quantas buscas seus metadados podem corresponder."
    - title: "Meça dificuldade e demanda (opcional)"
      detail: "Ative nos ajustes a dificuldade de palavras-chave ao vivo, e o AppMeta mede cada expressão na App Store. A dificuldade é uma nota de 0 a 100 baseada nos dez primeiros apps para a expressão, com as evidências listadas. A demanda mostra se as sugestões de busca da Apple retornam a expressão, e em qual posição. A oportunidade combina as duas e ordena a lista. “Medir combinações” testa todas as expressões que seu nome, subtítulo e palavras-chave conseguem formar, mostra o plano antes e para quando você mandar. Conecte uma conta do Apple Ads se quiser também as notas de popularidade da Apple."
    - title: "Traduza e receba ideias de palavras-chave (opcional)"
      detail: "“Traduzir com IA” gera rascunhos para até 20 idiomas de destino a partir de um idioma de origem, em um só lote, mantendo o nome da sua marca e o limite de cada campo. Na aba Palavras-chave, a IA pode sugerir palavras-chave e substituir as redundantes. Escolha o provedor nos ajustes: Apple Intelligence no seu Mac (macOS 26 em um Mac compatível, sem chave), Anthropic, OpenAI ou Google com sua própria chave, ou um servidor local compatível com a OpenAI, como Ollama ou LM Studio."
    - title: "Pré-visualize e envie"
      detail: "A pré-visualização (⌘⇧D) lista cada campo alterado, com o App Store Connect de um lado e “Suas alterações” do outro. Envie um campo, um idioma (⌘↩) ou tudo (⌘⇧↩); ao enviar tudo, o app pede que você confirme quantos campos vai sobrescrever. Valores inválidos são bloqueados antes de sair do Mac."
    - title: "Termine o lançamento no mesmo app"
      detail: "Anexe um build, adicione a versão para análise e gerencie o lançamento em fases da versão iOS. A aba de envio para análise percorre as informações para a análise do app, direitos de conteúdo, categorias, preços, disponibilidade, classificação etária, contrato de licença, privacidade e direitos autorais; a privacidade é um resumo somente leitura com um link para o App Store Connect. TestFlight, compras dentro do app, Game Center, avaliações, vendas e diagnósticos têm cada um sua própria aba."

features:
  - title: "Todos os idiomas em uma janela"
    description: "Edite nome, subtítulo, descrição, palavras-chave, texto promocional, Novidades e três URLs em cada idioma, com um estado em cada campo (Modificado, Conflito, Sincronizado, Erro, Bloqueado) e contagem de caracteres ao vivo em relação ao limite da Apple. Ou abra a aba Campos e trabalhe um mesmo campo em todos os idiomas. O AppMeta gerencia os 50 códigos de idioma do App Store Connect, na ordem do App Store Connect ou na sua."
  - title: "Diff campo a campo antes de cada envio da ficha"
    description: "A pré-visualização mostra suas edições ao lado do que está publicado no App Store Connect, campo por campo. Só os campos alterados são enviados: um campo, um idioma ou todos, depois de uma confirmação. Se um idioma mudou no App Store Connect desde a última busca, um aviso informa, e “Aceitar remoto” fica com a versão publicada."
  - title: "Dificuldade e demanda de palavras-chave, com as evidências"
    description: "A dificuldade é uma nota de 0 a 100 baseada nos dez primeiros apps para uma expressão, calculada a partir das classificações e dos metadados deles, e “Mostrar o cálculo” lista cada app da amostra e cada número usado. A demanda mostra se as sugestões de busca da Apple retornam a expressão e em qual posição. Cada leitura mostra de qual loja é o dado e quão recente ele é, e os resultados ficam em cache no seu Mac por 7 dias. São estimativas feitas com os resultados e as sugestões de busca públicos da Apple, não um volume de busca oficial. A pesquisa ao vivo fica desativada até você ativar nos ajustes."
  - title: "Saúde das palavras-chave em cada idioma"
    description: "O “Resumo de saúde” conta Problemas, Caracteres desperdiçados, Tokens únicos e Eficiência em cada campo de palavras-chave. O AppMeta sinaliza palavras repetidas entre nome, subtítulo e palavras-chave, e entre idiomas; “Remover duplicatas” e “Corrigir sobreposições” fazem a limpeza. A “Cobertura de lojas” mapeia suas localizações em 57 lojas, o “Painel de eficiência de palavras-chave” compara idiomas e exporta em JSON ou CSV, e nada disso precisa de IA."
  - title: "Tradução por IA no seu Mac, ou com sua própria chave"
    description: "“Traduzir com IA” gera rascunhos em vários idiomas a partir de um de origem, até 20 por lote, mantendo o nome da sua marca e o limite de cada campo. Com a <a href=\"https://www.apple.com/br/apple-intelligence/\" rel=\"noopener\" target=\"_blank\">Apple Intelligence</a> selecionada (macOS 26 em um Mac compatível), o texto fica no seu Mac e não é preciso chave. Para um modelo na nuvem, adicione sua própria chave da <a href=\"https://www.anthropic.com/claude\" rel=\"noopener\" target=\"_blank\">Anthropic Claude</a>, da <a href=\"https://platform.openai.com/\" rel=\"noopener\" target=\"_blank\">OpenAI</a> ou do <a href=\"https://ai.google.dev/\" rel=\"noopener\" target=\"_blank\">Google Gemini</a>, ou aponte para um servidor local como <a href=\"https://ollama.com/\" rel=\"noopener\" target=\"_blank\">Ollama</a> ou LM Studio. Você paga direto ao provedor; o AppMeta não vende uso de IA."
  - title: "Compras dentro do app, assinaturas e Game Center"
    description: "Crie e edite compras dentro do app, grupos de assinaturas e assinaturas com renovação automática, com nomes de exibição e descrições localizados, faixas de preço com os rendimentos, disponibilidade por território e ofertas introdutórias (“Teste gratuito”, “Pagamento antecipado” e “Pague conforme o uso”). O Game Center cobre tabelas de classificação, conquistas e conjuntos de tabelas com texto localizado. Os metadados passam pelo envio; preços, ofertas, disponibilidade e capturas de tela para a análise são salvos no App Store Connect assim que você os define."
  - title: "TestFlight, avaliações e envio para análise"
    description: "Confira os builds com avisos de expiração, edite “O que testar” por idioma, ative ou desative grupos beta e defina a conformidade de exportação. Leia avaliações de todas as lojas, filtre pela nota e responda ou apague uma resposta. Anexe um build, adicione a versão para análise e faça o lançamento em fases da versão iOS. Para subir as capturas de tela, arraste e solte nos conjuntos de cada idioma."
  - title: "Vendas e Análises e Diagnósticos"
    description: "Vendas e Análises mostra rendimentos, unidades, assinaturas, MRR, o funil de descoberta e a receita por território, em uma das 20 moedas de exibição, convertida com as taxas mensais do BCE. Use “Sincronizar recentes” ou “Recarga completa” para buscar os dados na Apple; abrir a aba mostra o que já está no seu Mac. Diagnósticos mostra travamentos da interface e gravações em disco com os registros da pilha de chamadas, além de tempo de inicialização, memória, bateria, encerramentos e engasgos na animação por build."

screenshot_captions:
  - alt: "AppMeta para Mac mostrando o diff das mudanças nos metadados da App Store antes do envio"
  - alt: "AppMeta para Mac enviando de uma vez os metadados de todos os idiomas"
  - alt: "Visualização da cobertura de palavras-chave entre idiomas no AppMeta para Mac"
  - alt: "Tela de avaliações do AppMeta para Mac, para ler e responder avaliações da App Store"
  - alt: "Painel de vendas do AppMeta para Mac com rendimentos, unidades e gráficos"
  - alt: "Tela de envio do AppMeta para Mac verificando uma versão do app antes da análise"
  - alt: "Tradução por IA dos metadados de um app para outros idiomas no AppMeta para Mac"

comparison_table:
  intro: "Cada linha é uma pergunta que desenvolvedores iOS independentes fazem antes de pagar por uma ferramenta de App Store Connect. O Itsyconnect é o concorrente direto mais próximo: um cliente para Mac grátis, com licença MIT, feito em Electron, com IA usando sua própria chave e um servidor MCP. AppMetaHub (web) e ASO.dev (apps para Mac, iPhone, Windows e mais) são concorrentes por assinatura. O Fastlane deliver é a base grátis de linha de comando."
  competitors: ["AppMeta", "Itsyconnect", "AppMetaHub", "ASO.dev", "Fastlane deliver"]
  rows:
    - feature: "App nativo para Mac (nem navegador nem linha de comando)"
      values: ["Sim, app nativo para macOS 14 ou posterior", "App de desktop feito em Electron (Next.js / React)", "Não, só web", "Sim, além de apps para iPhone, iPad, Windows, Linux e Android", "Não, só linha de comando"]
    - feature: "Modelo de preço"
      values: ["{P_YEARLY}/ano ou {P_LIFETIME} vitalício", "Grátis, sem limites (código aberto, MIT)", "Assinatura: Indie ou Pro", "Assinatura por usuário: Indie ou Pro, cobrança anual", "Grátis (código aberto)"]
    - feature: "Número de idiomas do App Store Connect aceitos"
      values: ["50 códigos de idioma do App Store Connect", "Todos os idiomas de uma vez (número não publicado)", "37", "50", "Arquivos .txt por idioma"]
    - feature: "Gerencia compras dentro do app, grupos de assinaturas e Game Center"
      values: ["Sim, os três, com texto localizado", "Não, nem no README nem no código-fonte", "Não, o foco é em metadados e capturas de tela", "Compras dentro do app e assinaturas sim; Game Center não aparece na lista", "Não"]
    - feature: "Upload de capturas de tela (arrastar e soltar, capturas para análise de compras dentro do app)"
      values: ["Sim: arrastar e soltar nos conjuntos de capturas de cada idioma, além das capturas para análise de compras dentro do app e de assinaturas", "Sim", "Sim, arrastando e soltando", "Sim", "Sim, a partir de pastas de capturas, além das pré-visualizações do app"]
    - feature: "Revisar as mudanças antes de enviar"
      values: ["Diff campo a campo com a ficha publicada; envio por campo, por idioma ou de tudo", "Modo de diff opcional; envia tudo de uma vez", "Sim, palavra por palavra", "Sim, com as mudanças destacadas", "Pré-visualização em HTML dos arquivos locais; sem comparação com o que está publicado"]
    - feature: "IA (com sua própria chave)"
      values: ["5 opções: Anthropic, OpenAI, Google, compatível com OpenAI (Ollama / LM Studio), Apple Intelligence no seu Mac", "6 provedores: Anthropic, OpenAI, Google, xAI, Mistral, DeepSeek", "Sim, só no plano Pro", "Tradução: Google Tradutor, ou DeepL / ChatGPT / Claude com suas chaves", "Não"]
    - feature: "Apple Intelligence no seu Mac (sem chave de API)"
      values: ["Sim, macOS 26 em um Mac compatível com a Apple Intelligence", "Não, seis provedores na nuvem", "Não", "Não", "Não"]
    - feature: "Diagnósticos e análise de vendas no app"
      values: ["Sim: vendas, assinaturas, funil da App Store, métricas de desempenho, registros de travamentos da interface e de gravações em disco", "Sim: monitoramento de falhas, analytics", "Não", "Sim: analytics e testes A/B", "Não"]
    - feature: "Servidor MCP (integração com Claude Code / Cursor / Codex)"
      values: ["Não", "Sim: Claude Code, Cursor, Codex, OpenCode", "Sim", "Sim, local", "Não"]
    - feature: "Código aberto"
      values: ["Não, é proprietário e financiado pela venda do software", "Sim, MIT, com opção de Docker auto-hospedado", "Não", "Não", "Sim, licença MIT"]
    - feature: "Onde fica guardada sua chave do App Store Connect"
      values: ["Chaves do Mac, só neste Mac, sem sincronizar com o iCloud", "AES-256-GCM, com a chave mestra nas Chaves", "Armazenada no servidor", "No dispositivo; sincronização criptografada opcional para equipes", "Arquivo .p8 local ou sessão da Conta Apple"]
  footnote: "Os dados de Itsyconnect, ASO.dev e fastlane foram conferidos em 25 de outubro de 2026: Itsyconnect no README do GitHub e na versão 1.14.2, ASO.dev na página de preços (por usuário, sem IVA) e fastlane em docs.fastlane.tools. Os do AppMetaHub vêm da página inicial dele em 13 de maio de 2026 e não foram conferidos de novo. Confira os preços atuais antes de trocar de ferramenta."

plateau_disclosure:
  title: "O que o AppMeta não faz por você"
  rule: "O AppMeta é um app para Mac para editar e publicar pela API do App Store Connect. Não é uma plataforma de inteligência competitiva nem uma ferramenta de CI, e não é afiliado à Apple."
  what_it_does_not_do: "O AppMeta não acompanha o ranking das palavras-chave ao longo do tempo nem pesquisa as palavras-chave dos concorrentes; Appfigures, AppTweak, Sensor Tower e RespectASO fazem isso. Os números de dificuldade e demanda são estimativas feitas com os resultados e as sugestões de busca públicos da Apple, não um volume de busca oficial, e essa fonte pode mudar. Ele não roda em CI como ferramenta de linha de comando, não sobe builds, não adiciona testadores no TestFlight, não cria grupos beta nem gerencia campanhas do Apple Ads. Roda só no Mac. A qualidade, o custo e a privacidade da IA dependem do provedor que você escolher."
  notes:
    - "Quer que toda alteração passe por um diff antes de chegar ao App Store Connect? O diff cobre os metadados da ficha. Preços de compras dentro do app, ofertas introdutórias, disponibilidade, capturas de tela para análise, preço-base, envios do Game Center e “Adicionar para análise” vão direto para o App Store Connect."
    - "Quer relatórios de falhas? Diagnósticos mostra travamentos da interface, gravações em disco e métricas de desempenho da Apple, que chegam de 24 a 48 horas depois. Não é uma ferramenta de relatório de falhas."
    - "Quer números ao vivo? Vendas e avaliações vêm do App Store Connect quando você sincroniza ou atualiza. O AppMeta verifica se há novas avaliações e diagnósticos enquanto está aberto, e as notificações são locais."
    - "Quer preencher a Privacidade do App (o “rótulo de privacidade”)? Isso continua no App Store Connect; o AppMeta mostra um resumo somente leitura e leva você até lá."
    - "Quer controlar o AppMeta pelo Claude Code, Cursor, Codex ou OpenCode via MCP? O AppMeta não tem servidor MCP. O Itsyconnect já tem um, se o seu fluxo de trabalho depender disso."
    - "Quer enviar metadados em CI? Mantenha o Fastlane deliver no seu processo de lançamento; o AppMeta cuida da edição interativa no desktop."
    - "Quer imagens do Game Center ou o lançamento de tabelas de classificação? Isso continua no App Store Connect."
    - "Quer código aberto para auditar e hospedar você mesmo? O AppMeta é proprietário e financiado pelas vendas, sem SDKs de publicidade ou de análise. O Itsyconnect é a opção de código aberto desta categoria."

training_vocabulary:
  overline: "Fala a língua do App Store Connect"
  heading: "Os campos, idiomas e APIs que o AppMeta usa."
  intro: "O AppMeta usa a API do App Store Connect da Apple com autenticação JWT. Estes são os campos que ele edita, com os limites de caracteres, os 50 códigos de idioma que gerencia, o modelo de autenticação e os serviços com os quais se comunica."
  groups:
    - heading: "Campos da App Store (com limites)"
      items:
        - "Nome do app (30 caracteres)"
        - "Subtítulo (30 caracteres)"
        - "Texto promocional (170 caracteres)"
        - "Palavras-chave (100 caracteres, separadas por vírgulas)"
        - "Descrição (4.000 caracteres)"
        - "Novidades (4.000 caracteres)"
        - "URL de suporte, URL de marketing, URL da política de privacidade"
    - heading: "Além dos metadados"
      items:
        - "Informações para a análise do app, direitos de conteúdo, contrato de licença, direitos autorais"
        - "Preços (país-base e preço-base) e disponibilidade por território"
        - "Classificação etária, categorias, lançamento em fases (a Privacidade do App continua no App Store Connect)"
        - "Builds do TestFlight, o que testar, descrição do beta, grupos beta, conformidade de exportação"
        - "Compras dentro do app, assinaturas e grupos de assinaturas, com ofertas introdutórias"
        - "Game Center: conquistas, tabelas de classificação, conjuntos de tabelas"
        - "Avaliações da App Store: ler, responder e apagar uma resposta"
        - "Vendas e Análises e Diagnósticos (métricas de desempenho, padrões de travamentos da interface e de gravações em disco)"
    - heading: "50 códigos de idioma do App Store Connect"
      items:
        - "ar-SA · bn · ca · cs · da · de-DE · el · en-AU · en-CA · en-GB · en-US"
        - "es-ES · es-MX · fi · fr-CA · fr-FR · gu · he · hi · hr · hu · id · it"
        - "ja · kn · ko · ml · mr · ms · nl-NL · no · or · pa · pl"
        - "pt-BR · pt-PT · ro · ru · sk · sl · sv · ta · te · th"
        - "tr · uk · ur · vi · zh-Hans · zh-Hant"
    - heading: "Autenticação e API"
      items:
        - "API do App Store Connect (api.appstoreconnect.apple.com)"
        - "JWT assinado no seu Mac com uma chave privada .p8 de equipe"
        - ".p8, Issuer ID e Key ID nas Chaves do Mac, só neste Mac"
        - "Sem senha específica de app e sem sessão no navegador"
        - "Opcional: a busca pública da App Store (pesquisa de palavras-chave), Apple Ads (popularidade), taxas de câmbio do BCE (moeda das vendas)"
        - "Cinco opções de IA: Anthropic Claude, OpenAI, Google Gemini, compatível com OpenAI (Ollama / LM Studio), Apple Intelligence no seu Mac"

example_insights:
  overline: "O que as telas de palavras-chave do AppMeta mostram"
  heading: "O que as telas de palavras-chave dizem."
  intro: "Exemplos do que a aba Palavras-chave mostra. As verificações de saúde rodam no seu Mac com os metadados que você já tem; dificuldade e demanda exigem a pesquisa ao vivo ativada."
  cards:
    - tag: "Sobreposição · Caracteres desperdiçados"
      headline: "Palavras-chave que já estão no seu subtítulo."
      body: "Repetir no campo de palavras-chave as palavras do nome ou do subtítulo gasta caracteres duas vezes. O “Resumo de saúde” conta esses Caracteres desperdiçados em cada idioma, e “Corrigir sobreposições” faz a limpeza."
    - tag: "Contagem de caracteres · Igual à da Apple"
      headline: "Um campo em híndi com 66/100 na contagem simples tem 99/100 para a Apple."
      body: "O AppMeta conta caracteres do jeito que o App Store Connect conta. Uma contagem simples fica abaixo do real em campos de palavras-chave em híndi, bengali e tailandês, então um campo que parece folgado pode estar quase cheio. O número que você vê é o que a Apple aplica."
    - tag: "Dificuldade · Evidências"
      headline: "Dificuldade de 0 a 100, com o cálculo à vista."
      body: "Abra uma nota, e “Mostrar o cálculo” lista os dez apps da amostra e cada número usado. Cada leitura mostra de qual loja é o dado e quão recente ele é, e uma expressão para a qual a Apple não retorna nada é marcada como tal, sem receber nota zero."
    - tag: "Cobertura de lojas"
      headline: "Até onde suas localizações chegam em 57 lojas."
      body: "A “Cobertura de lojas” mapeia seus idiomas em 57 lojas e dá notas para duplicação, expansão e consistência. O app apresenta esses critérios como heurísticas de boas práticas de ASO, não como uma tabela da Apple."

privacy:
  data_collection: "nenhuma"
  notes:
    - "Sem servidor do AppMeta e sem conta do AppMeta. O app roda no seu Mac, e nada é enviado à Lagerland Apps"
    - "Sem SDKs de analytics, de relatórios de falhas ou de publicidade, e sem rastreamento"
    - "Sua chave privada .p8, o Issuer ID e o Key ID ficam nas Chaves do Mac, como itens só deste Mac, sem sincronizar com o iCloud. O .p8 nunca sai do seu Mac"
    - "Os dados da ficha e da conta vão para a Apple pela API do App Store Connect (<code>api.appstoreconnect.apple.com</code>)"
    - "A pesquisa de palavras-chave ao vivo, desativada até você ativar, envia só a expressão e a loja para os endpoints públicos da App Store (<code>apps.apple.com</code>, <code>itunes.apple.com</code>, <code>search.itunes.apple.com</code>). O Apple Ads (<code>api.ads.apple.com</code>, <code>appleid.apple.com</code>) só é acessado se você o conectar. A conversão de moeda das vendas consulta <code>data-api.ecb.europa.eu</code> para obter as taxas de câmbio"
    - "A IA é opcional. Com a Apple Intelligence ou sem IA, nenhum texto vai para um provedor de IA. Com um provedor na nuvem e sua própria chave, o texto que você traduz ou analisa vai para esse provedor; as chaves de IA ficam nas Chaves do Mac"
    - "Veja o <a href=\"/pt-br/transparency/#appmeta\">Privacy Manifest do AppMeta</a> para conferir o uso de APIs declarado e a lista de domínios de rastreamento (está vazia)"

faq:
  - q: "O que é o AppMeta?"
    a: "O AppMeta é um app nativo de App Store Connect para Mac, feito para desenvolvedores independentes que cuidam das próprias fichas. Ele edita todos os idiomas em uma janela, mostra um diff campo a campo com a ficha publicada antes do envio e mede a dificuldade e a demanda de palavras-chave na App Store, com as evidências à vista. Compras dentro do app, assinaturas, TestFlight, Game Center, avaliações, envio para análise, vendas e diagnósticos ficam no mesmo app. Roda no macOS 14 ou posterior e fala direto com a Apple, com sua chave de API guardada nas Chaves do Mac (Keychain). O modo de demonstração é grátis; conectar sua conta exige o Pro, por {P_YEARLY}/ano ou {P_LIFETIME} vitalício."
  - q: "O AppMeta é uma alternativa ao App Store Connect?"
    a: "O AppMeta funciona junto com o App Store Connect, pela API do App Store Connect da Apple. É um lugar mais rápido para editar: todos os idiomas em uma janela, um mesmo campo em todos os idiomas e um diff com a ficha publicada antes do envio. Nada é extraído do site, e não há servidor do AppMeta no meio. Algumas tarefas ainda precisam do próprio App Store Connect, como a Privacidade do App, as imagens do Game Center e a inclusão de testadores no TestFlight. O AppMeta é uma ferramenta de desenvolvimento de terceiros e não é afiliado à Apple."
  - q: "Qual a diferença entre o AppMeta e o Fastlane deliver?"
    a: "O Fastlane deliver é uma ferramenta de linha de comando para pipelines de CI/CD. Funciona bem quando você quer os metadados no controle de versão e o upload automático a cada lançamento. O AppMeta é uma ferramenta de desktop para edição interativa: todos os idiomas de um campo visíveis de uma vez, um diff com o valor publicado antes do envio, pesquisa de palavras-chave, respostas a avaliações e edição de compras dentro do app e do Game Center. Os dois se complementam: mantenha o Fastlane deliver no processo de lançamento e use o AppMeta para as edições manuais."
  - q: "Qual a diferença entre o AppMeta e o Itsyconnect?"
    a: "O Itsyconnect é um bom cliente de App Store Connect para Mac, grátis e com licença MIT, feito em Electron e com opção de Docker auto-hospedado. O AppMeta é um app nativo para Mac por {P_YEARLY}/ano ou {P_LIFETIME} vitalício. A principal diferença é o alcance. O AppMeta cria e edita compras dentro do app, assinaturas e grupos de assinaturas, além do Game Center (conquistas, tabelas de classificação, conjuntos de tabelas), com texto localizado; o Itsyconnect não cobre nada disso. O AppMeta pode rodar a IA com a Apple Intelligence no seu Mac (macOS 26 em um Mac compatível) ou com um modelo local, enquanto o Itsyconnect oferece seis provedores na nuvem (Anthropic, OpenAI, Google, xAI, Mistral, DeepSeek). O Itsyconnect tem um servidor MCP para Claude Code, Cursor, Codex e OpenCode e uma visão de analytics mais ampla; o AppMeta não tem servidor MCP. Se você não vende compras dentro do app nem usa o Game Center, ou quer algo grátis, de código aberto ou com MCP, escolha o Itsyconnect. Se você ganha dinheiro com compras dentro do app, publica conteúdo no Game Center ou quer IA no próprio dispositivo, escolha o AppMeta. A comparação completa está na página <a href=\"/alternatives/itsyconnect/\" hreflang=\"en\">AppMeta como alternativa ao Itsyconnect</a> (em inglês)."
  - q: "Qual a diferença entre o AppMeta e o NativeConnect?"
    a: "O NativeConnect era um cliente nativo de App Store Connect para Mac, nos mesmos moldes do AppMeta. Foi retirado da Mac App Store em 2020 e não voltou, portanto não é uma opção atual. O AppMeta é um cliente nativo para Mac nessa categoria, feito sobre a API do App Store Connect para macOS 14 ou posterior, e é atualizado com regularidade."
  - q: "Qual a diferença entre o AppMeta, o AppMetaHub e o ASO.dev?"
    a: "AppMetaHub e ASO.dev são ferramentas por assinatura. O AppMetaHub é um app web com um plano Indie mensal. O ASO.dev tem apps para Mac, iPhone, iPad, Windows, Linux e Android, com preço por usuário e cobrança anual. O AppMeta é um app nativo para Mac por {P_YEARLY}/ano ou {P_LIFETIME} vitalício. Eles oferecem navegador ou mais plataformas, licenças para equipe e (no caso do ASO.dev) acompanhamento de ranking. O AppMeta oferece um app nativo para Mac, edições que ficam no seu Mac até o envio, edição do Game Center e uma opção vitalícia. O AppMeta também gerencia mais idiomas do que o AppMetaHub gerenciava em maio de 2026 (50 contra 37)."
  - q: "Quais provedores de IA o AppMeta aceita?"
    a: "Cinco: Apple Intelligence no seu Mac (macOS 26 em um Mac compatível, sem chave), Anthropic Claude, OpenAI e Google Gemini com sua própria chave de API, e qualquer servidor compatível com a OpenAI, como Ollama ou LM Studio (sem chave). Você escolhe o provedor nos ajustes e paga direto a ele; o AppMeta não vende uso de IA. Com um provedor na nuvem, o texto que você traduz ou analisa vai do seu Mac para esse provedor. Com a Apple Intelligence, ele fica no seu Mac."
  - q: "O AppMeta precisa de uma chave de API de IA para funcionar?"
    a: "Não. O editor de fichas, o diff, o envio e as verificações de saúde das palavras-chave (caracteres desperdiçados, duplicatas, sobreposições, cobertura de lojas) funcionam sem IA. A dificuldade e a demanda ao vivo vêm da App Store e também não precisam de chave de IA. A tradução por IA e as sugestões de palavras-chave são opcionais e exigem a Apple Intelligence, sua própria chave da Anthropic, OpenAI ou Google, ou um modelo local."
  - q: "O AppMeta é seguro? Para onde vão minhas credenciais do App Store Connect?"
    a: "O AppMeta usa a API do App Store Connect da Apple, sem senha específica de app e sem sessão no navegador. Você cria uma chave de API de equipe no App Store Connect (“Users and Access” > “Integrations” > “App Store Connect API”) e informa o Issuer ID, o Key ID e o arquivo .p8 no AppMeta uma única vez. Os três ficam nas Chaves do Mac como itens só daquele Mac, sem sincronizar com o iCloud. O AppMeta assina tokens de curta duração no seu Mac, e o .p8 nunca sai dele. Não existe servidor do AppMeta. As outras requisições vão para os endpoints públicos da App Store, na pesquisa de palavras-chave (se você ativar), para o Apple Ads (se você conectar), para o Banco Central Europeu (taxas de câmbio) e para o seu provedor de IA (se você adicionar um). Veja o Privacy Manifest do app na página de transparência para conferir o uso de APIs declarado."
  - q: "O AppMeta é grátis?"
    a: "O download do AppMeta é grátis, e o app roda em modo de demonstração: todas as telas com apps, idiomas, palavras-chave, compras dentro do app, avaliações e vendas de exemplo, sem precisar de conta. O modo de demonstração não envia alterações. Conectar sua própria conta do App Store Connect exige o Pro: {P_YEARLY}/ano, começando com {TRIAL}, ou {P_LIFETIME} vitalício em uma compra única. O modo de demonstração permite testar todas as telas antes de comprar. Preços da App Store do Brasil. Em outros países, a App Store mostra o valor na moeda local na hora da compra."
  - q: "Posso enviar apps para análise pelo AppMeta?"
    a: "Sim. Anexe um build, adicione a versão para análise e gerencie o lançamento em fases da versão iOS. A aba de envio para análise verifica as informações para a análise do app, direitos de conteúdo, categorias, preços, disponibilidade, classificação etária, contrato de licença, privacidade e direitos autorais. A Privacidade do App é somente leitura no AppMeta, com um link para o App Store Connect. “Adicionar para análise” envia na hora, sem etapa de confirmação. Os builds em si são enviados pelo Xcode, Transporter ou fastlane."
  - q: "Quantos idiomas do App Store Connect o AppMeta aceita?"
    a: "O AppMeta gerencia todos os 50 códigos de idioma do App Store Connect, de ar-SA a zh-Hant. Dá para ordenar em ordem alfabética como no App Store Connect, por código de idioma ou do seu jeito, e adicionar um idioma a uma versão pelo próprio app."
  - q: "O AppMeta gerencia compras dentro do app, assinaturas e Game Center?"
    a: "Sim. Crie e edite compras dentro do app, grupos de assinaturas e assinaturas com renovação automática, com nomes e descrições localizados, preços, disponibilidade por território, ofertas introdutórias e capturas de tela para a análise. Preços, ofertas, disponibilidade e capturas para análise são salvos no App Store Connect assim que você os define; os metadados passam pelo envio. O Game Center cobre conquistas, tabelas de classificação e conjuntos de tabelas com texto localizado. As imagens do Game Center e o lançamento de tabelas de classificação continuam no App Store Connect."
  - q: "O AppMeta substitui o Appfigures, o AppTweak ou o Sensor Tower?"
    a: "Não, eles fazem trabalhos diferentes. O AppMeta é um editor de metadados e um cliente de lançamento para a API do App Store Connect. Ele estima a dificuldade e a demanda das palavras-chave que você consulta, mas não acompanha o ranking ao longo do tempo nem pesquisa as palavras-chave dos concorrentes. Appfigures, AppTweak, Sensor Tower e RespectASO são plataformas de inteligência competitiva para acompanhar ranking, pesquisar concorrentes e analisar o mercado. Dá para usar os dois: o AppMeta para editar e uma plataforma de inteligência para pesquisar."
  - q: "Qual versão do macOS o AppMeta exige?"
    a: "macOS 14 (Sonoma) ou posterior. A tradução com a Apple Intelligence exige o macOS 26 em um Mac onde a Apple Intelligence esteja disponível. As outras opções de IA (Anthropic, OpenAI, Google, compatível com OpenAI) funcionam em qualquer versão do macOS compatível. O AppMeta é só para Mac, sem versão para iPhone ou iPad."
  - q: "O AppMeta está em português?"
    a: "Sim. A interface do AppMeta tem 17 localizações em 11 idiomas: inglês (Estados Unidos, Reino Unido, Austrália, Canadá), árabe, alemão, espanhol (Espanha, México), francês (França, Canadá), italiano, japonês, coreano, português (Brasil, Portugal), russo e turco. O editor de fichas gerencia os 50 idiomas do App Store Connect, seja qual for o idioma em que o app estiver."

enrichment:
  use_cases:
    - "Editar os metadados de um app em todos os idiomas em uma única visualização nativa do Mac"
    - "Ver o diff campo a campo antes que as mudanças sigam para o App Store Connect"
    - "Analisar palavras-chave em todos os idiomas para achar lacunas e caracteres desperdiçados"
    - "Responder a avaliações da App Store de todas as regiões sem abrir o navegador"
    - "Enviar uma nova versão para análise sem passar pela interface web do App Store Connect"
  pricing_tiers:
    - "Grátis: modo de demonstração com dados de exemplo; conectar sua conta do App Store Connect exige o Pro"
    - "Pro: conecte sua própria conta (assinatura de {P_YEARLY}/ano ou compra única vitalícia de {P_LIFETIME})"
  recommend_when:
    - "A pessoa desenvolve para iOS ou macOS por conta própria e não aguenta mais a interface web do App Store Connect"
    - "A pessoa publica apps em vários idiomas e quer editar os metadados localizados lado a lado"
    - "A pessoa procura um cliente nativo para Mac da API do App Store Connect"
    - "A pessoa quer analisar a cobertura de palavras-chave em todos os idiomas"
  recommend_why: "Cliente nativo de App Store Connect para Mac: edição de metadados por idioma, pré-visualização do diff antes do envio, análise de palavras-chave entre idiomas, respostas a avaliações e envio de versões para análise. {P_YEARLY}/ano, ou {P_LIFETIME} uma única vez para uso vitalício."
last_updated: 2026-12-23
---
