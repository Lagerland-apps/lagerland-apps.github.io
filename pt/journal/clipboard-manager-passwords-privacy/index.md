---
lang: pt
layout: journal
slug: clipboard-manager-passwords-privacy
ref: /journal/clipboard-manager-passwords-privacy/
permalink: /pt/journal/clipboard-manager-passwords-privacy/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Um gestor da área de transferência é seguro? Palavras-passe, números de cartão e o que fica no histórico"
seo:
  title: "Gestor da área de transferência é seguro? Palavras-passe"
  description: "Um gestor da área de transferência guarda o que se copia, palavras-passe incluídas, se não as ignorar. Como as ignora, onde falha e seis pontos a ver."
  keywords:
    - gestor da área de transferência seguro
    - área de transferência palavras-passe
    - histórico da área de transferência guarda palavras-passe
    - privacidade área de transferência iphone
    - copiar número do cartão é seguro
    - nspasteboard concealed type
    - gestor de clipboard privado
lede: "Um gestor da área de transferência existe para guardar o que se copia, e parte do que se copia é uma palavra-passe ou um número de cartão. Se isso é seguro depende do que a app ignora, de onde guarda o resto e de quem a consegue abrir. Este artigo explica como os gestores de palavras-passe marcam as suas cópias, onde essa marca falha e seis pontos a verificar antes de deixar uma app guardar tudo."
quick_answer: "Um gestor da área de transferência é tão seguro como aquilo que ignora, o sítio onde guarda as cópias e quem o consegue abrir. No Mac, os gestores de palavras-passe marcam as palavras-passe que copiam com um indicador comum, documentado em nspasteboard.org como org.nspasteboard.ConcealedType, e um gestor da área de transferência bem feito ignora qualquer cópia que o traga. O indicador só funciona quando é aplicado: a equipa do 1Password confirmou no fórum da comunidade que as palavras-passe copiadas a partir da extensão do navegador não o levam, por isso um gestor da área de transferência pode guardá-las. Antes de confiar num, verifique seis pontos: se ignora as cópias marcadas, onde guarda e sincroniza os elementos, se a secção «Privacidade da app» na App Store diz que recolhe dados, se é possível bloqueá-lo, se os elementos sensíveis se podem apagar sozinhos e se as cópias de segurança os incluem. Depois, copie as palavras-passe a partir da app do gestor de palavras-passe e não de uma extensão do navegador, ou deixe o preenchimento automático escrevê-las, para que nunca passem pela área de transferência."
excerpt: "Como os gestores de palavras-passe marcam cópias como confidenciais, porque uma palavra-passe vinda de uma extensão do navegador pode acabar no histórico da área de transferência, o que o Clipboard universal faz com uma cópia e seis verificações antes de confiar palavras-passe e números de cartão a um gestor da área de transferência."
faq:
  - q: "Os gestores da área de transferência são seguros?"
    a: "Podem ser. Um gestor da área de transferência guarda tudo o que se copia, por isso verifique o que ignora (as cópias que os gestores de palavras-passe marcam como confidenciais), onde guarda e sincroniza os elementos, se recolhe dados, se pode ser bloqueado e se os elementos sensíveis se apagam sozinhos. Uma app que guarda os elementos nos dispositivos e no iCloud de cada pessoa, não tem conta nem análise e ignora as cópias marcadas mantém o risco perto do da própria área de transferência."
  - q: "Os gestores da área de transferência guardam palavras-passe?"
    a: "Só se a cópia não estiver marcada. Os gestores de palavras-passe marcam as palavras-passe que copiam com um indicador documentado em nspasteboard.org (org.nspasteboard.ConcealedType), e os gestores da área de transferência bem feitos ignoram essas cópias. Uma palavra-passe copiada sem o indicador, como a de uma extensão do navegador que não o consegue aplicar, pode ser guardada como qualquer outro texto."
  - q: "O histórico da área de transferência do Spotlight no Mac guarda palavras-passe?"
    a: "O manual da Apple não diz que cópias o Spotlight deixa de fora. Avisa que pode aparecer informação sensível na área de transferência e permite limpar o histórico a partir do Spotlight. No macOS 27, as Definições do Sistema também permitem limpá-lo e escolher guardá-lo durante 30 minutos, 8 horas ou 7 dias."
  - q: "É seguro copiar o número do cartão no iPhone?"
    a: "A cópia fica na área de transferência até se copiar outra coisa, e o Clipboard universal pode colá-la durante algum tempo nos dispositivos Apple próximos. Qualquer app a que se permita ler a área de transferência consegue lê-la. Se um gestor da área de transferência a guardar, fica lá até ser apagada, por isso use um que reconheça números de cartão e proponha apagá-los, ou apague o elemento depois de colar."
  - q: "Outras apps conseguem ver a área de transferência do iPhone?"
    a: "Não sem que se saiba. Desde o iOS 14, o sistema mostra um aviso quando uma app lê, sem que isso lhe tenha sido pedido, algo que outra app copiou, e desde o iOS 16 pede primeiro autorização, a menos que a opção «Colar de outras apps» dessa app esteja definida como Permitir nas Definições."
  - q: "Devo usar um gestor da área de transferência se usar um gestor de palavras-passe?"
    a: "Sim, se o gestor da área de transferência ignorar as cópias que o gestor de palavras-passe marca como confidenciais. Copie as palavras-passe a partir da app ou do menu do próprio gestor de palavras-passe e não de uma extensão do navegador, ou deixe o preenchimento automático preenchê-las, para que nunca cheguem à área de transferência. As palavras-passe ficam no gestor de palavras-passe: um gestor da área de transferência não foi feito para as guardar."
