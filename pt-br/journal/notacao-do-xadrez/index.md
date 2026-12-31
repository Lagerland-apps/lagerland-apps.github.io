---
lang: pt-br
layout: journal
slug: notacao-do-xadrez
permalink: /pt-br/journal/notacao-do-xadrez/
local_only: true
last_updated: 2026-12-23
date: 2026-12-23
title: "Notação do xadrez: como ler e anotar os lances"
seo:
  title: "Notação do xadrez: notação algébrica passo a passo"
  description: "Notação do xadrez: letra da peça mais casa de chegada. Veja as letras em português e inglês, captura, xeque, roque, promoção e uma partida anotada."
  keywords:
    - notação do xadrez
    - notação algébrica do xadrez
    - notação algébrica do xadrez em inglês
    - notação xadrez inglês
    - notação xadrez promoção
    - notação xadrez xeque
    - valor das peças de xadrez
lede: "Cada casa do tabuleiro tem um nome, como e4 ou f7. Com isso e a letra da peça, uma partida inteira cabe em poucas linhas."
quick_answer: "Na notação algébrica, cada lance traz a letra da peça e a casa de chegada: Cf3 leva um cavalo a f3. Em português, R é rei, D é dama, T é torre, B é bispo e C é cavalo; o peão não leva letra. A letra x indica captura, + indica xeque, # indica xeque-mate, 0-0 é o roque pequeno e 0-0-0, o grande."
excerpt: "Como funciona a notação algébrica do xadrez, com as letras em português e em inglês."
faq:
  - q: "Quais são as letras das peças no xadrez?"
    a: "Em português: R (rei), D (dama), T (torre), B (bispo) e C (cavalo). Em inglês: K, Q, R, B e N. O peão não tem letra."
  - q: "Por que o cavalo é N em inglês?"
    a: "Porque a letra K, inicial de knight (cavalo), já é do rei (king). O N evita a ambiguidade, como explicam as Leis da FIDE em inglês."
  - q: "Como se anota a promoção do peão?"
    a: "Escreve-se o lance do peão seguido da letra da peça nova: d8D se ele vira dama, exf8C se captura em f8 e vira cavalo. Em arquivos PGN, o padrão é d8=Q."
  - q: "O que significam ! e ? numa anotação?"
    a: "São comentários sobre o lance: ! é um bom lance, ? um lance ruim, !! muito bom, ?? muito ruim, !? especulativo e ?! duvidoso."
  - q: "Quanto vale cada peça de xadrez?"
    a: "Como regra geral, o peão vale 1 ponto, o bispo e o cavalo 3, a torre 5 e a dama 9. O rei não entra na conta."
mentioned_apps:
  - chessful
read_time: "5 min de leitura"
---

