# Presentación oficial del examen

La presentación del examen de título, en dos formatos:

- **En internet:** https://joan1542003-byte.github.io/proyecto-titulo/presentacion/ (desde el 8 de diciembre de 2026). Es la misma página de esta carpeta, publicada en GitHub Pages con [`publicar.sh`](../52_repaso-relevo-sitio/publicar.sh). Se abre en cualquier computador con Chrome y, después de abrirla una vez, funciona aunque se corte internet.
- **[`index.html`](index.html):** la versión animada, para proyectar. Tiene 28 láminas y 9 de respaldo, con ocho grabaciones de la app 4.8.2 a 1,2 veces su velocidad.
- **[`presentacion-relevo-examen.pdf`](presentacion-relevo-examen.pdf):** el respaldo oficial. Tiene 34 páginas, una por lámina y por estado, y termina en “Gracias”. Pesa menos de 15 MB.
- **[`respaldo-para-preguntas.pdf`](respaldo-para-preguntas.pdf):** las 9 láminas de respaldo, aparte. No se muestran salvo que la comisión pregunte por ese tema.

La estructura, el guion completo y lo que se hizo con el feedback del Pase están en el [documento 53](../53_presentacion-oficial-examen-2026-12.md).

## Cómo presentar

1. Abrir la dirección de internet en Chrome, o `index.html` con doble clic. Las dos muestran los mismos textos, con los cambios guardados. Desde el disco funciona sin internet: las letras, las imágenes y las grabaciones están en esta carpeta.
2. Pulsar **F** para la pantalla completa.
3. Pulsar **P** para abrir la vista del presentador en otra ventana. Muestra la lámina actual, la siguiente, el guion de cada lámina y un cronómetro que parte al primer avance. A los 14 minutos el cronómetro se pone rosado.
4. Pulsar **→**, la barra espaciadora o hacer clic para pasar a la lámina siguiente. **←** vuelve. Se puede avanzar desde cualquiera de las dos ventanas.

**Todo lo de cada lámina entra solo**, en orden y sin tocar nada: los textos, las líneas, los puntos, las barras y las grabaciones. La tecla solo cambia de lámina. Hay dos excepciones, porque cada estado funciona como una lámina: la rueda de las tres palabras (lámina 2) y los cuatro momentos de “Cómo funciona Relevo” (lámina 14). Ahí cada pulsación pasa a la palabra o al momento siguiente.

**La presentación se detiene en “Gracias”.** Después de esa lámina, la tecla no avanza. El respaldo se abre con **R** y se cierra con **R** o **Esc**, que vuelven a la lámina donde se estaba.

| Tecla | Qué hace |
| --- | --- |
| → o espacio | Lámina siguiente |
| ← | Lámina anterior |
| F | Pantalla completa |
| P | Vista del presentador |
| T | Código QR para controlar la presentación desde el teléfono |
| R | Abre el respaldo; otra vez R, o Esc, vuelve |
| G | Todas las láminas en una grilla; un clic abre una |
| B | Pantalla negra; se vuelve con B |
| E | Cambiar los textos; otra vez E, o Esc, termina |
| H | Muestra la ayuda de teclas |
| Inicio y Fin | Primera lámina y “Gracias” |

Al mover el mouse aparece abajo una **barra de controles**: lámina anterior y siguiente, el número de lámina, Todas, Presentador, Teléfono, Pantalla completa, PDF y Editar. Se esconde sola a los dos segundos y medio, así que no se ve mientras se presenta con el teclado o un control remoto.

Para abrir una lámina directo se escribe su número al final de la dirección, por ejemplo `index.html#14` o `index.html#14.2` para el tercer momento de la lámina 14.

## Controlar desde el teléfono

El teléfono sirve de control remoto, por internet. No hace falta que esté en la misma red wifi que el computador.

1. En el computador, abrir la presentación y pulsar **T**, o el botón **Teléfono** de la barra. Aparece un código QR.
2. Apuntar la cámara del teléfono al código y tocar el enlace. El panel dice “Teléfono conectado” y se cierra solo.
3. En el teléfono se ve la lámina que está en pantalla, el número de lámina, cuál sigue, el guion y un cronómetro. **Siguiente** avanza y la flecha vuelve. También se puede deslizar el dedo sobre la lámina.
4. **Láminas** abre la lista para saltar a cualquiera, también a las del respaldo. **Negro** deja la pantalla en negro. **Respaldo** abre el respaldo y, adentro, **Volver** regresa a donde se estaba.

