---
lang: es-mx
layout: journal
slug: elo-en-ajedrez
permalink: /es-mx/journal/elo-en-ajedrez/
local_only: true
last_updated: 2026-12-24
date: 2026-12-24
title: "Qué es el Elo en ajedrez, cómo se calcula y qué niveles hay"
seo:
  title: "Qué es el Elo en ajedrez: cómo se mide y qué niveles hay"
  description: "El Elo en ajedrez es un número que mide tu fuerza según tus resultados y los de tus rivales. Cómo se calcula, niveles, títulos y el Elo de Carlsen."
  keywords:
    - qué es el elo en ajedrez
    - elo ajedrez
    - elo en ajedrez y cómo se mide
    - elo ajedrez niveles
    - cuál es el elo más alto en ajedrez
    - elo de magnus carlsen
lede: "El Elo es el número que acompaña a cada ajedrecista en las listas oficiales. Sube o baja según a quién le ganes y contra quién pierdas."
quick_answer: "El Elo es una calificación numérica que estima la fuerza de un ajedrecista a partir de sus resultados. Si haces más puntos de los esperados contra tus rivales, sube; si haces menos, baja. La FIDE publica su lista cada mes, con un mínimo de 1400. En diciembre de 2026 la encabeza Magnus Carlsen, con 2804 en ajedrez estándar."
excerpt: "Qué mide el Elo, cómo calcula la FIDE cuánto subes o bajas y qué números corresponden a cada título."
faq:
  - q: "¿Cuál es el Elo más alto en la historia del ajedrez?"
    a: "Es 2882, de Magnus Carlsen. La FIDE lo registra en sus listas de mayo de 2014 y agosto de 2019, y Wikipedia lo señala como el más alto que se ha publicado en ajedrez clásico."
  - q: "¿Qué Elo es bueno?"
    a: "La FIDE no define qué es un buen Elo. Como referencia, su lista empieza en 1400, el título de Maestro FIDE pide 2300 y el de Gran Maestro, 2500 y además normas."
  - q: "¿Cuál es el Elo de Magnus Carlsen?"
    a: "En la lista de la FIDE de diciembre de 2026 tiene 2804 en estándar, 2792 en rápidas y 2867 en blitz."
  - q: "¿El rating de Chess.com o Lichess es mi Elo?"
    a: "No es tu Elo de la FIDE. La FIDE califica torneos registrados con sus reglas, y cada plataforma calcula su propio número: según Wikipedia, Chess.com usa el sistema Glicko y Lichess, el Glicko-2."
  - q: "¿Quién inventó el sistema Elo?"
    a: "Arpad Elo, un profesor de física nacido en Hungría que creció y trabajó en Estados Unidos. La FIDE adoptó su sistema en 1970."
mentioned_apps:
  - chessful
read_time: "6 min de lectura"
---

