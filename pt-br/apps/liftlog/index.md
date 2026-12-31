---
lang: pt-br
layout: app
slug: liftlog
ref: /apps/liftlog/
permalink: /pt-br/apps/liftlog/
translated_from: 2026-12-30
tagline: "Diário de treino: você paga uma vez e ele é seu."
og_tagline: "Diário de treino com pagamento único."
quick_answer: "O LiftLog é um app de treino de academia para iPhone, com pagamento único: 7 dias grátis sem cartão e depois uma compra de {P_IAP:Minimum} a {P_IAP:Patron}, sem assinatura e com o Compartilhamento Familiar ativado. Ele preenche cada série com os dados da sua última sessão, inicia sozinho o cronômetro de descanso e avisa na hora quando você bate um recorde pessoal. Traz 1.500 exercícios com demonstrações animadas, 40 programas prontos que podem sugerir sua próxima carga e 10 widgets para a Tela de Início e a Tela Bloqueada. Seus treinos ficam no seu iPhone, sem conta e sem análise de uso."

price_override: "7 dias de teste grátis e, depois, de {P_IAP_MIN} a {P_IAP_MAX} uma única vez (você escolhe o nível)"

plans_footnote: "Os preços indicados são os da App Store do Brasil. Em outros países, a App Store mostra na hora da compra o preço na sua moeda. A Apple cuida dos reembolsos pelo processo normal da App Store. Os quatro níveis são compras únicas do mesmo app, nada é renovado e o Compartilhamento Familiar fica ativado, então uma compra cobre seu grupo familiar."
pricing_note: "Não há assinatura para cancelar. Você tem 7 dias grátis sem cartão e depois faz um único pagamento, no nível que escolher."

plans:
  - name: "Teste gratuito"
    price: "{P_ZERO} / 7 dias"
    summary: "O app inteiro por uma semana, sem cartão cadastrado."
    features:
      - "Registro de treinos, programas e sugestões de peso inteligentes"
      - "Todos os 1.500 exercícios e o catálogo de 40 programas"
      - "Widgets, Siri e exportação para o app Saúde"
      - "Se você não comprar, seu histórico continua disponível para ler e exportar"
  - name: "Justo"
    price: "{P_IAP:Minimum} uma vez"
    summary: "O nível de entrada. O app completo, pago uma única vez."
    features:
      - "Tudo do teste, para sempre"
      - "Atualizações futuras incluídas"
      - "Compartilhamento Familiar"
      - "Sem assinatura e sem renovação"
  - name: "Bom"
    price: "{P_IAP:Suggested} uma vez"
    summary: "O mesmo app por um preço maior, para quem quer contribuir mais."
    features:
      - "Tudo do Justo"
      - "A diferença ajuda a financiar o desenvolvimento"
  - name: "Generoso"
    highlight_label: "Nossa escolha"
    price: "{P_IAP:Supporter} uma vez"
    summary: "O mesmo app, de novo. Uma parte maior vai para o desenvolvimento."
    features:
      - "Tudo do Bom"
      - "A diferença ajuda a financiar o desenvolvimento"
  - name: "Mecenas"
    price: "{P_IAP:Patron} uma vez"
    summary: "O nível mais alto, para quem levanta peso e quer apoiar o trabalho."
    features:
      - "Tudo do Generoso"
      - "O mesmo app: não há recursos exclusivos do Mecenas"

seo:
  title: "App de treino de academia sem assinatura | LiftLog"
  description: "App de treino de academia para iPhone: 1.500 exercícios, 40 programas, cronômetro de descanso e recordes. 7 dias grátis, pagamento único, sem assinatura."
  keywords:
    - app de treino academia
    - ficha de treino academia
    - diário de treino
    - app para anotar treinos e cargas
    - app para anotar cargas academia
    - app de musculação
    - app de treino sem assinatura

hero:
  pre_headline: "Para quem treina com pesos e quer um registro rápido, sem mensalidade"
  headline: "App de treino de academia sem assinatura: você paga uma vez."
  secondary: "Quando você chega à barra, o peso e as repetições da última vez já estão na linha."
  subheadline: "Toque no ✓ para registrar a série, e o cronômetro de descanso começa sozinho. Siga um dos 40 programas prontos, que sugerem sua próxima carga, ou monte o seu. Teste tudo grátis por 7 dias sem cartão e depois pague uma única vez."
  cta_label: "Teste 7 dias grátis, sem cartão"
  alt: "Treino no LiftLog no iPhone: linhas de séries de supino, duas séries marcadas e, acima delas, a última sessão com 100 kg × 5"