El cronómetro parte con el primer avance y se pone rosado a los 14 minutos. Tocarlo lo pausa o lo sigue; en Láminas está **Reiniciar cronómetro**. Mientras la página está abierta, la pantalla del teléfono no se apaga.

El código queda guardado en el computador. Si se usa el mismo computador, el enlace del teléfono sirve otra vez sin escanear. En otro computador hay que pulsar **T** y escanear de nuevo. **Cambiar código** hace uno nuevo y desconecta al teléfono anterior.

Cómo funciona:

- El computador y el teléfono se hablan por Realtime de Supabase, en el mismo proyecto de los cambios de texto (`repaso-relevo`), en un canal que lleva el código. No se guarda nada en el servidor.
- Cada orden del teléfono dice desde qué lámina se mandó. Si la presentación ya estaba en otra, no se mueve. Así, un toque atrasado no salta dos láminas.
- Si la presentación no responde en tres segundos y medio, el teléfono lo avisa. Si se corta internet, los dos se reconectan solos. Las teclas, el mouse y un control de diapositivas siguen funcionando igual.
- En el teléfono la lámina se ve sin las grabaciones, para no gastar datos.
- Si la presentación se abrió con doble clic desde el disco, el código lleva a la dirección de internet, porque el teléfono no puede abrir un archivo del computador.

## Cambiar textos

Los textos de las láminas y el guion se pueden cambiar desde la misma página, sin tocar el código. Los cambios se guardan en la nube y aparecen en cualquier computador o teléfono que abra la presentación, también en el que se use el día del examen.

1. Pulsar **E**, o el botón **Editar** de la barra. Cada texto que se puede cambiar se marca en celeste al pasar el mouse, y la lámina se muestra completa.
2. Hacer clic en un texto y escribir. **Enter** termina; **Mayúscula + Enter** hace un salto de línea. Los textos dentro de un dibujo, como los de la línea de la lámina 4, se cambian en un cuadro que aparece encima.
3. La barra dice si el cambio quedó guardado en la nube o solo en este equipo, cuando no hay internet. Lo que quedó en el equipo se sube solo al volver la conexión.
4. **Original** deja el texto elegido como estaba. **Versiones** muestra las últimas 30 versiones guardadas, para volver a una, y permite quitar todos los cambios.
5. **Listo**, **E** o **Esc** terminan. Los textos cambiados quedan con un borde rosado mientras se edita.

El guion se cambia en la vista del presentador (P), con el botón **Editar guion**.

Cómo funciona:

- Se guarda solo lo que cambió. El texto original sigue en `index.html`, y la dirección `index.html?original` muestra la presentación sin ningún cambio.
- Cada cambio queda en el navegador (`localStorage`, clave `relevo-presentacion-cambios`) y en el servidor de Supabase de Repaso Relevo (`repaso-relevo`), con la misma clave fija de esa página. Si dos equipos cambian el mismo texto, queda el cambio más reciente.
- Las funciones del servidor están en [`servidor-supabase.sql`](servidor-supabase.sql). Cada vez que se guarda, la versión anterior pasa a un historial con las últimas 200.
- Solo se aceptan negritas, cursivas y saltos de línea. Lo demás que se pegue se guarda como texto simple.
- El PDF de la barra se arma con los cambios. Los PDF de esta carpeta se hicieron sin cambios. Para que un cambio quede para siempre en el archivo, se puede pedir a Claude que lo pase a `index.html`.

## Sin internet

[`sw.js`](sw.js) guarda en el navegador la página, las letras, las imágenes y las grabaciones la primera vez que se abre la dirección de internet. Si después falla la conexión, la presentación se abre igual en ese navegador. Conviene abrirla una vez el día del examen, antes de empezar, en el computador donde se va a presentar. Si todo falla, están `index.html` desde el disco y el PDF.

## Las grabaciones de la app

Hay ocho grabaciones de la app 4.8.2, sacadas de las [capturas de la 4.8.2](../../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md). Están aceleradas a 1,2 veces dentro del mismo archivo, así que se ven igual en cualquier navegador. Cada una parte desde el comienzo cuando aparece y se repite sin fin.

