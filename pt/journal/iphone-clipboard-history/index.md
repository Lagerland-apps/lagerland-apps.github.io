---
lang: pt
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /pt/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Área de transferência do iPhone: porque nenhuma app guarda cópias em segundo plano e o que resulta"
seo:
  title: "Área de transferência do iPhone: porque não há histórico"
  description: "A área de transferência do iPhone guarda uma cópia de cada vez, e nenhuma app a guarda em segundo plano. Porquê, e o que resulta em vez disso."
  keywords:
    - área de transferência iphone
    - área de transferência iphone histórico
    - ver área de transferência iphone
    - área de transferência iphone onde fica
    - permitir colar iphone
    - área de transferência iphone mac
    - histórico da área de transferência
lede: "Copia-se um número de telefone, depois uma morada, e o número desaparece. O iPhone não tem histórico da área de transferência, e uma app de área de transferência não consegue ficar em segundo plano a guardar um por duas regras que a Apple escreveu de propósito. Este artigo explica as duas regras, a definição que acaba com o pedido «Permitir colar» e as quatro formas que uma app ainda tem de reunir o que se copia."
quick_answer: "Não. A área de transferência do iPhone guarda uma cópia de cada vez, e cada cópia nova substitui a anterior; o iOS 26 não tem nenhum ecrã com as cópias antigas. Uma app de área de transferência não consegue preencher essa falta a vigiar em segundo plano, por duas razões que a Apple documenta: uma app que se deixa passa para segundo plano e é depois suspensa, por isso não está a correr quando se copia; e, desde o iOS 14, o sistema avisa quando uma app lê, sem que isso lhe tenha sido pedido, algo que outra app copiou, e desde o iOS 16 pede primeiro autorização. O que resulta: abrir a app de área de transferência depois de copiar, para ela guardar a cópia mais recente, e definir nas Definições a opção «Colar de outras apps» dessa app como Permitir, para o iOS deixar de perguntar. Enviar algo pela folha de partilha, tocar num botão de um widget ou tocar em Guardar num teclado de área de transferência também guarda uma cópia sem passar pela app. No Mac é diferente: o Spotlight mostra o histórico da área de transferência desde o macOS 26, e as apps de área de transferência para Mac guardam cada cópia em segundo plano."
excerpt: "Porque o iPhone guarda uma cópia de cada vez, as duas regras da Apple que impedem as apps de área de transferência de guardar em segundo plano, a definição «Colar de outras apps» e as quatro formas de ter, mesmo assim, um histórico da área de transferência no iPhone."
faq:
  - q: "O iPhone tem histórico da área de transferência?"
    a: "Não. A área de transferência do iPhone guarda uma cópia de cada vez, e cada cópia nova substitui a anterior. O iOS 26 não tem nenhuma lista das cópias anteriores. Para ter um histórico é preciso uma app de área de transferência, e no iPhone essa app guarda uma cópia quando é aberta ou quando se lhe envia alguma coisa, porque o iOS não deixa as apps ler a área de transferência em segundo plano."
  - q: "Como ver o que copiei antes no iPhone?"
    a: "Só lá está a última cópia: toque num campo de texto e escolha Colar para a ver. O que foi copiado antes disso foi substituído, a menos que uma app de área de transferência o tenha guardado na altura. A partir daí, uma app de área de transferência conserva cada cópia que guarda, por isso abra-a depois de copiar algo que vai fazer falta mais tarde, ou configure-a para guardar sem perguntar."
  - q: "Porque é que o iPhone pergunta se quero permitir colar?"
    a: "Desde o iOS 16, o iOS pede autorização quando uma app lê algo que outra app copiou, a menos que tenha sido a pessoa a iniciar a colagem, por exemplo ao tocar em Colar ou num botão de colar do sistema. A Apple acrescentou este passo para que as apps não possam ler a área de transferência às escondidas. Desde o iOS 14, o sistema já mostrava um aviso quando isso acontecia."
  - q: "Como deixar de ver o pedido «Permitir colar» numa app?"
    a: "Abra as Definições, procure a app e defina «Colar de outras apps» como Permitir. As opções são Perguntar, Recusar e Permitir. Permitir deixa essa app ler o que se copiou noutras apps sem perguntar de cada vez; Recusar bloqueia-a. Escolha Permitir apenas numa app a que se confie tudo o que se copia."
  - q: "Uma app de área de transferência consegue guardar as cópias em segundo plano no iPhone?"
    a: "Não. Quando se sai de uma app, o iOS passa-a para segundo plano e depois suspende-a, por isso ela não está a correr quando se copia noutra app, e ler a cópia de outra app sem uma ação da pessoa faz aparecer um aviso ou um pedido de autorização. No iPhone, uma app de área de transferência guarda quando é aberta, ou quando recebe uma cópia pela folha de partilha, por um widget ou pelo seu teclado. No Mac, as apps de área de transferência conseguem guardar cada cópia em segundo plano."
  - q: "Como passar a área de transferência do iPhone para o Mac?"
    a: "O Clipboard universal da Apple cola a última cópia num Mac ou iPad próximo com sessão iniciada na mesma conta Apple, com o Wi-Fi, o Bluetooth e o Handoff ativados e os dispositivos a menos de 10 m um do outro. A cópia fica disponível apenas durante algum tempo e é só um elemento. Para um histórico que se possa consultar mais tarde noutro dispositivo, é preciso uma app de área de transferência que sincronize, como o Clippet, através do iCloud de cada pessoa."
