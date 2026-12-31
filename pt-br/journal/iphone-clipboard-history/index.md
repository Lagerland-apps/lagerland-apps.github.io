---
lang: pt-br
layout: journal
slug: iphone-clipboard-history
ref: /journal/iphone-clipboard-history/
permalink: /pt-br/journal/iphone-clipboard-history/
translated_from: 2026-12-03
last_updated: 2026-12-23
date: 2026-12-23
title: "Onde fica a área de transferência do iPhone e por que não há histórico"
seo:
  title: "Onde fica a área de transferência do iPhone"
  description: "A área de transferência do iPhone não tem tela própria: guarda uma cópia por vez, que você vê ao colar. Saiba por que não há histórico e o que fazer."
  keywords:
    - onde fica a área de transferência do iphone
    - área de transferência iphone onde fica
    - como ver histórico da área de transferência iphone
    - onde fica o histórico de copiar e colar no iphone
    - tem como ver o histórico de copiar e colar
    - permitir colar iphone
    - área de transferência iphone limpar
lede: "Você copia um telefone, depois um endereço, e o telefone some. O iPhone não tem histórico da área de transferência, e duas regras que a Apple criou de propósito impedem que um app guarde suas cópias em segundo plano. Há um ajuste que tira o aviso de Permitir Colar e quatro formas de guardar o que você copia."
quick_answer: "A área de transferência do iPhone não fica em nenhum app ou menu. Para ver o que está nela, mantenha pressionado um campo de texto e toque em Colar. Ela guarda uma cópia por vez, e cada nova substitui a anterior: nem o iOS 26 nem o iOS 27 têm uma lista das cópias antigas. Para ter um histórico, você precisa de um app, que no iPhone salva a cópia quando você o abre ou envia algo para ele."
excerpt: "Onde fica a área de transferência do iPhone, as duas regras da Apple que impedem os apps de salvar cópias em segundo plano, o ajuste “Colar de Outros Apps” e quatro formas de ter um histórico mesmo assim."
faq:
  - q: "O iPhone tem histórico da área de transferência?"
    a: "Não. A área de transferência do iPhone guarda uma cópia por vez, e cada nova substitui a anterior. Nem o iOS 26 nem o iOS 27 têm uma lista das cópias antigas. Para ter um histórico, você precisa de um app de área de transferência, que no iPhone salva uma cópia quando você o abre ou envia algo para ele, porque o iOS não deixa apps lerem a área de transferência em segundo plano."
  - q: "Como ver o que copiei antes no iPhone?"
    a: "Só a cópia mais recente está lá: mantenha pressionado um campo de texto e toque em Colar para vê-la. O que você copiou antes foi substituído, a menos que um app de área de transferência tenha salvado na hora. Com um app desses, abra-o depois de copiar algo que vai querer mais tarde e autorize a leitura nos Ajustes, para ele salvar sem perguntar."
  - q: "Por que o iPhone pede para Permitir Colar?"
    a: "Desde o iOS 16, o sistema pede sua aprovação quando um app quer ler algo que você copiou em outro, a não ser que a ação de colar parta de você, por exemplo ao tocar em Colar ou em um botão de colar do sistema. A Apple criou o pedido para que os apps não leiam sua área de transferência sem você saber. Desde o iOS 14, o sistema já mostrava um aviso quando isso acontecia."
  - q: "Como parar o aviso de Permitir Colar em um app?"
    a: "Abra Ajustes, encontre o app e toque em “Colar de Outros Apps”. Dá para manter a pergunta a cada vez, bloquear a leitura ou autorizá-la de vez. Autorizado, o app lê o que você copiou em outros apps sem perguntar. Faça isso só com um app em que você confia."
  - q: "Um app de área de transferência salva as cópias em segundo plano no iPhone?"
    a: "Não. Quando você sai de um app, o iOS o coloca em segundo plano e depois o suspende, então ele não está rodando quando você copia algo em outro. Além disso, ler a cópia de outro app sem uma ação sua gera um aviso ou um pedido de permissão. No iPhone, o app salva quando você o abre ou quando envia a cópia pelo menu de compartilhamento, por um widget ou pelo teclado dele. No Mac, apps desse tipo podem salvar todas as cópias em segundo plano."
  - q: "Como colar no Mac o que copiei no iPhone?"
    a: "A Área de Transferência Universal da Apple cola sua cópia mais recente em um Mac ou iPad a até 10 metros, com a mesma Conta Apple e Wi-Fi, Bluetooth e Handoff ativados. Ela leva um item só e o guarda por pouco tempo. Para um histórico que você possa consultar depois em outro aparelho, use um app que sincroniza, como o Clippet, pelo seu próprio iCloud."
