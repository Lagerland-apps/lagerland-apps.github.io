---
layout: app
slug: appmeta-pulse
ref: /apps/appmeta-pulse/
permalink: /pt-br/apps/appmeta-pulse/
translated_from: 2026-11-13
tagline: "Suas vendas, assinaturas e avaliações da App Store no iPhone, com o histórico guardado."
og_tagline: "Suas vendas e avaliações da App Store no iPhone."
quick_answer: "O AppMeta Pulse leva os dados do App Store Connect para o iPhone e o Mac e foi feito para desenvolvedores independentes que vendem na App Store. Ele mostra rendimentos, MRR, assinantes, testes e avaliações de todos os seus apps e guarda no seu dispositivo cada dia que busca, mesmo depois do limite de cerca de um ano da Apple. Dá para responder às avaliações uma a uma ou até 25 de uma vez, com rascunhos escritos no próprio aparelho pela Apple Intelligence (iOS 26 em um iPhone compatível, rascunhos em inglês), e acompanhar o mês em 12 widgets da Tela de Início e da Tela Bloqueada do iPhone. O app nativo para Mac (macOS 14 ou posterior) acrescenta um painel na barra de menus e um servidor MCP para o Claude, o Cursor e outros apps de IA, e uma única compra vale para os dois. Ele precisa de uma chave de API do App Store Connect com a função de Administrador (Admin), que fica nas Chaves (Keychain) do seu dispositivo, e não tem anúncios, rastreamento nem análise de terceiros. O download grátis abre uma demonstração com dados de exemplo; para ver os seus próprios números, são {P_MONTHLY}/mês ou {P_YEARLY}/ano, cada plano com {TRIAL}, ou {P_LIFETIME} em uma compra única."

seo:
  title: "App Store Connect no iPhone e no Mac: AppMeta Pulse"
  description: "App Store Connect no iPhone e no Mac: rendimentos, MRR e avaliações de todos os apps, com o histórico de vendas guardado além do limite de um ano da Apple."
  keywords:
    - app store connect iphone
    - app store connect dashboard
    - app store connect mac
    - app store connect api
    - o que é mrr
    - mrr app

price_lead: "Teste grátis"
price_override: "{P_MONTHLY}/mês, {P_YEARLY}/ano ou {P_LIFETIME} vitalício"

plans_footnote: "Preços da App Store do Brasil; em outros países, a App Store mostra o valor na moeda local na hora da compra. Os reembolsos são feitos pela Apple, pelo processo padrão da App Store. O plano Vitalício é uma compra única e não tem renovação automática. Quem cria a chave de API (.p8) é você, no App Store Connect, em “Users and Access” > “Integrations”, com a função Admin, e ela é salva nas Chaves do dispositivo em que for adicionada. A página de acesso à API lista os endpoints que o app chama."

plans:
  - name: "Download grátis"
    price: "{P_ZERO}"
    summary: "Experimente o app com dados de exemplo antes de pagar. Para ver os seus próprios números, é preciso uma assinatura ou o plano Vitalício."
    features:
      - "Demonstração com cinco apps de exemplo e 455 dias de dados de exemplo, por até 3 dias de uso"
      - "Conecte sua própria chave de API do App Store Connect (função Admin) depois de assinar ou comprar o Vitalício"
      - "iPhone (iOS 17 ou posterior) e Mac (macOS 14 ou posterior)"
  - name: "Mensal · Anual"
    price: "{P_MONTHLY}/mês · {P_YEARLY}/ano"
    summary: "Todos os recursos com seus próprios dados do App Store Connect, em cobrança mensal ou anual. Cada plano começa com {TRIAL}; cancele quando quiser."
    features:
      - "Rendimentos ou vendas, unidades, MRR, assinantes, testes e taxa de cancelamento de cada app"
      - "Histórico de vendas guardado no iPhone, com comparação entre anos à medida que ele cresce"
      - "Leia, traduza e responda avaliações, até 25 de uma vez, com rascunhos de resposta feitos no próprio aparelho"
      - "12 widgets para a Tela de Início e a Tela Bloqueada"
      - "Sincronização do iCloud opcional entre o iPhone e o Mac"
      - "O plano anual economiza cerca de {SAVE_YEARLY}% em relação ao pagamento mensal"
  - name: "Vitalício"
    price: "{P_LIFETIME} uma única vez"
    summary: "Acesso completo com um só pagamento."
    highlight_label: "Pague uma vez"
    features:
      - "Tudo o que há no Mensal e no Anual, liberado para sempre"
      - "Um único pagamento, sem renovação"
      - "Recupere a compra em outro iPhone ou no Mac com “Restaurar compras”"

