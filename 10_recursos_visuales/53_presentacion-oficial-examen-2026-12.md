# Presentación oficial del examen

**Para:** el examen de título del 14 y el 15 de diciembre de 2026. **Hecha:** 26 de noviembre de 2026, a partir del feedback del Pase. **Replanteada:** 8 de diciembre de 2026. **Reemplaza a:** la versión de trabajo en Figma ([documento 48](48_presentacion-examen-2026-12.md)) y su guion ([documento 49](49_guion-presentacion-examen-2026-12.md)).

La presentación está en la carpeta [`53_presentacion-oficial-examen`](53_presentacion-oficial-examen/README.md) y en internet, en https://joan1542003-byte.github.io/proyecto-titulo/presentacion/. Esa dirección abre un inicio con cuatro entradas:

- **Presentación** ([`laminas.html`](53_presentacion-oficial-examen/laminas.html)): 29 láminas animadas para proyectar desde Chrome, con una vista del presentador (tecla P) que tiene el guion y un cronómetro, y ocho grabaciones de la app 4.8.2 a 1,2 veces su velocidad. Lo de cada lámina aparece cuando el guion lo nombra; la tecla solo cambia de lámina.
- **Control:** el celular avanza la presentación por internet y muestra el guion y el tiempo. No hay código QR: el celular y la presentación usan siempre el mismo canal.
- **Editor:** todas las láminas con su guion al lado, para cambiar textos. Los cambios se guardan en la nube y llegan al computador del examen.
- **Video en loop** ([`video.html`](53_presentacion-oficial-examen/video.html)): las visuales del proyecto a pantalla completa, sin fin.

Hay además un **PDF de respaldo** ([`presentacion-relevo-examen.pdf`](53_presentacion-oficial-examen/presentacion-relevo-examen.pdf)) de 35 páginas y 6,2 MB, bajo los 15 MB pedidos, con una página por lámina y por estado, y el **respaldo para preguntas** ([`respaldo-para-preguntas.pdf`](53_presentacion-oficial-examen/respaldo-para-preguntas.pdf)): 9 láminas que se abren con la tecla R solo si la comisión pregunta por ese tema.

El guion dura unos **13 min 18 s** a 2,7 palabras por segundo, bajo los 15 minutos de exposición del instructivo. Cómo presentar, las teclas, el control, el editor y cómo rehacer el PDF están en el [README de la carpeta](53_presentacion-oficial-examen/README.md).

## Cómo se planteó

El 8 de diciembre el autor pidió que la presentación quedara perfectamente planeada: el orden, los textos, las animaciones y las microanimaciones. Ese mismo día, al verla, pidió además que lo de cada lámina partiera antes, sin desenfoque ni subrayado amarillo, con degradados sutiles en vez de colores planos, con colores que de verdad signifiquen algo, sin palabras de más y con un orden que se sienta natural. Quedaron ocho reglas.

1. **Un solo hilo.** Cada parte responde la pregunta que deja la anterior. El guion lo dice en voz alta: “¿Y por qué pasa esto?”, “Para entenderlo revisé tres ámbitos”, “Con todo esto formulé la pregunta”, “Entonces, ¿cómo funciona Relevo?”, “Así se conecta todo”, “¿Qué pasó con el Tag?”, “Entonces, ¿qué respondió el proyecto?”, “¿Qué sigue?” y “Para cerrar”. En la propuesta, primero se ve Relevo funcionando, después la app y el objeto, y al final el sistema que los une y los criterios que lo justifican.
2. **Una idea por lámina y una figura por idea.** Cada lámina tiene su propio dibujo: una rueda, líneas que convergen, una línea de tiempo con un cabezal, ramas, dos caminos, matrices de puntos, un mapa en dos ejes, un ciclo, cuatro momentos, un sistema, una pantalla con llamadas, una tabla, una casa con sus puntos y una matriz.
3. **Lo visual llega con la palabra.** Cada cosa aparece cuando el guion la nombra. El momento se calcula con las palabras que van antes, a 3 palabras por segundo, un poco más rápido que el habla (2,7), para que lo visual llegue justo antes de decirlo. Lo primero de cada lámina aparece apenas llega. Las frases que marcan cada momento están en `ANCLAS`, dentro de `laminas.html`, y se leen en la coreografía de abajo.
4. **El color significa lo mismo en toda la presentación.** Son los cuatro momentos del logo: amarillo, el tiempo; celeste, el primer paso, lo que la persona quiere hacer; verde, el lugar, la señal y el Tag, y rosa, la decisión. El teléfono y los datos van en tinta, y todo lo demás es neutro. Por eso la intención de la lámina 4 es celeste, solo el primer paso es celeste en la 9, el tiempo que cuenta es amarillo en la 15, el Tag es verde en las 18, 22, 24 y 26, y las cuatro decisiones del aporte llevan el color de su momento.
5. **Degradados sutiles, nada plano.** Cada superficie de color tiene un degradado suave, y los círculos y los puntos de las matrices tienen un brillo arriba a la izquierda. Las leyendas usan el mismo degradado que los puntos que explican. Solo el logo mantiene sus colores planos.
6. **Microanimaciones con un fin.** Ninguna es adorno:
   - *Trazos que se dibujan:* muestran una relación, un recorrido o un orden (láminas 3, 4, 6, 7, 8, 11, 12, 13, 14, 18 y 19).
   - *Cifras que cuentan hasta su valor:* hacen sentir la magnitud (láminas 6, 9, 15, 23 y 24).
   - *Atenuar lo anterior:* lleva la vista a lo nuevo (láminas 8, 9, 15, 20, 21 y 24).
   - *Un punto que recorre un camino:* la intención que vuelve (lámina 8) y las órdenes que viajan al Tag y a internet (lámina 18).
   - *Un anillo que late o se abre:* la señal (lámina 8), los tres hitos del giro (lámina 14) y los criterios sobre la pantalla (lámina 19).
   - *Un latido:* Relevo en el mapa (lámina 11), cada momento en su turno (lámina 15), los círculos del logo (lámina 21) y lo que quedó fuera de casa (lámina 26).
   - *Ondas que salen del Tag:* el sonido en el lugar (lámina 15).
   - *Un cabezal que avanza:* el tiempo de una tarde (lámina 4).
   - *La cara que se hunde:* toda la cara de Relevo Home es el botón (lámina 17).
   - *La grabación que salta a cada pregunta:* en Preparar, la app va a la pregunta que el guion nombra (lámina 15).
