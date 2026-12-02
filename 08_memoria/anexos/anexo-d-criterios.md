# Anexo D. Trazabilidad de los criterios de diseño

Los ocho criterios del capítulo 9 nacen de estudios, de las entrevistas y de la encuesta, y cada uno se tradujo en una decisión concreta de Relevo. Este anexo sigue ese camino criterio por criterio, hasta lo que mostró la prueba en los hogares, y termina con lo que la app cambió después a partir de esos resultados.

## D.1 Matriz de trazabilidad

La Tabla D1 se lee de izquierda a derecha: de dónde viene cada criterio, cómo lo aplica Relevo y qué pasó en la prueba.

**Tabla D1**

*Criterios, evidencia, aplicación y prueba*

| Criterio | Evidencia | Aplicación en Relevo | Resultado de la prueba |
| --- | --- | --- | --- |
| **1. La persona elige qué quiere hacer** | Lukoff et al. (2018); Meier y Reinecke (2021). En las entrevistas, las personas 2 y 3 reconocieron otra cosa que querían hacer y siguieron en el teléfono, mientras las personas 6, 7 y 8 vivieron su sesión como el descanso que buscaban. | La persona elige o escribe su actividad; la app no la deduce del uso. | Cada persona eligió las suyas: estudiar, ordenar su pieza, dibujar y tocar guitarra. |
| **2. Cada actividad empieza con un paso concreto** | Gollwitzer y Sheeran (2006). La Persona 2 asoció una tarde bien aprovechada con tener sus materiales a mano (pregunta 10), y en la encuesta 42 de 43 personas nombraron un primer paso. | Dos preguntas al preparar: “¿Cómo empiezas la actividad?” y “¿En qué lugar empieza?”. | En las 21 respuestas, la persona recordó cómo empezar. |
| **3. La persona decide cuándo suena** | Google (2026b): Android permite consultar el uso de cada app, con permiso. En la encuesta, 18 de 53 valoraron el teléfono para aprender o resolver algo. | Suena cuando las apps que la persona eligió suman el tiempo que ella fijó, y lo cambia en un toque. | Cada persona fijó su límite, de 15 a 45 minutos, y una bajó el suyo de 45 a 35. |
| **4. La persona decide qué hacer cuando suena** | Grüning et al. (2023); Silverman y Barasch (2023). | La señal no bloquea nada. Empezar, dejarlo para después o cambiar de idea pesan lo mismo, sin rachas ni premios. | Se usaron las tres respuestas: empezaron en 10 de 21, lo dejaron para después en 9 y cambiaron de idea en 2. |
| **5. El sistema interviene solo cuando hace falta** | Tonietto et al. (2021). En las entrevistas, las personas 6 y 7 valoraron una videollamada y un pódcast. | Sin un relevo preparado, Relevo no suena; la activación automática es opcional y viene apagada. | Las personas usaron Relevo a su gusto, cuando quisieron, y activaron 31 relevos en dos semanas. |
| **6. Prepararlo toma poco esfuerzo** | Chiu y Gilbert (2024). En la encuesta, prepararlo fue uno de los motivos más citados para descartarlo: 7 de 53. | Pocas preguntas de un toque, y “Preparar de nuevo” repite el último relevo. | Siete de los 31 relevos se editaron o eliminaron antes de sonar, con la edición que se sumó el 9 de octubre a pedido de una persona. |
| **7. Lo que la persona escribe es privado** | En la encuesta, 12 de 53 aceptarían solo un registro en su teléfono, o ninguno. | Los datos van con un código y se borran desde la app; la notificación de la pantalla bloqueada no muestra la actividad. | Los datos de las tres personas se guardaron con su código. |
| **8. El objeto suma algo que el teléfono no da** | O’Rear y Radvansky (2019). | El Tag suena junto al primer paso; del 21 de octubre al 8 de noviembre, la señal llegó solo al teléfono, para comparar. | El Tag sonó en 23 de 24 ciclos, y el único que no sonó ocurrió fuera de casa, lejos del Tag. En 19 de 21 respuestas, la persona supo qué quería hacer antes de mirar la pantalla. Con el teléfono recordaron igual, pero notaron el aviso tarde o no lo notaron en 10 de 21 respuestas. |

*Nota.* Elaboración propia. Criterios y evidencia, capítulo 9 de la memoria; aplicación, capítulo 11; resultados de la prueba, capítulo 13.

## D.2 Cambios en la app