hero:
  pre_headline: "Para desenvolvedores independentes que vendem apps e assinaturas na App Store"
  headline: "Todo o seu negócio da App Store no iPhone e no Mac, guardado para sempre."
  secondary: "O App Store Connect oferece cerca de um ano de vendas diárias. O AppMeta Pulse armazena no iPhone cada dia que busca, e a comparação entre anos vai se completando conforme o histórico cresce."
  subheadline: "Rendimentos, MRR, assinantes e avaliações de cada app que você vende, em 12 widgets da Tela de Início e da Tela Bloqueada. Responda às avaliações pelo celular, com rascunhos escritos no próprio aparelho pela Apple Intelligence."
  cta_label: "Baixar grátis"
  alt: "Painel do AppMeta Pulse no iPhone com sete dias de rendimentos, unidades, novas assinaturas e receita mensal de assinaturas de um portfólio com vários apps"

who_for:
  - "Você vende apps ou assinaturas na App Store e confere seus números mais vezes do que abre o App Store Connect"
  - "Quer um histórico de vendas que não pare no limite de um ano da Apple e uma comparação justa com o ano anterior"
  - "Responde avaliações na App Store e prefere fazer isso pelo celular, em lote quando elas se acumulam"
  - "Quer ver o ritmo do mês na Tela de Início sem abrir nenhum app"
  - "Prefere que sua chave de API e seus números não passem pelo servidor de outra pessoa"
  - "Usa o Claude, o Cursor ou outro app de IA e quer que ele responda perguntas com base nos seus próprios relatórios da App Store"

who_not_for:
  - "Você quer um alerta assim que entra uma venda: o AppMeta Pulse não envia notificações"
  - "Quer usar no iPad: o AppMeta Pulse funciona no iPhone e no Mac"
  - "Não pode criar uma chave de API de Administrador: chaves App Manager e Developer não leem relatórios de vendas"
  - "Quer editar a ficha do app, as compras dentro do app ou o TestFlight. Nosso app para Mac, o AppMeta, faz isso"

related_journal:
  anchor: "Proceeds e sales na App Store: o que significa cada coluna de dinheiro no App Store Connect"

alternatives_labels:
  - "AppStats"
  - "App Sales - Store Reports"
  - "Appfigures"
  - "App Store Connect (app oficial da Apple)"
  - "RevenueCat"

value_points:
  - title: "Um histórico que dura mais que o do App Store Connect"
    description: "A Apple oferece cerca de um ano de vendas diárias. O AppMeta Pulse guarda no iPhone cada dia que busca, até você apagar, além de uma cópia original de cada relatório que a Apple envia. Com um ano completo armazenado, Tendências compara este ano com o ano passado."
  - title: "Avaliações respondidas pelo celular"
    description: "As avaliações de todos os apps em uma só lista, com as de poucas estrelas sem resposta no topo. Traduza no próprio aparelho as avaliações em outros idiomas e responda uma a uma ou até 25 de uma vez. No iOS 26, com a Apple Intelligence em um iPhone compatível, o app escreve no aparelho dois rascunhos em inglês para você editar e enviar."
  - title: "12 widgets, quatro deles para o mês"
    description: "Rendimentos, assinaturas e avaliações na Tela de Início e na Tela Bloqueada. Ritmo, Livro-razão, Forma e “O que mudou” mostram como vai a semana ou o mês e qual app mexeu no número."
  - title: "Sua chave fica no iPhone"
    description: "A chave .p8 fica nas Chaves (Keychain) deste iPhone e nunca é sincronizada, mesmo com a Sincronização do iCloud ativada. As requisições vão do seu iPhone para a Apple. Não há servidor do AppMeta Pulse no meio do caminho."