7. **Rápido y suave.** La lámina nueva aparece sobre la anterior en menos de medio segundo, sin pasar por negro. Lo de adentro sube 14 píxeles y aparece en medio segundo, con una curva que frena al final y sin desenfoque. Solo se repiten las grabaciones de la app y el fondo de color de la portada, que respira en 28 segundos. Al volver con ←, la lámina aparece completa y quieta.
8. **Lo que no se hace.** No hay subrayados de destacador, desenfoques, colores planos, palabras de más, subtítulos que repiten el título, modo oscuro ni figuras de palitos. Lo importante va en negrita. El logo nunca se arma pieza por pieza. Después de “Gracias” no viene nada; el respaldo se abre con R. En el PDF y en el editor todo se ve completo, sin movimiento y sin atenuar.

## Qué se hizo con el feedback del Pase

Los puntos son los de la [tarea 18, B](../00_gobernanza/por-hacer.md#b-presentación-del-examen), que salen del [feedback del Pase](../01_contexto_y_fuentes/feedback-pase-2026-11-25/README.md). Los números de lámina son los de la versión del 8 de diciembre.

| Feedback | Cómo quedó |
| --- | --- |
| Era monótona: casi todas las láminas tenían el mismo formato. Variar la diagramación y animar. | Cada lámina tiene su propia figura, y todo entra cuando el guion lo nombra. Nada se mueve de adorno. |
| Presentar las tres definiciones con el gesto del deslizador. | Lámina 2: una rueda que se desliza de ocio digital a intenciones personales y a *phygital*, con su definición al lado. |
| Condensar la primera parte y dar más espacio a cómo funciona Relevo. | La parte 1 dura 1 min 21 s. “Cómo funciona Relevo” (lámina 15) tiene cinco estados y 1 min 34 s, con la app funcionando, y la lámina 16 muestra cuatro recorridos más de la app. |
| Mostrar Relevo desde el comienzo. | Relevo aparece en la portada y en la definición de *phygital* (lámina 2, antes del minuto 1), con la app y el Tag. No hay una lámina de “Relevo en corto”, por pedido del autor del 25 de noviembre. |
| Mostrar de dónde salen los criterios: primero la interfaz y después una tabla. | Lámina 19: los ocho criterios señalados sobre la pantalla “Todo listo”. Lámina 20: la Tabla 1 de la memoria, con cada decisión, su fundamento y lo descartado. |
| Una línea de tiempo corta, del objeto del Seminario a Relevo. | Lámina 14: once hitos, de marzo a noviembre, con los tres del giro marcados. |
| Una lámina de respaldo “Del Seminario a hoy”. | R1: cada observación de la comisión del 20 de julio y dónde se responde. El respaldo va después de “Gracias” solo si se abre con R, y en un PDF aparte. |
| Ajustar al tiempo: en el Pase se pasó un minuto y medio. | El guion dura 13 min 18 s y no hay pausas para hacer aparecer cosas. El cronómetro del presentador y el del celular se ponen rosados a los 14 minutos. |
| El PDF de menos de 15 MB es el respaldo oficial. | 35 páginas, 6,2 MB, y el respaldo para preguntas en otro PDF. |

El 26 de noviembre el autor sumó otros pedidos:

- **Los GIF de la app, a 1,2 veces su velocidad, y ver más de la app.** Hay ocho grabaciones de la app 4.8.2, aceleradas en el mismo archivo: una en cada momento de la lámina 15 y cuatro en la lámina 16 (la primera vez, actividades, ayuda y ajustes). El detalle de cada tramo está en el [README de la carpeta](53_presentacion-oficial-examen/README.md#las-grabaciones-de-la-app).
- **Animaciones que se reproduzcan solas.** Lo de cada lámina entra solo y la tecla solo cambia de lámina. La rueda de las tres palabras y los cuatro momentos de Relevo siguen con la tecla, porque cada estado funciona como una lámina.
- **Qué era lo que venía después de “Gracias”.** Era el respaldo para las preguntas. Ahora la presentación se detiene en “Gracias”, el respaldo se abre con R y va en un PDF aparte.
- **Un diseño a nivel de Apple.** Títulos de 64 px con el espaciado de letras ajustado al tamaño, teléfonos con el marco de un equipo real, sombras en capas, más aire, nada de indicadores ni cápsulas, y movimiento continuo y sin sobresaltos.

## Estructura

Cuatro partes, como pidió el autor el 25 de noviembre: el problema, lo que investigué, la propuesta y la prueba. La parte va arriba a la izquierda y el tema arriba a la derecha. Los minutos son el momento en que parte cada lámina, a 2,7 palabras por segundo.

| N.º | Minuto | Lámina | Qué tiene que quedar |
| --- | --- | --- | --- |
| 1 | 0:00 | Portada | Quién presenta y qué es Relevo |
| 2 | 0:12 | Tres palabras | Ocio digital, intenciones personales y *phygital*, que se repiten en toda la presentación |
| 3 | 0:50 | Dónde nace el problema | No importa cuánto se usa el celular, sino lo que se deja de hacer |
| 4 | 1:21 | Una intención que vuelve tarde | La intención no se abandona: vuelve tarde |
| 5 | 1:41 | Tres causas | Atención ocupada, continuidad sin final y ocio juzgado, y el desafío de diseño |
| 6 | 2:11 | La experiencia del ocio digital | El motivo se pierde mientras se usa |
| 7 | 2:35 | El diseño de la atención | Una ayuda que se puede aceptar, ajustar o rechazar |
| 8 | 2:57 | Recordar con objetos y lugares | Una señal del entorno trae de vuelta la intención; Relevo usa ese camino |
| 9 | 3:19 | La encuesta | Seguir de más es frecuente, pasa en casa y casi todos saben su primer paso |
| 10 | 3:50 | Dos situaciones de uso | El usuario principal necesita recordar; el límite, poder ignorar |
| 11 | 4:11 | Estado del arte | Casi nada recuerda fuera de la pantalla; ahí se ubica Relevo |
| 12 | 4:35 | Pregunta e hipótesis | La pregunta, la hipótesis en “si, entonces, porque” y sus tres supuestos |
| 13 | 5:20 | Objetivos y método | Diseñar y evaluar Relevo, investigando a través del diseño |
| 14 | 5:48 | Proceso | Del objeto para dejar el celular a una señal en el lugar |
| 15 | 6:06 | Cómo funciona Relevo | Preparar, seguir en el celular, oír la señal y decidir, con la app funcionando |
| 16 | 7:40 | La aplicación, más allá de un relevo | La primera vez, actividades, ayuda y ajustes |
| 17 | 8:01 | El objeto | El Tag de la prueba y la propuesta: Relevo Home y Relevo Go |
| 18 | 8:29 | El sistema completo | Cómo se conectan la persona, la app, el Tag y los datos, y la privacidad |
| 19 | 8:57 | Criterios | Cada decisión responde a un criterio, sobre la pantalla “Todo listo” |
| 20 | 9:23 | Por qué cada decisión | La Tabla 1 de la memoria |
| 21 | 9:40 | Identidad | Cuatro círculos que se pasan el turno: el tiempo, el primer paso, el lugar y la decisión |
| 22 | 10:04 | Prueba en los hogares | Tres personas, cinco semanas, primero con el Tag y después con el celular |
| 23 | 10:30 | Con el Tag | El ciclo funcionó con las tres personas |
| 24 | 10:59 | Con el teléfono | Recordaron igual, pero dos de tres respondieron más tarde |
| 25 | 11:27 | Qué respondió el proyecto | Compatible con los resultados, pero no probada |
| 26 | 12:00 | Dos límites para el diseño | La señal depende del objeto y recordar no obliga a empezar |
| 27 | 12:26 | Lo que sigue | La próxima prueba y la factibilidad en tres etapas |
| 28 | 12:56 | Aporte | Decisiones de diseño que se pueden comprobar |
| 29 | 13:14 | Gracias | La presentación se detiene aquí |
| R1 a R9 | | Respaldo (tecla R y PDF aparte) | Del Seminario a hoy, objetivos, método, la señal, los cambios, los planos, Chile, la continuidad y el sistema por dentro |

## Coreografía por lámina

Qué se ve al llegar y qué aparece con cada frase del guion. Las frases entre comillas son las anclas de `laminas.html`. En las láminas 2 y 15, cada pulsación pasa al estado siguiente.

**1. Portada.** Al llegar, el logo entero con un leve acercamiento, el título y los datos del examen, sobre el fondo de color que respira.

**2. Tres palabras.** Una rueda vertical con las tres palabras: la activa queda en una cápsula blanca y las otras se atenúan arriba y abajo. A la derecha, su definición, con lo esencial en negrita. Cada pulsación gira la rueda. Con “En Relevo es” entra la foto del Tag y el celular.

**3. Dónde nace el problema.** Al llegar, mi experiencia. Con “De otras personas”, otras personas; con “Y del contexto”, el contexto. Con “A la derecha, el problema”, las tres líneas se dibujan hasta un punto y aparece el problema. Con “O sea, no importa”, la frase final, con *lo que se deja de hacer* en negrita.

**4. Una intención que vuelve tarde.** Al llegar, la línea de la tarde con sus tres puntos. Con “Antes, alguien”, la barra celeste de la intención, el cabezal en el primer punto y Antes. Con “Durante, abre”, el cabezal avanza, la barra se alarga y se desvanece, y aparece Durante. Con “Después, una hora”, el cabezal llega al final, la barra vuelve tarde y aparece Después. Con “Nunca decidió”, la frase final.

**5. Tres causas.** Con “La atención ocupada”, “La continuidad sin final” y “Y el ocio juzgado”, cada causa con su ícono. Con “De ahí sale”, sube la tarjeta negra del desafío de diseño.

**6. La experiencia del ocio digital.** Con “Una aplicación se abre”, el punto negro y la frase. Con “pero sigue por costumbre”, la línea baja dibujándose hasta un círculo vacío y aparece la segunda frase. Con “A la derecha, un estudio”, la tarjeta. Con “Al abrir una aplicación”, la primera barra crece y la cifra cuenta hasta 65,6 %. Con “Y mientras la usaban”, la segunda, hasta 51,4 %.

**7. El diseño de la atención.** Con “Cuando una ayuda da órdenes”, el círculo Una ayuda, la rama gris y Una orden. Con “Cuando deja elegir”, la rama negra y Una elección. Con “A la derecha, dos herramientas”, la fricción; con “Y un plan”, el plan. Con “Por eso la ayuda”, la frase final.

**8. Recordar con objetos y lugares.** Con “Una intención puede volver”, los dos extremos: el celular, donde está la atención, y el libro celeste, la intención que vuelve. Con “Arriba, vigilarla”, la línea gris y ondulada de vigilar. Con “Abajo, que una señal”, la curva de abajo, el ícono verde del sonido late, un punto verde recorre el camino hasta el libro y aparece *Relevo usa este camino*. Con “Relevo usa este segundo”, vigilar se atenúa.

**9. La encuesta.** Con “39 de 45”, “43 de 47” y “Y 44 de 47”, cada matriz de puntos con su cifra, que cuenta. Con “Pero lo más importante”, la matriz celeste de 42 de 43, la del primer paso, y las tres anteriores se atenúan. Con “o sea, la acción breve”, la definición de primer paso.

**10. Dos situaciones de uso.** Con “A la izquierda”, el usuario principal; con “A la derecha”, el usuario límite; con “Una misma persona”, la frase de abajo.

**11. Estado del arte.** Al llegar, los ejes se dibujan. Con “En este mapa”, los rótulos de izquierda y derecha. Con “Arriba, lo que funciona”, los de arriba y abajo. Con “Casi todo queda”, las herramientas que limitan o trabajan en la pantalla. Con “Arriba a la derecha”, el cuadrante vacío se tiñe de verde suave y aparecen Wobble y The Tangible Reminder. Con “y ahí se ubica”, el logo de Relevo entra en su lugar y late una vez.

**12. Pregunta e hipótesis.** Al llegar, la pregunta en una tarjeta grande y centrada. Con “Recuerdo oportuno quiere”, su definición. Con “La hipótesis dice”, la tarjeta sube a su lugar y aparece Si. Con “la persona la recordará”, la flecha y entonces; con “porque una intención”, la flecha y porque. Con “Asociación, que”, la línea se dibuja y aparece Asociación; con “Decisión, que”, Decisión; con “Y soporte”, Soporte.

**13. Objetivos y método.** Con “El objetivo general”, el objetivo general. Con “Entender cuándo”, “Diseñar una aplicación”, “Comparar el sonido” y “Y probar en hogares”, cada objetivo. Con “Abajo, el método”, la tarjeta del método: sus seis pasos entran en orden y la flecha de iterar vuelve de Cambios a Criterios.

**14. Proceso.** Al llegar, la línea se dibuja y los once hitos aparecen de izquierda a derecha. Con “Después de las entrevistas”, el punto del examen de julio se llena y late. Con “En septiembre”, el de la señal sonora, el Tag y la primera aplicación. Con “y en octubre”, el del comienzo de la prueba.

**15. Cómo funciona Relevo.** Cinco estados, uno por pulsación.
- *Los cuatro momentos.* Al llegar, los cuatro círculos entran en orden, cada uno con su color. Con “Preparar”, “seguir en el celular”, “oír la señal” y “y decidir”, cada círculo late en su turno.
- *Preparar.* Los cuatro círculos se achican arriba y queda encendido el del momento, como en los tres estados que siguen. La app funcionando a la derecha y las seis preguntas a la izquierda. Con “Qué quiere hacer”, “Cómo empieza”, “En qué lugar”, “Cuánto tiempo”, “dónde suena” y “Al final deja”, la lista marca esa pregunta y la grabación salta a esa pantalla.
- *Seguir en el teléfono.* La app contando el tiempo. Con “A la derecha, un ejemplo”, las barras de Chrome, Mensajes y Chrome; con “solo cuenta lo amarillo”, el total: a los 15 minutos, suena.
- *Oír la señal.* La foto del Tag en un hogar de la prueba y la grabación del aviso. Con “el objeto suena”, salen ondas verdes desde el Tag.
- *Decidir.* La grabación de las preguntas breves. Con “Al final elige”, las tres opciones; con “Las tres tienen”, la nota de que ninguna viene marcada.

**16. La aplicación, más allá de un relevo.** Con “la primera vez”, “Las actividades”, “La ayuda” y “Y los ajustes”, cada teléfono con su grabación.

**17. El objeto.** Al llegar, el Tag de la prueba. Con “La propuesta es Relevo”, Relevo Home; con “y Relevo Go”, Relevo Go. Con “En los dos, toda la cara”, la frase del botón, y la cara de Relevo Home se hunde una vez, como al apretarla. Con “Es más grande”, por qué es más grande que el Tag. Con “Está modelado”, la nota de los modelos 3D.

**18. El sistema completo.** Con “Arriba, lo que se ve”, la persona, la línea y la aplicación. Con “hace sonar el Tag”, la línea al Tag verde y un punto verde viaja por ella. Con “Abajo, lo que no se ve”, la línea a Supabase, con un punto negro. Con “y yo los revisaba”, el panel de la prueba. Con “A la izquierda, la privacidad”, la tarjeta de privacidad.

**19. Criterios.** La pantalla “Todo listo” al centro. Con “La persona elige”, “Cada actividad empieza”, “La persona decide cuándo” y “Y el objeto suma”, cada criterio con su línea y un anillo que se abre sobre la pantalla. Con “Los demás cuidan”, el resto de los criterios y la nota de las tres ideas.

**20. Por qué cada decisión.** La tabla completa. Con “Por ejemplo, un sonido”, la fila de la señal queda encendida y las otras se atenúan. Con “Y un código”, la fila de privacidad.

**21. Identidad.** Al llegar, el logo entero. Con “Por eso el logo”, los cuatro círculos se agrandan uno tras otro. Con “Amarillo, el tiempo”, “Celeste, el primer paso”, “Verde, el lugar” y “Y rosa, la decisión”, ese círculo queda encendido, los demás se atenúan y aparece su nombre. Con “A la derecha”, la tipografía, los colores y los íconos.

**22. Prueba en los hogares.** Con “Arriba, las etapas”, la barra de las cinco semanas crece: verde con el Tag y negra solo con el teléfono. Con “La primera quería”, “La segunda” y “La tercera”, cada tarjeta. Con “Después de cada señal”, las tres preguntas de la app.

**23. Con el Tag.** Con “En 19 de 21”, “En las 21” y “Y en 10”, cada fila de puntos con su cifra, que cuenta. Con “A la derecha”, lo que decidió cada persona. Con “Y el Tag sonó”, la frase de los 23 de 24 relevos.

**24. Con el teléfono.** Con “A la izquierda, los segundos”, las barras de segundos: verdes con el Tag y negras con el teléfono. Con “La segunda y la tercera”, la primera persona se atenúa. Con “A la derecha, en 10”, la cifra cuenta hasta 10 de 21. Con “Una persona lo dijo”, la cita.

**25. Qué respondió el proyecto.** Al llegar, la pregunta y la hipótesis, cada una en su tarjeta. Con “Casi siempre recordaron”, la primera respuesta; con “Pero no puedo atribuirlo”, su límite. Con “Por eso la hipótesis”, compatible con los resultados, pero no probada. Con “De los supuestos”, los tres supuestos: asociación y decisión se cumplieron, y soporte, en parte. Con “Y de los objetivos”, los cuatro objetivos: tres se cumplieron, y comparar, en parte. Lo que se cumplió en parte dice por qué en la misma fila.

**26. Dos límites para el diseño.** Con “A la izquierda, la señal”, el primer límite y la casa con sus puntos verdes. Con “El único relevo”, el círculo de fuera de casa se oscurece y late una vez. Con “A la derecha, recordar”, el segundo límite y la matriz. Con “Relevo actúa sobre”, el cuadro de la facilidad se tiñe de celeste y aparece la frase final.

**27. Lo que sigue.** Con “A la izquierda, la próxima”, la tabla del orden de la próxima prueba. Con “A la derecha, la factibilidad”, el título de las tres etapas. Con “El prototipo”, “Un piloto” y “Y el producto”, cada etapa. Con “Cada etapa parte”, la regla de la evidencia.

**28. Aporte.** Al llegar, la frase, con *decisiones de diseño que se pueden comprobar* en negrita. Con “Qué se recuerda”, “cuándo”, “dónde” y “con qué opciones”, cada decisión con el color de su momento. Con “Sin reducirlo”, la última frase.

**29. Gracias.** Al llegar, Gracias y el logo. Después no viene nada.

## Guion

Es lo que el autor dice en cada lámina. Está también en la vista del presentador (tecla P) y en el control del celular. Lo de cada lámina aparece solo, así que se pulsa solo para cambiar de lámina, de palabra en la lámina 2 o de momento en la lámina 15. Los minutos son estimados, a 2,7 palabras por segundo y un segundo por cada pulsación.

### Apertura (desde el minuto 0:00)

**1. Portada**

Hola. Soy Johan Yantén y les presento Relevo, un sistema phygital para recuperar intenciones personales durante el ocio digital. Primero quiero aclarar tres palabras que van a escuchar todo el rato.

### Antes de empezar (desde el minuto 0:12)

**2. Tres palabras**

- *Ocio digital.* La primera es ocio digital. Es lo que hacemos con el celular en el tiempo libre, para descansar, entretenernos, buscar algo por curiosidad o hablar con otros. Su valor depende de para qué lo usamos y no solo de cuánto dura.
- *Intenciones personales.* La segunda es intenciones personales. Es lo que uno se propone hacer, como leer o dibujar, y quiere tener presente mientras descansa con el celular.
- *Phygital.* Y la tercera es phygital, que junta lo físico y lo digital. En Relevo es una aplicación para Android y un objeto, como los de la foto.

### Parte 1 · El problema (desde el minuto 0:50)

**3. Dónde nace el problema**

¿De dónde nace el problema? De mi experiencia, porque me quedo en una aplicación más de lo que quería. De otras personas, porque a muchas les pasaba lo mismo. Y del contexto, porque en Chile casi todos los hogares conectados tienen celular. A la derecha, el problema. Una actividad que la persona también quería hacer deja de estar presente y vuelve cuando la oportunidad ya pasó. O sea, no importa cuánto se usa el celular, sino lo que se deja de hacer.

**4. Una intención que vuelve tarde**

Les doy un ejemplo. Antes, alguien quiere dibujar en la tarde. Es la barra celeste. Durante, abre una aplicación para descansar y la intención se va apagando. Después, una hora más tarde, se acuerda, pero ya es tarde para empezar. Nunca decidió no dibujar. La intención no volvió a tiempo.

**5. Tres causas**

¿Y por qué pasa esto? Por tres causas. La atención ocupada, porque la sesión absorbe la atención y la intención necesita una señal para volver. La continuidad sin final, porque el contenido sigue solo. Y el ocio juzgado, porque si el descanso se vive como tiempo perdido, se disfruta menos. De ahí sale el desafío de diseño. Ayudar a recordar a tiempo, sin bloquear, sin decidir por la persona y sin interrumpir cuando el celular sí tiene sentido.

### Parte 2 · Lo que investigué (desde el minuto 2:11)

**6. La experiencia del ocio digital**

Para entenderlo revisé tres ámbitos. El primero es la experiencia del ocio digital. Una aplicación se abre a propósito, pero sigue por costumbre. A la derecha, un estudio que le preguntó a 45 personas cada vez que usaban el celular. Al abrir una aplicación tenían un motivo concreto 2 de cada 3 veces. Y mientras la usaban, solo 1 de cada 2.

**7. El diseño de la atención**

El segundo es el diseño de la atención. Cuando una ayuda da órdenes, como bloquear, la motivación se debilita. Cuando deja elegir, se fortalece. A la derecha, dos herramientas. Una fricción hace reconsiderar, pero puede estorbar. Y un plan ayuda si vuelve a la mente a tiempo. Por eso la ayuda tiene que dejar aceptar, ajustar o rechazar.

**8. Recordar con objetos y lugares**

El tercero es recordar con objetos y lugares. La memoria prospectiva es recordar algo que uno quiere hacer cuando llega la ocasión. Una intención puede volver por dos caminos. Arriba, vigilarla todo el rato, que cuesta mucho si otra cosa nos absorbe. Abajo, que una señal del entorno la traiga de vuelta. Relevo usa este segundo camino.

**9. La encuesta**

Después hice ocho entrevistas y una encuesta a 53 personas de 19 a 30 años. 39 de 45 siguieron en una aplicación más de lo que querían. 43 de 47 querían hacer otra cosa. Y 44 de 47 estaban en la casa. Pero lo más importante está en celeste. 42 de 43 sabían cuál habría sido su primer paso, o sea, la acción breve con que empieza una actividad, como abrir el libro. Eso es lo que Relevo recuerda.

**10. Dos situaciones de uso**

Con eso definí dos situaciones de uso. A la izquierda, el usuario principal, que quiere hacer otra cosa y la pierde de vista. Necesita recordarla a tiempo. A la derecha, el usuario límite, que usa el celular con sentido, como en una videollamada. Necesita poder ignorar la señal. Una misma persona puede estar en las dos.

**11. Estado del arte**

Después revisé lo que existe. En este mapa, a la izquierda está lo que limita el uso del celular y a la derecha lo que recuerda lo que la persona quería hacer. Arriba, lo que funciona fuera de la pantalla. Casi todo queda a la izquierda o abajo. Arriba a la derecha hay un espacio casi vacío, y ahí se ubica Relevo.

### Parte 3 · La propuesta (desde el minuto 4:35)

**12. Pregunta e hipótesis**

Con todo esto formulé la pregunta. ¿Cuál es el efecto de un sistema phygital que vincula una actividad pendiente con su lugar de inicio sobre el recuerdo oportuno de esa actividad durante el ocio digital? Recuerdo oportuno quiere decir que, al sonar la señal, la persona sabe qué quería hacer y cómo empezar antes de mirar la pantalla. La hipótesis dice que, si se vincula la actividad con su lugar, la persona la recordará a tiempo, porque una intención vuelve cuando aparece una señal asociada a ella. Y supone tres cosas. Asociación, que al oír la señal sepa qué hacer. Decisión, que elija con libertad. Y soporte, que el objeto ayude como una notificación sin molestar más.

**13. Objetivos y método**

El objetivo general fue diseñar y evaluar Relevo, con cuatro objetivos. Entender cuándo el celular desplaza algo que la persona quería hacer. Diseñar una aplicación y un objeto que lleven esa intención al lugar donde empieza. Comparar el sonido del objeto con una notificación. Y probar en hogares si reconocen la señal y si les resulta cómoda. Abajo, el método. Investigué a través del diseño, o sea, diseñar también fue una forma de investigar.

**14. Proceso**

El proyecto cambió de rumbo. En el Seminario, el objeto era un lugar donde dejar el celular. Después de las entrevistas y del examen de julio vino el giro. En septiembre llegaron la señal sonora, el Tag y la primera aplicación, y en octubre, la prueba.

**15. Cómo funciona Relevo**

- *Los cuatro momentos.* Entonces, ¿cómo funciona Relevo? Es una aplicación para Android y un objeto que suena junto al primer paso de una actividad. Cada actividad preparada se llama un relevo y pasa por cuatro momentos. Preparar, seguir en el celular, oír la señal y decidir.
- *Preparar.* Primero, preparar. A la derecha está la aplicación funcionando. Qué quiere hacer, por ejemplo leer. Cómo empieza, abriendo el libro. En qué lugar, el velador. Cuánto tiempo se da en ciertas aplicaciones y dónde suena. Todo con opciones, para que cueste poco. Al final deja el objeto al lado del libro.
- *Seguir en el teléfono.* Segundo, seguir en el celular. La persona sale de Relevo y usa su celular como siempre. La aplicación suma solo el tiempo en las aplicaciones que eligió. A la derecha, un ejemplo. Si se dio quince minutos en Chrome, solo cuenta lo amarillo. Y nunca ve lo que pasa dentro de esas aplicaciones.
- *Oír la señal.* Tercero, oír la señal. Cuando se cumple el tiempo, el objeto suena unos treinta segundos desde el lugar de la actividad, como este Tag al lado de los libros. El sonido avisa y el lugar dice qué hacer. Se puede callar con el botón del objeto o desde la aplicación.
- *Decidir.* Y cuarto, decidir. Después vienen unas preguntas breves que se pueden saltar. Al final elige entre comencé la actividad, la dejé para después o cambié de idea. Las tres tienen el mismo tamaño y ninguna viene marcada, porque ninguna respuesta es mejor que otra.

**16. La aplicación, más allá de un relevo**

La aplicación tiene más que el relevo. De izquierda a derecha, la primera vez, que pide el consentimiento y explica cada permiso. Las actividades, con ideas y pasos. La ayuda, que enseña a usar el Tag. Y los ajustes, para elegir el sonido y las horas sin sonar, y para borrar los datos.

**17. El objeto**

En la prueba usé un Tag comercial, un llavero Bluetooth. La propuesta es Relevo, una carcasa propia para la placa del Tag, en dos variantes. Relevo Home, que se deja junto al primer paso, y Relevo Go, más portátil, con argolla. En los dos, toda la cara es el botón para callarlo. Es más grande que el Tag para encontrarlo, controlarlo y fabricarlo. Está modelado en 3D y todavía no se imprime.

**18. El sistema completo**

Así se conecta todo. Arriba, lo que se ve. La persona usa la aplicación y la aplicación hace sonar el Tag por Bluetooth, con solo dos órdenes, sonar y callar. Abajo, lo que no se ve. Los relevos y las respuestas se guardan en Supabase, una base de datos en internet, y yo los revisaba en un panel. A la izquierda, la privacidad. Sin correo ni contraseña, y cada celular ve solo sus datos.

**19. Criterios**

¿Por qué la aplicación es así? Cada decisión responde a uno de ocho criterios que salieron de lo investigado. Aquí están sobre la pantalla que resume un relevo. La persona elige qué quiere hacer. Cada actividad empieza con un paso concreto. La persona decide cuándo suena. Y el objeto suma algo que el celular no da, el lugar. Los demás cuidan el esfuerzo, la privacidad y la decisión.

**20. Por qué cada decisión**

Esta tabla junta cada decisión con su fundamento y con lo que descarté. Por ejemplo, un sonido que termina solo, porque alcanza a quien mira una pantalla. Y un código en vez del nombre, porque lo que la persona escribe es privado.

**21. Identidad**

La identidad sale del nombre. Un relevo es pasar algo de una mano a otra, aquí de la pantalla a la actividad. Por eso el logo son cuatro círculos que se pasan el turno. Amarillo, el tiempo. Celeste, el primer paso. Verde, el lugar. Y rosa, la decisión. A la derecha, una tipografía legible, seis colores pastel de igual peso e íconos de Lucide.

### Parte 4 · La prueba (desde el minuto 10:04)

**22. Prueba en los hogares**

Para probarlo, tres personas usaron Relevo cinco semanas en sus casas. Arriba, las etapas. Primero con el Tag y después solo con una notificación en el celular. Abajo, cada persona. La primera quería estudiar, ordenar o dibujar. La segunda, tocar guitarra. La tercera, dibujar en su croquera. Después de cada señal, la aplicación preguntaba si supo qué quería hacer, si recordó cómo empezar y qué decidió.

**23. Con el Tag**

¿Qué pasó con el Tag? Cada punto es una respuesta después de una señal. En 19 de 21 supieron qué querían hacer antes de mirar la pantalla. En las 21 recordaron cómo empezar. Y en 10 empezaron la actividad. Las demás la dejaron para después o cambiaron de idea. A la derecha, lo que decidió cada persona. Y el Tag sonó en 23 de 24 relevos. El que faltó se cumplió fuera de la casa.

**24. Con el teléfono**

Con el celular recordaron igual de bien, pero cambió el momento de notar el aviso. A la izquierda, los segundos que tardaron en responder. La segunda y la tercera persona tardaron tres o cuatro veces más con el celular. A la derecha, en 10 de 21 respuestas notaron el aviso tarde o no lo notaron. Una persona lo dijo así. Con el celu veía el aviso, decía ya voy y seguía viendo el video.

**25. Qué respondió el proyecto**

Entonces, ¿qué respondió el proyecto? Casi siempre recordaron a tiempo. Pero no puedo atribuirlo al Tag, porque con el celular recordaron igual, ni al lugar, porque el Tag nunca estuvo lejos de la actividad. Por eso la hipótesis es compatible con los resultados, pero no está probada. De los supuestos, la asociación y la decisión se cumplieron, y el soporte en parte, porque el Tag molestó más a quienes estaban cerca. Y de los objetivos, comparar se cumplió en parte, porque el celular vino siempre después.

**26. Dos límites para el diseño**

Me quedo con dos límites para el diseño. A la izquierda, la señal depende del objeto. El único relevo que no sonó se cumplió fuera de la casa. A la derecha, recordar no obliga a empezar. Una señal lleva a actuar solo si coincide con las ganas y con lo fácil que es empezar. Relevo actúa sobre lo fácil, porque deja la señal junto a un primer paso.

**27. Lo que sigue**

¿Qué sigue? A la izquierda, la próxima prueba. Seis personas, tres semanas en distinto orden, con el objeto junto al primer paso, el mismo objeto en otro lugar y una notificación. Así se separa el efecto del objeto, del lugar y del orden. A la derecha, la factibilidad en tres etapas. El prototipo, que costó unos 138 mil pesos. Un piloto en seis hogares con Relevo impreso. Y el producto. Cada etapa parte solo si la anterior da evidencia.

### Cierre (desde el minuto 12:56)

**28. Aporte**

Para cerrar, este proyecto convirtió algo cotidiano, quedarse en el celular más de lo que uno quería, en decisiones de diseño que se pueden comprobar. Qué se recuerda, cuándo, dónde y con qué objeto, y con qué opciones. Sin reducirlo a una cuestión de disciplina.

**29. Gracias**

Muchas gracias. Quedo atento a sus preguntas.


### Respaldo (no se muestra, salvo que pregunten)

- **R1. Del Seminario a hoy.** Respaldo para la pregunta de apertura: ¿qué cambió desde el Seminario? Recorrer dos o tres puntos de cada integrante, sin leer todo.
- **R2. Objetivos.** Respaldo: los objetivos y si se cumplieron. El 3, comparar, se cumplió en parte por el orden de las etapas.
- **R3. Método: investigar a través del diseño.** Respaldo: el método. Investigación a través del diseño, con evaluación formativa: buscar problemas y mejorar el diseño en cada vuelta.
- **R4. La señal es un sonido, porque alcanza a quien mira una pantalla.** Respaldo: por qué la señal es un sonido y por qué dura unos 30 segundos.
- **R5. Cambios a partir de la prueba.** Respaldo: qué cambió en la aplicación gracias a la prueba.
- **R6. Planos y piezas.** Respaldo: los planos, las piezas y el material del objeto. Las medidas de la placa del Tag son supuestas.
- **R7. En Chile, el teléfono es la puerta a internet.** Respaldo: el contexto chileno, si preguntan por la cifra del 99,1 %.
- **R8. La interfaz sostiene la continuidad.** Respaldo: la cita de Denis Parra. Es opinión experta, no un estudio.
- **R9. Por dentro: la persona, la aplicación y el Tag.** Respaldo: qué hace cada parte del sistema en cada momento.


## Cómo se comprobó

- **Los textos:** las láminas parten de la versión de trabajo, verificada contra la memoria v8 ([documento 48](48_presentacion-examen-2026-12.md)). El 26 de noviembre se corrigió el orden de Decidir: en la app y en la memoria, primero vienen las preguntas breves y al final la decisión.
- **La página (8 de diciembre):** se recorrió completa en el navegador de la app. Se comprobó que cada cosa aparece con su frase del guion, que las cifras cuentan hasta su valor, que lo anterior se atenúa cuando corresponde y que, al volver con ←, la lámina aparece completa y quieta. En la lámina 15, la grabación de Preparar salta a cada pregunta. En “Gracias” la tecla no avanza; R abre el respaldo y Esc vuelve.
- **El ritmo (8 de diciembre, después del rediseño):** se midió en el navegador. Al cambiar de lámina, la nueva está al 83 % a los 0,14 segundos y completa a los 0,3, y la anterior sigue debajo hasta los 0,46, así que nunca se ve negro. Lo primero de cada lámina empieza a los 0,1 segundos y queda quieto a los 0,74. No hubo errores en la consola.
- **Las reglas, al armar la página:** al armar `laminas.html`, una revisión automática se detiene si queda un subrayado de destacador, un desenfoque o un fondo de color plano en las láminas. Otra prueba revisa que cada ancla de la coreografía esté en el guion de su lámina.
- **Las capturas (8 de diciembre):** las 35 páginas y las 9 del respaldo se capturaron con Chrome sin ventana y se revisaron una por una. Se corrigieron los rótulos de la lámina 6, el espacio de la hipótesis en la lámina 12, el fondo de los teléfonos mientras carga una grabación y la última fila de la lámina 25, que chocaba con el número de página.
- **La vista del presentador:** se probó con Chrome sin ventana, abriendo la página desde el disco. La tecla P la abre en la misma lámina. Los avances desde el presentador mueven la presentación, y al revés. La lámina siguiente se ve completa y quieta. El cronómetro parte con el primer avance.
- **La edición (8 de diciembre):** una prueba automática en jsdom comprobó 24 casos: los textos editables tienen llaves únicas, un cambio se guarda limpio y aparece en otro equipo, las flechas no cambian de lámina mientras se escribe, ?original no aplica cambios, el PDF y el guion del presentador toman los cambios, y un texto peligroso del servidor se limpia. Se repitió después del rediseño, con el nuevo orden, y pasó completa. Las funciones del servidor se probaron con una clave temporal, que después se borró: guardan, leen, llevan el historial, rechazan datos mal formados y una clave falsa, y la tabla no se puede leer directo. El editor aparte muestra 44 filas, las 35 páginas y las 9 del respaldo, cada una con la duración de su guion.
- **El control desde el celular (8 de diciembre):** se probó en el navegador de la app con dos pestañas, una del tamaño de un celular. Siguiente, Anterior, la lista de láminas, la pantalla negra, el respaldo y Volver movieron la presentación, y las flechas del computador movieron el celular. Tres toques rápidos avanzaron tres pasos, sin saltos. Al recargar el computador, el celular se reconectó solo. Con la presentación cerrada, el celular avisó a los 3,5 segundos. La respuesta tomó de 0,16 a 0,23 segundos, ida y vuelta. Después se quitó el código QR, y el control se conectó solo por el canal fijo. Tras el rediseño, una prueba automática con un Realtime simulado repitió 17 casos con el nuevo orden: conectar, avanzar, la lista de láminas, ir a la lámina 17, la pantalla negra, el respaldo y la vuelta, Anterior, el cronómetro y el aviso de dos presentaciones abiertas. No se pudo probar en Safari de un iPhone real.
- **El inicio del sitio (8 de diciembre):** muestra si la presentación está abierta y en qué lámina va, y avisa si hay dos abiertas. Se revisó en un computador y en un celular. Las direcciones antiguas, como ?control o ?editor, llevan a la misma vista de antes. El video en loop se reprodujo sin fin y se guardó para verlo sin internet.
- **Los PDF:** 35 páginas de la presentación y 9 del respaldo, de 1920 × 1080, revisadas una por una, sin textos que choquen. Se imprimen abriendo la página desde el disco, porque desde un servidor local se pierden imágenes.

## Pendiente

- Ensayar con el cronómetro, en voz alta y completo, y anotar si algo aparece muy antes o muy después de decirlo. En el Pase se pasó un minuto y medio.
- Probar una vez el control con el propio celular, en el computador del examen o en el propio.
- Las respuestas preparadas para la comisión siguen en el [documento 49](49_guion-presentacion-examen-2026-12.md).
- El montaje y la demostración en vivo siguen abiertos en la [tarea 18, C](../00_gobernanza/por-hacer.md#c-montaje-y-demostración).

## Registro de cambios (disclaimer)

### 2026-12-08 — Más rápida, sin destacador ni desenfoque, y con color que significa algo

- **Qué cambió:** lo de cada lámina parte apenas llega y entra en medio segundo, sin desenfoque, y la lámina nueva aparece sobre la anterior sin pasar por negro. Se quitaron los subrayados amarillos: lo importante va en negrita. Cada color significa lo mismo en toda la presentación (amarillo, el tiempo; celeste, el primer paso; verde, el lugar, la señal y el Tag; rosa, la decisión; tinta, el teléfono y los datos) y lo demás quedó neutro. Los colores planos pasaron a degradados sutiles, también en el inicio del sitio. El objeto va después de la app y antes del sistema. “Qué respondió el proyecto” se rehízo: la pregunta y la hipótesis en dos tarjetas, y los supuestos y los objetivos en dos listas con “Se cumplió” o “En parte”, con su razón. Se quitaron subtítulos y frases que no aportaban. El guion quedó en 13 min 18 s. Se suman la regla del color, la de los degradados y la del ritmo en “Cómo se planteó”, y en “Cómo se comprobó”, el ritmo medido, las reglas al armar la página y las pruebas repetidas.
- **Cómo estaba antes:** lo de cada lámina tardaba en partir, entraba desenfocado y las frases clave llevaban un subrayado amarillo. Los colores no tenían un significado fijo; en “Qué respondió el proyecto”, los supuestos y los objetivos tenían colores que no se asociaban con nada. El objeto iba después de los criterios y la tabla.
- **Por qué:** el autor pidió que las animaciones partieran antes, sin abusar del desenfoque y sin el subrayado amarillo, con degradados sutiles en vez de colores planos, con colores que de verdad se asocien a algo, sin palabras ni frases de más y con todo ordenado de forma natural.

### 2026-12-08 — Replanteada, con un inicio y sin código QR

- **Qué cambió:** se reescribió el documento para la presentación replanteada: 29 láminas, una figura por idea y lo de cada lámina aparece cuando el guion lo nombra. Se suman las secciones “Cómo se planteó” y “Coreografía por lámina”, la estructura con el minuto de cada lámina y el guion nuevo, de 13 min 16 s. El sitio abre un inicio con la presentación, el control, el editor y el video en loop, y el control ya no usa código QR. La página animada pasó a llamarse `laminas.html`.
- **Cómo estaba antes:** 28 láminas en `index.html`. Lo de cada lámina entraba cada unos 1,9 segundos, sin relación con el guion, que duraba 13 min 59 s. El celular se conectaba escaneando un código QR.
- **Por qué:** el autor pidió que la presentación quedara perfectamente planeada y planteada en orden, textos, animaciones y microanimaciones, y que el sitio, que solo él conoce, tuviera un inicio con el editor, la presentación, el video en loop y el control, sin código QR.

### 2026-12-08 — Control desde el teléfono

- **Qué cambió:** se suma el control desde el teléfono, por internet, con su prueba en “Cómo se comprobó” y un pendiente para probarlo con el propio teléfono.
- **Cómo estaba antes:** la presentación se avanzaba solo desde el computador.
- **Por qué:** el autor pidió controlar las diapositivas desde el teléfono el día del examen.

### 2026-12-08 — En internet y editable

- **Qué cambió:** la presentación se publica en GitHub Pages, con una barra de controles y un modo para cambiar textos y guion que guarda en la nube. La lámina 7 ordena sus rótulos. Se suma cómo se comprobó la edición.
- **Cómo estaba antes:** solo se abría desde el disco y los textos se cambiaban en el código.
- **Por qué:** el autor pidió perfeccionarla, tenerla en la nube para el día del examen y poder cambiar textos con los cambios guardados para todos los equipos.

### 2026-12-02 — Resultado del objetivo 4

- **Qué cambió:** el respaldo de la formulación suma que el sonido les pareció bueno o neutro en 19 de 21 respuestas, como dicen ahora las conclusiones de la memoria.
- **Cómo estaba antes:** solo daba el recuerdo oportuno y la actividad empezada.
- **Por qué:** el autor pidió que el objetivo 4 tuviera sentido en toda la memoria.

### 2026-12-02 — La memoria revisada por el autor

- **Qué cambió:** el guion de “Lo que sigue” suma abrir el proyecto a otras edades y a personas con problemas de audición o de visión, como el quinto paso de la memoria. La página cambió también la lámina 18 y el respaldo de la señal.
- **Cómo estaba antes:** el guion terminaba en las tres etapas de factibilidad.
- **Por qué:** el autor revisó la memoria final el 1 de diciembre y pidió actualizar la presentación.

### 2026-12-01 — Cifras y figuras de la memoria final

- **Qué cambió:** la lámina “Lo que sigue” y su guion dicen 138 000 pesos y 255 horas de trabajo de diseño, unos 784 000 pesos. El respaldo “Del Seminario a hoy” remite a las Figuras 21 a 23 y 31 y dice dónde está lo que vale el trabajo de diseño. El mapa de referentes suma a Wobble, la lámina 18 usa los nombres de la Tabla 1 y la 25 se llama “Dos límites para el diseño”, como en el capítulo 13. La lámina 17 y el respaldo “Por dentro” dicen que lo que la persona escribe se guarda con un código y que nada de eso llega al Tag.
- **Cómo estaba antes:** decían 111 000 pesos, “el trabajo del autor” y las Figuras 20 a 22 y 30. El mapa no tenía a Wobble, la tabla abreviaba cuatro nombres y la lámina 25 decía “Dos hallazgos para el diseño”. La lámina 17 y el respaldo decían que lo que la persona escribe se queda en el teléfono, pero con el consentimiento una copia va a la base de datos.
- **Por qué:** la memoria final cuenta cuatro Tags y el trabajo de un estudiante de último año, y sus figuras suben un número desde la 17 (D-196).

### 2026-11-26 — Animaciones solas, más app y el respaldo aparte

- **Qué cambió:** lo de cada lámina entra solo, más lento y suave; la lámina 15 muestra cuatro recorridos de la app y “Oír la señal” suma una grabación; los teléfonos son más grandes; la presentación termina en “Gracias” y el respaldo va aparte; el diseño se ajustó a nivel de Apple. El guion quedó en unos 13 min 59 s.
- **Cómo estaba antes:** cada aparición pedía una pulsación, había tres grabaciones, 27 láminas y el respaldo seguía después de “Gracias”.
- **Por qué:** el autor pidió animaciones más suaves y lentas que se reproduzcan solas, ver más de la app, un diseño a nivel de Apple, y preguntó qué era lo que venía después de “Gracias”.

### 2026-11-26 — Creación

- **Qué cambió:** se crea la presentación oficial del examen como página animada con un PDF de respaldo, con el guion, el feedback del Pase aplicado y las grabaciones de la app a 1,2 veces.
- **Cómo estaba antes:** la presentación era la versión de trabajo en Figma, para mostrarse como PDF sin animaciones (D-189), con su guion aparte.
- **Por qué:** el autor pidió la presentación oficial a partir del feedback del Pase y aclaró que no tenía que ser en Figma. Hacía falta un PDF de 15 MB como máximo, y el otro formato podía ser más animado. Después pidió sumar los GIF de la app a 1,2 veces su velocidad (D-195).
