---
lang: pt-br
layout: journal
slug: what-an-iphone-app-can-actually-block
ref: /journal/what-an-iphone-app-can-actually-block/
permalink: /pt-br/journal/what-an-iphone-app-can-actually-block/
translated_from: 2026-11-08
last_updated: 2026-12-23
date: 2026-12-23
title: "Bloquear aplicativos no iPhone: o que um app consegue mesmo bloquear e o que ele nunca vai bloquear"
seo:
  title: "Bloquear aplicativos no iPhone: o que dá e o que não dá"
  description: "Para bloquear aplicativos no iPhone, use o Tempo de Uso ou um bloqueador: ele cobre apps e sites no Safari, mas não notificações, e dá para burlar."
  keywords:
    - "bloquear aplicativos iphone"
    - "como bloquear app no iphone"
    - "como bloquear app no iphone com senha"
    - "bloquear aplicativos por horario iphone"
    - "como bloquear instagram no iphone"
    - "como bloquear o uso do instagram no iphone"
    - "app para bloquear aplicativos iphone"
lede: "Nenhum app de outra empresa bloqueia alguma coisa sozinho no iPhone. Ele pede ao iOS que faça o bloqueio, por três frameworks da Apple com limites publicados. São esses limites que impedem o bloqueador de saber o nome dos apps escolhidos, deixam as notificações chegarem e fazem a resposta a “dá para burlar?” ser sempre sim."
quick_answer: "Para bloquear aplicativos no iPhone, use o Tempo de Uso da Apple ou um bloqueador, que pede ao iOS para cobrir os apps escolhidos. Ele cobre apps, categorias inteiras e domínios no Safari, sem saber quais você escolheu. Não silencia notificações, não age nos seus outros aparelhos e deixa de funcionar se você revogar a autorização nos Ajustes. Todo bloqueio no próprio aparelho é só um atrito, e o que importa é quanto tempo leva para sair dele."
excerpt: "O que a API do Tempo de Uso permite, o que os identificadores opacos significam para a privacidade e cada saída de um bloqueio, ordenada por esforço."
faq:
  - q: "Um app consegue bloquear o Instagram no iPhone?"
    a: "Sim. Com o framework ManagedSettings da Apple, um app de outra empresa pode cobrir o Instagram, de modo que um toque mostre uma tela de bloqueio em vez de abrir o app, e pode cobrir o instagram.com no Safari se você incluir conteúdo web na seleção. O que ele não faz é impedir que as notificações do Instagram cheguem, bloquear o Instagram no seu iPad ou notebook, ou impedir que você revogue a autorização nos Ajustes, o que derruba todos os bloqueios de uma vez."
  - q: "Existe um bloqueador de apps que não dê para burlar?"
    a: "Não no seu próprio iPhone. A Apple deixa de propósito a revogação nas mãos de quem usa: sempre dá para retirar a autorização do Family Controls nos Ajustes, o que anula os identificadores do bloqueador e remove todos os bloqueios. Um bloqueador pode impedir a própria exclusão e acrescentar atrito, como uma conta de matemática ou uma espera, mas não consegue se tornar permanente. A exceção é o aparelho em que outra pessoa guarda o código do Tempo de Uso, e aí já se trata de controle parental."
  - q: "O que é a API Family Controls?"
    a: "FamilyControls é o framework da Apple que controla o acesso a toda a API do Tempo de Uso. Ele faz duas coisas: pede autorização a quem usa, no modo individual (autorrestrição) ou no modo criança (um responsável do Compartilhamento Familiar que gerencia um menor), e apresenta o FamilyActivityPicker, a tela do sistema onde se escolhem apps, categorias e domínios. Devolve um FamilyActivitySelection com identificadores opacos. Para distribuir um app assim na App Store é preciso um entitlement restrito, que a Apple concede a pedido."
  - q: "Bloqueadores de apps funcionam sem internet?"
    a: "Os que usam Family Controls funcionam. O estado do bloqueio fica em um ManagedSettingsStore local e quem o aplica é o próprio iOS, então o modo avião não muda nada. Filtros de conteúdo por DNS ou VPN são o caso contrário: só enxergam tráfego de rede, então não fazem nada contra um app que funciona offline ou contra conteúdo já salvo no aparelho, e desativar o perfil nos Ajustes os remove de vez. Funcionar offline é uma das diferenças mais claras entre as duas abordagens."
  - q: "O bloqueador consegue ver quais apps eu bloqueei?"
    a: "Não, e quem garante isso é o próprio iOS, não só a palavra do desenvolvedor. O seletor da Apple devolve identificadores que, segundo a própria documentação da Apple, não revelam a identidade da atividade. O bloqueador guarda o identificador, devolve ao ManagedSettings para aplicar o bloqueio e nunca recebe o bundle identifier nem o nome exibido. Ele não consegue registrar, vender nem vazar a sua seleção, porque nunca a teve."
  - q: "Tempo de Uso ou um bloqueador de outra empresa?"
    a: "O Tempo de Uso é grátis, vale para todos os aparelhos com a mesma Conta Apple quando “Sincronizar Entre Dispositivos” está ativada e pode ser trancado com um código que outra pessoa guarda. O ponto fraco é a saída: o seu próprio código ou o botão que deixa ignorar o limite. Um bloqueador de outra empresa usa o mesmo mecanismo do iOS, mas pode mudar o que custa desbloquear e mostrar uma tela de bloqueio bem mais útil. Muita gente se dá melhor usando os dois."