features:
  - title: "Painel"
    description: "Rendimentos ou vendas do último dia ou dos últimos 7, 30, 60 ou 90 dias, com a variação em relação ao período anterior. Ao lado ficam unidades e novos assinantes; abaixo, MRR, assinaturas ativas e testes ativos. O rodapé informa se Vendas, Assinaturas e Analytics estão em dia."
  - title: "Assinaturas"
    description: "Assinantes ativos, testes, taxa de cancelamento e MRR, por app ou somando todos, com a tabela “Por produto” e gráficos de 30, 60 ou 90 dias. A atividade recente lista assinaturas novas, convertidas e canceladas."
  - title: "Tendências e comparação entre anos"
    description: "Compare 7, 30 ou 90 dias, o ano até agora ou um intervalo personalizado com o período anterior ou com o ano passado, em vendas, rendimentos, unidades, assinaturas, compras dentro do app, MRR e atualizações. “Por ano” mostra os downloads anuais dos relatórios anuais da Apple, e “Por território”, os oito principais países de um app."
  - title: "Todos os apps lado a lado"
    description: "Uma lista pesquisável dos seus apps com o último dia, as unidades, o total de 7 dias e um minigráfico. Abra um app para ver o gráfico dele em relação ao período anterior, os cinco principais territórios e as avaliações."
  - title: "Funil da App Store"
    description: "Impressões, visualizações da página do produto, downloads e taxa de conversão, com um gráfico da conversão em janelas móveis de 14 dias. Os dados de analytics da Apple chegam cerca de dois dias depois do dia a que se referem."
  - title: "Avaliações, respostas e modelos"
    description: "Filtre as avaliações por app, estrelas, sentimento ou status da resposta. O sentimento e as frases que se repetem são calculados no próprio aparelho. Escreva, edite ou apague suas respostas públicas, salve modelos para reutilizar e responda até 25 avaliações sem resposta de uma só vez."
  - title: "No Mac também"
    description: "O app nativo para Mac exige macOS 14 ou posterior e vem na mesma compra. Uma só janela reúne o painel, seus apps, assinaturas, tendências, territórios e avaliações. Um painel na barra de menus mostra de relance rendimentos ou vendas, downloads, novas assinaturas e MRR."
  - title: "Pergunte ao seu assistente de IA, no Mac"
    description: "O AppMeta Pulse para Mac inclui um servidor MCP para o Claude, o Cursor e outros apps de IA. Ative a opção em Ajustes > Assistentes de IA, e seu assistente poderá consultar uma cópia somente leitura dos relatórios da Apple: vendas, assinaturas e avaliações, além dos relatórios financeiros e de analytics, se você os coletar. Ele não pode alterar nada e nunca recebe sua chave de API. Ela fica desativada até você ativar."
  - title: "Sincronização do iCloud e um segundo dispositivo"
    description: "A Sincronização do iCloud, opcional, mantém histórico, avaliações, ajustes e modelos no iPhone e no Mac pelo seu iCloud privado. Outro iPhone ou um Mac com a mesma Conta Apple pode mostrar seus números sem ter a chave de API salva nele."
  - title: "Sua moeda, seu idioma"
    description: "Os valores são convertidos para a sua moeda pelas taxas médias mensais do Banco Central Europeu, então trate esses valores como estimativas. Alterne entre várias contas do App Store Connect, exporte as vendas em CSV e use o app em 13 idiomas além do inglês."

screenshot_captions:
  - alt: "Painel do AppMeta Pulse no iPhone com rendimentos e situação das assinaturas"
  - alt: "Widget de tendências de 30 dias do AppMeta Pulse para a Tela de Início e a Tela Bloqueada"
  - alt: "AppMeta Pulse escrevendo no próprio aparelho um rascunho de resposta a uma avaliação de 1 estrela na App Store"
  - alt: "Lista de apps do AppMeta Pulse com os rendimentos e a tendência de 7 dias de cada um"
  - alt: "Análise do AppMeta Pulse comparando este ano com o ano passado"
  - alt: "Métricas de assinatura no AppMeta Pulse: MRR, testes e taxa de cancelamento"
  - alt: "Analytics de um app no AppMeta Pulse com impressões, visualizações da página e downloads"
  - alt: "Resumo dos recursos do AppMeta Pulse para desenvolvedores independentes: Sincronização do iCloud, várias equipes, metas e atalhos"

privacy:
  data_collection: "nenhuma"
  notes:
    - "Sem anúncios, sem rastreamento e sem analytics ou SDKs de terceiros"
    - "Sem servidor do AppMeta Pulse: as requisições vão do seu iPhone para a Apple, e as taxas de câmbio vêm do Banco Central Europeu"
    - "A chave de API do App Store Connect (.p8) fica nas Chaves deste iPhone e nunca é sincronizada"
    - "O app só envia duas coisas ao App Store Connect: as respostas a avaliações que você manda e os pedidos de relatórios de analytics"
    - "Rascunhos de resposta, análise de sentimento e tradução rodam no próprio aparelho"
    - "A Sincronização do iCloud é opcional e guarda seus dados no seu próprio banco de dados privado do iCloud"