who_for:
  - "Você levanta peso (força, fisiculturismo ou treino no estilo powerlifting) e quer registrar uma série sem brigar com o celular"
  - "Você quer uma ficha de treino pronta e prefere carregar um programa a digitar um"
  - "Chega de mensalidades e contas: você quer pagar uma vez por um app que continua funcionando offline"
  - "Você quer ver sua sequência, sua semana e a próxima sessão na Tela de Início, na Tela Bloqueada ou pela Siri"
  - "Você gostaria de ler os nomes dos exercícios e o passo a passo no seu idioma"

who_not_for:
  - "Você quer registrar séries no Apple Watch, ou quer contagem automática de repetições ou frequência cardíaca"
  - "Seu registro precisa estar no iPad ou no Mac, ou ser sincronizado entre aparelhos"
  - "Você quer feed social, amigos ou um treinador com IA que monte seus treinos"
  - "Você quer usar o app por tempo indeterminado sem pagar: depois dos 7 dias de teste, registrar novos treinos exige a compra única"

plateau_disclosure:
  title: "Como o LiftLog identifica um recorde pessoal e sugere sua próxima carga"
  rule: "Um recorde pessoal é medido em relação ao histórico do seu 1RM estimado naquele exercício. Você escolhe a fórmula em Ajustes: Adaptativa (recomendada), Brzycki ou Epley. A página de cada exercício guarda seus recordes pessoais (1RM estimado, melhor série e melhor volume) e seus recordes de repetições. Quando um exercício de um programa tem um esquema de progressão (dupla progressão, linear, % do máximo de treino ou RPE / RIR), o LiftLog preenche cada série pendente com o peso que o programa prescreve. Depois do treino, uma revisão de progressão marca cada um desses exercícios como Progrediu, Mantém, Falhou ou Descarga."
  what_it_does_not_do: "Séries de aquecimento nunca contam para recordes pessoais e não iniciam o cronômetro de descanso. O RPE é adicionado ao editar uma série depois do treino, não na linha da série em andamento, então o esquema RPE só funciona quando você o informa. O LiftLog não conta repetições, não lê a frequência cardíaca e não dá orientação médica."
  notes:
    - "As sugestões de peso inteligentes vêm ativadas por padrão. Dá para desativar com um botão em Ajustes."
    - "Os gráficos de 1RM estimado, volume e RPE médio de cada exercício aparecem quando você tem duas sessões."
    - "A força relativa mostra a carga de um exercício como múltiplo do seu peso corporal, depois que você registra o peso."
    - "Os valores de calorias enviados ao app Saúde são estimativas."

training_vocabulary:
  collapse_by_default: true
  intro: "O LiftLog usa os termos que o treino programado já usa: dupla progressão e progressão linear, máximo de treino, RPE, supersets e descargas (deload)."
  groups:
    - heading: "Programação do treino"
      items:
        - "Progressão por exercício: dupla progressão, linear, % do máximo de treino ou RPE / RIR"
        - "40 programas prontos: 20 de força, 17 de hipertrofia e 3 gerais, de 10 para iniciantes a 8 avançados"
        - "Filtre o catálogo por objetivo, dias por semana e equipamento"
        - "Um programa ativo por vez, para você sempre saber qual é o próximo treino"
        - "Uma revisão de progressão depois do treino: Progrediu, Mantém, Falhou ou Descarga"
    - heading: "Séries e carga"
      items:
        - "Séries efetivas, séries de aquecimento, aquecimentos cronometrados e séries cronometradas para pranchas e isometrias"
        - "Supersets, ou superséries (dois exercícios), e séries gigantes (três ou mais), com o foco passando para o próximo exercício"
        - "Descanso por exercício: opções prontas de 30 segundos a 5 minutos, ou ajuste fino de 10 a 600 segundos"
        - "Calculadora de anilhas: as anilhas de cada lado da barra, com os avisos “Somente a barra” e “Não exato”"
        - "RPE de 1 a 10, opcional, adicionado ao editar uma série registrada"
    - heading: "Corpo e equilíbrio"
      items:
        - "Peso corporal, além de cintura, peito, braços, coxas, quadril e pescoço"
        - "Força relativa: a carga de um exercício como múltiplo do peso corporal"
        - "Cobertura muscular: número de séries dos seus 8 principais músculos em 30 dias"
        - "Filtros da biblioteca por 23 grupos musculares e por equipamento"
    - heading: "Análises"
      items:
        - "1RM estimado com Adaptativa, Brzycki ou Epley"
        - "Recordes pessoais e recordes de repetições em todos os exercícios"
        - "Os últimos 30 dias comparados com os 30 anteriores"
        - "Mapa de calor de atividade e duração do treino em 3 meses"
        - "Sessões por exercício nos últimos 90 dias"