mentioned_apps:
  - earnlock
read_time: "14 min de leitura"
---

Para bloquear aplicativos no iPhone, você pode usar o Tempo de Uso, que já vem no sistema, ou instalar um bloqueador. Nos dois casos quem bloqueia é o iOS. Um app de outra empresa não vê o que você abre, não consegue rodar o tempo todo em segundo plano à espera do Instagram e não desenha nada por cima de outro app. Todo bloqueador da App Store pede ao iOS que faça isso, por três frameworks que a Apple lançou em 2021 e vem ampliando aos poucos.

Esse detalhe decide o que o seu bloqueador consegue fazer, o que ele nunca vai fazer por mais que você pague e qual é a saída, a parte que ninguém mostra nas imagens da App Store.

## Como bloquear app no iPhone sem instalar nada?

No iOS 27, os [limites e horários do Tempo de Uso](https://support.apple.com/pt-br/guide/iphone/iphb0c7313c9/ios) ficam em Ajustes > Tempo de Uso:

- **Por tempo:** em “Limites de Tempo”, escolha quanto tempo por dia cada categoria de apps (como Jogos ou Redes Sociais) pode ser usada.
- **Por horário:** em “Horários do Tempo de Uso”, ative Horários e toque em “Adicionar Horários” para definir em que períodos do dia cada categoria fica disponível.

No iOS 26, a Apple chama esses recursos de “Limites de Apps” e Repouso, e permite limitar apps um a um. Para que os apps não abram durante o Repouso, é preciso [criar um código do Tempo de Uso e ativar “Bloquear ao Repousar”](https://support.apple.com/pt-br/guide/iphone/iphb0c7313c9/26/ios/26). Esqueceu o código? Veja [como redefinir a senha do Tempo de Uso](/pt-br/journal/senha-do-tempo-de-uso-iphone/). O passo a passo dos limites está no guia sobre [como limitar o tempo de uso no iPhone](/pt-br/guides/limitar-tempo-de-uso-iphone/).

Para bloquear um app com senha ou Face ID, mantenha o toque nele na Tela de Início, toque em [“Exigir Face ID”](https://support.apple.com/pt-br/guide/iphone/iph00f208d05/ios) (ou Touch ID ou Código) e toque de novo na mesma opção. Isso impede que outra pessoa abra o app com o seu celular na mão, mas não limita o seu uso: você continua entrando com o rosto ou o código.

## O que de fato bloqueia um app no iPhone?

Três frameworks, chamados em conjunto de API do Tempo de Uso, apresentados na sessão da WWDC21 [Meet the Screen Time API](https://developer.apple.com/videos/play/wwdc2021/10123/){: hreflang="en"} (em inglês). Um quarto, o ManagedSettingsUI, só controla a aparência da tela de bloqueio.

| Framework | A única função | Os tipos que o desenvolvedor usa | O que não consegue fazer |
|---|---|---|---|
| [FamilyControls](https://developer.apple.com/documentation/familycontrols){: hreflang="en"} (em inglês) | Obter permissão e deixar a pessoa escolher os apps | `AuthorizationCenter`, [`FamilyActivityPicker`](https://developer.apple.com/documentation/familycontrols/familyactivitypicker){: hreflang="en"} (em inglês), [`FamilyActivitySelection`](https://developer.apple.com/documentation/familycontrols/familyactivityselection){: hreflang="en"} (em inglês) | Informar ao código quais apps foram escolhidos |
| [ManagedSettings](https://developer.apple.com/documentation/managedsettings){: hreflang="en"} (em inglês) | Aplicar a restrição | `ManagedSettingsStore`, [`ShieldSettings`](https://developer.apple.com/documentation/managedsettings/shieldsettings){: hreflang="en"} (em inglês) (`.applications`, `.applicationCategories`, `.webDomains`), [`ApplicationSettings`](https://developer.apple.com/documentation/managedsettings/applicationsettings){: hreflang="en"} (em inglês) (`denyAppRemoval`) | Sobreviver à autorização que o criou |
| [DeviceActivity](https://developer.apple.com/documentation/deviceactivity){: hreflang="en"} (em inglês) | Tudo o que envolve tempo | `DeviceActivityCenter`, `DeviceActivitySchedule`, [`DeviceActivityEvent`](https://developer.apple.com/documentation/deviceactivity/deviceactivityevent){: hreflang="en"} (em inglês), `DeviceActivityMonitor` | Rodar o seu código o tempo todo: a extensão só acorda em eventos |
| [ManagedSettingsUI](https://developer.apple.com/documentation/managedsettingsui/shieldconfiguration){: hreflang="en"} (em inglês) | Estilizar a tela de bloqueio | `ShieldConfigurationDataSource`, `ShieldActionDelegate` | Qualquer coisa além de título, subtítulo, ícone e até dois botões |

Em um app real, a sequência é curta. Ele pede autorização por `AuthorizationCenter.shared`, no modo `.individual` para autorrestrição ou `.child` para um responsável do Compartilhamento Familiar. Mostra o seletor. Coloca o que voltou em um `ManagedSettingsStore` como `store.shield.applications`. Registra um horário no `DeviceActivityCenter` e deixa o iOS acordar a extensão `DeviceActivityMonitor` nos limites do intervalo e nos limiares de uso para mudar o estado.

Dois limites práticos deixam a categoria menor do que parece. A capacidade Family Controls acrescenta o entitlement [`com.apple.developer.family-controls`](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls){: hreflang="en"} (em inglês), e distribuí-lo na App Store exige pedir autorização à Apple. E a extensão `DeviceActivityMonitor` não é um processo que fica ligado: o iOS a acorda, dá um intervalo curto e a suspende. O que um bloqueador diz fazer “continuamente” acontece quando a Apple decide.

## Por que o bloqueador nunca sabe quais apps você escolheu

De todas as decisões de projeto da API, essa é a que tem as maiores consequências.

A tela de seleção é o `FamilyActivityPicker`, que pertence à Apple. Ele roda fora do processo do app, lista os apps instalados e devolve um `FamilyActivitySelection` com conjuntos de identificadores: `ApplicationToken`, `ActivityCategoryToken`, `WebDomainToken`. A documentação da Apple sobre [`Token`](https://developer.apple.com/documentation/managedsettings/token){: hreflang="en"} (em inglês) o descreve como uma representação de app ou site que não revela a identidade dele, e a página de `ApplicationToken` diz que o objetivo é restringir e filtrar apps sem acesso a dados pessoais.

O bloqueador fica, então, com um bloco opaco, que devolve ao ManagedSettings para erguer a tela. Não recebe bundle identifier nem nome, e não há como reverter o identificador. Um identificador também só faz sentido para o app que o recebeu e para de funcionar assim que você revoga a autorização nos Ajustes, porque a revogação anula os identificadores junto com a permissão.

Para a privacidade, isso significa que um app de tempo de tela não tem como registrar que você bloqueou o Grindr, um app de investimentos ou o favorito de um ex. Não é uma promessa de não fazer: ele não consegue. É privacidade por construção, a garantia mais forte desse tipo que vimos em qualquer categoria em que lançamos apps.

Para o produto, é um custo real, que todo desenvolvedor desse tipo de app paga:

- Não dá para oferecer uma configuração inicial de um toque que bloqueie “os suspeitos de sempre”, porque não se sabe o nome deles.
- Não dá para dizer, no texto do app, quais apps estão bloqueados agora.
- Não dá para confirmar, pelos próprios dados, que alguém escolheu alguma coisa, e um pedido de suporte (“não está bloqueando nada”) vira uma sessão guiada por capturas de tela.

Quem fez essa troca foi a Apple, e na nossa opinião ela fez a escolha certa.

## Qual abordagem bloqueia o quê?

Cinco abordagens são vendidas como “bloqueio de apps”, e elas interceptam em camadas completamente diferentes. O preço importa menos aqui do que o lugar em que cada uma atua.

| Abordagem | O que bloqueia | O que não bloqueia | Como se contorna | Funciona offline | Para quem serve |
|---|---|---|---|---|---|
| **Tempo de Uso do sistema** ([guia da Apple](https://support.apple.com/pt-br/guide/iphone/iphbfa595995/ios)) | Limites de tempo por app e categoria (“Limites de Tempo” no iOS 27, “Limites de Apps” no iOS 26 e anteriores), horários sem tela (“Horários do Tempo de Uso” no iOS 27, Repouso no iOS 26 e anteriores), classificação de conteúdo e web; sincroniza entre aparelhos com “Sincronizar Entre Dispositivos” | Não vai além das categorias da própria Apple nem aceita outra condição de desbloqueio | O seu código ou o botão que deixa ignorar o limite | Sim | Quem ainda não testou: é grátis e também cobre Mac e iPad |
| **App de bloqueio com Family Controls** (Opal, one sec, ScreenZen, Jomo e EarnLock, nosso app) | Qualquer app ou categoria da Apple que você escolher neste iPhone, mais domínios no Safari nos apps que oferecem isso | Notificações, outros aparelhos e tudo depois que a autorização é revogada | A saída de emergência do app e, depois, a revogação nos Ajustes | Sim, porque o estado é local e o iOS aplica | Quem quer uma condição diferente de “esperar” ou “digitar o código” |
| **Filtro de conteúdo por DNS ou VPN** ([NetworkExtension](https://developer.apple.com/documentation/networkextension){: hreflang="en"} (em inglês)) | Domínios e padrões de tráfego em todo o sistema, inclusive de apps que você não escolheu | O que passa pela rede móvel com o perfil desligado, DNS criptografado dentro de um app ou um serviço que divide a mesma CDN com algo de que você precisa | Desligar a VPN nos Ajustes, uns três toques | Não, é um mecanismo de rede | Bloquear classes inteiras de conteúdo (anúncios, sites adultos), em vez de um app |
| **Outro aparelho ou um cofre** (celular simples, cofre com timer, a etiqueta NFC do Brick) | Tudo o que está no aparelho que ficou para trás | Todas as outras telas do lugar | Buscar o objeto | Sim | Quem precisa ficar sem o celular por uma hora em um lugar: para escrever, jantar ou dormir |
| **Escala de cinza e atrito** (Filtros de Cor, modos de Foco, apps fora da Tela de Início) | Nada, só deixa o celular mais sem graça e mais lento de alcançar | Qualquer coisa, se você quiser de verdade | Três toques nos Ajustes ou o Spotlight | Sim | Quem abre um app sem motivo e fica 40 minutos, mais por distração que por compulsão |

Duas observações sobre a tabela. O filtro por DNS é a única linha que alcança apps que você não listou, o que o torna a ferramenta certa para bloquear conteúdo adulto e a errada para “me mantenha longe de X das 9h às 17h”. E as regras de revisão da Apple limitam a linha da VPN: a [diretriz 5.4 da App Store](https://developer.apple.com/app-store/review/guidelines/){: hreflang="en"} (em inglês) exige que apps de VPN usem `NEVPNManager` e venham de um desenvolvedor inscrito como organização, e o entitlement de filtro de conteúdo é concedido caso a caso, por isso existem poucos.

## Dá para bloquear o Instagram no iPhone?

Sim, com três ressalvas que importam mais que o sim.

**O app, de verdade.** Escolha o Instagram no seletor, o identificador vai para `store.shield.applications` e o toque no ícone mostra a tela de bloqueio em vez de abrir o app. Ele não abre em segundo plano, não atualiza, não ganha os cinco segundos.

**O site, quase sempre.** `ShieldSettings.webDomains` cobre o Safari. É a seleção de conteúdo web no seletor que faz o instagram.com no Safari se comportar como o app. A cobertura em outros navegadores e em visualizações web dentro de apps é menos previsível, e não montaríamos um plano em cima dela.

**Não as notificações.** O bloqueio impede a abertura, mas as notificações continuam chegando. Se o que puxa você é o selo vermelho e o aviso, a tela resolve a metade errada do problema, e um modo de Foco é a ferramenta melhor, ou os dois juntos.

**Nem as outras telas.** O estado é local. O iPad, o Mac e o notebook do trabalho ficam intactos. O Family Controls não existe no macOS em uma forma que sustente esse mecanismo, então um app que cubra o Mac usa outro lá.

## Existe um bloqueador de apps que não dê para burlar?

Não em um aparelho que é seu e que você controla, e isso é de propósito. Se um app de outra empresa pudesse restringir o celular para sempre, o primeiro app malicioso travaria muitos aparelhos. Por isso a Apple deixa a saída na sua mão.

Sempre existe uma saída. O que vale perguntar é quanto tempo leva e se o esforço vai para algum lugar útil. A escada, da mais barata para a mais cara:

| Saída | Quanto demora | O que custa | O app percebe? |
|---|---|---|---|
| Botão de “preciso mesmo disso”, se o app tiver um | 1 ou 2 toques, menos de 5 segundos | Nada | Sim, foi ele que executou a ação |
| Esperar um timer ou uma pausa para respirar | De 5 a 60 segundos | Atenção, a moeda que você estava defendendo | Sim |
| Resolver um obstáculo: uma conta, uma frase longa | De 20 a 60 segundos | Concentração, que é o objetivo | Sim |
| Apagar o bloqueador | Cerca de 10 segundos, se `denyAppRemoval` não estiver ativo | Seus ajustes, histórico e sequência | Não, ele sumiu |
| Revogar o Family Controls nos Ajustes | Cerca de 15 segundos para quem sabe o caminho | Todos os bloqueios caem de uma vez e os identificadores são anulados | Sim, o [`authorizationStatus`](https://developer.apple.com/documentation/familycontrols/authorizationcenter/authorizationstatus){: hreflang="en"} (em inglês) pode ser observado |
| Desligar o Tempo de Uso inteiro | Cerca de 20 segundos | Seus limites e o histórico de uso | Sim |
| Apagar e restaurar o aparelho | 30 minutos ou mais | Tudo | Não |
| Outra pessoa guardar o código do Tempo de Uso | Não está ao seu alcance | Autonomia, um custo real que às vezes compensa | Não se aplica |

Duas linhas pedem comentário. O `ApplicationSettings.denyAppRemoval` existe: um bloqueador pode impedir a exclusão de apps no aparelho inteiro, o que fecha a saída mais barata. E a revogação é observável, então o app pode acompanhar o próprio status de autorização e saber o momento em que você saiu. Se deve fazer com isso algo além de registrar para você é uma decisão de produto com uma resposta obviamente errada.

Lida de cima a baixo, a escada tira o sentido da expressão “impossível de burlar”. O que muda é quantos segundos há entre o impulso e o app e se esses segundos rendem alguma coisa.

## O que isso muda no desenho de um bloqueador

Já escrevemos que [o custo do desbloqueio precisa ficar fora do app](/journal/unlock-cost-outside-the-app/){: hreflang="en"} (em inglês): um custo definido por você dentro do software é um custo que você renegocia na hora em que a vontade aperta. Os fatos da API dizem o mesmo no nível da plataforma. A revogação está sempre a uns quinze segundos, então o que um bloqueador oferece de fato é o preço da saída.

E o preço deveria ser pago em um lugar que beneficie você depois. Esperar não passa nesse teste: você paga em atenção, justamente o que queria proteger, e não recebe nada de volta. Mover o corpo passa, porque o custo cai no resto da sua vida.

As outras abordagens não estão erradas por isso, e várias são boas para problemas que a nossa não resolve:

O **[one sec](/pt-br/alternatives/one-sec/)** interrompe *antes* de o app abrir, com uma respiração, uma pausa ou uma pergunta. Se o polegar chega antes da intenção, ele serve melhor que um bloqueio duro, porque mira o reflexo. Um obstáculo que você já venceu não faz nada contra um reflexo. O one sec também roda em Android, coisa que nenhum app nosso faz.

O **[Brick](/alternatives/brick/){: hreflang="en"} (em inglês)** coloca uma etiqueta NFC física no caminho, em pagamento único. Deixar a etiqueta em casa é um compromisso que você não desfaz sem sair do sofá, e é o único tipo de bloqueio em que o atrito é um objeto, e não um software que você autorizou. O custo é um objeto para comprar, carregar e perder. O [Unpluq](/alternatives/unpluq/){: hreflang="en"} (em inglês) usa o mesmo princípio físico, com uma assinatura.

O **[ScreenZen](/pt-br/alternatives/screenzen/)** é grátis, com pausas que aumentam, e ser grátis é uma vantagem real que o plano vitalício do EarnLock, por {P_LIFETIME@earnlock}, não apaga. O **[Opal](/pt-br/alternatives/opal/)** e o **[Jomo](/pt-br/alternatives/jomo/)** são mais polidos que o nosso, e o Jomo cobre iPhone, iPad e Mac.

## Como o nosso app, o EarnLock, usa essa API

O [EarnLock](/pt-br/apps/earnlock/) usa os mesmos três frameworks e não faz nada que a Apple não publique. O que muda é o preço: os apps escolhidos ficam bloqueados até você cumprir uma meta diária de atividade lida do app Saúde (passos no plano grátis, minutos ativos ou calorias ativas no Premium). Na metade da meta, alguns abrem por cerca de uma hora, uma vez por dia, e a meta completa abre todos até a meia-noite. Sites bloqueados no mesmo seletor só abrem com a meta completa. No lugar da tela genérica da Apple, a do EarnLock mostra quanto falta, por exemplo “2.026 passos até desbloquear”. No Premium, o app para Apple Watch lê os próprios dados de saúde e também mostra quanto falta, mas quem bloqueia é o iPhone. Sobre qual número escolher, veja [o que os estudos mostram sobre passos](/pt-br/journal/how-many-steps-a-day-to-aim-for/). Bloquear um app é grátis; o Premium custa {P_MONTHLY@earnlock}/mês, {P_YEARLY@earnlock}/ano ou {P_LIFETIME@earnlock} uma única vez.

Ele tem os mesmos limites de tudo o que está acima. Não vê quais apps você bloqueou nem silencia notificações. É um app para iPhone, com app para Apple Watch no Premium, sem versão para iPad ou Mac. Tem um desbloqueio de emergência por dia, depois de uma conta de matemática, de propósito, porque as pessoas apagam uma ferramenta sem saída. E, se você revogar a autorização nos Ajustes, todos os bloqueios caem. O mesmo vale para todos os apps com Family Controls citados aqui, e é bom saber disso antes de pagar por qualquer um. As regras de dados dele e dos outros apps da Lagerland estão na [página de transparência](/pt-br/transparency/).

## Fontes

Consultadas em 23 de dezembro de 2026.

- [Apple: Configure o Tempo de Uso para você no iPhone](https://support.apple.com/pt-br/guide/iphone/iphbfa595995/ios)
- [Apple: Defina Horários e Limites de Tempo no Tempo de Uso do iPhone](https://support.apple.com/pt-br/guide/iphone/iphb0c7313c9/ios) e a [versão do iOS 26](https://support.apple.com/pt-br/guide/iphone/iphb0c7313c9/26/ios/26)
- [Apple: Bloqueie ou oculte um app no iPhone](https://support.apple.com/pt-br/guide/iphone/iph00f208d05/ios)
- [Meet the Screen Time API, WWDC21](https://developer.apple.com/videos/play/wwdc2021/10123/){: hreflang="en"} (em inglês)
- Documentação para desenvolvedores: [FamilyControls](https://developer.apple.com/documentation/familycontrols){: hreflang="en"} (em inglês), [ManagedSettings](https://developer.apple.com/documentation/managedsettings){: hreflang="en"} (em inglês), [DeviceActivity](https://developer.apple.com/documentation/deviceactivity){: hreflang="en"} (em inglês), [NetworkExtension](https://developer.apple.com/documentation/networkextension){: hreflang="en"} (em inglês)
- [Diretrizes de revisão da App Store](https://developer.apple.com/app-store/review/guidelines/){: hreflang="en"} (em inglês)
