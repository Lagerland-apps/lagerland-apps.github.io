---
lang: pt
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /pt/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Porque o vídeo da web é diferente no iPhone: ecrã inteiro, reprodução na página e picture-in-picture"
seo:
  title: "Vídeo em ecrã inteiro no iPhone: porque a web é diferente"
  description: "Porque os vídeos da web no iPhone saltam para ecrã inteiro, não arrancam com som e perdem os controlos do site, e como funciona o picture-in-picture."
  keywords:
    - vídeo em ecrã inteiro iphone
    - vídeo ecrã inteiro safari iphone
    - leitor de vídeo web iphone
    - porque o vídeo abre em ecrã inteiro no iphone
    - playsinline iphone
    - picture in picture iphone
    - reprodução automática de vídeo iphone
lede: "O mesmo site de vídeos pode parecer outro produto no iPhone. Os vídeos saltam para ecrã inteiro, recusam-se a começar com som ou perdem os botões do site assim que ocupam o ecrã. Tudo isto vem de algumas regras do WebKit, o motor que os navegadores do iPhone usam, e conhecidas as regras, o comportamento estranho faz sentido."
quick_answer: "Os vídeos da web comportam-se de outra forma no iPhone por causa das regras do WebKit, o motor de navegação por trás do Safari e da maioria dos navegadores do iPhone. Um vídeo só é reproduzido dentro da página quando o site o marca com o atributo playsinline; sem ele, a reprodução passa logo para ecrã inteiro. Um vídeo só pode começar sozinho quando está sem som ou não tem som. E no iPhone só o próprio elemento de vídeo pode passar a ecrã inteiro, por isso um site não consegue levar para ecrã inteiro o leitor completo, com os seus botões próprios, como consegue no iPad ou no Mac. O vídeo em ecrã inteiro é assim reproduzido no leitor do próprio iOS, que tapa o navegador até se sair. O picture-in-picture reduz o vídeo a um canto do ecrã: toca-se no botão de picture-in-picture na janela de vídeo, nas apps e nos vídeos que o suportam."
excerpt: "Reprodução na página, reprodução automática sem som, ecrã inteiro só para o vídeo e picture-in-picture: as regras do WebKit por trás das particularidades do vídeo da web no iPhone, com fontes da Apple e do WebKit, e o que um navegador de vídeos consegue e não consegue mudar."
faq:
  - q: "Porque é que alguns vídeos passam a ecrã inteiro mal se carrega em reproduzir no iPhone?"
    a: "Desde o iOS 10, o WebKit só deixa um vídeo ser reproduzido dentro da página se o site lhe acrescentar o atributo playsinline. Um vídeo sem esse atributo continua a exigir ecrã inteiro para ser reproduzido no iPhone, por isso carregar em reproduzir abre-o logo em ecrã inteiro."
  - q: "Porque é que um vídeo da web não arranca sozinho com som no iPhone?"
    a: "O WebKit só deixa um vídeo começar sem um toque quando está sem som ou quando o ficheiro não tem faixa de áudio. Um vídeo com som espera que se carregue em reproduzir. É por isso que tantos sites arrancam sem som e mostram um botão para ligar o som."
  - q: "Porque desaparecem os controlos de vídeo do site em ecrã inteiro no iPhone?"
    a: "No iPhone, o Safari só deixa passar a ecrã inteiro o elemento de vídeo, e não o leitor do site à volta dele. O bug 206854 do WebKit, ainda aberto, acompanha o pedido para mudar isto. Os botões próprios do site, os menus de legendas e os controlos para saltar ficam na página, e o iOS mostra o seu próprio leitor. No iPad e no Mac, os sites podem levar o leitor completo para ecrã inteiro."
  - q: "Como usar o picture-in-picture com um vídeo da web no iPhone?"
    a: "Com um vídeo a ser reproduzido, toque no botão de picture-in-picture na janela de vídeo. O vídeo encolhe para um canto do ecrã e é possível abrir outras apps. Afaste ou junte os dedos para mudar o tamanho, arraste-o para outro canto ou para fora da extremidade para o ocultar, e toque no botão da janela pequena para voltar ao ecrã completo. Funciona com as apps e os vídeos que o suportam."
  - q: "Todos os navegadores do iPhone seguem estas regras?"
    a: "Os navegadores construídos sobre o WebKit, o que inclui o Safari e a maioria dos navegadores do iPhone, seguem as mesmas regras de vídeo. Um navegador pode, ainda assim, mudar o que acontece à volta delas. O OneHander, por exemplo, abre um vídeo iniciado numa página no seu próprio leitor em ecrã inteiro, com os botões do navegador ainda no ecrã."
mentioned_apps:
  - onehander
read_time: "5 min de leitura"
---

O vídeo da web no iPhone segue algumas regras definidas pelo WebKit, o motor por trás do Safari e da maioria dos navegadores do iPhone. Cada uma explica um comportamento que parece um erro.