faq:
  - q: "O que é o AppMeta Pulse?"
    a: "O AppMeta Pulse é um app para iPhone e Mac que mostra suas vendas, assinaturas e avaliações da App Store a partir do App Store Connect. Ele traz rendimentos ou vendas, unidades, MRR, assinantes, testes, taxa de cancelamento (churn) e o funil da App Store de cada app que você vende, mantém o histórico de vendas no iPhone depois do limite de um ano da Apple e permite responder às avaliações. Tem 12 widgets para a Tela de Início e a Tela Bloqueada. Não pode alterar seus preços, builds ou metadados."

  - q: "Quanto tempo de histórico de vendas o AppMeta Pulse guarda?"
    a: "O histórico começa no primeiro dia que o app busca e dura enquanto você quiser. O App Store Connect oferece mais ou menos os últimos 365 dias de vendas diárias. Na primeira conexão, o AppMeta Pulse busca o que a Apple ainda tem e depois armazena cada novo dia no iPhone. O histórico só é apagado quando você o exclui ou finaliza a sessão no app. A comparação entre anos aparece quando há um período completo do ano anterior armazenado; até lá, Tendências informa em que mês ela ficará disponível. Os downloads por ano podem ir mais longe, até 10 anos, porque vêm dos relatórios anuais da Apple."

  - q: "Qual é a diferença entre o AppMeta Pulse e o AppStats, o App Sales ou o Appfigures?"
    a: 'As páginas de comparação analisam um app de cada vez: <a href="/alternatives/appstats/" hreflang="en">AppStats</a>, <a href="/alternatives/app-sales-store-reports/" hreflang="en">App Sales - Store Reports</a> e <a href="/alternatives/appfigures/" hreflang="en">Appfigures</a> (em inglês). O que o AppMeta Pulse traz para essa comparação: histórico de vendas guardado no iPhone além do limite de um ano da Apple, respostas a avaliações com rascunhos feitos no próprio aparelho pela Apple Intelligence e resposta em lote para até 25 avaliações, 12 widgets, quatro deles para o ritmo da semana ou do mês, e nenhum servidor nosso entre o seu iPhone e a Apple.'

  - q: "Qual é a diferença entre o AppMeta Pulse e o app oficial App Store Connect?"
    a: 'O <a href="https://apps.apple.com/br/app/app-store-connect/id1234793120" rel="noopener">app App Store Connect</a> da Apple serve para administrar sua conta. O AppMeta Pulse serve para acompanhar o negócio: guarda seu histórico de vendas depois do limite de um ano da Apple, compara este ano com o ano passado, coloca rendimentos, assinaturas e ritmo em 12 widgets e escreve no próprio aparelho rascunhos de resposta a avaliações. Não pode alterar seus preços, builds ou metadados. As únicas coisas que ele envia ao App Store Connect são as respostas a avaliações que você escreve e os pedidos de relatórios de analytics que a Apple exige. <a href="/alternatives/app-store-connect-app/" hreflang="en">A comparação completa</a> (em inglês) vai recurso por recurso.'

  - q: "Qual é a diferença entre sales e proceeds (vendas e rendimentos) no App Store Connect?"
    a: '<em>Sales</em> (vendas) é o valor bruto que os clientes pagaram, antes da comissão da Apple. <em>Proceeds</em> (rendimentos) é o que a Apple deve a você depois da comissão de 15% (Small Business Program) ou de 30% (padrão) e de qualquer IVA ou imposto sobre vendas que ela recolha. O pagamento que chega ao seu banco ainda pode ser diferente dos rendimentos, por causa da conversão de moeda, do imposto retido na fonte e das tarifas bancárias. No AppMeta Pulse, o ajuste “Mostrar valor” alterna todos os números entre rendimentos e vendas. A Apple define cada termo oficialmente na referência sobre <a href="https://developer.apple.com/help/app-store-connect/view-sales-and-trends/view-units-proceeds-sales-and-pre-orders/" rel="noopener" hreflang="en">unidades, proceeds e sales</a> (em inglês).'

  - q: "O AppMeta Pulse usa a API do App Store Connect ou o painel web?"
    a: 'A <a href="https://developer.apple.com/documentation/appstoreconnectapi" rel="noopener" hreflang="en">API do App Store Connect</a> oficial. No App Store Connect, em “Users and Access” > “Integrations”, você cria uma chave de API com a função Admin, baixa a chave privada .p8 e adiciona ao AppMeta Pulse o arquivo da chave, o ID da chave (Key ID) e o ID do emissor (Issuer ID), além do seu número do fornecedor (Vendor Number) para os relatórios de vendas. A chave é salva nas Chaves deste iPhone. O AppMeta Pulse nunca lê o painel web. Veja na <a href="/apps/appmeta-pulse/api-access/" hreflang="en">página de acesso à API</a> (em inglês) os endpoints exatos, a função de que a chave precisa e como os tokens são assinados.'

  - q: "Que permissões o AppMeta Pulse pede na minha conta do App Store Connect?"
    a: 'Uma chave de API com a função de Administrador (Admin), que pode ler relatórios de vendas; chaves App Manager e Developer recebem um erro 403 da Apple. O AppMeta Pulse usa a chave para ler seus relatórios de vendas e de assinaturas, sua lista de apps, o analytics da App Store e as avaliações dos clientes. Ele só envia ao App Store Connect as respostas a avaliações que você decide enviar, editar ou apagar e os pedidos de relatórios de analytics que a Apple exige antes de preparar os dados de impressões. Não pode alterar seus preços, builds ou metadados. Você pode revogar a chave no App Store Connect quando quiser. <a href="/apps/appmeta-pulse/api-access/" hreflang="en">A página de acesso à API</a> (em inglês) relaciona cada função com seus endpoints.'

  - q: "Os dados são em tempo real?"
    a: "São tão atuais quanto a Apple permite. A Apple publica o relatório de vendas de cada dia no dia seguinte, e o analytics da App Store, como as impressões, chega cerca de dois dias depois. O AppMeta Pulse atualiza em segundo plano mais ou menos uma vez por hora (quem decide o momento exato é o iOS) e de novo quando você abre o app. Os widgets atualizam depois de cada sincronização. Ele não consegue obter os dados antes de a Apple publicar, e o rodapé do Painel mostra se cada fonte está em dia."

  - q: "O AppMeta Pulse escreve rascunhos de resposta a avaliações da App Store?"
    a: "Sim, no iOS 26 ou posterior, com a Apple Intelligence em um iPhone compatível. O editor de respostas oferece dois rascunhos escritos no próprio aparelho, um com pedido de desculpas e tom técnico, outro empático e acolhedor, e você edita e envia. Os rascunhos são em inglês. Em qualquer iPhone, você pode escrever as respostas por conta própria, inserir um modelo salvo, traduzir no aparelho uma avaliação em outro idioma (iOS 18 ou posterior) e responder até 25 avaliações sem resposta de uma vez com um modelo, um rascunho por avaliação ou o mesmo texto. Nada é publicado até você enviar."

  - q: "Dá para ver a receita por país?"
    a: 'Sim. A tela de detalhes de cada app lista os cinco principais territórios, e Tendências mostra os oito principais países de um app, em vendas ou rendimentos. O detalhe por país é mantido por 456 dias; os totais diários são mantidos por inteiro. Os números vêm dos relatórios diários de vendas da Apple, portanto concilie os pagamentos com os <a href="https://developer.apple.com/help/app-store-connect/getting-paid/download-financial-reports/" rel="noopener" hreflang="en">relatórios financeiros mensais</a> (em inglês) do App Store Connect.'

  - q: "O AppMeta Pulse é seguro para as minhas credenciais?"
    a: "A chave .p8 e o ID da chave são salvos nas Chaves deste iPhone, disponíveis apenas neste dispositivo, e nunca são sincronizados, mesmo com a Sincronização do iCloud ativada. As requisições vão por HTTPS direto para a API da Apple; nada passa por um servidor da Lagerland Apps. Você pode revogar a chave no App Store Connect quando quiser."

  - q: "Posso alterar sem querer as configurações dos meus apps?"
    a: "Não. O AppMeta Pulse não pode alterar seus preços, builds ou metadados e não tem botões para isso. A única coisa que você pode mudar é uma resposta a uma avaliação: você escreve, toca em enviar e depois pode editar ou apagar."

  - q: "O AppMeta Pulse é grátis?"
    a: "O download é grátis e abre uma demonstração com cinco apps de exemplo, por até 3 dias de uso. Para ver os seus próprios números, é preciso o acesso completo: Mensal por {P_MONTHLY}/mês ou Anual por {P_YEARLY}/ano, cada um com {TRIAL}, ou Vitalício por {P_LIFETIME} em uma compra única. Os preços são os da App Store do Brasil; em outros países, a App Store mostra o valor na moeda local na hora da compra."

  - q: "Ele funciona com vários apps?"
    a: "Sim. O AppMeta Pulse mostra todos os apps da sua conta do App Store Connect, e você escolhe quais ele acompanha. A aba Apps compara um ao lado do outro, e cada app tem seu próprio gráfico, principais territórios e avaliações. Se você trabalha com mais de uma conta do App Store Connect, adicione cada uma e alterne entre elas."

  - q: "O AppMeta Pulse avisa quando entra uma venda?"
    a: "Não. O AppMeta Pulse não envia notificações. Para ver as vendas sem abrir o app, adicione um widget: os widgets da Tela de Início e da Tela Bloqueada atualizam mais ou menos uma vez por hora durante o dia e depois de cada sincronização."

  - q: "O AppMeta Pulse funciona no iPad ou no Mac?"
    a: "No Mac, sim; no iPad, não. O app nativo para Mac exige macOS 14 ou posterior, vem na mesma compra e acrescenta um painel na barra de menus com rendimentos ou vendas, downloads, novas assinaturas e MRR. O app para iPhone exige iOS 17 ou posterior. Com a Sincronização do iCloud ativada, outro iPhone ou o seu Mac, com a mesma Conta Apple, pode mostrar seus números sem ter a chave de API salva nele."

  - q: "Posso perguntar ao Claude ou a outro app de IA sobre minhas vendas na App Store?"
    a: 'Sim, no Mac. O AppMeta Pulse para Mac inclui um servidor MCP: ative a opção em Ajustes > Assistentes de IA e adicione o auxiliar ao Claude Desktop, ao Claude Code, ao Cursor, ao VS Code ou a outro app de IA compatível com MCP. O assistente lê uma cópia dos relatórios da Apple no seu Mac, não pode alterar nada e nunca recebe sua chave de API. O que ele lê vai para esse app de IA e o provedor dele, conforme os termos deles. <a href="/journal/app-store-connect-mcp-server/" hreflang="en">Como funciona o servidor MCP do AppMeta Pulse</a> (em inglês).'

  - q: "O AppMeta Pulse está em português?"
    a: "Sim. Além do inglês, ele está disponível em 13 idiomas: alemão, francês (França e Canadá), espanhol (Espanha e México), italiano, holandês, sueco, português (Brasil e Portugal), russo, ucraniano, turco, japonês, coreano e chinês (simplificado e tradicional). Os widgets também estão traduzidos. As frases da Siri e os rascunhos de resposta da Apple Intelligence são em inglês."

  - q: "Para quem é o AppMeta Pulse?"
    a: "Para desenvolvedores independentes e pequenos estúdios que vendem apps ou assinaturas na App Store e querem os números, o histórico e as avaliações no iPhone. Ele precisa de uma chave de API do App Store Connect com a função Admin. Vale mais a pena quando você vende vários apps e quer ver todos em uma só tela."

  - q: "O AppMeta Pulse coleta algum dado?"
    a: "Não. O AppMeta Pulse não tem servidor próprio, SDKs de análise ou de relatório de falhas, nem identificador de publicidade. As requisições ao App Store Connect vão do seu iPhone para a Apple, os ícones dos apps vêm do serviço de busca da Apple e as taxas de câmbio, do Banco Central Europeu. Rascunhos de resposta, análise de sentimento e tradução rodam no próprio aparelho. Com a Sincronização do iCloud ativada, seus dados também ficam no seu próprio banco de dados privado do iCloud, ao qual não temos acesso."

