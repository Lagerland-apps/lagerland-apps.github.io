---
lang: pt
layout: journal
slug: fitting-a-whole-war-on-a-phone-screen
ref: /journal/fitting-a-whole-war-on-a-phone-screen/
permalink: /pt/journal/fitting-a-whole-war-on-a-phone-screen/
translated_from: 2026-12-03
last_updated: 2026-12-03
date: 2026-12-03
title: "Uma guerra inteira num ecrã de telemóvel: como foi desenhado o Sabres & Rails"
seo:
  title: "Um jogo de estratégia da Guerra Civil para iPhone e iPad"
  description: "Como o Sabres & Rails mete uma guerra num telemóvel: um mapa de 25 territórios, turnos mês a mês, um controlo por unidade e dois jogadores num só ecrã."
  keywords:
    - jogo guerra civil americana iphone
    - jogo de estratégia por turnos com batalhas em tempo real
    - jogos de estratégia ipad
    - jogos ipad para 2 jogadores
    - jogo de guerra para dois no mesmo ecrã
    - controlos táteis jogo de estratégia
    - sabres and rails
lede: "Uma guerra é longa, o ecrã de um telemóvel é pequeno e um jogo tem muitas vezes só alguns minutos livres. O Sabres & Rails teve de contar com as três coisas. Este artigo percorre o desenho do jogo: um mapa que se joga um movimento de cada vez, batalhas com um controlo por unidade, uma forma de saltar as batalhas por completo e um ecrã dividido para dois."
quick_answer: "O Sabres & Rails mete uma Guerra Civil Americana inteira num iPhone ou iPad: divide-a em duas camadas e deixa parar depois de qualquer movimento. A primeira camada é um mapa dos Estados Unidos em 25 territórios, desenhados a partir das fronteiras atuais dos estados e agrupados, onde a União e a Confederação jogam à vez, mês a mês, a partir de janeiro do ano de início escolhido: 1861, 1862, 1863 ou 1864. O jogo guarda depois de cada movimento, por isso uma guerra joga-se em sessões curtas e retoma-se exatamente onde ficou. A segunda camada abre-se quando os exércitos se encontram no modo Arcada: uma batalha em tempo real num de cinco campos de batalha, em que cada tipo de unidade tem o seu controlo. Mantém-se o dedo premido para apontar os canhões e solta-se para disparar, arrasta-se para fazer marchar a infantaria e toca-se para disparar uma descarga, arrasta-se para guiar a cavalaria e toca-se para golpear com o sabre. O modo Estratégia salta o campo de batalha e calcula cada resultado no mapa, e os assaltos a comboios e a fortes podem ficar em Automático. Duas pessoas podem partilhar um dispositivo, jogando à vez no mapa e travando a mesma batalha ao mesmo tempo com o ecrã dividido."
faq:
  - q: "É possível parar uma guerra a meio e voltar mais tarde?"
    a: "Sim. O Sabres & Rails guarda depois de cada movimento, por isso pode fechar-se a meio de uma campanha e retomá-la exatamente onde ficou. Funciona offline, por isso uma guerra pode continuar em voos e viagens de comboio."
  - q: "É preciso travar as batalhas em tempo real?"
    a: "Não. Escolha Estratégia em vez de Arcada na preparação e a guerra inteira joga-se no mapa, com o resultado de cada batalha calculado pelo jogo. Os assaltos ao comboio e ao forte também podem ficar em Automático, cada um por si."
  - q: "Como funcionam os controlos táteis na batalha?"
    a: "Toque num soldado, num cavaleiro ou num canhão para comandar o respetivo grupo. Arraste para mover os canhões para cima e para baixo, mantenha premido para encher o indicador de alcance e solte para disparar. Arraste para fazer marchar a infantaria e toque para disparar uma descarga. Arraste para guiar a cavalaria e galopar em frente, e toque para golpear com os sabres. A primeira batalha de cada jogo começa com os controlos indicados no ecrã."
  - q: "Como partilham duas pessoas o mesmo iPhone ou iPad?"
    a: "Defina os dois lados como Humano na preparação. No mapa joga-se à vez, e o dispositivo passa de mão em mão quando o jogo o indica. Quando os exércitos se encontram no modo Arcada, os dois travam a mesma batalha ao mesmo tempo com o ecrã dividido, a União na metade esquerda e a Confederação na direita, cada lado com os seus próprios controlos. Não há jogo online."
  - q: "O mapa do Sabres & Rails é historicamente rigoroso?"
    a: "É a leitura que um jogo faz da guerra, e não uma simulação histórica. Os 25 territórios partem das fronteiras atuais dos estados, agrupadas em territórios de jogo, e cada ano de início só segue por alto a linha da frente desse mês de janeiro."
  - q: "Como é que o Sabres & Rails ensina quem nunca jogou?"
    a: "Com um tutorial guiado que é um jogo curto à parte. O seu capitão explica cada passo: mover um exército, ocupar um território, travar uma batalha, viajar de comboio e o comboio do ouro. Nunca mexe na guerra guardada e é grátis do princípio ao fim."
