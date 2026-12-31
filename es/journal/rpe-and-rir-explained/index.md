---
lang: es
layout: journal
slug: rpe-and-rir-explained
ref: /journal/rpe-and-rir-explained/
permalink: /es/journal/rpe-and-rir-explained/
translated_from: 2026-10-29
last_updated: 2026-11-19
date: 2026-11-19
title: "RPE y RIR: la escala de esfuerzo de 1 a 10, la tabla de equivalencias y cómo puntuar una serie con honestidad"
seo:
  title: "RPE y RIR: escala, tabla y diferencia explicadas"
  description: "RPE y RIR explicados: la escala de 1 a 10 de Zourdos et al., la tabla de equivalencias con repeticiones en reserva, su fiabilidad y cómo puntuar una serie."
  keywords:
    - "rpe y rir"
    - "diferencia rpe y rir"
    - "rpe y rir tabla"
    - "rir gimnasio significado"
    - "rpe 8 significado"
    - "repeticiones en reserva"
    - "escala rpe entrenamiento fuerza"
    - "autorregulación entrenamiento"
lede: "Dos personas pueden hacer 3 series de 5 con 100 kg y tener entrenamientos completamente distintos. Una termina cada serie con tres repeticiones de sobra; la otra saca la última a duras penas. RPE y RIR son las dos formas de anotar esa diferencia. Cuentan lo mismo, cada una desde un extremo, y la escala que más se usa viene de un estudio concreto."
quick_answer: "En el entrenamiento de fuerza, el RPE (rating of perceived exertion, esfuerzo percibido) es una nota de 1 a 10 sobre lo dura que fue una serie, anclada al RIR (reps in reserve, repeticiones en reserva): cuántas repeticiones buenas más habrías podido hacer. RPE 10 significa que no queda ninguna, RPE 9 que queda una, RPE 8 que quedan dos, y así sucesivamente, de modo que RPE = 10 − RIR en el rango habitual. La escala sale del estudio de Zourdos y colaboradores de 2016, que admite también medios puntos como 8,5 para una o dos repeticiones en reserva. Nadie la maneja a la perfección: un metaanálisis de 2022 encontró que, de media, los participantes calculaban que les quedaba alrededor de una repetición menos de las que tenían, con más acierto cerca del fallo y en series de 12 repeticiones o menos. Puntúa la última repetición justo al acabar la serie y, de vez en cuando, compruébate con una serie llevada al fallo donde sea seguro."
excerpt: "La escala de RPE basada en el RIR como tabla de referencia, cómo convertir el RPE en repeticiones en reserva, lo que dice la investigación sobre la precisión al juzgarlo, reglas prácticas para puntuar una serie con honestidad, cómo usa la autorregulación el número y qué lugar ocupa GymLogger X a la hora de puntuar series."
faq:
  - q: "¿Qué significa RPE 8 en el gimnasio?"
    a: "RPE 8 significa que terminaste la serie con unas dos repeticiones buenas en reserva. En la escala que publicaron Zourdos y colaboradores en 2016, RPE 10 es esfuerzo máximo sin repeticiones restantes, 9 es una repetición en reserva, 8 son dos y 7 son tres. Los medios puntos cubren los casos intermedios: RPE 8,5 significa que seguro habrías podido hacer una más y quizá dos."
  - q: "¿Cómo se pasa de RPE a RIR?"
    a: "Resta el RPE a 10. RPE 9 equivale a 1 repetición en reserva, RPE 8 a 2 y RPE 7 a 3. La conversión deja de ser exacta en los extremos de la escala: RPE 9,5 significa que no quedaban más repeticiones pero que habrías podido añadir un poco de peso, y por debajo de RPE 6 más o menos se habla de 4 a 6 repeticiones restantes o de simple esfuerzo ligero, porque nadie puede juzgar eso con precisión."
  - q: "¿Qué fiabilidad tienen el RPE y el RIR?"
    a: "De media, en torno a una repetición de error. El metaanálisis de Halperin y colaboradores de 2022, con 12 estudios y 414 participantes, encontró que se subestimaban en unas 0,95 repeticiones las que quedaban, con mucha variación entre estudios. Las predicciones fueron más acertadas cerca del fallo y en series de 12 repeticiones o menos, y la experiencia de entrenamiento no cambió mucho el resultado."
  - q: "¿Entrenar con RPE es mejor que entrenar con porcentajes?"
    a: "Los datos indican que ambos métodos funcionan. En el estudio de Helms y colaboradores de 2018, 21 hombres entrenados siguieron el mismo programa de sentadilla y press de banca durante ocho semanas, con las cargas fijadas bien a partir de porcentajes de un máximo medido, bien para caer en rangos de RPE objetivo. Los dos grupos ganaron fuerza y grosor muscular, la diferencia entre grupos no fue estadísticamente significativa y los autores señalaron una probable ligera ventaja en fuerza para el grupo del RPE."
  - q: "¿Conviene usar el RPE si estoy empezando?"
    a: "Puedes, pero el RIR suele ser más fácil para empezar, porque «¿cuántas repeticiones más habría podido hacer?» es una pregunta más concreta que «¿cómo de dura fue?». En el estudio de Zourdos y colaboradores, los principiantes puntuaron un máximo real de una repetición más bajo que los levantadores con experiencia, lo que sugiere que la parte alta de la escala requiere práctica. Muchos programas para principiantes suben la carga con un calendario fijo, y eso no exige puntuar nada."
  - q: "¿GymLogger X registra el RPE o el RIR?"
    a: "No. Una serie registrada en GymLogger X guarda el peso y las repeticiones, además de si es de calentamiento; no hay un campo de RPE ni de RIR por serie. Sus máximos estimados, la tendencia de fuerza y el estado de estancamiento se calculan con esos números, así que, si quieres puntuar cada serie, elige un registro con campo de RPE."
