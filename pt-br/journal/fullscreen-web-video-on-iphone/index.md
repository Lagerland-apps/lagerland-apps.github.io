---
lang: pt-br
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /pt-br/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-23
date: 2026-12-23
title: "PIP no iPhone e tela cheia: por que os vídeos da web se comportam assim"
seo:
  title: "PIP no iPhone: como usar e por que às vezes não funciona"
  description: "Toque em Minimizar Vídeo para usar o PIP no iPhone. Veja como ele funciona no YouTube e na Netflix e por que vídeos da web pulam para a tela cheia."
  keywords:
    - pip iphone
    - pip iphone youtube
    - pip iphone netflix
    - pip iphone não funciona
    - como ativar pip iphone
    - pip safari iphone
    - vídeo em segundo plano iphone
    - vídeo tela cheia iphone
lede: "No iPhone, um vídeo da web pode pular para a tela cheia, começar sem som ou perder os botões do próprio site. Isso vem de poucas regras do WebKit, o motor dos navegadores no iPhone. Já o PIP, que põe o vídeo em uma janela pequena, depende de cada app e de cada site."
quick_answer: "Para usar o PIP no iPhone, toque no botão Minimizar Vídeo na janela do vídeo: ele vai para um canto da tela enquanto você usa outros apps. Só funciona com apps e vídeos compatíveis. Um vídeo da web pula para a tela cheia quando o site não usa o atributo playsinline, que o WebKit, o motor do Safari, pede para tocar o vídeo dentro da página. Ele só começa sozinho sem som, e na tela cheia os botões do site dão lugar aos do iOS."
excerpt: "Como usar o PIP no iPhone, inclusive no YouTube e na Netflix, e as regras do WebKit por trás da tela cheia, do início sem som e dos controles que somem."
faq:
  - q: "Por que alguns vídeos vão para tela cheia assim que dou play no iPhone?"
    a: "Desde o iOS 10, o WebKit só deixa um vídeo tocar dentro da página quando o site adiciona o atributo playsinline. Sem ele, o vídeo continua exigindo tela cheia no iPhone e abre assim logo que você dá play."
  - q: "Por que um vídeo da web não toca sozinho com som no iPhone?"
    a: "O WebKit só permite que um vídeo comece sem toque quando está mudo ou não tem faixa de áudio. Um vídeo com som espera você dar play. Por isso muitos sites começam mudos e mostram um botão para ligar o som."
  - q: "Por que os controles do site somem na tela cheia no iPhone?"
    a: "No iPhone, o Safari só põe em tela cheia o elemento de vídeo, sem o player do site em volta. O pedido para mudar isso é o bug 206854 do WebKit, que segue aberto. Os botões próprios do site, o menu de legendas e os controles de pular ficam na página, e o iOS mostra o player dele. No iPad e no Mac, o site pode levar o player inteiro para a tela cheia."
  - q: "Como usar o PIP em um vídeo da web no iPhone?"
    a: "Enquanto o vídeo toca, toque no botão Minimizar Vídeo na janela do vídeo. Ele diminui para um canto da tela, e você pode abrir outros apps. Afaste ou junte os dedos para mudar o tamanho, arraste para outro canto ou para fora da borda para esconder, e toque em “Restaurar Tela Cheia” para voltar. Funciona com apps e vídeos compatíveis."
  - q: "Todo navegador de iPhone segue essas regras?"
    a: "Os navegadores feitos com o WebKit, que incluem o Safari e a maioria dos navegadores de iPhone, seguem as mesmas regras de vídeo. O navegador ainda pode mudar o que acontece em volta. O OneHander, por exemplo, abre o vídeo que você inicia em um player próprio, em tela cheia, com os botões do navegador ainda na tela."
mentioned_apps:
  - onehander
read_time: "6 min de leitura"
---

Para usar o PIP no iPhone, toque no botão **Minimizar Vídeo** na janela do vídeo. Ele vai para um canto da tela, e você continua usando o celular. Quando um vídeo da web se comporta de um jeito estranho, como abrir em tela cheia sem você pedir, a causa costuma ser uma regra do WebKit, o motor do Safari e da maioria dos navegadores no iPhone.