A notação algébrica é o jeito padrão de escrever lances de xadrez: a letra da peça seguida da casa de chegada. É o único sistema que a FIDE reconhece nos próprios torneios, segundo as [Leis do Xadrez publicadas pela CBX](https://cbx.org.br/files/downloads/FIDE_Laws_2024.pdf), a confederação brasileira. A FIDE também o recomenda para livros, jornais e revistas.

## Como o tabuleiro é numerado

As oito colunas vão de **a** até **h**, da esquerda para a direita de quem joga de brancas. As oito fileiras vão de **1** a **8**, começando no lado das brancas. Cada casa junta uma letra e um número: e4 é a coluna e na fileira 4. No começo, as peças brancas ficam nas fileiras 1 e 2, e as pretas nas fileiras 7 e 8.

## Letras das peças: português e inglês

| Peça | Português | Inglês |
|---|---|---|
| Rei | R | K (king) |
| Dama | D | Q (queen) |
| Torre | T | R (rook) |
| Bispo | B | B (bishop) |
| Cavalo | C | N (knight) |
| Peão | sem letra | sem letra |

Atenção ao **R**: em português é o rei, em inglês é a torre. Pelas regras da FIDE, cada jogador pode usar as letras comuns no seu país. Já os arquivos PGN, formato que os programas usam para guardar e trocar partidas, usam [as letras em inglês](https://www.saremba.de/chessgml/standards/pgn/pgn-complete.htm){: hreflang="en"} (em inglês).

## Os sinais de cada lance

| Sinal | Significado | Exemplo |
|---|---|---|
| sem letra | lance de peão | e4 |
| x | captura | Bxe5, dxe5 |
| + | xeque | Db5+ |
| # ou ++ | xeque-mate | Cd5# |
| 0-0 | roque pequeno (ala do rei) | 0-0 |
| 0-0-0 | roque grande (ala da dama) | 0-0-0 |
| e.p. | captura en passant | exd6 e.p. |
| letra no fim | promoção do peão | d8D, exf8C |
| (=) | oferta de empate | Rb1 (=) |
| 1-0, 0-1, ½-½ | vitória das brancas, vitória das pretas, empate | 1-0 |

Alguns pontos pedem atenção:

- **Captura de peão:** escreve-se a coluna de onde o peão saiu, como em dxe5.
- **Duas peças iguais que podem ir à mesma casa:** acrescenta-se a coluna de partida (Cgf3). Se elas estão na mesma coluna, usa-se a fileira (C5f3).
- **Formas longas:** escrever também a casa de saída, como Cg1f3 ou e7e5, é aceito.
- **Sinais opcionais:** x, +, # e e.p. podem ser omitidos.

Os arquivos PGN escrevem o roque com a letra O (O-O) e a promoção com “=”, como d8=Q. As regras desses lances estão em [roque e en passant](/pt-br/journal/roque-e-en-passant/).

## Como ler um lance, pedaço por pedaço

Leia da esquerda para a direita: primeiro a peça, depois o sinal de captura, se houver, e por fim a casa e os sinais de xeque.

- **Cf3**: um cavalo vai para f3.
- **exd5**: o peão da coluna e captura em d5.
- **Bxf7+**: o bispo captura em f7 e dá xeque.
- **Dxf7#**: a dama captura em f7 e dá mate, como no [xeque pastor](/pt-br/journal/xeque-pastor/).
- **0-0-0**: o rei faz o roque grande, para o lado da dama.

## Exemplo: uma partida curta anotada

Cada número reúne um lance das brancas e a resposta das pretas. A sequência é conhecida como [mate de Légal](https://en.wikipedia.org/wiki/L%C3%A9gal_Trap){: hreflang="en"} (em inglês), nome de um jogador francês.

**1. e4 e5 2. Cf3 d6 3. Bc4 Bg4 4. Cc3 g6 5. Cxe5 Bxd1 6. Bxf7+ Re7 7. Cd5#**

| Lance | O que aconteceu |
|---|---|
| 1. e4 e5 | Os dois abrem com o peão do rei |
| 2. Cf3 d6 | O cavalo ataca e5 e o peão de d6 o defende |
| 3. Bc4 Bg4 | O bispo preto crava o cavalo de f3: se ele sair, a dama fica exposta |
| 4. Cc3 g6 | As brancas desenvolvem mais um cavalo |
| 5. Cxe5 Bxd1 | O cavalo sai mesmo assim e captura em e5; as pretas levam a dama |
| 6. Bxf7+ Re7 | O bispo dá xeque, e a única casa para o rei é e7 |
| 7. Cd5# | O outro cavalo dá xeque-mate |

As brancas entregam a dama no quinto lance e dão mate dois lances depois, com um bispo e dois cavalos. O erro foi aceitar a dama: com 5... dxe5 6. Dxg4, as pretas ficariam só com um peão a menos. Para começar bem uma partida, há o texto sobre [aberturas de xadrez](/pt-br/journal/aberturas-de-xadrez/).

## Como anotar a sua partida em um torneio

Pelas Leis da FIDE, durante a partida cada jogador anota os próprios lances e os do adversário, um por um, na planilha de papel ou na planilha eletrônica certificada. Algumas regras práticas:

- Escreva de forma clara e legível, em notação algébrica.
- Não anote o lance antes de jogá-lo, salvo ao reivindicar um empate ou ao adiar uma partida.
- Você pode responder ao lance do adversário antes de anotá-lo, mas precisa anotar o seu lance anterior antes de fazer outro.
- Uma oferta de empate vai na planilha como (=).
- Com menos de cinco minutos no relógio e sem acréscimo de pelo menos 30 segundos por lance, a anotação deixa de ser obrigatória naquele período.

Os detalhes sobre empates estão no texto sobre [afogamento e outras formas de empate](/pt-br/journal/empate-no-xadrez-e-afogamento/).

## Sinais de comentário: ! e ?

Partidas comentadas trazem também uma opinião sobre os lances. No [padrão PGN](https://www.saremba.de/chessgml/standards/pgn/pgn-complete.htm){: hreflang="en"} (em inglês), ! marca um bom lance, ? um lance ruim, !! um lance muito bom, ?? um muito ruim, !? um especulativo e ?! um duvidoso.

## Valor das peças de xadrez

Os valores são uma convenção para avaliar trocas. O [material de curso do IME-USP](https://www.ime.usp.br/~tonelli/xadrezbasico/pecasmenores.pdf) dá a regra geral:

| Peça | Pontos |
|---|---|
| Peão | 1 |
| Bispo ou cavalo | 3 |
| Torre | 5 |
| Dama | 9 |

O rei não entra na conta. Os pontos também não decidem a partida: no exemplo acima, as brancas entregam a dama e vencem.

## Da notação à análise no Chessful

O [Chessful](/pt-br/apps/chessful/), nosso app, busca suas partidas públicas pelo nome de usuário do Chess.com ou do Lichess, sem pedir senha, e também lê arquivos PGN ou texto colado. O Stockfish confere cada lance no próprio aparelho, e cada erro ganha uma explicação em linguagem simples. A importação é ilimitada, e o plano grátis analisa 2 partidas por dia. As 156 lições, do tabuleiro à estratégia, são grátis. Se você está aprendendo agora, as [regras do xadrez](/pt-br/journal/regras-do-xadrez/) vêm antes.

## Fontes

Consultadas em 23 de dezembro de 2026:

- [Leis do Xadrez da FIDE, tradução em português publicada pela CBX](https://cbx.org.br/files/downloads/FIDE_Laws_2024.pdf)
- [FIDE Handbook: Laws of Chess](https://handbook.fide.com/chapter/E012023){: hreflang="en"} (em inglês)
- [Especificação do formato PGN](https://www.saremba.de/chessgml/standards/pgn/pgn-complete.htm){: hreflang="en"} (em inglês)
- [Légal Trap, Wikipédia](https://en.wikipedia.org/wiki/L%C3%A9gal_Trap){: hreflang="en"} (em inglês)
- [Curso de xadrez, peças menores, IME-USP](https://www.ime.usp.br/~tonelli/xadrezbasico/pecasmenores.pdf)