La prueba y la revisión con los profesores del 28 de octubre de 2026 dejaron una lista de cambios, que el capítulo 13 de la memoria reúne con su estado. Los técnicos se corrigieron durante la prueba. Nueve de uso llegaron con el rediseño de la app, entre el 5 y el 9 de noviembre, al cierre de la prueba. La Tabla D2 muestra siete de ellos, cada uno con el criterio al que responde.

<!-- tabla entera -->

**Tabla D2**

*Hallazgos de la prueba y cambios en la app*

| Hallazgo de la prueba | Criterio | Solución en la app |
| --- | --- | --- |
| Fuera de casa, el Tag no sonó. | 8 | Busca el Tag un minuto y medio antes del final; si no responde, lo avisa y suena en el teléfono. |
| Sin el objeto, no hay cómo empezar. | 8 | “¿No tienes un Tag?” ofrece dónde conseguirlo y, mientras tanto, la notificación del teléfono. |
| El pitido sonó como una alarma. | 8 | Volumen suave, medio o fuerte para el teléfono y el dispositivo de audio. |
| La primera vez es larga: tiene once pantallas. | 6 | La primera vez se reduce a tres pantallas y un primer relevo guiado; el perfil se ofrece después. |
| Un límite de 45 minutos resultó largo. | 3 | Un límite breve al empezar, de 15 minutos, y una pregunta en Inicio, después de tres señales, sobre si el tiempo quedó bien. |
| De noche, la señal se oye desde la cama y no lleva a levantarse. | 5 | Horas sin sonar: en el horario que define la persona, Relevo no cuenta, no suena y no se activa solo. |
| En 9 de 21 respuestas con el Tag se eligió “La dejé para después”. | 4 | Al elegir esa respuesta, la app pregunta si la persona deja la actividad lista; si dice que sí, Inicio la ofrece con “Activar ahora”. |

*Nota.* Elaboración propia a partir del capítulo 13 de la memoria. Los cambios llegaron con el rediseño de la app, entre el 5 y el 9 de noviembre de 2026, al cierre de la prueba en los hogares, que terminó el 8 de noviembre. Siguen en la versión más reciente de la app.

## Registro de cambios (disclaimer)

### 2026-12-02 — Base de “La dejé para después”

- **Qué cambió:** la fila dice “en 9 de 21 respuestas con el Tag”, como la Tabla 4 de la memoria, y aclara qué deja lista la app.
- **Cómo estaba antes:** decía “en 9 de 21 señales”, y “la deja lista” no dejaba claro si se refería a la respuesta o a la actividad.
- **Por qué:** la base son las respuestas con el Tag, no las señales: el Tag sonó 23 veces.

### 2026-12-02 — Fechas y criterio de la Tabla D2

- **Qué cambió:** los cambios de uso llegaron con el rediseño, entre el 5 y el 9 de noviembre, al cierre de la prueba, que terminó el 8; “El pitido sonó como una alarma” responde al criterio 8; la Tabla D2 no se corta entre páginas.
- **Cómo estaba antes:** decía que los cambios llegaron después de la prueba, con un rediseño del 9 de noviembre, y la fila del pitido apuntaba al criterio 7, que trata de la privacidad.
- **Por qué:** el autor pidió corregir las fechas y revisar si el criterio tenía sentido; el pitido es del Tag, que es el criterio 8.

### 2026-12-02 — Revisión final antes de la entrega

- **Qué cambió:** se corrigieron erratas, remisiones y comillas; "s. f.", "et al." y las cifras con unidad llevan espacio de no separación.
- **Cómo estaba antes:** había remisiones incompletas o sin la figura citada, un signo de pregunta sin cerrar y cortes de línea dentro de "s. f." o "96 px".
- **Por qué:** la última revisión de cada página del PDF de entrega.

### 2026-12-02 — Las referencias pasan a la memoria

- **Qué cambió:** sale la lista «Referencias» de este anexo; sus obras están en las Referencias de la memoria; además, la cita de Google de 2026 pasa a «Google (2026b)», como en la lista de la memoria.
- **Cómo estaba antes:** el anexo tenía su propia lista de referencias.
- **Por qué:** APA 7 pide una sola lista para el documento y sus apéndices, y el autor pidió dejar los anexos sin listas propias.

### 2026-12-01 — Preguntas de la app vigente

- **Qué cambió:** el criterio 2 cita las dos preguntas como están en la app 4.8.2.
- **Cómo estaba antes:** decía “¿Cómo empiezas?” y “¿Dónde empiezas?”, de una versión anterior.
- **Por qué:** la memoria cita los textos de la app vigente.