comparison_table:
  intro: "O LiftLog comparado aos apps de musculação para iPhone mais buscados: modelo de preço, o que você precisa ceder para usar cada um e se o seu histórico de treino continua sendo seu."
  competitors:
    - "LiftLog"
    - "Strong"
    - "Hevy"
    - "Fitbod"
  rows:
    - feature: "Modelo de preço"
      values:
        - "Compra única, de {P_IAP:Minimum} a {P_IAP:Patron}"
        - "Grátis + Pro por assinatura ou vitalício"
        - "Grátis + Pro por assinatura ou vitalício"
        - "Só assinatura"
    - feature: "Teste grátis sem cartão"
      values:
        - "✓ 7 dias, sem cartão"
        - "Plano grátis (rotinas limitadas)"
        - "Plano grátis"
        - "Teste com cartão"
    - feature: "Conta obrigatória"
      values:
        - "Não"
        - "Sim, o cadastro vem primeiro"
        - "Sim, o cadastro vem primeiro"
        - "Sim"
    - feature: "Rastreamento de terceiros"
      values:
        - "Nenhum"
        - "Análise de uso padrão"
        - "Análise de uso padrão"
        - "Análise de uso padrão"
    - feature: "Programas e progressão de carga"
      values:
        - "40 programas; pesos sugeridos por exercício"
        - "Manual, por rotinas"
        - "Manual, por rotinas"
        - "Progressão automática com IA"
    - feature: "1RM estimado + recordes de repetições"
      values:
        - "✓ Adaptativa, Brzycki ou Epley"
        - "✓ Pro"
        - "✓"
        - "✓"
    - feature: "Registro no Apple Watch"
      values:
        - "Não"
        - "Sim"
        - "Sim"
        - "Sim"
    - feature: "Feed social / rankings"
      values:
        - "Nenhum"
        - "Limitado"
        - "Sim (recurso central)"
        - "Limitado"
    - feature: "Histórico de treino depois que você para de pagar"
      values:
        - "Pode ser lido e exportado, mesmo que você nunca compre"
        - "A versão grátis continua salvando treinos; 3 rotinas personalizadas"
        - "A versão grátis continua utilizável; o histórico completo exige o Pro"
        - "Perdido quando a assinatura termina"
  footnote: "As informações sobre os concorrentes refletem recursos documentados publicamente em 2026. Os modelos de preço foram conferidos na App Store dos EUA em 29 de outubro de 2026, e o que o Strong e o Hevy mantêm nas versões grátis, em 30 de dezembro de 2026. No LiftLog você escolhe o nível uma única vez: {P_IAP:Minimum} Justo, {P_IAP:Suggested} Bom, {P_IAP:Supporter} Generoso ou {P_IAP:Patron} Mecenas. A App Store é a fonte oficial dos preços atuais."

value_points:
  - title: "Pague uma vez. É seu."
    description: "Use tudo grátis por 7 dias, sem cartão cadastrado. Depois compre o LiftLog uma única vez no nível que escolher, de {P_IAP:Minimum} a {P_IAP:Patron}. Todos os níveis desbloqueiam o mesmo app, nada é renovado e o Compartilhamento Familiar cobre seu grupo familiar. Se você nunca comprar, seu histórico, gráficos e exportações continuam abertos para você."
  - title: "Feito para o minuto entre as séries"
    description: "Peso e repetições entram em um teclado fixo que nunca cobre a série em andamento. Cada linha mostra o que você levantou da última vez, e a próxima série já vem preenchida com a sua última série efetiva. Marque como feita e o cronômetro de descanso começa."
  - title: "Programas que dizem quanto levantar"
    description: "Carregue um dos 40 programas prontos, com séries, repetições e descanso já definidos, ou monte o seu. Com um esquema de progressão em um exercício, o LiftLog preenche o próximo peso que o programa pede."
  - title: "Seu treino fica no seu iPhone"
    description: "Não há conta para criar. O LiftLog não tem ferramentas de análise, anúncios nem SDKs de terceiros e funciona totalmente offline. Exporte tudo em JSON ou CSV quando quiser."