mentioned_apps:
  - sabres-and-rails
read_time: "6 min de leitura"
excerpt: "O desenho do Sabres & Rails: um mapa de 25 territórios jogado mês a mês e guardado depois de cada movimento, batalhas em tempo real com um controlo tátil por unidade, o modo Estratégia e as cenas em Automático para quem quer ficar à mesa do mapa, um ecrã dividido para dois jogadores e um tutorial que é um jogo à parte."
---

O [Sabres & Rails](/pt/apps/sabres-and-rails/) partiu de uma ideia: quando dois exércitos se encontram no mapa, quem joga deve estar no campo com eles, a apontar os canhões e a escolher o momento da carga, e o mapa deve viver com o que lá se conseguiu. Pôr isto a funcionar num iPhone obrigou a resolver vários problemas ao mesmo tempo. A tabela resume-os, e as secções seguintes tratam de cada um.

## Os problemas, e o que o jogo faz com eles

| O problema | O que o Sabres & Rails faz |
|---|---|
| Uma guerra é longa, e a maioria das sessões é curta | Os turnos avançam mês a mês, um lado de cada vez, e o jogo guarda depois de cada movimento |
| Um continente é grande, e o ecrã é pequeno | 25 territórios, na horizontal: dois dedos ampliam o mapa e um arrastar mostra o resto |
| As batalhas pedem controlo preciso debaixo do polegar | Cada tipo de unidade tem o seu controlo: manter premido e soltar, arrastar e tocar |
| Nem toda a gente quer ação | O modo Estratégia joga a guerra no mapa; comboios e fortes podem ficar em Automático |
| Duas pessoas, um dispositivo | Turnos no mapa e, depois, os dois jogadores na mesma batalha com o ecrã dividido |
| Os jogos de guerra podem ser difíceis de aprender | Um tutorial guiado que é um jogo curto à parte, e os controlos indicados no ecrã na primeira batalha |

## Uma guerra que se pode largar depois de qualquer movimento

Cada guerra começa em janeiro do ano escolhido, 1861, 1862, 1863 ou 1864, com cada lado a ocupar mais ou menos o que ocupava nessa altura. A União e a Confederação jogam à vez, mês a mês, até um dos lados vencer. Na sua vez, cada jogador move exércitos, ocupa terreno neutro, ataca o inimigo, viaja de comboio e gasta em novos exércitos o ouro que os comboios trazem.

O que faz uma guerra longa caber num telemóvel é o modo como o jogo guarda. Guarda depois de cada movimento, por isso é possível parar a meio da campanha e retomá-la exatamente onde ficou, e funciona offline, por isso uma guerra pode continuar em deslocações e voos. Os anos de início também ajudam: começar em 1863 leva diretamente a uma fase mais adiantada da guerra, com outra linha da frente, sem ser preciso jogar os dois primeiros anos para lá chegar.

O mapa é a leitura que um jogo faz do país. Os 25 territórios partem das fronteiras atuais dos estados, agrupadas em territórios de jogo, e cada ano de início só segue por alto a linha da frente desse mês de janeiro. O artigo [os caminhos de ferro na Guerra Civil Americana](/pt/journal/why-railroads-mattered-in-the-civil-war/) conta a história por trás das linhas de caminho de ferro do mapa.