| Lámina | Archivo | Tramo de la grabación original | Duración |
| --- | --- | --- | --- |
| 14 · Preparar | [`videos/app-preparar.mp4`](videos/app-preparar.mp4) | `01-primera-vez`, de 0:33,4 a 1:20,8: las seis preguntas para leer | 41 s |
| 14 · Seguir en el teléfono | [`videos/app-seguir.mp4`](videos/app-seguir.mp4) | `02-cuando-suena`, de 0:00 a 0:09,9: Inicio cuenta el tiempo y la persona usa otra app | 9 s |
| 14 · Oír la señal | [`videos/app-oir.mp4`](videos/app-oir.mp4) | `04-relevo-activo-y-aviso-sonando`, de 0:25,6 a 0:33,6: el aviso suena y se silencia | 7 s |
| 14 · Decidir | [`videos/app-decidir.mp4`](videos/app-decidir.mp4) | `02-cuando-suena`, de 0:16,2 al final: las preguntas breves y la decisión | 16 s |
| 15 · La primera vez | [`videos/app-primera-vez.mp4`](videos/app-primera-vez.mp4) | `01-primera-vez`, de 0:03 a 0:27,5: la bienvenida, el consentimiento y el permiso | 21 s |
| 15 · Actividades | [`videos/app-actividades.mp4`](videos/app-actividades.mp4) | `06-actividades-y-nueva-actividad`, de 0:05,5 al final | 27 s |
| 15 · Ayuda | [`videos/app-ayuda.mp4`](videos/app-ayuda.mp4) | `07-perfil-y-ayuda`, de 0:13,6 a 0:53,8: cómo funciona Relevo y cómo usar el Tag | 35 s |
| 15 · Ajustes | [`videos/app-ajustes.mp4`](videos/app-ajustes.mp4) | `08-ajustes`, de 0:02,6 al final: sonido, horas sin sonar, avisos, permisos y datos | 31 s |

En Preparar, la lista de la izquierda marca la pregunta que se ve en la grabación. En el PDF, cada grabación es una captura de la misma versión.