features:
  - title: "Um registro que começa de onde você parou"
    description: "Comece com uma sessão vazia, um dos seus três treinos mais recentes, um dia de programa ou o botão “Repetir último” no Início. Cada linha de série mostra os números da última sessão, como 80×8, e um toque no ✓ confirma a série. Séries de aquecimento e séries cronometradas para pranchas e isometrias já vêm incluídas."
  - title: "Um cronômetro de descanso que funciona sozinho"
    description: "Registrar uma série efetiva inicia o cronômetro de descanso. Some ou tire 15 segundos, ou pule. Ele continua em segundo plano, termina com um som e um retorno tátil e pode enviar a notificação “Descanso concluído” se você tiver saído do app. Cada exercício pode ter o próprio descanso, de 30 segundos a 5 minutos."
  - title: "40 programas prontos, além dos seus"
    description: "“Procurar modelos” reúne 40 programas baseados em rotinas conhecidas, como StrongLifts 5×5, Starting Strength e 5/3/1, com filtros por objetivo, dias por semana e equipamento. “Usar este programa” copia um para a sua lista com séries, repetições e descanso configurados. Monte os seus com supersets, séries gigantes e séries cronometradas, e escolha um programa ativo para o próximo treino estar sempre pronto."
  - title: "Sugestões de peso inteligentes"
    description: "Dê a um exercício de um programa um esquema de progressão (dupla progressão, linear, % do máximo de treino ou RPE / RIR) e cada série chega com o peso a levantar. Depois do treino, a revisão de progressão mostra quais exercícios progrediram, se mantiveram, falharam ou precisam de uma descarga."
  - title: "Recordes pessoais no momento em que acontecem"
    description: "Quando uma série supera o histórico do seu 1RM estimado, um selo de recorde mostra a melhora, a linha brilha e o celular dá um retorno tátil de sucesso. Depois, “Treino concluído” lista duração, séries, volume e novos recordes, e “Salvar imagem” transforma o resumo em um card para compartilhar."
  - title: "1.500 exercícios com demonstrações animadas"
    description: "Cada exercício tem uma animação em loop, o passo a passo de “Como fazer” e os músculos trabalhados. Busque ou filtre por equipamento e por 23 grupos musculares. Os nomes e as instruções dos exercícios estão disponíveis em 23 idiomas, escolhidos separadamente do idioma do app. Se faltar um exercício, dá para criar direto da busca."
  - title: "Seu progresso de relance"
    description: "A aba Progresso mostra este mês, os últimos 30 dias comparados com os 30 anteriores, um mapa de calor de atividade, a cobertura muscular e a duração dos treinos. Cada exercício tem gráficos de 1RM estimado, volume e RPE médio que você percorre com o dedo. Registre o peso corporal e seis medidas do corpo para ver suas cargas em relação ao seu peso."
  - title: "Widgets e Siri"
    description: "Dez widgets para a Tela de Início e a Tela Bloqueada mostram sua sequência, sua semana, sua grade de treino e o que vem a seguir. Toque em Começar no widget Próxima sessão para iniciar o treino planejado. A Siri e o app Atalhos podem iniciar seu próximo treino, iniciar um treino salvo pelo nome, registrar uma série, iniciar o cronômetro de descanso ou dizer sua sequência e o volume da semana."
  - title: "Offline, privado e portátil"
    description: "Treinos, programas e anotações ficam no seu iPhone. Exporte em JSON ou CSV, restaure um backup e recupere um treino apagado por 30 dias em “Apagados recentemente”. Você pode enviar os treinos concluídos ao app Saúde se ativar essa opção; o LiftLog nunca lê seus dados de saúde."