### 2026-11-25 — Comillas

- **Qué cambió:** las comillas angulares pasan a “ ”.
- **Cómo estaba antes:** el anexo usaba comillas angulares.
- **Por qué:** el autor pidió evitarlas en la memoria y sus anexos.

### 2026-11-18 — Texto del PDF de anexos del Pase

- **Qué cambió:** el texto pasó a ser el del PDF de anexos del Pase: cambiaron 6 de sus 35 párrafos y filas de tabla. El texto se copió tal como está en el PDF, con sus erratas; los errores y las mejoras están en la [tarea 15 de Por hacer](../../00_gobernanza/por-hacer.md#15-errores-y-mejoras-de-la-memoria-y-los-anexos-del-pase).
- **Cómo estaba antes:** este Markdown tenía la versión del 10 de noviembre; el texto siguió cambiando fuera del repositorio hasta el PDF del Pase, que entregó el autor el 18 de noviembre.
- **Por qué:** el autor pidió que el repositorio coincida con la memoria y los anexos en PDF del Pase, con sus errores.

### 2026-11-10 — Etapa con el teléfono

- **Qué cambió:** el criterio 8 dice que la señal llegó solo al teléfono del 21 de octubre al 8 de noviembre.
- **Cómo estaba antes:** decía «la tercera semana».
- **Por qué:** los datos finales muestran que esa etapa duró hasta el 8 de noviembre.

### 2026-11-10 — Tabla 5 y versión 4.7.2

- **Qué cambió:** el texto y la nota citan la Tabla 5 de la memoria, y la nota, las versiones hasta la 4.7.2.
- **Cómo estaba antes:** citaba la Tabla 4, que ahora es la de resultados por persona, y las versiones hasta la 4.6.3.
- **Por qué:** la memoria sumó una tabla con los resultados finales de la prueba.

### 2026-11-09 — Referencias en APA 7

- **Qué cambió:** la cita y la referencia de la página de UsageStatsManager dicen «Google (2026)».
- **Cómo estaba antes:** decían «2026b», aunque este anexo cita una sola obra de Google de 2026.
- **Por qué:** en APA 7 la letra solo distingue obras del mismo autor y año dentro de una misma lista (D-173).

### 2026-11-09 — Títulos formales

- **Qué cambió:** los títulos de la sección D.2, de la Tabla D2 y de las columnas son formales.
- **Cómo estaba antes:** decían «Lo que la app ya cambió» o «Cómo lo aplica Relevo».
- **Por qué:** el autor pidió títulos formales: sin artículo al comienzo ni segunda persona (D-172).

### 2026-11-08 — Correcciones del autor

- **Qué cambió:** las personas entrevistadas se nombran Persona 2, Persona 3…; la pregunta, por su número; sin la rama de la app y con menos «elegido».
- **Cómo estaba antes:** nombraba a P2, P3, P6, P7 y P8, la pregunta Q10 y la rama android-4.4.
- **Por qué:** el autor revisó los anexos y pidió un texto sin códigos ni menciones al repositorio, con palabras claras y la declaración de IA corregida (D-170).

### 2026-11-08 — Anexo recopilado y listo para Word

- **Qué cambió:** los criterios toman los nombres y la evidencia del capítulo 9 de la memoria v6; la última columna dice solo lo que mostró la prueba. Se suma la Tabla D2, con lo que la versión 4.4 de la app ya resolvió de la Tabla 4 de la memoria. La evidencia del criterio 3 es Google (2026b), como en la memoria. Desde ahora este archivo es la fuente del anexo.
- **Cómo estaba antes:** usaba los nombres de la memoria v5, citaba Google (2026c) y Radtke et al. (2022) y mezclaba en una columna lo observado con lo que seguía; dos datos de esa columna, la activación a mano de los 31 relevos y el departamento compartido, no están en la memoria v6.
- **Por qué:** el autor pidió revisar todos los anexos y dejarlos listos para Word: directos, sin sobreexplicar, con su forma de escribir y con lo más relevante (D-168).

### 2026-10-24 — Creación

- **Qué cambió:** el anexo se arma desde sus documentos fuente, con el resto de los anexos A–I de la memoria v5.
- **Cómo estaba antes:** la carpeta de anexos solo tenía un README de la v4, con cinco anexos y sin su contenido.
- **Por qué:** el autor pidió elegir un pendiente de prioridad alta y terminarlo; la memoria v5 remite a nueve anexos que no estaban armados.