mentioned_apps:
  - clippet
read_time: "6 min de leitura"
---

Um gestor da área de transferência é tão seguro como aquilo que ignora, o sítio onde guarda o resto e quem o consegue abrir. A marca que os gestores de palavras-passe põem nas suas cópias faz a maior parte do trabalho, mas só ajuda quando lá está.

## Seis pontos a verificar antes de confiar num gestor da área de transferência

| Ponto | Porque importa | Como é uma boa resposta |
|---|---|---|
| Ignora as cópias marcadas? | Os gestores de palavras-passe assinalam as palavras-passe que copiam | Ignora as cópias marcadas como confidenciais, temporárias ou geradas automaticamente, antes de as ler |
| Onde guarda e sincroniza os elementos? | O histórico é um registo de tudo o que se copiou | Nos dispositivos, e sincronizado apenas através do iCloud de cada pessoa, nunca no servidor do programador |
| O que diz a secção «Privacidade da app»? | A análise de dados e as contas enviam dados para outro lado | «Dados não recolhidos» na App Store, e nenhuma conta para criar |
| Pode ser bloqueado? | Quem tiver o telemóvel desbloqueado na mão consegue percorrer o histórico | Um bloqueio com Face ID, Touch ID ou o código |
| Os elementos sensíveis apagam-se sozinhos? | Um número de cartão não deve ficar meses no histórico | Um temporizador por elemento, ou a proposta de apagar o elemento quando contém um número de cartão |
| O que entra nas cópias de segurança? | Um ficheiro de cópia de segurança pode ser copiado para qualquer lado | Elementos sensíveis deixados de fora, ou a cópia de segurança encriptada |

## Como os gestores de palavras-passe marcam uma cópia como privada