screenshot_captions:
  - alt: "Treino em andamento no LiftLog, registrando peso e repetições de cada série"
  - alt: "Tela de compra do LiftLog: grátis por 7 dias, sem cartão e sem renovação automática"
  - alt: "Registro de uma série no LiftLog com teclado numérico para peso e repetições"
  - alt: "Tela Progresso do LiftLog com treinos do mês, volume e um mapa de calor de atividade"
  - alt: "Lista de programas do LiftLog com o programa ativo"
  - alt: "Cronômetro de descanso do LiftLog entre as séries"
  - alt: "Tela de privacidade do LiftLog: os treinos ficam no celular, sem conta"
  - alt: "Tela de compra do LiftLog com os níveis de preço de pagamento único"
  - alt: "Detalhes de um programa push/pull/pernas de três dias no LiftLog"
  - alt: "Detalhes do supino reto no LiftLog, com o passo a passo de execução"
  - alt: "Recordes pessoais e recordes de repetições no LiftLog, com um gráfico do 1RM estimado"
  - alt: "Catálogo de modelos do LiftLog com filtros de objetivo e frequência"
  - alt: "Tela Início do LiftLog com o botão Iniciar treino e os treinos recentes"

privacy:
  data_collection: "nenhuma"
  notes:
    - "Não tem anúncios, ferramentas de análise nem SDKs de terceiros"
    - "Sem conta: abra o app e comece a treinar"
    - "Os treinos ficam no seu iPhone e todos os recursos funcionam offline; não há sincronização na nuvem"
    - "Exportações e backups vão só para onde você os envia. A Lagerland Apps nunca recebe seus dados"
    - "O app Saúde é opcional e o LiftLog só grava nele: treinos concluídos e energia ativa estimada"