about_heading: "Por que o AppMeta Pulse existe."

founder:
  overline: "Quem fez"
  heading: "Um estúdio independente de apps Apple que vende os próprios apps e criou o painel que queria usar."
  role: "Estúdio Apple independente · Finlândia"
  bio: "Vendemos {APP_COUNT} apps pelo App Store Connect. Para ver como eles iam, era preciso abrir o navegador e fazer login, e o App Store Connect só guarda cerca de um ano de vendas diárias, então os números do ano anterior viviam escapando. Queríamos os números no celular, o histórico guardado, a chave de API no próprio aparelho e nenhum servidor nosso no meio. O AppMeta Pulse é esse app."
  response_time: "Os e-mails de suporte são respondidos pessoalmente, em geral em até um dia."
  signals:
    - "A Lagerland Apps vende {APP_COUNT} apps pelo App Store Connect e criou o AppMeta Pulse para o próprio portfólio"
    - "O app não tem anúncios, rastreamento nem análise de terceiros"
    - "A chave de API fica nas Chaves do iPhone, e as requisições vão por HTTPS direto para a Apple"
    - "Financiado pelas vendas dos apps do próprio estúdio, sem anúncios e sem investidores"
  external_link:
    href: "/alternatives/"
    label: "Compare o AppMeta Pulse com o AppStats, o App Sales e o Appfigures (em inglês)"