| O que se vê | A regra por trás | Fonte |
|---|---|---|
| Um vídeo salta para ecrã inteiro mal se carrega em reproduzir | Sem o atributo `playsinline`, o vídeo exige ecrã inteiro no iPhone | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (em inglês) |
| Um vídeo começa sozinho, mas sem som | A reprodução automática sem um toque só é permitida para vídeo sem som ou silencioso | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (em inglês) |
| Os botões do site desaparecem em ecrã inteiro | No iPhone, só o elemento de vídeo pode passar a ecrã inteiro, e não o leitor do site | [Bug 206854 do WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (em inglês) |
| Voltar e os separadores desaparecem em ecrã inteiro | O leitor do próprio iOS tapa o navegador | |
| Um vídeo continua a ser reproduzido numa janela pequena | O picture-in-picture, iniciado com o botão na janela de vídeo | [Apple](https://support.apple.com/pt-pt/guide/iphone/iphcc3587b5d/ios) |

## Na página ou em ecrã inteiro: a regra playsinline

Antes do iOS 10, o Safari do iPhone reproduzia os vídeos da web em ecrã inteiro. Em 2016, o engenheiro do WebKit Jer Noble descreveu a mudança em [New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (em inglês): um vídeo marcado com o atributo `playsinline` pode ser reproduzido dentro da página, enquanto um vídeo sem ele continua a exigir o modo de ecrã inteiro para ser reproduzido no iPhone.

É por isso que dois sites se comportam de forma tão diferente. Um marca os vídeos para serem reproduzidos na página, e eles correm na página com os controlos do site. O outro não o faz, e cada toque em reproduzir atira o vídeo para ecrã inteiro. Os dois cumprem as regras; cada site fez a sua escolha.

## Porque a reprodução automática começa sem som

O mesmo artigo fixou a regra da reprodução automática. Um vídeo pode começar sem um toque se o ficheiro não tiver faixa de áudio ou se estiver marcado como `muted`. Um vídeo com som espera. Os sites que querem movimento na página, como pré-visualizações, banners e feeds, arrancam sem som e oferecem um botão para o ligar. É por isso que uma pré-visualização é reproduzida em silêncio até se tocar nela.

## Porque os controlos do site desaparecem em ecrã inteiro

Num Mac ou num iPad, um site pode levar para ecrã inteiro o leitor completo: o vídeo e os seus próprios botões para saltar, legendas, qualidade e o episódio seguinte. No iPhone, o Safari só deixa passar a ecrã inteiro o próprio elemento de vídeo. O pedido para acrescentar a Fullscreen API ao iPhone é o [bug 206854 do WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (em inglês), aberto em janeiro de 2020 e ainda aberto a 3 de dezembro de 2026.

Assim, quando o botão de ecrã inteiro de um site funciona no iPhone, o navegador entrega o vídeo sozinho ao leitor do próprio iOS. Os controlos próprios do site ficam para trás, na página. Aparecem em vez deles os controlos do iOS, com a barra de progresso a atravessar a parte de baixo da imagem, e o navegador à volta desaparece: Voltar, os separadores e a barra de endereço ficam escondidos até se sair do ecrã inteiro.

## Onde entra o picture-in-picture

O picture-in-picture é a forma que o iOS tem de manter um vídeo a correr enquanto se faz outra coisa. O [manual da Apple sobre o picture-in-picture](https://support.apple.com/pt-pt/guide/iphone/iphcc3587b5d/ios) manda tocar no botão de picture-in-picture na janela de vídeo; o vídeo reduz-se a um canto do ecrã e é possível abrir outras apps. Afastar ou juntar os dedos muda o tamanho, arrastar leva-o para outro canto, arrastá-lo para fora da extremidade esquerda ou direita oculta-o, e um toque no botão da janela pequena volta ao ecrã completo. A Apple avisa que funciona com as apps e os vídeos que o suportam, por isso alguns sites não o oferecem.

## O que um navegador consegue mudar, e o que não consegue

Todos os navegadores construídos sobre o WebKit seguem estas regras. O que podem mudar é o que acontece à volta do vídeo.

O [OneHander](/pt/apps/onehander/), o navegador de vídeos que fazemos para iPhone, funciona dentro dessas regras. Quando se toca em reproduzir num vídeo, o OneHander abre-o em ecrã inteiro no seu próprio leitor, e não no do iOS, com recuar e avançar 10 segundos, reproduzir e pausar, Fit ou Fill e silenciar ao lado de Back, Tabs e Reload. O botão de ecrã inteiro do próprio site abre o mesmo leitor. A reprodução automática sem som e as pré-visualizações pequenas ficam na página, por isso um banner silencioso não toma conta do ecrã. Uma régua no rebordo do ecrã substitui a barra de progresso que atravessa a parte de baixo da imagem.

Alguns limites mantêm-se. O OneHander não tem um botão de picture-in-picture próprio, porque o WebKit só inicia o picture-in-picture a partir de um toque dentro da página; o leitor do próprio site pode iniciá-lo na mesma. Os leitores que usam DRM, e os que escondem o elemento de vídeo, não podem ser controlados. Se um site funcionar melhor com o seu próprio leitor, desative «Open Videos in Player» nas definições.

Para o lado prático, leia [como ver vídeos da web com uma só mão no iPhone](/pt/journal/watch-web-video-one-handed-iphone/). Se o picture-in-picture for a funcionalidade que mais interessa, a nossa comparação com o [YubePiP](/pt/alternatives/yubepip/) trata de um navegador construído à volta dele, e [o OneHander e o Video Lite](/pt/alternatives/video-lite/) compara dois navegadores de vídeo.