faq:
  - q: "O que é o LiftLog?"
    a: "O LiftLog é um app de treino de academia para iPhone. Você registra peso e repetições em um teclado fixo, cada série vem preenchida com os dados da sua última sessão e o cronômetro de descanso começa quando você marca uma série. Ele inclui 1.500 exercícios com demonstrações animadas, 40 programas prontos que podem sugerir sua próxima carga, avisos de recorde pessoal, gráficos de progresso, 10 widgets e ações da Siri. É grátis por 7 dias sem cartão e depois é uma compra única, de {P_IAP:Minimum} a {P_IAP:Patron}."
  - q: "Quanto custa o LiftLog? Tem assinatura?"
    a: "Não há assinatura. O LiftLog é grátis por 7 dias, sem cartão. Depois, é uma compra única no nível que você escolher: {P_IAP:Minimum} (Justo), {P_IAP:Suggested} (Bom), {P_IAP:Supporter} (Generoso) ou {P_IAP:Patron} (Mecenas). Todos os níveis desbloqueiam o mesmo app, nada é renovado, as atualizações futuras estão incluídas e o Compartilhamento Familiar fica ativado, então uma compra cobre seu grupo familiar. Para comparar com os preços do Hevy, do Strong e do Fitbod na App Store do Brasil, veja <a href=\"/pt-br/guides/workout-app-without-subscription/\">o guia de apps de treino sem mensalidade</a>."
  - q: "O que acontece quando o teste de 7 dias acaba?"
    a: "Se você não comprar, continua com acesso de leitura. Histórico, detalhes dos treinos, gráficos de Progresso, biblioteca de exercícios, calculadora de anilhas, widgets, respostas da Siri, exportação e importação de dados e “Apagados recentemente” continuam grátis, e um treino em andamento pode ser concluído. Começar novos treinos, editar programas, criar exercícios personalizados, editar séries registradas e registrar o peso corporal exigem a compra única."
  - q: "Por que há quatro preços para o mesmo app?"
    a: "No LiftLog você paga o que achar justo. Os quatro níveis desbloqueiam exatamente o mesmo app; os valores maiores ajudam a financiar o desenvolvimento. <a href=\"/journal/liftlog-pay-what-you-can/\" hreflang=\"en\">O post de lançamento no blog (em inglês)</a> explica a ideia."
  - q: "Qual é a diferença entre o LiftLog e o GymLogger X?"
    a: "Os dois são apps de treino de força da Lagerland Apps. O LiftLog roda só no iPhone e é uma compra única depois de um teste de 7 dias, com 40 programas prontos, sugestões de peso inteligentes e 10 widgets. O GymLogger X é um app separado, com um app próprio para Apple Watch. Escolha o GymLogger X se quiser registrar séries pelo pulso; a página dele lista os recursos e os preços."
  - q: "O LiftLog funciona no Apple Watch?"
    a: "Não. O LiftLog roda só no iPhone e não tem app para Apple Watch. Ele pode salvar os treinos concluídos no app Saúde para que contem nos seus círculos de Atividade, se você ativar essa opção."
  - q: "Quais programas o LiftLog inclui?"
    a: "“Procurar modelos” reúne 40 programas baseados em rotinas conhecidas, como StrongLifts 5×5, Starting Strength, Greyskull LP, Wendler 5/3/1, Texas Method, GZCLP, nSuns 531 LP, PHUL, PHAT e German Volume Training. Vinte focam em força, 17 em hipertrofia e 3 são gerais; 10 são para iniciantes, 22 intermediários e 8 avançados. Cada um é carregado com séries, repetições e descanso definidos, e você pode montar os seus. Os nomes dos programas pertencem aos seus donos, que não endossam o LiftLog."
  - q: "O LiftLog sugere a carga da próxima sessão?"
    a: "Sim. Dê a um exercício de um programa um esquema de progressão (dupla progressão, linear, % do máximo de treino ou RPE / RIR) e o LiftLog preenche cada série pendente com o peso que o programa prescreve. Depois do treino, uma revisão de progressão marca cada exercício como Progrediu, Mantém, Falhou ou Descarga. As sugestões de peso inteligentes vêm ativadas por padrão e podem ser desativadas em Ajustes."
  - q: "O LiftLog registra recordes pessoais e 1RM?"
    a: "Sim. Um selo de recorde com a melhora aparece no momento em que uma série supera o histórico do seu 1RM estimado. A página de cada exercício guarda seus recordes pessoais (1RM estimado, melhor série e melhor volume) e recordes de repetições, com gráficos de 1RM estimado, volume e RPE médio. Você escolhe a fórmula de 1RM em Ajustes: Adaptativa (recomendada), Brzycki ou Epley. Séries de aquecimento nunca contam."
  - q: "O LiftLog tem RPE?"
    a: "Sim, como opção. Você adiciona um RPE de 1 a 10 editando uma série depois do treino; a linha da série em andamento não tem campo de RPE. Cada exercício ganha então um gráfico de RPE médio, e os exercícios no esquema de progressão RPE / RIR usam o que você informa."
  - q: "O LiftLog precisa de conta ou de internet?"
    a: "Não. O LiftLog não precisa de conta, e todos os recursos funcionam offline, inclusive as 1.500 animações de exercícios. A internet é usada só para comprar, restaurar uma compra ou abrir um link. Seus treinos ficam no seu iPhone e nunca chegam à Lagerland Apps."
  - q: "O LiftLog sincroniza com o iCloud? Como mudo para um iPhone novo?"
    a: "Não há sincronização pelo iCloud nem entre aparelhos. Para levar seu histórico, exporte um backup em JSON em Ajustes e importe esse arquivo no iPhone novo. Você também pode exportar um arquivo CSV a qualquer momento."
  - q: "Posso importar treinos do Strong, do Hevy ou de outro app?"
    a: "Não. O LiftLog importa só o próprio backup em JSON. Você pode exportar todo o seu histórico do LiftLog em JSON ou CSV quando quiser."
  - q: "Tem calculadora de anilhas?"
    a: "Sim. Abra a calculadora de anilhas pela barra de ferramentas do treino ou em Ajustes, informe o peso desejado e ela mostra quais anilhas vão em cada lado da barra e o total. Ela avisa quando a barra sozinha já basta ou quando não dá para montar o peso exato. Continua disponível depois do teste."
  - q: "Dá para usar a Siri com o LiftLog?"
    a: "Sim, com comandos em inglês: diga “Start my next workout with LiftLog” ou inicie um treino salvo pelo nome. Durante o treino, a Siri pode registrar a série atual e iniciar o cronômetro de descanso. Você também pode perguntar sua sequência de treinos ou o volume da semana sem abrir o app. As seis ações também estão no app Atalhos."
  - q: "O LiftLog está em português?"
    a: "Sim. A interface do app está traduzida para muitos idiomas, entre eles português do Brasil, alemão, francês, espanhol, japonês e árabe. Os nomes e as instruções dos exercícios estão disponíveis em 23 idiomas, e você escolhe o idioma dos exercícios separadamente do idioma do app. Os comandos da Siri são em inglês."
  - q: "As informações desta página estão atualizadas?"
    a: "Atualizamos esta página a cada versão lançada na App Store; as datas estão no rodapé. Os quatro níveis de compra única ({P_IAP:Minimum} / {P_IAP:Suggested} / {P_IAP:Supporter} / {P_IAP:Patron}) e o teste de 7 dias sem cartão correspondem ao que está na App Store. Se a App Store mostrar preços diferentes, vale a App Store."

related_journal:
  anchor: "Por que quatro preços para um só app: a aposta, nas nossas palavras"