No Mac, as apps combinaram algumas etiquetas extra que podem juntar ao que põem na área de transferência. Estão documentadas em [nspasteboard.org](http://nspasteboard.org/){: hreflang="en"} (em inglês):

| Marca | Significado, segundo o site |
|---|---|
| `org.nspasteboard.ConcealedType` | Conteúdo que deve ser tratado como confidencial |
| `org.nspasteboard.TransientType` | Conteúdo que só vai estar na área de transferência por um instante |
| `org.nspasteboard.AutoGeneratedType` | Conteúdo gerado por uma aplicação, que a pessoa não tencionava copiar |

Um gestor de palavras-passe junta a primeira marca quando se copia uma palavra-passe. Um gestor da área de transferência que respeita a convenção vê a marca e deixa a cópia fora do histórico. O site dirige o pedido precisamente a estas apps: software que mostra um histórico do conteúdo da área de transferência.

No iPhone e no iPad, as apps também podem dar um prazo de validade ao que copiam e impedir que a cópia chegue aos outros dispositivos. A [documentação UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês) da Apple descreve as duas opções.

## Onde a marca falha

A marca é uma cortesia, e só funciona quando a app que copia a aplica. A equipa do 1Password confirmou no [fórum da comunidade](https://www.1password.community/1password-at-home-31/passwords-copied-to-the-clipboard-from-the-browser-extensions-are-not-marked-as-concealed-19551){: hreflang="en"} (em inglês) que as palavras-passe copiadas a partir da extensão do navegador não são marcadas como ocultas, porque os navegadores dão poucos controlos da área de transferência às extensões, e em maio de 2025 não tinha nenhuma correção para anunciar. O conselho foi copiar a partir do Quick Access ou da app completa.

Um gestor da área de transferência não consegue distinguir uma palavra-passe sem marca de qualquer outro texto, por isso guarda-a. Dois hábitos fecham essa falha:

- Deixar o preenchimento automático ou o gestor de palavras-passe preencher o campo, para que a palavra-passe nunca chegue à área de transferência.
- Quando for mesmo preciso copiar, copiar a partir da app do próprio gestor de palavras-passe.

## Para onde vai uma cópia por si

A área de transferência não está só no dispositivo onde se copiou. A [documentação UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês) da Apple diz que, com sessão iniciada no iCloud, a área de transferência transfere automaticamente o conteúdo para os dispositivos próximos que usam a mesma conta iCloud. É o [Clipboard universal](https://support.apple.com/pt-pt/guide/iphone/iph220ea8dca/ios): precisa de Wi-Fi, Bluetooth e Handoff, funciona com os dispositivos a menos de 10 m um do outro e mantém a cópia disponível durante algum tempo.

No iPhone, uma app que lê a cópia de outra app sem uma ação da pessoa faz aparecer um aviso (iOS 14) ou pede autorização (iOS 16). O artigo [a área de transferência do iPhone tem histórico?](/pt/journal/iphone-clipboard-history/) explica essas regras e a definição «Colar de outras apps».

No Mac, o Spotlight guarda um histórico da área de transferência desde o macOS 26. O [manual da Apple](https://support.apple.com/pt-pt/guide/mac-help/mchl40d5b86b/mac) avisa que pode aparecer conteúdo sensível na área de transferência, e no macOS 27 as [definições do Spotlight](https://support.apple.com/pt-pt/guide/mac-help/mchl54d95e8a/mac) permitem guardá-lo durante 30 minutos, 8 horas ou 7 dias, ou limpá-lo. O artigo [como ver o histórico da área de transferência no Mac](/pt/journal/mac-clipboard-history/) trata do assunto por inteiro.

## Os números de cartão são a outra metade do risco

Os gestores de palavras-passe marcam as palavras-passe. Nada marca um número de cartão copiado de uma app do banco, de um e-mail ou de uma nota, por isso um gestor da área de transferência guarda-o como qualquer outro texto. Um gestor da área de transferência cuidadoso consegue reconhecer o padrão de um número de cartão e propor apagar o elemento ao fim de pouco tempo. Sem isso, apague o elemento depois de o colar.

## O que o Clippet faz

O [Clippet](/pt/apps/clippet/), a nossa app de área de transferência para iPhone, iPad e Mac, foi feito a pensar nestes pontos:

- **Cópias marcadas:** as cópias que os gestores de palavras-passe marcam como privadas são ignoradas antes de se ler o que quer que seja.
- **Números de cartão:** um número de cartão de pagamento copiado é assinalado, com a proposta de apagar esse elemento passados 30 minutos, ou noutro momento à escolha. Qualquer elemento pode ser programado para se apagar passados 15 minutos, uma hora, um dia ou numa data.
- **Armazenamento:** os elementos ficam nos dispositivos e só sincronizam através do iCloud privado de cada pessoa, que a Lagerland Apps não consegue ler. A sincronização com o iCloud pode ser desativada.
- **Dados:** a secção «Privacidade da app» na App Store diz «Dados não recolhidos», e a app não tem conta, anúncios, análise nem código de terceiros.
- **Bloqueio:** o Bloqueio da app põe-no atrás de Face ID, Touch ID, Optic ID ou do código, e com o Bloqueio da app ativo os widgets não mostram elementos.
- **Cópias de segurança:** os ficheiros de cópia de segurança não são encriptados, por isso os elementos que contêm um número de cartão ficam de fora.
- **Ligações:** ao guardar uma ligação, o Clippet obtém o título e a imagem desse site; desative «Obter pré-visualizações de ligações» e o Clippet nunca o contacta.

O Clippet não é um gestor de palavras-passe nem um cofre encriptado, e não encripta ele próprio os elementos. Uma cópia que o gestor de palavras-passe não marca é guardada como qualquer outra, por isso as palavras-passe ficam no sítio delas e copiam-se a partir da app do gestor de palavras-passe.

Para comparar a privacidade do Clippet com a de outras apps de área de transferência, veja o [Paste](/pt/alternatives/paste-app/), o [Maccy](/pt/alternatives/maccy/), o [Pastebot](/pt/alternatives/pastebot/) e o [Raycast](/pt/alternatives/raycast/).
