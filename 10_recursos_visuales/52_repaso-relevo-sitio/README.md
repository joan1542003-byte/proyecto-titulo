# Repaso Relevo en GitHub Pages

**Dirección:** https://joan1542003-byte.github.io/proyecto-titulo/
**Fecha:** 26 de noviembre de 2026. Rehecha desde cero el 10 de diciembre de 2026.

Esta carpeta publica [Repaso Relevo](../52_repaso-relevo.html), la herramienta del [plan de estudio](../52_plan-de-estudio-examen-2026-12.md), como un sitio de GitHub Pages. Así se abre en el teléfono, se instala como app y funciona sin internet. La página es la misma que se abre con doble clic: no hay otra copia que mantener.

## La versión del 10 de diciembre

La página se rehízo desde cero para el [plan liviano](../52_plan-de-estudio-examen-2026-12.md). Tiene cuatro pestañas:

- **Hoy:** cuántos días faltan, el horario del día y Empezar, que arma la sesión sola. Más Las cuatro frases, un Simulacro de cinco preguntas y Lo que más cuesta.
- **Temas:** seis temas. Lo principal: Problema, desafío, pregunta e hipótesis, y Marco teórico. El resto: La investigación, Relevo: cómo funciona, El objeto y la factibilidad, y La prueba y lo que sigue. Cada uno trae un resumen, sus tarjetas y sus preguntas.
- **Preguntas:** 101 preguntas con respuesta, dato y límite. Las 26 más probables van primero. Se filtran por integrante y se buscan por palabra o número.
- **Ficha:** lo que hay que tener a mano antes de entrar, en una página.

