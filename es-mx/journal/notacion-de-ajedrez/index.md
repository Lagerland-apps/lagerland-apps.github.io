---
lang: es-mx
layout: journal
slug: notacion-de-ajedrez
permalink: /es-mx/journal/notacion-de-ajedrez/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "Notación de ajedrez en español: cómo leer y anotar una partida"
seo:
  title: "Notación de ajedrez en español: algebraica con ejemplos"
  description: "Notación de ajedrez: cada jugada se escribe con la inicial de la pieza y la casilla (Cf3, Axe5, 0-0). Letras, símbolos, valor de las piezas y ejemplo."
  keywords:
    - notación de ajedrez
    - notación algebraica ajedrez
    - notación algebraica de ajedrez
    - notación de ajedrez en español
    - letras de las piezas de ajedrez
    - valor de las piezas de ajedrez
lede: "Con la notación algebraica, una partida completa cabe en unas cuantas líneas. Solo necesitas cinco letras, las coordenadas del tablero y unos pocos símbolos."
quick_answer: "En la notación algebraica cada jugada se escribe con la inicial de la pieza (R rey, D dama, T torre, A alfil, C caballo) y la casilla de llegada: Cf3 es un caballo que va a f3. El peón no lleva letra (e4). La x indica captura, + jaque, # o ++ mate, y 0-0 o 0-0-0 el enroque corto o largo."
excerpt: "Letras, casillas y símbolos de la notación algebraica en español, con una partida corta comentada."
faq:
  - q: "¿Qué significa la x en una jugada de ajedrez?"
    a: "Significa captura. Axe5 es un alfil que captura en e5. Cuando captura un peón, se escribe primero la columna de la que salió, como en dxe5."
  - q: "¿Cómo se anota el enroque?"
    a: "El enroque corto, por el lado del rey, se escribe 0-0, y el enroque largo, por el lado de la dama, 0-0-0. En los archivos PGN se usa la letra O mayúscula en lugar del cero."
  - q: "¿Cómo se anota la coronación de un peón?"
    a: "Se escribe la jugada del peón y enseguida la letra de la pieza nueva: d8D es un peón que llega a d8 y se convierte en dama. En PGN lleva un signo de igual: d8=Q, con la letra en inglés."
  - q: "¿Qué letra lleva el peón?"
    a: "Ninguna. Si una jugada empieza con la casilla, como e4, es de peón."
  - q: "¿Cuánto vale cada pieza de ajedrez?"
    a: "Por convención, 1 punto el peón, 3 el caballo, 3 el alfil, 5 la torre y 9 la dama. Sirve para comparar cambios de piezas y no forma parte del reglamento."
mentioned_apps:
  - chessful
read_time: "6 min de lectura"
---