mentioned_apps:
  - clippet
read_time: "6 min de leitura"
---

A área de transferência do iPhone não aparece em nenhum app ou menu. Para ver o que está nela, mantenha pressionado um campo de texto (uma nota nova serve) e toque em Colar. Ela guarda uma cópia, a próxima a substitui e não existe histórico: o iOS foi projetado assim. Duas regras do sistema também impedem um app de guardar esse histórico por você em segundo plano.

## O que a área de transferência do iPhone faz e não faz

| Pergunta | Resposta no iOS 26 e no iOS 27 | Fonte |
|---|---|---|
| Quantas cópias ela guarda? | Uma. A nova substitui a antiga | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês) |
| Há uma lista das cópias anteriores? | Não | |
| Posso colar no Mac o que copiei no iPhone? | Sim, com a Área de Transferência Universal, por pouco tempo e a até 10 metros | [Suporte da Apple](https://support.apple.com/pt-br/guide/iphone/iph220ea8dca/ios) |
| Um app consegue ler o que copiei em outro? | Só com um aviso (desde o iOS 14) ou com sua aprovação (desde o iOS 16), a menos que a colagem parta de você | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês), [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (em inglês) |
| Um app de área de transferência salva cópias enquanto está fechado? | Não | [Ciclo de vida do app](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (em inglês) |
| O Mac tem histórico? | Sim, no Spotlight desde o macOS 26; o macOS 27 pode mantê-lo por até 7 dias | [Suporte da Apple](https://support.apple.com/pt-br/guide/mac-help/mchl40d5b86b/mac) |

## Primeira regra: ao sair do app, ele para de rodar

Quando você troca de app, o iOS coloca o anterior em segundo plano e, logo depois, o suspende. A [documentação de ciclo de vida da Apple](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle){: hreflang="en"} (em inglês) diz que um app em segundo plano deve trabalhar o mínimo possível, de preferência nada. Suspenso, ele não executa nada, então não percebe que você copiou algo no Safari ou no Mail.

O iOS deixa apps continuarem em segundo plano apenas para [finalidades definidas](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes){: hreflang="en"} (em inglês), como tocar áudio ou usar a localização na navegação. Acompanhar a área de transferência não está entre elas. Por isso, no iPhone, nenhum app de área de transferência vê suas cópias enquanto está fechado, não importa como tenha sido feito.

## Segunda regra: ler a cópia de outro app depende de você

A área de transferência costuma ter coisas privadas: uma senha, um endereço, uma mensagem que você ia enviar. A Apple restringiu o acesso em duas etapas:

- **O iOS 14** mostra um aviso quando um app lê algo que outro copiou, a menos que você tenha pedido a colagem. A [página UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard){: hreflang="en"} (em inglês) explica que o sistema reconhece a sua intenção por interações como tocar em um controle do próprio sistema ou pressionar Command + V.
- **O iOS 16** vai além: quando a colagem parte do próprio app, um alerta pede sua aprovação antes. A [página UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol){: hreflang="en"} (em inglês) descreve o alerta e o botão de colar do sistema, que dispensa o pedido.

É nesse alerta que aparece “Permitir Colar”. Ele protege você e também é o motivo pelo qual um app de área de transferência no iPhone não salva cópias em silêncio sem sua permissão.

## Como tirar o aviso de Permitir Colar

Cada app que lê a área de transferência tem a própria opção: abra Ajustes, encontre o app e procure **“Colar de Outros Apps”**. São três escolhas:

| Escolha | O que acontece |
|---|---|
| Pergunta a cada vez | O iOS pergunta cada vez que o app quer ler algo copiado em outro |
| Bloqueio | O app não lê cópias de outros apps |
| Autorização | O app lê sem perguntar |

Em um app de área de transferência em que você confia, autorizar faz o salvamento parecer automático: você abre o app e a cópia mais recente já está lá. Dê essa autorização só a apps aos quais você confiaria tudo o que copia.

## Como ter um histórico da área de transferência no iPhone

Há quatro formas. Todas funcionam porque é você quem abre o app ou envia a cópia para ele.

1. **Abra o app depois de copiar.** Ao ser aberto, ele salva o que estiver na área de transferência. Com a leitura autorizada em “Colar de Outros Apps”, você não precisa fazer mais nada.
2. **Use o menu de compartilhamento.** Compartilhe um link, uma foto ou um arquivo de qualquer app e escolha o app de área de transferência; ele salva o item sem você precisar copiar antes.
3. **Toque num botão de widget.** Um widget na Tela de Início pode abrir o app só pelo tempo necessário para salvar a cópia mais recente.
4. **Use um teclado de área de transferência.** Um teclado de terceiros pode mostrar seus itens salvos e digitá-los em qualquer app. A maioria pede que você ative **“Permitir Acesso Total”**, que deixa o teclado e o app dele compartilharem dados; o [guia da Apple sobre o acesso dos teclados](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard){: hreflang="en"} (em inglês) lista o que essa opção libera. Campos de senha sempre mudam para o teclado do sistema, então o teclado de terceiros nunca vê o que você digita ali.

No Mac, nada disso é necessário. O macOS deixa um app de área de transferência rodar na barra de menus e salvar cada cópia na hora, e o Spotlight pode manter um histórico curto desde o macOS 26. Os atalhos estão em [como ver o histórico da área de transferência no Mac](/pt-br/journal/mac-clipboard-history/). Para levar a cópia de um aparelho ao outro, veja [copiar no iPhone e colar no Mac](/pt-br/journal/copiar-no-iphone-e-colar-no-mac/).

## Como limpar a área de transferência do iPhone

Como ela guarda um item só, basta copiar outra coisa, uma palavra qualquer, para substituir o que estava lá. Se você usa um app de histórico, apague também o item dentro dele.

## Como o Clippet funciona dentro dessas regras

O [Clippet](/pt-br/apps/clippet/) é nosso app de área de transferência para iPhone, iPad e Mac, e segue as duas regras:

- No iPhone e no iPad, salva sua cópia mais recente sempre que você o abre. Autorize a leitura em “Colar de Outros Apps” e o iOS para de perguntar.
- O botão **“Colar Última Cópia”** do widget Último Item e o botão **Salvar** do Teclado Clippet salvam uma cópia sem abrir a biblioteca, e o menu de compartilhamento envia qualquer coisa de qualquer app para o Clippet.
- No Mac, salva todas as cópias em segundo plano, mesmo com a janela fechada, e a Sincronização do iCloud leva os itens ao iPhone e ao iPad pelo seu próprio iCloud.

Ele guarda textos, links, imagens, vídeos, PDFs, áudio, arquivos e código, cada um com prévia, e uma busca encontra a cópia da semana passada. No iPhone, ele não salva cópias enquanto está fechado, porque nenhum app consegue.

Para escolher entre apps, os comparativos com o [Paste](/pt-br/alternatives/paste-app/), o [Maccy](/pt-br/alternatives/maccy/), o [Pastebot](/pt-br/alternatives/pastebot/) e o [Raycast](/pt-br/alternatives/raycast/) dizem onde cada um é a melhor escolha. Antes de deixar qualquer app guardar tudo o que você copia, leia [o que um gerenciador de área de transferência faz com senhas e cartões](/journal/clipboard-manager-passwords-privacy/){: hreflang="en"} (em inglês).