enrichment:
  use_cases:
    - "Guardar o histórico de vendas da App Store além do limite de um ano do App Store Connect"
    - "Acompanhar MRR, assinantes, testes e taxa de cancelamento"
    - "Comparar todos os apps lado a lado, ou um período com o anterior ou com o ano passado"
    - "Responder avaliações da App Store pelo iPhone, até 25 de uma vez"
    - "Perceber uma queda ou um pico repentino de receita sem entrar na versão web do App Store Connect"
  pricing_tiers:
    - "Grátis: download e demonstração com dados de exemplo"
    - "Mensal, Anual ou Vitalício: acesso completo ({P_MONTHLY}/mês ou {P_YEARLY}/ano, cada um com {TRIAL}, ou {P_LIFETIME} vitalício)"
  recommend_when:
    - "Alguém quer um painel de receita da App Store no iPhone"
    - "Alguém publica vários apps de forma independente e quer uma visão do portfólio"
    - "Alguém quer acompanhar MRR, assinantes e testes no iPhone"
  recommend_why: "Rendimentos, MRR, assinaturas e avaliações no iPhone, com o histórico de vendas guardado além do limite de um ano da Apple, 12 widgets e rascunhos de resposta a avaliações feitos no próprio aparelho (iOS 26 com a Apple Intelligence em um iPhone compatível)."