mentioned_apps:
  - gymlogger-x
read_time: "7 min de lectura"
---

RPE y RIR describen lo mismo: lo cerca que estuvo una serie del punto en el que no habrías podido hacer una repetición buena más.

- **El RIR (reps in reserve, repeticiones en reserva)** cuenta lo que quedaba. Dos repeticiones en reserva significan que paraste dos antes del fallo.
- **El RPE (rating of perceived exertion, esfuerzo percibido)** puntúa lo dura que fue la serie de 1 a 10, donde 10 es que no quedaba nada.

En el rango de trabajo habitual, RPE = 10 − RIR. Casi todo el detalle que queda tiene que ver con los extremos de la escala.

## ¿Qué significa cada número de RPE?

Esta es la escala de entrenamiento de fuerza que publicaron [Zourdos y colaboradores en 2016](https://pubmed.ncbi.nlm.nih.gov/26049792/){: hreflang="en"} (en inglés). Cuando hoy un programa escribe RPE 8 junto a una serie, suele referirse a esta escala.

| RPE | Descripción | Repeticiones en reserva |
|---|---|---|
| 10 | Esfuerzo máximo | 0 |
| 9,5 | Ninguna repetición más, pero se podría subir la carga | 0 |
| 9 | 1 repetición restante | 1 |
| 8,5 | 1 o 2 repeticiones restantes | 1 a 2 |
| 8 | 2 repeticiones restantes | 2 |
| 7,5 | 2 o 3 repeticiones restantes | 2 a 3 |
| 7 | 3 repeticiones restantes | 3 |
| 5 a 6 | 4 a 6 repeticiones restantes | 4 a 6 |
| 3 a 4 | Esfuerzo ligero | no aplica |
| 1 a 2 | Esfuerzo escaso o nulo | no aplica |

La resta falla en dos puntos. El RPE 9,5 existe porque una serie pesada de una o dos repeticiones puede dejarte sin repeticiones de más y, aun así, con la sensación de que 2,5 kg más habrían subido. Y todo lo que está por debajo de RPE 6 es vago a propósito, porque nadie distingue con seguridad entre cinco y seis repeticiones restantes.

## ¿De dónde sale la versión del RPE para el entrenamiento de fuerza?

Las escalas de esfuerzo percibido son décadas más antiguas que las apps de entrenamiento, pero las genéricas preguntan lo duro que *pareció* el esfuerzo, y eso encaja mal con una serie de sentadillas. Las piernas y los pulmones pueden ir fatal en una serie de 20 a la que todavía le quedaban repeticiones.

Zourdos y colaboradores ataron el número a algo que, al menos, se puede intentar contar. En su estudio, 29 personas (15 con experiencia en sentadilla y 14 principiantes) subieron hasta un máximo de una repetición y después hicieron series de una repetición al 60, al 75 y al 90 % de ese máximo, y una serie de 8 al 70 %. Puntuaron cada una con la escala nueva mientras se medía la velocidad de la barra. Las puntuaciones y la velocidad de la barra mostraron una fuerte relación inversa en los dos grupos: cuanto más lentas eran las series, más subían las notas. Quienes tenían experiencia puntuaron además su máximo real más alto que los principiantes, una pista de que la parte alta de la escala requiere práctica.

Un artículo complementario de [Helms y colaboradores en 2016](https://doi.org/10.1519/SSC.0000000000000218){: hreflang="en"} (en inglés) planteó cómo usar la escala en el entrenamiento, y un [estudio de 2017 con 15 powerlifters](https://pubmed.ncbi.nlm.nih.gov/27243918/){: hreflang="en"} (en inglés) encontró relaciones muy fuertes entre el RPE y el porcentaje del máximo en sentadilla, press de banca y peso muerto. Incluso con un máximo real de una repetición, esos levantadores puntuaron de media entre 9,6 y 9,7, sin llegar a un 10 redondo.

## ¿Con qué precisión se juzgan las repeticiones en reserva?

De media, con un error de en torno a una repetición, y con mucha variación entre personas. El mejor resumen es el [metaanálisis de Halperin y colaboradores de 2022](https://pubmed.ncbi.nlm.nih.gov/34542869/){: hreflang="en"} (en inglés) en *Sports Medicine*, que reunió 12 estudios con 414 participantes:

- Los participantes subestimaban en unas 0,95 repeticiones las que les quedaban. Dicho de otro modo, tendían a parar algo más lejos del fallo de lo que creían.
- Las predicciones eran más acertadas cuanto más cerca del fallo. Una estimación hecha en la última repetición vale más que una hecha en la tercera.
- Las series de 12 repeticiones o menos se juzgaban con mucha más precisión que las más largas.
- Las últimas series se juzgaban algo mejor que las primeras.
- El nivel de entrenamiento no parecía importar mucho. La experiencia te da soltura bajo la barra, pero no hace que la cuenta sea exacta por sí sola.

La variación entre estudios fue grande, así que toma «en torno a una repetición» como una cifra aproximada. En la práctica, RPE 7 es un número borroso y RPE 9, uno bastante nítido.

## ¿Cómo se puntúa una serie con honestidad?

Estas son las reglas que uso, basadas en lo que la investigación de arriba señala como fuente de errores.

1. Puntúa la última repetición, justo al terminar la serie. Puntuar la serie entera, o hacerlo después del descanso, cuando el recuerdo ya se ha suavizado, distorsiona el número.
2. Hazte la pregunta del RIR y convierte después. Con la misma técnica, ¿cuántas más habrías podido hacer? Responde, réstaselo a 10 y tienes el RPE.
3. Cuenta solo las repeticiones buenas. Una repetición que habría necesitado otra trayectoria de la barra o un rebote no está en reserva.
4. Usa medios puntos solo a partir de 7,5 más o menos. Más abajo en la escala no se nota de verdad la diferencia.
5. Calibra de vez en cuando. En un ejercicio seguro, como una máquina o un levantamiento con barras de seguridad, predice tus repeticiones en reserva en la última serie, sigue hasta el fallo y compara. Si lo haces en unos cuantos ejercicios, descubres hacia qué lado se inclina tu propio error.
6. Espera que la misma carga se puntúe distinto según el día. Una noche corta es la causa clásica, y por eso [el artículo original sobre GymLogger X](/journal/the-strength-logger-no-one-asked-for/){: hreflang="en"} (en inglés) aconsejaba mantener los pesos la semana del cambio de hora. Un RPE más alto en un mal día da información útil sobre la recuperación.

Tampoco puntúes los calentamientos: un calentamiento con RPE 4 no te dice nada que necesites.

## ¿Qué es la autorregulación y funciona?

Autorregular es dejar que la nota del día decida la carga en lugar de un número fijo. Una versión típica: subir hasta una serie principal (top set) de 3 repeticiones con RPE 8 y quitar después una cantidad prevista de ese peso para las series de back-off, más ligeras. En un buen día, el triple con RPE 8 pesa más que la semana anterior; en uno malo, pesa menos, y el plan sigue en pie.

La mejor comparación controlada que conozco es el [estudio de Helms y colaboradores de 2018](https://pubmed.ncbi.nlm.nih.gov/29628895/){: hreflang="en"} (en inglés). Veintiún hombres entrenados siguieron el mismo programa de sentadilla y press de banca, tres días por semana durante ocho semanas. Un grupo fijó las cargas a partir de porcentajes de un máximo medido antes; el otro eligió cargas que cayeran en rangos de RPE objetivo. Los dos grupos ganaron fuerza y grosor muscular. La diferencia entre grupos no fue estadísticamente significativa, y el análisis de probabilidad de los autores dio al grupo del RPE una probable ligera ventaja en fuerza. Es un solo estudio con 21 personas, así que el resumen justo es que ambos métodos funcionan y que cargar por RPE es al menos igual de bueno.

Las reglas de decisión que se apoyan en el RPE (cuándo subir carga, cuándo una serie principal que baja indica que toca una semana más ligera) están en la tabla de modelos de progresión del [artículo sobre cómo elegir un programa de fuerza](/es/journal/choosing-a-strength-program-you-will-finish/). Y la misma idea recorre [cómo estimar tu 1RM](/es/journal/how-to-estimate-your-one-rep-max/): una estimación hecha con una serie a RPE 7 sale baja, porque la fórmula da por hecho que llegaste cerca del fallo.

## ¿Conviene anotar el RPE o el RIR?

Llevan la misma información, así que elige el que de verdad vayas a registrar. El RIR es más fácil para empezar porque es una cuenta. El RPE resulta práctico cuando haces series pesadas de una o dos repeticiones, donde el 9,5 dice algo que el RIR no puede decir. Si un programa está escrito en uno y piensas en el otro, convierte con 10 − x y sigue adelante.

La constancia importa más que la elección. Una nota que das en cada serie dura, siempre del mismo modo, forma un registro de lo que te cuesta en kilos un RPE concreto. Una nota que recuerdas una vez cada quince días apenas registra algo más que tu estado de ánimo.

## ¿GymLogger X registra el RPE o el RIR?

No. [GymLogger X](/es/apps/gymlogger-x/) no te pide puntuar cada serie. Una serie registrada es el peso y las repeticiones, más una marca de calentamiento, que introduces en el iPhone o desde el Apple Watch, y los máximos estimados, la tendencia de fuerza y el estado de estancamiento se calculan con esos números. Prefiero que la app trabaje con lo que hizo la barra y no con una nota que, según la investigación, se desvía en una repetición. Aun así, si quieres una columna de RPE por serie en tu registro, esa carencia es real, y conviene saberlo antes de elegir.