Las grabaciones se hicieron en el emulador de Android, así que los textos del sistema salen en inglés y el aviso suena por notificación (ver las [notas de la grabación](../../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md#lo-que-hay-que-saber)). La lámina 15 lo dice abajo. La pantalla de “Todo listo” en Criterios (lámina 17) sigue siendo de la 4.7.2, la versión de la prueba, porque dice “15 min en Chrome”, el mismo ejemplo del dibujo de la lámina 14.

## Movimiento

- Las láminas se funden entre sí en menos de un segundo.
- Lo de adentro entra en orden, cada unos 1,9 segundos, con un resorte sin rebote: sube un poco, se enfoca y se queda quieto. Las líneas se dibujan en casi 2 segundos y las barras crecen en 1,7.
- Si el computador tiene activado “Reducir movimiento”, todo aparece con un fundido simple.

## Cómo rehacer los PDF

La dirección `index.html?pdf` pone cada lámina y cada estado en una página de 1920 × 1080, y `index.html?pdf=respaldo` hace lo mismo con el respaldo. Chrome las imprime sin ventana:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf=presentacion-relevo-examen.pdf "file://$PWD/index.html?pdf"
```

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf=respaldo-para-preguntas.pdf "file://$PWD/index.html?pdf=respaldo"
```

Si la carpeta tiene espacios en la ruta, hay que escribirlos como `%20` en la dirección.

## Contenido de la carpeta

- `index.html`: las láminas, los estilos, el guion (`NOTAS`) y el código, en un solo archivo.
- `sw.js`: guarda la presentación en el navegador para abrirla sin internet. Solo funciona en la dirección de internet.
- `servidor-supabase.sql`: las tablas y funciones del servidor que guardan los cambios de texto. No se publica en el sitio.
- `imagenes/`: fotos del Tag, modelos de Relevo Home y Go, planos, el logo, el logo de la Escuela, la pantalla “Todo listo”, el primer cuadro de cada grabación y la captura que la reemplaza en el PDF.
- `videos/`: las ocho grabaciones de la app.
- `fuentes/`: Instrument Sans en cinco pesos, con licencia SIL Open Font License dentro de cada archivo.

## Registro de cambios (disclaimer)

### 2026-12-08 — Control desde el teléfono

- **Qué cambió:** con T, o el botón Teléfono, aparece un código QR. El teléfono lo escanea y queda como control remoto por internet: muestra la lámina en pantalla, el guion, el cronómetro, la lista de láminas, la pantalla negra y el respaldo. Se suma la sección “Controlar desde el teléfono”.
- **Cómo estaba antes:** la presentación se avanzaba con el teclado, el mouse o un control de diapositivas, y el guion se leía en la vista del presentador del computador.
- **Por qué:** el autor pidió controlar las diapositivas desde el teléfono el día del examen, con internet.

### 2026-12-08 — En internet, con textos que se pueden cambiar

- **Qué cambió:** la presentación se publica en GitHub Pages, en `presentacion/`, y funciona sin internet después de abrirla una vez. Con E o el botón Editar se cambian los textos de las láminas, y en la vista del presentador, el guion. Los cambios se guardan en la nube y tienen historial. Al mover el mouse aparece una barra de controles. En la lámina 7, “Motivación más débil” y “Motivación más fuerte” pasan debajo de cada opción, porque la segunda chocaba con “Aceptar, ajustar o rechazar”. El PDF de la presentación se rehízo.
- **Cómo estaba antes:** solo se abría con doble clic desde el disco, los textos se cambiaban en el código y los controles eran solo de teclado. En la lámina 7 los dos rótulos flotaban a la derecha.
- **Por qué:** el autor pidió perfeccionar la presentación, poder abrirla en la nube el día del examen y cambiar textos si lo desea, con los cambios guardados para todos los equipos. Preguntó por Vercel o Netlify: se usó GitHub Pages del mismo repositorio, porque ya publica Repaso Relevo como joan y no hace falta crear otra cuenta.

### 2026-12-02 — Resultado del objetivo 4

- **Qué cambió:** el respaldo de la formulación suma que el sonido les pareció bueno o neutro en 19 de 21 respuestas, como dicen ahora las conclusiones de la memoria.
- **Cómo estaba antes:** solo daba el recuerdo oportuno y la actividad empezada.
- **Por qué:** el autor pidió que el objetivo 4 tuviera sentido en toda la memoria.

### 2026-12-02 — La memoria revisada por el autor

- **Qué cambió:** la lámina 18 descarta “Demasiadas opciones en un solo lugar”, la lámina 26 y su guion suman abrir el proyecto a otras edades y a personas con problemas de audición o de visión, y el respaldo de la señal ya no dice “más amable que una alarma”. Los dos PDF se rehicieron.
- **Cómo estaban antes:** decían “Todo a la vez”, no tenían el quinto paso y llamaban a la señal más amable que una alarma.
- **Por qué:** el autor revisó la memoria final el 1 de diciembre y pidió actualizar la presentación.

### 2026-12-01 — Cifras de la memoria final

- **Qué cambió:** la página y sus dos PDF usan las cifras y los números de figura de la memoria final.
- **Cómo estaba antes:** decían 111 000 pesos y las figuras anteriores.
- **Por qué:** la memoria final cambió el presupuesto y sumó una figura (D-196).

### 2026-11-26 — Animaciones solas, más app y el respaldo aparte

- **Qué cambió:** lo de cada lámina entra solo y la tecla solo cambia de lámina, salvo en la rueda de las tres palabras y en los cuatro momentos de Relevo. Las animaciones son más lentas y suaves. Se suman la lámina 15, “La aplicación, más allá de un relevo”, con cuatro grabaciones, y una grabación en “Oír la señal”. Los teléfonos de la lámina 14 son más grandes y tienen el marco de un equipo real. La presentación termina en “Gracias”: el respaldo se abre con R y va en un PDF aparte.
- **Cómo estaba antes:** cada aparición pedía una pulsación, las animaciones eran más rápidas, había tres grabaciones y el respaldo seguía después de “Gracias”, también en el PDF.
- **Por qué:** el autor preguntó qué era lo que venía después de “Gracias”, y pidió animaciones más suaves y lentas, que se reproduzcan solas, ver más de la app en el teléfono y un diseño a nivel de Apple.

### 2026-11-26 — Creación

- **Qué cambió:** se crea la presentación oficial del examen como página HTML animada, con su PDF de respaldo, la vista del presentador y las grabaciones de la app a 1,2 veces.
- **Cómo estaba antes:** la presentación estaba en Figma Slides, como PDF sin animaciones (D-189).
- **Por qué:** el autor pidió la presentación oficial a partir del feedback del Pase. Aclaró que no tenía que ser en Figma, que hacía falta un PDF de 15 MB como máximo y que el otro formato podía ser más animado. Después pidió sumar los GIF de la app a 1,2 veces su velocidad.
