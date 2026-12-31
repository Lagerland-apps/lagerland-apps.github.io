---
lang: es-mx
layout: journal
slug: apple-watch-hrv-without-a-baseline
ref: /journal/apple-watch-hrv-without-a-baseline/
permalink: /es-mx/journal/apple-watch-hrv-without-a-baseline/
translated_from: 2026-11-08
last_updated: 2026-12-24
date: 2026-12-24
title: "HRV bajo en el Apple Watch: sin línea base, el número casi no dice nada"
seo:
  title: "HRV bajo: qué significa en tu Apple Watch"
  description: "¿HRV bajo? Una lectura de 42 ms puede ser excelente o preocupante, y solo tu línea base lo aclara. Qué mide la VFC y cómo leer la tuya."
  keywords:
    - "hrv bajo"
    - "hrv valor bajo"
    - "hrv bajo qué significa"
    - "vfc baja"
    - "hrv normal"
    - "hrv bajo apple watch"
lede: "Una VFC (HRV) de 42 ms en el Apple Watch puede ser excelente, normal o alarmante, y sin contexto no hay forma de saberlo. Es uno de los números de salud que más se malinterpretan. Tu propia línea base es lo que vuelve útil la lectura."
quick_answer: "Un HRV bajo solo significa algo si lo comparas con tu propia línea base. La VFC (variabilidad de la frecuencia cardiaca, registrada como SDNN en el Apple Watch) varía de 3 a 10 veces entre personas según la edad, el sexo, la condición física, la postura, la hora de la medición y la muñeca del reloj. Léela como diferencia porcentual con tu promedio de las últimas semanas; 60 días es una buena ventana. Compararte con un amigo o con una tabla de “rango normal” casi siempre engaña."
excerpt: "Una VFC de 42 ms es excelente para una persona y alarmante para otra, y tu línea base muestra en cuál de los dos casos estás."
faq:
  - q: "¿Un HRV de 42 ms es bueno o malo?"
    a: "Depende por completo de quién sean esos 42 ms. Para alguien con una línea base de 38 ms en 60 días, 42 ms está arriba del promedio y es buena señal de recuperación. Para alguien con una línea base de 80 ms, es cerca de la mitad de lo normal y probablemente indica estrés importante, enfermedad o carga de entrenamiento acumulada. El mismo número es buena noticia en un cuerpo y mala en otro, por eso toda app de HRV que valga la pena te compara contigo."
  - q: "¿Por qué el HRV del Apple Watch es tan distinto al de una banda pectoral?"
    a: "El Apple Watch mide la VFC (SDNN) con un sensor óptico (fotopletismografía), a distintas horas del día y de noche, cuando no te mueves. Las bandas pectorales miden de forma continua la actividad eléctrica del corazón. Son mediciones distintas en condiciones distintas, así que los valores absolutos no se corresponden. Las lecturas que tu reloj te toma a lo largo del tiempo sí son comparables entre sí. Confía en tu tendencia, no en tu número puesto junto a una tabla de banda pectoral."
  - q: "¿Cuánto varía el HRV de un día a otro en la misma persona?"
    a: "Mucho. En un adulto sano son normales oscilaciones de alrededor de 10 a 25% de un día a otro, así que una sola lectura baja casi nunca significa algo. Compara el promedio móvil de 7 días con tu línea base de 60 días. El HRV de un solo día es sobre todo ruido."
  - q: "¿Por qué baja el HRV en invierno?"
    a: "Por una adaptación cardiovascular a la estación. El frío, menos horas de luz, menos actividad aeróbica y los cambios en el sueño inclinan el equilibrio autónomo hacia el lado simpático. Una baja de alrededor de 10 a 20% es común y no es una enfermedad, aunque no baja igual en todas las personas. Uno de los errores más comunes es leerla como “algo anda mal conmigo” cuando significa “en invierno mi HRV es más bajo”."
  - q: "¿El Apple Watch muestra RMSSD, SDNN o lnRMSSD?"
    a: "SDNN. La app Salud guarda la VFC del Apple Watch como SDNN, la desviación estándar de los intervalos entre latidos sucesivos, en milisegundos. Desde iOS 27 y watchOS 27, HealthKit, la base de datos detrás de la app Salud, también tiene un tipo aparte para el RMSSD. El RMSSD y su logaritmo natural, el lnRMSSD, son comunes en la ciencia del deporte y se calculan distinto que el SDNN, así que una lectura en SDNN no se puede convertir sin más a ninguno de los dos. Observa muestra el SDNN que registra la app Salud y lo compara con tu línea base."