## Um controlo por unidade no campo de batalha

No modo Arcada, os exércitos que se encontram abrem uma batalha no campo de batalha desse território. Há cinco: a travessia de um rio, um pântano, um desfiladeiro, uma ravina da pradaria e uma quinta. Cada um tem o seu terreno. A água e as quedas engolem soldados, a lama e o brejo atrasam-nos, e os próprios canhões podem deitar abaixo a ponte que se queria atravessar.

Cada lado põe em campo canhões, infantaria e cavalaria, e cada um tem o seu controlo:

- **Canhões.** Arrasta-se para os mover para cima e para baixo, mantém-se o dedo premido para encher o indicador de alcance e solta-se para disparar. Têm nove tiros, e uma bala pode partir uma ponte.
- **Infantaria.** Arrasta-se para marchar, toca-se para disparar uma descarga.
- **Cavalaria.** Arrasta-se para guiar e galopar em frente, toca-se para golpear com os sabres.

Um toque num soldado, num cavaleiro ou num canhão dá o comando do respetivo grupo. Uma batalha termina quando um dos lados já não tem nada em campo ou quando um comandante ordena a retirada, e o resultado volta para o mapa. A primeira batalha de cada jogo começa com os controlos indicados no ecrã, por isso ninguém tem de os decorar de um manual.

## Ficar à mesa do mapa

Nem toda a gente quer combater em tempo real, e há quem não possa. O modo Estratégia joga a guerra inteira no mapa, com o resultado de cada batalha calculado pelo jogo. Assaltar um comboio do ouro inimigo e tomar um forte são cenas de ação à parte no modo Arcada, a correr pelos tejadilhos de um comboio contra o relógio ou a abrir caminho pelas muralhas de um forte até à bandeira, e ambas podem ficar em Automático na preparação.

O modo Estratégia também conta para a acessibilidade. O VoiceOver lê o mapa, cada território e cada exército, os menus e os controlos de batalha, mas o campo de batalha em tempo real não se joga com ele, por isso o modo Estratégia é a forma de quem usa o VoiceOver jogar a guerra inteira. O texto acompanha o tamanho definido no sistema, Reduzir movimento é respeitado, e a vibração e o tremor do ecrã podem ser desativados em Definições.

## Dois jogadores, um ecrã

Passe o outro lado a um amigo. Joga-se à vez no mapa e passa-se o dispositivo quando o jogo o indica. Quando os exércitos se encontram no modo Arcada, os dois travam a mesma batalha ao mesmo tempo: a União na metade esquerda do ecrã e a Confederação na direita, cada lado com os seus próprios controlos. Não há jogo online. O jogo foi feito para duas pessoas sentadas lado a lado.

Contra o computador, escolhe-se a patente dele: Cabo, Sargento ou Capitão. A patente define a dificuldade com que joga no mapa e a rapidez com que as suas tropas reagem na batalha. Com os dois lados em Computador, vê-se o computador a jogar contra si próprio.

## Aprender a jogar, jogando

O tutorial guiado é um jogo curto à parte. O seu capitão explica cada passo à medida que surge: mover um exército, ocupar um território, travar uma batalha, viajar de comboio e o comboio do ouro. Nunca mexe na guerra guardada e é grátis do princípio ao fim.

A parte grátis do jogo segue a mesma ideia. Cada guerra é grátis nos três primeiros meses do calendário do jogo, com qualquer ano de início e em qualquer dos dois modos, contra o computador ou contra um amigo. Quando chega abril do ano de início, a guerra fica guardada à espera, e uma compra, «A guerra toda», deixa-a seguir até ao fim, tal como todas as guerras seguintes.

## Para onde ir a seguir

Para o comparar com outros jogos de mapa, [Sabres & Rails vs RISK: Global Domination](/pt/alternatives/risk-global-domination/) e [Sabres & Rails vs The Battle of Polytopia](/pt/alternatives/polytopia/) mostram as diferenças. Para um olhar mais largo sobre o género, veja [jogos de estratégia offline por turnos para iPhone, sem anúncios](/pt/journal/offline-strategy-games-iphone-no-ads/).