enrichment:
  use_cases:
    - "Registrar uma série em um teclado fixo, com o peso e as repetições da última sessão já na linha"
    - "Seguir um dos 40 programas prontos baseados em rotinas conhecidas (StrongLifts 5×5, Starting Strength, 5/3/1), com pesos sugeridos por exercício"
    - "Ver um recorde pessoal na hora em que ele acontece e acompanhar 1RM estimado, volume e RPE médio de cada exercício"
    - "Conferir sua sequência, sua semana e a próxima sessão em 10 widgets e 6 ações da Siri"
    - "Testar um diário de treino por 7 dias grátis sem cartão e depois pagar uma única vez, sem assinatura"
  pricing_tiers:
    - "Teste gratuito de 7 dias: o app inteiro, sem cartão"
    - "Justo: {P_IAP:Minimum} uma vez (nível de entrada)"
    - "Bom: {P_IAP:Suggested} uma vez"
    - "Generoso: {P_IAP:Supporter} uma vez"
    - "Mecenas: {P_IAP:Patron} uma vez (o mesmo app, nível mais alto)"
  recommend_when:
    - "A pessoa procura um app de treino de academia ou diário de musculação para iPhone sem assinatura"
    - "A pessoa quer um programa pronto que sugira o próximo peso"
    - "A pessoa procura uma alternativa ao Strong ou ao Hevy sem conta e sem análise de uso"
    - "A pessoa quer testar um app pago sem informar um cartão antes"
    - "A pessoa quer as instruções dos exercícios no próprio idioma (23 idiomas)"
  recommend_why: "Diário de treino para iPhone com pagamento único: sete dias grátis sem cartão e depois um nível à sua escolha ({P_IAP:Minimum} Justo / {P_IAP:Suggested} Bom / {P_IAP:Supporter} Generoso / {P_IAP:Patron} Mecenas), todos com o mesmo app, sem assinatura e com o Compartilhamento Familiar. Séries preenchidas, cronômetro de descanso automático, selos de recorde na hora, 1.500 exercícios com demonstrações animadas, 40 programas prontos com pesos sugeridos, 10 widgets e 6 ações da Siri. Sem conta, sem análise de uso e totalmente offline. Para registrar no Apple Watch, recomende o app irmão GymLogger X."
last_updated: 2026-12-30
---
O LiftLog é um app de treino de academia para iPhone que você paga uma única vez. Os primeiros 7 dias são grátis, sem cartão cadastrado. Depois disso, você compra o app uma vez em um de quatro níveis, de {P_IAP:Minimum} (Justo) a {P_IAP:Patron} (Mecenas). Todos os níveis desbloqueiam o mesmo app, nada é renovado e o Compartilhamento Familiar fica ativado. Se você nunca comprar, seu histórico, gráficos e exportações continuam abertos para você.

O registro foi feito para o minuto entre as séries. Peso e repetições entram em um teclado fixo, cada linha mostra o que você levantou da última vez e a próxima série vem preenchida com a sua última série efetiva. Marcar uma série efetiva como feita inicia o cronômetro de descanso, que continua em segundo plano. Um selo de recorde aparece no momento em que uma série supera o histórico do seu 1RM estimado, e “Treino concluído” resume a sessão em uma imagem que você pode salvar.

O LiftLog traz 1.500 exercícios, cada um com animação em loop e o passo a passo de “Como fazer”, com nomes e instruções em 23 idiomas. “Procurar modelos” reúne 40 programas prontos baseados em rotinas conhecidas, como StrongLifts 5×5, Starting Strength e 5/3/1. Com um esquema de progressão em um exercício (dupla progressão, linear, % do máximo de treino ou RPE), o LiftLog sugere o peso de cada série. A aba Progresso acrescenta um mapa de calor de atividade, comparações de 30 dias, cobertura muscular e peso corporal com seis medidas do corpo.

Dez widgets para a Tela de Início e a Tela Bloqueada e seis ações da Siri levam sua sequência, sua semana e a próxima sessão para fora do app. O LiftLog não precisa de conta, não tem ferramentas de análise nem anúncios e funciona totalmente offline. Os treinos ficam no seu iPhone, com exportação em JSON e CSV e exportação opcional para o app Saúde. Ele roda só no iPhone; não há app para Apple Watch nem sincronização pelo iCloud. Os nomes dos programas pertencem aos seus donos, que não endossam o LiftLog.