mentioned_apps:
  - observa
read_time: "8 min de lectura"
---

Un HRV bajo dice muy poco si no lo comparas con tu propia línea base. La VFC (variabilidad de la frecuencia cardiaca, o HRV, por sus siglas en inglés) cambia tanto de una persona a otra que el número suelto casi siempre engaña. Compara el valor de hoy con tu promedio de 7 días, y el de esta semana con el de tus últimos 60.

Abre la app Salud y toca Variabilidad de la frecuencia cardiaca. Verás los números de las últimas semanas, quizá algunos 25, algunos 45, algunos 80, y una gráfica de rango que parece decir algo. En internet puedes leer que el HRV “debería” estar arriba de 50 ms o que cualquier cosa abajo de 30 es “preocupante”. Eso sirve tanto como que te digan que tu temperatura “normal” debe ser de 37.2 °C, seas quien seas. El número es real; la referencia está mal.

## ¿Qué mide el HRV?

El HRV es la variación del tiempo entre un latido y el siguiente. El Apple Watch registra el SDNN, la [desviación estándar de los intervalos entre latidos normales sucesivos](https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilitysdnn){: hreflang="en"} (en inglés), llamados NN o RR, en milisegundos. Un valor más alto suele indicar más actividad del sistema nervioso parasimpático (“descanso y digestión”) y uno más bajo, más actividad simpática (“lucha o huida”). Una tendencia alta y constante se relaciona con buena condición cardiovascular, buena recuperación y predominio parasimpático.