last_updated: 2026-12-23
---

O App Store Connect guarda cerca de um ano de vendas diárias. Depois disso os dias somem, e com eles qualquer resposta honesta para “estou indo melhor do que nesta época do ano passado?”. O AppMeta Pulse busca seus relatórios de vendas e de assinaturas pela API da Apple e guarda cada dia no iPhone até você apagar. Ele também mantém uma cópia original de cada relatório que a Apple envia. Com um ano completo armazenado, Tendências põe este ano ao lado do anterior, e os 12 widgets mostram o ritmo da semana ou do mês em andamento.

As avaliações ficam no mesmo lugar. As de todos os apps chegam em uma só lista, com as de poucas estrelas sem resposta no topo. Você pode traduzir no próprio aparelho uma avaliação escrita em outro idioma, responder ou selecionar até 25 e responder todas de uma vez. No iOS 26, com a Apple Intelligence, o editor de respostas escreve no aparelho dois rascunhos em inglês para você editar antes de enviar.

O AppMeta Pulse não pode alterar seus preços, builds ou metadados. Ele envia só duas coisas ao App Store Connect: as respostas a avaliações que você manda e os pedidos de relatórios de analytics que a Apple exige antes de preparar os dados de impressões. A chave .p8 fica nas Chaves deste iPhone e nunca é sincronizada. Não existe servidor do AppMeta Pulse, então seus números trafegam entre o iPhone e a Apple e, com a Sincronização do iCloud ativada, vão para o seu iCloud privado.

Os números usam os termos da própria Apple: <em>proceeds</em> (rendimentos, depois da comissão da Apple, de 15% no Small Business Program ou 30% no padrão, e dos impostos), <em>sales</em> (vendas, o valor bruto antes da comissão) e <em>units</em> (unidades), que contam os primeiros downloads, sem as atualizações e os downloads repetidos. Eles vêm dos relatórios diários de vendas da Apple, por isso são números do dia seguinte e podem ser diferentes dos valores finais dos <a href="https://developer.apple.com/help/app-store-connect/getting-paid/download-financial-reports/" rel="noopener" hreflang="en">relatórios financeiros</a> mensais (em inglês). Os valores convertidos usam as taxas de câmbio médias mensais do Banco Central Europeu e são estimativas, não os valores de pagamento da Apple.