Arriba, junto a “Guardado”, el botón **Presentación** abre el [inicio de la presentación del examen](https://joan1542003-byte.github.io/proyecto-titulo/presentacion/) en otra pestaña, y Repaso queda abierto donde estaba (desde el 13 de diciembre). En el teléfono se ve solo su ícono, una pantalla de proyección, para que la cabecera quepa en una fila.

Las preguntas conservan su número, para que el [documento 51](../51_comision-del-examen-2026-12.md) siga sirviendo. Solo qd18, qd19 y qd20 se unieron a c9, c11 y c10, que preguntaban lo mismo. No hay verdadero o falso, completar, ordenar, cifras sueltas, voz, grabación ni copias.

El avance de esta versión va en `r2` dentro del mismo `localStorage` (`repaso-relevo-v1`): por tarjeta y por pregunta, la última nota, cuándo vuelve, cuántas veces se vio, el último día y la hora exacta. Lo de la versión anterior (`cards`, `preg`, `err` y lo demás) se conserva tal cual. Al unir con el servidor, de cada tarjeta y pregunta gana la nota más reciente. Si una pestaña antigua sube el avance sin `r2`, la página nueva lo repone en la siguiente sincronización.

## Qué hay

| Archivo | Para qué sirve |
| --- | --- |
| `manifest.webmanifest` | El nombre, los colores y los íconos con que se instala en el teléfono. |
| `sw.js` | Guarda la página para usarla sin internet. Con internet, trae siempre la versión más nueva. No toca el avance. |
| `icono-180.png`, `icono-192.png`, `icono-512.png`, `icono-maskable-512.png` | El ícono de la app, hecho con el ícono oficial de Relevo ([`relevo-icono-app.svg`](../logo-relevo-2026-10-11/relevo-icono-app.svg)). |
| `publicar.sh` | Sube la página y estos archivos a la rama `gh-pages`, que es la que muestra GitHub Pages. Desde el 8 de diciembre sube también la [presentación del examen](../53_presentacion-oficial-examen/README.md) a `presentacion/`. |
| `servidor-supabase.sql` | Las tablas y funciones del servidor que guarda el avance. No se publica en el sitio. |
| `como-estudiar-investigacion.md` | La investigación sobre cómo estudiar que usa la app, con 63 referencias en APA 7. Desde el 9 de diciembre suma una sección para estudiar en pocos días, con un plan liviano. No se publica en el sitio. |

## Cómo se publica un cambio

Se edita `../52_repaso-relevo.html`, se sube a `main` y se corre, desde la raíz del repositorio:

```bash
bash 10_recursos_visuales/52_repaso-relevo-sitio/publicar.sh
```

El script arma la rama `gh-pages` con `index.html` (la página), estos archivos y `.nojekyll`, sin cambiar la rama de trabajo. GitHub tarda uno o dos minutos en mostrar el cambio. Si se cambia `sw.js`, conviene cambiar también el nombre de su caché.

## El avance y el servidor

- **Servidor:** un proyecto de Supabase propio, `repaso-relevo` (`vogqmiuhlgcajhhzvrws`, plan gratuito, región de América), en la cuenta de Supabase del autor a la que se entra con GitHub. Está aparte del proyecto de la app y de la prueba. Lo creó Claude el 26 de noviembre, a pedido del autor.
- **Qué guarda:** una fila con el avance (`repaso_avance`) por cada clave registrada (`repaso_claves`). Nadie lee ni escribe las tablas directo: solo las funciones `repaso_leer` y `repaso_guardar`, y solo con una clave registrada. Se guarda la huella SHA-256 de la clave, nunca la clave. Lo instala [`servidor-supabase.sql`](servidor-supabase.sql), que se corre una vez en el editor SQL de Supabase.
- **La clave:** desde el 6 de diciembre va fija en la página (`CLAVE_FIJA`), por decisión del autor: el sitio es de uso personal y así cada dispositivo se sincroniza solo, sin escribir nada. También está en Documentos, “Repaso Relevo - clave del servidor”. La página guarda aparte solo la hora de la última sincronización (`localStorage`, clave `repaso-relevo-servidor`).
- **En el navegador:** el avance también queda en cada dispositivo (`localStorage`, clave `repaso-relevo-v1`), para usarlo sin internet. Al abrir la página, se une lo del servidor con lo del dispositivo: de cada tarjeta y pregunta queda la nota más reciente.
- **La clave publicable** del proyecto va en la página, como la de la app (D-161): sin una clave registrada no da acceso a nada.
- **Cambiar la clave o borrar todo:** el final de `servidor-supabase.sql` lo explica. El servidor gratuito se pausa tras una semana sin uso; se reactiva en supabase.com.
- **Comprobado el 26 de noviembre:** una clave falsa recibe 403, la tabla no se puede leer directo y el avance de dos navegadores se unió en el servidor.

La página es pública para quien tenga el enlace, como el repositorio, y pide a los buscadores no mostrarla (`noindex`). El avance no es público.

## Servidor siempre activo

El plan gratis de Supabase pausa el proyecto tras 7 días sin uso. El trabajo `.github/workflows/repaso-supabase-activo.yml` consulta la base cada dos días con una clave falsa: la base responde "Clave no registrada" y no lee ni escribe ningún avance. Si el servidor no responde, el trabajo falla y GitHub avisa por correo. También se puede correr a mano desde la pestaña Actions.

## Registro de cambios (disclaimer)

### 2026-12-13 (noche) — La formulación tal cual la memoria final

- **Qué cambió:** en Temas, Preguntas y la Ficha, el desafío, los supuestos, el objetivo 1, el recuerdo oportuno, la pregunta de diseño y lo que pasó con cada supuesto quedan tal cual la versión final de la memoria. La asociación pasa a “compatible”, la decisión a “se sostiene” y el soporte a “se sostiene en parte”, con sus razones.
- **Cómo estaba antes:** esos textos iban abreviados o en otras palabras: la asociación “se cumplió casi siempre”, la decisión “se cumplió”, el objetivo 1 sin “a partir de estudios, entrevistas, una encuesta y herramientas existentes” y la pregunta de diseño sin “que si la trae una notificación”.
- **Por qué:** el autor pidió que la hipótesis, los objetivos específicos, las preguntas y los problemas estén tal cual la versión final de la memoria.

### 2026-12-13 — Acceso a la presentación

- **Qué cambió:** la cabecera suma el botón Presentación, junto a “Guardado”, que abre el inicio de la presentación del examen en otra pestaña. En pantallas de menos de 480 px se ve solo su ícono, y bajo 360 px la marca va sin su nombre, para que la cabecera quepa en una fila. Una prueba automática lo revisó de 320 a 1280 px, con los estados “Guardado”, “Sin servidor” y “Sin internet”, sin tocar el servidor real.
- **Cómo estaba antes:** para llegar a la presentación había que escribir su dirección o buscarla aparte.
- **Por qué:** el autor pidió un acceso directo al inicio de la presentación desde Repaso Relevo.

### 2026-12-11 — Una pregunta más

- **Qué cambió:** Preguntas suma a4, por qué suena el teléfono en las grabaciones de la presentación. j9 dice qué mostraba cada etapa al sonar, y el recuerdo oportuno dice “antes de leerlo en la pantalla”, como la definición del capítulo 10.
- **Cómo estaba antes:** había 100 preguntas, y j9 decía que con el teléfono el aviso traía escrita la actividad.
- **Por qué:** lo pidieron dos revisiones de la presentación; el detalle está en el [documento 51](../51_comision-del-examen-2026-12.md).

### 2026-12-10 — Seis preguntas más

- **Qué cambió:** la página suma seis preguntas de la revisión crítica de la presentación (j9, j10, j11, lu9, a3 y t1) y tiene 100. Las 26 más probables siguen siendo las mismas.
- **Cómo estaba antes:** tenía 94 preguntas.
- **Por qué:** el autor pidió revisar la presentación con ojo crítico, y esas preguntas debían estar donde estudia.

### 2026-12-10 — Hecha de nuevo

- **Qué cambió:** la página se rehízo desde cero, con cuatro pestañas (Hoy, Temas, Preguntas y Ficha), 68 tarjetas y 94 preguntas en seis temas. El avance nuevo va en `r2` y lo anterior se conserva. La caché de `sw.js` pasa a `repaso-relevo-2026-12-10`, para que cada teléfono traiga la versión nueva. El manifiesto describe la app nueva. Se probó sin red, con fechas del 9 al 16 de diciembre, y se comprobó que el avance real del servidor se conserva al unir.
- **Cómo estaba antes:** tenía 16 lecciones, 382 tarjetas, 102 cifras y 120 preguntas, con ejercicios de verdadero o falso, completar, ordenar y cifras, la casa de Relevo, voz, grabación, copias y códigos.
- **Por qué:** el autor pidió rehacerla desde cero: fácil, bien ordenada y por categorías, y sin preguntas obvias.

### 2026-12-09 — Solo lo central

- **Qué cambió:** del 10 al 15 de diciembre, Hoy trae solo lo central: 45 tarjetas, del problema a la hipótesis y del marco teórico, y 26 preguntas probables. Con 1 hora, la sesión suma las lecciones del día (5 y 10 el jueves, 4 el viernes). Con 15 o 5 minutos trae lo que más cuesta, y con 5 parte por las cuatro frases exactas. El plan muestra el tiempo de cada día, de 50 minutos a 1 h 35 min. La tarjeta del desafío dice el desafío tal cual la memoria.
- **Cómo estaba antes:** desde el 10 de diciembre, Hoy traía todo lo aprendido de vuelta cada día, con el horario de unas seis horas del método de tres días. La tarjeta del desafío decía “sin interrumpir cuando el celular sí tiene sentido”, una versión anterior.
- **Por qué:** el autor pidió calma y centrarse en la hipótesis, la pregunta, el desafío, las preguntas probables y el marco teórico.

### 2026-12-09 — La comisión nueva y el método de tres días

- **Qué cambió:** las preguntas se filtran por integrante de la comisión nueva (Aarón Montoya-Moraga, Jacob Bustamante y Luca Dalbosco), y se suman 18 preguntas, la lección 16 sobre la comisión y tarjetas de cada integrante. Del 10 al 13 de diciembre, Hoy y El plan muestran el horario de cada día. En El plan, el horario ocupa el ancho de la fila y la columna de la hora se ajusta a su texto. Lo que vuelve después de mañana vuelve mañana, y todo vuelve antes del 13. Se suman seis ideas de la investigación y 14 referencias. La base de investigación pasa de 24 a 63 referencias.
- **Cómo estaba antes:** las preguntas se filtraban por Aarón Montoya-Moraga y Sofía Suazo. El plan de los últimos días era de simulacros sueltos, sin horario, y los repasos volvían a los 1, 2, 4, 7 o 12 días, con todo de vuelta antes del 12.
- **Por qué:** la comisión cambió el 9 de diciembre y el autor pidió un método para aprender todo lo necesario en tres días y un plan de estudio.

### 2026-12-08 — La presentación en el mismo sitio

- **Qué cambió:** `publicar.sh` sube también la presentación del examen a `presentacion/`. `sw.js` deja pasar todo lo de `presentacion/`, que tiene su propio service worker, y su caché cambió de nombre.
- **Cómo estaba antes:** la rama `gh-pages` tenía solo Repaso Relevo, y su service worker atendía cualquier página del sitio.
- **Por qué:** el autor pidió tener la presentación en la nube para el día del examen. Sin el cambio, el service worker de Repaso podía guardar la presentación en lugar de Repaso.

### 2026-12-07 — Aprender haciendo: escribir, decir y explicar

- **Qué cambió:** tarjetas y preguntas traen una caja para escribir o dictar la respuesta antes de verla. La app compara lo escrito con las ideas clave: marca qué dijiste y qué faltó, y sugiere la nota, que la persona confirma. Completar se responde escribiendo, con opciones solo si se piden. En las cifras se dice la respuesta antes de ver las opciones. En verdadero o falso, cada frase falsa pide corregirla en voz alta antes de ver por qué. Hay dos modos nuevos: Explícalo (contar una lección sin mirar y comparar con sus puntos) y Arma tu respuesta (responder a la comisión con respuesta, dato y límite). Cada pantalla de una lección tiene Tápala y dila, y al final se dicen los puntos sin mirar. Lo que falta vuelve en Mis errores como Explícalo (tipo `rc`). Practicar se ordena en Hacer, Recordar y Para entrar en calor. La sesión del día suma Explícalo desde 15 minutos. Cómo estudiar suma cinco hallazgos y ocho referencias, verificadas en Crossref (secciones 16 a 20 de [`como-estudiar-investigacion.md`](como-estudiar-investigacion.md)).
- **Cómo estaba antes:** casi todo se respondía eligiendo entre opciones o mirando la respuesta y marcando si se sabía. Las lecciones se leían y terminaban con una lista para releer.
- **Por qué:** el autor sintió que algunos métodos no ayudaban a aprender haciendo. La investigación muestra que producir la respuesta, decirla sin mirar y explicarla rinden más que reconocerla.

### 2026-12-07 — Mis errores, temas, diagnóstico y método investigado

- **Qué cambió:** todo lo que se falla queda guardado en Mis errores, con lo que se respondió, agrupado por tema. Cuenta para tarjetas, cifras, verdadero o falso, completar, ordenar, idea central y preguntas. Un error vuelve en Reforzar y en la sesión del día hasta que sale bien en tres días distintos; ahí queda como superado. El contenido se ordenó en los 17 temas de las cuatro partes de la presentación. Cada tema tiene su página con su preparación, sus lecciones, sus juegos y sus preguntas. Hay un diagnóstico de 34 preguntas, dos por tema, que ordena los temas del más débil al más fuerte. Hoy muestra la preparación total y el tema más débil. La sesión guiada parte por los errores y, desde 30 minutos, suma una lección y una práctica mezclada de los temas débiles. Las lecciones parten con una pregunta para intentar responder antes de leer. La sección Cómo estudiar trae el plan hasta el examen, 12 hallazgos de la investigación con lo que la app hace con cada uno y 16 referencias en APA 7. La investigación completa está en [`como-estudiar-investigacion.md`](como-estudiar-investigacion.md). El estado del avance suma `err` y `diag`, y `limpiar` y `unir` los validan y los juntan entre dispositivos.
- **Cómo estaba antes:** Reforzar repetía solo las tarjetas marcadas como no sabidas, sin guardar qué se había respondido mal. El contenido estaba separado por tipo de juego, no por tema. Cómo estudiar tenía reglas generales sin referencias.
- **Por qué:** el autor pidió perfeccionar la app, ordenarla por categorías, guardar sus errores para reforzarlos y que se investigara cómo aprenderse todo antes del examen del 14 de diciembre.

### 2026-12-06 — Repaso Relevo como app: sin clave, lecciones y juegos

- **Qué cambió:** se rediseñó la página entera como una app. Tiene cinco pestañas abajo (Hoy, Aprender, Practicar, Preguntas y Yo), y cada actividad ocupa toda la pantalla con una barra de avance y una X para salir. Se sumaron 15 lecciones, una por capítulo más una del examen y la comisión, con 101 pantallas cortas. También se sumaron cinco juegos nuevos: 110 de verdadero o falso, 60 frases para completar, 14 secuencias para ordenar, parejas de cifras y la idea central de cada pregunta. Hay atajos de 5 minutos, Retomar, Reforzar (solo lo fallado), Profundo (la lección que sigue), Relámpago (60 segundos, con récord) y Simulacro. Los puntos, la racha y una meta de 120 puntos al día se guardan con el avance. La clave del servidor va fija en la página, así que cada dispositivo se sincroniza solo y ya no hay que escribirla. El contenido nuevo sale de la memoria final, sus anexos y el documento 51.
- **Cómo estaba antes:** había siete pestañas con texto arriba y solo tarjetas, cifras y preguntas. Cada dispositivo se conectaba una vez escribiendo la clave en Mi avance.
- **Por qué:** el autor pidió quitar la clave y que estudiar fuera fácil, rápido, entretenido e interactivo, con distintas formas de estudiar: retomar, reforzar, aprender en 5 minutos y en profundidad.

### 2026-12-03 — Clave del servidor nueva

- **Qué cambió:** el autor eligió una clave nueva, más corta. Se registró su huella en el servidor y se borró la de la clave anterior. La página ya no exige 20 caracteres: acepta cualquier clave de al menos 4. El archivo de la clave en Documentos tiene la nueva.
- **Cómo estaba antes:** la clave era un código de 20 letras y números generado al crear el servidor.
- **Por qué:** el autor pidió cambiarla. El servidor todavía no tenía avance guardado, así que no se perdió nada.

### 2026-12-03 — Repaso completo de la memoria

- **Qué cambió:** el sitio pasó de 77 a 374 tarjetas, de 39 a 102 cifras y de 36 a 102 preguntas. Cubre todos los capítulos, el glosario, los anexos, la retroalimentación del Seminario y del Pase, la pauta y el formato del examen. Hay seis temas nuevos: antecedentes y teoría, estado del arte, método e IA, decisiones de diseño, factibilidad y costos, y la comisión y la pauta. El plan del 4 al 9 de diciembre abre un tema por día con preguntas de Aarón Montoya-Moraga y Sofía Suazo, y el 9 junta las preguntas difíciles. La sesión guiada suma la opción de una hora. Se corrigieron dos datos: el piloto suma 60 600 pesos, no 60 500, y la sesión de ocio digital se define como en el glosario.
- **Cómo estaba antes:** el sitio cubría lo central del problema, la prueba y las preguntas probables, sin el detalle de cada capítulo.
- **Por qué:** el autor pidió un repaso muy completo para aprender todo el proyecto antes del examen.

### 2026-12-03 — Servidor siempre activo

- **Qué cambió:** se añadió el trabajo de GitHub Actions que mantiene activo el servidor y esta sección.
- **Cómo estaba antes:** el servidor dependía de que alguien estudiara; tras una semana sin uso Supabase lo pausó.
- **Por qué:** el autor pidió que el avance se siga guardando sin que el servidor se pause.

### 2026-12-02 — Cómo se cumplió el objetivo 4

- **Qué cambió:** una tarjeta nueva dice cómo se cumplió el objetivo 4: reconocieron la señal en 19 de 21 respuestas, el sonido les pareció bueno o neutro en 19 y empezaron la actividad en 10. La copia sin internet cambia de versión.
- **Cómo estaba antes:** el Repaso daba el objetivo y su indicador, pero no su resultado.
- **Por qué:** el autor ajustó el objetivo 4 en la memoria final.

### 2026-12-02 — La memoria revisada por el autor

- **Qué cambió:** la pila dura cerca de mes y medio, y hay tarjetas nuevas sobre la matriz de la Figura 8, los cinco pasos con que puede seguir el trabajo y los dos cambios de la Tabla 4 que vinieron de los profesores guía. La copia sin internet cambia de versión.
- **Cómo estaba antes:** la pila duraba cerca de un mes y lo que sigue no incluía abrir el proyecto a otras edades ni a personas con problemas de audición o de visión.
- **Por qué:** el autor revisó la memoria final el 1 de diciembre y pidió actualizar el material de estudio.

### 2026-12-01 — Contenido de la memoria final

- **Qué cambió:** el Repaso usa las cifras, los números de figura y los nombres de la memoria final, y la copia sin internet cambia de versión para que el teléfono baje el contenido nuevo.
- **Cómo estaba antes:** decía 111 000 pesos, 186 horas, un Tag, figuras de la versión anterior y “dos hallazgos”.
- **Por qué:** la memoria final cambió el presupuesto, sumó una figura y renombró partes del capítulo 13 (D-196).

### 2026-11-26 — Servidor para el avance

- **Qué cambió:** se creó el proyecto de Supabase `repaso-relevo` con dos tablas y dos funciones que guardan el avance con la clave del autor, y la página se conecta a él.
- **Cómo estaba antes:** el avance vivía solo en el navegador de cada dispositivo.
- **Por qué:** el autor pidió guardar el avance en un servidor. Eligió Supabase y pidió crear un proyecto, porque su cuenta no tiene el de la app.

### 2026-11-26 — Creación

- **Qué cambió:** se creó el sitio de Repaso Relevo en GitHub Pages, con su manifiesto, su service worker, los íconos y el script que lo publica.
- **Cómo estaba antes:** Repaso Relevo solo se abría con doble clic en el computador.
- **Por qué:** el autor pidió subirlo a GitHub Pages para estudiar con su avance guardado.