En el Apple Watch Series 12 y el Apple Watch Ultra 4 también puedes ver tu [VFC en recuperación](https://support.apple.com/es-mx/120277). Apple la trata como [una variante separada de la VFC general](https://www.apple.com/newsroom/2026/09/apple-advances-health-and-fitness-capabilities-using-apple-intelligence/){: hreflang="en"} (en inglés), así que compara cada una solo con su propio historial.

El problema empieza cuando esas mismas palabras se usan para dos personas cuyos números difieren en un factor de tres.

## ¿Cuál es un HRV normal?

No hay un valor normal que sirva para todos. En adultos sanos, el SDNN va a grandes rasgos de 15 a 150 ms, una diferencia de 10 veces. Hasta los promedios de los estudios se separan mucho: en una [recopilación de valores de referencia](https://pmc.ncbi.nlm.nih.gov/articles/PMC5624990/){: hreflang="en"} (en inglés), el SDNN de registros cortos de ECG promedió 50 ms en 27 estudios con adultos sanos, con un rango de 32 a 93. Estos factores mueven la línea base de cada persona:

- **Edad.** El HRV [baja con los años](https://pubmed.ncbi.nlm.nih.gov/9502641/){: hreflang="en"} (en inglés), a grandes rasgos de 0.5 a 1 ms por año después de los 30. Una persona de 45 años con 35 ms y una de 25 con 70 ms pueden tener las dos una salud parasimpática perfecta para su edad.
- **Sexo.** El SDNN promedio es [algo menor en las mujeres](https://pubmed.ncbi.nlm.nih.gov/26964804/){: hreflang="en"} (en inglés) que en los hombres, aunque la variación dentro de cada sexo es mucho mayor que la diferencia entre ambos.
- **Condición física.** Quienes entrenan resistencia aeróbica pueden tener un HRV en reposo entre 50 y 100% más alto que quienes no entrenan. En un [estudio brasileño pequeño](https://pubmed.ncbi.nlm.nih.gov/15962191/){: hreflang="en"} (en inglés), la mediana fue de 89.9 ms en ciclistas y de 59.1 ms en jóvenes sedentarios. Tampoco sirve como regla: los atletas muy en forma a menudo quedan en rangos que una tabla genérica llamaría “elevados”.
- **Postura.** El HRV suele ser más alto con el cuerpo acostado que sentado, y más alto sentado que de pie.
- **Hora del día.** Es más alto de noche y más bajo en las horas activas.
- **Forma de medir.** El sensor óptico del Apple Watch, a distintas horas, da números diferentes a los de una banda pectoral o un ECG de investigación, incluso en la misma persona y en el mismo instante.

El HRV es una de esas medidas en las que solo *tu* valor significa algo. Comparar tus 42 ms con los 65 ms de un amigo no te dice nada.

## ¿Con qué debo comparar mi HRV?

Las únicas lecturas que puedes interpretar con confianza son de este tipo:

- **“Mi HRV (SDNN) de hoy está X% arriba o abajo de mi promedio móvil de 7 días”.**
- **“El promedio de esta semana está X% arriba o abajo de mi promedio móvil de 60 días”.**

Las dos te comparan contigo, y eso anula casi todos los factores de arriba. Tu edad y tu sexo no cambian en 60 días, tu condición física no cambia de golpe y el reloj es el mismo. Lo que sí cambia es *aquello que movió a tu cuerpo esta semana y no el trimestre pasado*, y esa es la pregunta útil.

Sesenta días funcionan como ventana por tres razones. Son más o menos dos ciclos menstruales, así que la variación cíclica se promedia. Cubren dos bloques de entrenamiento típicos (mesociclos), así que la adaptación de corto plazo no domina. Y dan suficientes muestras semanales sin traslape para que la desviación estándar signifique algo; con menos, la propia desviación es inestable.

## ¿Qué significa una sola lectura baja?

Una mañana con el HRV 30% abajo de tu promedio de 7 días significa que *algo pasó*: cenaste tarde, tomaste alcohol, dormiste mal, tuviste una noche estresante, se viene una enfermedad, entrenaste pesado el día anterior o es la variación biológica de siempre. De un día a otro son normales cambios de alrededor de 10 a 25%. Por sí sola, esa lectura no te dice que descanses, que entrenes fuerte, que te alarmes ni que festejes.

Un *patrón* sí orienta. Tres días seguidos más de una desviación estándar abajo de tu línea base son una señal. Una caída de 25% después de un estresor conocido habla del estresor, no de tu salud. Una caída de 25% sin causa identificable que no se resuelve en 72 horas merece la atención de un profesional de la salud, no la de una app.

Si haces experimentos contigo, este umbral me parece razonable: **al menos 10 observaciones en las mismas condiciones dentro de una ventana de 60 días y al menos una desviación estándar de separación entre condiciones**, antes de tratar un hallazgo como algo más que ruido. Una “conclusión” con menos respaldo suele ser una corazonada.

## HRV bajo: ¿qué hacer?

Primero revisa si es un día suelto o un patrón. Si es un día suelto, sigue mirando el promedio de 7 días. Si llevas tres días o más abajo de tu línea base, busca qué cambió: el sueño, el alcohol, el entrenamiento, el estrés. Si la caída es grande, no le encuentras explicación y pasa de 72 horas, consulta a un médico. Esto no es un consejo médico.

## ¿Por qué baja el HRV en invierno?

Si usas un Apple Watch durante un invierno del hemisferio norte, como el de México, tu línea base puede bajar alrededor de 10 a 20% entre octubre y febrero. Las causas habituales son el frío, menos luz de día, menos actividad aeróbica, más tiempo bajo techo y cambios en el sueño. Ninguna es una enfermedad, y todas empujan el número hacia abajo.

No baja igual en todas las personas. Un [estudio en el norte de Rusia](https://pubmed.ncbi.nlm.nih.gov/27518888/){: hreflang="en"} (en inglés) midió a 26 trabajadores en diciembre y en julio: la actividad parasimpática bajó en invierno en los rescatistas, que pasaban más tiempo a la intemperie, y no cambió de forma significativa en los científicos.

Leer la caída de invierno como “algo anda mal conmigo” es uno de los errores más comunes. La lectura correcta es “en invierno mi HRV es más bajo, y esta es la nueva línea base para medir desviaciones”. Es normal que la línea base se mueva, porque tu cuerpo se mueve con el entorno.

## ¿Cómo usar tu HRV en la práctica?

1. **Nunca compares tu número con el de otra persona**, sea un amigo o un desconocido en Reddit, ni con una infografía de “rango normal”. Compárate contigo.
2. **Sigue tendencias.** El HRV de un día es sobre todo ruido. El promedio móvil de 7 días es la señal, y la línea base de 60 días permite interpretarla.
3. **Léelo como desviación de tu línea base.** El HRV tiene una distribución aproximadamente log-normal, así que la misma diferencia en milisegundos pesa más en una línea base baja que en una alta. Expresa el SDNN de hoy como diferencia porcentual con tu promedio móvil, sin umbrales fijos en milisegundos.
4. **Identifica tus estresores.** Si tu HRV baja siempre que entrenas tarde, tomas alcohol o pasas horas frente a la pantalla, puedes hacer algo al respecto. El problema es no saber la causa de la caída.
5. **Espera cambios de temporada.** Es normal que sea más bajo en invierno y más alto en verano. Una pandemia, una enfermedad, el estrés o la llegada de un bebé también mueven la línea base. Trátala como una referencia en movimiento.

## ¿Cómo muestra Observa tu HRV?

[Observa](/es-mx/apps/observa/), nuestra app, hace buena parte de esto por ti. Muestra tu VFC (SDNN) comparada con tu propio rango habitual, con 7 días de tendencia gratis y 30, 90 o 365 días con Premium. La VFC también aporta el 25% de su puntuación diaria de preparación, y “¿Por qué esta puntuación?” explica en lenguaje sencillo cuándo salió de tu rango habitual y movió la puntuación. El análisis se hace en tu dispositivo y compara *tu día de hoy con tu propio valor normal*, la única comparación de HRV que tiene sentido. Observa no diagnostica ningún padecimiento.

La VFC se entiende mejor junto con la [frecuencia cardiaca en reposo](/es-mx/journal/frecuencia-cardiaca-en-reposo/) y la [frecuencia cardiaca al dormir](/es-mx/journal/frecuencia-cardiaca-al-dormir/).

## Fuentes

Consultadas el 23 de diciembre de 2026.

- Apple Developer, [heartRateVariabilitySDNN](https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilitysdnn){: hreflang="en"} (en inglés) y [heartRateVariabilityRMSSD](https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilityrmssd){: hreflang="en"} (en inglés)
- Apple, [Control de la frecuencia cardiaca con el Apple Watch](https://support.apple.com/es-mx/120277)
- Apple Newsroom, [funciones de salud del Apple Watch, septiembre de 2026](https://www.apple.com/newsroom/2026/09/apple-advances-health-and-fitness-capabilities-using-apple-intelligence/){: hreflang="en"} (en inglés)
- Shaffer y Ginsberg, [métricas y valores de referencia de la VFC, Frontiers in Public Health, 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5624990/){: hreflang="en"} (en inglés)
- Umetani y colaboradores, [VFC según edad y sexo, J Am Coll Cardiol, 1998](https://pubmed.ncbi.nlm.nih.gov/9502641/){: hreflang="en"} (en inglés)
- Koenig y Thayer, [diferencias por sexo en la VFC, Neurosci Biobehav Rev, 2016](https://pubmed.ncbi.nlm.nih.gov/26964804/){: hreflang="en"} (en inglés)
- Martinelli y colaboradores, [VFC en atletas y no atletas, Braz J Med Biol Res, 2005](https://pubmed.ncbi.nlm.nih.gov/15962191/){: hreflang="en"} (en inglés)
- Markov y colaboradores, [VFC en invierno y en verano, Int J Occup Med Environ Health, 2016](https://pubmed.ncbi.nlm.nih.gov/27518888/){: hreflang="en"} (en inglés)
