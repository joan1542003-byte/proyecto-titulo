# Registro de pedidos del autor a la IA

**Propósito:** dejar una auditoría de cómo el autor dirige el trabajo con IA en Relevo: qué pidió, de qué tipo fue cada pedido, qué se obtuvo y qué decidió. Cada fila resume un pedido y enlaza su resultado. Las citas textuales, cuando existen, están en la [trazabilidad del uso de IA](trazabilidad-uso-ia-2026-09-23.md); el resumen de los días 26 a 28 de septiembre está en la [bitácora](bitacora-trabajo-con-ia-2026-09-26-28.md).

**Herramienta:** Claude Code, con el modelo Claude Opus 5.5, salvo que se indique otra.

**Regla:** desde el 29 de septiembre de 2026, cada pedido, cambio u orden del autor se registra aquí el mismo día, antes de cerrar el trabajo.

## Tipos de pedido

- **Encargo:** producir algo nuevo (una versión de la app, un documento, una pieza visual).
- **Corrección:** cambiar algo ya hecho a partir de la revisión del autor.
- **Consulta:** pedir una opinión, una explicación o una orientación.
- **Decisión:** el autor elige entre opciones que la IA le presentó.

## Pedidos

| Fecha | Tipo | Pedido del autor | Resultado | Decisión |
| --- | --- | --- | --- | --- |
| 23 sep. | Encargo | Revisar el repositorio, desarrollar por escrito las anotaciones del día y tomar `proyecto-titulo` como única fuente de contexto. | [Síntesis de anotaciones](../02_investigacion/sintesis-anotaciones-2026-09-23.md), [ficha de privacidad](../07_validacion/privacidad-prototipo-android-2026-09-23.md) y trazabilidad | — |
| 23 sep. | Encargo | Aplicar a la app el feedback docente del día: reconocer lo que la persona hace, sin rachas y sin generar culpa. | Android 2.5 | — |
| 25–26 sep. | Encargo y corrección | Quitar la opción de agendar una entrevista y elevar el diseño al nivel de las mejores apps, según las nuevas directrices del repositorio. Tras ver una primera versión, recuperar las fotografías, la personalización y las pantallas que faltaban, y cuidar interacciones y animaciones. | [Android 2.8](../06_desarrollo_y_factibilidad/app-android/version-2.8-rediseno-perfil-y-ruta-2026-09-26.md) | D-082 |
| 27 sep. | Encargo | Llevar la app al estilo de iOS 26: pantalla completa, transparencias y desenfoques sutiles sin brillo, bordes redondeados, emoji 3D de Google en el perfil, sin repetir avisos de privacidad y sin sobreexplicar. | [Android 2.9](../06_desarrollo_y_factibilidad/app-android/version-2.9-vidrio-y-emoji-2026-09-27.md) | D-083 |
| 27 sep. | Corrección | Aclarar los textos confusos, cambiar la tipografía de «Estás aquí», no usar mayúsculas sostenidas, hacer obligatoria la participación, reducir el desenfoque, adaptar el color del texto a cada foto, sumar emoji y hacer más claras «Tu ruta» y «Tus actividades». | [Android 2.10](../06_desarrollo_y_factibilidad/app-android/version-2.10-participacion-y-claridad-2026-09-27.md) | D-084 |
| 27 sep. | Encargo | Desarrollar en Figma el sistema de marca de la nueva app, con vidrio líquido, iconos, emoji y tratamiento de imagen. | [Sistema de marca 2.0](../10_recursos_visuales/22_sistema-de-marca-2.0-figma-2026-09-27.md) | D-085, pendiente de aprobación |
| 27 sep. | Encargo | Leer las anotaciones dejadas en cada diapositiva de Figma y actualizar el texto de la presentación del 30 de septiembre. | [Guion v2](guion-presentacion-correccion-cruzada-2026-09-30.md) | — |
| 27 sep. | Encargo | Grabar un GIF de la app en funcionamiento para la presentación. | [GIF de la app 2.10](../06_desarrollo_y_factibilidad/app-android/capturas/como-funciona-2.10/README.md) | — |
| 28 sep. | Encargo | Crear un video de animación de 15 segundos, en español, que explique qué es Relevo con calidad profesional. | [Video](../10_recursos_visuales/marca-2.0/video/README.md), versión de 15 s | — |
| 28 sep. | Corrección | Extender el video a 30 segundos y quitar los textos que no aportan, como «Proyecto de título». | Video de 30 s | — |
| 28 sep. | Encargo | Revisar todo lo hecho, subirlo a GitHub y documentar decisiones, uso de la IA y cambios. | [Bitácora del trabajo con IA](bitacora-trabajo-con-ia-2026-09-26-28.md) | — |
| 28 sep. | Consulta | Pedir una evaluación franca del estado del proyecto y de sus posibilidades de titulación. | Respuesta en la conversación: riesgos en la evidencia con personas, el objeto físico y el calendario | — |
| 28 sep. | Consulta | Preguntar cómo ampliar el testeo con un solo parlante y poco presupuesto, cuándo empezar, con cuántas personas, a quién reclutar y si tres personas bastan. | Orientación en la conversación: parlantes propios de los participantes, tres a seis personas con órdenes equilibrados y el perfil del usuario principal | D-081 sigue sin actualizar |
| 28 sep. | Encargo | Revisar la app y dejarla lista para el primer testeo: mantener el parlante y el teléfono, explicar su uso la primera vez, incluir el video en vertical y guardar todos los datos en la base y en el teléfono. | [Android 2.11](../06_desarrollo_y_factibilidad/app-android/version-2.11-primer-testeo-2026-09-28.md) | D-086 |
| 28 sep. | Corrección y encargo | Simplificar la app para que no se sienta un testeo, registrar la mayor cantidad de datos, facilitar las opiniones, encender las notificaciones, usar un código más simple y el modo claro por defecto. Proponer actividades para generar sus imágenes. | [Android 2.12](../06_desarrollo_y_factibilidad/app-android/version-2.12-mas-simple-y-mas-datos-2026-09-29.md) y [actividades](../10_recursos_visuales/23_actividades-e-imagenes-2026-09-29.md) | D-087 |
| 29 sep. | Corrección y encargo | Reemplazar los intereses amplios por actividades concretas de las entrevistas, guardar el nombre, crear una guía de cada parte, revisar el audio saturado, resumir el relevo activo en Inicio y contrastar todo con la memoria. | [Android 2.13](../06_desarrollo_y_factibilidad/app-android/version-2.13-guia-intereses-y-nombre-2026-09-29.md) y [coherencia con la memoria](../08_memoria/coherencia-app-con-la-memoria-2026-09-29.md) | D-088 |
| 29 sep. | Decisión | Guardar el nombre de cada participante, después de conocer por qué no se guardaba, y preguntar Sí o No por el aviso semanal. | Tabla aparte para el nombre; aviso semanal preguntado en la guía | D-089 y D-088 |
| 29 sep. | Corrección y encargo | Reescribir las frases poco naturales, agrandar el video, rehacer la guía con contexto para que acompañe también el primer relevo, dejar la app lista para el testeo real y registrar cada pedido a la IA. | [Android 2.14](../06_desarrollo_y_factibilidad/app-android/version-2.14-guia-y-primer-relevo-2026-09-29.md) y este registro | D-090 |
| 29 sep. | Consulta | Revisar el encargo escrito para diseñar en Figma las diapositivas de la corrección cruzada, antes de ejecutarlo. | Revisión en la conversación: los datos teóricos coinciden con la memoria; la diapositiva 10 describe la app 2.6 y la 11 una prueba con seis personas, lo que choca con D-081; el conector de Figma necesita volver a autorizarse | — |
| 29 sep. | Encargo | Diseñar en Figma las diapositivas de la corrección cruzada según el encargo, con dos variantes por diapositiva, conservando la 2, 3 y 4 y usando los datos más recientes. | 18 diapositivas nuevas en las secciones «Variantes A» y «Variantes B» de la presentación, con notas del orador; la 10 muestra la app 2.14 y la 11, la prueba con una persona (D-081) | — |
| 29 sep. | Corrección | Rehacer las diapositivas con el estilo de diseño del autor, usar la hipótesis literal de la memoria y ordenar mejor la información, con textos más claros y concisos y sin elementos innecesarios. | Las 18 diapositivas rehechas con fondo blanco, Inter y el subrayado azul del autor; pregunta, hipótesis y objetivo general copiados de la memoria v4; se quitaron ilustraciones, tarjetas y pies sobrantes | — |
| 29 sep. | Consulta y encargo | Replantear la hipótesis, porque es compleja y difícil de entender: debe expresar aquello en que se basa la app, no su resultado. Estudiar la documentación, proponer opciones y, una vez elegida, actualizarla en todo el proyecto. | Tres opciones de hipótesis fundamentadas en el marco teórico y comprobables con el protocolo 02 | — |
| 29 sep. | Decisión | Adoptar la hipótesis de dos frases: la premisa (no se recuerda a tiempo) y lo que se pone a prueba (un aviso en el lugar donde empieza la actividad), y actualizarla en todo el proyecto. | Hipótesis cambiada en la memoria, el protocolo 02, los flujos, la guía de comunicación, el guion y las diapositivas 8A y 8B | D-091 |
| 29 sep. | Corrección | Señalar que la versión adoptada no es una hipótesis y pedir que se revisen las anteriores del proyecto. | Revisión de las hipótesis anteriores, todas con forma «si…, entonces…», y tres formulaciones nuevas con esa forma | — |
| 29 sep. | Decisión | Adoptar la hipótesis «Si durante una sesión en el teléfono suena una señal junto al primer paso…, entonces recordará esa actividad a tiempo para decidir si empezarla, mejor que con una notificación en el teléfono». | Hipótesis reemplazada en la memoria, el protocolo 02, los flujos, la guía de comunicación, el guion y las diapositivas 8A y 8B | D-091, corregida |
| 29 sep. | Consulta y decisión | Revisar las hipótesis de las presentaciones del examen de julio y los encargos del seminario que explican cómo debe ser una hipótesis. Elegir entre tres formulaciones que cumplen esas reglas. | Reglas de la cátedra reunidas (afirmativa, «si se diseña…, entonces…, porque…», un efecto con comparación, sin «podría»); hipótesis final actualizada en todo el proyecto | D-091, versión final |
| 29 sep. | Corrección | Simplificar la hipótesis para que cualquier persona la entienda, manteniendo «phygital» y los requisitos del seminario, sin explicar de más. | Hipótesis reescrita con palabras de uso diario en la memoria, el protocolo 02, los flujos, la guía, el guion y las diapositivas 8A y 8B | D-091 |
| 29 sep. | Consulta, corrección y decisión | Pedir que se le corrija si la hipótesis explica de más, compararla con las de sus compañeros usando el feedback del pase y del examen de julio, y que responda a lo teórico y no a lo que hace el proyecto, porque el sistema phygital se basa en la hipótesis. | Comparación con seis hipótesis y su evaluación: la de Relevo narraba el funcionamiento del producto. El autor eligió una versión teórica de 38 palabras, actualizada en todo el proyecto | D-091 |
| 29 sep. | Corrección y decisión | Mejorar la redacción de la hipótesis y elegir entre opciones. | Cuatro redacciones con distinto tono; el autor eligió la fluida («vincula… lo recordará a tiempo… se lo trae de vuelta»), actualizada en todo el proyecto | D-091 |
| 29 sep. | Corrección y decisión | Señalar que «el lugar donde empieza» no dice qué empieza y que «se lo trae de vuelta» suena informal, y preguntar si el «porque» es necesario. | Explicación: la cátedra pide el mecanismo, dentro de la hipótesis o justo después. El autor eligió mantenerlo en registro formal: «…con el lugar donde esa actividad comienza… porque el entorno actúa como señal de recuerdo fuera de la pantalla» | D-091 |
| 29 sep. | Consulta | Pedir una opinión franca sobre la hipótesis, en particular si el «porque» suena a la defensiva. | Opinión en la conversación: el «porque» se define contra la pantalla, cambia «lugar» por «entorno» y casi repite la condición. Se propuso un mecanismo teórico en forma de principio, pendiente de aprobación | — |
| 29 sep. | Consulta | Preguntar si el marco teórico exige que la señal esté en un lugar, por qué no podría funcionar solo en la app o en ambos, y revisar el marco y los referentes antes de decidir. | Revisión en la conversación de los capítulos 5 a 9 de la memoria: el marco respalda con firmeza recordar a tiempo mediante una señal, con menos fuerza el lugar, y no respalda que lo físico supere a lo digital; eso es lo que compara el protocolo 02 | — |
| 29 sep. | Consulta | Pedir una recomendación sobre la dirección: el autor considera que la hipótesis funciona y que la memoria puede quedar como está mientras el marco teórico siga justificando el objeto físico. | Recomendación en la conversación: adoptar la hipótesis con el «porque» de la memoria prospectiva y reforzar el capítulo 6 con el marco multiproceso de McDaniel y Einstein (2000), fuente ya citada, que explica por qué una señal saliente y asociada a la acción sirve cuando la persona está absorta | Aprobada: D-091 |
| 29 sep. | Encargo | Aplicar la hipótesis y el marco multiproceso, leer la memoria completa, revisar que las citas estén en APA 7 en español y dejarla sin errores. | Memoria actualizada: marco multiproceso en el capítulo 6 y el glosario, hipótesis final en el capítulo 10, estado del prototipo 2.14 en el capítulo 11 y la Tabla 5, prueba con una persona y texto de notificación en el capítulo 13, «&» reemplazado por «y» y «Artículo» en los números de artículo. Se actualizaron el protocolo 02, D-091, la guía, el guion, los flujos, la coherencia con la memoria y las diapositivas 8A y 8B | D-091 |
| 29 sep. | Encargo | Crear en Figma un archivo nuevo con la presentación más completa posible, no solo texto (por ejemplo, un diagrama de Venn para el marco teórico), tomando ideas de las presentaciones de otros estudiantes; y usar la encuesta a usuarios en la memoria. | Presentación nueva de 18 diapositivas con el estilo del autor: árbol de problemas, Venn del marco teórico, diagrama del marco multiproceso, gráficos de la encuesta, mapa de referentes, criterios, hipótesis y objetivos, sistema, capturas de la app, línea de la prueba, carta Gantt y referencias, con notas del orador. Encuesta analizada e incorporada a la memoria | D-092 |
| 29 sep. | Decisión | Confirmar que las 53 respuestas de la encuesta son reales pero editadas, y que el formulario informaba el uso académico anónimo. | La encuesta se usa con recuentos y categorías, sin citas; su origen y límites quedan declarados | D-092 |
| 29 sep. | Corrección | Simplificar la presentación para 5 minutos, al nivel de una keynote de Apple: menos explicación, resultados y su significado en vez de métodos, un poco más de detalle de cada ámbito teórico, un glosario, capturas que muestren la app y no la prueba, y menos peso en la prueba. Se adjuntaron tres presentaciones de compañeros como referencia. | Presentación reorganizada en 14 diapositivas principales con una idea por diapositiva: escena, resultados con su significado, problema, Venn, una diapositiva por ámbito teórico, glosario, hipótesis y objetivos breves, Relevo en tres pasos, capturas del producto, siguiente paso y cierre. Las 12 diapositivas de detalle quedaron en una sección de respaldo que se omite al presentar | — |
| 29 sep. | Consulta | Preguntar si existe en Chile algo barato que Relevo pueda hacer sonar, y si su reloj Huawei Watch Fit 5 podría sonar como Relevo necesita. | Respuesta en la conversación: un llavero antipérdida iTag (unos CLP 7.000) usa el servicio Bluetooth estándar de alerta inmediata y la app podría hacerlo sonar y detenerlo; una placa ESP32 con zumbador permite elegir sonido y duración, pero hay que armarla. El reloj solo vibra con las notificaciones de otras apps; hacerlo sonar exige el SDK Wear Engine de Huawei y, además, está en la muñeca y no en el lugar donde empieza la actividad | Pendiente del autor |
| 29 sep. | Consulta | Aclarar que interesa la forma del reloj, ya fabricada, como objeto situado; preguntar cuánto tarda y cuánto cuesta el programa de Huawei y cómo probar una app en el reloj; pedir un iTag que con seguridad suene desde Relevo, incluso con ingeniería inversa de la app oficial. | Respuesta en la conversación: la cuenta de Huawei es gratis, con verificación de 1 a 2 días hábiles; Wear Engine requiere aprobación, normalmente de 1 a 2 semanas; se prueba con modo desarrollador, un certificado de depuración y el registro del reloj. No se pudo confirmar que una app de terceros use su altavoz. Se propuso probar antes, sin Huawei, enviar el tono como audio de llamada al reloj. El iTag clásico usa el servicio Bluetooth estándar de alerta inmediata, así que no requiere ingeniería inversa; se verifica en minutos con nRF Connect antes de programarlo | Pendiente del autor |
| 29 sep. | Encargo | Integrar a Relevo el sonido como llamada para usar el reloj como objeto, y comprobar cómo la app oficial hace sonar el iTag, incluso descargando y revisando su APK. | [Android 2.15](../06_desarrollo_y_factibilidad/app-android/version-2.15-reloj-como-llamada-2026-09-29.md) con la salida experimental «El reloj», compilada y con 62 pruebas unitarias, sin probar con el reloj; Supabase acepta `watch`. El iTag se verificó en el código de una app Android de código abierto publicada en Google Play, sin descargar el APK oficial de un sitio espejo ([objetos que suenan](../06_desarrollo_y_factibilidad/objetos-que-suenan-2026-09-29.md)) | D-093 |
| 29 sep. | Consulta | Pedir qué iTag comprar para tener la seguridad de que Relevo podrá hacerlo sonar. | Recomendación en la conversación: el iTag clásico con forma de gota que usa la app iSearching (Tienda8, modelo OEM-AP008P, CLP 6.990; alternativa: Netexpertos, CLP 4.990, con retiro en Providencia). Se puede verificar al recibirlo con la app de código abierto iTag.One de Google Play, que usa la misma instrucción que usaría Relevo | Pendiente del autor |
| 29 sep. | Corrección | Revisar las notas y los textos que el autor dejó en la presentación de Figma y corregirlos; recuperar el mapa comparativo de las apps del mercado frente a Relevo. | Textos reescritos en el ámbito 2, el ámbito 3 («metido en el teléfono» en vez de «absorto»), el glosario (con fuentes teóricas), los objetivos, los pasos de Relevo y las preguntas a la comisión, ahora sobre puntos débiles. «Siguiente paso» muestra qué se registra en la prueba y para qué sirve. El mapa de referentes vuelve al flujo principal, que queda en 15 diapositivas | — |
| 29 sep. | Corrección | Agregar al diagrama de Venn de los tres ámbitos las intersecciones que faltaban. | Intersecciones de vuelta: «Seguir sin decidir» (experiencia y arquitecturas), «Recordar tarde» (experiencia y memoria), «Una señal fuera de la pantalla» (arquitecturas y memoria) y Relevo al centro, con notas del orador que explican cada una | — |
| 29 sep. | Corrección y decisión | Cuestionar si los títulos del Venn eran los reales y pedir contrastarlos con la memoria y con presentaciones anteriores. | Se comprobó que eran versiones acortadas. El autor eligió los títulos exactos del capítulo 6 de la memoria para los círculos y las diapositivas de cada ámbito, y las intersecciones de su examen de julio tal cual: «Interfaz que interrumpe el propósito», «Lo físico como apoyo a la reflexión» y «El dispositivo también ocupa atención» | — |
| 29 sep. | Corrección y decisión | Pedir títulos más fáciles de entender para los ámbitos, en especial «Mediación material de información personal» y «Experiencia subjetiva del ocio digital», recordando que la comisión dijo que se podían cambiar. | Se encontró el respaldo en el feedback del examen de julio. El autor eligió nombres cortos para los tres ámbitos: «La experiencia del ocio digital», «El diseño de la atención» y «Recordar con objetos y lugares», aplicados en la memoria, los documentos que los enlazan y la presentación | D-094 |
| 29 sep. | Encargo | Subir todo a GitHub, documentar el estado del proyecto y explicar cómo se hizo la presentación. | [Estado y proceso de la presentación](../10_recursos_visuales/24_presentacion-correccion-cruzada-2026-09-30.md) con las 15 diapositivas exportadas; [bitácora del 29 de septiembre](bitacora-trabajo-con-ia-2026-09-29.md); estado actualizado en el README y en el traspaso | — |
| 29 sep. | Encargo | Enviar el trabajo a `main`. | `main` avanzó hasta el último commit de `android-2.7`, sin conflictos; ambas ramas quedan iguales en GitHub | — |
| 29 sep. | Encargo | Adjuntar el GIF de la app hecho antes. | Se envió el [GIF «Cómo funciona»](../06_desarrollo_y_factibilidad/app-android/capturas/como-funciona-2.10/relevo-como-funciona.gif) de la app 2.10 | — |
| 29 sep. | Corrección | Reescribir la diapositiva «Siguiente paso», que no le convence: mostrar lo que sigue en las próximas semanas y meses, bien explicado y con sentido. | Diapositiva 14, «Probar antes de decidir.»: cuatro etapas (preparar, probar, decidir y defender) con las fechas del plan de cierre, qué se hace y para qué. La versión anterior quedó en el respaldo como R10 | — |
| 29 sep. | Corrección | Ordenar y desglosar mejor la diapositiva 14 con el formato de la carta Gantt del respaldo, que el autor hizo visible como referencia. | Diapositiva 14 rehecha como carta Gantt desde hoy hasta el examen: 13 tareas con sus fechas, agrupadas en preparar, probar, decidir y defender, con el para qué de cada etapa. La carta Gantt de referencia volvió a omitirse al presentar | — |
| 30 sep. | Corrección | Cambiar los textos de la carta Gantt: «Probar» es en realidad el testeo de 21 días con el usuario; mostrar qué más se hará en ese tiempo y los detalles de cada tarea, no solo el hecho; «Lugar y objeto decididos» no dice nada. | Título «Primero el testeo, después el diseño final.»; etapas «Preparación», «Testeo de 21 días», «Análisis» y «Entrega y examen»; una línea de detalle por tarea; seguimiento y objeto en paralelo al testeo; semana de Pruebas Solemnes marcada; hito «Diseño final: qué objeto suena y dónde se deja» | — |
| 30 sep. | Información y corrección | Informar que esta semana compra los materiales del testeo. Pedir los textos en tercera persona («el usuario elige…»), cambiar «pruebo el reloj y el llavero» por «Testeo de objeto físico; forma, materiales y costos» y quitar «reviso el consentimiento». | Diapositiva 14 con la compra de materiales (30 de septiembre al 4 de octubre), textos en tercera persona, el objeto con las palabras del autor y sin la revisión del consentimiento | — |
| 30 sep. | Consulta y encargo | Preguntar si Relevo podría activarse siempre solo al usar las apps y pedir agregarlo; pedir un panel de administración en un sitio (GitHub Pages u otro) con respuestas, usuarios activos, estadísticas en tiempo real y envío de notificaciones. | Tres preguntas antes de construir: cómo activarse solo, cómo enviar notificaciones y dónde publicar el panel | — |
| 30 sep. | Decisión | Activación automática opcional, también en el testeo; notificaciones con el Supabase del proyecto, enviadas desde su computador; panel como página privada en claude.ai. | [Android 2.16](../06_desarrollo_y_factibilidad/app-android/version-2.16-activacion-automatica-y-mensajes-2026-09-30.md) con activación automática, mensajes y consentimiento v10; tablas de mensajes en Supabase; [panel privado](../06_desarrollo_y_factibilidad/panel-admin/README.md). Probado en emulador: se activa solo, suena, llega el mensaje y se registran su llegada y su apertura | D-095 y D-096 |
| 30 sep. | Corrección y consulta | Ordenar mejor el panel y diseñarlo como la app de Relevo; preguntar si la notificación puede llegar al instante. | Panel rediseñado con los colores, la fuente, las tarjetas y las cápsulas de la app, en cuatro pestañas y con una hoja por persona. [Android 2.17](../06_desarrollo_y_factibilidad/app-android/version-2.17-mensajes-al-instante-2026-09-30.md): el mensaje llega al instante mientras Relevo cuenta o espera (0,8 s en emulador); para que llegue siempre al instante haría falta Firebase | D-096 |
| 30 sep. | Encargo y corrección | Registrar y tener almacenado todo lo de cada usuario (apps elegidas, uso y lo demás); dar mensajes predeterminados para enviarles; agregar la opción de eliminar un relevo activo, que no existía, y que la app avise qué campo falta cuando se toca «Seguir» sin completarlo. | [Android 2.18](../06_desarrollo_y_factibilidad/app-android/version-2.18-registro-completo-y-avisos-2026-09-30.md) con uso diario de las apps elegidas y tiempo total de pantalla desde 7 días antes, estado del teléfono, eliminación del relevo activo y avisos de campos faltantes; consentimiento v11. [Panel v3](../06_desarrollo_y_factibilidad/panel-admin/README.md) con 12 mensajes listos, uso y configuración de cada persona, «Para revisar» y descarga de datos. Probado en emulador, incluido el borrado de las tablas nuevas | D-097 |
| 30 sep. | Información y encargo | Informar lo que dijo la corrección cruzada: a la identidad de Relevo le falta desarrollo; se recordó el diseño de la presentación, pero no se vio en la app. Pedir elegir bien, quizás íconos propios que mezclen Material Design 3 y los de Apple, y sobre todo una identidad más notoria y fundamentada. | Diagnóstico de las dos identidades (presentación y app) y [propuesta «el subrayado»](../10_recursos_visuales/25_identidad-el-subrayado-2026-09-30.md) con lámina interactiva: logotipo con renglón, el azul de la presentación con cuatro usos, Schibsted Grotesk en todo, reglas del subrayado, 27 íconos redibujados, maquetas y fuentes | D-098, pendiente de decisión |
| 30 sep. | Información | Compartir sus referencias personales para Relevo: tres afiches de una marca llamada Otherwise (trama de puntos de colores, tarjetas de vidrio, titulares en serif, letras dispersas). | Versión 2 de la propuesta, en la misma lámina. Toma la trama (píxeles y rejilla del parlante), el paso de color de la pantalla a la casa, el vidrio y la serif en titulares, con maquetas, afiches y la foto de la app en trama. Señala que contradice D-068, D-070 y D-073 | D-098, pendiente; tres decisiones nuevas |
| 30 sep. | Decisión, consulta y encargo | Eligió sus referencias como dirección y pidió hacerla más neutra. Dijo que Instrument Serif está bien y pidió explorar serifas pensadas para pantalla. Pidió que la trama sea parte de la identidad y explorarla en los íconos, y confirmó «relevo» en minúsculas. Pidió evitar el degradado magenta y usar un color fundamentado, como un azul eléctrico. Preguntó si los íconos son propios y pidió buscar referencias parecidas en internet. | [Versión 3](../10_recursos_visuales/25_identidad-el-subrayado-2026-09-30.md): un solo azul eléctrico sobre neutros, la trama en fotos, tiempo y señal, cinco serifas comparadas (Newsreader recomendada para pantalla), íconos en trama para momentos de marca y referencias de Braun, Nothing y Klein. Respuesta: los íconos se dibujaron para Relevo | D-098, decidida en parte |
| 1 oct. | Encargo | Desarrollar, mejorar y perfeccionar el sistema gráfico (comunicación, tono, colores, variantes y lo demás) y, si se puede, pasarlo a Claude Design. | [Sistema de diseño 3.0](../10_recursos_visuales/26_sistema-de-diseno-3.0-2026-10-01.md) publicado en el tipo Design System de claude.ai: libro de marca con siete secciones (voz y tono, color y variantes, logotipo, trama, iconografía, aplicaciones y fundamentos), tokens en tema claro y oscuro, 43 componentes en React escritos desde los de la app, 124 recursos y portada. Lo que el autor no había decidido se usó como supuesto: Newsreader, una tinta y trama en íconos solo en momentos de marca | D-098, decidida en parte |
| 1 oct. | Encargo | Seguir con el desarrollo: iconografía, tipografías, diseños y «un sinfín de recursos», cada uno argumentado en la memoria o en otros principios de diseño; perfección de diseño, variedad e identidad propia; un logotipo hermoso, una selección tipográfica cuidada y libertad para no usar un solo color. | [Sistema de diseño 3.1](../10_recursos_visuales/27_sistema-de-diseno-3.1-2026-10-02.md) publicado en la misma página de Claude Design: logotipo nuevo con su renglón que hace lugar y una familia de 29 archivos con su exploración; dos voces tipográficas (la persona en Newsreader itálica); seis colores de la casa, uno por categoría de actividad, con contraste y visión del color medidos; 33 íconos nuevos; 6 ilustraciones; 11 patrones; 24 aplicaciones (afiches, redes, láminas, portada de la memoria, objeto, tarjeta y stickers); logotipo animado con la firma sonora; 13 páginas de muestra y libro de marca en diez secciones con referencias. Se señaló que el capítulo 11 de la memoria aún describe la marca anterior. | D-099 |
| 2 oct. | Encargo | Intentar nuevamente: retomar el trabajo, que se había interrumpido. | Se retomó desde la subida de recursos y se terminó y publicó el sistema 3.1, con su copia en el repositorio. | D-099 |
| 2 oct. | Encargo | Seguir explorando: mirar de nuevo los colores y la tipografía; recomendó revisar Behance para nutrirse de referencias. | [Exploración de color y letra](../10_recursos_visuales/28_exploracion-color-y-letra-2026-10-02.md) con una [lámina interactiva](https://claude.ai/artifact/T8FY5qmRDCa7T5Mmfk5oxP): nueve referencias de Behance con lo que sirve de cada una, cuatro direcciones de color (casa apagada, cuaderno, tintas de imprenta, noche y lámpara), cinco pares de letra (entre ellos Playwrite CL, la letra ligada escolar chilena) y un combinador sobre las mismas piezas. Recomendación: cuaderno con letra de cuaderno; cuatro preguntas para decidir. | D-099 |
| 3 oct. | Corrección | Usar colores más vivos y darle más personalidad; evitar el diseño genérico de IA y no sobrediseñar: una mezcla entre minimalismo y un diseño hermoso y expresivo. | [Propuesta 3.2, «Relevo vivo»](../10_recursos_visuales/29_relevo-vivo-2026-10-03.md) con su [lámina](https://claude.ai/artifact/VyeLFYsuWgkyJ45pkfywJL): un color, una frase, un renglón. Seis colores de la casa vivos con tres usos cada uno, la frase de Relevo en grotesca gruesa y la palabra de la persona escrita a mano (Playwrite CL), catorce piezas y reglas de lo que se evita. Se señaló que quita la serif de titulares elegida el 30 de septiembre. | D-100 |
| 3 oct. | Corrección e información | Rechazó Playwrite, la letra escrita a mano de la 3.2. Compartió seis referencias para trabajar con ellas (Scribbit, bird, bloop, furion, Meristem y Wanderly) y pidió fundamentar siempre con diseñadores recientes, famosos y de buena reputación, no antiguos. | [Propuesta 3.3, «Volver a enfocar»](../10_recursos_visuales/30_volver-a-enfocar-2026-10-03.md) con su [lámina](https://claude.ai/artifact/AQn4nbdQbPAPwkX4Pzw5tn): la actividad fuera de foco en su color vivo y, nítidas, la frase de Relevo en Newsreader y las palabras de la persona en itálica sobre el renglón azul. Sin letra a mano. Fundamento en Rose Pilkington, Special Offer, Pentagram, Production Type y Bakken & Bæck. | D-101 |
| 3 oct. | Corrección | La propuesta es mejorable: no abusar de la raya ni de las serifas; la serif no es obligatoria. | Versión 2 de [«Volver a enfocar»](../10_recursos_visuales/30_volver-a-enfocar-2026-10-03.md) en el mismo enlace: titulares en Schibsted Grotesk, Newsreader itálica solo para las palabras de la persona y el renglón solo bajo esas palabras, del largo de la palabra y un poco más, como el del logotipo. | D-101 |
| 3 oct. | Corrección | Los afiches citaban textualmente palabras de usuario («Cuidar la casa y a mí») sin comunicar lo que se sabe; la serif no funciona; el marcador azul no puede estar en todas las piezas; usar colores que combinen (por ejemplo, verde neón con morado). | [Propuesta 3.4, «Las ganas estaban»](../10_recursos_visuales/31_las-ganas-estaban-2026-10-03.md): titulares con cifras de la encuesta, el principio de la señal y lo que hace Relevo; solo Schibsted Grotesk; el renglón azul solo en el logotipo y donde se escribe; seis pares de color con fotos en duotono. | D-102 |
| 3 oct. | Corrección | Está mucho mejor, pero hay que saber cuándo usar los colores y cuándo no; aprender de diseño de interfaces, diseño y color. | [Cuándo va color](../10_recursos_visuales/32_cuando-va-color-2026-10-03.md) y versión 2 de la lámina de la 3.4: tres niveles según el momento (calma, presencia y señal), cinco papeles para el color, ideas de Preparar neutras, datos y portadas en el par de la marca, y tres pares cambiados para que ningún color tenga dos significados. | D-103 |
| 3 oct. | Corrección | No usar siempre los colores ni abusar de ellos; un logotipo mejor, en una sans con carácter que le quede bien a Relevo; que los colores combinen todos entre sí (por ejemplo, el violeta con el bosque y la menta); no abusar del subrayado, ni siquiera como concepto. | [Propuesta 3.5, «El traspaso»](../10_recursos_visuales/33_el-traspaso-2026-10-03.md): la idea del testigo en vez del subrayado, logotipo en Familjen Grotesk con el gancho de la «l» tocando la «e», una familia de seis claros y cuatro profundos en que todo combina, la marca en azul y papel, y color pleno en 5 de 19 piezas. | D-104 |
| 3 oct. | Corrección y orden | El azul de Relevo no combina con los otros colores: arreglarlo. Diseñar el logotipo uno mismo. Seguir explorando los visuales generales. | Azul nuevo `#1C3891`, con la luz de los profundos y algo más de croma. Cuatro logotipos dibujados en SVG y dos jueces (eligieron «el testigo»). La exploración de los visuales se cortó por el límite de uso. Registrado en la [propuesta 3.6](../10_recursos_visuales/34_letra-con-identidad-2026-10-04.md). | D-105 |
| 4 oct. | Corrección | Los logotipos dibujados le parecen feos; explorar otras tipografías gratuitas, o con algún resquicio de licencia, más atractivas, con identidad y que no sean una sans simple. | [Propuesta 3.6, «Letra con identidad»](../10_recursos_visuales/34_letra-con-identidad-2026-10-04.md): 29 letras gratuitas de Fontshare y Google Fonts, seis en uso y tres tableros; recomendada Chubbo, con Calistoga y Fraunces Soft como alternativas; licencias explicadas. | D-105 |
| 4 oct. | Corrección y orden | Continuar y explorar más tipografías; como es un proyecto de título que no sale a la venta, se pueden usar más licencias; no usar Google Fonts, al menos para el logotipo; explorar más, con una variedad de elecciones. | [Propuesta 3.7, «Letras para relevo»](../10_recursos_visuales/35_letras-para-relevo-2026-10-04.md): 176 letras de Pangram Pangram, Fontshare, Velvetyne y Collletttivo; dieciocho finalistas en cuatro familias con su autoría y licencia; una recomendación por familia. | D-106 |
| 4 oct. | Orden y permiso | Tiene permiso para descargar lo que quiera, de las fuentes que quiera; explorar más. | Versión 2 de la [propuesta 3.7](../10_recursos_visuales/35_letras-para-relevo-2026-10-04.md): 84 archivos descargados de los enlaces de UNCUT, 88 letras nuevas (UNCUT y Open Foundry), doce finalistas nuevas y 264 letras en total. | D-106 |
| 4 oct. | Encargo | Buscar más letras de tipo display y analizar cada una: verla y ver qué conceptos de Relevo le evoca. | [Propuesta 3.8, «Letras que dicen relevo»](../10_recursos_visuales/36_letras-que-dicen-relevo-2026-10-04.md) con su [lámina](https://claude.ai/artifact/C8C9apN8tayiAoPERJ9gxZ): 61 letras nuevas de cinco fuentes, 108 miradas en grande y catorce fichas de lectura con sus conceptos (cinco para el logotipo, tres para los momentos de señal y seis para carteles). | D-107 |
| 4 oct. | Corrección | Rechazó las letras de la propuesta 3.8 por genéricas y sin carácter, estilo ni diseño, y cuestionó la elección de Struggle. Aclaró que display es una letra hecha para verse linda y lucirse en un logotipo, no para pantallas, y pidió algo hermoso. | [Propuesta 3.9, «Letras para lucirse»](../10_recursos_visuales/37_letras-para-lucirse-2026-10-04.md) con su [lámina](https://claude.ai/artifact/YAVi4rd5H4tKPPXSAnn3rp): 23 letras hermosas en cuatro familias (cursivas con vuelo, contraste alto y afilado, cálidas y con cuerpo, y decorativas), cada una en su tablero. Las pruebas de pago que piden correo esperan su permiso. | D-108 |
| 4 oct. | Corrección | Probar más sans o tipografías únicas, porque demasiadas de la 3.9 parecen serif; como es un fin universitario, usar lo que la licencia permita. | [Lámina «Sans para lucirse»](https://claude.ai/artifact/R6RcGELJZqsPppKtqGn8Ah): 128 especímenes de 32 familias de Pangram Pangram y 23 sans en tablero (únicas, anchas, en cursiva y de Fontshare). Pendiente de su elección; no se copió al repositorio. | Sin decisión |
| 4 oct. | Consulta | Buscar las mejores tipografías de los últimos dos años según diseñadores. | Respuesta en la conversación: favoritas de 2025 de Okay Type y lanzamientos de 2026 reseñados por Creative Boom, con enlaces; la lista de Typographica no apareció en las búsquedas. | — |
| 4 oct. | Encargo | Probar esas tipografías, porque las anteriores no le convencen. | Se probó «relevo» en las páginas de 19 fundiciones; seis cargan su letra (Partiche, Tuffo, Peignot Jumbo, Reel, AT Glacier y Unifora) y se armaron siete tableros en la carpeta de trabajo. Las demás piden un formulario con nombre y correo, pendiente de su permiso. | Sin decisión |
| 5 oct. | Consulta | Preguntar qué debe comprar al final para el testeo y pedir una revisión del logotipo. | Respuesta en la conversación: un parlante Bluetooth solo para quien no tenga (JBL Go 4 a CLP 24.990 en Paris, visto el 5 de octubre) y, opcional, un llavero iTag (CLP 6.990 en Tienda8), que la app todavía no hace sonar. Revisión del logotipo: el vigente del sistema 3.1 contradice tres pedidos posteriores (letra simple, subrayado y azul antiguo) y no coincide con el de la app. | — |
| 5 oct. | Encargo y compra | Quiere comprar el llavero iTag, en MercadoLibre si hay uno compatible; pide actualizar la app para que lo soporte, solo si se le asegura que funciona. | [Android 2.19](../06_desarrollo_y_factibilidad/app-android/version-2.19-llavero-itag-2026-10-05.md): salida «El llavero» con búsqueda, prueba, conexión durante la espera, botón que calla la señal y migración de Supabase; probada en emulador, sin llavero real. Tres publicaciones de MercadoLibre que indican iSearching (CLP 5.930 a 7.990). Se aseguró el protocolo, no un anuncio concreto: hay que probarlo al llegar. | D-109 |
| 5 oct. | Consulta | Pegó la publicación de un llavero de Netexpertos en MercadoLibre (modelo NEWOTAG, app iSearching, pila CR2032 incluida, 180 días de garantía) y preguntó si comprarlo. | Respuesta en la conversación: sí, porque usa iSearching y se puede hacer sonar desde el teléfono, que es lo que hace Relevo; tiene garantía y retiro en Macul. Se recordaron los pasos para probarlo al llegar. | D-109 |
| 5 oct. | Consulta | Preguntar si la publicación de MercadoLibre del iTag (MLC-2478783150) incluye pilas. | Respuesta en la conversación: según el resultado de búsqueda, incluye llavero y pila; no se pudo confirmar en la ficha porque MercadoLibre pide iniciar sesión. | D-109 |
| 5 oct. | Consulta | Preguntar qué pasa si el testeo se hace con un solo usuario y si eso basta para la entrega final. | Respuesta en la conversación: D-081 ya lo fija y el protocolo 02 lo trata como un caso que orienta el diseño, sin comparar ni generalizar; ningún documento del repositorio fija cuántas personas pide la rúbrica, así que se sugirió preguntarlo al profesor y sumar formas livianas de evidencia con 2 o 3 personas. | D-081 |
| 6 oct. | Encargo | Pedir el APK actual y el panel, rediseñado para que se vea mejor y se entienda fácil, con estadísticas y exportación. | APK 2.19 enviado. [Panel](https://claude.ai/artifact/QMsAiSqpkuivix6FJzh9uM) versión 5: Resultados por condición y por persona, Exportar a Excel, CSV y JSON, cifras explicadas y guía de lectura ([cómo funciona](../06_desarrollo_y_factibilidad/panel-admin/README.md)). | D-096 |
| 6 oct. | Corrección | En la app no imponer las condiciones A, B y C: que la persona elija, para saber a qué tiende. El flujo de navegación debe ser perfecto y fácil de entender, porque el primer testeo empieza al día siguiente. | [Android 2.20](../06_desarrollo_y_factibilidad/app-android/version-2.20-eleccion-libre-2026-10-06.md): elección libre con la pregunta «¿Dónde dejarás el parlante?», registro de A, B o C según la elección, textos neutros, consentimiento v12 y recorrido completo en emulador; panel 6 con «Qué elige». | D-110 |
| 6 oct. | Corrección | Quitar la salida que viene por defecto y corregir lo pendiente; cada actividad con un icono sobre un degradado sutil, sin fotos; una app fácil de usar y de entender, que no choque con la memoria y sin patrones oscuros. | [Android 2.21](../06_desarrollo_y_factibilidad/app-android/version-2.21-iconos-y-sin-sugerencias-2026-10-06.md): iconos con degradado, ninguna salida marcada, textos neutros, primer relevo sin superposición, «No quiero participar» y aviso semanal con opciones del mismo peso; revisión de patrones oscuros y de coherencia con la memoria. | D-111 |
| 6 oct. | Corrección y consulta | La persona elige porque sabe dónde está su primer paso: corregir las discrepancias; preguntó si es mejor comparar o dejar elegir y pidió aplicar lo óptimo; mejorar el lenguaje ambiguo o contradictorio de la app. | Recomendación: comparar, porque la hipótesis y la memoria lo piden. [Android 2.22](../06_desarrollo_y_factibilidad/app-android/version-2.22-comparar-y-lenguaje-claro-2026-10-06.md): vuelven las semanas A, B y C con el objeto donde la persona empieza; se corrige elegir el objeto en las semanas A y B; un solo verbo («suena»), sin frases que contradigan la app; consentimiento v13; panel por condiciones. | D-112 |
| 6 oct. | Corrección | Los degradados no tienen estilo: deben ser de varios colores, como sus referencias; sumar actividades como jugar videojuegos, igual de válidas; cada actividad con todo predefinido para no escribir. | [Android 2.23](../06_desarrollo_y_factibilidad/app-android/version-2.23-colores-y-opciones-listas-2026-10-07.md): degradados de tres colores, cuatro actividades nuevas del corpus con su icono y opciones de un toque para el primer paso y el lugar. | D-113 |
| 7 oct. | Consulta | Compró el llavero, lo probó con iSearching en su iPhone y funciona; borró iSearching y preguntó si puede usarlo después en un Android. | Respuesta en la conversación: sí; borrar la app no basta si el iPhone sigue conectado: hay que apagar el Bluetooth del iPhone o «Omitir este dispositivo», porque el llavero acepta una conexión a la vez. | D-109 |
| 7 oct. | Consulta | Preguntó cuánto dura la pila del llavero, qué pasa si se apaga y si la persona tiene que encenderlo seguido. | Respuesta en la conversación: pila CR2032 de 2 a 6 meses según los vendedores, con conexión permanente; el llavero queda encendido hasta que se mantiene apretado el botón o se agota la pila; si no responde al sonar, el teléfono vibra y avisa, y queda registrado como señal fallida. Se sugirió pila nueva el día 0 y probar si ese modelo se apaga solo. | D-109 |
| 7 oct. | Encargo | Un tutorial en la app para encender y apagar el llavero (modelo NEWOTAG-BL). | [Android 2.24](../06_desarrollo_y_factibilidad/app-android/version-2.24-tutorial-del-llavero-2026-10-07.md): hoja «Cómo usar el llavero» (encender, callar, apagar, saber si está encendido, pila y si no aparece), desde preparar y Perfil › Ayuda, y aviso para callarlo sin apagarlo. | D-109 |
| 7 oct. | Corrección y encargo | La guía del llavero debe ser más intuitiva y paso a paso y aparecer la primera vez que se elige; llamarlo «Tag»; es totalmente circular. En el panel, poder eliminar usuarios o datos específicos de uno y mejorar la visualidad y la navegación. | [Android 2.25](../06_desarrollo_y_factibilidad/app-android/version-2.25-tag-y-guia-paso-a-paso-2026-10-07.md): «Tag» en pantalla y guía de ocho pasos con un Tag redondo animado, que se abre sola la primera vez. [Panel](../06_desarrollo_y_factibilidad/panel-admin/README.md) versión 10: borrar un relevo, grupos de datos o a la persona completa, con confirmación; barra lateral, insignias, búsqueda, filtros y saltos en la ficha. | D-114 |
| 7 oct. | Corrección | En Resultados siguen apareciendo datos de personas que ya se eliminaron. | La causa eran cuatro relevos antiguos (22 y 23 de septiembre) de códigos sin eventos, que contaban en Resultados pero no aparecían en Personas. El [panel](../06_desarrollo_y_factibilidad/panel-admin/README.md) ahora muestra en Personas todo código con datos, para poder borrarlo, y recalcula Resultados después de borrar. No se borró ninguna fila. | D-114 |
| 7 oct. | Corrección | iSearching en el iPhone encuentra el Tag y funciona; en Android, Relevo dice encontrarlo y conectarse, pero no suena y el teléfono vibra. | El registro mostró que la conexión y la orden funcionaban, pero el Tag no pitaba. [Android 2.26](../06_desarrollo_y_factibilidad/app-android/version-2.26-el-tag-pita-2026-10-07.md): Relevo ya no apaga a ciegas el interruptor FFE2 (en algunos modelos silencia el pitido), la prueba pregunta si se escuchó y prueba otras formas, y se registra cómo es el Tag por dentro. Falta probarlo con el Tag real. | D-115 |
| 7 oct. | Corrección | Ahora sí pita, pero al usar la app no suena cuando el relevo debería sonar. Asegurar que el pitido sea constante y no uno solo. | El registro mostró que la prueba escribía 1 en FFE2 justo antes de pitar y la señal no. [Android 2.27](../06_desarrollo_y_factibilidad/app-android/version-2.27-el-tag-suena-en-la-senal-2026-10-07.md): FFE2 en 1 junto con la alerta para pitar, pitido continuo de 30 segundos con la orden repetida cada segundo, y reconexión si el Tag no confirma. Falta probarlo con el Tag real. | D-116 |
| 7 oct. | Encargo | En el panel, ver cuánto tiempo usó en cada app elegida y tener el perfil en la barra de navegación. El Tag por defecto, con su búsqueda por Bluetooth siempre a la vista: elegir el aparato y listo. Quitar lugares ambiguos como «en la pieza». Con el relevo listo, la acción principal debe ser volver, no desactivar. La app debe ir a 60 cuadros por segundo o más. | [Android 2.28](../06_desarrollo_y_factibilidad/app-android/version-2.28-tag-por-defecto-y-fluidez-2026-10-07.md): Tag por defecto con búsqueda automática, lugares concretos, «Volver al inicio» como acción principal, tiempo en cada app por relevo y una app optimizada (de 72 % a 6 % de cuadros lentos en el emulador). [Panel](../06_desarrollo_y_factibilidad/panel-admin/README.md) versión 11: tabla de tiempo en cada app y perfiles en la barra lateral. | D-117 |
| 7 oct. | Corrección y encargo | En el panel, eliminar a un participante debe pedir solo dos confirmaciones con clic. El resumen de cada persona debe mostrar sus apps, el tiempo en ellas, qué respondió en cada relevo y su flujo de uso. | [Panel](../06_desarrollo_y_factibilidad/panel-admin/README.md) versión 12: «Eliminar» en dos clics, sin escribir el código, también para borrar solo una parte. La ficha abre con un resumen y sigue con el tiempo en cada app, cada relevo con lo que respondió, el flujo de uso por día y las otras respuestas. | D-118 |
| 7 oct. | Corrección | El tiempo en las apps debe ser con relevo activo, no sin él; si no es posible, dejarlo como está. | Sí era posible, porque la app 2.28 guarda el tiempo en cada app por relevo. El [panel](../06_desarrollo_y_factibilidad/panel-admin/README.md) versión 13 muestra el tiempo en las apps solo con relevo activo en Personas, el resumen y la tabla de la ficha; el uso del día completo queda cerrado, como contexto. | D-118 |
| 7 oct. | Corrección | Al probar el Tag, el segundo intento sí suena (después de responder que no se escuchó). Que ese segundo intento sea el primero. | El registro mostró que el primer intento usaba el nivel alto, que no pitaba, y el segundo el medio, que sí. [Android 2.29](../06_desarrollo_y_factibilidad/app-android/version-2.29-nivel-medio-primero-2026-10-07.md): la prueba empieza por el nivel medio y un Tag nuevo pita con él. | D-119 |
| 8 oct. | Pregunta | Breve exploración de apps o productos que hagan lo mismo que Relevo, para no hacer algo que ya existe; y si existe algo así solo digital. | Respuesta en el chat: one sec (pausa e intención, vuelve a interrumpir tras un tiempo), Brick y Unpluq (objeto que desbloquea), ScreenZen y Tiempo de pantalla. Ninguno recuerda una actividad propia con su primer paso ni avisa desde un objeto ubicado donde empieza. Se recomendó no llamarlo «único» y hacer una revisión formal para la memoria. | — |
| 9 oct. | Corrección | Comentario sobre la app: poder editar las opciones ya elegidas antes de iniciar el relevo, para no borrarlo y crearlo de nuevo si hubo un error. | [Android 2.30](../06_desarrollo_y_factibilidad/app-android/version-2.30-editar-sin-borrar-2026-10-09.md): «Todo listo» suma la actividad y vuelve ahí tras cambiar un dato; un relevo activo se edita sin borrarlo y sigue con el tiempo contado si las apps son las mismas. | D-120 |
| 10 oct. | Encargo | Referencia visual de Behance (Dafi): extraer sus imágenes y videos y llevarlos a Relevo, como inspiración directa y no como copia. | Se revisaron sus 17 imágenes y sus videos en el navegador, sin descargarlos. [Relevo con aura](../10_recursos_visuales/38_relevo-con-aura-2026-10-10.md): seis ideas leídas de la referencia, cinco pantallas de Relevo rehechas con sus colores, letra e íconos, lo que no se toma y una propuesta para la app, pendiente de la elección del autor. | — |
| 10 oct. | Corrección | La exploración todavía es mejorable y no es del todo similar a la referencia: perfeccionar todo, en especial los efectos y los detalles pequeños; verla en blanco; no traer nada de lo que ya existe en Relevo, sino explorar visuales nuevas. | [Relevo con aura](../10_recursos_visuales/38_relevo-con-aura-2026-10-10.md), versión 2: solo en claro, letra, paleta, íconos y marca nuevos; aura dibujada en tiempo real con grano y tres estados; enfoque desde lo borroso; cielos por actividad con grano y selector de luz; seis pantallas y piezas nuevas. | — |
| 11 oct. | Encargo | Le encanta la exploración: perfeccionarla y crear presets para presentaciones. Habla mucho de luz y aura, pero el dispositivo no emite luz: darle protagonismo, como opción de personalización en la app. Hacer una herramienta para elaborar elementos con los degradados personalizados, para futuras presentaciones y la memoria. | [Relevo con aura](../10_recursos_visuales/38_relevo-con-aura-2026-10-10.md), versión 3: el aura es de la pantalla y se personaliza en Perfil › Tu aura; el Tag solo suena. [Taller de auras](../10_recursos_visuales/relevo-con-aura-2026-10-10/taller-de-auras.html): presets de presentación, auras, cielos y elementos; formatos para diapositivas y la memoria; texto en dos tonos; recetas; descarga en PNG. | D-121 |
| 11 oct. | Corrección | En el taller no aparecen los elementos que sí tenían diseño en «Relevo con aura», como el dato «3 de 5». Quiere ese tipo de piezas y poder exportarlas aparte; debe ser perfecto: una herramienta de diseño para sacar fácil cosas para sus presentaciones o ponerlas en la memoria. | [Taller de auras](../10_recursos_visuales/relevo-con-aura-2026-10-10/taller-de-auras.html), versión 2: 39 piezas editables de la exploración en seis grupos (datos, fichas y frases, tarjetas, controles, marca y siete pantallas). Cada una sale sola en PNG transparente a 1×–4×, se copia para pegar, se pone en una lámina con título para diapositivas o la memoria, o se descarga en lote en ZIP. Los fondos siguen en su propio modo. | D-121 |
| 11 oct. | Corrección y pregunta | Ni las tarjetas ni nada deben tener el efecto de girarse. Preguntó si se documentaron todos los cambios y lo hecho. | Sin giros en el [taller](../10_recursos_visuales/relevo-con-aura-2026-10-10/taller-de-auras.html) ni en la [lámina](../10_recursos_visuales/relevo-con-aura-2026-10-10/relevo-con-aura.html). Al revisar la documentación faltaban la bitácora del 8 al 11 de octubre, el estado en el README general y en el traspaso desde la app 2.24, y la decisión de la dirección visual: se completaron con la [bitácora del 8 al 11 de octubre](bitacora-trabajo-con-ia-2026-10-08-11.md) y D-121. | D-121 |
| 11 oct. | Encargo y corrección | Seguir perfeccionando la gráfica general, no el editor, sin que sea una copia uno a uno de la referencia. En la frase con íconos, cada ícono debe ir después de lo que nombra (el de tiempo después de «tiempo», el del Tag junto a «Tag»). Buscar referencias parecidas: le encanta lo que hay, pero es mejorable y debe ser nuestro. | [Relevo con aura](../10_recursos_visuales/38_relevo-con-aura-2026-10-10.md), versión 4: íconos después de lo que nombran, un color con un solo papel, la marca de los cuatro peldaños, el Tag como objeto que suena en anillos, y los tableros «El traspaso» y «Sistema». Referencias: Apple (2024), Google Gemini, Instagram (2022) y dos proyectos de Behance. El taller sigue las mismas reglas. | D-122 |
| 11 oct. | Encargo | Revisar la memoria completa leyendo todo el repositorio y crear un borrador mejorado: sin puntos débiles, con APA 7 en español sin errores en citas ni referencias y con rigor académico. | [Borrador v5 de la memoria](../08_memoria/borrador-memoria-v5-2026-10-11.md) y sus [notas](../08_memoria/notas-del-borrador-v5-2026-10-11.md): actualizado a la app 2.30 y al Tag; apartados nuevos de método, uso de IA, gestión, ética, validez y conclusiones; 78 referencias verificadas en su fuente. Quedan 24 marcadores por confirmar, las cuatro figuras y los resultados de la prueba. La v4 sigue vigente. | — |
| 11 oct. | Corrección | No clonar el repositorio: es privado para el autor; leerlo en línea y guardar solo lo creado, en su equipo. | Se borró la copia y el resto se leyó en línea. Se avisó que el repositorio figura como público en GitHub. | — |
| 11 oct. | Encargo | Subir todo a `main`, publicado con la cuenta del autor, y dejarlo documentado. | Borrador y notas en `08_memoria`, enlazados en su README; este registro actualizado. | — |
| 11 oct. | Decisión y encargo | Aprueba el borrador. Documentar los cambios, las decisiones y los errores que hubo. | [Bitácora de la revisión](bitacora-trabajo-con-ia-2026-10-11-memoria-v5.md), con etapas, decisiones, errores y pendientes; estado actualizado en el README de la memoria y en el general. | D-123 |
| 11 oct. | Encargo | Íconos nuevos en SVG, perfectos y hermosos, acordes a la app y a quienes la usan. Mandó como referencias Biceps Grotesk, Dafi y DAYO, y Obsidian UI como recurso para animar más adelante. Le importa que cada decisión de diseño, incluidos los colores, esté fundamentada: no un rojo porque «evoca» algo, sino familias de color con razones. | [Íconos y color con fundamento](../10_recursos_visuales/39_iconos-y-color-con-fundamento-2026-10-11.md): 72 íconos propios (SVG, sprite y JSON) con su construcción y sus metáforas, y la paleta 2 con un papel por color. Se funda en estudios de 31 países, en ISO 3864, en WCAG 2.2 y en medidas en OKLCH. La [lámina](https://claude.ai/artifact/NHpnEr63JXn6JqCfDotPC2) muestra todo y deja copiar o descargar cada ícono. «Relevo con aura» y el taller ya usan ambos; la app Android, todavía no. | D-124 |
| 11 oct. | Encargo | Fundamentar los colores también en Chile o Latinoamérica, si hay un estudio; pensar los colores de las actividades dentro del sistema completo (recorrido, pantallas, wireframes, colores e íconos); y un logo de Relevo fundamentado, simple y hermoso. | [Logo, colores de las actividades y recorrido](../10_recursos_visuales/40_logo-colores-y-recorrido-2026-10-11.md) y su [lámina](https://claude.ai/artifact/5FCdqi76iF52dfNoFyYoeX). No hay un estudio solo de Chile; sí una encuesta que lo incluye (UNAM, 2023) y estudios de Colombia y Ecuador. Siete familias de cielos para las actividades, con el nombre en cápsula blanca porque el texto blanco no llegaba a 4,5:1. El recorrido en 12 wireframes con notas. El logo: cuatro luces planas y Chillax Semibold, en 12 SVG. Nada de esto está en la app todavía. | D-125 y D-126 |
| 11 oct. | Encargo y decisión | Le gustó el resultado. Pidió escribir el fundamento del color bien y con rigor académico. Después, rediseñar la app completa como se veía en «Relevo con aura», pero con la línea nueva, y planificar cómo actualizarla sin que la persona pierda ni se le borre nada, conservando las pantallas y las decisiones. Le gusta el logo y pidió probar un degradado sutil en sus colores. Pidió no usar «el Tag» como concepto, sino el lugar: pensar en el fundamento y no en el resultado. | [Texto académico del color](../10_recursos_visuales/41_fundamento-del-color-texto-academico-2026-10-11.md), con una versión para el Anexo H y otra breve para el capítulo 11, aún no insertadas en la memoria. [Relevo, la app](https://claude.ai/artifact/E6nkPDDmDrDF9Gw8zNxnqM): 25 pantallas rediseñadas y el logo con degradado «Luz». La tercera luz y el lima pasan a ser el lugar. [Plan del rediseño 3.0](../06_desarrollo_y_factibilidad/app-android/plan-rediseno-3.0-2026-10-11.md): solo cambia la capa visual; se mantienen el paquete, la firma, los datos y las pantallas. No hay código cambiado. | D-127 y D-128 |
| 12 oct. | Encargo | Implementar la actualización del diseño de la app, perfecta y sin errores. Aprobó descargar Instrument Sans para la app. | [Android 3.0](../06_desarrollo_y_factibilidad/app-android/version-3.0-la-linea-nueva-2026-10-12.md): colores, letra, íconos, cielos, aura y logo nuevos, con las mismas pantallas, decisiones y datos. Instalada sobre la 2.30 en el emulador, los datos quedaron idénticos y un relevo activo siguió contando. 85 pruebas aprobadas, misma firma. No se probó en un teléfono real. | D-129 |
| 12 oct. | Corrección | El diseño de la app no se parece a lo que vio en «Relevo, la app» ni en los últimos artefactos. Pidió mejorarlo, sin errores y con un diseño perfecto. | [Android 3.1](../06_desarrollo_y_factibilidad/app-android/version-3.1-las-pantallas-de-la-lamina-2026-10-12.md): la 3.0 había cambiado colores, letra e íconos, pero conservaba la composición de la 2.30. Ahora las pantallas siguen la lámina: tarjetas sueltas con fichas de color, cápsulas sobre los cielos, el aura y el cielo a pantalla completa, la ruta en escalera y el perfil en una tarjeta. Mismas pantallas, datos y firma. 85 pruebas aprobadas; revisada en el emulador, no en un teléfono real. | D-130 |
| 12 oct. | Corrección | Sigue sin verse como en los artefactos: errores serios de diseño, malas alineaciones, sin orden, y al elegir actividades los colores se ven repetidos y mezclados. «Relevo, la app» tiene un diseño superior. | [Android 3.2](../06_desarrollo_y_factibilidad/app-android/version-3.2-igual-a-la-lamina-2026-10-12.md): cada pantalla se comparó con la lámina capturada a la escala del teléfono. Se rehicieron las piezas con sus medidas, las ideas se ordenaron por familia de color, cada actividad tiene su variante de cielo y el botón queda fijo sobre el papel. 85 pruebas aprobadas; se corrigió un cierre de «Contando» encontrado en el emulador. | D-131 |
| 12 oct. | Corrección y encargo | «Mientras todavía puedes hacerlo» suena mal y cuesta entenderlo; «Tu ruta» también suena raro. Todavía faltan detalles para que la app sea igual a «Relevo, la app». Además, pidió hacer su memoria diseñada en A3 horizontal con la v5: bien diseñada, no como un documento aburrido y con el diseño de Relevo. | Los textos y los detalles se resolvieron en la [app 3.2](../06_desarrollo_y_factibilidad/app-android/version-3.2-igual-a-la-lamina-2026-10-12.md) (D-131). La [memoria en A3](../08_memoria/memoria-a3/README.md) es un PDF de 32 páginas con el texto de la v5 sin cambios: apertura de capítulo sobre el aura, tres columnas, figuras dibujadas y capturas nuevas de la 3.2. El índice se calcula solo y se verificó contra el PDF. | D-131, D-132 |
| 13 oct. | Corrección | La memoria en A3 se lee con dificultad: el texto es muy pequeño, el diseño a veces se repite, faltan coherencia entre los tamaños y tablas mejor hechas, y al ser una memoria de diseño se puede jugar más. No puede haber viudas; sobran etiquetas como «Capítulo» y el «cuadro gigante» de cada apertura. Debe poder editarse en InDesign, Affinity o similares. | Se instaló Instrument Sans, redonda y cursiva (OFL), con permiso del autor. Se empezó un escritor de IDML, el formato que abren InDesign y Affinity, y una página de muestra se abrió bien en Affinity. El rediseño completo quedó en pausa por el pedido siguiente ([memoria en A3](../08_memoria/memoria-a3/README.md)). | D-132 |
| 13 oct. | Encargo | Subir a GitHub, a main, el panel de Relevo funcional y con datos visibles, y los cuatro últimos artefactos como algo que funcione de verdad y que otro Claude pueda leer, no como artefactos de claude.ai. Documentar todo: cómo usar el panel, los íconos, la app y el editor de presentaciones. | Las láminas y el taller funcionan solos. El panel muestra datos de ejemplo, o los reales con `node servidor.js` y un token que no entra al repositorio. La guía [HERRAMIENTAS.md](../HERRAMIENTAS.md) y la página [herramientas.html](../herramientas.html) reúnen todo. El modo con token no se probó. | D-133 |
| 13 oct. | Encargo | Revisar los cambios recientes del repositorio y los datos del testeo en curso, y actualizar el borrador de la memoria. La persona sigue en la 2.30; no se reinicia la prueba; la marca nueva está aprobada; excluir los datos del emulador. | [Borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md) actualizado: resultados parciales reales (cinco señales en tres días), aplicación 3.2, identidad aprobada con cinco referencias nuevas verificadas y capítulo 13 condensado. El ciclo del emulador del 12 de octubre se excluyó del análisis; no se borró de la base remota. | — |
| 13 oct. | Corrección y encargo | El consentimiento sí estaba revisado. Diseñar la memoria para Affinity, a partir de lo ya registrado. | [Borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md): consta la revisión del consentimiento por los profesores guía. [Generador del IDML](../08_memoria/memoria-a3/construir-idml.js): la memoria completa en A3, editable, abierta y revisada en Affinity; falta instalar Instrument Sans y exportar el PDF. | D-132 |
| 13 oct. | Corrección y encargo | Quitar repeticiones de la memoria. Redactar mejor los agradecimientos (a su familia, su mamá y su abuela), que el autor ajustará. A la memoria le falta diseño: tablas y estadísticas diseñadas, sin tablas genéricas, con lo que ya hay en el repositorio. | [Borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md): 58 repeticiones menos (19 721 palabras), agradecimientos propuestos y dos figuras de cifras. [Generador del IDML](../08_memoria/memoria-a3/construir-idml.js): tablas en fichas con iconos y cápsulas de estado, cifras en fichas con barras de color y página de agradecimientos; muestra de las piezas en PDF (retirada después). Abierto y revisado en Affinity con una letra de reemplazo; sigue sin instalarse Instrument Sans. | D-134 |
| 13 oct. | Corrección | Instalar la tipografía. Mejorar el diseño, más fiel a la versión del 12 de octubre. El texto y todo lo demás se ven muy pequeños y amontonados: debe leerse perfecto en tamaño real y en pantalla. Sin viudas. | Instrument Sans instalada en el Mac del autor (ocho estilos fijos). [Generador](../08_memoria/memoria-a3/construir-idml.js) rehecho: paneles de aura, texto de 14 pt, más aire y reparto línea por línea sin viudas; escribe el IDML y el [PDF de 53 páginas](../08_memoria/memoria-a3/memoria-relevo-a3.pdf). Comprobado en Affinity con la letra real en una muestra de páginas; falta recorrerlas todas y exportar desde ahí. | D-135 |
| 13 oct. | Encargo | Una presentación breve en PDF del estado del proyecto para revisarla con los profesores guía el 14 de octubre: puntos clave, lo que hay, lo que falta, dudas y lo que se podría modificar. Diseño simple, centrado en el contenido. El autor informa que prueba con tres personas y plantea sus dudas sobre el objeto y la prueba. | [Presentación de 6 láminas](../08_memoria/presentacion-estado-2026-10-14/relevo-estado-2026-10-14.pdf). La primera versión tenía 9 y el autor la pidió más resumida, con preguntas breves, lenguaje llano y sin las propuestas de la IA. Después pidió una versión editable: [PowerPoint](../08_memoria/presentacion-estado-2026-10-14/relevo-estado-2026-10-14.pptx). Los resultados que muestra son los de una persona: los de las otras dos no están analizados ni en la memoria. | — |
| 13 oct. | Encargo | Subir a GitHub los datos reales del testeo, con su autorización, para que Claude los lea en su Mac. | No se subieron: el repositorio es público y la regla del proyecto prohíbe datos de participantes en él. Se ofreció pasarlos por otra vía. | D-133 |
| 13 oct. | Encargo | Recibir el archivo original de los datos reales, para subirlo él mismo a su Drive y dárselo a Claude. | Se exportaron las nueve tablas a un JSON en la carpeta local `datos_sensibles/`, que Git ignora, y se le envió el archivo. No entró al repositorio. | — |
| 14 oct. | Corrección | Una participante contó que el Tag siguió pitando después de la prueba de 3 s y que, minutos después de dejar la app, sonó un tono más apagado sin parar hasta que abrió el Tag. Pidió revisar su versión (la que permite editar un relevo activo), arreglarla, leer la pila si se puede, y no usar todavía el diseño nuevo, salvo el ícono y el logo. | Su registro mostró la 2.30, una señal cortada a los 3 s y una prueba sin conexión. La causa: órdenes al Tag que fallaban sin aviso y una desconexión sin esperar. [Android 2.31](../06_desarrollo_y_factibilidad/app-android/version-2.31-el-tag-se-calla-2026-10-14.md): el Tag se calla con confirmación o con otra conexión, la señal se reconecta una vez y la pila se lee, se muestra y se registra. Tiene la interfaz de la 2.30 con el ícono y el logo nuevos. Falta probarla con el Tag real. | D-136 |
| 17 oct. | Consulta | Una persona contó que, cuando el Tag pasa mucho tiempo sin usarse y luego la app lo hace sonar (en la prueba o en un relevo), suena lento y repetido («tutututu») hasta que abre y cierra el Tag. Preguntó si es la pila o algo más, y si se arregla con una actualización de la 2.31. | Respuesta en la conversación, con el registro de la 2.31: la pila marca entre 50 % y 75 %, y los casos malos coinciden con la primera conexión después de mucho rato, cuando el Tag no confirma las órdenes y la app vuelve a conectarse. Ese corte probablemente dispara su alarma por desconexión. Se propuso una 2.32 que no corte la conexión mientras esa alarma siga encendida, y probar con una pila nueva. Pendiente de la respuesta del autor. | D-136 |
| 17 oct. | Encargo | Dijo que el Tag tiene un botón, pero que nunca lo ha encontrado ni sentido. Pidió una actualización segura que resuelva la mayoría de los problemas que hubo y que puedan aparecer. | [Android 2.32](../06_desarrollo_y_factibilidad/app-android/version-2.32-el-tag-no-se-corta-2026-10-17.md): la app nunca corta la conexión con la alarma por desconexión encendida; insiste en vez de reconectar; espera más a un Tag lento y pide una conexión rápida. La guía explica que el botón es el centro de la cara de arriba. 86 pruebas; sin Tag real. | D-137 |
| 18 oct. | Encargo | Un documento detallado que explique el backend y el frontend de Relevo, no solo como app sino como proyecto: cada parte, cómo funciona, cómo se desarrolla, cómo se hizo y en qué se fundamenta. Además, wireframes de muy baja fidelidad de las pantallas de la app. | [Relevo como sistema](../06_desarrollo_y_factibilidad/relevo-como-sistema-2026-10-18/relevo-frontend-y-backend.md): frontend (app, Tag y panel), backend (Supabase, reglas por fila, envío y servidor del panel), fundamentos teóricos, técnicos y éticos, desarrollo, verificación y cómo reproducirlo. [Lámina de wireframes](../06_desarrollo_y_factibilidad/relevo-como-sistema-2026-10-18/wireframes-relevo.html): las 39 pantallas de la 2.32, dibujadas a partir de la posición real de cada elemento en el emulador. | — |
| 19 oct. | Consulta | Revisar el estado de Relevo y del proyecto completo, leyendo en GitHub los documentos recientes: qué falta, qué se puede mejorar y qué no hay y debería haber sí o sí. | [Estado del proyecto al 19 de octubre](estado-del-proyecto-2026-10-19.md): lo que está, ocho faltantes ordenados por riesgo, mejoras, lo que no existe, estimación por rúbrica y plan hasta el Pase. Hallazgos principales: solo una persona envía datos, aunque la presentación del 14 de octubre dice tres; la prueba de 21 días nunca se inició en la app, así que no habrá escalas semanales ni preguntas de cierre; la hipótesis sigue sin contrastar, y no hay un objeto diseñado por el autor. | — |
| 19 oct. | Aclaración | Las otras dos personas sí están en la prueba: sus teléfonos no se conectaron a Supabase y sus datos se exportarán. | El [estado del proyecto](estado-del-proyecto-2026-10-19.md) cambia el punto 1: recuperar esos datos de la copia en Documentos/Relevo o con «Descargar mis datos», guardarlos solo en `datos_sensibles/`, averiguar por qué no se conectan y sumarlos al análisis. | — |
| 20 oct. | Corrección y encargo | Los wireframes de baja fidelidad están muy rotos: hacerlos bien, perfeccionarlos y entregarlos también en PNG. Después, revisar si hay pendientes y hacerlos, porque falta un mes y medio para el examen y hay que ir cerrando. | Wireframes rehechos pieza por pieza sobre una retícula común, con los textos reales de la 2.32: 39 PNG a 3× y 5 hojas por recorrido, más la [lámina](../06_desarrollo_y_factibilidad/relevo-como-sistema-2026-10-18/wireframes-relevo.html). Se retiraron los SVG automáticos. Pendientes cerrados el mismo día ([estado del proyecto](estado-del-proyecto-2026-10-19.md#avance-del-20-de-octubre)): resultados de la memoria al 16 de octubre, con las tres personas y las versiones 2.31 y 2.32; resumen vigente al día; ficha en papel para las escalas, el cierre y la entrevista; script para unir los datos de las tres vías; README de la app; y dos textos de la 3.x. | — |
| 20 oct. | Consulta | Según la carta Gantt del plan de trabajo, qué debería haber el 14, el 21 y el 28 de octubre y el 4 de noviembre. | Respuesta en la conversación: lo que planificaba la [carta Gantt](../10_recursos_visuales/presentacion-correccion-cruzada-2026-09-30/14-siguiente-paso.png) para cada fecha, contrastado con el estado real y con lo que conviene tener listo en cada una. | — |
| 20 oct. | Encargo | Escribir, de forma formal, las tareas del 14, 21 y 28 de octubre y del 4 de noviembre para su pestaña del «Plan de trabajo 2026» (planilla del taller), incluyendo lo que ya pasó. | Respuesta en la conversación: tareas por semana con el estilo de la planilla, según las fases del taller (validación con usuarios e iteración 1). La planilla no se modificó. | — |
| 20 oct. | Encargo | Respecto del Tag y la encuesta: desde hoy la participante prueba solo con la notificación del teléfono. Actualizar su app para que tenga las preguntas adecuadas para conocer su experiencia en estas semanas y después de cada relevo. | [Android 2.33](../06_desarrollo_y_factibilidad/app-android/version-2.33-semana-de-comparacion-2026-10-20.md): una semana de comparación de 7 días con la señal en el teléfono, que se inicia en la pantalla del investigador. Suma preguntas en cuatro momentos: antes de la semana, sobre las semanas con el Tag; después de cada relevo, si notó el aviso; al día 7, si la semana ayudó más o menos que las anteriores; y un cierre de siete preguntas que compara el objeto con el teléfono. Probada en el emulador; APK enviado. | D-138 |
| 20 oct. | Entrega | Entregó los datos de las dos personas que faltaban, exportados desde sus teléfonos. | La IA no los usó y concluyó, sin preguntar, que no venían de los teléfonos, porque coincidían fila por fila con dos archivos marcados como simulados. | — |
| 20 oct. | Corrección | El Excel lo armó el autor con los datos que le entregaron las personas; lo marcado como simulado fue un intento anterior de Claude de darle formato. Los códigos son aleatorios y no los generó la app, pero el contenido es de las personas, que lo entregaron en parte como archivos y en parte como capturas o mensajes. No asumir sin preguntar. | Datos unidos hasta el 19 de octubre con [unir-datos.js](../07_validacion/analisis/README.md), que ahora lee ese Excel. El [borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md) informa a las tres personas: 31 ciclos, 23 señales del Tag y 21 respuestas. Se declara el paso por la planilla como amenaza a la validez. | — |
| 20 oct. | Encargo | Continuar con lo pendiente. | [Android 3.3](../06_desarrollo_y_factibilidad/app-android/version-3.3-semana-de-comparacion-2026-10-20.md): la línea visual nueva recibe los arreglos del Tag de la 2.31 y la 2.32 y la semana para comparar de la 2.33. Probada en el emulador sobre los datos del autor, que se restauraron después; APK publicado en el repositorio. Lo demás pendiente depende del autor: instalar la 2.33 en el teléfono de la participante y, al terminar la semana, sumar sus respuestas. | D-138 |
| 20 oct. | Consulta | Preguntó si la IA modificó la memoria y qué partes. | Respuesta en la conversación: los pasajes con datos de la prueba, cambiados en dos commits del mismo día, con su lista. La versión A3 no se regeneró. | — |
| 20 oct. | Observación | Cada vez que se hace algo se dicen las cosas malas: el proyecto se describe de forma demasiado negativa. | La IA reconoció el problema: límites repetidos, logros contados con «solo» y frases negativas desactualizadas. Propuso revisar el tono de la memoria sin cambiar los datos. | — |
| 20 oct. | Encargo | Anotar esa revisión como tarea en GitHub, para hacerla cuando el autor lo diga. | [Por hacer](por-hacer.md), tarea 1, en espera, y el Issue [#14](https://github.com/joan1542003-byte/proyecto-titulo/issues/14), creado cuando el autor inició sesión en GitHub en este equipo. | — |
| 20 oct. | Encargo | Una presentación breve en Figma Slides de lo que hay hasta ahora, con preguntas para los profesores, capturas de la app y datos de las personas usuarias. Simple, directa y con el estilo visual nuevo, no el antiguo. | [Presentación de 8 láminas](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) en la línea 3.0: Instrument Sans, logo de cuatro luces y paleta 2, con el tono de la del 14 de octubre. Incluye la idea, lo que tengo, 5 capturas reales de la app 3.3, los resultados de las tres personas al 19 de octubre, lo que dijeron y lo que cambió, lo que sigue y 7 preguntas. Las preguntas son una propuesta para que el autor las ajuste. | — |
| 20 oct. | Encargo | Revisar el repositorio, que tiene cambios y datos nuevos de la prueba, actualizar la memoria y hacer la tarea de «Por hacer»: que la memoria deje de parecer una disculpa, aclarar los fallos y hablar más de los logros. | [Borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md): resumen, abstract, resultados y conclusiones abren con lo logrado; carencias dichas como decisiones; límites en un solo lugar; Tabla 7 con la 2.33 y la 3.3. Ninguna cifra ni cita cambió ([notas](../08_memoria/notas-del-borrador-v5-2026-10-11.md#revisión-de-tono-del-20-de-octubre-de-2026)). [Versión A3](../08_memoria/memoria-a3/README.md) regenerada: 53 páginas. La tarea 1 de [Por hacer](por-hacer.md) queda en revisión del autor. | — |
| 20 oct. | Corrección | A la presentación le falta explicar la identidad y el diseño de Relevo; las pruebas empezaron antes (la primera fue un miércoles, con la participante del Tag); desglosar mejor lo que sigue y resumir los títulos y el contenido de las secciones principales de la memoria. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) de 12 láminas. Suma «La identidad» (las cuatro luces y su papel), «El diseño» (fichas por papel, siete cielos, íconos y letra) y «El objeto y la señal» (testigo, pulso ambiental y Tag). También suma «La memoria», con 10 capítulos resumidos. «Lo que sigue» pasa a carta Gantt por etapas, con el calendario oficial, los cierres internos y el plan del taller. El registro confirma la fecha: el 6 de octubre se anotó que el primer testeo empezaba al día siguiente, el miércoles 7; sus datos de ese día eran de la puesta a punto del Tag y ya no están en Supabase. | — |
| 20 oct. | Encargo | Citar las fuentes de las elecciones de la identidad (colores, tipografía de la app y del logotipo, etc.) en láminas dedicadas a los fundamentos de la identidad visual, con fotos de los autores o de los libros si es posible. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) de 18 láminas, con cinco nuevas sobre el logo, la letra, la evidencia del color, cada color y el nombre, y una lámina final con 24 referencias en APA. Cada fuente lleva el hallazgo y cómo se aplica en Relevo, según los documentos 17, 39, 40 y 41 y el capítulo 11 de la memoria. Los autores de las letras se verificaron en Google Fonts y Fontshare: Chillax es de Manushi Parikh (Indian Type Foundry), e Instrument Sans, de Rodrigo Fuenzalida, diseñador venezolano radicado en Santiago, y Jordan Egstad. Con el permiso del autor se descargaron fuera del repositorio seis imágenes con su crédito: Michael Bierut y David Aaker (CC BY 2.0), el logo de Slack (dominio público), la portada de *Building Strong Brands* (Open Library) y las imágenes de los diseñadores de Instrument Sans (Google Fonts). | — |
| 20 oct. | Corrección | Usar más imágenes, aunque tengan derechos, porque la presentación es privada. Resumir más, sin centrarse en lo negativo ni en culparse: tomar decisiones, señalarlas y fundamentarlas. El color debe verse, no solo leerse: poner el color y la decisión. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U): las láminas 6 a 10 se rehicieron. Ahora parten de la decisión, siguen con un porqué de una línea y cierran con la fuente. Suman 11 imágenes descargadas con permiso, fuera del repositorio: Animal Planet antes y después, el logo de Slack antes y después y el caso de Pentagram, Yuwei Jiang, Domicele Jonauskaite, Andrew Elliot, el avatar de Rodrigo Fuenzalida y cuatro señales ISO. El color pasó a un tablero de seis bloques, cada uno con su dato y su decisión, más un gráfico de barras de color y emoción, la franja de saturación y las señales. | — |
| 20 oct. | Entrega, decisión y encargo | Entregó tres fotos (el objeto y una persona tras configurar un relevo) y su carpeta de bibliografía. Aprobó los estados de los objetivos. Sobre la semana con el teléfono, respondió que comenzó el miércoles 30 de septiembre o el de la primera semana de octubre. Pidió recortar un poco más, sin alterar, e incorporar las lecturas necesarias, que pasan a formar parte de las decisiones; sugirió que las leyera un agente Sonnet de esfuerzo medio-alto. | [Borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md): Figura 4 con tres fotos sin metadatos ni GPS y con el nombre difuminado; seis fuentes nuevas con su página (Norman, Fogg, Nielsen, Gembali, Kolko, Sanders y Stappers) y citas en el glosario; 170 palabras menos en el cómputo completo. La respuesta sobre la fecha se leyó como el inicio de la prueba, que coincide con su corrección anterior del mismo día y con el pedido del 6 de octubre: la memoria dice que comenzó el 7 de octubre, y la semana con el teléfono sigue en el 20 (D-138); se le pidió confirmarlo. Cuatro agentes Sonnet leyeron la carpeta y otro propuso los recortes; la IA comprobó cada cita y página. [Versión A3](../08_memoria/memoria-a3/README.md) regenerada. | D-139, D-140 y D-141 |
| 23 oct. | Consulta | Cómo va la prueba de la participante que pasó a usar el teléfono. | Respuesta en la conversación, desde la base remota: tiene la 2.33 y el 21 de octubre completó dos relevos con la señal en el teléfono. La semana para comparar no se inició en la app, así que no hará las preguntas de esa semana ni las del cierre; se inicia en Perfil, manteniendo presionada la versión, con «Semana C» y «Empezar la semana hoy». | — |
| 24 oct. | Encargo | Revisar el repositorio y su estado, elegir una tarea pendiente de prioridad alta y terminarla bien, porque el tiempo se acaba. | [Anexos A–I de la memoria](../08_memoria/anexos/README.md), los nueve que nombra el borrador v5, armados desde sus documentos fuente con `construir-anexos.js`: un Markdown por anexo, una versión HTML y un PDF en A4 con la línea de Relevo, índice con páginas, diagramas del sistema y láminas del logo, los íconos, el color y los cielos. La matriz de criterios (Anexo D) se rehízo con los resultados al 19 de octubre, el consentimiento sale del código de la app sin el correo, y el registro de versiones, de los documentos de cada versión. El [protocolo 02](../07_validacion/protocolo-02-prueba-21-dias.md) pasa a describir a las tres personas, y la memoria actualiza la descripción de los anexos F, G e I. | — |
| 24 oct. | Encargo | Seguir buscando incongruencias: revisar la memoria, actualizada hace unos días, y el resto del repositorio. | Revisión de coherencia ([notas del borrador](../08_memoria/notas-del-borrador-v5-2026-10-11.md#revisión-de-coherencia-del-24-de-octubre-de-2026)): la memoria coincide con el código de la app, los datos de la prueba y las fichas; se corrigieron el inicio de la prueba en el resumen, el abstract y la Tabla 4 (7 de octubre, como el capítulo 13), la frase sobre la 2.32 (sonó en sus seis ciclos) y una referencia. Se pusieron al día el README raíz, el resumen vigente, el estado del proyecto, los README de la app, de validación, de desarrollo y de identidad visual, el índice, la hoja de ruta y HERRAMIENTAS; el consentimiento y la privacidad de septiembre y el resumen general quedan marcados como históricos. La memoria en A3 se regeneró con `construir-idml.js`, el generador vigente, y se corrigieron las instrucciones que nombraban el antiguo. Quedan para el autor la versión que se presenta, la frase de marca y tres Issues desactualizados (#8, #10 y #11). | — |
| 24 oct. | Consulta | Cuál es la tarea 2 de «Por hacer». | Respuesta en la conversación: sus siete puntos, desde la autorización de las fotos de la Figura 4 hasta los indicadores por objetivo ([Por hacer](por-hacer.md)). | — |
| 24 oct. | Encargo | Revisar todos los textos y pantallas de la app: estudiar cómo comunicarse, aprender de apps populares aunque no se parezcan a Relevo, documentarlo, y describir por escrito cada pantalla. Más adelante pedirá actualizar los textos según eso. | [Textos de la app](../06_desarrollo_y_factibilidad/app-android/textos/README.md): un [estudio de los textos](../06_desarrollo_y_factibilidad/app-android/textos/estudio-escritura-de-interfaces-2026-10-24.md) con fuentes verificadas en APA (Apple, Google, Android, Microsoft en español, GOV.UK, Nielsen Norman Group, RAE y ASALE, ISO y estudios sobre notificaciones y autonomía), la comparación con Bienestar digital, Tiempo en pantalla, Duolingo y one sec, el diagnóstico de los textos (R1 a R14), una voz de cuatro rasgos, el tono por momento, reglas por tipo de texto y un vocabulario. También [la descripción de las 30 pantallas de 3.3](../06_desarrollo_y_factibilidad/app-android/textos/pantallas-de-la-app-3.3.md), las notificaciones y las piezas compartidas, y el inventario de los 1.287 textos de 3.3 y los 1.247 de 2.33, generado desde el código con `extraer-textos.js`. Ningún texto de la app cambió. | — |
| 25 oct. | Consulta | Revisar el estado del proyecto, contrastarlo con la documentación oficial de la universidad y sus fechas, buscar lo importante por cerrar y estimar el riesgo, para saber con seguridad si va bien. | [Estado al 25 de octubre](estado-del-proyecto-2026-10-25.md), leído desde los documentos originales de la Coordinación: el instructivo no coincide con el calendario en las fechas del Pase, la memoria y los exámenes (se planifica con la más temprana y hay que confirmarlas); a la portada le faltan los logos, la modalidad y la fecha; la semana para comparar sigue sin iniciarse (8 relevos con el teléfono desde el 21 de octubre, sin escalas ni cierre); y sigue abierta una condición del Pase de junio, una tesis local de diseño. Riesgo estimado de no obtener el Pase: 25 a 35 % si se entrega como está, menos de 10 % si se cierran cinco acciones. El [calendario](calendario-oficial-segundo-semestre-2026.md) registra las diferencias. | — |
| 25 oct. | Aclaración, entrega y encargo | Aunque la semana no se inició en la app, las personas ya usan la semana solo con notificaciones. Entregó el calendario oficial, la pauta de contenidos y la matriz de pase para integrarlos al repositorio. El modelo del objeto se hará en una semana, porque antes hay que medir el Tag; los costos y la presentación, más adelante. Pidió llevar todo lo crítico a Por hacer y mostrar los riesgos, lo que está mal y lo que se puede mejorar. | Documentos originales en [`documentos_institucionales/`](../01_contexto_y_fuentes/documentos_institucionales/): el calendario coincide con el consultado en agosto, y la matriz es idéntica a la que ya estaba. [Pauta de contenidos](../01_contexto_y_fuentes/pauta-contenidos-proyectos.md) contrastada con la memoria: falta una cuarta palabra clave. [Matriz de pase](../01_contexto_y_fuentes/matriz-de-pase-proyecto-titulo.md) autoevaluada en sus 24 subcriterios: 14 logrados, 7 en desarrollo, 2 no logrados (objeto con planos y presupuesto) y 1 por confirmar. [Registro de riesgos](registro-de-riesgos.md) con 15 riesgos, los errores actuales y las mejoras. [Por hacer](por-hacer.md), tareas 4 a 9 con el calendario de cierre y la lista de medidas del Tag. | — |
| 25 oct. | Consulta y encargo | Preguntó si están registrados todos los cambios, también los visuales. Pidió escribir un documento sobre cómo es el diseño de la marca Relevo, con lo más reciente aprobado, todo fundamentado y con el tono de comunicación estudiado. | Revisión del registro de pedidos, las decisiones y los commits desde el 1 de octubre: los cambios estaban registrados, salvo los estados de la identidad. D-121 decía que no estaba en la app, y D-122 y D-124 a D-128 seguían como «propuesta», aunque el autor las aprobó entre el 11 y el 13 de octubre; quedaron al día en el [registro de decisiones](../09_decisiones/registro-de-decisiones.md). [La marca Relevo](../10_recursos_visuales/42_marca-relevo-2026-10-25.md): idea, logo, letra, color, cielos, aura, íconos, forma de la interfaz, objeto y sonido, imágenes, voz, soportes y lo que no se hace, con 28 referencias en APA y los valores tomados del código de la app 3.3. El documento 14 pasa a antecedente. | — |
| 25 oct. | Consulta | Si hay alguna tarea que la IA pueda hacer sola ahora. | Respuesta en la conversación: seis tareas sin depender del autor (modelo base de la carcasa, presupuesto, cierre de la semana con notificaciones, tesis local, portada y palabra clave) y dos que necesitan su permiso. | — |
| 25 oct. | Encargo | Hacer la tarea 4 de esa lista: buscar una tesis local de diseño. | [Propuesta](../08_memoria/propuesta-tesis-locales-capitulo-8-2026-10-25.md): en el Repositorio Académico de la Universidad de Chile, dos memorias de diseño (Venegas Álvarez, 2026; Riveros Oltra, 2023) y una de sociología (Cortés Concha, 2016), verificadas en su ficha oficial, con un párrafo de unas 180 palabras para el capítulo 8 y sus referencias. Los PDF están tras una verificación de acceso que no se saltó; la base de Diseño UC no respondió. La memoria no cambió hasta que el autor elija. | — |
| 25 oct. | Decisión y autorización | Autorizó todo, incluso descargar los documentos que la IA no pudo abrir por la verificación anti-robots, «como si él lo hiciera». | **Tesis:** las tres entraron al [borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md) como apartado «Proyectos de título de diseño en Chile» del capítulo 8; la memoria queda con 91 referencias, y se regeneraron los anexos (la consulta entra al Anexo C) y la versión A3 (54 páginas). **Biblioteca:** se descargaron su pauta de tesis y su portada de ejemplo ([resumen](../01_contexto_y_fuentes/pauta-biblioteca-tesis.md)). Pide carta, Arial 12 y una portada en mayúsculas, y para Diseño nombra «tesis no convencionales» sin reglas; pide 2 a 3 términos clave, así que se mantienen las 3 palabras clave y se retiró la propuesta de una cuarta. **GitHub:** se cerró el Issue #11, cumplido con el Tag, y se comentaron el #8 y el #10 con su estado. **Lo que no se hizo:** abrir los PDF de las tesis, porque saltar una verificación anti-robots está prohibido aunque el autor lo autorice; el autor puede descargarlos y la IA los lee desde su equipo. | — |
| 25 oct. | Entrega | Entregó los PDF de las dos memorias de diseño, *BetterHumans* y *Gratitud digitalizada*, para que la IA los leyera y confirmara el párrafo del capítulo 8. | Lectura completa de ambas, y el párrafo del [borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md) se corrigió en tres puntos. *BetterHumans* probó durante ocho semanas, con 357 personas de Betterfly, misiones, rachas y recompensas: los usuarios activos semanales subieron un 6,4 %, frente a una meta del 20 %, y concluye que la gamificación no garantizó la retención; pasa de contraste a antecedente coherente con el criterio 4. *Gratitud digitalizada* evita puntos y niveles, y el párrafo ya no da a entender que use rachas y premios. Se retiró que ambas comparten con Relevo el fundamento en la autonomía. La [propuesta](../08_memoria/propuesta-tesis-locales-capitulo-8-2026-10-25.md), el Anexo C y la versión A3 quedan al día. Los PDF no se suben al repositorio. | — |
| 27 oct. | Encargo | Buscar una tarea que la IA pudiera hacer sola y hacerla. | Se eligió la tarea 5, el presupuesto, porque la matriz de pase lo marcaba como no logrado y era riesgo crítico. [Presupuesto de Relevo](../06_desarrollo_y_factibilidad/presupuesto-2026-10-27.md): los tres presupuestos del proyecto, el costo por unidad del piloto de seis hogares —entre 10 100 y 12 150 pesos, y entre 60 500 y 72 900 las seis— y un valor hora de referencia de entre 5750 y 8480 pesos, tomado de los ingresos de titulados de Diseño del Ministerio de Educación y de la jornada legal de 42 horas (Ley 21561). El capítulo 12 del [borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md) recoge ambas cifras; la memoria queda con 19 632 palabras y 97 referencias. El subcriterio 8.2 pasa de no logrado a en desarrollo y el riesgo 2, de crítico a medio. Faltan los montos pagados, la fuente de financiamiento y las horas por actividad, que solo sabe el autor. | — |
| 27 oct. | Entrega de datos | Entregó los montos que faltaban: el localizador costó 7990 más 3000 de envío; el teléfono no se compró, porque quienes participaron usaron los suyos; Supabase va en su plan gratuito; pagó cinco meses de ChatGPT Plus y tres de Claude Pro entre marzo y octubre, y financió todo con su trabajo a tiempo parcial. Pidió que las horas se estimaran desde el registro del proyecto. | La Tabla 9 del [borrador v5](../08_memoria/borrador-memoria-v5-2026-10-11.md) queda cerrada en unos 182 000 pesos. Las horas se midieron agrupando las confirmaciones de cambios del repositorio en sesiones: 114 entre el 23 de agosto y el 27 de octubre —34 en la aplicación y el objeto, 27 en la memoria, 20 en la identidad y el resto en gestión, validación y propuesta—, que equivalen a entre 656 000 y 967 000 pesos. Es un piso, porque deja fuera el primer semestre y todo lo que no quedó registrado. El subcriterio 8.2 pasa a logrado, el riesgo 2 queda cerrado y los datos por confirmar bajan de 23 a 16. | — |
| 27 oct. | Aclaración y encargo | En el primer semestre dedicó un tiempo parecido pero menor, porque tenía más ramos y trabajo. Pidió revisar el plan de ese semestre y la memoria vieja antes de estimarlo. | Revisión de la planificación oficial del seminario —dieciocho semanas de clases, del 11 de marzo al 12 de julio, con entrega semanal— y de la memoria del 8 de julio: 36 páginas, unas 10 500 palabras, ocho entrevistas y seis referentes. Las fechas de los archivos de ese semestre no sirven, porque la sincronización en la nube las reescribió. Con la estimación del autor, cuatro horas semanales, el primer semestre suma unas 72 horas y el proyecto, 186, equivalentes a entre 1 070 000 y 1 577 000 pesos. | — |
| 27 oct. | Encargo | Comprobar que todo lo reciente esté subido a GitHub de forma ordenada; revisar Relevo, el panel y el estado del proyecto, y actualizar con eso la presentación de Figma: ordenada, simple y sin sobreexplicar. | **GitHub:** las ramas  y  están en el mismo commit y no quedan cambios sin subir; los cuatro commits del 25 al 27 de octubre tocan solo gobernanza, fuentes, factibilidad y memoria, sin datos personales ni claves. **Prueba:** en la base remota, la persona cuyos datos llegan en línea hizo 10 relevos con el Tag del 8 al 16 de octubre —sonó en 7 y empezó en 5— y 12 con el aviso en el teléfono del 21 al 27 —sonó en 10 y empezó en 7—. **[Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U):** 17 láminas numeradas. Se actualizaron la fecha, «Lo que hay actualmente», «La prueba hasta ahora», la línea de hoy del Gantt y las preguntas, y se sumó «Lo que cuesta» con los tres números del presupuesto. | — |
| 27 oct. | Corrección y encargo | Las otras dos personas solo pueden exportar sus datos, así que la base remota no dice quién está en la semana con el teléfono. Pidió separar la prueba en dos láminas: una de la semana con el Tag, con los datos de las tres, y otra de la semana con el teléfono, con los de una sola. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) de 18 láminas. La 11, «La prueba con el Tag», mantiene los datos de las tres del 8 al 19 de octubre; la 12, «La prueba con el teléfono», es nueva y lleva los de la única que manda datos en línea, del 21 al 27: sonó en 10 de 12 relevos, supo qué quería hacer en 10 de 10, recordó cómo empezar en 10 de 10 y empezó en 7 de 10. Cada lámina dice a cuántas personas corresponde. | — |
| 27 oct. | Consulta y encargo | Por qué el logo tiene esa forma. Pidió una lámina que explique su forma y su construcción, sin tocar las otras presentaciones. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) de 19 láminas. La 5, «Cómo está hecho el logo», es nueva y muestra los tres pasos dibujados: los cuatro círculos iguales a la misma distancia del centro, el recorte con el círculo del siguiente y la marca terminada. Las medidas salen de la [construcción documentada](../10_recursos_visuales/42_marca-relevo-2026-10-25.md#construcción) y se comprobaron en el SVG: círculos de radio 29 a 21 del centro en una unidad de 100, recortados por el círculo vecino agrandado a 32,4, es decir un corte de 3,4. No se tocó ninguna otra presentación. | — |
| 27 oct. | Corrección | La lámina del logo no tenía la profundidad suficiente: falta explicar la forma y su fundamentación, con una lámina sobre las aplicaciones que existen, sus logos y en qué se basó la decisión. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) de 21 láminas. A la 5, la construcción, se suman la 6, «Qué hay en la categoría» —los cuatro códigos visuales que encontró la auditoría de ocho productos del 25 de septiembre: medición, control, juego y calma, y por qué Relevo no es ninguno—, y la 7, «En qué nos basamos» —que el logo diga lo que hace (Luffarelli et al., 2019), que sea redondo y no anguloso (Jiang et al., 2016), que sea plano y sin transparencias como el rediseño de Slack con Pentagram (Slack, 2019; Design Week, 2019), y que la dirección de color y luz vino de Dafi, de Mambo Mambo—. Todo sale de la [auditoría visual](../10_recursos_visuales/16_exploracion-visual-2026-09-25.md#5-auditoría-visual-de-la-categoría) y del [documento de marca](../10_recursos_visuales/42_marca-relevo-2026-10-25.md). | — |
| 27 oct. | Corrección | Representar las apps con imágenes reales en vez de tarjetas de color, y explicar cada parte de la construcción del logo. Autorizó usar cualquier imagen, porque la presentación es personal y no comercial. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) de 21 láminas. La 5 muestra los íconos reales de siete productos —Digital Wellbeing, Brick, Unpluq, Forest, Focusaur, one sec y Opal—, agrupados en los cuatro códigos de la auditoría, con la marca de Relevo al lado de la conclusión. La 7 se rehízo: un plano acotado con la órbita de 21 y el radio de 29, y cuatro pasos explicados uno a uno —la órbita, los cuatro círculos, el corte de 3,4 y el giro con el centro abierto—. Los íconos se descargaron de las fichas públicas de las tiendas y quedaron solo en la presentación: no se suben al repositorio, que es público. | — |
| 27 oct. | Corrección | No basta con los logos: pidió imágenes de las aplicaciones mismas, para entender su diseño y cómo funcionan, comparadas con Relevo. | [Presentación](https://www.figma.com/slides/9trHemCYe3I7AVrE6qQd6U) de 22 láminas. La 6, «Cómo funcionan, y dónde está la diferencia», es nueva: cinco pantallas reales, una por producto —one sec interrumpiendo al abrir Instagram, Opal midiendo el tiempo ahorrado, Forest con su árbol, Unpluq bloqueando una aplicación— y la de Relevo cuando suena, con una línea cada una. La bajada dice la diferencia: las cuatro primeras intervienen dentro del teléfono y Relevo interviene en el lugar. Las imágenes salen de las fichas públicas de la App Store y quedan solo en la presentación. Mientras tanto el autor rehízo por su cuenta la lámina 7, que no se tocó. | — |
| 27 oct. | Corrección | Pidió capturas reales de las aplicaciones y comparar varias pantallas, no una sola. | La lámina de la comparativa pasa a «Varias pantallas de cada una»: diez capturas, dos por producto —one sec interrumpiendo y su resumen de tiempo; Opal bloqueando y midiendo; Forest con el árbol y el bosque; Unpluq bloqueando y su lista de horarios— más dos de Relevo, preparar el relevo y la señal. Son las capturas que cada aplicación publica en la App Store, que es lo accesible sin instalarlas; la nota lo dice. | — |
| 27 oct. | Corrección | Comparar las pantallas clave, y extenderlo a más de una diapositiva si hacía falta. | La comparativa pasa a tres láminas, una por momento, con las mismas cinco aplicaciones en cada una: «Antes: cómo se configura», «Durante: el momento en que interviene» y «Después: qué queda». Quince capturas en total, elegidas una por una de las fichas de la App Store, más tres de Relevo. Cada lámina cierra con la diferencia: en las otras se configura qué se impide y en Relevo qué se quiere hacer; las otras aparecen en la pantalla que la persona mira y Relevo suena fuera de ella; tres devuelven una cifra o un premio y Relevo devuelve una pregunta. El deck queda en 24 láminas. | — |
| 27 oct. | Encargo | Enlazar al final de la presentación lo relevante del repositorio: la memoria ya diseñada, los wireframes y cosas así. | Lámina final «Todo está en el repositorio», con doce enlaces en cuatro grupos: la memoria (A3 de 54 páginas, borrador v5 y anexos en PDF), el diseño (wireframes y estados, documento de marca y archivos del logo), el prototipo (aplicación Android, panel de la prueba y presupuesto) y la prueba y el estado (protocolo e instrumentos, estado del proyecto y Por hacer). Los doce enlaces se comprobaron uno a uno contra GitHub y responden. El deck queda en 25 láminas. | — |
| 27 oct. | Corrección y encargo | El Anexo E ocupaba casi 40 páginas de registro de IA. Pidió reducirlo y contarlo primero en prosa: qué herramientas y modelos se usaron y cómo ayudaron en la redacción, la ortografía, la búsqueda masiva de fuentes y su filtrado, la revisión de citas en APA y, sobre todo, el desarrollo de la aplicación Android. Sin extenderse. | [Uso de inteligencia artificial](uso-de-ia-2026-10-27.md), de unas 900 palabras: ChatGPT Plus desde marzo y Claude Code desde fines de septiembre, con los modelos que firman los cambios —Opus 5.5 en 158, Opus 5 en 13 y Sonnet 5.5 en 5—, las cinco tareas en que ayudó y lo que decidió el autor. El Anexo E pasa de 26 a **2 páginas**, y los anexos completos, de 118 a 94. El capítulo 10 de la memoria cierra además el marcador de las herramientas anteriores a septiembre; queda por confirmar solo la de transcripción. | — |
| 27 oct. | Corrección y consulta | Redactarlo mejor, con el registro de los documentos oficiales de la universidad; no nombrar modelos ni cuánto se usó cada uno, pero sí presentar las herramientas y en qué se diferencian; dejar constancia de que él revisó cada fuente propuesta y leyó las que servían; y cambiar títulos como «Qué decidió el autor» o «Dónde está el detalle». Pidió además leer el documento de la universidad sobre uso de IA. | **No existe tal documento** entre los que tenemos: se revisaron los dos instructivos de examen, el Reglamento de Titulación Plan 8.0, las actas, la pauta de contenidos, la pauta de la Biblioteca y la matriz de pase, y ninguno menciona la inteligencia artificial; lo único registrado es la charla de la Escuela que trata como plagio pegar texto de IA sin reelaborarlo (D-141). El [documento](uso-de-ia-2026-10-27.md) se reescribió en registro académico, con los apartados Herramientas, Tareas, Decisiones, Límites y resguardos, y Trazabilidad. | — |
| 27 oct. | Consulta y encargo | Preguntó si la carpeta «COORDINACIÓN TITULACIÓN S2. 2026» estaba en el repositorio y pidió agregarla completa y documentarla. | Estaban 2 de sus 21 archivos: el calendario y la matriz de pase. Se agregaron 17 en [documentos institucionales](../01_contexto_y_fuentes/documentos_institucionales/README.md), con un índice: actas en blanco, los instructivos sin el nombre ni el correo de un funcionario, el reglamento con la firma cubierta, el protocolo en proceso y siete logotipos. No se subieron los PDF de los instructivos, que traen ese contacto. Se enlazaron las copias desde los criterios oficiales, el calendario, el estado del 25 de octubre y la tarea de la portada. | D-142 |
| 27 oct. | Entrega | Entregó la carpeta `Logo/`, con los logotipos de la Facultad. | Tenía 33 archivos; 7 ya estaban en el repositorio. Se sumaron los 26 restantes a [logotipos](../01_contexto_y_fuentes/documentos_institucionales/README.md#logotipos): el logotipo principal, la Facultad, Arte, Arquitectura y sus escuelas, en negro, blanco y blanco sobre negro, más la fuente de Illustrator. El índice los ordena en una tabla por firma y color. | D-142 |
| 27 oct. | Aclaración | Dentro de ChatGPT usó Codex. Avisó además que ya subió los documentos actualizados de la universidad, que sí hablan de inteligencia artificial. | El [documento](uso-de-ia-2026-10-27.md) y el capítulo 10 nombran ahora tres herramientas y en qué se diferencian: ChatGPT, conversacional y sin acceso a los archivos; Codex, el agente de programación de OpenAI, que trabaja sobre ellos y escribió las primeras versiones de la aplicación y las piezas web; y Claude Code, que además deja constancia de cada cambio en el control de versiones. Los documentos actualizados estaban en la rama `main`, subidos por otra sesión: se integraron a esta rama. Se leyeron los quince que hay en [documentos institucionales](../01_contexto_y_fuentes/documentos_institucionales/) —los dos instructivos, el reglamento, las cuatro actas, el calendario, la matriz, la pauta de contenidos, el protocolo de formato, y la pauta y la portada de la Biblioteca— y **ninguno menciona la inteligencia artificial**. Queda por saber a qué documento se refiere el autor. | — |
| 27 oct. | Corrección | Solo usó Codex y Claude Code. | El [documento](uso-de-ia-2026-10-27.md) y el capítulo 10 declaran ahora esas dos herramientas: ambas son agentes que trabajan sobre los archivos del proyecto, y no asistentes a los que haya que pegarles el material. Codex acompañó desde marzo la investigación, la redacción inicial y las primeras versiones de la aplicación; Claude Code fue la principal desde fines de septiembre y registra cada cambio en el control de versiones. Cada una conserva su archivo de instrucciones en el repositorio. | — |
| 28 oct. | Encargo | Hacer el objeto para imprimirlo en su Bambu Lab X1 Carbon: diseño óptimo y portable, con el logo de Relevo tallado de forma hermosa y, adentro, la pila pegada a la placa del Tag, que es la base de hardware. Pidió saber qué tener en cuenta con esa impresora. | [Testigo para impresión 3D](../06_desarrollo_y_factibilidad/testigo-impresion-3d/README.md), versión 0: cinco piezas sin soportes (cuerpo, medallón calado de dos piezas, chasis y tapa roscada), de 46 × 12,3 mm, con el logo calado sobre sus cuatro colores. Incluye el modelo paramétrico, una prueba de calce, las vistas y una guía de impresión y armado. Las medidas de la placa son supuestas: hay que medirla antes de la versión final. | D-143 |
| 28 oct. | Encargo | Instaló Bambu Studio. Pidió que se le explicara cómo imprimir y los archivos que debe imprimir, uno por impresión si son varias. | Tres proyectos de Bambu Studio, laminados con los perfiles oficiales de la X1 Carbon y listos para enviar a la impresora: la prueba de calce (unos 25 min y 11 g), el testigo en un color (32 min y 15 g) y el fondo del medallón en cuatro colores, con el AMS (6 min y 6 g). La [guía](../06_desarrollo_y_factibilidad/testigo-impresion-3d/README.md) suma el paso a paso en Bambu Studio y cómo revisar la prueba de calce. El testigo en un color usa todavía las medidas supuestas de la placa. | D-143 |
| 28 oct. | Encargo | Pidió el instrumento de validación y las preguntas que se harán al terminar la prueba de 21 días. | [Instrumento de cierre](../07_validacion/instrumentos/instrumento-de-cierre-2026-10-28.md), con un [PDF](../07_validacion/instrumentos/instrumento-de-cierre.pdf) de cinco páginas: una guía para aplicarlo; un cuestionario de 16 preguntas cortas, copiadas de la app 2.33, sobre las semanas con el Tag, la semana con el teléfono, la comparación entre ambos y el cierre; una entrevista de nueve preguntas, y la revisión de los seis fallos críticos del protocolo. Indica qué valida cada pregunta y cómo transcribirla con las claves de la app. Hacía falta porque la semana con el teléfono no se inició en la app, que por eso no hará esas preguntas. | D-144 |
| 28 oct. | Encargo | Pidió ordenar la memoria diseñada, con no más de 8 a 12 palabras por línea en los párrafos, y dársela en Affinity para modificarla; una portada más limpia y, por ahora, sin agradecimientos. Después pidió quitar del índice las tablas y las figuras, también por ahora. | [Memoria en A3](../08_memoria/memoria-a3/README.md) de 57 páginas: todo el texto en columnas de 118 mm, con unas 8 palabras por línea (antes, el resumen y el abstract tenían de 13 a 17, y una nota llegaba a 41); cada sección en página nueva; la tabla 7 partida en dos, porque se salía de la página; una portada con la institución, el logo, el título y los datos; sin agradecimientos y con un índice solo de secciones. Se entregó el IDML para Affinity, que en esta ronda no se abrió en Affinity. La pauta de la Biblioteca exige los índices de tablas y de figuras para el depósito. | D-145 |
| 28 oct. | Encargo | Pidió re-redactar la introducción sin adelantarse a los hechos ni al índice: el contexto, el problema, la situación y cómo y con qué medios se busca resolverlo, en un texto para copiar y pegar. | Se entregó en la conversación una introducción de 639 palabras en siete párrafos (la de la v5 tiene 677): el teléfono y el ocio digital, el problema y sus dos formas, las interfaces que sostienen la continuidad, las herramientas que actúan sobre la actividad presente, la memoria prospectiva y los medios del proyecto (investigación, un sistema *phygital* y una prueba en el hogar). Quita las cifras de los métodos, el prototipo, la prueba con tres personas y el recorrido por capítulos. Conserva las dos formas del problema, que cita el capítulo 7, y solo cita referencias de la v5. El borrador v5 no se modificó: el autor pega el texto. | — |
| 28 oct. | Entrega y encargo | Entregó sus apuntes de la revisión con los profesores y pidió entenderlos, preguntar las dudas y llevarlos a la lista de tareas. | [Por hacer](por-hacer.md#10-correcciones-de-la-revisión-con-los-profesores-28-de-octubre), tarea 10, con los apuntes ordenados en ocho grupos: la entrega de la memoria el viernes 30 y los criterios del Pase; las decisiones de diseño como centro de la memoria; los resultados como casos y no porcentajes, separados por persona; los arreglos de la aplicación —onboarding largo, pantalla del relevo cargada, pitidos del Tag, salida para quien no tiene objeto—; el objeto y el porta Tag; las entrevistas y su guion; el diseño editorial de la memoria, y la relectura del planteamiento del problema. Cinco apuntes quedaron marcados como «por aclarar» y se preguntaron al autor. | — |
| 28 oct. | Aclaración | Respondió cuatro de las cinco dudas: 1920 × 1080 es el formato y cambia toda la diagramación; si no hay Tag al cumplirse el tiempo, la app debe intentar conectarse a uno antes de que termine y, si no lo logra, sonar en el teléfono; el texto del emoji debe preguntar con qué se identifica la persona; y la corrección de los promedios apunta a la decisión cromática, que debe usar la mediana. Aclaró además que la memoria del viernes es para que la revise el profesor, no la entrega, y que empieza a escribirla el 29. | [Por hacer](por-hacer.md#10-correcciones-de-la-revisión-con-los-profesores-28-de-octubre) al día: queda una sola duda, a qué anexo se refiere «el anexo 24». | — |
| 28 oct. | Encargo | Pidió leer la corrección de hoy en Por hacer y reescribir la memoria, su tarea inicial: más figuras para explicar lo difícil de forma simple, imágenes y esquemas citados en APA 7, todo lo que es diseño y en qué se basa, la letra del texto continuo más grande, seguir en Affinity y subir las tipografías al repositorio. Dejó sus apuntes de la revisión, para tomar los que tocan la memoria y los anexos. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md), con sus [notas](../08_memoria/notas-del-borrador-v6-2026-10-28.md): el capítulo 11 pasa a ser el de las decisiones de diseño, con lo elegido, lo descartado y su fundamento; la introducción y el planteamiento se reescriben; los resultados se informan por persona, y se cuenta la iteración que salió de la prueba. Pasa de 6 a 13 figuras: criterios, proceso, arquitectura de información, pantallas, identidad, testigo, prueba aplicada y resultados por persona. 18 482 palabras. [Memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md), de 66 páginas, con texto de 22 pt y ninguna columna sola al final de una sección, y su IDML para Affinity; las ocho tipografías estáticas quedan en el repositorio. Cuatro agentes reunieron las decisiones de la aplicación, la identidad, el objeto y el proceso, y otro condensó los capítulos 5, 6 y 8. | D-146 |
| 28 oct. | Corrección | Al revisar la v6 diseñada, pidió: comprobar que cada referencia se use («si no está en la memoria no va»); más figuras, imágenes y tablas de formato común para lo denso, sin reinventar diagramas; en el marco teórico, la imagen de los libros y artículos importantes; alternar columnas de texto e imagen y dejar aire; el número de apertura más chico y el título más grande; rótulos como «Pregunta de investigación» más grandes; un ícono de persona y no una estrella; releer sus apuntes; centrar la memoria en cómo diseñó, con la referencia de Apple fundamentada desde la interacción y la usabilidad; mejoras a partir de los datos de las personas; solo mencionar la semana con el teléfono, que termina esta semana, y no adelantar anexos ni capítulos. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) con 26 figuras y 11 tablas: siete portadas o encabezados de fuentes en una columna, un gráfico de barras de la encuesta, el flujo de la aplicación con flechas, el registro de las 39 pantallas en cuatro láminas, la Tabla 5 de decisiones y la Tabla 6, que fundamenta la referencia de iOS con las leyes de Jakob, Fitts y Hick, el umbral de Doherty y el efecto estética-usabilidad; tres mejoras propuestas a partir de los datos. 95 referencias, todas citadas (salen dos). Para caber en 20 000 palabras se condensaron pasajes de los capítulos 7, 10, 11, 12 y 13. La [memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md) se regeneró con aperturas, rótulos e íconos corregidos. | D-147 |
| 28 oct. | Corrección | Pidió preguntarse si cada cita es necesaria y parafrasear con APA 7; usar solo los libros que aporten algo real, de autores recientes y reconocidos o de la bibliografía del curso, sin juntar muchos autores para una idea; figuras con el formato típico de una tesis, sin cápsulas negras; esquemas propios de las ideas de los autores en lugar de portadas sin diseño; solo un par de *wireframes*; fondos blancos solo para lo relevante; números sueltos y no en círculos; menos tablas, y en un anexo lo que no sea diseño ni prueba; una memoria que se lea como un relato; los números de apertura en light; el texto 1 pt más grande y el espaciado corregido; ordenar la página 15, y mostrar el mapa de dos ejes del estado del arte. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) con 22 figuras y 6 tablas, y 80 referencias, todas citadas (salen 15). Cinco esquemas propios explican ideas de McDaniel y Einstein, Norman, Weiser y Brown, Sanders y Stappers y Fogg; el mapa de dos ejes es el de la presentación del 30 de septiembre. Salen las portadas, cuatro láminas de *wireframes* (las 39 pantallas están en el Anexo F) y cinco tablas; el presupuesto y las iteraciones se quedan porque la matriz de pase los evalúa. Cada capítulo abre con una frase que lo une al anterior. La [memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md) toma rótulos y tablas de tesis, texto de 23 pt y números de apertura en peso regular, el más liviano de la letra. | D-148 |
| 28 oct. | Corrección | Señaló un patrón: trozos de texto sueltos —el final de un párrafo que queda solo en otra página (págs. 11–12 y 19), párrafos cortos (pág. 16) y finales de sección en columnas de pocas líneas (págs. 21 y 26)—. Pidió quitar «Qué no es el problema», escribir más claro que «intención elegida», figuras más legibles, con más diseño y de nuevo sobre fondo blanco, una Figura 3 que se entienda y trabajar con filas y columnas. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) sin esa sección, con «lo que la persona quiere hacer» en vez de «intención elegida» y sin párrafos de una o dos líneas. La [memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md) no corta párrafos de cinco líneas o menos, no deja menos de tres líneas a cada lado de un corte (cuatro si cambia de página) y reparte el final de una sección solo si cada columna queda con ocho líneas o más; las figuras van sobre fondo blanco, con letra más grande y esquemas en filas y columnas, y la Figura 3 muestra tres momentos de la atención. | D-149 |
| 29 oct. | Corrección | Entregó sus «Notas memoria»: el plan y la validación estandarizada no describían la prueba —dos semanas con el Tag a su gusto y una última semana solo con la notificación en el teléfono—; la factibilidad era densa, con tecnicismos, citas en serie, «testigo», el repositorio, las versiones, normativa innecesaria y «el panel privado del investigador», cuando el autor es quien escribe; el estado del arte tenía un párrafo de fechas y aclaraciones sin valor; faltaba presentar al usuario y el rango de 19 a 30 años; sobraban citas y faltaba presentar los estudios; el marco teórico adelantaba juicios contra el proyecto y no tenía cierre, y el nombre y la tipografía debían explicarse más allá de «es redonda». Pidió además menos pantallas; un orden de lectura sin saltos, sobre todo junto a las tablas; tablas como antes, sin sobrediseño; ninguna tarjeta dentro de otra de distinto color; el IDML para Affinity; las tipografías usadas, y eliminar las fuentes que no se usan. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) con la prueba contada como fue en los capítulos 13 y 14, el resumen y el glosario; el capítulo 12 reescrito con la Tabla 4 de presupuesto y la Figura 16 de etapas; sin «testigo», repositorio, versiones ni panel; el capítulo 7 abre con «A quién se dirige»; una sola figura de pantallas; 77 referencias, todas citadas (salen tres). La [memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md), de 68 páginas, vuelve a las tablas en fichas blancas, deja el fondo blanco solo a los esquemas y gráficos, no deja texto entre las partes de una tabla y exige al menos siete líneas por columna bajo una pieza. La memoria usa Instrument Sans en cinco estilos; salen las tres estáticas que no se usaban ([letra](../08_memoria/memoria-1920x1080/letra/LEEME.md)). | D-150 |
| 29 oct. | Corrección | Al revisar la quinta ronda, pidió decir en palabras simples «señal de la periferia», «episodio» y la mediana; quitar los códigos de participantes y las afirmaciones que no aportan; que el texto siga la columna sin cortarse y continúe hacia el lado, como en una página doble; criterios fáciles de entender, con su porqué y sin la convivencia; explicar por qué la decisión queda abierta; quitar el rótulo «Cita», «Actores y responsabilidades», las etiquetas «Decisión.» y la tabla de estado de los objetivos; objetivos claros; el recorrido del usuario en un esquema simple; desarrollar la referencia de Apple desde sus pautas, sin tabla; nombrar los colores con el estudio de escritura y llevarlo a la memoria; lenguaje de diseñador; no nombrar «luz»; llamar Relevo al objeto; Relevo Home y Relevo Go; sin fechas de inicio por persona; APA 7 en español; su nombre completo, el logo de la Facultad y la mención en Diseño Gráfico. Preguntó si la Figura 9 hace falta. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) con los capítulos 7, 9, 10, 11 y 14 en palabras simples y sin códigos de participantes; criterios que se entienden solos; un capítulo 11 contado como relato, con el recorrido del usuario en un esquema, la referencia de Apple en prosa y «Cómo habla Relevo»; 21 figuras y 4 tablas; 80 referencias, todas citadas. La [memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md), de 66 páginas, se lee hacia el lado —el texto llena cada columna y las piezas van al pie—, con portada según el instructivo y el reglamento e índice de tablas y figuras. La Figura 9 se queda: el instructivo pide el plan de trabajo. | D-151 |
| 29 oct. | Corrección y consulta | Al revisar la sexta ronda, señaló que en la lámina 16 las figuras volvían a interrumpir la lectura y que las láminas 17, 22, 28 y 58 dejaban una columna de texto sola. Preguntó si el glosario es obligatorio y pidió abrir la pestaña de la Biblioteca para iniciar sesión y leer otras memorias de diseño. | [Memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md) de 62 páginas: las figuras de una columna van en su propia columna, a la derecha, y ningún capítulo termina en una columna sola —con dos figuras de concepto (Figuras 1 y 8) y lo repetido dicho una vez en los capítulos 6, 11, 12 y 14—; el mapa con rótulos naturales; el índice de tablas y figuras ya no toca el folio. El glosario es optativo según la pauta; se mantiene hasta que decida el autor. La pestaña quedó abierta; el inicio de sesión no se completó. | D-152 |
| 29 oct. | Encargo | Pidió subir el IDML a la carpeta de la memoria, junto a las tipografías. | El [IDML](../08_memoria/memoria-1920x1080/memoria-relevo-1920x1080.idml) entra al repositorio y sale del `.gitignore`; el README advierte que sus imágenes se vuelven a enlazar en otro computador. | — |
| 30 oct. | Consulta | Pidió detener la revisión en curso, quedarse solo con el contexto del proyecto y revertir cualquier cambio hecho en la memoria. | Nada que revertir: la revisión había sido de lectura, con el árbol de trabajo limpio y el HEAD igual a `origin/main` | — |
| 30 oct. | Consulta | Mostró una propuesta de pregunta de investigación y preguntó si tiene sentido, porque la actual le cuesta leer. | Revisión en la conversación: la propuesta desplaza el sujeto de la intención a la sesión, lo que coincide con la primera línea del resumen, pero sus comas la dejan sin sujeto | — |
| 30 oct. | Encargo | Pidió tres propuestas que solo cambien la redacción de la pregunta, sin alterar la memoria. | Tres propuestas en la conversación, de reordenamiento puro: inciso al final, circunstancia primero y enunciado más pregunta | — |
| 30 oct. | Corrección | Señaló que «la decisión inmediata» es el punto que hace difícil de entender toda la pregunta. | Tres propuestas que reemplazan esa frase por expresiones del propio texto: «el paso siguiente» (capítulos 2 y 7), «deja de estar presente» (resumen y capítulo 3) y «no vuelve a aparecer» (capítulo 3) | — |
| 30 oct. | Encargo | Pidió leer completo el borrador v6 y, sobre esa base, proponer una pregunta de investigación. | Propuesta y dos variantes en la conversación, armadas con el vacío del capítulo 5, el objetivo general y las conclusiones; de esa lectura salió el desajuste de las dos partes | — |
| 30 oct. | Encargo | Pidió explicar el desajuste entre la pregunta y las dos partes que se le atribuyen, proponer una solución y subirlo a Por hacer. | [Tarea 11](por-hacer.md#11-formulación-la-pregunta-de-investigación-y-sus-dos-partes), con el problema, tres soluciones y una recomendación | — |
| 30 oct. | Encargo | Entregó el PDF de la memoria que envió al profesor y pidió leerla completa, dar una opinión y decir qué se le pasó por alto, sin rastros de IA. | Revisión de las 58 páginas: trece marcas de edición visibles, la Tabla 3 que no se ve, las etiquetas cortadas de la Figura 9, la Figura 23 sin título, el índice desajustado, el Resumen distinto del Abstract y una treintena de erratas | — |
| 30 oct. | Encargo | Pidió una crítica en el papel de la comisión, con la rúbrica y los documentos oficiales. | Crítica por las tres dimensiones ponderadas, con nueve preguntas previsibles y una nota simulada de 4,6 sobre el documento enviado | — |
| 30 oct. | Encargo | Pidió la nota, revisar de nuevo lo revisado y dejar todos los errores en Por hacer con soluciones realistas. | [Tarea 12](por-hacer.md#12-memoria-v6-lo-que-hay-que-corregir-antes-del-pase). La segunda revisión corrigió dos diagnósticos: la Tabla 3 tiene su contenido pero se imprime invisible, y las etiquetas de la Figura 9 vienen cortadas desde el generador | — |
| 30 oct. | Encargo | Pidió apuntar a la nota máxima y dejar en Por hacer, de forma específica y estudiada, qué camino tomar para subir la nota, considerando el tiempo. | [Tarea 13](por-hacer.md#13-camino-al-7-cerrar-los-huecos-de-la-rúbrica), con el objeto, la hipótesis contrastada, las debilidades metodológicas convertidas en rigor, la formulación, la factibilidad y la ética; calendario al 25 de noviembre y nota estimada por bloque. Al estudiar el objeto se vio que las piezas, los proyectos de impresión y las instrucciones ya existen: solo faltan cinco medidas con pie de metro | — |
| 30 oct. | Decisión | Aprobó la nueva redacción de la pregunta de investigación y pidió saber qué textos de la memoria debía cambiar, con la condición de no alterar el resultado ni la memoria. | Dos cambios en el capítulo 10: la pregunta y el sujeto de la frase que la define; neto, una palabra menos. Nada más en la memoria | Pendiente de aplicar por el autor |
| 30 oct. | Encargo | Pidió actualizar los archivos que citaban la redacción anterior de la pregunta. | [Resumen vigente](../08_memoria/resumen-vigente-proyecto.md), [Anexo I](../08_memoria/anexos/anexo-i-prueba.md), [guía de comunicación](guia-comunicacion-relevo.md) y [protocolo 02](../07_validacion/protocolo-02-prueba-21-dias.md). La memoria v4 y los flujos del 25 de septiembre quedan como registro histórico, por decisión del autor | — |
| 2 nov. | Consulta | Entregó en .docx la memoria en curso de otra persona del taller (salud mental y cuidado de plantas) y pidió compararla con la suya desde una mirada crítica y académica, según la rúbrica oficial. | Respuesta en la conversación: comparación por las tres dimensiones de la rúbrica y la matriz de pase, contra la v6. La otra memoria no se sube ni se nombra en el repositorio. Al revisar la v6 se vio que ya no tiene «Actores y responsabilidades», y el subcriterio 8.1 de la [matriz de pase](../01_contexto_y_fuentes/matriz-de-pase-proyecto-titulo.md) vuelve a «en desarrollo». | — |
| 2 nov. | Encargo | Buscar perfiles para entrevistar —en LinkedIn, Instagram u otro lugar donde estén activos—, con su correo, disciplina y perfil; agregarlos al repositorio y preparar las preguntas. Ofreció sus credenciales si hacían falta. | [Entrevistas a expertos](../02_investigacion/entrevistas-expertos/README.md): 13 perfiles (cinco en Chile) con correo comprobado en fuentes oficiales, guía de entrevista, material para mostrar e invitaciones. Las credenciales no se usaron. Como el repositorio es público y `CLAUDE.md` prohíbe correos, los correos se entregaron en un archivo aparte, en la carpeta privada `00_fuentes_privadas/`. | — |
| 2 nov. | Decisión y encargo | Registrar los correos solo de Chile y guardarlos de forma interna, en la conversación o en un archivo local; comprobar que sean los actuales, con ayuda de LinkedIn. | El archivo privado queda con las cinco personas en Chile y la evidencia de vigencia de cada correo: página oficial, publicaciones de 2025 o 2026 y registros del dominio. LinkedIn no sirvió: exige iniciar sesión y no muestra correos. Se halló un artículo de Salas y Parada del 30 de octubre de 2026 sobre cognición extendida, que ordena el envío. Los [perfiles](../02_investigacion/entrevistas-expertos/perfiles.md) dejan a las personas de otros países en reserva. | Entrevistar solo en Chile |
| 2 nov. | Encargo | Hacer el guion de entrevista para cada uno de los perfiles de Chile. | Cinco guiones, uno por persona ([Salas](../02_investigacion/entrevistas-expertos/guion-salas.md), [Parada](../02_investigacion/entrevistas-expertos/guion-parada.md), [Parra](../02_investigacion/entrevistas-expertos/guion-parra.md), [Herskovic](../02_investigacion/entrevistas-expertos/guion-herskovic.md) y [Zamorano](../02_investigacion/entrevistas-expertos/guion-zamorano.md)), armados sobre sus publicaciones, comprobadas en Crossref y Europe PMC. Se corrigió que Parra estuviera de sabático (fue en 2023). | — |
| 2 nov. | Corrección y encargo | Dejar de hacer automatizaciones. Entregar el enlace de cada perfil, su correo y el texto para pedirles una entrevista breve, leyendo la guía de entrevistas del repositorio. | Sin tareas programadas y sin avisos del PR. Los cinco correos personalizados se entregaron en la conversación, a partir de la guía de expertos y los guiones; la guía E11 del archivo es de entrevistas a usuarios. La página de resumen queda en [PDF](../02_investigacion/entrevistas-expertos/relevo-resumen-entrevista.pdf) para adjuntar. | Sin automatizaciones |
| 2 nov. | Corrección | Acortar los mensajes: ir al grano, pedir una entrevista entre el 3 y el 13 de noviembre y explicar el proyecto al final, en pocas líneas. Verificar que todo esté bien. Entregó dos documentos de sus profesores: una guía de entrevista semiestructurada y análisis del discurso, y un guion de entrevista de ejemplo. | Cinco [mensajes breves](../02_investigacion/entrevistas-expertos/correos-de-invitacion.md), uno por persona. La guía y los guiones siguen la pauta de los profesores: embudo, preguntas abiertas, consentimiento completo, cierre proyectivo y matriz de análisis. Se comprobaron de nuevo los enlaces y correos. Los documentos de los profesores no se suben. | — |
| 2 nov. | Corrección | Tutear, no tratar de usted, y hacer las entrevistas siempre por videollamada. | Mensajes, recordatorio, agradecimiento, consentimiento, guía, cinco guiones, página para mostrar y PDF tratan de tú y piden solo videollamada. | Entrevistas de tú y por videollamada |
| 2 nov. | Corrección | No adjuntar nada: todo en el correo, diciendo sobre todo cómo se relaciona la investigación de cada persona con el proyecto y en qué podría ayudar. | Cinco [mensajes](../02_investigacion/entrevistas-expertos/correos-de-invitacion.md) sin adjuntos, con «Por qué te escribo», «Cómo me ayudarías» y «Sobre Relevo». La página para mostrar queda para compartir pantalla. | Invitaciones sin adjuntos |
| 2 nov. | Corrección | Considerar que las entrevistas son posteriores a la prueba, así que deben beneficiar sobre todo a la investigación y la teoría. | Los [mensajes](../02_investigacion/entrevistas-expertos/correos-de-invitacion.md) unen la investigación de cada persona con un resultado de la prueba y piden ayuda para interpretarlo y fortalecer el marco teórico. La guía suma las preguntas C5 y C6, y cada guion, las preguntas A y B, con objetivos de interpretación y teoría. | Entrevistas al servicio de la interpretación y la teoría |
| 2 nov. | Encargo | Francisco respondió la invitación: pidió las preguntas y todo lo necesario para que le sea fácil responder. | Correo de respuesta con cuatro preguntas, el contexto y los resultados en el mismo texto, en los guiones de [Parada](../02_investigacion/entrevistas-expertos/guion-parada.md) y [Zamorano](../02_investigacion/entrevistas-expertos/guion-zamorano.md), porque el pedido no dice cuál de los dos respondió. | — |
| 2 nov. | Corrección | Ser más claro: dar más contexto sin abrumar, para que sea fácil de entender y responder. | El correo para Francisco se ordena en «Qué es Relevo», «Qué probé», «Qué encontré» y «Mis preguntas», con tres preguntas ligadas a resultados. | — |
| 2 nov. | Corrección | Contexto más breve en el correo para Francisco. | El contexto cabe en un párrafo de dos frases («En corto»), seguido de las tres preguntas. | — |
| 2 nov. | Consulta y corrección | Pedir alguna pregunta extra y comprobar que cada pregunta corresponda a lo que la persona sabe. | Dos preguntas opcionales para cada Francisco, apoyadas en sus publicaciones. La pregunta 1 de Zamorano se reformula: pedía explicar por qué recordar no bastó para empezar, un tema de la conducta que no es su campo. | — |
| 2 nov. | Corrección | Preguntas que aporten valor: leer la memoria, entenderla y preguntar lo que hoy no tiene. | Se releyó la v6 y las preguntas para Francisco apuntan a sus vacíos: el supuesto del lugar sin respaldo, qué evidencia lo mostraría, «recordar no basta» explicado solo con Fogg, «decisión renovada» sin cita, el control desde el teléfono, el gesto de dejar el objeto, la crítica de julio sobre el objeto y la tensión entre señal visual y sonora. Cada guion suma una tabla de qué aporta cada pregunta. | — |
| 2 nov. | Encargo | Una pregunta más para Francisco. | Pregunta 6 opcional: a Parada, qué cuenta como «recordar a tiempo» (cambia la lectura de 19 de 21 a 10 de 21); a Zamorano, qué pasos y socios llevarían el objeto de prototipo a producto (factibilidad, proveedores y actores). | — |
| 2 nov. | Corrección | Una pregunta más teórica, no de resultados, desde la especialidad de la persona. | La pregunta 6 se reemplaza: a Parada, cómo describir el fenómeno desde la cognición 4E (problema y respuesta en el entorno); a Zamorano, qué teoría tangible reciente reemplazaría a los textos de 1997. | — |
| 2 nov. | Decisión | Confirmó que el que respondió es Francisco J. Parada. | Correo final para Parada con seis preguntas (tres principales y tres opcionales), listo para enviar; estado actualizado en la carpeta de entrevistas. El correo de Zamorano queda en espera. | Entrevista con Parada |
| 2 nov. | Corrección | Verificar que Parada entienda de qué se habla y qué se le pregunta. | Se contrastó cada pregunta con sus líneas de investigación (UDP) y sus artículos: 2, 3, 5 y 6 caen en su campo; 1 y 4 se acotaron a la cognición situada y a la psicología cognitiva. El resumen ahora dice que el recuerdo se midió por lo que respondieron en la aplicación. | — |
| 2 nov. | Corrección y encargo | Canceló la revisión programada y pidió revisar otro apartado entero que siente flojo y poco fundamentado: todo lo que empieza a describir el proyecto. Pidió documentos fundamentados y leer cada referente de la memoria completo, pasarlo a Markdown para tener a mano los textos originales, con mucha rigurosidad. | [Fuentes de la memoria](../01_contexto_y_fuentes/fuentes-de-la-memoria/README.md): de las 78 referencias, 29 con texto completo, 26 páginas consultadas, 9 con solo el resumen y 14 sin acceso, cada una con su motivo; los textos quedan en una carpeta local que no se versiona, por derechos de autor. [Verificación](../01_contexto_y_fuentes/fuentes-de-la-memoria/verificacion-capitulos-1-a-6.md) de las 40 citas de los capítulos 1 a 6 y [fundamentación](../08_memoria/fundamentacion-capitulos-1-a-6-2026-11-02.md) con el diagnóstico y propuestas de redacción. La memoria no se modificó. | — |
| 2 nov. | Orden | «Termínalo». | Se cerró el trabajo con los documentos anteriores y se abrió un PR en borrador. | — |
| 2 nov. | Encargo | Subir al repositorio todo lo encontrado y dejarlo en Por hacer, sin actualizar la memoria, con un recordatorio de buscar las fuentes que faltaron por verificar. | [Por hacer, tarea 14](por-hacer.md#14-capítulos-1-a-6-fundamentar-lo-que-presenta-el-proyecto): los cambios de los capítulos 1 a 6, capítulo por capítulo, con las versiones de las fuentes y, en el punto H, las 23 fuentes que faltan, en dos prioridades. La memoria no se modificó. | — |
| 2 nov. | Encargo | Pidió leer la memoria y escribir un documento interno que explique cada decisión de diseño, en especial la cromática, la tipográfica y la de la aplicación, con los errores vistos y su solución, la usabilidad, la experiencia, la interfaz y el diseño gráfico, con los requisitos de la Universidad y APA 7. Autorizó usar su computador si hacía falta. | [Las decisiones de diseño de Relevo](../10_recursos_visuales/43_decisiones-de-diseno-2026-11-02.md), con las cifras de color, letra y áreas táctiles verificadas contra el código y las fuentes oficiales de Apple y Android. El computador no tenía carpetas compartidas con la nube, así que los descriptores de nivel de la rúbrica, que solo están ahí, quedaron pendientes | — |
| 3 nov. | Encargo | Preparar el correo para Francisco Zamorano. | Correo verificado contra su campo (interacción humano-computador, interfaces tangibles y TAMI) y contra la memoria v6: aclara que el objeto de la prueba fue un llavero comprado y que el recuerdo se midió por autorreporte; corrige dos paráfrasis de la memoria. Queda en su [guion](../02_investigacion/entrevistas-expertos/guion-zamorano.md). | — |
| 3 nov. | Encargo | Denis Parra respondió que tiene la agenda llena hasta mediados de diciembre y pidió un video o algo corto por correo; preparar el correo y todo lo que necesite, con preguntas que aporten desde su experiencia y sin explicar Relevo con tecnicismos. | Video de 53 segundos, sin sonido, con pantallas reales de la app, el modelo 3D del objeto (con la nota de que en la prueba se usó un llavero comprado) y los recuentos de la prueba. Correo con tres preguntas desde su trabajo publicado (recomendación, retroalimentación implícita y explícita, control de las personas) que apuntan a vacíos de la v6: el capítulo 3 no habla del sistema que elige qué viene después, y el criterio 3 se apoya en un argumento propio. Al revisar se corrigieron en los cinco guiones la frase del consentimiento, que seguía en usted, y verbos con tilde duplicada. Queda en su [guion](../02_investigacion/entrevistas-expertos/guion-parra.md#correo-con-las-preguntas). | Sin videollamada con Parra |
| 3 nov. | Corrección | Redactar el mensaje para Parra sin video. | El resumen del correo cuenta, sin términos técnicos, el problema, cómo se usa Relevo y la prueba de dos semanas; las tres preguntas se mantienen. El video queda en el repositorio, sin enviar. Está en su [guion](../02_investigacion/entrevistas-expertos/guion-parra.md#correo-con-las-preguntas). | Correo sin video |
| 3 nov. | Corrección | Reescribir las preguntas para Parra: bien formuladas, fáciles de entender, más directas y con valor teórico. | Cada pregunta tiene una o dos frases de contexto y pide algo para el marco teórico: el concepto que falta para explicar el sistema que elige qué viene después, el que explica la diferencia entre lo que se hace y lo que se declara, y las condiciones de un control real. Están en su [guion](../02_investigacion/entrevistas-expertos/guion-parra.md#correo-con-las-preguntas). | — |
| 3 nov. | Corrección | No pedir autores: la persona experta es la referencia. Preguntarle desde su conocimiento y revisar que cada pregunta sea de su especialidad. | Las tres preguntas piden la mirada de Parra: qué papel cumple el sistema que elige qué viene después, qué se gana y qué se pierde al partir de lo declarado, y qué hace útil el control. Cada una se contrastó en Crossref con su trabajo: recomendación secuencial (2022), retroalimentación implícita y explícita (2011) y control en sistemas de recomendación (2013, 2015 y 2016). | — |
| 3 nov. | Encargo | Una pregunta extra para Parra: si ha estudiado algo relacionado con Relevo y su percepción desde su experiencia. | Pregunta 4, abierta: qué aprendió de lo que haya estudiado de parecido y qué le parece prometedor y débil en Relevo. Está en su [guion](../02_investigacion/entrevistas-expertos/guion-parra.md#correo-con-las-preguntas). | — |
| 3 nov. | Corrección | En la pregunta 4, no hablar de Relevo y preguntar directamente por lo que ha aprendido; evitar nombrar Relevo, que no se entiende sin contexto, y explicarlo de otra forma. | El correo ya no nombra Relevo: habla de «mi proyecto» o «mi propuesta» y describe lo que hace. La pregunta 4 pregunta qué ha aprendido sobre ayudar a una persona a volver a decidir cuando un sistema elige por ella, tema de sus trabajos sobre control. | Correo sin el nombre del proyecto |
| 4 nov. | Consulta | Pidió leer el repositorio completo y entenderlo, para tener todo el contexto del proyecto. | Lectura de `main` y de las cinco solicitudes de cambio en borrador (PR #15 a #19), sin cambios en el proyecto. Dos observaciones para aclarar con el autor: el PDF enviado al profesor el 30 de octubre tiene texto que el borrador v6 del repositorio no tiene, y los datos del cierre de la prueba aún no están en `datos_sensibles/`. | — |
| 4 nov. | Encargo | Actualizar solo documentos, sin fusionar todavía las ramas a `main`, con trazabilidad de qué es cada cosa, para no perder trabajo ni repetir lo ya hecho. | [Estado del proyecto al 4 de noviembre](estado-del-proyecto-2026-11-04.md): dónde está cada cosa, qué contiene cada rama, los choques medidos al fusionarlas y cómo resolverlos, lo que ya existe, los pendientes que se repiten entre listas y lo que hay que aclarar. El README, el traspaso y los índices de gobernanza remiten a la v6 y a ese estado. Todo en la rama `estado-del-proyecto-2026-11-04`. | Sin fusionar a `main` hasta que el autor lo decida |
| 4 nov. | Corrección y encargo | Entregó el PDF de la memoria que editó y envió al profesor el 30 de octubre y pidió leerlo, pasar al Markdown lo que borró y cambió, verificar lo marcado en amarillo —nombres, citas y redacción— y arreglar lo anotado en Por hacer, porque la factibilidad y el diseño se sienten flojos; sin regenerar todavía el PDF ni el IDML. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) con sus ediciones, las erratas corregidas, la pregunta aprobada, las tareas 11 a 14 aplicadas, el diseño y la factibilidad reforzados y la declaración de IA completa; 16 137 palabras en los capítulos y 80 referencias, todas citadas. | D-153 |
| 4 nov. | Corrección | Pidió evitar en la memoria los términos propios y usar los de los autores; no hablar de lo que no se hizo, sino de lo que se hizo, de los logros y del análisis de avances y resultados, y menos tecnicismo y más análisis visual, a partir de un estudio reciente suyo que había que buscar en el repositorio. | El estudio es el documento 43 (rama `decisiones-de-diseno`). [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) sin términos propios, sin frases sobre lo que falta, con los resultados leídos contra los criterios, el avance del prototipo y el análisis visual del documento 43, con una figura nueva; 16 478 palabras y 82 referencias. | D-154 |
| 4 nov. | Encargo | Trabajar en la app y dejar su versión definitiva, la 1.0.0: ordenada, sin errores, sin código ni cosas viejas, con explicaciones claras, sin la prueba de 21 días —sin borrar los datos de la prueba del panel—, con el diseño final, todas las funciones, la revisión con los profesores de octubre y la mejor usabilidad. | La 1.0.0, en la rama local `android-1.0.0`: tres pantallas antes del primer relevo, el Tag buscado antes de sonar y el teléfono si no responde, «¿No tienes un Tag?», horas sin sonar, el relevo listo para después, la revisión del tiempo, el volumen y los textos del estudio, sin la prueba ni el reloj. Su contenido pasó a la [4.4](../06_desarrollo_y_factibilidad/app-android/version-4.4-la-version-actualizable-2026-11-05.md) el 5 de noviembre, y la rama se subió ese día, sin fusionar. | D-159 (en la rama local, D-153) |
| 4 nov. | Decisión | Respondió cuatro preguntas. Los datos se siguen registrando igual y quien estaba en la prueba los conserva. La app suena en el Tag, en el teléfono, que se llama «Notificación», y en un dispositivo de audio. Entran todas las mejoras propuestas de la Tabla 4. Se aplica el estudio de los textos, con la ruta llamada «Actividades». Pidió además quitar las animaciones del Tag, porque pueden dar una idea equivocada de cómo se ve, y registrar cada avance y decisión. | Consentimiento v14 sin la prueba, con los mismos datos. Sale el reloj. Horas sin sonar, relevo listo para después, límite breve y volumen. La guía del Tag, sin dibujos. | D-159 y D-160 (en la rama local, D-153 y D-154) |
| 4 nov. | Aclaración | Confirmó que él usaba el emulador mientras se probaba la 1.0.0: los cambios en las horas sin sonar, el volumen y el aura eran suyos. | La prueba de la primera vez desde cero, que pide borrar los datos de la app, quedó para cuando él termine. Sus datos se respaldaron antes de instalar. | — |
| 5 nov. | Encargo | Pidió buscar la versión más reciente de la app, que había llegado al repositorio como APK, instalarla y dejarla como la más reciente en este computador. | Es la 4.3, de la rama `android-4.0-rediseno` (D-158), que otra sesión subió el mismo día. La copia local quedó en esa rama, con `main` al día, y su APK se instaló en el emulador como «Relevo 4.3», aparte de la app principal y sus datos. La 4.3 parte de la 3.3: no incluye la 1.0.0, que sigue solo en este computador, en la rama `android-1.0.0`. | — |
| 5 nov. | Encargo | Pidió fusionar `main` en la rama de este estado (PR #20) y resolver sus choques. | Se fusionó `main` en `estado-del-proyecto-2026-11-04`. Solo chocó este registro: se conservaron las filas de ambos lados, por orden de hora. El [estado del proyecto](estado-del-proyecto-2026-11-04.md) suma lo que pasó después: D-153 y D-154 de la memoria y la rama de la 4.3. | — |
| 5 nov. | Encargo | Pidió leer el repositorio, el APK más reciente y la memoria, y trabajar en la app: dejar lo local y arreglar el diseño (menús, uso, navegación, notificaciones y color); explicar por qué unos íconos tenían color y otros no; revisar las frases de Inicio con el estudio de los textos; achicar la barra de navegación; ordenar la sección de actividades con los íconos con anillo del selector; un resumen de las actividades en Inicio que no juzgue; menos palabras; quitar el aura; los ajustes en Perfil con una tuerca, y un desenfoque progresivo arriba y abajo, como en iOS. Rediseño total, sin reciclar. Autorizó clonar el repositorio en su computador, sin usar la nube. | [Android 4.0](../06_desarrollo_y_factibilidad/app-android/version-4.0-rediseno-2026-11-05.md) en la rama `android-4.0-rediseno`: interfaz en papel y tinta, actividades en anillos, pestañas Inicio, Actividades y Perfil, Ajustes con tuerca, sin aura, desenfoque progresivo, textos y notificaciones más breves. | D-155 |
| 5 nov. | Corrección | Al revisar la 4.0, pidió revisar los íconos circulares, que no se veían simétricos; quitar mensajes como «Así suena Relevo», que no tienen sentido, y que no haya viudas. Fijó como estándar las pautas de Apple: microinteracciones y animaciones que se sientan bien al tocarlas, actuales y sin efectos triviales como el 3D. Todo debe responder a la memoria reciente, estar fundamentado y pensar en la comodidad de quien la usa, entendiendo antes cómo funciona cada cosa. Después autorizó el commit local, sin subirlo. | [Android 4.1](../06_desarrollo_y_factibilidad/app-android/version-4.1-anillos-textos-y-movimiento-2026-11-05.md): anillos simétricos, con colores de igual luminancia y los íconos en su centro óptico; sin notas de guía ni textos que narran la pantalla; sin viudas en toda la app; resortes, impulso y vibración según Apple; acciones y títulos alineados, e inventario de textos regenerado (1237 textos). Revisada en el emulador; commit local en la rama, sin subir. | D-156 |
| 5 nov. | Corrección | Pidió subir la rama a GitHub y abrir el APK en su Mac para verlo. Al verlo, pidió que «¿Qué te ayudó?» diga «Envíanos un comentario»; un desenfoque progresivo al nivel del de Apple; «¿Cómo empiezas la actividad?» en vez de «Para empezar» y «¿En qué lugar empieza?» en vez de «Dónde empiezas»; que agregar una actividad empiece por las predefinidas, con la opción de hacer una propia; un Inicio más atractivo, y «Creadas por ti» en vez de «Tuyas». Después autorizó el commit y subirlo a GitHub. | Rama `android-4.0-rediseno` subida a GitHub y emulador abierto con la 4.1. [Android 4.2](../06_desarrollo_y_factibilidad/app-android/version-4.2-comentario-preguntas-borde-e-inicio-2026-11-05.md): una sola fila para comentar, las preguntas del autor en toda la app, las predefinidas primero, un desenfoque variable como el de iOS e Inicio con la tarjeta de color de la memoria (Figura 15). Revisada en el emulador; commit subido a la rama. | D-157 |
| 5 nov. | Error | Reportó que en Ideas, «Leer manga» › «Preparar un relevo» no preparaba el relevo con esa idea, sino que hacía crearlo desde cero. Después autorizó el commit y subirlo a GitHub. | [Android 4.2.1](../06_desarrollo_y_factibilidad/app-android/version-4.2.1-preparar-desde-una-idea-2026-11-05.md): la guía del primer relevo forzaba el paso 1; ahora una idea, una actividad o un paso abren en lo que falta. Al revisarlo se encontró que preparar con un relevo contando lo pasaba a borrador sin avisar; ahora se espera a que termine, como en «Paso a paso». Commit subido a la rama. | D-157 (corrección) |
| 5 nov. | Corrección | Pidió abrir el APK para probarlo. Al probar la 4.2.1, pidió arreglar las sugerencias absurdas con un catastro de palabras clave y asociaciones, rotuladas «Sugerencias»; corregir «¿Dónde suena?» (el lugar parecía una opción, «En tu Tag» sonaba raro, no todo necesita subtítulo, el reloj no debía ser opción y «En el teléfono» debía ser «Notificaciones»); «Suena en tu teléfono»; varios relevos activos; un desenfoque de 100 a 0; «Envíanos un comentario» en Ayuda y Ajustes en Perfil; editar una actividad en una ventana con opciones relacionadas y un campo debajo; íconos por categoría, más íconos y un pulso con degradado en la categoría; una píldora que se vea deslizar, sin fundidos; una pantalla de carga con el logo animado; textos claros; que el desplazamiento no pase al paso siguiente; intereses ordenados; «Cómo usar el Tag» solo si se pide; elegir apps en Perfil; actualizar o quitar el video, y elegir el sonido en las preferencias, con fundamento en estudios. Pidió documentar sus cambios y decisiones. | Emulador abierto con la 4.2.1. [Android 4.3](../06_desarrollo_y_factibilidad/app-android/version-4.3-sugerencias-relevos-y-sonido-2026-11-05.md): catastro de 34 conceptos, 13 íconos nuevos, varios relevos activos, borde de 100 a 0, píldora con resorte, marca animada al abrir, hoja de opciones al editar, cuatro sonidos en Ajustes y sin video. | D-158 |
| 5 nov. | Corrección | Al revisar la 4.3, pidió quitar frases como «Tu Tag» y el exceso de «tu» («Perfil y ya»); decir «Dispositivo de audio» en vez de parlante; sugerencias concretas, como elegir la película, el video o el libro, en vez de «Elegir qué ver»; descartar el ícono de escalera, y seguir afinando el diseño y la usabilidad. Después autorizó el commit y subirlo a GitHub. | Textos sin posesivos salvo «Suena en tu teléfono»; salidas «Tag», «Dispositivo de audio» y «Notificaciones»; sugerencias que nombran el objeto; «Pasos» con bandera y primer paso con el ícono de inicio. [El sonido de Relevo](../06_desarrollo_y_factibilidad/app-android/sonido-de-relevo-2026-11-05.md), con 26 referencias y [muestras para escuchar](../06_desarrollo_y_factibilidad/app-android/sonidos/README.md). Revisada en el emulador; commit subido a la rama. | D-158 |
| 5 nov. | Encargo | Indicó que la 4.3, la que hizo en su Mac, es la versión buena y que sus cambios tienen prioridad; lo relevante de la 1.0.0 debía sumarse a ella, para que la 4.3 fuera la versión que se puede actualizar. | [Android 4.4](../06_desarrollo_y_factibilidad/app-android/version-4.4-la-version-actualizable-2026-11-05.md), en la rama `android-4.4`: el diseño y los textos de la 4.3, con lo de la 1.0.0. Sale la prueba y el consentimiento pasa a la v14. Entran la primera vez corta, el Tag con el teléfono como respaldo, «¿No tienes un Tag?», las horas sin sonar, el volumen, «Dejarla lista», la revisión del tiempo y la guía del Tag sin dibujos. [APK](../06_desarrollo_y_factibilidad/app-android/releases/relevo-android-4.4-2026-11-05.apk) con el paquete y la firma de siempre y Supabase configurado: se instala encima de la app de cada persona. 90 pruebas automáticas; probada en el emulador sobre los datos del autor, que quedaron idénticos. | D-159, D-160 |
| 5 nov. | Decisión | Autorizó subir la 4.4 a GitHub como rama nueva. | Rama `android-4.4` en GitHub, sin fusionar con `main`. | D-159 |
| 5 nov. | Encargo | Pidió subir al repositorio la clave de firma y la configuración de Supabase, para tener todo, aunque el repositorio sea público. | La clave de firma en `app-android/firma/` y la dirección y la clave publicable de Supabase en `app-android/relevo.properties`. La compilación las usa sola, así que el Mac compila una versión actualizable que envía datos. Se subió también la rama `android-1.0.0`, sin fusionar. Compilación verificada sin Supabase en `local.properties`: mismo paquete, misma firma y 90 pruebas. | D-161 |
| 6 nov. | Consulta | Denis Parra respondió el correo: analizar su respuesta y decir cómo valida lo que hace Relevo. | [Ficha](../02_investigacion/entrevistas-expertos/ficha-parra.md) con su matriz de análisis. Como opinión experta, y no como evidencia de efecto, respalda el problema (las plataformas entrenan con lo que la persona hace porque sirve a su objetivo de tiempo y publicidad), el porqué del criterio 1 y, en parte, los criterios 3 y 6. No valida que Relevo funcione, ni el objeto ni el lugar; la pregunta 1 no se entendió. Autorizó la cita con su nombre. | Falta enviarle el párrafo antes de usarlo |
| 6 nov. | Consulta | ¿La respuesta de Parra sirve como la validación con un experto que pide el ramo, o conviene buscar otro perfil? Propone dejar las consultas como preguntas por correo, porque una entrevista es más invasiva. | Cuenta a medias: la matriz de pase (6.2) acepta validaciones con expertos y la rúbrica valora la colaboración interdisciplinaria, pero Parra respaldó el razonamiento y no evaluó la propuesta ni el objeto. Recomendación: sumarle una pregunta de juicio al enviarle el párrafo, enviar hoy el recordatorio con preguntas por correo a Zamorano y Parada, y buscar perfiles de diseño si el lunes 9 nadie responde. La evidencia de 6.2 suma la consulta. | Por confirmar: consulta por correo en vez de entrevista |
| 6 nov. | Encargo | Buscar otra persona experta que ayude a validar la propuesta más que su teoría: perfiles, correos y mensajes redactados. | Tres perfiles en Chile, con su correo comprobado en fuentes oficiales o artículos de 2025 y 2026: Daniela Quiñones (PUCV, experiencia de usuario), Francisco J. Gutiérrez (Universidad de Chile, interacción humano-computador) y Macarena Valenzuela-Zubiaur (UTEM, diseño industrial). Un [correo](../02_investigacion/entrevistas-expertos/correos-de-validacion.md) para cada una, con una pregunta de juicio sobre la propuesta y dos de su especialidad. Los correos electrónicos quedan fuera de GitHub. | Consulta por correo, sin entrevista |
| 6 nov. | Corrección | Quitar frases como «En corto», el plazo, «dos o tres líneas», la oferta del video y el envío del párrafo, y revisar que el contexto del proyecto se entienda para que nadie deje de entender las preguntas. | Los tres [correos](../02_investigacion/entrevistas-expertos/correos-de-validacion.md) explican paso a paso cómo funciona la propuesta, cómo se apaga el aviso y qué se midió; cada pregunta usa solo lo que el correo ya contó, y se precisaron cinco preguntas. | — |
| 6 nov. | Corrección | No sirve decir que el objeto es un llavero Bluetooth, y dejar el objeto junto al libro necesita contexto: la persona quiere leer, pero el teléfono está hecho para que siga y nunca logra leer; pone el objeto junto al libro o en el punto clave para empezar. Explicar mejor y con menos tecnicismos. | Los tres [correos](../02_investigacion/entrevistas-expertos/correos-de-validacion.md) cuentan esa situación y luego cómo ayuda la propuesta, sin el llavero, la placa ni los milímetros; se simplificaron cuatro preguntas. | — |
| 6 nov. | Corrección y encargo | El proyecto parte de situaciones comunes, con un ejemplo. La persona registra que quiere volver a leer, marca las aplicaciones que consumen su tiempo y elige un lugar relacionado con la actividad, como el velador junto al libro. Más preguntas, fáciles de entender, del área de cada persona y que ayuden a validar. | Los tres [correos](../02_investigacion/entrevistas-expertos/correos-de-validacion.md) toman ese contexto y pasan de tres a cinco preguntas: juicio de la propuesta, tres de su especialidad y la única cosa que cambiarían. | — |
| 6 nov. | Pregunta | Preguntó cómo justificar que Relevo hizo sus propios íconos en vez de usar los de otros, propuso investigar íconos y luego hacer los propios, más refinados, al estilo de ChatGPT, y planteó que los íconos responden a lo que querían recuperar sus usuarios. | [Por qué Relevo tiene íconos propios](../10_recursos_visuales/43_por-que-iconos-propios-2026-11-06.md): las 19 actividades de la app vienen de P1–P8, cada una con su fuente; Material Symbols ya tenía equivalentes genéricos de casi todas, así que la razón es otra: lo propio de Relevo, la cercanía con lo que se nombró, una sola voz y las licencias. Comparación con ChatGPT, Material y SF Symbols; propuesta de refinamiento sin aplicar; texto para la memoria. Precisión: los datos sostienen «lo que querían hacer», no «recuperar». | — |
| 6 nov. | Encargo | Pidió continuar: los íconos hay que saber justificarlos y diseñarlos respondiendo a lo que solicita la app. | [Íconos que responden a lo que pide la app](../10_recursos_visuales/44_iconos-desde-lo-que-pide-la-app-2026-11-06.md): inventario del código (96 de 117 íconos en uso; actividades desde 17 px), cinco reglas y once íconos rehechos, cada uno con su porqué. Salen el lápiz repetido en tres significados, los pares idénticos y los dibujos que decían otra cosa. Las actividades se dibujan con el objeto con que empiezan, como lo sugiere la app. En la app, en la rama local `iconos-propios`. | D-162 |
| 6 nov. | Decisión | Autorizó subir la rama de los íconos a GitHub. | Rama `iconos-propios` en GitHub (8588c3d), sin fusionar. | D-162 |
| 6 nov. | Corrección | Aclaró que los íconos no se copiaron a ChatGPT: ChatGPT se basa en íconos de código abierto, y esa es la inspiración de Relevo. | [Documento 43](../10_recursos_visuales/43_por-que-iconos-propios-2026-11-06.md): la inspiración es la familia de íconos abiertos (Feather y Lucide, Material Symbols y el set que OpenAI publicó con licencia MIT). Al revisar la página de ChatGPT, sus íconos son propios; lo abierto es el set que OpenAI publicó. | D-162 |
| 6 nov. | Encargo | Pidió más palabras y frases clave para los relevos personalizados, y documentarlas todas. | El catastro pasa de 322 a 634 palabras y de 20 a 121 frases, con el español de Chile; [catastro de palabras clave](../06_desarrollo_y_factibilidad/app-android/textos/catastro-de-palabras-clave.md) generado desde el código. | D-163 |
| 6 nov. | Corrección | Los temas claro y oscuro se ven demasiado amarillentos; propuso cambiarlo un poco. Pidió que «Hola, nombre» lleve el degradado del relevo activo, y arreglar el selector de íconos, donde el color quedaba pegado si se elegía otro durante la animación. | [Android 4.5](../06_desarrollo_y_factibilidad/app-android/version-4.5-colores-saludo-y-palabras-2026-11-06.md): neutros con un 40 % de su croma y los mismos contrastes; saludo en el degradado del anillo, con contraste de 3:1; la familia que pierde el pulso vuelve a la tinta. 93 pruebas; probada en el emulador sobre los datos del autor, que quedaron idénticos. | D-163 |
| 6 nov. | Corrección | Precisó que la inspiración de los íconos es Lucide, no ChatGPT. | [Documento 43](../10_recursos_visuales/43_por-que-iconos-propios-2026-11-06.md): Lucide como inspiración, con sus reglas (retícula de 24, línea de 2, uniones y puntas redondas, esquinas de 2 y 1 px, 2 px entre elementos, peso parejo, poco detalle) y cómo las sigue Relevo; la comparación pone a Lucide en lugar de ChatGPT. | D-162 |
| 6 nov. | Decisión | Indicó que siempre se suba el trabajo a GitHub, sin preguntar. | Cada tarea termina con commit y push de su rama. Fusionar con `main` sigue necesitando su indicación. | — |
| 6 nov. | Encargo | Pidió una actualización para quienes ya usaban Relevo: al abrir la versión nueva verán una encuesta sobre el rediseño y lo demás. Aparece al activar un relevo o tras un minuto de navegación, y una sola vez. | [Android 4.6](../06_desarrollo_y_factibilidad/app-android/version-4.6-encuesta-del-rediseno-2026-11-06.md): seis preguntas que se pueden saltar, dos del UMUX-Lite. Aparece solo para quien ya usaba Relevo, al activar un relevo o tras un minuto sumado entre aperturas, sobre las pestañas y una vez. Las respuestas van a `relevo_answers` y el panel las nombra. 97 pruebas; probada en el emulador sobre los datos del autor, restaurados idénticos antes de reconectar. | D-164 |
| 6 nov. | Encargo | Pidió analizar todo y registrar, de forma técnica y simple, cómo funciona la app: conexiones, cómo se conecta, cómo envía señales, cómo recibe datos, cómo funciona Supabase y cómo se hizo cada cosa. | [Cómo funciona Relevo por dentro](../06_desarrollo_y_factibilidad/app-android/como-funciona-relevo-2026-11-06.md): se leyó el código de la 4.6 (76 archivos, unas 15.800 líneas), el manifiesto, el esquema y el panel, y se revisó la estructura de la base real, sin leer datos de participantes. Cubre las piezas, los permisos, el recorrido de un relevo, Tiempo de uso, el sonido y el Tag por Bluetooth, lo que guarda el teléfono, Supabase (sesión anónima, REST, nueve tablas con RLS, Realtime), el panel, la compilación, la línea de decisiones y los límites. | — |
| 7 nov. | Encargo | Preguntó si había alguna tarea pendiente que se pudiera tomar, que no fuera la memoria, y pidió hacerla. | Se eligió la revisión de la app que quedaba pendiente desde la 4.4: la primera vez desde cero, la encuesta, la letra grande y TalkBack. Se revisó en una copia aparte, sin conexión. | D-165 |
| 7 nov. | Encargo | Pidió terminar esa revisión. | [Android 4.6.1](../06_desarrollo_y_factibilidad/app-android/version-4.6.1-revision-de-la-primera-vez-2026-11-07.md): las palabras ya no se parten en la cuadrícula y el velo de las hojas se lee «Cerrar». La encuesta aparece al activar y no en una instalación nueva, y todo se lee con letra grande. 97 pruebas; la copia de prueba se desinstaló sin enviar datos. Queda para el autor: pedir el Bluetooth solo al buscar el Tag. | D-165 |
| 7 nov. | Corrección | Señaló textos que confunden: «Deja de contar» (¿contar qué?), «Suena en tu teléfono» en vez de «sonará», «Batería» sin decir de qué, «el perfil» y «Ej.: leer 10 páginas» (¿de qué?). Pidió corregir ese tipo de fallas en toda la app. | [Android 4.6.2](../06_desarrollo_y_factibilidad/app-android/version-4.6.2-textos-claros-y-bluetooth-2026-11-07.md): cinco reglas aplicadas en 48 lugares; «contar» siempre dice «el tiempo en tus apps», lo que aún no pasa va en futuro, «tu perfil», «leer 10 páginas de un libro», «Batería del teléfono». El consentimiento no se tocó. | D-166 |
| 7 nov. | Decisión | Decidió que el permiso de Bluetooth se pida al tocar un botón relacionado con el Tag. | El permiso ya no aparece al entrar a «¿Dónde suena?»; aparece al tocar «Buscar el Tag». Al revisarlo se arregló además el aviso permanente del primer relevo, que quedaba oculto. 97 pruebas y revisión en una copia aparte, sin conexión. | D-166 |
| 7 nov. | Encargo | Preguntó si quedaba algún detalle por arreglar y pidió dejar la app lo más pulida posible. | [Android 4.6.3](../06_desarrollo_y_factibilidad/app-android/version-4.6.3-pulido-2026-11-07.md). Se recorrió la app en una copia aparte, sin conexión, con tema oscuro y letra al 200 %. Se arregló la señal que sonaba dos veces si la app se abría justo al cumplirse el tiempo. También se alinearon Permisos, las horas sin sonar dan la vuelta, la barra de pestañas cabe con letra grande y se corrigieron cinco textos. 99 pruebas. | D-167 |
| 8 nov. | Encargo | Pidió revisar todos los anexos y dejarlos listos para un documento de Word: directos, sin sobreexplicar y con su forma de escribir; no como unas disculpas, sino como anexos que recopilan lo más relevante. | Los [anexos A a I](../08_memoria/anexos/README.md) quedan como recopilaciones directas —decisiones y logros primero, límites una sola vez—, alineadas con la memoria v6, y cada Markdown pasa a ser la fuente de su anexo. El [Word](../08_memoria/anexos/anexos-relevo.docx) sigue la pauta de tesis de la Biblioteca (carta, Arial 12, interlineado 1,5), con los estilos de título de Word, índice automático, tablas y figuras en APA 7. El [PDF](../08_memoria/anexos/anexos-relevo.pdf) pasa de 94 a 67 páginas. El Anexo D suma lo que la app 4.4 ya resolvió de la Tabla 4, y el Anexo G registra las versiones hasta la 4.6.3. | D-168 |
| 8 nov. | Corrección | Pidió que los anexos no se diseñen: son formales, como un documento común, según las pautas de la universidad y con el logo de la universidad. | El [Word](../08_memoria/anexos/anexos-relevo.docx) queda como documento formal de la pauta de la Biblioteca —negro, Arial 12, estilos de Word y tablas de bordes simples—, con la portada de la pauta y el logo de la Escuela de Diseño UDP. El [PDF](../08_memoria/anexos/anexos-relevo.pdf) es el mismo Word exportado, de 102 páginas carta, con las páginas en el índice. Las figuras pasan a negro sobre blanco, y se retiran el HTML y el PDF diseñado. | D-169 |
| 8 nov. | Corrección | Revisó los anexos y pidió: sin códigos («Persona 1» en vez de P1), sin mencionar el repositorio en ningún lugar, sin el «testigo», «wireframes» en vez de láminas, «referentes» en vez de fuentes en lo visual, explicar los «papeles» y la «piedra», «degradados» en vez de cielos, revisar si «tecnología calma» es el nombre real y usar menos «elegido». Corrigió la declaración de IA: la investigación y la memoria son suyas; la IA lo ayudó con errores, repeticiones y palabras que podían confundir; Claude Code desarrolló la app desde sus prototipos, ideas, bocetos y wireframes de Figma y ayudó a leer y ordenar su proceso, y la IA ayudó a elaborar un modelo 3D con sus especificaciones. Pidió un referente famoso de revisión con IA, decir que la IA permitió optimizar el tiempo y ahorrar recursos, y quitar la clasificación de la encuesta, las alternativas visuales, los resguardos y el registro de pedidos. Preguntó si «el autor» es la forma de nombrarlo y pidió que se le pida lo que falte. | Los nueve anexos quedan sin códigos ni menciones al repositorio y con palabras claras; el Anexo E sigue su declaración, con Springer Nature como referente para revisar la redacción. El Word y el PDF se regeneraron, con 101 páginas. | D-170 |
| 8 nov. | Decisión y corrección | Confirmó que «el autor» está bien si así se usa académicamente, también en la UDP; dejó los *wireframes* originales de agosto; pidió quitar del Anexo B la codificación con IA, porque no es necesaria y no fue del todo así, y aplicar en la memoria las correcciones de los anexos, sin errores, leyéndola completa antes de modificarla y reportando los cambios. | El Anexo B ya no menciona la IA. La [memoria v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) sigue la nueva declaración de IA, con Springer Nature como referente; nombra la *calm technology* con su término original; quita la clasificación con IA de la encuesta y las remisiones al registro de decisiones; usa palabras más claras; corrige un recuento del criterio 1 —seis personas, no tres— y pone al día la lista de anexos. Pasa a 16 560 palabras; la versión diseñada no se regeneró. | D-170 |
| 8 nov. | Corrección | Pidió poner bien las repreguntas, porque rótulos como «Repregunta — conciencia temporal:» no se entienden, y hablar de todo lo visual con terminología de diseñador: no son fuentes ni texto, es tipografía, es paleta cromática. | Las 31 repreguntas del [Anexo A](../08_memoria/anexos/anexo-a-entrevistas.md) se escriben como frases, sin inventar la pregunta textual, que no se conservó. El Anexo H y la [memoria v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) hablan de tipografía, escala tipográfica, cuerpo, interlineado y paleta cromática. El Word y el PDF se regeneraron. | D-170 |
| 8 nov. | Encargo y corrección | Pidió incluir en el anexo que la app asocia palabras clave a actividades y sugerencias, mejorar la portada copiando una referencia de la UDP y corregir los errores de formato. | El [Anexo G](../08_memoria/anexos/anexo-g-android.md) suma la parte G.6 y la Tabla G10, con las 34 actividades que la app reconoce desde la 4.3, sus palabras clave y lo que sugiere. La portada copia la de ejemplo de la Biblioteca UDP, con su logo y sus alturas. Se suman los índices de tablas y de figuras; las tablas reparten mejor el ancho; las figuras altas ya no dejan páginas casi vacías, y los extranjerismos van en cursiva. El Word y el PDF se regeneraron, con 106 páginas. | D-170 |
| 8 nov. | Consulta | Leer la versión más reciente de la memoria, analizarla y evaluarla según la rúbrica oficial, como si fuera la comisión. | [Evaluación](../08_memoria/evaluacion-como-comision-v6-2026-11-08.md) de la v6 del 4 de noviembre: nota orientativa cercana a 5,6; decisiones de diseño y formulación sólidas; la tesis del lugar sin evidencia hasta informar la semana con el teléfono, el objeto sin imprimir y 20 figuras por insertar. La matriz de pase se actualizó en 5.1, 5.2 y 8.1. | — |
| 8 nov. | Consulta | ¿Cuánto vale la defensa si expone mal y nervioso? | Según el instructivo, el examen dura 50 minutos (15 de exposición, 30 de preguntas y 10 de evaluación), la comisión evalúa con la rúbrica y la nota final combina la nota de proceso del profesor y la de la comisión, sin porcentaje publicado; ajustarse al tiempo es parte de la evaluación. Se sumó a Por hacer preguntar la ponderación. | — |
| 8 nov. | Consulta | ¿Qué pasa si responde mal gran parte de las preguntas del examen, y cuánto valen? | Las preguntas no tienen puntaje propio: la comisión pone una nota con la rúbrica a todo el trabajo, y las respuestas pesan en cómo juzga cada criterio. Cuánto baja la nota no está definido, y la ponderación entre la nota de proceso y la de la comisión queda por preguntar. Un límite reconocido con honestidad no es una mala respuesta. | — |
| 8 nov. | Consulta y corrección | Entiende que los profesores guía no tienen peso en el examen final. | Confirmado en el reglamento (art. 16): el profesor del curso tiene voz y no voto; la nota la ponen los tres miembros con voto (art. 20), con 4,0 para aprobar (art. 21). Corrige lo dicho antes a partir del instructivo. Se sumó al documento de criterios oficiales y se resolvió la tarea de Por hacer. | — |
| 8 nov. | Consulta | ¿Cómo se compone el examen de título? | Resumen desde el reglamento (arts. 15 a 26), el instructivo 2026 y la rúbrica: pase y memoria antes; exposición, preguntas y evaluación a puerta cerrada; nota de tres miembros con voto según la rúbrica (20, 40 y 40 %); 4,0 para aprobar; 60 % de la nota de titulación; ficha del proyecto después. | — |
| 8 nov. | Consulta | ¿Qué pasa si saca un 3,0 en Proyecto de Título con un 5,2 en Seminario? | Reprueba Proyecto de Título: se exige 4,0 en el examen (art. 21) y el 5,2 no compensa; la ponderación de 40 y 60 % (art. 26) solo se calcula con ambos aprobados. Puede volver a inscribirlo hasta dos veces u optar por otra modalidad (art. 25), y la comisión puede prorrogar el examen hasta 30 días (art. 22). | — |
| 8 nov. | Consulta | El profesor dice que fabricar un objeto desde cero es un esfuerzo innecesario: ¿es útil, si todos los Tag sirven? | Recomendación: no fabricar electrónica ni un aparato propio; diseñar un porta Tag que reciba un Tag completo, sin abrirlo, como pidió la revisión del 28 de octubre. Resuelve el botón que no se encontraba, da un objeto para el examen y la marca, y cuesta poco. La hipótesis depende del lugar y el sonido, no de la carcasa. Decide el autor. | Por decidir |
| 8 nov. | Consulta | ¿Es necesario imprimir el objeto o basta con diseñarlo? | No es obligatorio: la matriz de pase acepta un prototipo que «represente, simule o demuestre» y documentación con planos o renders, y el reglamento admite apoyo tridimensional u otro. Recomendación: imprimir una unidad si cuesta poco, porque confirma que calza y da algo que mostrar; si no, presentarlo como diseño, con medidas reales del Tag y sin afirmar que se probó. | Por decidir |
| 9 nov. | Corrección | Pidió eliminar de la marca las referencias a luz o aura, de todos los lugares posibles, y hablar aún más de cómo se construye el logo y en qué se basa. | El [Anexo H](../08_memoria/anexos/anexo-h-identidad.md) y la [memoria v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) hablan de cuatro círculos, de la versión con degradado y del color de la personalización. El logo se explica en siete pasos, con las medidas de sus archivos y una figura nueva, más su logotipo, sus versiones y en qué se basa, con Slack (2019) como referente de las formas planas. El Word y el PDF se regeneraron. | D-171 |
| 9 nov. | Decisión | Dejar como historia del proceso los documentos de trabajo de la marca —el [documento de marca del 25 de octubre](../10_recursos_visuales/42_marca-relevo-2026-10-25.md) y las herramientas de exploración de color— con sus nombres de entonces, en vez de quitarles también la luz y el aura. | Se mantienen sin cambios; la corrección vale para los anexos y la memoria. | D-171 |
| 9 nov. | Corrección | Señaló que los títulos de los anexos que empiezan con «los», «las» o «el» parecen informales —«La tipografía» debe ser «Tipografía», y «El logo», «Logo»— y que formas como «tus», «lo» y «el» en los rótulos se sienten raras. | Los títulos de secciones, tablas, figuras y columnas de los nueve [anexos](../08_memoria/anexos/README.md) son frases nominales, sin artículo al comienzo; las partes de un relevo se nombran tiempo, primer paso, lugar y decisión, y los textos que se aplicaron, como el consentimiento, se citan con su redacción original. El Word y el PDF se regeneraron. | D-172 |
| 9 nov. | Decisión | Aplicar también a la memoria v6 los títulos y rótulos formales de los anexos. | La [memoria v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) cambia 17 títulos de sección y el del capítulo 11, 16 títulos de tablas y figuras, 11 rótulos de párrafo y sus esquemas; la paleta cromática nombra sus partes como el logo. Los cambios están en las [notas de la v6](../08_memoria/notas-del-borrador-v6-2026-10-28.md). | D-172 |
| 9 nov. | Pedido | Revisar todas las citas y fuentes en APA 7 y comprobar que se puede acceder a cada una; con autorización para lo que haga falta y, si algo bloquea, intentarlo o pedírselo al autor. | La [verificación](../08_memoria/verificacion-de-referencias-2026-11-09.md) revisó 107 obras de la memoria v6 y los anexos: todas existen y sus citas coinciden. Se corrigieron el orden de las obras sin fecha, las letras de año, las patentes, FocuShift, Raya, la norma ISO, iniciales, fechas y direcciones, y se regeneraron el Word y el PDF de los anexos. Las verificaciones anti-bot no se forzaron; quedan dos enlaces y la edición de Norman para el autor. | D-173 |
| 9 nov. | Decisión | Reescribir la ficha de Screenless con lo que muestra hoy la portada de su sitio. | La ficha del [Anexo C](../08_memoria/anexos/anexo-c-referentes.md) describe el bloqueo por horarios, el desbloqueo al acercar el teléfono, el modo para padres, el precio de 45 euros y la versión para Android anunciada; la referencia de la memoria y del anexo cita la portada. Se regeneraron el Word y el PDF de los anexos. | D-173 |
| 9 nov. | Pedido | Avisó que el registro de la tesis de Smits tampoco le carga y pidió que la IA revise la página legal y los datos de Norman. | La tesis de Smits se cita por su copia en Internet Archive, que confirma sus datos. La copia de Norman que se leyó, la misma de agosto, es la edición de Basic Books de 2002: trae su prefacio, aunque no la página legal, y sus páginas 73 y 103 dicen lo que cita la memoria; la cita pasa a Norman (1988/2002). | D-173 |
| 9 nov. | Pedido | Mejorar la portada de los anexos: ordenarla mejor y controlar los pesos visuales. | La [portada](../08_memoria/anexos/anexos-relevo.pdf) agrupa los datos en tres bloques —título, autoría e institución con la ciudad y el año al pie—, deja el título en negrita como único énfasis, achica el logo, parte las líneas largas en dos de largo parecido y pone la ciudad y el año en Arial 11, con el año solo, como pide la pauta. | D-174 |
| 9 nov. | Pregunta | Preguntó qué tareas quedan pendientes y si falta algo para entregar la memoria. | Se respondió en la conversación: lo principal son los resultados del cierre de la prueba, que la memoria marca como pendientes, y además las decisiones sobre el objeto y la versión de la app, la memoria diseñada con el texto final y la presentación del Pase. | — |
| 9 nov. | Encargo | Pidió llevar a la app la encuesta y la entrevista finales del cierre de la prueba, solo para quienes ya la usan, al abrirla o desde Ajustes si no la responden, con todo guardado en Supabase. | [Android 4.7](../06_desarrollo_y_factibilidad/app-android/version-4.7-cierre-de-la-prueba-2026-11-09.md): las preguntas del instrumento de cierre, en cuatro partes y con sus mismas claves, en `relevo_answers`. Aparecen al abrir la app una vez y después quedan en Ajustes. 104 pruebas, revisión en una copia aparte sin conexión y dos errores corregidos. | D-175 |
| 9 nov. | Pregunta y encargo | Preguntó si el instrumento de cierre estaba actualizado, porque recordaba una entrevista más reciente, y pidió que esté integrado en la app, que se suba a Supabase y que se vea en el panel de Relevo, sin perder ningún dato ni respuesta. | El del 28 de octubre es el más reciente para las personas de la prueba; lo del 2 de noviembre es la guía de los profesores y la entrevista a expertos. [Android 4.7.1](../06_desarrollo_y_factibilidad/app-android/version-4.7.1-cierre-sin-perder-respuestas-2026-11-09.md): el cierre muestra siempre todas sus preguntas. El panel muestra el cierre por persona, y su artefacto en claude.ai se publicó de nuevo. En Supabase no se borró nada. | D-176 |
| 9 nov. | Decisión y encargo | Aceptó ajustar la entrevista final del cierre a la guía de sus profesores. | [Entrevista de cierre del 9 de noviembre](../07_validacion/instrumentos/entrevista-de-cierre-2026-11-09.md): diez preguntas abiertas, en embudo y con una pregunta final proyectiva. [Android 4.7.2](../06_desarrollo_y_factibilidad/app-android/version-4.7.2-entrevista-segun-la-guia-2026-11-09.md) la trae en dos pantallas, con claves por tema, y guarda lo escrito aunque se cierre a medias. El panel la muestra y se publicó de nuevo. 106 pruebas. Queda actualizar el Anexo I. | D-177 |
| 10 nov. | Encargo | Entregó la copia del correo de Denis Parra, del 4 de noviembre, y avisó que el 11 de noviembre entrega la entrevista final con las personas, según su uso de la app, y los resultados finales de la prueba y de la semana solo con notificaciones; pidió anotarlo todo. | La [ficha de Parra](../02_investigacion/entrevistas-expertos/ficha-parra.md) tiene la fecha del correo, y la cita la usa; las citas coinciden con la copia, y el texto completo quedó fuera de GitHub. La [tarea 6](por-hacer.md#6-semana-solo-con-notificaciones-cierre-y-comparación) espera los datos del 11 de noviembre. | — |
| 10 nov. | Consulta | Qué queda pendiente: mañana se cierra todo, porque a las 23:30 sube la memoria. | Lista para el 11 de noviembre: con los datos del cierre, los resultados caso por caso sin los dos «por confirmar», el Anexo I con la entrevista nueva, Parra en el capítulo 3 y el criterio 1, y las correcciones de la evaluación como comisión; después, juntar las ramas en una sola, con su autorización, generar el PDF y los anexos. Se le preguntó si mañana es la entrega oficial, que el calendario fija el 2 de diciembre a las 12:00. El cuerpo de la memoria tiene unas 16.500 palabras, dentro del límite. | — |
| 10 nov. | Respuesta | La subida de mañana a las 23:30 es una entrega previa, no la oficial. | El [calendario de cierre](por-hacer.md#calendario-de-cierre) suma la entrega previa del 11 de noviembre; la oficial sigue el 2 de diciembre a las 12:00. | — |
| 10 nov. | Decisión y encargo | Subir por ahora solo los textos a `main`, juntando las ramas, sin generar el PDF ni otros archivos, y registrar los cambios. | Entraron a `main` siete ramas de textos: el estado al 4 de noviembre, los anexos formales y las rondas 10 a 13 de la memoria v6, las entrevistas a expertos, las tareas 11 a 14, la pregunta alineada y el documento 43. Los choques solo fueron de registros e índices y se conservaron ambos lados. Quedaron fuera la app (`android-4.6`) y los íconos propios. No se generó ningún archivo. Detalle en la [fusión de los textos](fusion-de-textos-en-main-2026-11-10.md). | — |
| 10 nov. | Decisión | Juntar también la app en `main`, si es la versión más reciente. | Es la 4.7.2 (`versionCode` 63); ninguna otra rama pasa de la 4.5. Entró a `main` con los íconos propios, la entrevista de cierre del 9 de noviembre y las decisiones D-155 a D-167 y D-175 a D-177; el registro de decisiones queda completo, de D-001 a D-177. La carpeta de la app quedó idéntica a la de la rama, así que vale su verificación: 106 pruebas. No se generó ningún archivo. Detalle en la [fusión](fusion-de-textos-en-main-2026-11-10.md#segunda-fusión-la-app-472). | — |
| 10 nov. | Encargo | Entregó los relevos finales de las tres personas —solo falta la entrevista con ellas— y pidió capturas de la versión más reciente de la app, actualizar los anexos si hacía falta, dejar listos los pendientes y decirle qué queda. | Los datos se unieron sin nombres. Con el Tag coinciden con lo ya informado; con el teléfono, del 21 de octubre al 8 de noviembre, recordaron igual, pero notaron el aviso tarde o no lo notaron en 10 de 21 respuestas. La memoria suma la Tabla 4 y la lectura del tercer supuesto, y ya no tiene datos por confirmar; el Anexo I suma la entrevista según la guía y los resultados por persona, y el Anexo G, la versión 4.7.2 con sus capturas. | — |
| 10 nov. | Datos | Confirmó su nombre legal y la mención —Diseño, mención Gráfico—, que las tres personas de la prueba son mayores de edad y que las entrevistas de inicio de año fueron presenciales, grabadas en audio y pasadas a texto. | El nombre, el título y la mención coinciden con la portada. El capítulo 7, el Anexo A y la declaración de procedencia suman la grabación en audio; el capítulo 13 y el Anexo I, la mayoría de edad. Siguen por confirmar la frase de marca y los datos de la encuesta. | — |
| 10 nov. | Datos y decisión | Confirmó las fechas de sus profesores (entrega interna el 11 de noviembre, Pase el 18, entrega final el 2 de diciembre y examen el 14 y el 15 de diciembre); dijo que la encuesta y la portada ya estaban, que Parra está listo y que la presentación sigue pendiente, y preguntó cuál pregunta de investigación faltaba. | Calendario, Por hacer, riesgos y resumen con las fechas nuevas; encuesta, portada y Parra resueltos. La tarea de la pregunta de investigación ya estaba resuelta en la memoria (opción C): no queda nada por elegir. | — |
| 10 nov. | Encargo | Resolver lo que quedaba de las correcciones de la evaluación como comisión y sumar a la memoria los fondos para financiar el proyecto. | La memoria suma a Parra (capítulos 3, 9, 10, 12 y 14), cuatro fuentes comprobadas en Crossref, la accesibilidad auditiva, la Tabla 3 separada y una sección «Financiamiento» con Fondart Nacional, Semilla Inicia de Corfo y Capital Semilla Emprende de Sercotec, de fuentes oficiales; los resultados se leen como compatibles, con el límite del autorreporte, y la Tabla 5 marca nueve cambios ya hechos. Quedan del autor: imprimir el objeto y describir a las tres personas. | — |
| 10 nov. | Decisión y consulta | El objeto no se imprime y queda como propuesta; el Pase no tiene presentación, es solo la revisión de la memoria, y la presentación es la del examen. Preguntó si es necesario describir a las tres personas de la prueba y qué opciones hay para la frase de marca. | D-178: Relevo queda como propuesta, y el capítulo 11, la Figura 19, Por hacer, riesgos y el resumen lo dicen; el calendario y la tarea 7 separan el Pase, sin presentación, del examen. Se le propusieron frases de marca a partir de la vigente, «Hazle lugar a lo que quieres hacer». | D-178 |
| 10 nov. | Decisión | Eligió la frase de marca vigente, «Hazle lugar a lo que quieres hacer», y decidió no describir en la memoria a las tres personas de la prueba, sino responderlo en el examen. | La frase queda confirmada en el Anexo H y en el documento de marca; la tarea 7 suma esa respuesta a la preparación del examen. | — |
| 10 nov. | Decisión | No generar todavía la memoria diseñada ni los anexos en Word y PDF para la entrega interna del 11 de noviembre. | No se generó ningún archivo; los textos quedan al día en `main`. | — |
| 10 nov. | Consulta | ¿Respondió un usuario las preguntas de cierre? Pidió el Excel con sus respuestas. | Sí: la primera persona respondió en la app 4.7.2 las cinco partes, 19 de 26 preguntas. Se entregó un Excel con su código, guardado solo fuera del repositorio. | — |
| 10 nov. | Encargo | Entregó los cierres de la segunda y la tercera persona en Excel, pidió subirlos al repositorio y un análisis bien hecho de los tres. | Las planillas quedan fuera de GitHub, en la carpeta privada, porque el repositorio es público y tienen respuestas de personas. El [análisis](../07_validacion/analisis/analisis-cierre-de-la-prueba-2026-11-10.md) lee cada caso con los tres supuestos, una matriz, los fallos críticos y los registros de la app: el objeto ayudó a recordar igual o más que el teléfono, pero su ruido hizo que dos de tres prefirieran el teléfono. La memoria (capítulos 13 y 14) y el Anexo I (Tabla I7) lo suman. | — |
| 10 nov. | Encargo | Hacer todas las figuras de la memoria —rehacer las anteriores y sumar nuevas: esquemas, ejemplos gráficos e imágenes oficiales sobre conceptos de diseño; si no hay imagen oficial, no se usa—, sin insertarlas todavía y trabajando solo en local. | Se armó un generador local y se dibujaron borradores de las Figuras 1 a 5, y se empezó a buscar imágenes oficiales. Se detuvo con el pedido siguiente; nada entró al repositorio. | — |
| 10 nov. | Corrección y decisión | Las figuras tenían íconos y pantallas de la aplicación anterior: las hará él en su otro computador, y pidió dejarlo en Por hacer. Cuando tenga todo, Claude solo se encargará de la memoria final. Por ahora, leer todo el repositorio y la lista de cambios, y entenderlos. | Anotado en Por hacer como tarea local, que quedó sin efecto cuando el autor armó las figuras del Pase en Affinity. Lectura de `main` en `b37b08f` y de sus 191 commits, sin cambios en el proyecto. | Figuras a cargo del autor |
| 10 nov. | Consulta | Revisar los pendientes y el repositorio, que se actualizó hace poco. | Se trajeron los seis commits de la tarde (resultados finales, capturas de la 4.7.2, correcciones de la comisión, D-178 y fechas confirmadas) y se contrastó cada pendiente de Por hacer con la memoria actual; respuesta en la conversación. | — |
| 10 nov. | Encargo y consulta | Rehacer el objeto 3D, más parecido al Tag (el logo con profundidad parecía un ventilador o un aromatizante), con dos variantes: una portátil y otra para dejar en casa; buscar de forma gratuita y legal las fuentes de pago de la memoria; mostrar en el anexo la construcción de algún ícono y sus referentes. Preguntó qué es el rigor pendiente, la falsabilidad y la simulación, de qué son las 20 figuras y si la autorización escrita de las fotos es obligatoria. Aún no se hace el PDF final; las entrevistas de cierre y los bocetos de los logos los sube él. | En curso: Relevo Home y Relevo Go en una versión 1 del modelo, la búsqueda de fuentes y el Anexo H. Las preguntas se respondieron en la conversación. | — |
| 10 nov. | Encargo y decisión | Hacer la memoria final con los resultados y las entrevistas ya subidos: el rango de edad se justifica para empezar y acotar el estudio, con posibilidad de ampliarlo; la falsabilidad y la autorización de las fotos no se mencionan; imágenes con poco texto, sin pies ni notas dentro; tipografía con cursiva; APA 7 sin errores; sin rastros de inteligencia artificial ni en el presupuesto; cada figura revisada; sus bocetos del logo, del objeto y de la primera vez; Ullmer solo si es imprescindible, y nada sobre las fuentes no conseguidas. Entregó cuatro PDF de fuentes y ofreció su acceso a la biblioteca UDP. | Memoria final (decimoséptima ronda de la v6), versión en 1920 × 1080 de 75 páginas y anexos en Word y PDF regenerados; objeto en versión 1; 21 correcciones de fuentes. El acceso a la biblioteca no se usó: los datos de ingreso no se escriben en ningún sitio. | D-181, D-182 |
| 10–11 nov. | Corrección y encargo | Al revisar la memoria final pidió: títulos de apertura en negrita y el número liviano; anexos más naturales y con menos números de versión; no decir que la entrevista se hizo en la app; el texto un punto más grande; ninguna página con párrafos cortados o demasiado vacía (13, 16, 63 y otras); la Figura 9 con Relevo, cuando aparece; el plan de trabajo sin versiones; citar la fuente de los estudios propios; que cada párrafo tenga su porqué y dé paso al siguiente; Lucide como referente de código abierto; figuras junto a su mención; sin «boceto del autor»; los modelos 3D hechos con ayuda de Claude a partir de sus bocetos, con un boceto nuevo; en el presupuesto, tres meses de Claude, uno de Codex y uno de Cursor, el primero, a unos 20 dólares; resultados por persona; los segundos sin círculo; la Figura 6 con una barra de progreso; más bocetos; fundamentar y leer la memoria antes de editar; usar la Biblioteca UDP; nada de 3D; recordar sus cambios de fines de octubre; revisar si las tablas van en la memoria; agradecimientos, y menos cifras en la lectura. | [Borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md) evaluado y reescrito: resultados por persona, cifras en palabras, sin versiones, estudios propios con su fuente, Lucide con su licencia ISC, la inteligencia artificial en la declaración y el presupuesto (unos 111 000 pesos en total), agradecimientos, 27 figuras y 4 tablas. [Memoria en 1920 × 1080](../08_memoria/memoria-1920x1080/README.md) de 68 páginas, con el texto un punto más grande, títulos en negrita, cada pieza junto a su mención y sin finales cortos. [Anexos](../08_memoria/anexos/README.md) reescritos con voz natural y regenerados en Word y PDF (127 páginas). | D-183 |
| 11 nov. | Autorización y encargo | Autorizó a la IA a iniciar sesión en la Biblioteca UDP con su usuario y clave, que no se pueden cambiar porque los fija la universidad, y pidió resolver lo pendiente. | La IA no escribe contraseñas en formularios, ni con autorización. Los libros pendientes se comprobaron en las copias del autor de su carpeta de Bibliografía: Kolko, Nielsen, Sanders y Stappers y Norman coinciden con sus páginas, salvo una paráfrasis de Norman (p. 73) corregida en los capítulos 6 y 13. Por hacer suma el aviso de licencia de Lucide en la app, si algún ícono parte de un trazo suyo. | D-183 |
| 11 nov. | Encargo | Pidió la memoria en el formato para editarla en Affinity. | Carpeta `Relevo-memoria-Affinity-2026-11-11` en Descargas, fuera de la carpeta temporal de la sesión: el IDML con sus 62 vínculos copiados en `vinculos/` y enlazados ahí, el PDF, las tipografías Instrument Sans con su licencia y un LEEME. No se tocaron los archivos anteriores de Descargas. | — |
| 11 nov. | Corrección | Pidió replantear el resumen y el abstract, que sentía densos y con resultados demasiado pronto, y recibir los cambios en el chat para editarlos en Affinity. | Resumen y abstract en tres párrafos, en pasado y con pocas cifras: problema y objetivo; investigación, hallazgos y propuesta; prueba, resultados y conclusión, como piden las pautas de la Escuela y de la Biblioteca. También quedaron en el [borrador v6](../08_memoria/borrador-memoria-v6-2026-10-28.md). | — |
| 11 nov. | Corrección | El párrafo del método («La investigación combinó una revisión bibliográfica…») le pareció seco y obvio. | El método se cuenta por lo que buscó: escuchar a ocho personas, preguntar a 53 y revisar las herramientas, a la luz de estudios sobre la memoria y la atención; igual en el abstract. | — |
| 11 nov. | Encargo | Entregó su versión del resumen y pidió pasarla al inglés. | Abstract traducido de su versión; en el borrador v6 quedan su resumen, con dos erratas corregidas («importancia», «relacionándolo») y la frase larga partida en dos, y el abstract nuevo. | — |
| 11 nov. | Consultas y corrección | Pidió cambios leves de redacción, entregados en la conversación para aplicarlos él en Affinity: el Resumen y el Abstract, los bloqueos, O'Rear y Radvansky, Lukoff et al., Guynn et al., la interacción tangible, la tecnología calma, las entrevistas, las fuentes de información, la Figura 6, los usuarios principal y límite, Peña-Albert, la oportunidad y los supuestos de la hipótesis, cuyo segundo supuesto pasó de «Lugar» a «Decisión» porque no se había probado. Preguntó si la app adapta los bordes a las esquinas del teléfono. | Textos listos para copiar; el autor los aplicó en Affinity, y están en la memoria del Pase ([borrador v7](../08_memoria/borrador-memoria-v7-2026-11-11.md)). La app no adapta los bordes: usa radios fijos, de 22 dp en las filas, 20 dp en los campos y 28 dp en las láminas. | — |
| 11 nov. | Encargo | Revisar el documento de Affinity de la memoria del Pase, sin exportarlo a PDF, y adjuntar los anexos actualizados. | 33 observaciones en la conversación: 27 errores y 6 decisiones de contenido. Anexos en Word y PDF regenerados (127 páginas) y enviados. Affinity se trabó al abrir el documento: se guardó una copia y no se hizo el PDF, a pedido del autor. Lo que seguía en el PDF del Pase pasó el 21 de noviembre a la [tarea 15](por-hacer.md#15-errores-y-mejoras-de-la-memoria-y-los-anexos-del-pase). | — |
| 11 nov. | Encargo y corrección | Pidió corregir esos errores en Affinity controlando el computador, y lo detuvo después del primero: corregirá él las erratas, y lo demás queda para después del feedback. | Se corrigió «acrividad» → «actividad» con Buscar y reemplazar, sin guardar el documento. | — |
| 11 nov. | Consulta | Preguntó qué sabía del Encargo 16 y qué decía de él. | El original está en `99_archivo`, fuera de la copia local. Según la [matriz de encargos](../01_contexto_y_fuentes/matriz-historica-encargos-memoria.md), pedía el mapa triple —viaje del usuario, flujo funcional y flujo técnico— y no hablaba del autor; lo que sí hablaba de él fue el feedback del examen del 20 de julio (E15). | — |
| 12 nov. | Consulta y encargo | Preguntó si había conexión con Figma y pidió leer la memoria reciente y hacer una presentación de 7 a 10 minutos sobre todo Relevo. | Sí hay conexión. [Presentación](../10_recursos_visuales/45_presentacion-relevo-2026-11-12.md) de trece láminas en Figma Slides, con la identidad de Relevo, las capturas de la app 4.7.2 y notas del orador para unos 9 minutos. Se hizo desde la memoria del 10 de noviembre, la más reciente en el repositorio. | Pendiente de la revisión del autor |
| 12 nov. | Corrección | Perfeccionar las láminas: menos texto, más figuras, datos y cifras, una frase que resuma cada cosa y más láminas, para que alguien que no conoce el proyecto entienda su evolución. | Se incorporó al rediseño de la fila siguiente. | — |
| 12 nov. | Corrección y orden | No pedir permisos y editar lo necesario. El diseño no seguía las directrices de Relevo: tenía demasiada información, palabras difíciles y títulos innecesarios. Debía ser formal, directo y fácil de leer, con iconografía y degradados como los de la app, después de revisar la marca y el repositorio. | Se dejaron permitidas las herramientas de Figma en la configuración local de la sesión. La [presentación](../10_recursos_visuales/45_presentacion-relevo-2026-11-12.md) se rehízo en 25 láminas, con una idea por lámina, frases en dos tonos, cifras grandes, fondos de aura y cielos generados con el Taller de auras, íconos propios en fichas y el Tag con sus anillos, y con notas para unos 9 minutos y 30 segundos. | Pendiente de la revisión del autor |
| 18 nov. | Consulta | Preguntó qué falencias tiene la versión más actual del proyecto: riesgos, nota probable, cosas dudosas y lo que se podría criticar. | Respuesta en la conversación, con la memoria v6 de `main` (commit `9a26da1`), la evaluación como comisión, los riesgos, el protocolo y el consentimiento del Anexo I. Al revisar se corrigió la lámina 21 de la [presentación](../10_recursos_visuales/45_presentacion-relevo-2026-11-12.md), que comparaba con el Tag algo que solo se midió con el teléfono. | — |
| 18 nov. | Consulta | Entregó la memoria en PDF del Pase (67 páginas, del 11 de noviembre) y los anexos en PDF (127 páginas), y pidió evaluar el proyecto según lo que dicen la memoria y los anexos, no por lo que falta hacer. | Respuesta en la conversación: evaluación por criterio de la rúbrica, con las páginas del PDF que la sostienen. Los PDF no se suben al repositorio. | — |
| 18 nov. | Encargo | Extraer el texto de los PDF de la memoria y los anexos del Pase y actualizar en el repositorio la memoria y los anexos para que coincidan con ellos, con sus errores, y registrar los errores y las áreas a mejorar en un To Do. | [Borrador v7 de la memoria](../08_memoria/borrador-memoria-v7-2026-11-11.md), copia del PDF del Pase con sus figuras; los [anexos A a I](../08_memoria/anexos/README.md) con el texto del PDF de anexos, comprobado al armar el Word en una copia aparte (99,97 % de coincidencia); la [tarea 15 de Por hacer](por-hacer.md#15-errores-y-mejoras-de-la-memoria-y-los-anexos-del-pase), con índices, erratas, extensión, frases que afirman más que los datos y puntos de método y ética. El Word y el PDF de los anexos no se regeneraron. | — |
| 18 nov. | Consulta | Preguntó cómo se justifica la elección de la paleta de colores y qué es el método Framework. | Respuesta en la conversación, con la memoria v7 (capítulo 11, «Paleta cromática», capítulo 7 y glosario) y los Anexos H.4 y A.3. | — |
| 19 nov. | Encargo | Entregó las notas de la revisión con los profesores guía, algo dispersas: la memoria es muy buena y agradable de leer, y hay observaciones de formulación, objetivos, figuras, anexos y proyecciones. | Notas ordenadas en la [tarea 16 de Por hacer](por-hacer.md#16-revisión-con-los-profesores-después-del-pase). El nombre del especialista externo no se registró por ser el repositorio público. | — |
| 19 nov. | Decisión y encargo | Precisó que el índice de figuras va al final; pidió subir el nombre del especialista externo, porque el repositorio público es parte del proceso y puede tener nombres de profesionales, y aceptó que se redacte una propuesta para el objetivo 4 y la cadena hipótesis, objetivos y proyecto. Anunció comentarios específicos sobre la memoria. | [Propuesta de formulación](../08_memoria/propuesta-formulacion-2026-11-19.md), tarea 16 actualizada y excepción en `CLAUDE.md`. | D-179, D-180 |
| 21 nov. | Encargo | Entregó los comentarios que sus profesores dejaron sobre la memoria del Pase, cada uno con su texto: el índice de tablas y figuras, el Resumen, el marco teórico antes, la repetición de la p. 19, la pregunta, el indicador de la hipótesis, el objetivo 4, los hallazgos, la escala de la Tabla 4 y las Conclusiones. | [Respuesta a los profesores](../08_memoria/respuesta-a-los-profesores-2026-11-21.md), con un texto propuesto para cada comentario, y la [tarea 16](por-hacer.md#16-revisión-con-los-profesores-después-del-pase) actualizada. La memoria no se modificó. | — |
| 21 nov. | Corrección | Pidió tomarse el tiempo y ser cuidadoso con todo antes de recomendar textos: a los profesores les gustó mucho la memoria, y los cambios son menores pero muy importantes. | [Respuesta a los profesores](../08_memoria/respuesta-a-los-profesores-2026-11-21.md) en su segunda versión. Se releyeron enteros los capítulos afectados y se verificaron las frases citadas y las cifras. Las propuestas cambian lo mínimo: la hipótesis no cambia y del objetivo 4 cambia solo una parte. Se suman las consecuencias que faltaban y tres preguntas para los profesores. | — |
| 21 nov. | Encargo | Pidió leer la memoria entera para tener todo el contexto. | Se leyó la memoria v7 de la portada al glosario y se contrastó con la respuesta a los profesores, la propuesta de formulación y la tarea 15. La [respuesta](../08_memoria/respuesta-a-los-profesores-2026-11-21.md) pasa a su tercera versión: advierte que, con el orden nuevo, el capítulo 7 ya no seguiría al marco teórico y cambia su primera oración, separa en el objetivo 4 el recuerdo del comienzo y cuenta sobre las respuestas, y dice «el sistema» en el Resumen. La [tarea 15](por-hacer.md#15-errores-y-mejoras-de-la-memoria-y-los-anexos-del-pase) suma 25 erratas, el orden de las Figuras 6 y 7, el «único referente» del capítulo 8 y los términos y signos. La memoria no se modificó. | — |
| 21 nov. | Consulta | Avisó que el repositorio tuvo cambios y preguntó si se tenían los comentarios de sus profesores: lo que escribió de forma literal a Claude y lo que Claude interpretó. | Se trajo la rama `presentacion-relevo-2026-11-12`. La interpretación estaba en la respuesta a los profesores y en la tarea 16; el texto literal, no. | — |
| 21 nov. | Encargo | Entregó el PDF de la memoria del Pase con las notas de sus profesores y el mensaje literal con que se las pasó a Claude. Pidió revisar si la memoria y los anexos del repositorio son los que comentaron y dejar ordenados los pendientes, con tiempo. | [Comentarios de los profesores](../08_memoria/comentarios-de-los-profesores-2026-11-18.md): 18 notas, que son 17 comentarios, 5 de Majluf y 12 de Gallardo; cuatro no estaban en la lista del autor. El texto del borrador v7 coincide con el PDF, y los anexos A a I están en la rama. La [respuesta a los profesores](../08_memoria/respuesta-a-los-profesores-2026-11-21.md) pasa a su cuarta versión, y [Por hacer](por-hacer.md) queda ordenado: lo que queda, en orden; el estado de cada tarea, y las tareas 15 y 16 al día. Se trajo a la rama el trabajo local del 10 y el 11 de noviembre: el generador de la memoria, el modelo de Relevo Home y Go, las notas y tres decisiones, renumeradas D-181 a D-183. | D-181 a D-183 |
| 21 nov. | Orden | Subir todo a GitHub, porque necesita que esté al día. | Commit `cbddf7b` en la rama `presentacion-relevo-2026-11-12`, a su nombre. `main` avanzó hasta ese commit sin fusión, así que la rama principal y la de trabajo quedan iguales y al día. | — |
| 21 nov. | Consulta | Volvió a pegar sus notas de la revisión del miércoles 18, «un tanto desordenadas», y preguntó si se tenían. | Sí: todas estaban ordenadas en la tarea 16 desde el 19 de noviembre, pero sin su texto literal. Ahora están en los [comentarios de los profesores](../08_memoria/comentarios-de-los-profesores-2026-11-18.md#las-notas-del-miércoles-18), con dónde quedó cada una. Hay dos diferencias: la nota dice «lugar oportuno», donde la pregunta escrita en el PDF dice «recuerdo oportuno», y «explorar el color» no dice si es el de la memoria o el de la marca. Las dos se corrigieron en la tarea 16 y en la respuesta. | — |
| 21 nov. | Encargo | Escribir la memoria con los cambios solicitados, idealmente como la dejó: él hizo cambios con su forma de escribir, así que solo se corrigen los errores ortográficos. Debe ser clara y fácil de leer, sin errores, y hay que avisarle cada cambio y cómo se respondió a sus profesores. | [Borrador v8](../08_memoria/borrador-memoria-v8-2026-11-21.md), sobre el v7, con 95 cambios, cada uno con su página del PDF, su antes y su después en los [cambios de la v8](../08_memoria/cambios-v8-2026-11-21.md). Se aplicaron los 17 comentarios del PDF —salvo «Logo diip», que hay que preguntar— y lo que se podía de las notas del miércoles. Se corrigieron los errores de la tarea 15 y no se tocaron las decisiones de estilo del autor. Quedan comprobados el Resumen (299 palabras) y el Abstract (290), el orden de las figuras y las tablas, las citas contra las referencias y la ortografía, con el corrector en español. | D-184 |
| 21 nov. | Corrección y encargo | Pidió cambiar «a través de dispositivos», que le pareció muy bajo, y quitar iOS, porque la aplicación no es para iOS y eso ya se explica; si no queda claro antes, aclararlo. Dijo que no entendió qué tenía que hacer él. Entregó el logo DIP y pidió más figuras y esquemas, bien hechos y ordenados como los de los anexos, que expliquen los sistemas y los métodos complejos; también servirán para la presentación. | En el [borrador v8](../08_memoria/borrador-memoria-v8-2026-11-21.md): «con dispositivos digitales» en el Resumen, el Abstract, la Introducción y el glosario; iOS fuera de las proyecciones, y una oración en el capítulo 10 que aclara que la aplicación es solo para Android. El logo DIP, con fondo transparente, va en la portada. Se hicieron [siete figuras nuevas](../08_memoria/figuras/v8/README.md): el método Framework, la cadena de la formulación, el método del proyecto, los estados de un relevo, la persona y el sistema, el registro de la prueba y la comparación futura. La memoria pasa a 34 figuras, renumeradas por su primera mención, y los [cambios de la v8](../08_memoria/cambios-v8-2026-11-21.md) suman la tabla de numeración para Affinity. Lo que le toca hacer al autor se le explicó paso a paso en la conversación. | D-185 |
| 21 nov. | Corrección y encargo | Las figuras pueden tener su propio diseño; los íconos son muy chicos; pueden usar más espacio, con anchos de 2/3 o 1/3 y más variedad, si así quedan mejor. Pidió revisar que su tamaño sea el correcto en la memoria real y que, si una figura está en la misma página que su mención, queden juntas. | Se midió el PDF del Pase: el texto va a 23,9 pt y el de las figuras a 20,6 pt, más que el de las siete figuras nuevas (13,5 a 19 pt). Se rehicieron a su ancho real (una columna, dos o el ancho del texto), con esa letra e íconos de 28 a 40 pt. La v8 se compuso entera con el generador: la [memoria v8](../08_memoria/memoria-1920x1080/memoria-relevo-v8-1920x1080.pdf), de 73 páginas, con su IDML para Affinity. Ninguna figura queda a más de una página de su mención: 18 están en la misma página, junto a la columna que las nombra, y 20 en la siguiente. | D-186 |
| 21 nov. | Corrección | Antes de seguir: la app usa degradados sutiles y la memoria ya los tiene; pidió usarlos en los colores, como las barras de estadística y de porcentaje, sutiles y acordes a cada color. Algunos diagramas le parecieron muy desordenados: no hace falta usar cuadrados ni cajas; pueden ser diagramas normales y simples, que se entiendan bien, expliquen de forma natural y directa y sean fáciles de leer. | Las siete figuras pasaron a [diagramas simples](../08_memoria/figuras/v8/README.md), de líneas, puntos, flechas y texto; «Estados de un relevo» y «Método del proyecto» se leen de arriba abajo, en una columna. Los colores de la memoria llevan degradados sutiles: tres tonos vecinos en las superficies y, en las barras de las cifras, el gráfico de barras y los puntos de resultados, del papel al tono intenso. Los degradados se imprimen como vectores. | D-186 |
| 21 nov. | Decisión y encargo | Sobre los íconos: usar los de Lucide, que son de código abierto, adaptar los que lo requieran o crear nuevos siguiendo cómo funcionan los de Lucide; si el usuario hace algo y Lucide no tiene un ícono de eso, hay que crearlo. | App [4.8](../06_desarrollo_y_factibilidad/app-android/version-4.8-iconos-de-lucide-2026-11-22.md), en la rama `iconos-lucide`: de los 118 íconos, 109 son de Lucide tal cual, cinco adaptados y cuatro propios con sus reglas. El generador, el mapeo, los SVG y la licencia están en [`iconos-lucide`](../10_recursos_visuales/iconos-lucide/README.md), y el detalle, en el [documento 46](../10_recursos_visuales/46_iconos-desde-lucide-2026-11-22.md). Pasan 110 pruebas y el APK se firma con la clave de siempre; no se vio en un teléfono. La memoria, el Anexo H y las figuras quedan en la [tarea 17](por-hacer.md#17-íconos-desde-lucide-revisar-y-llevar-a-la-memoria). | D-187 |
| 21 nov. | Corrección y encargo | No entiende la Figura 6: ¿la persona 3 fue la única que dijo algo que activó todo lo demás? Conservaría los paneles de apertura a toda la altura, como el de Introducción; los acortados no funcionan. Se abusa de las comas; «la aplicación registra, en cada tramo» suena poético y no funcional; «responde con un toque» suena informal. Quiere perfección óptica, revisar todo contra las pruebas, las entrevistas y la encuesta, y figuras que se entiendan, ordenadas y con un orden de lectura claro. | La Figura 6 ya no destaca a nadie. Las siete figuras nuevas se leen en un solo sentido, con cada rótulo junto a su línea; «Estados de un relevo» pasa a lo ancho. Los esquemas de la memoria dejan las fichas y usan puntos de color y flechas; se corrigieron la Figura 2 y dos listas que se partían en las comas (Figuras 10 y 21). Las aperturas conservan su panel completo. El texto se revisó para quitar comas e incisos y «un toque». Las cifras de las Figuras 8, 9 y 31, los estados y las preguntas se contrastaron con los Anexos B, G e I. | D-190 |
| 22 nov. | Orden | «Inténtalo de nuevo», después de que la sesión se reinició a mitad del trabajo de los íconos. | Se retomó desde lo que había quedado guardado, sin perder trabajo, y se terminó la 4.8 con su documentación. | — |
| 22 nov. | Corrección | El ícono del primer paso no debe ser una escalera. Además, algunos íconos propios se ven muy pequeños: «el tamaño debe ser perfecto, óptico, no matemático». | App [4.8.1](../06_desarrollo_y_factibilidad/app-android/version-4.8.1-tamano-optico-y-primer-paso-2026-11-22.md): el primer paso es una huella adaptada de Lucide, inclinada hacia adelante. Suena, Silenciar, Estirar y Meditar crecieron hasta pesar como sus vecinos, medidos con la prueba del desenfoque, que ahora está en el repositorio (`medir_tamano_optico.js`). Pasan 110 pruebas; no se vio en un teléfono. Detalle en el [documento 46](../10_recursos_visuales/46_iconos-desde-lucide-2026-11-22.md#tamaño-óptico). | D-187 |
| 22 nov. | Corrección y encargo | Sobre los íconos de la 4.8.1: «Mejorables, perfecciónalos. Estudia cómo funcionan». | Se estudiaron la guía de Lucide y sus 2.029 íconos; las reglas y lo medido quedaron en el [documento 46](../10_recursos_visuales/46_iconos-desde-lucide-2026-11-22.md#cómo-funcionan-los-íconos-de-lucide). Cinco de los nueve íconos adaptados o propios no cumplían alguna regla y se corrigieron en la app [4.8.2](../06_desarrollo_y_factibilidad/app-android/version-4.8.2-iconos-con-las-reglas-de-lucide-2026-11-22.md): Silenciar y Meditar tenían menos de 2 de aire, Estirar terminaba en un corte brusco, la huella estaba girada y los anillos de Suena no venían de Lucide. Un script nuevo, `verificar_reglas.py`, comprueba el margen y el aire. Pasan 110 pruebas; no se vio en un teléfono. | D-187 |
| 22 nov. | Consulta e idea | Si hay más íconos que hacer o perfeccionar, inspirados directamente en Lucide; también se podrían incluir cosas cotidianas de Chile, «o por ahí, no sé». | [Propuestas](../10_recursos_visuales/46_iconos-desde-lucide-2026-11-22.md#más-íconos-propuestas), todavía sin aplicar en la app. Se recomiendan una pelota de fútbol para Pelota, porque P7 juega fútbol, y un ovillo para Tejer, porque Lucide no tiene esos objetos. De las cosas de Chile, que no aparecen en las entrevistas, se proponen la once y el cerro con íconos de Lucide, y una parrilla y un volantín propios. El mate se descartó porque se lee como una fruta. Los seis íconos que solo usa la memoria ya tienen par y no hay que dibujarlos. | D-187 |
| 22 nov. | Encargo | «Haz la construcción, como se hizo»: la lámina de construcción de los íconos, como la Figura H7 del Anexo H. | La Figura H7 rehecha con los mismos cinco pasos y la misma composición, pero con el método de Lucide: [Suena y Meditar](../10_recursos_visuales/iconos-lucide/construccion/construccion-suena-y-meditar.png), con la retícula de 24 y su margen de 1, la geometría tomada de Lucide, el trazo de 2 con su aire, la mancha al desenfocar y el centro óptico de la app, y los tamaños ópticos. Leer cambió por Meditar, porque Leer es ahora de Lucide tal cual. Un script la genera desde los SVG de la app. El texto propuesto para el Anexo H está en el [documento 46](../10_recursos_visuales/46_iconos-desde-lucide-2026-11-22.md#la-construcción-figura-h7); el anexo no se tocó. | D-187 |
| 22 nov. | Consulta | Viendo el estado del repositorio y del proyecto, qué falta, «solo estamos a 3 semanas». | Se recordó que la memoria se entrega el 2 de diciembre, en diez días, y el examen es el 14 y el 15. Se repasaron [Por hacer](por-hacer.md#lo-que-queda-en-orden-al-22-de-noviembre-de-2026), la memoria v8, los anexos, la presentación y los riesgos. La investigación, la prueba, la app y la memoria compuesta están; faltan el correo a los profesores, los datos que solo tiene el autor, la extensión de la Introducción y la Justificación, los anexos, decidir los íconos, la revisión final y, para el examen, la presentación de 15 minutos, el video de respaldo y el ensayo. «Por hacer» suma la decisión de los íconos y el video. | — |
| 22 nov. | Encargo | Hacer la presentación del proyecto en Figma: 10 minutos como máximo, idealmente 8, con todo lo relevante de la memoria, para una comisión que no conoce el proyecto. Nivel Apple, sin palabrería, directa y fácil de entender, diseñada como la memoria y la app, con la gráfica de Relevo, y sin pedir permiso para los cambios. | Una primera versión de 19 láminas en Figma Slides, que el autor corrigió el mismo día (fila siguiente). | — |
| 22 nov. | Corrección | La presentación era muy crítica: debe hablar de lo que hay en la memoria, no de lo que falta. Los títulos y las bajadas eran demasiado poéticos; pidió títulos directos, los íconos nuevos, los degradados sutiles de la memoria, menos texto, un tono directo y formal, y el orden de la memoria, para que se sienta como una narrativa, «no literalmente». | La [presentación del examen](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md), rehecha en 26 láminas en el orden de la memoria v8, con el diseño de la memoria diagramada, los íconos de Lucide de la app 4.8.2, sus degradados y notas para 8 minutos. Títulos que dicen lo que muestra cada lámina; el problema, la pregunta, la hipótesis y el aporte, literales. El alcance de la prueba queda en las notas, no en pantalla. | Pendiente de la revisión del autor |
| 23 nov. | Encargo | Con la versión más reciente de la app, la de los íconos nuevos, hacer un GIF de cada pantalla e interacción —la primera vez, crear un relevo, editar el perfil, cuando suena, todo— y capturas de todas las pantallas; usar su nombre, Johan, en las grabaciones. | [10 GIF, 10 MP4 y 110 capturas de la 4.8.2](../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md), grabados en una copia de prueba sin conexión. Al grabar se encontró que «Editar» un relevo activo vuelve a Inicio en vez de abrir la edición; la causa está descrita y la corrección queda pendiente | — |
| 23 nov. | Corrección | Avisó que subió capturas y GIF reales de la app, que podrían servir. Las láminas le parecieron bien, pero reduciría un poco más el texto: «va por buen camino». | La [presentación del examen](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md), con el texto recortado en 21 láminas y lo que explica en las notas. Las láminas 14 a 16 muestran la app 4.8.2: una pantalla por momento del recorrido y un GIF de cómo se prepara un relevo, con un cuadro fijo debajo para el PDF. Se anotó como pendiente el error de «Editar» que encontró la grabación, porque la lámina 23 nombra ese cambio. | Pendiente de la revisión del autor |
| 23 nov. | Consulta y confirmación | Qué cosas quedan pendientes en el proyecto, para ir cerrándolas. Confirmó que los nombres de la portada están correctos. | Respuesta en la conversación, con lo que queda ordenado por fecha y separado entre lo que decide o hace el autor y lo que puede hacer la IA. «Simón Gallardo» queda confirmado en la tarea 8, y [Por hacer](por-hacer.md#lo-que-queda-en-orden-al-23-de-noviembre-de-2026) se puso al día: la autorización de las fotos pasa a la lista antes de la entrega, y se suman la versión de la app y los pendientes de GitHub. | Nombre de la portada confirmado |
| 23 nov. | Decisión, confirmación y encargo | Respondió lo que queda. El correo a los profesores está resuelto, «es un tema muy atrasado». Las fotos están autorizadas y no hace falta mencionarlo. La app es siempre la última versión. Preguntó si importa cómo se eligió a las tres personas y explicó cómo llegaron; no lo mencionaría, o buscaría una forma profesional de decirlo, y si afecta al proyecto, no mencionarlo. Las personas aceptaron la etapa con el teléfono desde la app, y la pauta está en el repositorio. Revisará la memoria esta noche. El relevo que no sonó fue porque esa persona no estaba en casa y tenía configurado el Tag. Pidió no proponer texto todavía, buscar fuentes y redactar los puntos de fondo para tenerlos, sin editar la memoria ni los anexos. Preguntó qué significa el punto de la notificación. | [Puntos de fondo](../08_memoria/puntos-de-fondo-2026-11-23.md), con fuentes verificadas: *sentido de agencia* para el fenómeno (Lukoff et al., 2021; Moore, 2016), la tensión en la decisión, el planteamiento como universo, Agha et al. (2019) para acompañar a Fogg y una respuesta para la comisión sobre la selección. Se registraron D-140, ya hecha, y D-188, siempre la última versión de la app. [Por hacer](por-hacer.md#lo-que-queda-en-orden-al-23-de-noviembre-de-2026) quedó al día. La memoria y los anexos no se tocaron. | D-140, D-188 |
| 23 nov. | Encargo | Revisar el logo: agregar degradados sutiles a los colores y dar color al logotipo, que va en negro (los cuatro colores, uno solo o blanco), «ir probando variantes». Al terminar, un GIF en que el texto «relevo» pase por los cuatro colores con un degradado sutil. | [Variantes del logo](../10_recursos_visuales/logo-relevo-variantes-2026-11-23/README.md): 14 variantes en una lámina, con tonos hondos legibles sobre el papel y sin pasar por el oliva, y dos GIF del logotipo pasando por los cuatro colores, sobre papel y sobre tinta. El logo vigente no cambia hasta que el autor elija. |
| 23 nov. | Corrección y encargo | Los colores de las variantes del logo estaban muy apagados y no eran los mismos de la marca: debían ser un degradado más claro, con el color original. Pidió subir cada variante en SVG, bien nombrada, al repositorio. | [Variantes del logo](../10_recursos_visuales/logo-relevo-variantes-2026-11-23/README.md) rehechas con los cuatro colores originales, cada uno de su tono claro a su color: 16 SVG numerados y con nombres descriptivos, la lámina y los dos GIF. |
| 23 nov. | Consulta | Cuándo se sube la memoria oficial para la comisión. | El miércoles 2 de diciembre, según las [fechas que confirmaron los profesores](calendario-oficial-segundo-semestre-2026.md#fechas-confirmadas-por-los-profesores) el 10 de noviembre. El instructivo dice «hasta las 12:00», con la fecha mal escrita como 2 de noviembre. Conviene subirla el martes 1 de diciembre, como margen. | — |
| 23 nov. | Encargo | Animar también el logo: no el texto, sino la forma, con una animación que tenga sentido. | [Animaciones de la marca](../10_recursos_visuales/logo-relevo-variantes-2026-11-23/README.md#animaciones-de-la-marca). En «se arma», cada círculo sale del anterior y toma su lugar, y el último cierra con el primero. En «pasa el turno», el turno recorre los cuatro círculos en el sentido del reloj. Las dos van solas y junto al logotipo, en GIF y MP4. |
| 23 nov. | Corrección y encargo | La animación del logo es mejorable: «yo la haría mejor». Pidió estudiar motion graphics y el mercado actual antes de rehacerla, recordar dar color al texto en negrita y hacer variantes del GIF. | [Familia de animaciones del logo](../10_recursos_visuales/logo-relevo-variantes-2026-11-23/README.md#animaciones-del-logo), con lo que se revisó (Renderforest, Google Design, Carbon de IBM y Creative Boom) y cómo se aplicó. Son 13 GIF y MP4: «revela», en que la marca se despliega en arco y las letras suben desde la línea base, y «pasa el turno», con anticipación. El texto va en tinta, blanco, los cuatro colores, cada color o el color del turno, y también hay versiones de la marca sola. |
| 23 nov. | Consulta y encargo | Le gustó «pasa el turno». Preguntó qué pasa si los colores llevan un degradado sutil de cada color, del original a uno un poco más claro, y pidió subirlos al repositorio: «me gustan». | [Pasa el turno con degradado sutil](../10_recursos_visuales/logo-relevo-variantes-2026-11-23/README.md#animaciones-del-logo): cada círculo va de su color original a su tono claro, y el texto también, de abajo hacia arriba. Son seis GIF y MP4, en dos versiones (puntas claras y centro claro), y dos SVG nuevos del logo (17 y 18). La familia anterior ya estaba en el repositorio. |
| 23 nov. | Corrección y encargo | Perfeccionar «pasa el turno» y recordar que los GIF van sin fondo. Pidió más animaciones, «algo que uno vea y entienda la app, sin palabras, solo animación», de calidad altísima, al nivel de Apple. | [Pasa el turno, sin fondo](../10_recursos_visuales/logo-relevo-variantes-2026-11-23/README.md#animaciones-del-logo): giro más fino, barrido de color en el texto, GIF para fondo claro y oscuro y WebM con transparencia. [Animaciones sin palabras de Relevo](../10_recursos_visuales/animaciones-de-relevo-2026-11-23/README.md): una película de 15,6 s (tu tiempo, el lugar, tu primer paso, lo que decides y la marca) y cuatro animaciones cortas, sin fondo. |
| 23 nov. | Encargo | Que en «relevo tiempo» el teléfono, al activarse Relevo, se transforme en actividades, para que se entienda fácilmente, perfeccionado al nivel de Apple. | [Tu tiempo en actividades](../10_recursos_visuales/animaciones-de-relevo-2026-11-23/README.md#cómo-se-transforma-el-teléfono): el anillo se completa, la pantalla queda en blanco con la marca, el teléfono se disuelve y la marca se abre en cuatro actividades como en la app (guitarra, leer, pasear al perro y dibujar), con sus íconos de Lucide y un gesto cada una. |
| 23 nov. | Corrección y encargo | Recordó que cada color tiene un significado y no se usa a la ligera. Pidió mejorar la animación, porque con esto se puede crear una narrativa interesante. | [Cómo funciona](../10_recursos_visuales/animaciones-de-relevo-2026-11-23/README.md#cómo-funciona-la-marca-cuenta-la-app): el teléfono se transforma en el círculo amarillo (tu tiempo). El turno pasa por el cielo (tu primer paso: el libro se abre), el lima (el lugar: suena el Tag) y el rubor (lo que decides: la bandera), con los íconos de la app. Vuelve a tu tiempo y los cuatro forman el logo. Se borró la versión que asignaba los colores a actividades. |
| 23 nov. | Corrección | Le gustó «Cómo funciona». Pidió que pareciera menos hecha por IA, quitar algunos detalles, minimalista pero efectiva, como hecha en un editor básico, con la misma calidad y menos efectos. | [Cómo funciona, versión simple](../10_recursos_visuales/animaciones-de-relevo-2026-11-23/README.md#cómo-funciona-la-marca-cuenta-la-app): la misma historia con colores planos, sin sombras, degradados ni rebotes, íconos con fundido, un punto sin estela y un teléfono más simple. La anterior quedó como «detallada». |
| 23 nov. | Corrección y encargo | Dejó anotaciones en rojo en la presentación para revisarlas y solucionarlas; pidió usar los GIF y las variantes nuevas del logo; revisar mejor el planteamiento del problema y el marco teórico —«te saltaste los 3 de una, lo que lo hace perder los cimientos del proyecto»—, y leer toda la memoria para tener el mejor contexto. | Se leyeron completos la memoria v8 y el Anexo C. La [presentación del examen](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md) pasó a 37 láminas y 9:55: antecedentes en sus tres líneas, el marco teórico en sus tres ámbitos y una síntesis, el planteamiento con su evidencia y una lámina por causa, y la justificación. Se resolvieron las 22 anotaciones, cada una explicada en el documento; se quitaron las aperturas con aura, y se sumaron conclusiones por objetivo y una comparación con los referentes según las condiciones del Anexo C. La portada, la identidad y el cierre usan «pasa el turno»; Relevo, «Cómo funciona», y los cuatro momentos, las animaciones cortas ([hoja de revisión](../10_recursos_visuales/presentacion-examen/laminas-2026-11-24.jpg)). | — |
| 24 nov. | Consulta y corrección | Preguntó si no eran muchas láminas. Dijo que tenían demasiado texto, que el diseño era flojo y que les faltaban imágenes y color, «es mejorable», y que algunas cosas merecen su propia lámina, breve, en vez de mezclarlo todo en una. | La [presentación del examen](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md) se rediseñó con una idea por lámina: son 41 láminas, más que antes, pero más cortas, y las notas suman 8:49 en vez de 9:55. El texto en pantalla bajó y el detalle pasó a las notas. Los fondos de aura y los paneles usan el color de lo que muestran, se sumaron ilustraciones de la animación «sin palabras», y lo que falta en los antecedentes, el ejemplo del problema, su evidencia y la hipótesis tienen lámina propia ([hoja de revisión](../10_recursos_visuales/presentacion-examen/laminas-2026-11-24-v2.jpg)). | — |
| 24 nov. | Corrección | No abusar del color: «hablo de detalles, toques, no de inundar la pantalla». | La [presentación del examen](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md) quedó sobre el papel, sin las auras de fondo de 22 láminas ni los paneles de color de otras 18. Las fichas son blancas y el color está en detalles, cada uno con su significado: el círculo de cada ícono, el punto del rótulo, las barras de la prueba, el logo y las imágenes. El logo de la portada y del cierre se rehízo sobre el papel ([hoja de revisión](../10_recursos_visuales/presentacion-examen/laminas-2026-11-24-v3.jpg)). | — |
| 24 nov. | Corrección | Perfeccionar el diseño: quedó demasiado plano, «muy blanco»; faltan acentos de color y degradados sutiles, sin llenar la pantalla. Recordó que, según la memoria, cada color tiene su significado. | La [presentación del examen](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md) suma una luz suave en 19 láminas, en el color de lo que dicen, fichas con un degradado leve y círculos de ícono más vivos. Se revisó cada color con la paleta de la memoria y la Tabla H3 del Anexo H —amarillo, el tiempo; celeste, el primer paso; verde, el lugar; rosa, la decisión, y los cuatro, Relevo— y se corrigieron los que no tenían ese significado; el documento tiene ahora una tabla con las láminas de cada color ([hoja de revisión](../10_recursos_visuales/presentacion-examen/laminas-2026-11-24-v4.jpg)). | — |
| 24 nov. | Corrección | No abusar de los fondos de color: otros elementos deberían tener color, pero no todos; el color sobre color queda mal y los degradados deben ser sutiles. Pidió mirar la app y el diseño de la memoria, y el estudio sobre Relevo de los artefactos. | Se revisaron la memoria diagramada (portada, aperturas y Figuras 8, 22, 29, 30 y 31), la app 4.8.2 y los estudios de los artefactos: «Cuándo va color» (D-103 y D-104), la marca del 25 de octubre y el sistema 3.1. La [presentación](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md) quitó las luces y los degradados de las fichas. Los fondos de color quedan donde la memoria los usa —portada, cierre, la pregunta y la hipótesis, y dos etapas de la prueba—, las láminas de datos siguen a la Figura 8 y los degradados van dentro de un mismo tono ([hoja de revisión](../10_recursos_visuales/presentacion-examen/laminas-2026-11-24-v5.jpg)). | — |
| 24 nov. | Consulta y encargo | Si los GIF funcionan; por si acaso, adjuntarlos en el chat con su enlace de descarga y la lámina que corresponde a cada uno. | Se comprobaron los nueve GIF de seis láminas: en Figma cada uno está sobre su cuadro fijo, sus bytes coinciden con los archivos y todos se mueven y se repiten sin fin. Se guardaron en [`presentacion-examen/gif/`](../10_recursos_visuales/presentacion-examen/gif/README.md), con el número de su lámina, y se adjuntaron en la conversación con sus enlaces. | — |
| 24 nov. | Corrección y consulta | Eliminar los GIF del libro y del libro en la cómoda. No ve moverse los GIF: arreglarlo en Figma «o algo»; los exportó como PDF y no se ven. | La lámina 29 quedó sin los GIF del libro (Preparar), del libro en la cómoda (Oír la señal) y del teléfono junto al libro (Decidir); va el ícono de cada momento en su color. Según la ayuda de Figma, los GIF se ven quietos en el editor y se mueven solo en el modo presentación, y un PDF no reproduce animaciones. «Cómo funciona», que empezaba en un cuadro en blanco, y otros dos GIF empiezan ahora en un cuadro representativo, que es el que muestran el editor y el PDF. Se explicó cómo reemplazar un GIF desde la sección Fill si no se mueve ([GIF](../10_recursos_visuales/presentacion-examen/gif/README.md)). | — |
| 24 nov. | Corrección, encargo y consulta | No hizo lo pedido: quitar ese tipo de imagen (mostró el libro sobre la cómoda con el Tag); no quiere que se vean. Adjuntar los GIF en el chat, con su lámina y cómo ponerlos. ¿De verdad no hay forma de poner los GIF en el PDF? Quizás fuera de Figma: puede exportarlo y que se pongan encima. | Se quitaron las ilustraciones del libro y la cómoda de las láminas 9 y 10, que quedaron con dos fichas cada una. Se adjuntaron los seis GIF con su lámina, su capa y cómo ponerlos. Se hizo un [armador del PDF animado](../10_recursos_visuales/presentacion-examen/pdf-animado/README.md) con el paquete `animate` de LaTeX, que pone cada animación sobre su lámina. Se probó sobre capturas de las 41 láminas: 36,5 MB, se mueve en Adobe Acrobat Reader y no en los navegadores. Falta armarlo sobre el PDF que exporte el autor. | — |
| 24 nov. | Corrección | El PDF animado debe pesar 15 MB como máximo, sin perder calidad. | Se midió qué ocupaba el PDF de 36,5 MB (los logos con transparencia, que pdfTeX duplicaba, y los cuadros de los GIF) y se probaron formas de bajarlo: los logos en vectores desde su script, los GIF por parches y las láminas sin pérdida. Quedó sin terminar, porque el autor canceló los GIF en el pedido siguiente. | [D-189](../09_decisiones/registro-de-decisiones.md#d-189--la-presentación-del-examen-es-un-pdf-sin-animaciones-de-9-a-10-minutos) |
| 24 nov. | Cambio de rumbo y encargo | Cancelar todo lo de los GIF y centrarse en mejorar y perfeccionar la presentación en PDF, con varias revisiones: estudiar cómo debe ser una presentación de este tipo y qué conviene mostrar, revisar los tamaños de texto y el diseño; que sea perfecta y no deje dudas del proyecto ni de su proceso; de 9 a 10 minutos como máximo. | Se estudiaron el instructivo y la rúbrica del examen y fuentes sobre el diseño de láminas, y se rehízo la [presentación del examen](../10_recursos_visuales/47_presentacion-examen-2026-11-23.md) en cuatro rondas de revisión: 46 láminas, títulos de 64 px y nada bajo 26 px, cinco láminas nuevas (método, proceso, señal, flujo técnico y ética), sin GIF y con el logo fijo en alta resolución. El guion bajó de unas 2.300 a 1213 palabras: 9:26 a un ritmo normal ([guion](../10_recursos_visuales/presentacion-examen/guion-examen-2026-11-24.md)). Se entregó un [PDF de revisión](../10_recursos_visuales/presentacion-examen/relevo-presentacion-examen-2026-11-24.pdf) de 7,96 MB. | [D-189](../09_decisiones/registro-de-decisiones.md#d-189--la-presentación-del-examen-es-un-pdf-sin-animaciones-de-9-a-10-minutos) |
| 24 nov. | Consulta, corrección y encargo | Preguntó si se contrastó la memoria con todos los comentarios recientes de los profesores y si se revisó todo. Pidió actualizar los anexos con todas las pantallas de la app y las variantes del logo, explicar mejor la cromática (la decisión y cada color), revisar que no queden viudas ni páginas con una columna diminuta de texto —una columna puede quedar solo si está casi llena; si no, rellenar con imágenes reales de libros, autores, objetos o referentes— y hacer múltiples revisiones, porque es la memoria definitiva. | Un contraste de los 17 comentarios del PDF y las notas del 18 encontró tres puntos, ya corregidos: la repetición de la página 19, el Resumen sobre 300 palabras y los índices (más margen y sin cajas). La paleta explica cada color. Seis imágenes reales de las fuentes y del objeto rellenan los finales cortos; las figuras son 40. Los anexos F, H e I suman las 18 pantallas de la app 4.7.2, las variantes del logo y la pregunta vigente. | [D-190](../09_decisiones/registro-de-decisiones.md#d-190--figuras-con-un-orden-de-lectura-claro-esquemas-sin-fichas-y-menos-comas) |
| 24 nov. | Consulta y encargo | Preguntó si hay acceso a Figma y a la presentación más reciente, la del examen. Pidió un fork en su computador para trabajar en ella: perfecta, de 10 minutos como máximo y con todo el proyecto. Después dijo que no puede iniciar sesión en Claude desde Safari para el conector. | Sin el conector se trabajó en el navegador de la app con la sesión de Figma del autor. Se duplicó «Relevo — Examen de título (diciembre 2026)» y la copia quedó como [versión de 10 minutos](../10_recursos_visuales/48_presentacion-examen-2026-12.md): 33 láminas en 9 min 19 s, con el problema primero, y 15 láminas de respaldo que se saltan al presentar. Se renumeraron los folios y se corrigieron 24 textos contra la memoria v8. También se reescribieron todas las notas del presentador. El original no se tocó. Quedaban por confirmar la versión de la app de la lámina 22 y el nombre del profesor Gallardo, resueltos en el pedido siguiente. | — |
| 24 nov. | Corrección, consulta y encargo | Pidió borrar las notas del presentador, armar un documento con el guion de la presentación, natural y con el texto literal de lo que dice, y perfeccionar el diseño de las láminas. Recordó trabajar siempre desde la memoria. Dijo que la versión de la APK está en el repositorio y que el nombre del profesor es el de la memoria. Preguntó si la memoria reciente estaba en el repositorio y sugirió usar la app de Figma del Mac. | La memoria v8 está en `main` desde el commit `2ef5eb1`. Se trabajó en la app de Figma del Mac con un plugin local, más preciso que el navegador, sobre la misma copia. Se afinó el diseño: la lámina 22 dice 4.7.2, los enunciados parten en el margen, la lámina 8 se rehízo con el patrón de la 6, y títulos y textos tienen líneas equilibradas ([documento 48](../10_recursos_visuales/48_presentacion-examen-2026-12.md)). Se borraron las notas de las 48 láminas y se verificó que ninguna perdió capas. El [guion](../10_recursos_visuales/49_guion-presentacion-examen-2026-12.md) dura 9 min 39 s, con frases para acortar, las láminas de respaldo y 21 respuestas preparadas, en Markdown, Word y PDF. La portada mantiene «Simón Gallardo». | — |
| 24 nov. | Corrección y encargo | Pidió que los temas fundamentales tengan su propia lámina, en especial los tres ámbitos del marco teórico; que la presentación sea fiel a la memoria, sin errores y con un hilo fácil de seguir para quien no sabe nada del tema, y que cada lámina tenga un sentido, una tras otra. Pidió escribir sin dar nada por obvio y un guion más natural, menos apurado y con un poco más de texto, porque habla rápido. | La [presentación](../10_recursos_visuales/48_presentacion-examen-2026-12.md) sigue ahora el orden de los capítulos de la memoria, en cuatro partes que se leen arriba de cada lámina, junto al capítulo. Entraron al recorrido el ocio digital, los tres ámbitos del marco teórico, la idea de diseño, la justificación, las dos situaciones de uso y cómo funciona por dentro; los antecedentes se reunieron en una lámina nueva. Quedan 40 láminas y 9 de respaldo. El [guion](../10_recursos_visuales/49_guion-presentacion-examen-2026-12.md) se reescribió con ese hilo: une cada lámina con la anterior, explica los términos y dura 9 min 50 s a un ritmo rápido. | — |
| 25 nov. | Corrección y encargo | Pidió que el guion no copie la memoria y vaya de la mano con cada lámina, que explique mejor cada cosa con palabras simples, sin resumir, para quien pierde el hilo con facilidad, y reducir láminas donde se pueda. Aclaró que la presentación no es la memoria en láminas, sino la que reúne el proyecto para la comisión. | La [presentación](../10_recursos_visuales/48_presentacion-examen-2026-12.md) pasó de 40 a 29 láminas y cuenta el proyecto en cuatro partes: el problema, lo que investigué, la propuesta y la prueba. Cada ámbito del marco teórico conserva su lámina, las tres causas quedaron en una sola y 21 láminas de detalle pasaron al respaldo. Arriba a la derecha va el tema, sin número de capítulo. El [guion](../10_recursos_visuales/49_guion-presentacion-examen-2026-12.md) dice dónde mirar en cada lámina y explica sus ideas en simple: 9 min 55 s a un ritmo rápido, con 24 respuestas preparadas. Se repuso el rótulo «Relevo, en una frase» de la lámina 2, que había desaparecido. | — |
| 25 nov. | Corrección y encargo | Dijo que el guion seguía poco natural y pidió que sea lo que dirá literalmente, claro, eficiente y en español de Chile. Dijo que no entendía algunas láminas de datos, sobre todo la 6, y exigió consistencia en el diseño: hay títulos grandes en negro y otros chicos en gris. Recordó una nota del profesor sobre la motivación y de dónde nace el problema. | Todas las láminas siguen ahora un solo sistema de títulos: grande y negro arriba, bajada gris debajo y el contenido a la misma distancia, también en el respaldo. La lámina 3 cuenta de dónde nace el problema: la experiencia del autor, la de otras personas y el contexto, como pide la nota del 18 de noviembre sobre el planteamiento como universo. Las láminas 6, 12, 25 y 26 explican sus cifras en simple. El [guion](../10_recursos_visuales/49_guion-presentacion-examen-2026-12.md) se reescribió en un tono hablado: dice «celular», usa preguntas como «Pero, ¿por qué pasa esto?» y dura 9 min 47 s. | — |
| 25 nov. | Corrección y encargo | Señaló frases del guion que nadie diría, como «La idea en una frase:» y «Abajo, las cuatro partes.». Pidió definir un concepto como el ocio digital antes de usarlo, decir qué se preguntó en la encuesta y cómo se une con lo anterior, y ser específico: «el momento» de qué, qué «sistema», el uso de qué. Pidió explicar más y mejor, sin centrarse en los segundos. | El [guion](../10_recursos_visuales/49_guion-presentacion-examen-2026-12.md) se reescribió entero. La portada define ocio digital, intenciones personales y phygital. La lámina 6 dice qué preguntó cada fuente y cómo la encuesta sigue al estudio. Cada frase vaga dice de qué habla y entran los elementos que se saltaba, como el plan, los ocho criterios y las etapas de la prueba. Dura unos 14 min 20 s a ritmo rápido, bajo los 15 minutos del instructivo y por sobre los 10 que el autor había pedido. Las láminas no cambiaron. | — |
| 25 nov. | Encargo y consulta | Dijo que la presentación estaba bien hecha y que la revisará al día siguiente. Pidió subirla al repositorio, volver a la memoria y preguntó si su diseño estaba terminado. | La presentación y el guion ya estaban en `main`. La memoria v8 compuesta estaba cerrada desde el 24 de noviembre; quedaban puntos de contenido y una rama sin unir, `iconos-lucide`, con la app 4.8.2 y los puntos de fondo. | — |
| 25 nov. | Decisión y encargo | Pidió plantear los tres puntos de fondo con decisiones y opciones. Dijo que las fuentes anteriores pueden ser fundamentales, que el objeto no se imprime por ahora y queda como prototipo, que los íconos se actualizaron, y preguntó si la memoria los tenía. Propuso sumar a los anexos los primeros conceptos, de cuando el proyecto se llamaba Invisible, y un par de *wireframes* viejos. Eligió *sentido de agencia*, un párrafo y un esquema para la tensión, los cinco párrafos del planteamiento escritos de forma natural, sin parecer una lista, y los íconos de la 4.8.2 con las pantallas en la 4.7.2. | Se unió a `main` la rama `iconos-lucide`, y la versión de trabajo de la presentación y su guion pasaron a los documentos 48 y 49. La [memoria compuesta](../08_memoria/memoria-1920x1080/memoria-relevo-v8-1920x1080.pdf) suma el sentido de agencia, el universo del problema, la tensión en la decisión con la Figura 16, tres términos del glosario, cuatro referencias y los íconos de Lucide: 73 páginas y 41 figuras, cada una junto a su mención. Los [anexos](../08_memoria/anexos/anexos-relevo.pdf) suman In(Visible), las tres propuestas de julio y dos pantallas de la primera versión de la app, y el Anexo H describe los íconos de la 4.8.2: 135 páginas. | D-191, D-192 |
| 25 nov. | Corrección, consulta y encargo | Pidió revisar que cada término del glosario se use y decir en qué se basan sus definiciones; que una figura no se mencione en una página y aparezca en la siguiente, salvo a página completa y diseñada para ese espacio; preguntó si es legal y ético usar figuras de otros lugares. Pidió rehacer las figuras difíciles de entender (el método Framework vacío, los estados con “Borrador”, cómo funciona Relevo), capturas más grandes, “tono de comunicación” en vez de “voz”, sin comillas angulares ni la frase del lila, “tres personas” en vez de “tres hogares”, la marca de Relevo en el mapa, figuras vecinas a la misma altura, la página 14 sin una columna sola, la Figura 1 propia y la Figura 14 fuera. Pidió leer la memoria entera para recordar el contexto. | [Memoria v8](../08_memoria/memoria-1920x1080/memoria-relevo-v8-1920x1080.pdf) de 75 páginas y 39 figuras: cada figura en la página de su mención o a página completa en la siguiente; tres figuras de otras fuentes fuera y la Figura 1 propia; síntesis nuevas que cierran los capítulos 4 y 7; el Framework con los códigos de cada entrevista; los estados con “En preparación”; cómo funciona Relevo en ocho pasos; capturas de la 4.7.2 a página completa; el glosario con su criterio. Respuesta legal: citar no da permiso; lo seguro es rehacer desde los datos o la idea. | D-193, D-194 |
| 25 nov. | Corrección y encargo | Volvió a la presentación. Pidió menos palabrería y menos texto innecesario, que fuera más directa y clara, y resolver una nota que dejó en una lámina. Pidió explicar mejor Relevo y su proceso, sin palabras raras ni una lámina de Relevo en corto, porque es una presentación seria. Pidió una lámina del sistema completo, incluido Supabase, dos o tres láminas menos sin perder información relevante, arreglar el guion y un cierre que deje claro a qué respondió el proyecto: a la pregunta o a la hipótesis. | La [presentación](../10_recursos_visuales/48_presentacion-examen-2026-12.md) pasó de 29 a 26 láminas: tres uniones, “El sistema completo” con Supabase y el panel de la prueba, y “Qué respondió el proyecto”, que separa la respuesta a la pregunta (en parte) de lo que pasó con la hipótesis (compatible con los resultados, sin probarse). La nota se resolvió con “sí, 1 de cada 2 veces”. El [guion](../10_recursos_visuales/49_guion-presentacion-examen-2026-12.md) se reescribió más directo, con unos 13 min 51 s y dos respuestas preparadas nuevas. | — |
| 25 nov. | Corrección | Pidió rehacer rápido la lámina 24, “Qué respondió el proyecto”, con la pregunta y la hipótesis tal cual y dejando claro qué se cumplió y qué no. Recordó que el soporte es el Tag. | La lámina 24 muestra la pregunta y la hipótesis copiadas de la lámina 14. Bajo la pregunta va la respuesta: casi siempre recordaron a tiempo, sin poder atribuirlo al Tag ni al lugar. Bajo la hipótesis va el resultado: compatible, pero no probada. Abajo van los tres supuestos con su veredicto: la asociación se cumplió casi siempre, la decisión se cumplió y el soporte, el Tag, en parte. El autor dejó la etiqueta como “Soporte (el Tag)”. El [guion](../10_recursos_visuales/49_guion-presentacion-examen-2026-12.md) la sigue y dura unos 13 min 59 s. | — |
| 25 nov. | Encargo | Pasó a examen. Entregó el feedback del Pase: la pauta escrita de los profesores, el feedback oral y la transcripción de su presentación. Sumó sus notas sobre la memoria, la presentación, el montaje y la comisión. Pidió ordenar todo, subirlo al repositorio y empezar por la memoria, que debe quedar lista hoy, con la revisión de fuentes como prioridad. Preguntó cómo montar el examen, con dos proyecciones y una demostración real, y pidió investigar el perfil de la comisión y analizar su feedback del Seminario. | El [feedback del Pase](../01_contexto_y_fuentes/feedback-pase-2026-11-25/README.md) quedó en el repositorio, con las notas ordenadas por tema y una propuesta de montaje. La [tarea 18](por-hacer.md#18-después-del-pase-memoria-final-presentación-montaje-comisión-y-estudio) ordena lo que falta. La [memoria compuesta](../08_memoria/memoria-1920x1080/memoria-relevo-v8-1920x1080.pdf), de 75 páginas, suma el indicador del objetivo 4, qué se puede afirmar y qué no, cómo validar el objeto propio y el consentimiento en el Anexo I, con una tabla de aceptación. Los [cambios tras el Pase](../08_memoria/cambios-tras-el-pase-2026-11-25.md) dan el antes y el después de cada uno. Se sumó una [ficha de estudio](../10_recursos_visuales/50_ficha-de-estudio-examen-2026-12.md). El [documento de la comisión](../10_recursos_visuales/51_comision-del-examen-2026-12.md) reúne el perfil público de Aarón Montoya-Moraga y Sofía Suazo, su feedback del Seminario, quince preguntas probables y nueve vacíos; con él se corrigieron cuatro detalles de coherencia de la memoria. “Critic” no se pudo verificar. La [verificación de referencias](../08_memoria/verificacion-de-referencias-2026-11-25.md) cruzó todas las citas, contrastó 42 obras con su fuente y aplicó nueve correcciones en la memoria y el Anexo H. | — |
| 25 nov. | Consulta y encargo | Dejó abierta su sesión de la biblioteca de la UDP en el navegador de Claude y preguntó qué faltaba, con una lista detallada, planes e ideas. | Con la biblioteca se comprobaron McDaniel y Einstein (p. S138), Guynn et al. (p. 296) y Middlebrooks y Green (p. 138). Kirsh (p. 38) quedó pendiente porque ScienceDirect bloquea el navegador de Claude. Lo que faltaba quedó en la [tarea 18](por-hacer.md#18-después-del-pase-memoria-final-presentación-montaje-comisión-y-estudio). | — |
| 25 nov. | Encargo | Autorizó usar su computador como haga falta. Pidió que la memoria quede terminada hoy, con un nivel enorme de detalle, y en IDML para editarla. Pidió separar del borde un título de panel que casi lo tocaba: era “Agradecimientos”. | El título de cada panel se achica si una palabra no cabe, con el mismo margen a ambos lados. Se revisaron las 75 páginas: ninguna cifra, página ni inicial queda sola al comienzo de una línea, y la Tabla 4 ya no deja dos filas en una página casi vacía. El paquete para abrir el IDML en Affinity, con sus vínculos y tipografías, quedó en “Relevo memoria final”, en Documentos. | — |
| 25 nov. | Encargo | Pidió que en el IDML también se puedan editar los textos de las figuras, sin romper su diseño. | Todo el texto del [IDML](../08_memoria/memoria-1920x1080/README.md) es editable: los textos de las siete figuras dibujadas aparte, los números, letras y leyendas de las piezas y los títulos de los paneles. Exportado desde Affinity, el IDML da el mismo PDF: las 25 145 palabras quedan en su lugar. Para eso, 43 textos de figuras y tablas y las direcciones de 96 referencias repiten con saltos forzados los cortes del PDF. De paso, el PDF ya no empieza una línea con la raya de cierre de un inciso y corta las direcciones después de una barra. | — |
| 25 nov. | Encargo y corrección | Pidió adjuntar la memoria en PDF y el IDML y subirlos al repositorio. Preguntó qué falta por afinar. Señaló que en la foto c de la Figura 32 el Tag está más abajo que como se ve en la memoria, y que la pantalla de “Oír la señal” del flujo de la aplicación no es de la app y debe serlo. | Se adjuntaron el PDF y el IDML, que ya estaban en `main`. La Figura 21 muestra en “Oír la señal” la pantalla de la señal de la aplicación, de la serie 4.7.2 de las demás capturas, y su nota lo explica. La foto c de la Figura 32 se encuadra más abajo y el Tag se ve entero. Los [cambios tras el Pase](../08_memoria/cambios-tras-el-pase-2026-11-25.md) suman los dos. | — |
| 25 nov. | Encargo | Pidió un plan para aprenderse todo Relevo y saber responder a las posibles preguntas de la comisión. Lo estudiará a diario y le cuesta un poco aprenderse las cosas, así que pidió una forma de aprenderlas fácilmente. | El [plan de estudio](../10_recursos_visuales/52_plan-de-estudio-examen-2026-12.md) y su herramienta diaria, [Repaso Relevo](../10_recursos_visuales/52_repaso-relevo.html), publicada en claude.ai solo para el autor. El método usa las ideas de Relevo: un primer paso pequeño, la historia en siete lugares de la casa, recordar antes de mirar, repaso espaciado y nada de rachas. Trae 74 tarjetas, 36 preguntas con respuesta en tres pasos (respuesta, dato y límite), frases puente, simulacros y un calendario del 26 de noviembre al examen. Cuatro respuestas quedan para que el autor las decida. | — |
| 25 nov. | Encargo | Pidió eliminar ahora la página publicada de Repaso Relevo. | No se pudo desde la sesión: borrarla necesita la confirmación del autor. Queda indicado cómo hacerlo desde claude.ai. El plan ya no enlaza la página publicada; la herramienta sigue en el repositorio y guarda el avance en el navegador. | — |
| 25 nov. | Corrección | Prohibió hacer artefactos y todo lo que se guarde en la nube o se comparta con otras cuentas de Claude: todo debe estar solo en su computador o en el repositorio. | La página publicada ya no existe. Repaso Relevo quedó como página local: guarda solo en el computador, no carga nada de internet y hay una copia en Documentos. La regla quedó en `CLAUDE.md`. | Regla permanente en `CLAUDE.md` |
| 26 nov. | Consulta | Preguntó si falta algo en la memoria o si solo queda su revisión manual para la entrega. | No falta contenido: la memoria compuesta no tiene marcas pendientes, sus 43 figuras y tablas llevan nota, están los anexos A a I y los capítulos suman unas 15 300 palabras, en un PDF de 13,6 MB. Quedan la lectura del autor, la página de Kirsh (p. 38), el nombre del archivo y la entrega del 1 de diciembre. Como opción, la planimetría del objeto en el Anexo H. | — |
| 26 nov. | Encargo | Pidió hacer “lo de los 3D”, simple y fácil: la planimetría de Relevo Home y Go. | El [Anexo H](../08_memoria/anexos/anexo-h-identidad.md) suma “H.8 El objeto: planos, corte y piezas”: los planos acotados de Home y Go en planta y alzado (Figura H12), el corte de Go (Figura H13), las piezas de Home (Figura H14) y la Tabla H7, con lo que hace cada pieza, su variante y los gramos de PLA. Las medidas salen del modelo 3D y coinciden con la memoria: 52 × 13,4 mm y 44 × 54,5 × 11,4 mm. Los anexos en Word y PDF se regeneraron, con 138 páginas. La memoria no cambió. | — |
| 26 nov. | Encargo | Pidió adjuntar en el chat la última versión de los anexos, el IDML, el PDF de la memoria y lo que usará para estudiar. | Se adjuntaron la memoria en PDF y en IDML, los anexos en PDF y en Word, Repaso Relevo y el plan de estudio, desde el paquete de Documentos, que coincide con el repositorio. | — |
| 26 nov. | Encargo | Pidió mejorar y perfeccionar cómo estudiar Relevo, y subirlo a GitHub Pages si se podía, con su avance guardado. | [Repaso Relevo](../10_recursos_visuales/52_repaso-relevo.html) arma una sesión guiada para cada día según el tiempo que haya, con cifras de cuatro opciones, pistas de tres claves, voz, grabación, lo que más cuesta, copias y códigos del avance y recordatorios. Suma el objeto, las tres personas y cómo decirlo: 100 tarjetas, 39 cifras y 39 preguntas. Quedó en GitHub Pages (https://joan1542003-byte.github.io/proyecto-titulo/), instalable y usable sin internet. El avance se guarda en el navegador de cada dispositivo, sin cuentas ni servidor. El [plan de estudio](../10_recursos_visuales/52_plan-de-estudio-examen-2026-12.md) lo explica. | — |
| 26 nov. | Corrección | Dijo que el avance debía guardarse en un servidor. Entre Supabase y un repositorio privado de GitHub, eligió Supabase. | El avance se guarda en un servidor de Supabase que solo acepta su clave de sincronización, y también en el navegador de cada dispositivo. Cada dispositivo se conecta una vez en Mi avance; al abrir la página se une lo del servidor con lo del dispositivo. La clave quedó solo en Documentos, fuera del repositorio y de la página. | — |
| 26 nov. | Encargo | Inició sesión en Supabase y, como su cuenta no tiene el proyecto de la app, pidió crear uno. | Se creó el proyecto `repaso-relevo`, gratuito, con dos tablas y dos funciones que solo responden a su clave ([SQL](../10_recursos_visuales/52_repaso-relevo-sitio/servidor-supabase.sql)). Se comprobó que una clave falsa se rechaza, que las tablas no se leen directo y que el avance de dos navegadores se une en el servidor. | — |
| 26 nov. | Encargo | Pidió armar la presentación oficial del examen a partir del feedback del Pase, con figuras y esquemas que ayuden a entender lo complejo. | [Presentación oficial del examen](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md): 27 láminas con una figura distinta en cada una, las definiciones en una rueda, cómo funciona Relevo en cinco estados, los criterios sobre la interfaz y en una tabla, la línea de tiempo y el respaldo “Del Seminario a hoy”. | D-195 |
| 26 nov. | Corrección | Aclaró que no tenía que ser en Figma: debía verse bien, con un PDF de 15 MB como máximo, y el otro formato podía ser más animado. | La presentación es una [página HTML animada](../10_recursos_visuales/53_presentacion-oficial-examen/README.md) que funciona sin internet, con vista del presentador, guion y cronómetro, y un PDF de respaldo de 42 páginas y unos 4 MB generado desde la misma página. | D-195 |
| 26 nov. | Corrección | Pidió seguir y perfeccionarla, y sumar los GIF de la app a 1,2 veces su velocidad. | Tres grabaciones de la app 4.8.2, aceleradas a 1,2 veces, en Preparar, Seguir en el teléfono y Decidir. En Preparar, la lista de preguntas sigue a la grabación. Se corrigió el orden de Decidir según la memoria, se quitaron indicadores y cápsulas, y el guion quedó en unos 14 min 8 s. | D-195 |
| 26 nov. | Corrección | Preguntó qué era lo que venía después de “Gracias”. Pidió animaciones más suaves y lentas que se reproduzcan solas, salvo las que pasan a otra lámina, ver más de la app en el teléfono a 1,2 veces y un diseño a nivel de Apple. | Lo que venía era el respaldo: ahora la presentación se detiene en “Gracias”, el respaldo se abre con R y va en un PDF aparte. Todo entra solo, con un resorte lento y sin rebote; la tecla solo cambia de lámina. Hay ocho grabaciones: una en cada momento de Relevo y cuatro en una lámina nueva, “La aplicación, más allá de un relevo”. Los teléfonos son más grandes y tienen el marco de un equipo real. Guion de unos 13 min 59 s. | D-195 |
| 1 dic. | Corrección | Revisó la memoria compuesta completa antes de la entrega y dejó unas treinta notas, entre cambios y preguntas: párrafos que no se entienden, nombres distintos para lo mismo, Relevo adelantado, la Figura 8 amontonada, láminas que cortan un párrafo, el fondo, los degradados, el presupuesto con cuatro Tags y su trabajo, los hallazgos, los enlaces y la figura de identidad. Pidió la versión que leerá la comisión, editable y sin errores. | La memoria quedó en 78 páginas, con 40 figuras y 4 tablas: cada nota, con su cambio o su respuesta, está en [cambios de la memoria final](../08_memoria/cambios-memoria-final-2026-12-01.md). Se rehicieron los textos de los capítulos 3, 4, 5, 7, 12 y 13, siete figuras y el presupuesto. El generador suma una regla para no cortar párrafos y los enlaces, y los anexos A, E, G e I se actualizaron. | D-196 |
| 1 dic. | Corrección | Pidió dejar el párrafo de 43 de 47 si lo habían pedido los profesores, revisar la memoria página por página, actualizar la presentación y el Repaso, volver a intentar Affinity y pedirle el acceso a GitHub sin el conector de Claude. | El párrafo vuelve al capítulo 5: lo pidieron los profesores el 18 de noviembre. La segunda lectura corrigió siete detalles de la memoria y cinco de los anexos, anotados en los [cambios de la memoria final](../08_memoria/cambios-memoria-final-2026-12-01.md). La presentación, sus PDF, el Repaso y los documentos 49 a 53 usan las cifras, las figuras y los nombres nuevos. El autor dio el acceso a GitHub en una ventana de su Mac, sin pasar el token por la IA: todo quedó subido a `main` y el Repaso, publicado. | D-196 |
| 1 dic. | Encargo | Pidió que las subidas a GitHub se hagan solas, sin que tenga que ejecutar nada. Dijo que revisará los textos y encargó visuales profesionales para el fondo o una pantalla secundaria del examen: en loop, con variantes, conectadas, casi sin texto, con gráfica en movimiento y sin ilustraciones. | Las subidas quedan a cargo de la IA. Se hizo una primera versión abstracta, que el autor descartó antes de publicarla. | D-197 |
| 1 dic. | Corrección | Pidió sacar el modo oscuro, los palitos y la construcción del logo, usar palabras o frases breves que no suenen a IA, explicar el sistema de forma orgánica, mostrar capturas reales de apps como Instagram y TikTok y no gastar en detalles menores. Recordó que el repositorio tiene capturas de la app. | Se hizo una segunda versión, una escena 3D con las pantallas reales de la app, TikTok y YouTube. El autor la descartó por ser 3D. | D-197 |
| 1 dic. | Corrección | Pidió no trabajar con 3D, solo gráfica en movimiento y shaders, con el minimalismo y la comunicación de Apple. | Se hizo una tercera versión, un loop plano de 87 segundos con frases grandes y textos de la app. El autor la descartó. | D-197 |
| 1 dic. | Corrección | Dijo que las frases de la app y “Querías leer” quedaban ridículas y vacías, y que nadie lee en el velador. Pidió sacar “Ninguna respuesta es mejor que otra”, usar capturas reales de Shorts, YouTube, TikTok e Instagram y las grabaciones de la app, y hacer algo más visual, con más efecto y natural. | Las [visuales](../10_recursos_visuales/54_visuales-examen/README.md) son un loop de 1 minuto y 48 segundos con efectos, casi sin palabras: quedaron la frase de marca y el logotipo. | D-197 |
| 1 dic. | Corrección | Le gustó la versión con efectos. Pidió que el logotipo no se vea como el objeto ni con sombras, una nube de pensamiento que se esfume cuando aparecen TikTok y los reels, un poco más de contexto, las tres opciones escritas y una frase final como “Relevo te devuelve la agencia”. Recordó que se repetirá durante todo el examen. | Las [visuales](../10_recursos_visuales/54_visuales-examen/README.md) duran 2 minutos y 6 segundos y tienen todo eso. El empalme se comprobó cuadro a cuadro y se corrigió un salto que tenía la versión anterior. Falta probarlas en la sala. | D-197 |
| 1 dic. | Encargo | Pidió que se le adjunten la memoria final, los anexos finales y sus editables, con claridad. | Se entregaron los cuatro archivos y una carpeta ordenada en su computador: la memoria en PDF y en IDML con sus vínculos, y los anexos en PDF y en Word. Son los mismos archivos de la entrega del día, sin cambios de contenido. | D-196 |
| 1 dic. | Consulta | Preguntó cómo escribir mejor el cierre del capítulo 3: “El capítulo siguiente busca en la teoría por qué” se entendía raro. | Se propusieron otras redacciones en el chat. El autor escribió “El capítulo siguiente lo explica desde la teoría”. | — |
| 1 dic. | Encargo | Revisó la memoria en Affinity y pidió leerla, opinar y corregir solo la ortografía, y después exportarla. Preguntó si en la página 16 convenía nombrar el anexo en vez del capítulo 7. | Se corrigieron dos erratas y el PDF quedó con sus enlaces en la carpeta de entrega. La página 16 conserva “capítulo 7”, porque ese capítulo cuenta la encuesta y el Anexo B tiene sus recuentos. | — |
| 2 dic. | Encargo | Pidió leer la memoria entera, entenderla, revisar cada cita y actualizar la presentación y el material de estudio, sin artefactos de Claude. La entrega es el 2 de diciembre. | Se hicieron nueve correcciones de ortografía en Affinity y el PDF nuevo, con sus enlaces, quedó en la carpeta de entrega junto al editable. Las 103 referencias tienen cita y formato APA 7. La presentación, sus PDF, el Repaso y la ficha siguen la memoria revisada ([revisión](../08_memoria/revision-memoria-final-2026-12-02.md)). | — |
| 2 dic. | Decisión y encargo | Pidió revisar todo contra su versión. Decidió los cinco puntos pendientes: quitar la repetición si no era necesaria, mes y medio también en el anexo, conservar su cambio del objetivo 4 dándole sentido y cambiar “feedback” por “comentarios”; no entendió el de las fechas del rediseño. Pidió ver el PDF, el IDML y el Word y el PDF de los anexos. | Se aplicaron las cuatro decisiones en la memoria, el Anexo G, la presentación y el Repaso. Se corrigieron una frase oculta al final de la página 8 y el número de la Figura 7 en el índice. Como Affinity no exporta IDML, el borrador recibió el texto final y el generador hizo un IDML nuevo, con el mismo texto ([revisión](../08_memoria/revision-memoria-final-2026-12-02.md)). | — |
| 2 dic. | Decisión y encargo | Pidió corregir las fechas del rediseño para que queden correctas. Avisó que los anexos van en el mismo PDF que la memoria, bien unidos y con 15 MB como máximo. | La nota de la Tabla 4 dice “Entre el 5 y el 9 de noviembre, el rediseño de la aplicación incorporó…”. La memoria y los anexos quedaron en un PDF de 216 páginas y 12,1 MB, con marcadores, todos sus enlaces y enlaces a cada anexo ([unidor](../08_memoria/memoria-1920x1080/unir-memoria-y-anexos.py)). | — |
| 2 dic. | Encargo y consulta | Preguntó si los anexos llevan su propia lista de referencias. Pidió la contraportada al final de la memoria y no del anexo, revisar que cada fuente y cada enlace funcione, contar las palabras, enlazar los índices de la memoria y de los anexos con sus páginas y comprobarlo, y decir si está listo para la entrega. | La contraportada cierra la memoria (página 78) y los anexos van de la 79 a la 205. Los índices llevan a su página: 32 filas, 85 tablas y figuras y 195 enlaces de los anexos. Las 126 direcciones se probaron; solo mindicador.cl estaba caído. Los capítulos tienen unas 19 300 palabras ([revisión](../08_memoria/revision-memoria-final-2026-12-02.md)). | — |
| 2 dic. | Decisión | Confirmó que el anexo sigue como documento aparte, en el mismo PDF, sin listas por anexo, y que sus referencias van a la lista de la memoria si así lo piden la UDP y APA 7. Pidió no mover la Figura 7. | APA 7 pide una sola lista. Las Referencias de la memoria suman las 28 obras de los anexos: son 131. Cambian las letras de tres citas (Google s. f.-a y Lucide Contributors s. f.-b y s. f.-c). La Figura 7 no se movió. | — |
| 2 dic. | Decisión | Dijo que no hace falta editar el IDML si se puede hacer sin él: solo falta que las referencias de la memoria incorporen las de los anexos, en APA 7. | La lista se cambió en Affinity, con la letra en 16 puntos para que quepa en las mismas páginas. El PDF de 205 páginas y 12,0 MB y el editable quedaron en la carpeta de entrega. El IDML conserva la lista anterior. | — |
| 2 dic. | Consulta | Preguntó cuánto texto tiene la memoria sin la motivación personal ni la bibliografía, por qué subió, qué cambios específicos se hicieron, qué se alteró de la memoria y por qué se tardó tanto. | Capítulos 2 a 14: 18 134 palabras de texto corrido, 19 132 con títulos y notas de figuras y tablas y 19 850 con el contenido de las tablas. Subió desde el Pase (15 560) con la v8, entre el 21 de noviembre y el 1 de diciembre; los cambios del 1 y el 2 de diciembre no lo subieron. Se listaron todos los cambios frente a la versión del autor, comparadas palabra por palabra. | — |
| 2 dic. | Pedido | Pidió la última revisión total de cada página del PDF, memoria y anexos, y de cada cita, antes de la entrega. | Se leyeron las 205 páginas en texto e imagen. Las 294 citas calzan con las 131 referencias. Se corrigieron erratas y remisiones de los anexos (128 páginas; PDF de 206). Siete detalles de la memoria quedaron anotados porque necesitan Affinity y no alcanzaban antes de las 18:00. | —
| 2 dic. | Pedido y decisión | Pidió corregir lo que no alcanzó, por el método que sirviera mejor y sin dejar ningún error: dejar la Tabla D2 si tiene sentido, corregir las fechas del Anexo D, citar bien el Anexo I, verificar las referencias y revisar la Figura 22. | La memoria se corrigió en Affinity: los siete detalles, la nota de la Figura 22 (perfil de prueba sin Tag), la Tabla 4 y la referencia de Lewis et al. (2013), que cita el UMUX-Lite del Anexo I. En la Tabla D2, la fila del pitido pasa al criterio 8. Anexos de 129 páginas y PDF de 207, con 132 referencias. | —
| 2 dic. | Pedido y decisión | Pidió arreglar los detalles menores y el orden de los anexos si APA 7 lo pide, sin errores, y revisar lo hecho. Después pidió no usar Affinity sino editar el PDF directo, porque no le interesa el IDML, y avisó que se entregaba en 20 minutos. | Se corrigieron los anexos (datos, kSafe, Wobble, F3, H, I) y ocho detalles de la memoria directo en el PDF (pp. 17, 23, 35, 40, 47, 54, 64 y 76), con lo que las letras de los anexos y la Figura 12 quedan en el orden de su primera mención. El índice de la p. 74 ya no enlaza las etiquetas a páginas equivocadas, los enlaces apuntan a la página según la norma PDF y el autor es Johan Maximiliano Yantén Acevedo. Quedaron sin cambiar la nota de la Tabla 3 y “Claude Code” en la p. 36, porque no cabían sin rehacer la página, y el .af no trae los cambios del PDF. | — |
| 3 dic. | Pedido | Pidió que Repaso Relevo guarde sus respuestas en su sitio de GitHub y que el servidor no se pause. | El sitio ya estaba publicado con la versión del 2 de diciembre. El servidor de Supabase estaba pausado. Se añadió un trabajo de GitHub Actions que lo consulta cada dos días para que no vuelva a pausarse. Falta reactivarlo desde el panel de Supabase con la cuenta del autor. | — |
| 3 dic. | Pedido | Pidió el enlace del sitio de estudio, saber si incluía las preguntas de su comisión y un repaso muy completo para aprenderse todo. | El servidor de Supabase volvió a responder tras reactivarlo. Repaso Relevo creció a 374 tarjetas, 102 cifras y 102 preguntas, todas sacadas de la memoria final, sus anexos y el estudio de la comisión. Se extendió el plan hasta el examen y se corrigieron dos datos. | — |
| 3 dic. | Pedido | Pidió cambiar la clave del servidor de Repaso Relevo por una que eligió. | Se registró la nueva en Supabase y se borró la anterior; no había avance guardado que mover. La página acepta claves cortas y el archivo de la clave en Documentos quedó al día. La clave no está en el repositorio. | — |
| 6 dic. | Pedido | Autorizó quitar la clave de Repaso Relevo, porque el sitio es solo para él. Pidió mejorar la interfaz y sumar más estudio, con un aprendizaje fácil, rápido, entretenido e interactivo, como una app: retomar, reforzar, 5 minutos y profundo. | Se rediseñó como app con cinco pestañas. Se sumaron 15 lecciones por capítulo, 110 de verdadero o falso, 60 frases para completar, 14 secuencias para ordenar, parejas de cifras e idea central, con atajos, puntos y racha. La clave va fija en la página y cada dispositivo se sincroniza solo. Todo sale de la memoria, sus anexos y el documento 51. | — |
| 7 dic. | Pedido | Pidió perfeccionar Repaso Relevo, ordenarlo por categorías, guardar sus errores para reforzarlos y que se investigara cómo aprenderse todo antes del examen. | Se sumaron Mis errores (cada fallo vuelve hasta salir bien en tres días distintos), 17 temas con su preparación, un diagnóstico de 34 preguntas y una sesión que parte por los errores. Se verificaron 16 estudios sobre cómo estudiar; la app los aplica y los cita en APA 7, con un plan hasta el 14 de diciembre. | — |
| 7 dic. | Pedido | Pidió perfeccionar el diseño y los métodos de Repaso Relevo, porque algunos no ayudaban a aprender haciendo. | Tarjetas, preguntas y lecciones se responden escribiendo o dictando, y la app marca qué ideas clave faltaron. Completar se escribe y las cifras se dicen antes de ver opciones. Se sumaron Explícalo y Arma tu respuesta, y Practicar se ordenó por lo que más enseña. Se verificaron ocho estudios más sobre aprender produciendo la respuesta. | — |
| 8 dic. | Pedido | Pidió perfeccionar la presentación del examen, que sea completa, bien diseñada y fácil de entender, tenerla en la nube para abrirla el día del examen (preguntó por Vercel o Netlify) y poder cambiar textos con los cambios guardados para todos los equipos. | Se publicó en GitHub Pages del mismo repositorio, como joan, sin crear otra cuenta, y funciona sin internet después de abrirla una vez. Se sumó una barra de controles y un modo para cambiar textos y guion, que guarda en el Supabase de Repaso Relevo con historial de versiones. Se ordenaron los rótulos de la lámina 7 y se rehízo el PDF. | — |
| 8 dic. | Pedido | Aclaró que el día del examen habrá internet y pidió controlar las diapositivas desde el teléfono. | La tecla T, o el botón Teléfono, muestra un código QR. El teléfono lo escanea y queda como control remoto por internet, con la lámina en pantalla, el guion, el cronómetro, la lista de láminas, la pantalla negra y el respaldo. Usa Realtime de Supabase en el mismo proyecto, sin guardar nada. Se probó en dos pestañas y con el lector de QR de macOS; falta probarlo con su teléfono. Ver [documento 53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md). |
| 8 dic. | Pedido | Pidió que la presentación quedara perfectamente planeada y planteada: el orden, los textos, las animaciones y las microanimaciones. Aclaró que no hace falta un código QR: basta que el sitio, que solo él conoce, tenga un inicio con el editor, la presentación, el video en loop y el control. | La presentación se replanteó en 29 láminas, con una figura por idea, y lo de cada lámina aparece cuando el guion lo nombra. El sitio abre un inicio con cuatro entradas y el control usa siempre el mismo canal, sin código QR. [Documento 53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) | — |
| 8 dic. | Corrección y consulta | Pidió que las animaciones partan antes, sin abusar del desenfoque y sin el subrayado amarillo, con degradados sutiles en vez de colores planos y colores con una asociación real, como en los supuestos y objetivos de “Qué respondió el proyecto”. Pidió quitar palabras y frases que no aportan, ordenar todo de forma natural y que no haya errores en el diseño, los textos ni el panel del día de la presentación. Preguntó si un proyector genérico HY300 puede conectarse a internet para proyectar el loop. | Lo de cada lámina parte apenas llega, en medio segundo y sin desenfoque, y no quedan subrayados. Cada color significa lo mismo en toda la presentación y lo demás es neutro, con degradados suaves. El objeto pasó después de la app y “Qué respondió el proyecto” se rehízo con “Se cumplió” y “En parte”. El editor y el control pasaron sus pruebas automáticas. Sobre el proyector, se recomendó reproducir el video desde un pendrive en loop, sin depender de internet, y confirmar el modelo exacto, porque con ese nombre se venden equipos distintos. | — |
| 8 dic. | Corrección | Pidió que lo de cada lámina aparezca casi a la vez, sin esperar 5 o 10 segundos, como en “Dónde nace el problema”, donde los tres orígenes tardaban en estar. Pidió que las animaciones sigan suaves y bien hechas, un diseño más legible y quitar la foto de la lámina que explica *phygital*. | Lo de cada lámina entra en una cascada breve, en orden de lectura, y queda completo en menos de dos segundos; solo la grabación de Preparar sigue al guion. Ya nada se atenúa, los grises son más oscuros y los criterios entran en el orden en que se leen. Se quitó la foto, y las dos definiciones con fuente quedaron con el mismo formato. Las pruebas del editor y del control pasaron, y las 35 páginas del PDF no tienen desbordes. | — |
| 8 dic. | Corrección | Pidió que no todo tenga animación y que las animaciones no sean demasiado rápidas. Pidió que la presentación sea lo más visual posible, con figuras y diagramas que expliquen. | Lo que se lee llega con la lámina y ya no se anima; las cifras no cuentan. Solo se mueven las figuras que explican algo, una tras otra y con calma: la primera a los 0,35 s y las demás cada 0,65 s, de cerca de un segundo cada una. Cada lámina queda completa en menos de cuatro segundos. Las láminas de puro texto tienen figuras: las tres causas, dos líneas de tiempo en las situaciones de uso, íconos en los objetivos, las etapas de factibilidad unidas por una línea con la condición entre una y otra, y cuatro círculos de color en el aporte. Las pruebas del editor, del control y de las frases de Preparar pasaron, y los PDF (35 y 9 páginas) se revisaron. | — |
| 8 dic. | Corrección | Pidió que cada diagrama y cada lámina se entiendan fácil y bien explicados, sin sobrediseño ni texto que abrume, para que la comisión no pierda el ritmo. Pidió apoyos visuales que expliquen y *mesh gradients* sutiles. | Se quitó el texto que repetía al guion o a otra lámina, y cada origen, causa y etapa quedó en una frase. La lámina 6 cambió su curva por dos barras grandes. Los rótulos de las figuras pasaron a 24 o 26 px y ningún texto mide menos de 22 px, salvo las fuentes. En la lámina 15 nada se atenúa: el momento actual lleva un anillo. Se sumaron una flecha con el nombre de Relevo en la lámina 26, el giro en verde en la línea del proceso y el nombre de los supuestos en la lámina 12. Los fondos y las superficies de color son *mesh gradients* sutiles, y el PDF pesa 6,9 MB. El guion anuncia las cuatro partes y dura 13 min 20 s. Las pruebas pasaron y las 35 páginas del PDF se revisaron. | — |
| 9 dic. | Corrección y pedido | Pidió revisar la presentación para que quede perfecta: que todo se entienda bien, que no se sienta densa y que la comisión, con solo verla y leerla, entienda todo. Pidió poder desactivar o activar láminas específicas en la configuración de la presentación. | El inicio suma Configuración, con un interruptor por lámina: las apagadas no salen al avanzar ni en el PDF, las demás se numeran seguidas y siguen a mano en Todas y en el celular por si hacen falta en las preguntas. Una revisión sin el guion, contrastada con la memoria, corrigió lo que podía confundir: qué es el Tag, qué cuentan los números de las láminas 24 y 26, el título de la lámina 23, el piloto como próxima prueba, la tensión cotidiana del aporte y las tres palabras siempre a la vista. Se alinearon textos y figuras de seis láminas. Las pruebas pasaron (57 casos de láminas ocultas, 24 de edición y 17 del control), el guion dura 13 min 30 s y el PDF pesa 6,7 MB. [Documento 53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) | — |
| 9 dic. | Corrección | Pidió que no todo tenga animación ni sea tan descriptivo (por ejemplo, el inicio del sitio) y que la presentación sea perfecta, con los controles funcionando sin errores el día del examen. | Solo se mueven las láminas 2 y 15; las demás llegan completas y quietas. El inicio lleva solo los nombres, y la configuración, el editor y el celular, textos breves. Una prueba de punta a punta en Chrome y en WebKit, con un Realtime falso, recorrió la presentación desde el celular y probó el presentador, las teclas, los cortes de red y las recargas. Se corrigieron: la flecha avanzaba a ciegas con la pantalla en negro, el presentador dejaba de seguir a la principal si esta se recargaba, B y R no funcionaban desde el presentador, F5 de un control de diapositivas recargaba y la pantalla del computador podía apagarse. Una revisión independiente encontró nueve fallas más, también corregidas: la falsa alarma de dos presentaciones al recargar, el cronómetro que arrastraba un ensayo, la conexión del celular que tardaba en volver o se quedaba en Conectando, la barra que no se escondía tras un clic, la grilla que no se cerraba con el control de diapositivas las teclas que se perdían tras un clic en el presentador y la página en blanco con un wifi que no anda o un error del servidor. Su informe final sumó nueve más, también resueltas: la conexión del computador muerta sin cerrarse, Esc en pantalla completa, una E sin querer, el trackpad, los cronómetros que se borraban al volver a la portada, versiones distintas sin aviso, la pestaña duplicada, la pantalla negra incompleta y un Tab sin querer. [Documento 53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) | — |
| 9 dic. | Pedido | Informó que la comisión cambió: Aarón Montoya-Moraga, Jacob Bustamante y Luca Dalbosco. Pidió investigar a cada integrante en relación con la UDP, ordenar qué tipo de preguntas podrían hacer, un método para aprender todo lo necesario en tres días, dirigir la presentación un poco más a la comisión y un plan de estudio. | El [documento 51](../10_recursos_visuales/51_comision-del-examen-2026-12.md) se rehízo con el perfil profesional público de cada integrante, sus fuentes y su nivel de confianza, siete tipos de preguntas y dieciocho preguntas nuevas en R-D-L. Se aclaró que Jacob Bustamante fue docente guía, no autor, de una memoria que un buscador le atribuía. De Luca Dalbosco no se encontró un vínculo público con la UDP. El [documento 52](../10_recursos_visuales/52_plan-de-estudio-examen-2026-12.md) trae el plan del 10 al 13 de diciembre en doce reglas, con horario y la mañana del examen, y la [base de investigación](../10_recursos_visuales/52_repaso-relevo-sitio/como-estudiar-investigacion.md) suma 39 referencias verificadas en Crossref. Repaso Relevo suma la lección 16, el filtro por integrante en sus 120 preguntas, el horario de cada día y rondas al día siguiente desde el 10. El guion de la presentación suma dos frases, en las láminas 17 y 23, y dura 13 min 38 s; las láminas no cambian y la prueba de controles pasó sin errores. [Documento 53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) | — |
| 9 dic. | Pregunta | Preguntó si se habían revisado los perfiles de la comisión en los sitios oficiales de la universidad. | No por completo: se habían usado la página del equipo docente de Diseño UDP y la ficha de Jacob Bustamante. Se revisaron completos los tres sitios oficiales: Diseño UDP (305 páginas y sus fichas), la Facultad y el directorio general de la UDP. Aarón Montoya-Moraga tiene ficha en los tres, con la línea de diseño computacional paramétrico de fuente abierta; Jacob Bustamante, solo en Diseño UDP; Luca Dalbosco, en ninguno. Una nota oficial de la UAI de 2023 suma su taller de fachada para TECHO. El [documento 51](../10_recursos_visuales/51_comision-del-examen-2026-12.md) y Repaso Relevo suman estos datos y tres tarjetas. | — |
| 9 dic. | Pedido | Pidió un plan de estudio con calma, no de 20 horas, centrado en la hipótesis, la pregunta de investigación, el desafío, las posibles preguntas y el marco teórico. | El [plan](../10_recursos_visuales/52_plan-de-estudio-examen-2026-12.md) baja a unas cinco horas en cuatro días, con siete reglas, una tabla de lo que hay que saber, otra del marco teórico y 26 preguntas probables. Repaso Relevo trae solo lo central del 10 al 15 de diciembre: 45 tarjetas, las lecciones 4, 5 y 10 y esas preguntas. La tarjeta del desafío pasó a decirlo tal cual la memoria. | — |
| 10 dic. | Pedido | Pidió actualizar desde cero la página de GitHub para estudiar: fácil, bien ordenada y por categorías, y sin preguntas tontas u obvias. | [Repaso Relevo](../10_recursos_visuales/52_repaso-relevo.html) se rehízo desde cero. Tiene cuatro secciones: Hoy, Temas, Preguntas y Ficha. Trae 68 tarjetas y 94 preguntas en seis temas, con lo central y el marco teórico primero, y 26 preguntas marcadas como las más probables. Se quitaron verdadero o falso, completar, ordenar, cifras sueltas y preguntas repetidas. Cada cifra se revisó contra la memoria. El avance anterior se conserva. Los documentos [51](../10_recursos_visuales/51_comision-del-examen-2026-12.md) y [52](../10_recursos_visuales/52_plan-de-estudio-examen-2026-12.md) se actualizaron. | — |
| 10 dic. | Pedido | Pidió volver a revisar la presentación completa, perfeccionarla y ser crítico, ir más allá de lo que se sabe, porque es la presentación de su vida. | Una revisión independiente leyó la presentación como lo haría la comisión, y una búsqueda reunió 26 fuentes sobre exámenes de grado, láminas y ensayo. Cambiaron los textos de 19 láminas y el guion, cada cambio contrastado con la memoria: la lámina 2 pasa a Tres conceptos, la 25 nombra los tres límites de la prueba, la 24 suma 21 de 21 y 13 de 21, y la 27 dice cómo se probará Relevo impreso y cuánto ayuda solo preparar un relevo. El guion dura 14 min 8 s y trae puntos de control por si el tiempo aprieta. Los controles no cambiaron y su prueba de punta a punta pasó completa. Se rehicieron los dos PDF y se actualizaron los documentos [53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md), [51](../10_recursos_visuales/51_comision-del-examen-2026-12.md) y [52](../10_recursos_visuales/52_plan-de-estudio-examen-2026-12.md), con seis preguntas nuevas en Repaso Relevo y una guía para responder. | — |
| 11 dic. | Pedido | Preguntó si se había revisado que las grabaciones de la app se vean y pidió asegurarlo. Pidió hacer bien la presentación, con dos revisiones independientes, ajustarla según lo que dijeran y después armar un guion para aprenderla y practicarla. | Las ocho grabaciones se probaron en Chrome y en Safari, y todas se ven. Las de Seguir, Oír y Decidir se recortaron de nuevo para mostrar lo que dice el guion. Dos revisiones independientes leyeron la presentación, el respaldo y el guion, y se aplicó lo que calzaba con la memoria: frases iguales a las de la memoria, el indicador del objetivo 4 en la lámina 13, una nota que dice que las grabaciones son del emulador, sin Tag, y una lámina 24 que ya no da por escrita la actividad en la notificación del teléfono, que esa semana era genérica. El guion dura 13 min 52 s. Repaso Relevo suma a4 y ajusta j9. Los controles pasaron su prueba de punta a punta y se rehicieron los dos PDF. El [guion para ensayar](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md) ordena el guion para aprenderlo, en una página sin internet y un PDF, con tres formas de verlo, puntos de control, frases fijas y versiones cortas. Se actualizaron los documentos [51](../10_recursos_visuales/51_comision-del-examen-2026-12.md), [52](../10_recursos_visuales/52_plan-de-estudio-examen-2026-12.md) y [53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md). | — |
| 11 dic. | Pedido | Pidió un teleprompter que se sincronice con lo que hay en cada lámina, y que su primera lámina sea literalmente la portada. | La presentación suma un [teleprompter](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#teleprompter): se abre con la tecla T, con un botón o desde el inicio en otro aparato, y sigue a la presentación en el mismo computador o por internet. La lámina 1 es la portada real. El texto sube al ritmo del guion y se detiene al final de cada lámina, y arriba dice si se va antes o después del guion. Una revisión independiente encontró nueve fallas, ninguna que impidiera presentar, y se corrigieron; las pruebas de punta a punta pasaron completas. Se actualizaron los documentos [53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) y [55](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md). | — |
| 11 dic. | Corrección y pedido | Pidió que en la lámina 1 el teleprompter no muestre texto, solo la portada; poder ajustar el tamaño, la velocidad y el guion; y una vista previa muy pequeña de lo que hay en pantalla en el resto de las láminas. | En el [teleprompter](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#teleprompter), la lámina 1 muestra solo la portada, lo más grande que cabe. Desde la lámina 2, una vista chica de lo que se proyecta queda arriba a la derecha y se pone negra con la pantalla negra. Los botones dicen Tamaño y Velocidad, con su valor, y Editar guion cambia el guion de la lámina actual, que se guarda igual que en el presentador. Una revisión independiente, en dos vueltas, encontró cuatro fallas importantes y diez menores, ninguna que impidiera presentar, y se corrigieron; las 35 pruebas pasaron. | — |
| 11 dic. | Corrección y pedido | Pidió poder editar el texto y agrandar o achicar la letra, que todo lo editado se guarde en la nube y aparezca en todos lados, y alguna que otra animación en la presentación, sin que todo se mueva. | Al editar las láminas (tecla E y [editor](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#cambiar-textos)), A− y A+ cambian la letra del texto elegido, entre 60 y 160 %, y Original la deja como estaba. El presentador suma A− y A+ para la letra del guion, y los ajustes del teleprompter también se guardan en la nube. Cada cambio avisa por el canal en tiempo real y llega en uno o dos segundos a los aparatos abiertos. La página del [guion para ensayar](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md) muestra el guion cambiado. Cinco láminas más se mueven al llegar: 4, 8, 18, 21 y 22. Las pruebas encontraron y corrigieron un bucle de avisos entre dos aparatos abiertos, y una revisión independiente encontró ocho fallas más, todas corregidas y vueltas a probar; las 35 pruebas anteriores siguen pasando. Se actualizaron los documentos [53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) y [55](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md). | — |
| 12 dic. | Corrección | Aclaró que en el teleprompter pensaba en toda la lámina de la presentación detrás del texto, con un negro encima con opacidad para que el texto se lea. | En el [teleprompter](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#teleprompter), la lámina que se proyecta queda detrás del texto, entera y lo más grande que cabe, con un negro al 85 % encima. **Negro**, con − y +, lo cambia entre 50 y 100 % y se guarda en la nube como los otros ajustes. La portada se ve de fondo sin el negro. Reemplaza a la vista chica. Una revisión independiente no encontró fallas de funcionamiento, y sus cuatro detalles se corrigieron: la barra cabe en una fila desde 1180 px, la portada muestra el negro al cambiarlo, no hay destello al dejarla y un aviso dice “Pantalla en negro”. La batería completa sumó 859 comprobaciones bien en 65 pruebas; lo que falló se repitió y pasó, salvo fallas conocidas de las pruebas. | — |
| 12 dic. | Pregunta y pedido | Preguntó si la presentación estaba adaptada para agradar a su comisión, ya que se conocen sus integrantes, y propuso, si era válido, alguna lámina adaptada a sus integrantes. | Se juzgó válido si cada lámina muestra lo que busca cada integrante con datos de la memoria y del proyecto, sin nombrar a nadie ni citar su obra. La [lámina 17](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) dice que el modelo 3D es paramétrico, y la 23, por qué hay conteos y no porcentajes. El respaldo suma R10, el modelo paramétrico, con Relevo Go a la misma escala para cinco medidas de la placa, y R11, lo que hizo el autor y lo que hicieron las herramientas de IA, según el Anexo E. Una revisión independiente contrastó cada frase con la memoria, el Anexo E y el modelo, y sus trece observaciones se aplicaron. Entre ellas, R10 aclara que solo se comprobó el modelo de 32 mm y R11 dice que las herramientas escribieron el código de la aplicación. La batería de 65 pruebas sumó 895 comprobaciones bien, y fallaron las mismas seis que con la versión publicada. El guion dura unos 13 min 54 s. Se actualizaron los documentos [51](../10_recursos_visuales/51_comision-del-examen-2026-12.md), 53 y [55](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md), la respuesta lu3 de Repaso Relevo y los PDF. Queda para el autor decidir la licencia del código y del modelo (a1). | — |
| 12 dic. | Pedido | Pidió poder desactivar láminas, porque puede que no use las que se hicieron para la comisión. Pidió sacar lo paramétrico, porque no sabe de eso, y profundizar y mejorar la lámina del rol del diseño frente a la IA. | Las láminas de respaldo también se ocultan en la [configuración](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#mostrar-u-ocultar-láminas) y en el editor. Salió lo paramétrico: la línea de la lámina 17, su frase del guion y el respaldo de ese tema. El rol del diseño frente a la IA pasó a ser R10, con tres filas (el diseño define qué hacer, la IA ayuda a hacerlo y el diseño prueba y decide), una flecha de vuelta y el costo del trabajo de diseño frente al de las herramientas, según el capítulo 10, la Tabla 2 y el Anexo E. Una revisión independiente la contrastó con la memoria, y sus seis observaciones se aplicaron. Las 67 pruebas automáticas sumaron 921 comprobaciones bien, y fallaron las mismas seis que con la versión publicada. El guion dura unos 13 min 48 s. Se actualizaron los documentos [51](../10_recursos_visuales/51_comision-del-examen-2026-12.md), [53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md) y [55](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md), la respuesta lu3 de Repaso Relevo y los PDF. lu3 sigue en Repaso porque la memoria trata el modelo en el Anexo H y el capítulo 12. | — |
| 12 dic. | Pregunta | Preguntó qué era la “batería” de la que se le hablaba. | Se le explicó que son las 67 pruebas automáticas que abren la presentación y revisan las teclas, el celular, el teleprompter, el editor, las láminas ocultas y el PDF antes de subirla. Desde entonces los mensajes evitan esa jerga. | — |
| 13 dic. | Pedido | Pidió el guion para estudiarlo, agregado al panel, bien redactado y con claro a qué lámina corresponde cada parte. Pidió además una página con los conceptos explicados, el marco teórico y todo el proyecto, para aprenderlo todo en un día. | El inicio de la presentación suma las tarjetas **Guion** y **Conceptos**. El [guion](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md) marca cada lámina con su número, “Lámina N de 29” y su tema, tiene imágenes más grandes, un selector para ir a cualquier lámina, el respaldo de R1 a R10 y el horario de los días que quedan. La página nueva, [Todo el proyecto, explicado](../10_recursos_visuales/56_todo-el-proyecto-explicado-2026-12.md), explica en 16 secciones lo central, los conceptos, el marco teórico y cada parte del proyecto desde la memoria entregada, con enlaces a las láminas del guion. Una revisión aparte la cotejó con la memoria. | — |
| 13 dic. | Pedido | Pidió que, si cambia de lámina en el teleprompter, también cambie en la presentación, tal como lo hace el control. | El [teleprompter](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#teleprompter) cambia la lámina de la presentación con las teclas del presentador y con dos flechas nuevas, ‹ y ›, a los costados del texto; en un celular van en la barra. Funciona abierto con T, en otra pestaña y en otro aparato por internet, sin contar como celular. Cada cambio va solo a la presentación que sigue y dice desde qué lámina se pidió: si el celular avanza al mismo tiempo, avanza una sola vez. Si la presentación no contesta en 3,5 segundos, avisa en rosado. Una prueba automática nueva pasó sus 65 comprobaciones, con la red bloqueada. Enter y la barra espaciadora mueven la presentación aunque un botón tenga el foco, como en la presentación misma. En la batería completa fallaron solo las pruebas que ya fallaban y cinco comprobaciones que esperaban lo de antes, que se pusieron al día. Se actualizaron el documento [53](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md), el README de la presentación, el índice y la lista de lo que queda. | — |
| 13 dic. | Pedido | Pidió un acceso directo al inicio de la presentación desde Repaso Relevo. Pidió además que el teleprompter no se vea en la vista de la presentación y que se abra solo cuando él lo abra desde el inicio. | [Repaso Relevo](../10_recursos_visuales/52_repaso-relevo-sitio/README.md) suma arriba, junto a “Guardado”, el botón Presentación, que abre el inicio de la presentación en otra pestaña; en el teléfono se ve solo su ícono. Una prueba automática lo revisó de 320 a 1280 px y en las cuatro pestañas, sin tocar el servidor real, y pasó sus 38 comprobaciones. La [presentación](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#teleprompter) ya no tiene el botón Teleprompter, la tecla T ni su mención en la ayuda de teclas; el teleprompter se abre solo desde su tarjeta del inicio y sigue cambiando la lámina. El guion para ensayar se volvió a generar con esa frase. La batería completa, 68 pruebas automáticas con la red bloqueada, sumó 990 comprobaciones bien; fallaron solo las 11 que ya fallaban. Se actualizaron los documentos 53 y 55, los README de la presentación y de Repaso, el índice y la lista de lo que queda. | — |
| 13 dic. | Pedido | Pidió que el control del celular no tenga el guion y solo controle la presentación, y que el teleprompter pueda ocultar el texto y mostrar solo la lámina. Pidió revisar que la hipótesis, los objetivos específicos, las preguntas y los problemas estén tal cual la versión final de la memoria. Sintió el guion poco natural, en especial cuando dice “arriba”, “abajo” o “a la izquierda”, y pidió un orden orgánico en que nadie se pierda, con láminas que ayuden a entender. | El [control](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#controlar-desde-el-celular) ya no muestra el guion: muestra la lámina, la posición, el cronómetro y los botones, con Siguiente más grande, y la lista dice la parte de cada lámina. El [teleprompter](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#teleprompter) suma **Solo lámina**, que se guarda en cada aparato. El [guion](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md#guion) se reescribió entero: no dice dónde mirar, anuncia las cuatro partes y dice tal cual la memoria el problema, el desafío, la pregunta de diseño, el problema de diseño, la pregunta, la hipótesis y los objetivos. Dura 14 min 19 s. La lámina 11 termina con la pregunta de diseño y la 12 parte con el problema de diseño, para que una lleve a la otra. Las láminas 5, 11, 12, 13, 25 y R2, [Repaso Relevo](../10_recursos_visuales/52_repaso-relevo-sitio/README.md), [Todo el proyecto, explicado](../10_recursos_visuales/56_todo-el-proyecto-explicado-2026-12.md) y el [guion para ensayar](../10_recursos_visuales/55_guion-para-ensayar-examen-2026-12.md) quedaron alineados con la memoria final. En la nube, dos textos de la lámina 2 cambiados a las 19:03 volvieron a su texto original. Una prueba nueva revisó el control y Solo lámina, con 27 comprobaciones, sin tocar el servidor real. | — |
| 13 dic. | Pedido | Dijo que la prueba del iPad no es necesaria, que hizo cambios en el guion que no deben borrarse y que hay láminas que no puede editar, como el texto de algunos conceptos de la lámina 2. | Se detuvo la prueba del iPad. Sus cambios del guion (portada, tres conceptos, origen y ejemplo) y el texto que quitó de la lámina 3 siguen en la nube, sin tocar, y mandan sobre el archivo. La causa de lo de la lámina 2: las definiciones que no se veían quedaban encima de la visible y el clic escribía en la de *phygital*; también había textos tapados por dibujos en las láminas 15, 18, 19, 26 y R10. Ahora, al [editar](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#cambiar-textos), solo los textos reciben el clic. Con Chrome, ningún texto quedó tapado en todas las láminas y estados, y siete textos de prueba se escribieron donde se hizo clic. Los dos textos de la lámina 2 que se habían roto a las 19:03 se habían devuelto a su original creyendo que fue sin querer; se le avisó. | — |
| 13 dic. | Pedido | Pidió que Solo lámina se guarde en la nube: al ocultar el texto desde el control del celular, debe ocultarse en el teleprompter que esté abierto. | El control suma la fila [Teleprompter](../10_recursos_visuales/53_presentacion-oficial-examen/README.md#controlar-desde-el-celular), con Con texto y Solo lámina, y el botón del teleprompter también va a la nube. Una prueba con un celular, la presentación y dos teleprompter midió menos de un segundo entre el toque y el cambio, en los dos sentidos, y que se mantiene al recargar. En un celular horizontal angosto, Láminas, Negro y Respaldo quedan sin ícono para caber. | — |
| 13 dic. | Pedido | Dijo que el guion de la lámina 12, pregunta e hipótesis, se sentía disperso y la lámina, abarrotada; pidió segmentar y explicar bien el marco teórico, quizá con su propia lámina; volver a las animaciones de flechas y líneas; quitar las opciones descartadas de la lámina 20; quitar la animación del logo de la lámina 21 y explicar más los colores; y, por el proyector grande, achicar un poco la letra, dar más aire y quitar sombras innecesarias. Pidió que no queden dudas ni errores. | La presentación pasa a [32 láminas](../10_recursos_visuales/53_presentacion-oficial-examen-2026-12.md#estructura). El marco teórico tiene una lámina que lo ordena en tres ámbitos, las tres de cada ámbito y una con lo que pide cada uno y la idea de diseño (Figura 5), tal cual la memoria. La lámina 12 se separó en dos: problema de diseño y pregunta, e hipótesis con sus supuestos, cada una con su guion en el orden de la memoria. Las líneas, flechas, barras y puntos de todas las figuras se dibujan al llegar. La tabla de decisiones queda con decisión y fundamento, y la identidad tiene el logo quieto y el significado de cada color. Sin sombras, con la letra un poco más chica y más aire. El guion dura unos 14 min 42 s; se actualizaron los números de lámina en Conceptos, Repaso Relevo, el guion para ensayar y los documentos 51, 53 y 55. La nube no se tocó. | — |
| 14 dic. | Pedido | Pidió el guion completo en un video vertical, como los de TikTok con un juego de fondo, para repasarlo sin despegarse. | Se hizo un video vertical de 14 min 27 s y cuatro cortes, uno por parte, en `~/Documents/Relevo visuales examen/Guion en video/`. Queda fuera del repositorio porque pesa 99 MB. Arriba va cada lámina como se ve con sus cambios en la nube, al medio los subtítulos palabra por palabra y abajo un juego de saltos original con los colores de Relevo. No se usó Minecraft, porque es un juego con derechos. Lee el guion vigente, con los cambios de Johan en la nube, con la voz Paulina del Mac. En los subtítulos se corrigió “Tambien” (lámina 3); la nube no se tocó. | — |
| 14 dic. | Pedido | Pidió que las láminas del marco teórico hablen más de teoría que de datos y expliquen sus conceptos de forma fácil, sobre todo la experiencia del ocio digital, que tenía muchos datos que no decían nada relevante. | La lámina 7 ya no muestra cifras: explica que el motivo de una sesión se pierde y el uso sigue por costumbre hasta un momento para volver a decidir, y que el mismo uso suma bienestar si se descansa y resta si se siente que se posterga algo. La 8 parte con la frase de las interfaces y nombra la autonomía. El guion de las tres láminas de ámbito se reescribió en palabras simples, tal como lo dice la memoria; dura unos 14 min 49 s. Las cifras de Lukoff et al. (2018) quedan en Conceptos, por si las preguntan. El autor había cambiado en la nube el guion de la lámina 7 con las cifras; con su visto bueno, la nube quedó con el guion nuevo y su inicio, “Respecto al marco teórico,”. | — |
| 14 dic. | Error | Avisó que con la presentación en segundo plano el control no la deja cambiar y al rato se desactiva. | Causa: Chrome frena los relojes de una pestaña oculta. Sin latido a tiempo, la revisión de “7 s sin noticias” cortaba una conexión sana. La conexión ahora usa un reloj en un Worker, que Chrome no frena, y un Web Lock para que el ahorro de energía no congele la pestaña. En una prueba con una pestaña oculta y un servidor de prueba (sin tocar la nube), la versión anterior movió la presentación en 13 de 15 toques y se reconectó 4 veces; la nueva, en 15 de 15 sin reconectarse. | — |
| 14 dic. | Pedido | Mandó la grabación de un ensayo con sus notas dichas en voz alta, sobre el guion y algunas láminas, y pidió menos revisiones. | Se transcribió en el computador. Se reescribió el guion de 25 láminas y se cambiaron tres láminas (causa 2, estado del arte y ondas del Tag en la 18). La lámina 7 se cambió también en la nube, como lo pidió en la grabación. Quedan para el autor: una foto del Tag abierto, si se oculta la lámina de objetivos y si las actividades de la app salen de la encuesta. | — |
| 14 dic. | Pedido | Preguntó qué hace “Guardar sin internet” y pidió el video en loop descargable y a pantalla completa en un iPad de 11 pulgadas, sin barras y sin que se quede parado. | El video llena la pantalla, tiene un botón Descargar y en el iPad se repite con una sola copia que vuelve a andar sola si se detiene. | — |
| 14 dic. | Pedido | Pidió en el video la opción con barras negras además de pantalla llena, y que en el iPad la pantalla completa no muestre la batería ni la X. | Botón Con barras / Sin barras; en el iPad, Pantalla completa abre el reproductor del iPad. | — |
| 14 dic. | Pedido | Pidió rehacer el estado del arte (letra chica, diagramación rara), bajar el degradado de los círculos, que la hipótesis no se vea “para idiotas”, que le explicaran los supuestos y revisar qué láminas juntar. | Estado del arte en tres grupos, hipótesis en una frase, degradados más suaves. Con su visto bueno, Objetivos y método se juntó con Proceso y la tabla de decisiones pasó al respaldo con su ejemplo en Criterios. Quedan 30 láminas y unos 13 min 33 s. | — |
| 14 dic. | Cambio | Prefirió el estado del arte anterior, el mapa que compara lo que existe. | Volvió el mapa, con la letra más grande (28 px). | — |
| 14 dic. | Cambio | Aclaró que la lámina de letra chica y diagramación rara era la 14, Problema de diseño y pregunta. | Se rediseñó con letra grande, sin la flecha, y la definición de recuerdo oportuno en un recuadro. | — |
| 15 dic. | Pedido | Urgente, una hora antes del examen: las grabaciones de la app no se movían. | En Chrome corrían. Se agregó un reintento: si el navegador no deja partir un video, se insiste cada segundo y con el primer toque, clic o tecla. | — |
| 15 dic. | Información | Rindió el examen de título: nota 5,9. Antes mostró que Luca Dalbosco es Profesor Adjunto de la UDP. | Se actualizó el documento 51. | — |

## Lo que muestra el registro

- **Cómo dirige el autor:** la mayoría de los pedidos corrigen algo ya hecho a partir de su propia revisión de la app o de las piezas. La IA propone y ejecuta; el autor revisa, corrige el rumbo y decide.
- **Decisiones que tomó el autor tras conocer alternativas:** guardar el nombre (D-089) y preguntar por el aviso semanal en vez de encenderlo (D-088).
- **Contradicciones que la IA señaló antes de actuar:** el nombre en la base y el aviso semanal encendido, ambos frente a la memoria.

Los pedidos anteriores al 23 de septiembre están en el «Registro de prompts existentes» de la [trazabilidad](trazabilidad-uso-ia-2026-09-23.md).

## Registro de cambios (disclaimer)

### 2026-12-14 — Video en el iPad

- **Qué cambió:** se suma el pedido del video en el iPad.
- **Cómo estaba antes:** el registro llegaba hasta el ensayo grabado.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-14 — Ensayo grabado

- **Qué cambió:** se suma el pedido del ensayo grabado.
- **Cómo estaba antes:** el registro llegaba hasta el arreglo del control.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-14 — Control con la presentación en segundo plano

- **Qué cambió:** se suma el aviso del error del control y su arreglo.
- **Cómo estaba antes:** el registro llegaba hasta el marco teórico con conceptos.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-14 — El marco teórico explica conceptos

- **Qué cambió:** se suma el pedido de explicar conceptos en el marco teórico, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta el guion en video.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-14 — Guion en video

- **Qué cambió:** se suma el pedido del guion en video vertical, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta el marco teórico en cuatro láminas.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-13 (noche) — Marco teórico, pregunta e hipótesis

- **Qué cambió:** se suma el pedido de ordenar la lámina 12, segmentar el marco teórico, volver a las animaciones de líneas y flechas, quitar las opciones descartadas y la animación del logo, explicar los colores y quitar sombras, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta Solo lámina en la nube.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-13 (noche) — Solo lámina en la nube

- **Qué cambió:** se suma el pedido de cambiar Solo lámina desde el celular, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta los textos que no se podían editar.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-13 (noche) — Textos que no se podían editar

- **Qué cambió:** se suma el aviso de que el iPad no hace falta, de que sus cambios del guion no se borren y de que no podía editar textos de la lámina 2, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta el pedido del guion natural y el control sin guion.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-13 (noche) — Guion natural, control sin guion y Solo lámina

- **Qué cambió:** se suma el pedido de un control sin guion, un teleprompter que muestre solo la lámina, la formulación tal cual la memoria final y un guion natural y ordenado, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de un acceso directo a la presentación desde Repaso Relevo.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-13 (tarde) — Acceso a la presentación y teleprompter solo desde el inicio

- **Qué cambió:** se suma el pedido de un acceso directo a la presentación desde Repaso Relevo y de que el teleprompter se abra solo desde el inicio, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de que el teleprompter cambie la lámina.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-13 (tarde) — El teleprompter cambia la lámina

- **Qué cambió:** se suma el pedido de que el teleprompter también cambie la lámina de la presentación, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta el pedido del guion en el panel y de la página de conceptos.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-13 — Guion y Conceptos para estudiar

- **Qué cambió:** se suma el pedido del guion en el panel y de una página con todos los conceptos, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta la pregunta sobre la “batería”.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-12 (noche) — Desactivar láminas y el rol del diseño frente a la IA

- **Qué cambió:** se suman el pedido de desactivar láminas, sacar lo paramétrico y profundizar la lámina del rol del diseño frente a la IA, y la pregunta sobre la “batería”, con sus resultados.
- **Cómo estaba antes:** el registro llegaba hasta la pregunta sobre adaptar la presentación a la comisión.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-12 — Láminas para la comisión

- **Qué cambió:** se suma la pregunta sobre adaptar la presentación a la comisión, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta la aclaración del teleprompter con la lámina de fondo.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-12 — Teleprompter con la lámina de fondo

- **Qué cambió:** se suma la aclaración sobre el teleprompter: toda la lámina detrás del texto, con un negro encima, y su resultado.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de la letra ajustable, la nube y las animaciones.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-12 — Letra ajustable, todo en la nube y algunas animaciones

- **Qué cambió:** se suma el pedido de editar el texto, agrandar o achicar la letra, guardar todo en la nube y sumar alguna que otra animación, con su resultado.
- **Cómo estaba antes:** el registro llegaba hasta la corrección del teleprompter.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-11 — Teleprompter: portada sola y ajustes

- **Qué cambió:** se suma la corrección del teleprompter: la portada sola en la lámina 1, los ajustes de tamaño, velocidad y guion, y la vista chica de lo proyectado. La fila del teleprompter ya no dice que la portada lleva su guion debajo.
- **Cómo estaba antes:** el registro llegaba hasta el pedido del teleprompter, que decía que la portada llevaba su guion debajo.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-11 — Teleprompter

- **Qué cambió:** se suma el pedido de un teleprompter sincronizado con cada lámina, con la portada como primera lámina.
- **Cómo estaba antes:** el registro llegaba hasta el guion para ensayar.
- **Por qué:** cada pedido se registra el mismo día.

### 2026-12-11 — Grabaciones, dos revisiones y guion para ensayar

- **Qué cambió:** se suma el pedido de asegurar que las grabaciones se vean, revisar la presentación con dos revisiones, ajustarla y armar un guion para aprenderla.
- **Cómo estaba antes:** el registro llegaba hasta la revisión crítica del 10 de diciembre.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-10 — Revisión crítica de la presentación

- **Qué cambió:** se suma el pedido de revisar la presentación completa con ojo crítico.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de rehacer Repaso Relevo.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-10 — Repaso Relevo desde cero

- **Qué cambió:** se suma el pedido de rehacer Repaso Relevo desde cero.
- **Cómo estaba antes:** el registro llegaba hasta el pedido del plan liviano.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-09 — Plan liviano

- **Qué cambió:** se suma el pedido de un plan de estudio con calma, solo con lo central.
- **Cómo estaba antes:** el registro llegaba hasta la pregunta sobre las fichas oficiales de la comisión.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-09 — Fichas oficiales de la comisión

- **Qué cambió:** se suma la pregunta del autor sobre los perfiles de la comisión en los sitios oficiales de la universidad.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de la comisión nueva y el plan de tres días.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-09 — Comisión nueva y plan de tres días

- **Qué cambió:** se suma el pedido de investigar a la comisión nueva, ordenar sus preguntas probables, aprender en tres días, dirigir la presentación a la comisión y armar un plan de estudio.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de menos movimiento y controles a prueba.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-09 — Menos movimiento y controles a prueba

- **Qué cambió:** se suma el pedido de que no todo tenga animación ni sea tan descriptivo, y de que la presentación y sus controles funcionen sin errores el día del examen.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de láminas que se entienden solas y que se pueden ocultar.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-09 — Láminas que se entienden solas y que se pueden ocultar

- **Qué cambió:** se suma el pedido de revisar la presentación para que la comisión la entienda con solo verla y leerla, y de poder desactivar o activar láminas en su configuración.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de láminas que se entienden en segundos.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-08 — Láminas que se entienden en segundos

- **Qué cambió:** se suma el pedido de que cada lámina se entienda fácil, sin sobrediseño ni texto que abrume, con apoyos visuales y *mesh gradients* sutiles.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de que solo se movieran las figuras.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-08 — Solo se mueven las figuras

- **Qué cambió:** se suma el pedido de que no todo tenga animación, que no sean demasiado rápidas y que la presentación sea lo más visual posible.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de que todo apareciera casi a la vez.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-08 — Todo a la vista en menos de dos segundos

- **Qué cambió:** se suma el pedido de que lo de cada lámina aparezca casi a la vez, con un diseño más legible y sin la foto de la lámina de *phygital*.
- **Cómo estaba antes:** el registro llegaba hasta el pedido de una presentación más rápida, sin destacador ni desenfoque.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-08 — Presentación replanteada y rediseñada

- **Qué cambió:** se suman el pedido de replantear la presentación con un inicio sin código QR y el de hacerla más rápida, sin destacador ni desenfoque y con color que significa algo, con la consulta sobre el proyector.
- **Cómo estaba antes:** el registro llegaba hasta el control desde el teléfono.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-02 — Correcciones finales

- **Qué cambió:** se suma el pedido de corregir lo pendiente antes de entregar.
- **Cómo estaba antes:** el registro llegaba hasta la última revisión página por página.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-02 — Referencias de los anexos y revisión final

- **Qué cambió:** se suman los pedidos del 2 de diciembre sobre la lista de referencias, la contraportada, los enlaces, las fuentes y las palabras, la consulta sobre el conteo y los cambios, y la última revisión página por página.
- **Cómo estaba antes:** el registro llegaba hasta el PDF unido de 216 páginas.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-01 — Visuales para el examen

- **Qué cambió:** se suma el encargo de las visuales y el de subir a GitHub sin intervención del autor.
- **Cómo estaba antes:** el registro llegaba hasta la segunda lectura de la memoria.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-01 — Segunda lectura, presentación y Repaso

- **Qué cambió:** se suma el pedido de conservar el párrafo de los profesores, revisar todo otra vez y actualizar la presentación y el Repaso, con el resultado del acceso a GitHub.
- **Cómo estaba antes:** el registro llegaba hasta la revisión final de la memoria.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-12-01 — Revisión final de la memoria

- **Qué cambió:** se suma el pedido de la revisión final.
- **Cómo estaba antes:** el registro llegaba hasta el 26 de noviembre.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-26 — Animaciones solas y más app

- **Qué cambió:** se suma el pedido de animaciones automáticas, más app y el respaldo después de “Gracias”.
- **Cómo estaba antes:** el registro llegaba hasta los GIF de la app.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-26 — Presentación oficial del examen

- **Qué cambió:** se suman los tres pedidos de la presentación oficial del examen.
- **Cómo estaba antes:** el registro llegaba hasta el servidor de Repaso Relevo.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-26 — El avance en un servidor

- **Qué cambió:** se registraron el pedido de guardar el avance en un servidor y el de crear un proyecto de Supabase para eso.
- **Cómo estaba antes:** el último registro era Repaso Relevo en GitHub Pages.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-26 — Archivos adjuntos y Repaso Relevo en GitHub Pages

- **Qué cambió:** se registraron el pedido de adjuntar los archivos en el chat y el de mejorar Repaso Relevo y publicarlo en GitHub Pages.
- **Cómo estaba antes:** el último registro era el pedido de los planos del objeto.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-26 — Lo que falta y los planos del objeto

- **Qué cambió:** se registraron la consulta sobre lo que falta en la memoria y el pedido de los planos del objeto.
- **Cómo estaba antes:** el último registro era la regla de no usar la nube de Claude.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-25 — Nada en la nube

- **Qué cambió:** se registró la regla del autor de no crear artefactos ni guardar nada en la nube de Claude.
- **Cómo estaba antes:** el último registro era el pedido de eliminar la página publicada.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-25 — Eliminar la página publicada

- **Qué cambió:** se registró el pedido de eliminar la página publicada de Repaso Relevo.
- **Cómo estaba antes:** el último registro era el plan de estudio.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-25 — Plan de estudio

- **Qué cambió:** se registró el pedido del plan de estudio para el examen.
- **Cómo estaba antes:** el último registro era el de las Figuras 21 y 32.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-25 — Figuras 21 y 32

- **Qué cambió:** se registró el pedido de adjuntar la memoria y corregir las Figuras 21 y 32.
- **Cómo estaba antes:** el último registro era el de los textos de las figuras editables.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-25 — La memoria lista y editable en IDML

- **Qué cambió:** se registraron tres pedidos del 25 de noviembre: qué faltaba, dejar la memoria lista en IDML y los textos de las figuras editables.
- **Cómo estaba antes:** el último registro era lo pedido después del Pase.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-25 — Lámina 24 y lo pedido en el Pase

- **Qué cambió:** se registraron dos pedidos del 25 de noviembre: la lámina 24 y lo pedido después del Pase.
- **Cómo estaba antes:** el último registro era la revisión de la presentación de la tarde.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-25 — Revisión de la presentación

- **Qué cambió:** se registró el pedido de revisar la presentación y el guion: menos texto, el sistema completo y un cierre claro.
- **Cómo estaba antes:** el registro terminaba en la segunda revisión de la memoria.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-25 — Segunda revisión de la memoria

- **Qué cambió:** se registró la segunda revisión del autor: glosario, figuras junto a su mención, figuras de otras fuentes, figuras rehechas y textos.
- **Cómo estaba antes:** el registro terminaba en las decisiones sobre la memoria.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-25 — Decisiones sobre la memoria

- **Qué cambió:** se registraron la consulta sobre el diseño de la memoria y las decisiones del autor sobre los puntos de fondo, las fuentes, el objeto, los íconos y los primeros conceptos.
- **Cómo estaba antes:** el registro terminaba en el guion más explicado.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-25 — Unión con la rama de los íconos

- **Qué cambió:** el registro reúne los pedidos de `main` y los de la rama `iconos-lucide`, en orden de fecha. Los enlaces a la versión de trabajo de la presentación y a su guion apuntan a los documentos 48 y 49.
- **Cómo estaba antes:** cada rama tenía sus filas del 23 al 25 de noviembre, y las dos usaban los números 46 y 47 para documentos distintos.
- **Por qué:** el autor pidió traer a `main` lo de esa rama.

### 2026-11-25 — Guion más explicado

- **Qué cambió:** se registró el pedido de un guion más explicado, con cada término definido y sin frases vagas.
- **Cómo estaba antes:** el registro terminaba en el pedido de títulos consistentes y guion hablado.
- **Por qué:** el autor pidió explicar más el guion.

### 2026-11-25 — Títulos, origen del problema y guion hablado

- **Qué cambió:** se registró el pedido de consistencia en los títulos, datos claros, el origen del problema y un guion natural.
- **Cómo estaba antes:** el registro terminaba en la versión de 29 láminas con el guion anterior.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-25 — Presentación que reúne el proyecto

- **Qué cambió:** se registró el pedido de un guion que vaya con cada lámina, explicado en simple, y de menos láminas.
- **Cómo estaba antes:** el registro terminaba en la versión de 40 láminas en el orden de la memoria.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-24 — Presentación en el orden de la memoria

- **Qué cambió:** se registró el pedido de dar su lámina a cada ámbito del marco teórico, seguir el hilo de la memoria y escribir un guion más natural.
- **Cómo estaba antes:** el registro terminaba en el guion y el diseño de la versión de 33 láminas.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-24 — Guion y diseño de la presentación del examen

- **Qué cambió:** se registró el pedido de borrar las notas, escribir el guion y perfeccionar el diseño de la presentación del examen. La fila anterior ya no deja pendientes la versión de la app ni el nombre del profesor.
- **Cómo estaba antes:** el registro terminaba en la versión de 10 minutos, con tres puntos por confirmar.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día, y el autor resolvió esos puntos.

### 2026-11-24 — Presentación del examen

- **Qué cambió:** se registró el pedido de la presentación del examen de 10 minutos, hecha en una copia del archivo de Figma.
- **Cómo estaba antes:** el registro terminaba en los comentarios de los profesores, los anexos y la cromática.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-24 — D-190

- **Qué cambió:** la decisión de las figuras claras y en orden, esquemas sin fichas y menos comas se cita como D-190.
- **Cómo estaba antes:** se citaba como D-187, el mismo número que la rama `iconos-lucide` usa para los íconos de Lucide.
- **Por qué:** al unir `main` con la rama, los dos D-187 chocaban; se renumeró el que tenía menos referencias y ninguna en el código de la app.

### 2026-11-24 — PDF de 15 MB y presentación perfeccionada

- **Qué cambió:** se registraron el pedido de un PDF animado de 15 MB como máximo y el de cancelar los GIF y perfeccionar la presentación en PDF.
- **Cómo estaba antes:** el registro terminaba en el pedido de poner los GIF en el PDF.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — Imágenes del libro y PDF animado

- **Qué cambió:** se registró el pedido de quitar las imágenes del libro sobre la cómoda, de adjuntar los GIF y de poner los GIF en el PDF.
- **Cómo estaba antes:** el registro terminaba en la consulta sobre los GIF que no se mueven.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — GIF del libro y GIF que no se mueven

- **Qué cambió:** se registró el pedido de quitar los GIF del libro y la consulta sobre los GIF que no se mueven en Figma ni en el PDF.
- **Cómo estaba antes:** el registro terminaba en la consulta sobre si los GIF funcionan.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — Los GIF de la presentación

- **Qué cambió:** se registró la consulta del 24 de noviembre sobre los GIF de la presentación y el pedido de tenerlos aparte.
- **Cómo estaba antes:** el registro terminaba en el pedido de usar el color como en la memoria.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — El color de la presentación, como en la memoria

- **Qué cambió:** se registró el pedido del 24 de noviembre de no abusar de los fondos de color y de seguir la app, la memoria y el estudio de los artefactos.
- **Cómo estaba antes:** el registro terminaba en el pedido de sumar acentos de color.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — Acentos de color en la presentación

- **Qué cambió:** se registró el pedido del 24 de noviembre de sumar acentos de color y degradados sutiles a la presentación, con el significado de cada color.
- **Cómo estaba antes:** el registro terminaba en el pedido de llevar el color a los detalles.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — El color de la presentación, en detalles

- **Qué cambió:** se registró el pedido del 24 de noviembre de no abusar del color en la presentación y usarlo en detalles.
- **Cómo estaba antes:** el registro terminaba en el pedido del rediseño con menos texto, más imágenes y color.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — Rediseño de la presentación

- **Qué cambió:** se registró el pedido del 24 de noviembre de rediseñar la presentación con menos texto, más imágenes y color, y láminas propias para algunas ideas.
- **Cómo estaba antes:** el registro terminaba en el pedido de las anotaciones en rojo de la presentación.
- **Por qué:** cada pedido del autor se registra el mismo día.

### 2026-11-24 — Anotaciones de la presentación y fundamentos

- **Qué cambió:** se registró el pedido del 23 de noviembre sobre las anotaciones en rojo de la presentación, el logo y las animaciones nuevas y los fundamentos del proyecto.
- **Cómo estaba antes:** el registro terminaba en el pedido de la versión simple de «Cómo funciona».
- **Por qué:** cada pedido del autor se registra el mismo día; el trabajo terminó el 24 de noviembre.

### 2026-11-24 — Figuras más claras y menos comas

- **Qué cambió:** se registraron el pedido de figuras con un orden de lectura claro, paneles completos y menos comas, y el del 24 de noviembre sobre los comentarios de los profesores, los anexos, la cromática y las columnas cortas (D-190).
- **Cómo estaba antes:** el registro terminaba en los diagramas simples y los degradados.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.
### 2026-11-23 — Logo y animaciones en main

- **Qué cambió:** se sumaron los nueve pedidos del 23 de noviembre sobre el logo y las animaciones. Son las variantes del logo con degradados sutiles, su animación, «pasa el turno» sin fondo y las animaciones que explican la app sin palabras, hasta «Cómo funciona» en su versión simple. Las carpetas `10_recursos_visuales/logo-relevo-variantes-2026-11-23` y `10_recursos_visuales/animaciones-de-relevo-2026-11-23` llegaron desde la rama `iconos-lucide`.
- **Cómo estaba antes:** estos pedidos y sus archivos estaban solo en la rama `iconos-lucide`.
- **Por qué:** el autor pidió subir las animaciones al repositorio y eligió traer a main solo el logo y las animaciones; lo demás de la rama sigue aparte.

### 2026-11-23 — Cómo funciona, más simple

- **Qué cambió:** se registró el pedido de una versión de «Cómo funciona» con menos efectos.
- **Cómo estaba antes:** la entrada anterior del registro era «Colores con significado».
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Colores con significado

- **Qué cambió:** se registró la corrección del autor sobre el significado de los colores y el pedido de una narrativa.
- **Cómo estaba antes:** la entrada anterior del registro era «El teléfono se transforma en actividades».
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — El teléfono se transforma en actividades

- **Qué cambió:** se registró el pedido de que el teléfono se transforme en actividades en «relevo tiempo».
- **Cómo estaba antes:** la entrada anterior del registro era «Animaciones sin palabras».
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Animaciones sin palabras

- **Qué cambió:** se registró el pedido de perfeccionar «pasa el turno» sin fondo y de hacer animaciones que expliquen la app sin palabras.
- **Cómo estaba antes:** la entrada anterior del registro era «Degradado sutil en el logo».
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Degradado sutil en el logo

- **Qué cambió:** se registró la consulta del autor sobre un degradado sutil de un solo color en «pasa el turno» y el pedido de subirlo.
- **Cómo estaba antes:** la entrada anterior del registro era «Animación del logo rehecha».
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Animación del logo rehecha

- **Qué cambió:** se registró la corrección del autor a la animación del logo y el pedido de variantes del GIF con el texto en color.
- **Cómo estaba antes:** la entrada anterior del registro era «Animación de la marca».
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Animación de la marca

- **Qué cambió:** se registró el encargo de animar la forma del logo.
- **Cómo estaba antes:** el último pedido era la consulta sobre la fecha de entrega de la memoria oficial.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Fecha de la memoria oficial

- **Qué cambió:** se registró la consulta sobre la fecha de entrega de la memoria oficial.
- **Cómo estaba antes:** el último pedido era la corrección de los colores de las variantes del logo.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Colores originales en el logo

- **Qué cambió:** se registró la corrección del autor a los colores de las variantes del logo y el pedido de subir cada variante en SVG.
- **Cómo estaba antes:** el último pedido era el encargo de las variantes del logo.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Variantes del logo

- **Qué cambió:** se registró el encargo de revisar el logo con degradados sutiles, probar variantes y hacer un GIF del logotipo pasando por los cuatro colores.
- **Cómo estaba antes:** el último pedido eran las respuestas del autor sobre lo que queda y los puntos de fondo.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Respuestas del autor y puntos de fondo

- **Qué cambió:** se registraron las respuestas del autor sobre lo que queda y el encargo de los puntos de fondo.
- **Cómo estaba antes:** el último pedido era la consulta sobre lo que queda y la confirmación de los nombres.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Lo que queda y los nombres

- **Qué cambió:** se registraron la consulta sobre lo que queda y la confirmación de los nombres de la portada.
- **Cómo estaba antes:** el último pedido era la corrección de la presentación con menos texto.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Menos texto en la presentación

- **Qué cambió:** se registró la corrección de la presentación: menos texto y las capturas de la 4.8.2.
- **Cómo estaba antes:** el último pedido era el encargo de los GIF y las capturas de la 4.8.2.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — GIF y capturas de la 4.8.2

- **Qué cambió:** se registró el encargo de los GIF y las capturas de la 4.8.2.
- **Cómo estaba antes:** el último pedido era la corrección de la presentación del examen.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-11-23 — Presentación del examen

- **Qué cambió:** se registraron el encargo de la presentación del examen y su corrección.
- **Cómo estaba antes:** el último pedido era la consulta sobre lo que falta.
- **Por qué:** regla de registrar cada pedido; los dos se hicieron el 22 de noviembre y se registran al cerrar el trabajo, pasada la medianoche.

### 2026-11-22 — Qué falta

- **Qué cambió:** se registró la consulta sobre lo que falta para la entrega y el examen.
- **Cómo estaba antes:** el último pedido era la lámina de construcción de los íconos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-22 — La construcción de los íconos

- **Qué cambió:** se registró el encargo de hacer la lámina de construcción de los íconos.
- **Cómo estaba antes:** el último pedido era la consulta sobre más íconos y cosas de Chile.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-22 — Más íconos y cosas de Chile

- **Qué cambió:** se registró la consulta sobre más íconos y la idea de sumar cosas cotidianas de Chile.
- **Cómo estaba antes:** el último pedido era el de perfeccionar los íconos con las reglas de Lucide.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-22 — Íconos con las reglas de Lucide

- **Qué cambió:** se registró el pedido de perfeccionar los íconos y estudiar cómo funcionan los de Lucide.
- **Cómo estaba antes:** el último pedido era el del primer paso y el tamaño óptico.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-22 — Tamaño óptico de los íconos

- **Qué cambió:** se registró el pedido de cambiar el ícono del primer paso y de ajustar a la vista el tamaño de los íconos propios.
- **Cómo estaba antes:** el último pedido era reintentar los íconos tras el reinicio de la sesión.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-22 — Íconos desde Lucide

- **Qué cambió:** se registraron el pedido de usar los íconos de Lucide (D-187) y la orden de reintentar tras el reinicio de la sesión.
- **Cómo estaba antes:** el último pedido era el de los degradados de las figuras.
- **Por qué:** regla de registrar cada pedido el mismo día; el del 21 se registra el 22, porque la sesión se reinició antes de terminar.

### 2026-11-21 — Figuras a tamaño real y memoria v8 compuesta

- **Qué cambió:** se registraron los pedidos de figuras a su tamaño real, junto a su mención, con diagramas simples y degradados sutiles.
- **Cómo estaba antes:** el registro terminaba en las figuras nuevas.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-21 — Figuras nuevas

- **Qué cambió:** se registró el pedido de las figuras nuevas, del logo DIP, de «con dispositivos digitales» y de iOS.
- **Cómo estaba antes:** el registro terminaba en el borrador v8.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-21 — Borrador v8

- **Qué cambió:** se registró el encargo del borrador v8.
- **Cómo estaba antes:** el registro terminaba en la consulta por las notas del miércoles 18.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-21 — Notas del miércoles 18

- **Qué cambió:** se registró la consulta sobre las notas del miércoles 18.
- **Cómo estaba antes:** el registro terminaba en la subida a GitHub.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-21 — Subida a GitHub

- **Qué cambió:** se registró el pedido de subir todo a GitHub y cómo quedaron las ramas.
- **Cómo estaba antes:** el registro terminaba en el encargo de ordenar los pendientes.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día.

### 2026-11-21 — Notas del PDF, tareas ordenadas y pedidos del 10 y el 11 de noviembre

- **Qué cambió:** se registraron los dos pedidos del 21 de noviembre. También entraron las once filas del 10 y el 11 de noviembre que estaban solo en la copia local del autor, con sus decisiones renumeradas (D-179, D-180 y D-181 pasan a D-181, D-182 y D-183), y cuatro filas nuevas del 11 de noviembre: los cambios de redacción para Affinity, la revisión de su documento, la corrección detenida y la consulta sobre el Encargo 16.
- **Cómo estaba antes:** el registro saltaba de la tarde del 10 de noviembre al 12, y terminaba en la lectura completa de la memoria del 21.
- **Por qué:** `CLAUDE.md` pide registrar cada pedido el mismo día; los del 10 y el 11 se habían registrado solo en la copia local, que no se subió.

### 2026-11-21 — Lectura completa de la memoria

- **Qué cambió:** se registró el pedido de leer la memoria entera y lo que esa lectura corrigió.
- **Cómo estaba antes:** el último pedido era la revisión cuidadosa de las propuestas.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-21 — Respuesta revisada con cuidado

- **Qué cambió:** se registró el pedido de revisar con cuidado las propuestas para los profesores.
- **Cómo estaba antes:** el último pedido era la entrega de los comentarios.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-21 — Comentarios de los profesores

- **Qué cambió:** se registró la entrega de los comentarios de los profesores sobre la memoria del Pase.
- **Cómo estaba antes:** el último pedido era del 19 de noviembre.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-19 — Índice, nombres y formulación

- **Qué cambió:** se registraron D-179, D-180 y el encargo de la propuesta de formulación.
- **Cómo estaba antes:** el último pedido era la entrega de las notas de la revisión.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-19 — Revisión con los profesores

- **Qué cambió:** se registraron las notas de la revisión con los profesores guía.
- **Cómo estaba antes:** el último pedido era la consulta sobre la paleta y el método Framework.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-18 — Memoria y anexos del Pase

- **Qué cambió:** se registraron el encargo de copiar al repositorio la memoria y los anexos del Pase, con sus errores, y de anotar los errores y las mejoras en Por hacer, y la consulta sobre la paleta de colores y el método Framework.
- **Cómo estaba antes:** el último pedido era la evaluación de la memoria y los anexos en PDF.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-18 — Falencias del proyecto

- **Qué cambió:** se registraron la consulta sobre las falencias, los riesgos y la nota probable del proyecto, y la evaluación de la memoria y los anexos en PDF.
- **Cómo estaba antes:** el último pedido era el rediseño de la presentación.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-12 — Presentación rehecha

- **Qué cambió:** se registraron los dos pedidos de corrección de la presentación: menos texto y más cifras, y un diseño con las directrices de Relevo.
- **Cómo estaba antes:** el último pedido era la primera versión de la presentación.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-12 — Presentación de Relevo

- **Qué cambió:** se registró el pedido de una presentación de 7 a 10 minutos en Figma.
- **Cómo estaba antes:** el último pedido era el análisis del cierre de la prueba.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Cierre de la prueba

- **Qué cambió:** se registraron la consulta por el cierre de la primera persona y el encargo de analizar los tres.
- **Cómo estaba antes:** el último pedido era no generar todavía los archivos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Archivos para después

- **Qué cambió:** se registró la decisión de no generar todavía los archivos de la entrega interna.
- **Cómo estaba antes:** el último pedido era la frase de marca y las tres personas.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Frase de marca y las tres personas

- **Qué cambió:** se registró la elección de la frase de marca y la decisión sobre las tres personas.
- **Cómo estaba antes:** el último pedido era la decisión sobre el objeto y el Pase.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Objeto, Pase y frase de marca

- **Qué cambió:** se registraron la decisión sobre el objeto, la aclaración del Pase y las consultas sobre las personas y la frase de marca.
- **Cómo estaba antes:** el último pedido era el de las correcciones de la comisión y los fondos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Fechas, comisión y fondos

- **Qué cambió:** se registraron las fechas confirmadas y el encargo de resolver la evaluación como comisión y sumar los fondos.
- **Cómo estaba antes:** el último pedido era el de los datos del autor.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Datos del autor

- **Qué cambió:** se registraron los datos que confirmó el autor.
- **Cómo estaba antes:** el último pedido era el de los datos finales y las capturas.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Datos finales y capturas

- **Qué cambió:** se registró la entrega de los datos finales y el pedido de capturas y anexos.
- **Cómo estaba antes:** el último pedido era juntar la app en `main`.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — La app en main

- **Qué cambió:** se registró la decisión de juntar la app en `main`.
- **Cómo estaba antes:** el último pedido era la fusión de los textos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Fusión de los textos

- **Qué cambió:** se registró el pedido de juntar los textos en `main`.
- **Cómo estaba antes:** el último pedido era la entrega previa del 11 de noviembre.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Entrega previa

- **Qué cambió:** se registró que la subida del 11 de noviembre es una entrega previa.
- **Cómo estaba antes:** el último pedido era la consulta sobre lo pendiente para cerrar.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Pendientes para cerrar

- **Qué cambió:** se registró la consulta sobre qué queda para cerrar la memoria.
- **Cómo estaba antes:** el último pedido era el correo de Parra y el aviso de los datos del cierre.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-10 — Correo de Parra y datos del cierre

- **Qué cambió:** se registró la entrega del correo de Parra y el aviso de los datos del cierre.
- **Cómo estaba antes:** el último pedido era la consulta sobre imprimir el objeto.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-09 — Smits, Norman y portada

- **Qué cambió:** se registraron el pedido sobre Smits y Norman y el de la portada de los anexos.
- **Cómo estaba antes:** el último registro era la ficha de Screenless.
- **Por qué:** regla de registrar cada pedido y cada decisión el mismo día.

### 2026-11-09 — Ficha de Screenless

- **Qué cambió:** se registró la decisión de reescribir la ficha de Screenless.
- **Cómo estaba antes:** el último registro era el pedido de revisar las citas y fuentes.
- **Por qué:** regla de registrar cada pedido y cada decisión el mismo día.

### 2026-11-09 — Revisión de citas y referencias

- **Qué cambió:** se registró el pedido de revisar las citas y fuentes en APA 7.
- **Cómo estaba antes:** el último registro era la decisión de aplicar los títulos formales a la memoria.
- **Por qué:** regla de registrar cada pedido y cada decisión el mismo día.

### 2026-11-09 — Títulos formales en la memoria

- **Qué cambió:** se registró la decisión de aplicar los títulos formales también a la memoria.
- **Cómo estaba antes:** el último registro era el pedido de títulos formales en los anexos.
- **Por qué:** regla de registrar cada pedido y cada decisión el mismo día.

### 2026-11-09 — Títulos formales

- **Qué cambió:** se registró el pedido de títulos y rótulos formales en los anexos.
- **Cómo estaba antes:** el último registro era la decisión sobre los documentos de trabajo de la marca.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-09 — Los documentos de trabajo de la marca

- **Qué cambió:** se registró la decisión de dejar los documentos de trabajo de la marca como historia del proceso.
- **Cómo estaba antes:** el último pedido era el de quitar luz y aura de la marca.
- **Por qué:** regla de registrar cada pedido y cada decisión el mismo día.

### 2026-11-09 — La marca sin luz ni aura

- **Qué cambió:** se registró el pedido de quitar luz y aura de la marca y de explicar más la construcción del logo.
- **Cómo estaba antes:** el último pedido era el de las palabras clave, la portada y el formato.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-09 — Entrevista según la guía

- **Qué cambió:** se registró la decisión de ajustar la entrevista final a la guía de los profesores.
- **Cómo estaba antes:** el último pedido era el del instrumento de cierre y el panel.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-09 — Instrumento de cierre y panel

- **Qué cambió:** se registró el pedido sobre el instrumento de cierre, la app, Supabase y el panel.
- **Cómo estaba antes:** el último pedido era el cierre de la prueba en la app.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-09 — Pendientes y cierre en la app

- **Qué cambió:** se registraron la pregunta sobre lo pendiente y el pedido del cierre de la prueba en la app.
- **Cómo estaba antes:** en esta rama, el último pedido era el pulido de la 4.6.3.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Imprimir o solo diseñar

- **Qué cambió:** se registró la consulta sobre si hace falta imprimir el objeto.
- **Cómo estaba antes:** el último pedido era objeto propio o porta Tag.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Objeto propio o porta Tag

- **Qué cambió:** se registró la consulta sobre si vale la pena fabricar un objeto propio.
- **Cómo estaba antes:** el último pedido era qué pasa al reprobar Proyecto de Título.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Reprobar Proyecto de Título

- **Qué cambió:** se registró la consulta sobre qué pasa con un 3,0 en Proyecto de Título.
- **Cómo estaba antes:** el último pedido era la composición del examen.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Composición del examen

- **Qué cambió:** se registró la consulta sobre cómo se compone el examen de título.
- **Cómo estaba antes:** el último pedido era el voto del profesor guía.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Voto del profesor guía

- **Qué cambió:** se registró la consulta sobre el peso de los profesores guía en el examen.
- **Cómo estaba antes:** el último pedido era el peso de las preguntas.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Peso de las preguntas

- **Qué cambió:** se registró la consulta sobre cuánto valen las preguntas del examen.
- **Cómo estaba antes:** el último pedido era cuánto vale la defensa.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Peso de la defensa

- **Qué cambió:** se registró la consulta sobre cuánto vale la defensa.
- **Cómo estaba antes:** el último pedido era la evaluación como comisión.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Evaluación como comisión

- **Qué cambió:** se registró el pedido de evaluar la memoria v6 como comisión.
- **Cómo estaba antes:** el último pedido era el de las cinco preguntas de validación.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Palabras clave, portada y formato

- **Qué cambió:** se registró el pedido de sumar las palabras clave de la app, copiar una portada de la UDP y corregir el formato.
- **Cómo estaba antes:** el último pedido era el de las repreguntas y la terminología de diseño.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Repreguntas y terminología de diseño

- **Qué cambió:** se registró el pedido de poner bien las repreguntas y de usar terminología de diseñador en lo visual.
- **Cómo estaba antes:** el último pedido era el de aplicar en la memoria las correcciones de los anexos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — La memoria con las correcciones de los anexos

- **Qué cambió:** se registró el pedido de aplicar en la memoria las correcciones de los anexos.
- **Cómo estaba antes:** el último pedido era el de las correcciones a los anexos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Correcciones a los anexos

- **Qué cambió:** se registró la revisión del autor a los anexos y su corrección de la declaración de IA.
- **Cómo estaba antes:** el último pedido era el de los anexos formales.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Anexos formales

- **Qué cambió:** se registró el pedido de que los anexos no se diseñen y sigan la pauta de la universidad, con su logo.
- **Cómo estaba antes:** el último pedido era el de dejar los anexos listos para Word.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-08 — Anexos listos para Word

- **Qué cambió:** se registró el pedido de revisar todos los anexos y dejarlos listos para un documento de Word.
- **Cómo estaba antes:** el último pedido era el de los términos de los autores y el análisis visual.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-07 — Pulido de la app

- **Qué cambió:** se registró el pedido de dejar la app lo más pulida posible.
- **Cómo estaba antes:** el último pedido era el de los textos y el Bluetooth.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-07 — Textos y Bluetooth

- **Qué cambió:** se registraron la corrección de los textos y la decisión sobre el Bluetooth.
- **Cómo estaba antes:** el último pedido era terminar la revisión de la 4.6.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-07 — Revisión de la 4.6

- **Qué cambió:** se registraron el pedido de tomar una tarea pendiente y el de terminarla.
- **Cómo estaba antes:** el último pedido era el mapa técnico de la app.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Cinco preguntas de validación

- **Qué cambió:** se registró la corrección del contexto y el pedido de más preguntas en los correos de validación.
- **Cómo estaba antes:** el último pedido era contar el contexto como una situación concreta.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Correos de validación como situación concreta

- **Qué cambió:** se registró el pedido de explicar el proyecto con una situación concreta y sin tecnicismos.
- **Cómo estaba antes:** el último pedido era quitar las frases de relleno de esos correos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Correos de validación más claros

- **Qué cambió:** se registró el pedido de quitar frases de relleno y aclarar el contexto de los correos de validación.
- **Cómo estaba antes:** el último pedido era buscar perfiles para validar la propuesta.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Perfiles para validar la propuesta

- **Qué cambió:** se registró el pedido de buscar personas expertas que validen la propuesta, con sus correos.
- **Cómo estaba antes:** el último pedido era la consulta sobre si la respuesta de Parra servía como validación.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Validación con un experto

- **Qué cambió:** se registró la consulta sobre si la respuesta de Parra sirve como validación y la propuesta de consultar por correo.
- **Cómo estaba antes:** el último pedido era el análisis de la respuesta de Parra.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Respuesta de Parra

- **Qué cambió:** se registró el pedido de analizar la respuesta de Parra.
- **Cómo estaba antes:** el último pedido era el correo para Parra sin nombrar Relevo.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Mapa técnico

- **Qué cambió:** se registró el pedido del mapa técnico de la app.
- **Cómo estaba antes:** el último pedido era la encuesta del rediseño.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Android 4.6

- **Qué cambió:** se registró el pedido de la encuesta del rediseño.
- **Cómo estaba antes:** los últimos pedidos eran la precisión sobre Lucide y subir siempre a GitHub.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Lucide y subir siempre

- **Qué cambió:** se registraron la precisión sobre Lucide y la indicación de subir siempre a GitHub.
- **Cómo estaba antes:** el último pedido era la versión 4.5.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Android 4.5

- **Qué cambió:** se registraron la autorización para subir los íconos, la aclaración sobre su inspiración y los pedidos de la 4.5.
- **Cómo estaba antes:** el último pedido era diseñar los íconos según lo que pide la app.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Íconos desde lo que pide la app

- **Qué cambió:** se registró el pedido de diseñar los íconos respondiendo a lo que solicita la app.
- **Cómo estaba antes:** el último pedido era la pregunta sobre cómo justificar los íconos propios.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-06 — Íconos propios

- **Qué cambió:** se registró la pregunta sobre cómo justificar los íconos propios.
- **Cómo estaba antes:** el último pedido era subir la clave de firma y la configuración de Supabase.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-05 — Fusión con main y la versión más reciente de la app

- **Qué cambió:** se fusionó `main` en la rama del PR #20, conservando las filas de ambos lados, y se registraron los pedidos de instalar la 4.3 y de resolver los choques.
- **Cómo estaba antes:** la rama no tenía las filas de D-153 y D-154 de la memoria, y `main` no tenía las de la lectura del repositorio y el estado al 4 de noviembre.
- **Por qué:** el autor pidió fusionar la rama base y resolver los choques, y la regla pide registrar cada pedido el mismo día.

### 2026-11-05 — Subir la 4.4, la firma y Supabase

- **Qué cambió:** se registraron la autorización para subir la 4.4 y el pedido de subir la clave de firma y la configuración de Supabase.
- **Cómo estaba antes:** el último pedido era hacer actualizable la 4.3.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-05 — Android 4.4

- **Qué cambió:** se registró el pedido de hacer actualizable la 4.3 con lo relevante de la 1.0.0, y se sumaron los tres pedidos del 4 de noviembre sobre la 1.0.0, que solo estaban en la rama local `android-1.0.0`.
- **Cómo estaba antes:** en esta rama, el último pedido era la revisión de la 4.3, y los de la 1.0.0 no aparecían.
- **Por qué:** regla de registrar cada pedido el mismo día, y trazabilidad de la 1.0.0, cuyo contenido entra en la 4.4.

### 2026-11-05 — Android 4.3

- **Qué cambió:** se agregaron el quinto y el sexto pedido del 5 de noviembre: la revisión de la 4.2.1 y la de la primera versión de la 4.3, con la autorización del commit y de subirlo a GitHub.
- **Cómo estaba antes:** el último pedido era el error de preparar desde una idea.
- **Por qué:** regla de `CLAUDE.md`: registrar cada pedido el mismo día.

### 2026-11-05 — Preparar desde una idea 4.2.1

- **Qué cambió:** se agregó el cuarto pedido del 5 de noviembre: el error de preparar desde una idea.
- **Cómo estaba antes:** el último pedido era la revisión de la 4.1, del mismo día.
- **Por qué:** regla de `CLAUDE.md`: registrar cada pedido el mismo día.

### 2026-11-05 — Comentario, preguntas, borde e Inicio 4.2

- **Qué cambió:** se agregó el tercer pedido del 5 de noviembre: subir la rama, ver la app y la revisión de la 4.1 (D-157).
- **Cómo estaba antes:** el último pedido era la revisión de la 4.0, del mismo día.
- **Por qué:** regla de `CLAUDE.md`: registrar cada pedido el mismo día.

### 2026-11-05 — Anillos, textos y movimiento 4.1

- **Qué cambió:** se agregó el segundo pedido del 5 de noviembre: la revisión de la 4.0 (D-156).
- **Cómo estaba antes:** el último pedido era el rediseño 4.0, del mismo día.
- **Por qué:** regla de `CLAUDE.md`: registrar cada pedido el mismo día.

### 2026-11-05 — Rediseño de la app 4.0

- **Qué cambió:** se agregó el pedido del 5 de noviembre: el rediseño de la interfaz de Android (D-155).
- **Cómo estaba antes:** el último pedido era del 4 de noviembre.
- **Por qué:** regla de `CLAUDE.md`: registrar cada pedido el mismo día.

### 2026-11-04 — Términos de los autores y análisis visual

- **Qué cambió:** se registró el pedido de usar los términos de los autores, hablar de lo logrado y sumar análisis visual.
- **Cómo estaba antes:** el último pedido era el de las ediciones del autor en el PDF.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-04 — Ediciones del autor en el PDF

- **Qué cambió:** se registró el pedido de pasar al borrador las ediciones del PDF del 30 de octubre y arreglar lo anotado en Por hacer.
- **Cómo estaba antes:** el último pedido era el de subir el IDML.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-04 — Lectura del repositorio y estado al 4 de noviembre

- **Qué cambió:** se registraron el pedido de leer el repositorio completo y el de actualizar los documentos sin fusionar las ramas.
- **Cómo estaba antes:** en `main`, el último pedido era el del IDML del 29 de octubre; los pedidos del 30 de octubre al 3 de noviembre están en las ramas de los PR #15 a #19.

### 2026-11-03 — Correo de Parra sin nombrar Relevo

- **Qué cambió:** se registró el pedido de no nombrar Relevo en el correo para Parra.
- **Cómo estaba antes:** el último pedido era la pregunta abierta para Parra.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-03 — Pregunta abierta para Parra

- **Qué cambió:** se registró el pedido de una pregunta extra para Parra.
- **Cómo estaba antes:** el último pedido era preguntarle desde su conocimiento.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-03 — Preguntas para Parra desde su conocimiento

- **Qué cambió:** se registró el pedido de preguntarle a Parra desde su conocimiento, sin pedir autores.
- **Cómo estaba antes:** el último pedido era reescribir sus preguntas más directas.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-03 — Preguntas más directas para Parra

- **Qué cambió:** se registró el pedido de reescribir las preguntas para Parra.
- **Cómo estaba antes:** el último pedido era el mensaje sin video.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-03 — Correo sin video para Parra

- **Qué cambió:** se registró el pedido de redactar el mensaje para Parra sin video, y el enlace de la fila anterior apunta a la sección con su nuevo nombre.
- **Cómo estaba antes:** el último pedido era el video y el correo para Parra, y su enlace llevaba a «Correo con el video».
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-03 — Video y correo para Parra

- **Qué cambió:** se registró el pedido del video y el correo para Parra.
- **Cómo estaba antes:** el último pedido era el correo para Zamorano.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-03 — Correo para Zamorano

- **Qué cambió:** se registró el pedido del correo para Zamorano.
- **Cómo estaba antes:** el último pedido era la verificación del correo para Parada.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Verificación con Parada

- **Qué cambió:** se registró la verificación del correo para Parada.
- **Cómo estaba antes:** el último pedido era la confirmación de que respondió Parada.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Respuesta de Parada

- **Qué cambió:** se registró que respondió Francisco J. Parada.
- **Cómo estaba antes:** el último pedido era la pregunta teórica.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Pregunta teórica

- **Qué cambió:** se registró el pedido de una pregunta teórica.
- **Cómo estaba antes:** el último pedido era una pregunta más.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Una pregunta más

- **Qué cambió:** se registró el pedido de una pregunta más para Francisco.
- **Cómo estaba antes:** el último pedido eran las preguntas que aportan valor.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Preguntas que aportan valor

- **Qué cambió:** se registró el pedido de preguntas basadas en los vacíos de la memoria.
- **Cómo estaba antes:** el último pedido eran las preguntas extra.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Preguntas extra

- **Qué cambió:** se registró el pedido de preguntas extra comprobadas contra el campo de cada persona.
- **Cómo estaba antes:** el último pedido era un contexto más breve.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Contexto más breve

- **Qué cambió:** se registró el pedido de un contexto más breve.
- **Cómo estaba antes:** el último pedido era un correo más claro.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Correo más claro

- **Qué cambió:** se registró el pedido de un correo más claro para Francisco.
- **Cómo estaba antes:** el último pedido era la respuesta de Francisco.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Respuesta de Francisco

- **Qué cambió:** se registró la respuesta de Francisco y el pedido de las preguntas.
- **Cómo estaba antes:** el último pedido era orientar las entrevistas a la teoría.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Entrevistas posteriores a la prueba

- **Qué cambió:** se registró que las entrevistas son posteriores a la prueba y deben servir a la investigación y la teoría.
- **Cómo estaba antes:** el último pedido eran las invitaciones sin adjuntos.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Sin adjuntos

- **Qué cambió:** se registró el pedido de invitaciones sin adjuntos.
- **Cómo estaba antes:** el último pedido era tutear y entrevistar por videollamada.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — De tú y por videollamada

- **Qué cambió:** se registró el pedido de tutear y entrevistar solo por videollamada.
- **Cómo estaba antes:** el último pedido eran los mensajes breves.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Mensajes breves

- **Qué cambió:** se registró el pedido de mensajes más breves y la guía entregada por los profesores.
- **Cómo estaba antes:** el último pedido eran los correos listos para enviar.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Correos listos para enviar

- **Qué cambió:** se registró el pedido de dejar las automatizaciones y de entregar los correos de invitación personalizados.
- **Cómo estaba antes:** el último pedido eran los guiones por persona.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Guiones por persona

- **Qué cambió:** se registró el pedido de un guion para cada perfil.
- **Cómo estaba antes:** el último pedido era la decisión de entrevistar solo en Chile.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Correos de Chile

- **Qué cambió:** se registró la decisión de entrevistar solo en Chile y la comprobación de los correos.
- **Cómo estaba antes:** el último pedido era buscar perfiles para entrevistar.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Perfiles para entrevistar

- **Qué cambió:** se registró el pedido de buscar perfiles para entrevistar y preparar las preguntas.
- **Cómo estaba antes:** el último pedido era la comparación con otra memoria.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Comparación con otra memoria

- **Qué cambió:** se registró la consulta para comparar la memoria con la de otra persona del taller según la rúbrica.
- **Cómo estaba antes:** el último pedido era subir el IDML.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Tarea 14

- **Qué cambió:** se registró el pedido de dejar lo encontrado en Por hacer, con el recordatorio de las fuentes que faltan.
- **Cómo estaba antes:** el último pedido registrado era la orden de terminar el trabajo.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Fuentes y fundamentación de los capítulos 1 a 6

- **Qué cambió:** se registraron el pedido de leer cada referente completo y fundamentar los capítulos que describen el proyecto, y la orden de terminarlo.
- **Cómo estaba antes:** el último pedido registrado en esta rama era la subida del IDML.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-11-02 — Las decisiones de diseño

- **Qué cambió:** se registró el pedido del documento interno sobre las decisiones de diseño.
- **Cómo estaba antes:** el registro terminaba en el 29 de octubre en esta rama.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-30 — Camino al 7

- **Qué cambió:** se registró el pedido de dejar por escrito el camino a la nota máxima.
- **Cómo estaba antes:** el registro terminaba en la tarea 12.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-30 — Revisión de la memoria y crítica con la rúbrica

- **Qué cambió:** se registraron los tres pedidos del autor sobre la memoria enviada al profesor: la lectura completa, la crítica con la rúbrica y el traslado de los errores a Por hacer.
- **Cómo estaba antes:** el registro terminaba en los archivos satélite de la pregunta.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-30 — Pedidos sobre la pregunta de investigación

- **Qué cambió:** se registraron los seis pedidos del 30 de octubre sobre la pregunta de investigación: detener la revisión, evaluar su propuesta, tres redacciones, el reparo a «la decisión inmediata», la lectura completa de la v6 y la tarea 11.
- **Cómo estaba antes:** el registro terminaba en el encargo de subir el IDML, del 29 de octubre.

### 2026-10-30 — Redacción de la pregunta y archivos satélite

- **Qué cambió:** se registraron la decisión del autor de adoptar la nueva redacción de la pregunta y el encargo de alinear los archivos que citaban la anterior.
- **Cómo estaba antes:** el registro terminaba en la tarea 11.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-29 — Revisión de la sexta ronda

- **Qué cambió:** se registró el pedido sobre figuras que cortan la lectura, columnas solas, el glosario y la Biblioteca.
- **Cómo estaba antes:** el último pedido era la revisión de la quinta ronda.
- **Por qué:** regla de registrar cada pedido el mismo día.

### 2026-10-29 — Revisión de la quinta ronda

- **Qué cambió:** se registró el pedido sobre el lenguaje, los criterios, el capítulo 11, el orden de lectura y la portada.
- **Cómo estaba antes:** terminaba en el pedido de las «Notas memoria».
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-29 — Notas de la memoria

- **Qué cambió:** se registró el pedido de las «Notas memoria»: la prueba como fue, la factibilidad, el lenguaje, las tablas, el orden de lectura y las tipografías.
- **Cómo estaba antes:** terminaba en el pedido sobre los trozos de texto sueltos.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Sin trozos sueltos en la v6

- **Qué cambió:** se registró el pedido sobre los trozos de texto sueltos, la claridad del texto y el diseño de las figuras.
- **Cómo estaba antes:** terminaba en el pedido de formato de tesis.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Formato de tesis en la v6

- **Qué cambió:** se registró el pedido de citas necesarias, figuras y tablas de tesis, esquemas propios, menos *wireframes* y tablas, relato y ajustes de letra.
- **Cómo estaba antes:** terminaba en el pedido de revisar las referencias y sumar figuras.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Figuras, tablas y referencias de la v6

- **Qué cambió:** se registró el pedido de revisar las referencias, sumar figuras, imágenes y tablas, y corregir la composición de la v6.
- **Cómo estaba antes:** terminaba en el pedido de reescribir la memoria.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Memoria v6

- **Qué cambió:** se registró el pedido de reescribir la memoria.
- **Cómo estaba antes:** terminaba en las respuestas del autor a los apuntes.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Respuestas del autor

- **Qué cambió:** se registraron las respuestas a las dudas de los apuntes.
- **Cómo estaba antes:** terminaba en la entrega de los apuntes.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Introducción re-redactada

- **Qué cambió:** se registró el pedido de re-redactar la introducción.
- **Cómo estaba antes:** terminaba en el pedido de ordenar la memoria en A3.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Memoria en A3 ordenada

- **Qué cambió:** se registró el pedido de ordenar la memoria diseñada.
- **Cómo estaba antes:** terminaba en el pedido del instrumento de cierre.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Instrumento de cierre

- **Qué cambió:** se registró el pedido del instrumento de cierre.
- **Cómo estaba antes:** terminaba en el pedido de los proyectos de Bambu Studio.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Proyectos de Bambu Studio

- **Qué cambió:** se registró el pedido de los archivos para imprimir.
- **Cómo estaba antes:** terminaba en el pedido del objeto para imprimir.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-28 — Testigo para impresión 3D

- **Qué cambió:** se registró el pedido del objeto para imprimir.
- **Cómo estaba antes:** terminaba en la declaración de las herramientas de IA.

### 2026-10-28 — Apuntes de la revisión

- **Qué cambió:** se registró la entrega de los apuntes y su paso a la lista de tareas.
- **Cómo estaba antes:** el registro terminaba el 27 de octubre.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Solo dos herramientas

- **Qué cambió:** se registró que las herramientas usadas fueron Codex y Claude Code.
- **Cómo estaba antes:** el registro nombraba además ChatGPT.
- **Por qué:** el autor lo precisó.

### 2026-10-27 — Logotipos de la Facultad

- **Qué cambió:** se registró la entrega de la carpeta de logotipos.
- **Cómo estaba antes:** terminaba en los documentos de la Coordinación.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Documentos de la Coordinación

- **Qué cambió:** se registró el pedido de subir la carpeta de la Coordinación.
- **Cómo estaba antes:** terminaba en la redacción del Anexo E.

### 2026-10-27 — Codex

- **Qué cambió:** se registró que dentro de ChatGPT se usó Codex, y que faltan por ubicar los documentos actualizados de la universidad.
- **Cómo estaba antes:** el registro nombraba dos herramientas.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Redacción del Anexo E

- **Qué cambió:** se registró la reescritura académica y la constatación de que la universidad no tiene un documento sobre uso de IA.
- **Cómo estaba antes:** terminaba en la reducción del anexo.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Anexo E reducido

- **Qué cambió:** se registró la reducción del anexo de inteligencia artificial.
- **Cómo estaba antes:** terminaba en los enlaces al repositorio.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Enlaces al repositorio

- **Qué cambió:** se añadió la lámina final con los enlaces al repositorio.
- **Cómo estaba antes:** la presentación terminaba en las referencias.
- **Por qué:** el autor pidió enlazar lo relevante del repositorio al final.

### 2026-10-27 — Comparación por momentos

- **Qué cambió:** la comparativa se reparte en tres láminas, una por pantalla clave.
- **Cómo estaba antes:** era una sola lámina con dos pantallas por producto.
- **Por qué:** el autor pidió comparar las pantallas clave y permitió usar más de una diapositiva.

### 2026-10-27 — Dos pantallas por aplicación

- **Qué cambió:** la comparativa pasa de una pantalla por producto a dos.
- **Cómo estaba antes:** mostraba una sola pantalla de cada uno.
- **Por qué:** el autor pidió comparar varias pantallas.

### 2026-10-27 — Comparativa con pantallas reales

- **Qué cambió:** se registró la lámina comparativa con las pantallas de cada aplicación.
- **Cómo estaba antes:** terminaba en los íconos de la categoría.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Imágenes reales y construcción

- **Qué cambió:** se registró el cambio a íconos reales en la lámina de la categoría y la explicación paso a paso de la construcción del logo.
- **Cómo estaba antes:** terminaba en las dos láminas nuevas sobre el logo.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Fundamentos del logo

- **Qué cambió:** se registraron las dos láminas nuevas sobre la categoría y los fundamentos del logo.
- **Cómo estaba antes:** terminaba en la lámina de construcción.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Lámina del logo

- **Qué cambió:** se registró la lámina nueva sobre la construcción del logo.
- **Cómo estaba antes:** terminaba en las dos láminas de la prueba.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Dos láminas de la prueba

- **Qué cambió:** se registró la corrección sobre la exportación de datos y la separación de la prueba en dos láminas.
- **Cómo estaba antes:** terminaba en la revisión de GitHub y la presentación.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Revisión y presentación

- **Qué cambió:** se registró la revisión de GitHub y del estado de la prueba, y la actualización de la presentación en Figma.
- **Cómo estaba antes:** terminaba en las horas del primer semestre.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Horas del primer semestre

- **Qué cambió:** se registró la aclaración del autor sobre el primer semestre y la estimación que resultó.
- **Cómo estaba antes:** terminaba en la entrega de sus montos.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Montos del autor

- **Qué cambió:** se registró la entrega de los montos y la medición de las horas.
- **Cómo estaba antes:** terminaba en el encargo de elegir una tarea.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-27 — Presupuesto

- **Qué cambió:** se registró el encargo del 27 de octubre y el presupuesto que resultó.
- **Cómo estaba antes:** terminaba en la entrega de los PDF de las tesis.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-25 — PDF de las tesis

- **Qué cambió:** se registró la entrega de los PDF de las tesis y la corrección del párrafo.
- **Cómo estaba antes:** terminaba en la autorización del autor.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-25 — Autorización del autor

- **Qué cambió:** se registró la autorización del autor y lo que se hizo con ella: tesis en la memoria, pauta de la Biblioteca e Issues.
- **Cómo estaba antes:** terminaba en la propuesta de tesis locales.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-25 — Tesis locales

- **Qué cambió:** se registraron la consulta sobre tareas que la IA puede hacer sola y el encargo de buscar una tesis local de diseño.
- **Cómo estaba antes:** terminaba en el documento de marca.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-25 — La marca Relevo

- **Qué cambió:** se registró la consulta sobre si están todos los cambios y el encargo del documento de marca.
- **Cómo estaba antes:** terminaba en los documentos oficiales, los riesgos y las tareas.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-25 — Documentos oficiales, riesgos y tareas

- **Qué cambió:** se registraron la aclaración sobre la semana con notificaciones, la entrega de los documentos oficiales y el encargo de llevar lo crítico a Por hacer y mostrar los riesgos.
- **Cómo estaba antes:** terminaba en la revisión contra los documentos oficiales.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-25 — Estado contra los documentos oficiales

- **Qué cambió:** se registró la consulta del 25 de octubre sobre el estado del proyecto frente a la documentación oficial.
- **Cómo estaba antes:** terminaba en el estudio de los textos de la app.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-24 — Textos y pantallas de la app

- **Qué cambió:** se registraron la consulta sobre la tarea 2 y el encargo de estudiar y documentar los textos y las pantallas de la app.
- **Cómo estaba antes:** terminaba en la revisión de coherencia.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-24 — Revisión de coherencia

- **Qué cambió:** se registró el pedido de buscar incongruencias en la memoria y el repositorio, con lo corregido y lo que queda para el autor.
- **Cómo estaba antes:** terminaba en el encargo de los anexos.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-24 — Estado de la prueba y anexos

- **Qué cambió:** se registraron la consulta del 23 de octubre sobre la prueba con el teléfono y el encargo del 24 de octubre, los anexos de la memoria.
- **Cómo estaba antes:** terminaba en la entrega de fotos y lecturas del 20 de octubre.
- **Por qué:** regla de registrar cada pedido del autor; la consulta del 23 se anotó al día siguiente.

### 2026-10-20 — Fotos, lecturas y recorte

- **Qué cambió:** se registraron la entrega de fotos y bibliografía, la aprobación de los estados de los objetivos y el pedido de recortar e incorporar lecturas.
- **Cómo estaba antes:** terminaba en los fundamentos más visuales.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Fundamentos más visuales

- **Qué cambió:** se registró la corrección de las láminas de fundamentos.
- **Cómo estaba antes:** terminaba en la primera versión de los fundamentos.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Fundamentos de la identidad

- **Qué cambió:** se registraron las láminas de fundamentos y referencias de la identidad.
- **Cómo estaba antes:** terminaba en la presentación ampliada.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Presentación ampliada

- **Qué cambió:** se registró la corrección de la presentación y la fecha de inicio de las pruebas.
- **Cómo estaba antes:** terminaba en la revisión del tono de la memoria.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Revisión de tono de la memoria

- **Qué cambió:** se registró el pedido de actualizar la memoria y revisar su tono.
- **Cómo estaba antes:** el último pedido era la presentación en Figma.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Presentación en Figma

- **Qué cambió:** se registró la presentación breve en Figma Slides.
- **Cómo estaba antes:** terminaba en el Issue del tono de la memoria.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Tono de la memoria

- **Qué cambió:** se registraron la consulta sobre la memoria, la observación sobre el tono y la tarea en espera.
- **Cómo estaba antes:** terminaba en la 3.3.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Android 3.3

- **Qué cambió:** se registró el pedido de continuar con lo pendiente.
- **Cómo estaba antes:** terminaba en la corrección sobre los datos.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Datos de las tres personas

- **Qué cambió:** se registraron la entrega de los datos, la conclusión apresurada de la IA y la corrección del autor.
- **Cómo estaba antes:** terminaba en la 2.33.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Android 2.33 y pedidos del día

- **Qué cambió:** se registraron la consulta de la carta Gantt, las tareas del plan de trabajo y la 2.33 con las preguntas de la semana con el teléfono.
- **Cómo estaba antes:** terminaba en el pedido de los wireframes.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-20 — Wireframes y pendientes

- **Qué cambió:** se registró el pedido de rehacer los wireframes y avanzar pendientes.
- **Cómo estaba antes:** terminaba en la aclaración sobre las otras dos personas.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-19 — Estado del proyecto

- **Qué cambió:** se registró la revisión del estado del proyecto.
- **Cómo estaba antes:** terminaba en el documento del sistema.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-18 — Relevo como sistema

- **Qué cambió:** se registró el encargo del documento del sistema y los wireframes.
- **Cómo estaba antes:** terminaba en la 2.32.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-17 — Android 2.32

- **Qué cambió:** se registró el encargo de la 2.32.
- **Cómo estaba antes:** terminaba en la consulta del Tag que suena lento.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-17 — Tag que suena lento

- **Qué cambió:** se registró la consulta sobre el Tag que suena lento y repetido después de mucho tiempo sin usarse.
- **Cómo estaba antes:** terminaba en el reporte del Tag del 14 de octubre.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-14 — Datos reales y Android 2.31

- **Qué cambió:** se registraron los dos pedidos de datos reales del 13 de octubre y el reporte del Tag que llevó a la 2.31.
- **Cómo estaba antes:** terminaba en la presentación de estado.
- **Por qué:** regla de registrar cada pedido del autor el mismo día; los del 13 de octubre se registran un día tarde.

### 2026-10-13 — Presentación de estado

- **Qué cambió:** se registró el pedido de la presentación para la reunión del 14 de octubre.
- **Cómo estaba antes:** el último pedido era el de letra grande, aire y viudas.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-13 — Letra grande, aire y viudas

- **Qué cambió:** se registró la corrección del autor sobre el tamaño, el aire, las viudas y la fidelidad al diseño del 12 de octubre, y se quitó el enlace a la muestra de piezas, que ya no existe.
- **Cómo estaba antes:** el último pedido era el de repeticiones, agradecimientos y diseño de tablas.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-13 — Repeticiones, agradecimientos y diseño de tablas

- **Qué cambió:** se registró el pedido de quitar repeticiones, redactar los agradecimientos y diseñar las tablas y las estadísticas.
- **Cómo estaba antes:** el último pedido era el diseño de la memoria para Affinity.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-13 — Memoria editable para Affinity

- **Qué cambió:** se registró el pedido de diseñar la memoria para Affinity y la corrección sobre el consentimiento.
- **Cómo estaba antes:** el último pedido era la actualización del borrador con los datos del testeo.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-13 — Actualización del borrador v5

- **Qué cambió:** se registró el pedido de actualizar el borrador con los datos del testeo y la identidad aprobada.
- **Cómo estaba antes:** el último pedido registrado era anterior.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-13 — Herramientas y memoria

- **Qué cambió:** se registraron la corrección de la memoria en A3 y el encargo de las herramientas.
- **Cómo estaba antes:** terminaba en la memoria en A3 del 12 de octubre.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-12 — Memoria en A3

- **Qué cambió:** se registraron el pedido de textos más claros y el de la memoria en A3.
- **Cómo estaba antes:** terminaba en la corrección de la 3.1.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-12 — Android 3.2

- **Qué cambió:** se registró la corrección de que la 3.1 seguía sin parecerse a la lámina.
- **Cómo estaba antes:** terminaba en la 3.1.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-12 — Android 3.1

- **Qué cambió:** se registró la corrección de que la app no se parecía a la lámina.
- **Cómo estaba antes:** terminaba en la implementación de la 3.0.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-12 — Android 3.0

- **Qué cambió:** se registró el pedido de implementar el rediseño.
- **Cómo estaba antes:** terminaba en el texto académico, el rediseño propuesto y el lugar.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Texto académico, rediseño y el lugar

- **Qué cambió:** se registró el pedido del texto académico, el rediseño de la app, el degradado del logo y el lugar como concepto.
- **Cómo estaba antes:** terminaba en el pedido del logo y los colores.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Logo, colores y recorrido

- **Qué cambió:** se registró el pedido del logo, el color desde Chile y Latinoamérica y el recorrido.
- **Cómo estaba antes:** terminaba en el pedido de íconos y color.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Íconos y color

- **Qué cambió:** se registró el pedido de íconos y color con fundamento.
- **Cómo estaba antes:** terminaba en la aprobación del borrador v5 de la memoria.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Aprobación del borrador v5

- **Qué cambió:** se registró la aprobación del borrador y el pedido de documentarlo.
- **Cómo estaba antes:** terminaba en el pedido de publicar en `main`.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Borrador v5 de la memoria

- **Qué cambió:** se registraron el encargo del borrador v5, la corrección sobre no clonar el repositorio y el pedido de publicarlo en `main`.
- **Cómo estaba antes:** terminaba en el pedido de perfeccionar la gráfica.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Versión 4 de la gráfica

- **Qué cambió:** se registró el pedido de perfeccionar la gráfica y ordenar los íconos.
- **Cómo estaba antes:** terminaba en el pedido de quitar los giros.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Sin giros y documentación pendiente

- **Qué cambió:** se registró el pedido de quitar los giros y la pregunta por la documentación; las filas del taller llevan D-121.
- **Cómo estaba antes:** terminaba en la versión 2 del taller, sin decisión asociada.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Taller de auras, versión 2

- **Qué cambió:** se registró el pedido de sumar al taller las piezas diseñadas de la exploración y exportarlas aparte.
- **Cómo estaba antes:** terminaba en el pedido de la versión 3 y del taller.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-11 — Taller de auras

- **Qué cambió:** se registró el pedido de la versión 3 y del taller.
- **Cómo estaba antes:** terminaba en la versión 2 de la exploración.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-10 — Relevo con aura, versión 2

- **Qué cambió:** se registró el pedido de la versión 2 de la exploración.
- **Cómo estaba antes:** terminaba en la versión 1.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-10 — Relevo con aura

- **Qué cambió:** se registró el pedido de la exploración inspirada en Dafi.
- **Cómo estaba antes:** terminaba en la 2.30.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-09 — Exploración y editar sin borrar

- **Qué cambió:** se registraron la exploración de productos parecidos (8 de octubre) y el pedido de la 2.30.
- **Cómo estaba antes:** terminaba en la 2.29.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Nivel medio primero

- **Qué cambió:** se registró el pedido de la 2.29.
- **Cómo estaba antes:** terminaba en el panel 13.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Tiempo con relevo activo

- **Qué cambió:** se registró el pedido del panel 13.
- **Cómo estaba antes:** terminaba en el panel 12.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Panel 12

- **Qué cambió:** se registró el pedido del panel 12.
- **Cómo estaba antes:** terminaba en la 2.28 y el panel 11.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Tag por defecto y fluidez

- **Qué cambió:** se registró el pedido de la 2.28 y del panel 11.
- **Cómo estaba antes:** terminaba en la 2.27.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — El Tag no sonaba en la señal

- **Qué cambió:** se registró el pedido de la 2.27.
- **Cómo estaba antes:** terminaba en la 2.26.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — El Tag no pitaba

- **Qué cambió:** se registró el pedido de la 2.26.
- **Cómo estaba antes:** terminaba en la corrección de Resultados.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Datos sin persona

- **Qué cambió:** se registró la corrección de Resultados.
- **Cómo estaba antes:** terminaba en la 2.25 y el panel 10.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Tag y borrar datos

- **Qué cambió:** se registró el pedido de la 2.25 y del panel 10.
- **Cómo estaba antes:** terminaba en el tutorial del llavero.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Tutorial del llavero

- **Qué cambió:** se registró el pedido del tutorial del llavero.
- **Cómo estaba antes:** terminaba en la consulta sobre la pila.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Pila del llavero

- **Qué cambió:** se registró la consulta sobre la pila del llavero.
- **Cómo estaba antes:** terminaba en la consulta sobre usar el llavero en Android.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-07 — Colores, opciones listas y llavero

- **Qué cambió:** se registraron el pedido de la 2.23 y la consulta sobre el llavero.
- **Cómo estaba antes:** terminaba en la 2.22.
- **Por qué:** regla de registrar cada pedido del autor.

### 2026-10-06 — Comparar y lenguaje claro

- **Qué cambió:** se registró el pedido de la 2.22.
- **Cómo estaba antes:** terminaba en la 2.21.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-06 — Iconos y sin sugerencias

- **Qué cambió:** se registró el pedido de la 2.21.
- **Cómo estaba antes:** terminaba en la elección libre.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-06 — Elección libre

- **Qué cambió:** se registró el pedido de no imponer condiciones y de revisar el flujo antes del testeo.
- **Cómo estaba antes:** el registro terminaba en el pedido del APK y el panel.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-06 — Pilas, testeo con una persona y panel 5

- **Qué cambió:** se registraron las consultas sobre las pilas del iTag y sobre testear con una persona, y el pedido del APK y del panel rediseñado.
- **Cómo estaba antes:** el registro terminaba en la consulta sobre la compra del llavero.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-05 — Consulta sobre la compra del llavero

- **Qué cambió:** se registró la consulta sobre la publicación del llavero Newo iTag.
- **Cómo estaba antes:** el registro terminaba en el pedido de comprar el llavero y de que la app lo soporte.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-05 — Llavero iTag

- **Qué cambió:** se registró el pedido de comprar el llavero iTag y de que la app lo soporte.
- **Cómo estaba antes:** el registro terminaba en la consulta sobre la compra para el testeo y el logotipo.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-05 — Sans, tipografías recientes, compra y logotipo

- **Qué cambió:** se registraron los pedidos de probar sans y tipografías únicas, de buscar y probar las mejores tipografías recientes según diseñadores, y la consulta sobre la compra para el testeo y la revisión del logotipo.
- **Cómo estaba antes:** el registro terminaba en la propuesta 3.9.
- **Por qué:** regla de registrar cada pedido del autor; los del 4 de octubre quedaron pendientes y se registran el 5.

### 2026-10-04 — Letras para lucirse

- **Qué cambió:** se registró el rechazo de la propuesta 3.8, la aclaración de qué es display y el pedido de letras hermosas, con su resultado.
- **Cómo estaba antes:** el registro terminaba en el pedido de la propuesta 3.8.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-04 — Letras que dicen relevo

- **Qué cambió:** se registró el pedido de buscar más letras de tipo display y analizarlas, con su resultado.
- **Cómo estaba antes:** el registro terminaba en el permiso de descargar y la versión 2 de la propuesta 3.7.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-04 — Letras para relevo, versión 2

- **Qué cambió:** se registró el permiso de descargar y el pedido de explorar más, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la primera versión de la propuesta 3.7.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-04 — Letras para relevo

- **Qué cambió:** se registró el pedido de explorar más tipografías sin Google Fonts, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la propuesta 3.6.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-04 — Letra con identidad

- **Qué cambió:** se registraron el pedido del 3 de octubre sobre el azul y el logotipo, y el del 4 de octubre sobre las tipografías, con sus resultados.
- **Cómo estaba antes:** el registro terminaba en la propuesta 3.5.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-03 — El traspaso

- **Qué cambió:** se registró el pedido sobre el logotipo, el color y el subrayado, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la versión 2 de la 3.4.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-03 — Cuándo va color

- **Qué cambió:** se registró el pedido de saber cuándo usar los colores, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la propuesta 3.4.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-03 — Las ganas estaban

- **Qué cambió:** se registró el pedido de comunicar con lo que se sabe, quitar la serif, limitar el marcador azul y usar colores que combinen, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la versión 2 de la propuesta 3.3.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-03 — Volver a enfocar, versión 2

- **Qué cambió:** se registró el pedido de usar menos raya y menos serif, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la versión 1 de la propuesta 3.3.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-03 — Volver a enfocar

- **Qué cambió:** se registró el rechazo de Playwrite, las referencias del autor y la regla de fundamentar con diseñadores recientes, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la propuesta 3.2.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-03 — Relevo vivo

- **Qué cambió:** se registró el pedido de colores más vivos y más personalidad, con su resultado.
- **Cómo estaba antes:** el registro terminaba en la exploración de color y letra.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-02 — Exploración de color y letra

- **Qué cambió:** se registró el pedido de seguir explorando colores y tipografía con referencias de Behance.
- **Cómo estaba antes:** el registro terminaba en el sistema de diseño 3.1.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-02 — Sistema de diseño 3.1

- **Qué cambió:** se registraron el pedido del 1 de octubre de seguir con iconografía, tipografías y diseños con recursos argumentados, y el del 2 de octubre de retomarlo, con su resultado.
- **Cómo estaba antes:** el registro terminaba en el sistema de diseño 3.0.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-10-01 — Sistema de diseño 3.0

- **Qué cambió:** se registró el pedido del 1 de octubre de desarrollar el sistema gráfico y pasarlo a Claude Design, con su resultado.
- **Cómo estaba antes:** el registro terminaba en las decisiones del autor sobre la versión 3 de la identidad.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-30 — Identidad después de la corrección cruzada

- **Qué cambió:** se registró el comentario de la corrección cruzada sobre la identidad y el pedido del autor, con la propuesta D-098 como resultado; después, sus referencias personales y la versión 2.
- **Cómo estaba antes:** el registro terminaba en la app 2.18.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-30 — Registro completo y mensajes listos

- **Qué cambió:** se registró el pedido de guardar todo lo de cada participante, los mensajes predeterminados, la eliminación de un relevo activo y los avisos de campos faltantes, con su resultado (Android 2.18 y panel v3, D-097).
- **Cómo estaba antes:** el registro terminaba en el rediseño del panel y los mensajes al instante.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-30 — Activación automática y panel

- **Qué cambió:** se registraron el pedido de activación automática y del panel con notificaciones, las decisiones del autor (D-095 y D-096), y el rediseño del panel con los mensajes al instante.
- **Cómo estaba antes:** el registro terminaba en la diapositiva 14 en tercera persona.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-30 — Textos de la carta Gantt

- **Qué cambió:** se registraron la corrección de los textos y los detalles de la diapositiva 14, el paso a tercera persona y la compra de materiales de esta semana.
- **Cómo estaba antes:** el registro terminaba en la carta Gantt del 29 de septiembre.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Rama principal, GIF y diapositiva 14

- **Qué cambió:** se registraron los pedidos de enviar el trabajo a `main`, adjuntar el GIF y rehacer la diapositiva «Siguiente paso», primero en columnas y después como carta Gantt.
- **Cómo estaba antes:** el registro terminaba en el pedido de documentar el estado y la presentación.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Objetos que suenan, correcciones de la presentación y estado

- **Qué cambió:** se registraron los pedidos sobre objetos que suenan, el reloj y el iTag (D-093), las correcciones de la presentación en Figma, el Venn, los títulos de los ámbitos (D-094) y el pedido de subir todo y documentar el estado.
- **Cómo estaba antes:** el registro terminaba en la simplificación de la presentación.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Presentación simplificada

- **Qué cambió:** se registró la corrección que simplificó la presentación a 14 diapositivas principales.
- **Cómo estaba antes:** el registro terminaba en la confirmación del origen de la encuesta.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Presentación completa y encuesta

- **Qué cambió:** se registraron el encargo de la presentación completa en un archivo nuevo de Figma, el uso de la encuesta y la confirmación de su origen (D-092).
- **Cómo estaba antes:** el registro terminaba en la revisión completa de la memoria.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Hipótesis

- **Qué cambió:** se registraron el pedido de una hipótesis más simple, la primera elección del autor, su corrección porque no tenía forma de hipótesis y la elección final (D-091).
- **Cómo estaba antes:** el registro terminaba en la corrección de las diapositivas.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Corrección de las diapositivas

- **Qué cambió:** se registró la corrección de estilo y contenido de las diapositivas en Figma.
- **Cómo estaba antes:** el registro terminaba en el encargo de las diapositivas.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Encargo de diapositivas

- **Qué cambió:** se registró la revisión del encargo de diapositivas para Figma.
- **Cómo estaba antes:** el registro terminaba en Android 2.14.
- **Por qué:** regla de registrar cada pedido del autor el mismo día.

### 2026-09-29 — Creación

- **Qué se añadió:** un registro cronológico de los pedidos del autor a la IA desde el 23 de septiembre, con su tipo, su resultado y la decisión asociada, y la regla de registrar cada pedido nuevo.
- **Cómo estaba antes:** los pedidos estaban repartidos entre la trazabilidad, la bitácora y los documentos de cada versión.
- **Por qué:** el autor pidió una auditoría de cómo usa la IA en el proyecto.