| O que você vê | A regra por trás | Fonte |
|---|---|---|
| O vídeo pula para tela cheia quando você dá play | Sem o atributo `playsinline`, o vídeo exige tela cheia no iPhone | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (em inglês) |
| O vídeo começa sozinho, mas mudo | Começar sem toque só é permitido para vídeo mudo ou sem áudio | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (em inglês) |
| Os botões do site somem na tela cheia | No iPhone, só o elemento de vídeo vai para tela cheia, sem o player do site | [Bug 206854 do WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (em inglês) |
| Os botões de voltar e de abas somem na tela cheia | O player do próprio iOS cobre o navegador | |
| O vídeo segue tocando em uma janela pequena | PIP, iniciado pelo botão Minimizar Vídeo | [Apple](https://support.apple.com/pt-br/guide/iphone/iphcc3587b5d/ios) |

## Como usar o PIP no iPhone

Segundo o [manual do iPhone](https://support.apple.com/pt-br/guide/iphone/iphcc3587b5d/ios), toque no botão Minimizar Vídeo na janela do vídeo que você está vendo. Ele diminui para um dos cantos, e você pode ir para a Tela de Início e abrir outros apps. Com a janela pequena na tela:

- Afaste os dedos sobre ela para aumentar e junte para diminuir.
- Arraste para outro canto da tela.
- Arraste para fora da borda esquerda ou direita para esconder.
- Toque nela para ver os controles. O botão “Restaurar Tela Cheia” traz o vídeo de volta à tela cheia, e o botão Fechar fecha a janela.

O PIP também pode começar sozinho. Com a opção “Iniciar PiP Automaticamente” ativada em Ajustes > Geral > PIP, o vídeo continua na janela pequena quando você passa o dedo para cima para ir à Tela de Início ou usar outro app.

## PIP no iPhone com YouTube e Netflix

No YouTube, basta sair do app com um vídeo tocando para ele ir para a janela pequena, desde que o PIP esteja ativado, segundo a [Ajuda do YouTube](https://support.google.com/youtube/answer/7552722?hl=pt-BR&co=GENIE.Platform%3DiOS). O iPhone precisa ter o iOS 15 ou mais recente. São dois ajustes: “Iniciar PiP Automaticamente” no iPhone e a opção de picture-in-picture em Reprodução, nas configurações do app do YouTube. Conteúdo musical, como videoclipes oficiais, músicas infantis e covers, só entra em PIP para quem assina o YouTube Premium. Os outros vídeos não pedem assinatura.

Na Netflix, o PIP começa quando você vai para a Tela de Início ou troca de app durante um título. É preciso ter o iOS 14 ou mais recente, e o recurso não está disponível no iPhone nem no iPad na experiência com anúncios, segundo a [Central de Ajuda da Netflix](https://help.netflix.com/pt/node/588724338955364).

## PIP no iPhone não funciona: o que conferir

1. O app ou o vídeo pode não ser compatível com o PIP, avisa a Apple. Por isso alguns sites não oferecem o recurso.
2. Veja se “Iniciar PiP Automaticamente” está ativado em Ajustes > Geral > PIP.
3. No YouTube, confira a versão do iOS, a opção de picture-in-picture do app e se o vídeo é musical.
4. Na Netflix, confira se o seu plano tem anúncios.

## Vídeo em segundo plano no iPhone, só com o som

O PIP mantém a imagem na tela. No YouTube, o recurso “Tocar em segundo plano” é outro: só funciona nos apps para celular e [exige uma assinatura do YouTube Premium](https://support.google.com/youtube/answer/7437614?hl=pt-BR&co=GENIE.Platform%3DiOS). Se o vídeo é um arquivo seu e você só quer o som, dá para [extrair o áudio do vídeo](/pt-br/journal/extrair-audio-de-video/).

## Por que o vídeo vai direto para tela cheia

Antes do iOS 10, o Safari no iPhone tocava os vídeos da web em tela cheia. Em 2016, o engenheiro do WebKit Jer Noble descreveu a mudança em [um texto sobre as novas regras de vídeo](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (em inglês): um vídeo com o atributo `playsinline` pode tocar dentro da página, e um vídeo sem ele continua exigindo tela cheia no iPhone.

Por isso dois sites podem agir de forma tão diferente. Um marca os vídeos para tocar na página, com os controles dele. O outro não marca, e cada play abre a tela cheia. Os dois seguem as regras, e a escolha é de cada site.

## Por que o vídeo começa sem som

O mesmo texto define a regra para tocar sozinho. Um vídeo pode começar sem toque se o arquivo não tiver faixa de áudio ou se estiver marcado como mudo. Com som, ele espera você. Os sites que querem movimento na página, em prévias, banners e feeds, começam mudos e oferecem um botão para ligar o som.

## Por que os botões do site somem na tela cheia

No Mac e no iPad, um site pode levar o player inteiro para a tela cheia: o vídeo e os botões de pular, legendas, qualidade e próximo episódio. No iPhone, o Safari só deixa o elemento de vídeo ir para a tela cheia. O pedido para liberar isso no iPhone é o [bug 206854 do WebKit](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (em inglês), aberto em janeiro de 2020 e ainda sem solução em 23 de dezembro de 2026.

Então, quando você toca no botão de tela cheia de um site, o navegador entrega só o vídeo ao player do iOS. Os controles do site ficam na página, e a barra de progresso do iOS aparece na parte de baixo da imagem. Os botões de voltar e de abas e a barra de endereço ficam escondidos até você sair da tela cheia.

## O que um navegador pode mudar

Todo navegador feito com o WebKit segue essas regras. O que ele pode mudar é o que acontece em volta do vídeo.

O [OneHander](/pt-br/apps/onehander/) é o nosso app, um navegador de vídeo para iPhone que trabalha dentro dessas regras. Quando você dá play, o vídeo abre em tela cheia no player do OneHander, com botões para voltar e avançar 10 segundos, reproduzir e pausar, ajustar ou preencher a tela e tirar o som, ao lado de voltar, abas e recarregar. O botão de tela cheia do próprio site abre o mesmo player. Vídeos mudos que tocam sozinhos e prévias minúsculas ficam na página. Uma linha do tempo na borda da tela substitui a barra de progresso embaixo da imagem. Com “Keep Playing in Background” ativado, o som continua se você trocar de app ou bloquear a tela.

Há limites. O OneHander não tem botão próprio de PIP, porque o WebKit só inicia o PIP com um toque dentro da página; o player do site ainda pode iniciá-lo. Players com DRM ou que escondem o elemento de vídeo não podem ser controlados. Se um site funcionar melhor com o player dele, desative “Open Videos in Player” nos ajustes do app. A interface do OneHander é só em inglês.

Se o PIP é o recurso que mais importa para você, o comparativo com o [YubePiP](/pt-br/alternatives/yubepip/) apresenta um navegador feito para a janela flutuante, e o comparativo com o [Video Lite](/pt-br/alternatives/video-lite/) põe dois navegadores de vídeo lado a lado. Para o lado prático, leia [como ver vídeos da web no iPhone com uma mão](/journal/watch-web-video-one-handed-iphone/){: hreflang="en"} (em inglês).

## Fontes

Consultadas em 23 de dezembro de 2026.

- [Apple: Multitarefa com PIP no iPhone](https://support.apple.com/pt-br/guide/iphone/iphcc3587b5d/ios)
- [Ajuda do YouTube: Como usar o picture-in-picture](https://support.google.com/youtube/answer/7552722?hl=pt-BR&co=GENIE.Platform%3DiOS)
- [Ajuda do YouTube: A reprodução em segundo plano não funciona](https://support.google.com/youtube/answer/7437614?hl=pt-BR&co=GENIE.Platform%3DiOS)
- [Netflix: Como usar o modo Picture in Picture](https://help.netflix.com/pt/node/588724338955364)
- [WebKit: novas regras de vídeo no iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (em inglês)
- [WebKit: bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (em inglês)