El Elo es un número que estima qué tan fuerte juegas, calculado a partir de tus resultados contra rivales que también tienen número. Antes de cada partida hay un resultado esperado: tu puntuación, o rating, sube si lo superas y baja si te quedas corto. La referencia internacional es la lista de la FIDE, que se publica el primer día de cada mes según su [reglamento de rating](https://handbook.fide.com/chapter/B022024){: hreflang="en"} (en inglés).

Se llama así por [Arpad Elo](https://en.wikipedia.org/wiki/Arpad_Elo){: hreflang="en"} (en inglés), un profesor de física nacido en Hungría en 1903 que emigró de niño a Estados Unidos. La FIDE adoptó su sistema en 1970.

## ¿Cómo se mide el Elo en ajedrez?

La cuenta usa tres datos por partida:

1. **Tu resultado:** 1 si ganas, 0.5 si haces tablas y 0 si pierdes.
2. **El resultado esperado**, que sale de la diferencia entre tu puntuación y la de tu rival, con una tabla del reglamento.
3. **El factor K**, que decide cuánto se mueve tu número.

Restas el resultado esperado a tu resultado, sumas las diferencias de todas las partidas del periodo y multiplicas por K. Estos son algunos valores de la tabla:

| Diferencia de puntos | Esperado del más fuerte | Esperado del otro |
|---|---|---|
| 0 | 0.50 | 0.50 |
| 100 | 0.64 | 0.36 |
| 200 | 0.76 | 0.24 |
| 300 | 0.85 | 0.15 |
| 400 | 0.92 | 0.08 |

El resultado esperado cuenta las tablas como medio punto, así que 0.64 no quiere decir que ganarás 64 de cada 100 partidas.

### Un ejemplo con tres partidas

Imagina que tienes 1600 de Elo, más de 18 años y más de 30 partidas en la lista, así que tu K es 20.

| Rival | Resultado | Esperado | Diferencia |
|---|---|---|---|
| 1700 | ganas (1) | 0.36 | +0.64 |
| 1800 | tablas (0.5) | 0.24 | +0.26 |
| 1500 | pierdes (0) | 0.64 | −0.64 |

La suma es +0.26. Por 20 da 5.2, que se redondea a 5. Tu nueva puntuación es **1605**.

## ¿Qué es el factor K?

Cuanto más alto es K, más rápido cambia tu puntuación. La FIDE usa estos valores:

- **K = 40** cuando acabas de entrar a la lista, hasta completar 30 partidas. También hasta el final del año en que cumples 18, mientras estés por debajo de 2300.
- **K = 20** mientras tu puntuación sea menor de 2400.
- **K = 10** una vez que llegas a 2400, aunque después bajes.

Hay dos límites. Si K multiplicado por tus partidas del periodo pasa de 700, K se reduce; con K = 20, eso ocurre a partir de 36 partidas. Y desde el 1 de octubre de 2025, si tienes menos de 2650, una diferencia mayor de 400 puntos se cuenta como si fuera de 400. Por eso, con K = 20, ganarle a alguien que está 600 puntos abajo te da 1.6 puntos.

## ¿Cómo se consigue el primer Elo de la FIDE?

Necesitas al menos cinco partidas contra rivales con puntuación, en torneos registrados ante la FIDE, y que una federación nacional afiliada te registre. Las partidas pueden ser de varios torneos, dentro de un plazo máximo de 26 meses. Si en el primero no haces ni medio punto, ese resultado no cuenta. Al cálculo se le suman dos partidas ficticias contra rivales de 1800, que cuentan como tablas.

La puntuación inicial no puede pasar de 2200 y tiene que ser de 1400 o más para publicarse. Si después bajas de 1400, apareces sin rating. Quien pasa un año sin partidas calificadas figura como inactivo.

También importa el reloj. Una [resolución del Consejo de la FIDE de 2026](https://handbook.fide.com/files/handbook/FC_6030_2026.pdf){: hreflang="en"} (en inglés) fija como ritmo estándar 60 minutos más 30 segundos por jugada, que cuenta para el Elo sin permiso especial. Si ambos jugadores están por debajo de 1800, el reglamento acepta 60 minutos por jugador, calculados para 60 jugadas. Las rápidas y el blitz tienen listas aparte.

Para consultar el Elo de alguien, busca su nombre en el [sitio de ratings de la FIDE](https://ratings.fide.com/){: hreflang="en"} (en inglés).

## Niveles de Elo: ¿qué número corresponde a cada título?

La FIDE pide una puntuación mínima para cada uno de sus títulos, según su [reglamento de títulos](https://handbook.fide.com/chapter/B012024){: hreflang="en"} (en inglés):

| Referencia | Puntuación |
|---|---|
| Mínimo para aparecer en la lista | 1400 |
| Candidata a Maestra (WCM) | 2000 |
| Maestra FIDE (WFM) | 2100 |
| Candidato a Maestro (CM) | 2200 |
| Maestra Internacional Femenina (WIM) | 2200, más normas |
| Maestro FIDE (FM) | 2300 |
| Gran Maestra Femenina (WGM) | 2300, más normas |
| Maestro Internacional (IM) | 2400, más normas |
| Gran Maestro (GM) | 2500, más normas |

Los títulos sin normas se obtienen al alcanzar la puntuación, con al menos 30 partidas calificadas. Las normas son resultados destacados en torneos con requisitos propios, y entre todas deben sumar al menos 27 partidas.

### ¿Y los niveles de principiante a experto?

No son oficiales: los reglamentos de la FIDE no hablan de principiantes, intermedios o avanzados. Una referencia es la escala que Arpad Elo publicó en 1978, [según Wikipedia](https://en.wikipedia.org/wiki/Chess_rating_system){: hreflang="en"} (en inglés), con estos nombres por debajo de los títulos:

| Categoría | Puntuación |
|---|---|
| Experto | 2000 a 2199 |
| Clase A | 1800 a 1999 |
| Clase B | 1600 a 1799 |
| Clase C | 1400 a 1599 |
| Clase D | 1200 a 1399 |
| Clase E | 1000 a 1199 |
| Principiante | menos de 1000 |

Como la FIDE solo publica puntuaciones desde 1400, los tres últimos tramos no aparecen en su lista.

## ¿Qué Elo tiene Magnus Carlsen?

En la [lista de la FIDE de diciembre de 2026](https://ratings.fide.com/a_top.php?list=open){: hreflang="en"} (en inglés), Magnus Carlsen ocupa el primer lugar con **2804**, 19 puntos menos que en noviembre. Le siguen Fabiano Caruana y Hikaru Nakamura, ambos con 2792. La [ficha de Carlsen](https://ratings.fide.com/profile/1503014){: hreflang="en"} (en inglés) marca además 2792 en rápidas y 2867 en blitz.

Su máximo es **2882**, en las listas de mayo de 2014 y agosto de 2019, según el [historial de la FIDE](https://ratings.fide.com/profile/1503014/top){: hreflang="en"} (en inglés). También es [el más alto que se ha publicado](https://en.wikipedia.org/wiki/Elo_rating_system){: hreflang="en"} (en inglés) en ajedrez clásico, según Wikipedia.

## ¿El rating de Chess.com o Lichess es Elo?

No es el mismo número. Wikipedia, consultada en diciembre de 2026, dice que [Chess.com usa el sistema Glicko y Lichess, el Glicko-2](https://en.wikipedia.org/wiki/Chess_rating_system){: hreflang="en"} (en inglés), dos métodos posteriores al de Elo. Además, cada rating mide resultados dentro de su propio grupo de jugadores, así que [no se pueden comparar directamente](https://en.wikipedia.org/wiki/Elo_rating_system){: hreflang="en"} (en inglés). Un 1500 en una app no te dice qué puntuación tendrías en un torneo de la FIDE.

Si apenas empiezas, repasa primero las [reglas del ajedrez](/es-mx/journal/reglas-del-ajedrez/) y aprende la [notación](/es-mx/journal/notacion-de-ajedrez/): en un torneo de ritmo clásico tienes que anotar tus jugadas.

## Practicar contra rivales de tu nivel con Chessful

[Chessful](/es-mx/apps/chessful/) es nuestra app de ajedrez para iPhone, iPad y Mac. Tiene 40 rivales controlados por la computadora, de 400 a 2400 de Elo, para que elijas uno de tu nivel; los primeros 10, de 400 a 700, son gratis. Después de cada partida, Stockfish revisa las jugadas en tu dispositivo.

La app también te da un rating estimado. Es un cálculo propio de Chessful, aparte de los ratings de la FIDE, Chess.com o Lichess, y no sirve como Elo oficial. Chessful no tiene partidas en línea contra otras personas.

## Fuentes

Consultadas el 23 de diciembre de 2026.

- FIDE, [Rating Regulations](https://handbook.fide.com/chapter/B022024){: hreflang="en"} (en inglés), vigentes desde el 1 de marzo de 2024, y [resolución del Consejo sobre ritmos de juego, 2026](https://handbook.fide.com/files/handbook/FC_6030_2026.pdf){: hreflang="en"} (en inglés).
- FIDE, [Title Regulations](https://handbook.fide.com/chapter/B012024){: hreflang="en"} (en inglés), vigentes desde el 1 de enero de 2024.
- FIDE, [Top 100 de diciembre de 2026](https://ratings.fide.com/a_top.php?list=open){: hreflang="en"} (en inglés), [ficha de Magnus Carlsen](https://ratings.fide.com/profile/1503014){: hreflang="en"} (en inglés) y su [historial en el top 100](https://ratings.fide.com/profile/1503014/top){: hreflang="en"} (en inglés), pestaña “Top Records”.
- Wikipedia, [Elo rating system](https://en.wikipedia.org/wiki/Elo_rating_system){: hreflang="en"} (en inglés), [Chess rating system](https://en.wikipedia.org/wiki/Chess_rating_system){: hreflang="en"} (en inglés) y [Arpad Elo](https://en.wikipedia.org/wiki/Arpad_Elo){: hreflang="en"} (en inglés).