En la notación algebraica, cada jugada se escribe con la inicial de la pieza y la casilla a la que llega: **Cf3** quiere decir “caballo a f3”. El peón no lleva letra, así que **e4** es un peón que avanza a e4. Es el único sistema que la FIDE, la federación internacional de ajedrez, reconoce para sus torneos, según el [apéndice C de sus Leyes del Ajedrez](https://handbook.fide.com/chapter/E012023){: hreflang="en"} (en inglés).

## ¿Cuáles son las letras de las piezas en español?

Las letras en español vienen en la [traducción al español de las Leyes de la FIDE en PDF, con el texto vigente desde 2023](https://farm.es/archivo/arbitros_monitores/traducciones_fide/2023/Leyes-2023.pdf). La columna en inglés te sirve para entender libros, videos y programas en ese idioma.

| Pieza | En español | En inglés |
|---|---|---|
| Rey | R | K (king) |
| Dama o reina | D | Q (queen) |
| Torre | T | R (rook) |
| Alfil | A | B (bishop) |
| Caballo | C | N (knight) |
| Peón | sin letra | sin letra |

Cuidado con la **R**: en español es el rey y en inglés es la torre. Y aunque le digas reina, la letra que verás es la **D**, de dama.

## ¿Cómo se nombran las casillas?

Las ocho columnas llevan las letras de la **a** a la **h**, de izquierda a derecha desde el lado de las blancas. Las ocho filas se numeran del **1** al **8**, desde las blancas hacia las negras. El nombre de cada casilla junta una letra y un número: al empezar, el rey blanco está en e1 y el rey negro en e8.

Los nombres no cambian cuando juegas con negras. Desde tu silla, la columna a te queda a la derecha y la fila 8 está junto a ti.

## ¿Qué significan los símbolos?

| Símbolo | Significado | Ejemplo |
|---|---|---|
| x | captura | Axe5 |
| + | jaque | De3+ |
| # o ++ | jaque mate | Cd5# |
| 0-0 | enroque corto (lado del rey) | 0-0 |
| 0-0-0 | enroque largo (lado de la dama) | 0-0-0 |
| D, T, A o C después de la casilla | coronación | d8D |
| a.p. (en inglés, e.p.) | captura al paso | exd6 a.p. |
| (=) | oferta de tablas | Rb1 (=) |

Según las Leyes, puedes omitir la x, los signos de jaque y mate y el “a.p.”. Si capturas con un peón, sí tienes que escribir la columna de la que salió: **dxe5**.

Los signos de admiración e interrogación son comentarios de quien analiza. El [estándar PGN](https://www.saremba.de/chessgml/standards/pgn/pgn-complete.htm){: hreflang="en"} (en inglés), el formato de texto para guardar partidas en computadora, los define así:

- **!** buena jugada y **!!** muy buena.
- **?** mala jugada y **??** muy mala.
- **!?** jugada especulativa y **?!** jugada dudosa.

El mismo estándar pone el resultado al final: **1-0** si ganan las blancas, **0-1** si ganan las negras y **1/2-1/2** si son tablas.

## ¿Qué pasa si dos piezas iguales pueden ir a la misma casilla?

Agregas un dato para distinguirlas, en este orden:

1. **La columna de salida.** Con caballos en g1 y e1 que pueden ir a f3, escribes Cgf3 o Cef3.
2. **La fila de salida**, si las dos están en la misma columna. Con caballos en g5 y g1, escribes C5f3 o C1f3.

Si están en columnas y filas distintas, se prefiere la columna.

## ¿Cómo se lee una partida anotada?

Cada número es un turno completo: primero la jugada de las blancas y después la de las negras. Si el texto arranca con una jugada de las negras, lleva puntos suspensivos: **5…Ah5**.

Esta partida corta es la [trampa de Légal](https://en.wikipedia.org/wiki/L%C3%A9gal_Trap){: hreflang="en"} (en inglés), que termina en mate en la jugada 8. En un libro la verías así:

**1. e4 e5 2. Cf3 Cc6 3. Ac4 d6 4. Cc3 Ag4 5. h3 Ah5? 6. Cxe5! Axd1?? 7. Axf7+ Re7 8. Cd5# 1-0**

Síguela en un tablero, turno por turno:

1. **e4 e5.** Cada bando avanza dos casillas el peón que está frente a su rey.
2. **Cf3 Cc6.** El caballo blanco ataca el peón de e5 y el negro lo defiende.
3. **Ac4 d6.** El alfil apunta a f7 y las negras refuerzan e5.
4. **Cc3 Ag4.** El alfil negro clava al caballo de f3 contra la dama.
5. **h3 Ah5?** El peón ataca al alfil, que retrocede para mantener la clavada. Ese es el error.
6. **Cxe5! Axd1??** El caballo clavado se mueve de todos modos y deja a la dama al alcance del alfil. Las negras se la comen, cuando debían responder con 6…Cxe5.
7. **Axf7+ Re7.** El alfil da jaque y el rey solo puede ir a e7.
8. **Cd5#.** El otro caballo da mate.

Las negras terminan con la dama y las blancas sin la suya, pero el rey negro no tiene a dónde ir.

## ¿Cuánto valen las piezas de ajedrez?

El valor en puntos es una convención para saber quién va ganando en material. Esta es la escala que, según la [Universidad de Palermo](https://www.palermo.edu/deportes/noticias22/ENE/2801ajedrez.html), en Argentina, acepta la mayoría de los jugadores, aunque hay debate sobre los valores exactos:

| Pieza | Puntos |
|---|---|
| Peón | 1 |
| Caballo | 3 |
| Alfil | 3 |
| Torre | 5 |
| Dama | 9 |

El rey no lleva puntos porque nunca se captura. Si entregas un alfil o un caballo a cambio de una torre, ganas la calidad.

La escala no está en el reglamento ni decide el resultado. En la partida de arriba, las blancas dan mate con 30 puntos en el tablero contra 37 de las negras.

## ¿Es obligatorio anotar en un torneo?

En las partidas que siguen las Leyes de la FIDE, cada jugador anota sus jugadas y las de su rival en la planilla. No puedes escribir la jugada antes de hacerla, salvo para reclamar tablas o aplazar la partida. Hay una excepción a la obligación de anotar: si te quedan menos de cinco minutos y no recibes al menos 30 segundos de incremento por jugada, puedes dejar de anotar durante el resto de ese periodo. En partidas rápidas no es obligatorio anotar, y en blitz por lo general tampoco; la convocatoria del torneo dice qué reglas se siguen.

Si te falta repasar cómo se mueve cada pieza, empieza por las [reglas del ajedrez](/es-mx/journal/reglas-del-ajedrez/). Para practicar la lectura con jugadas conocidas, reproduce en el tablero las [aperturas de ajedrez](/es-mx/journal/aperturas-de-ajedrez/).

## ¿Y si un libro trae jugadas como P4R?

Es la notación descriptiva, que hoy está en desuso. En ella, [1. P4R, P4R equivale a 1. e4 e5](https://es.wikipedia.org/wiki/Notaci%C3%B3n_descriptiva): peón a la cuarta casilla de la columna del rey, contada desde el lado de cada jugador. La FIDE solo admite la algebraica desde 1981.

## Revisar tus partidas con Chessful

[Chessful](/es-mx/apps/chessful/) es nuestra app de ajedrez para iPhone, iPad y Mac. Sirve cuando ya tienes una partida anotada: puedes abrir un archivo PGN o pegar el texto PGN, y Stockfish revisa cada jugada en tu dispositivo, con una explicación sencilla en cada error. También importa tus partidas de Chess.com o Lichess con tu nombre de usuario. La versión gratis incluye 2 análisis al día.

Chessful no tiene modo en línea ni reloj, así que no sirve para anotar un torneo contra otra persona. Si vas a pasar a la app una planilla escrita en español, recuerda que el texto PGN usa las letras en inglés (K, Q, R, B, N).

## Fuentes

Consultadas el 23 de diciembre de 2026.

- FIDE, [Leyes del Ajedrez vigentes desde 2023](https://handbook.fide.com/chapter/E012023){: hreflang="en"} (en inglés), artículo 8 y apéndices A, B y C.
- [Leyes del Ajedrez de la FIDE en español, PDF de la Federación de Ajedrez de la Región de Murcia](https://farm.es/archivo/arbitros_monitores/traducciones_fide/2023/Leyes-2023.pdf).
- [Portable Game Notation: especificación](https://www.saremba.de/chessgml/standards/pgn/pgn-complete.htm){: hreflang="en"} (en inglés).
- Wikipedia, [Legal Trap](https://en.wikipedia.org/wiki/L%C3%A9gal_Trap){: hreflang="en"} (en inglés).
- Wikipedia, [Notación descriptiva](https://es.wikipedia.org/wiki/Notaci%C3%B3n_descriptiva).
- Universidad de Palermo (Argentina), [Valor relativo de las piezas](https://www.palermo.edu/deportes/noticias22/ENE/2801ajedrez.html).