mentioned_apps:
  - clippet
read_time: "6 min de leitura"
---

O iPhone não tem histórico da área de transferência. A área de transferência guarda uma cópia, e a cópia seguinte substitui-a. O iOS foi desenhado assim, e duas das suas regras impedem também que uma app de área de transferência mantenha um histórico em segundo plano. Segue-se o que cada regra faz e o que continua a resultar.

## O que a área de transferência do iPhone faz e não faz

| Pergunta | Resposta no iOS 26 | Fonte |
|---|---|---|
| Quantas cópias guarda a área de transferência? | Uma. Uma cópia nova substitui a anterior | [Documentação UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês) da Apple |
| Há uma lista das cópias anteriores? | Não | |
| Posso colar no Mac o que copiei no iPhone? | Sim, com o Clipboard universal, durante algum tempo, a menos de 10 m | [Suporte Apple](https://support.apple.com/pt-pt/guide/iphone/iph220ea8dca/ios) |
| Uma app pode ler o que copiei noutra app? | Só com um aviso (iOS 14) ou com autorização (iOS 16), a menos que tenha sido a pessoa a iniciar a colagem | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês), [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (em inglês) |
| Uma app de área de transferência pode guardar cópias enquanto está fechada? | Não | [Managing your app's life cycle](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (em inglês) |
| O Mac tem histórico da área de transferência? | Sim, no Spotlight desde o macOS 26; o macOS 27 guarda-o até 7 dias | [Suporte Apple](https://support.apple.com/pt-pt/guide/mac-help/mchl40d5b86b/mac) |

## Primeira regra: uma app que se deixa para de correr

Quando se muda para outra app, o iOS passa a anterior para segundo plano e, pouco depois, suspende-a. A [documentação do ciclo de vida](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (em inglês) da Apple diz que uma app em segundo plano deve fazer o mínimo possível de trabalho, de preferência nenhum. Uma app suspensa não executa código, por isso não pode dar conta de que se copiou algo no Safari ou no Mail.

O iOS só deixa as apps continuar a correr em segundo plano para [fins definidos](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (em inglês), como reproduzir áudio ou seguir a localização para a navegação. Vigiar a área de transferência não é um deles. Por isso, no iPhone, nenhuma app de área de transferência vê as cópias enquanto está fechada, seja qual for a forma como foi feita.

## Segunda regra: ler a cópia de outra app depende da pessoa

A área de transferência guarda muitas vezes coisas privadas: uma palavra-passe, uma morada, uma mensagem prestes a ser enviada. A Apple apertou o acesso em dois passos:

- O **iOS 14** mostra um aviso quando uma app lê algo que outra app copiou, a menos que a colagem tenha sido pedida. A [página da UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês) explica que o sistema conclui que a colagem foi intencional a partir das interações da pessoa, como tocar num controlo do sistema ou premir Comando + V.
- O **iOS 16** vai mais longe: uma colagem que a app inicia por si faz aparecer um alerta que pede autorização primeiro. A [página da UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (em inglês) descreve-o, e o botão de colar do sistema é a forma de colar sem esse pedido.

Esse alerta é a pergunta «Permitir colar» que aparece no ecrã. Protege quem usa o iPhone, e é também a razão por que uma app de área de transferência não consegue guardar cópias sem dar nas vistas, a não ser que isso lhe seja permitido.

## A definição que acaba com o pedido «Permitir colar»

Cada app que lê a área de transferência tem a sua própria opção nas Definições: abra as Definições, procure a app e encontre **Colar de outras apps**. As opções são:

| Opção | O que acontece |
|---|---|
| Perguntar | O iOS pergunta sempre que a app lê algo que outra app copiou |
| Recusar | A app não consegue ler as cópias de outras apps |
| Permitir | A app lê-as sem perguntar |

Numa app de área de transferência de confiança, Permitir é a definição que faz a app guardar quase sozinha: abre-se a app e a cópia mais recente já lá está. Permitir deve ficar reservado a apps a que se confiaria tudo o que se copia.

## Quatro formas de ter, mesmo assim, um histórico no iPhone

Cada método abaixo funciona porque é a pessoa que abre a app ou que lhe entrega a cópia.

1. **Abrir a app depois de copiar.** A app guarda o que está na área de transferência quando passa para primeiro plano. Com «Colar de outras apps» em Permitir, não é preciso mais nada.
2. **Usar a folha de partilha.** Partilhe uma ligação, uma fotografia ou um ficheiro a partir de qualquer app e escolha a app de área de transferência; ela guarda o elemento sem ser preciso copiá-lo primeiro.
3. **Tocar num botão de um widget.** Um widget no ecrã principal pode abrir a app apenas o tempo necessário para guardar a cópia mais recente.
4. **Usar um teclado de área de transferência.** Um teclado personalizado pode mostrar os elementos guardados e escrevê-los em qualquer app. A maioria destes teclados pede que se ative **Permitir acesso total**, que deixa o teclado e a sua app partilhar dados; o [guia da Apple sobre o acesso aberto dos teclados](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (em inglês) lista o que essa opção autoriza. Os campos de palavra-passe mudam sempre para o teclado do sistema, por isso um teclado personalizado nunca vê o que lá se escreve.

No Mac, nada disto é necessário. O macOS deixa uma app de área de transferência continuar a correr a partir da barra de menus e guardar cada cópia à medida que é feita, e o macOS 26 consegue manter por si um histórico curto no Spotlight. O artigo [como ver o histórico da área de transferência no Mac](/pt/journal/mac-clipboard-history/) trata do lado do Mac.

## Como o Clippet funciona dentro destas regras

O [Clippet](/pt/apps/clippet/) é a nossa app de área de transferência para iPhone, iPad e Mac, e foi feito em torno das regras acima:

- No iPhone e no iPad, guarda a cópia mais recente sempre que a app é aberta. Com «Colar de outras apps» em Permitir, o iOS deixa de perguntar.
- O botão **Colar última cópia** do widget Último elemento e o botão **Guardar** do teclado do Clippet guardam uma cópia sem abrir a biblioteca, e a folha de partilha envia qualquer coisa para o Clippet a partir de qualquer app.
- No Mac, guarda cada cópia em segundo plano, mesmo com a janela fechada, e a sincronização com o iCloud leva esses elementos para o iPhone e o iPad através do iCloud de cada pessoa.

Guarda texto, ligações, imagens, vídeos, PDF, áudio, ficheiros e código, cada elemento com uma pré-visualização, e a cópia da semana passada está à distância de uma pesquisa. Não consegue guardar cópias no iPhone enquanto está fechado, porque nenhuma app consegue.

Para escolher entre apps de área de transferência, as comparações com o [Paste](/pt/alternatives/paste-app/), o [Maccy](/pt/alternatives/maccy/), o [Pastebot](/pt/alternatives/pastebot/) e o [Raycast](/pt/alternatives/raycast/) dizem em que caso cada uma é a melhor escolha. E antes de deixar uma app guardar tudo o que se copia, vale a pena ler [o que um gestor da área de transferência faz com palavras-passe e números de cartão](/pt/journal/clipboard-manager-passwords-privacy/).
