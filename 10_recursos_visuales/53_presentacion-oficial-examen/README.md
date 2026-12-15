# Presentación oficial del examen

La presentación del examen de título vive en un sitio con ocho entradas y en dos PDF:

- **En internet:** https://joan1542003-byte.github.io/proyecto-titulo/presentacion/ (desde el 8 de diciembre de 2026). Abre en un inicio con ocho entradas: la presentación, el control para el celular, el teleprompter, el editor, el video en loop, la configuración, el guion y la página que explica todo el proyecto. Se publica en GitHub Pages con [`publicar.sh`](../52_repaso-relevo-sitio/publicar.sh). El sitio no aparece en buscadores y no tiene código QR.
- **[`laminas.html`](laminas.html):** la presentación animada, para proyectar. Tiene 32 láminas y 10 de respaldo, con ocho grabaciones de la app 4.8.2 a 1,2 veces su velocidad. Lo que se lee llega con la lámina. En las láminas con figuras, las líneas, flechas, barras y puntos se dibujan al llegar, y cada lámina queda completa en menos de cuatro segundos.
- **[`presentacion-relevo-examen.pdf`](presentacion-relevo-examen.pdf):** el respaldo oficial. Tiene 38 páginas, una por lámina y por estado, y termina en “Gracias”. Pesa 4,2 MB, bajo los 15 MB pedidos.
- **[`respaldo-para-preguntas.pdf`](respaldo-para-preguntas.pdf):** las 10 láminas de respaldo, aparte. No se muestran salvo que la comisión pregunte por ese tema.

La estructura, el guion completo y la coreografía de cada lámina están en el [documento 53](../53_presentacion-oficial-examen-2026-12.md).

## El inicio del sitio

[`index.html`](index.html) es la página que se abre en la dirección de internet. Tiene ocho tarjetas:

| Entrada | Dirección | Para qué |
| --- | --- | --- |
| Presentación | `laminas.html` | Proyectar las láminas desde el computador |
| Control | `laminas.html?control` | Avanzar desde el celular, con la lámina y el cronómetro, sin guion |
| Teleprompter | `laminas.html?teleprompter` | Leer el guion en letra grande, en otra pestaña o en otro aparato, al paso de la presentación, y cambiar de lámina desde ahí. Es la única forma de abrirlo |
| Editor | `laminas.html?editor` | Ver todas las láminas con su guion y cambiar textos |
| Video | `video.html` | Las visuales del proyecto a pantalla completa, sin fin |
| Configuración | `laminas.html?configuracion` | Elegir qué láminas se muestran |
| Guion | `guion.html` | Estudiar lo que se dice en cada lámina, con su número, su título y su imagen ([documento 55](../55_guion-para-ensayar-examen-2026-12.md)) |
| Conceptos | `conceptos.html` | Todo el proyecto explicado desde la memoria: conceptos, marco teórico, criterios, la prueba y las preguntas probables ([documento 56](../56_todo-el-proyecto-explicado-2026-12.md)) |

Las tarjetas llevan solo su nombre. En el celular, Control aparece primero, y bajo su nombre se ve en vivo en qué lámina va la presentación, o si hay dos abiertas. Abajo: PDF, Respaldo en PDF, Original (`laminas.html?original`, sin los textos cambiados) y Repaso.

Hasta el 8 de diciembre la presentación estaba en `index.html`. Las direcciones de entonces siguen sirviendo: `index.html#5`, `?pdf` o `?control=…` pasan solas a `laminas.html`.

## Cómo presentar

1. En el computador, abrir la dirección de internet en Chrome y tocar **Presentación**. También sirve abrir `laminas.html` con doble clic desde el disco: las letras, las imágenes y las grabaciones están en esta carpeta.
2. Pulsar **P** para abrir la vista del presentador en otra ventana y llevarla a la pantalla del computador. Muestra la lámina actual, la siguiente, el guion de cada lámina y un cronómetro que parte al primer avance y vuelve a cero si la portada queda a la vista 20 segundos. A los 14 minutos el cronómetro se pone rosado.
3. Llevar la presentación al proyector y pulsar **F** para la pantalla completa.
4. Pulsar **→**, la barra espaciadora o hacer clic para pasar a la lámina siguiente. **←** vuelve. Se puede avanzar desde cualquiera de las dos ventanas, desde el celular o desde el teleprompter.

**Cada lámina llega completa y quieta.** La tecla solo cambia de lámina. Hay dos excepciones, porque cada estado funciona como una lámina: los tres conceptos (lámina 2) y los cuatro momentos de “Cómo funciona Relevo” (lámina 18). Ahí cada pulsación pasa al concepto o al momento siguiente.

**Al volver con ←**, la lámina anterior aparece completa y quieta, como quedó.

**La presentación se detiene en “Gracias”.** Después de esa lámina, la tecla no avanza. El respaldo se abre con **R** y se cierra con **R** o **Esc**, que vuelven a la lámina donde se estaba.

| Tecla | Qué hace |
| --- | --- |
| → o espacio | Lámina siguiente |
| ← | Lámina anterior |
| F | Pantalla completa; otra vez F sale |
| P | Vista del presentador |
| R | Abre el respaldo; otra vez R, o Esc, vuelve |
| G | Todas las láminas en una grilla; un clic abre una, y una flecha o Esc la cierra sin cambiar de lámina |
| B o punto | Pantalla negra; B, o cualquier flecha, la devuelve sin avanzar |
| F5 | Pantalla completa (es lo que manda el botón de inicio de un control de diapositivas); no recarga |
| E | Cambiar los textos; otra vez E, Esc o AvPág termina. No funciona en pantalla completa, con el presentador abierto ni con el celular conectado |
| H | Muestra la ayuda de teclas |
| Inicio y Fin | Primera y última lámina a la vista (“Gracias”, si no está oculta) |

En pantalla completa, Esc vuelve del respaldo o cierra la grilla sin salir de la pantalla completa; para salir, F o mantener Esc apretado. Deslizar dos dedos en el trackpad no cambia de página. En la ventana del presentador y en la del teleprompter funcionan las flechas, B, R, Esc, Inicio y Fin, y mueven la presentación, aunque se haya hecho clic en sus vistas. Mientras la presentación está abierta, la pantalla del computador no se apaga, tampoco durante las preguntas.

Al mover el mouse aparece abajo una **barra de controles**: lámina anterior y siguiente, el número de lámina, Todas, Presentador, Pantalla completa, PDF, Configuración, el punto del celular y Editar. El punto se pone verde cuando el celular está conectado. La barra se esconde sola a los dos segundos y medio, también después de un clic en sus botones, así que no se ve mientras se presenta con el teclado o un control remoto.

Para abrir una lámina directo se escribe su número al final de la dirección, por ejemplo `laminas.html#18` o `laminas.html#18.2` para el segundo momento de la lámina 18. Ese número es su lugar en el archivo: no cambia al ocultar otras láminas.

## Teleprompter

El teleprompter es el guion en letra grande, una lámina bajo otra, que sigue a la presentación. Se abre solo desde la tarjeta **Teleprompter** del inicio, en otra pestaña o en otro aparato, como un iPad frente a quien presenta. La presentación no lo muestra: desde el 13 de diciembre no tiene botón ni tecla para abrirlo.

- **Detrás del texto se ve la lámina que se proyecta**, entera y lo más grande que cabe bajo la barra. Encima lleva un negro al 85 % para que el texto se lea. Con **−** y **+**, a los lados de **Negro**, se cambia entre 50 y 100 %. Al 100 % la lámina ya no se ve. Si la presentación está en negro, el fondo también, y bajo la barra aparece **Pantalla en negro**.
- **Solo lámina** (desde el 13 de diciembre en la noche), el primer botón de la barra, oculta el texto, la marca amarilla y los botones del texto, y deja ver solo la lámina, entera y sin negro. Sigue a la presentación igual que con texto. Se guarda en la nube, como los otros ajustes: lo siguen al tiro todos los teleprompter abiertos, y se cambia también desde el celular, en la fila **Teleprompter** del control. Mientras se edita el guion no se puede usar; si llega desde otro aparato, se aplica al terminar de editar.
- **La lámina 1 es solo la portada**, tal cual y sin texto: se ve de fondo, sin el negro encima. Al cambiar el negro con − o +, se ve un momento cómo queda. Si se mueve el texto a mano, el negro vuelve para que se lea lo que sube.
- El texto de la lámina actual parte en la marca amarilla y sube solo, a 2,7 palabras por segundo, el ritmo con que se calculó el tiempo del guion. Al terminar la lámina se detiene: nunca se adelanta a la presentación. Con **−** y **+**, a los lados de **Velocidad**, se cambia entre 2 y 3,6 palabras por segundo, y **Avanza solo** lo apaga.
- En la lámina 18, las seis frases que hacen saltar la grabación de Preparar van en amarillo.
- Arriba se ve en qué lámina va, el cronómetro y si se llegó a la lámina antes o después de lo que dice el guion. El cronómetro funciona como el del presentador: parte al dejar la portada y a los 14 minutos se pone rosado. Cada ventana nueva del teleprompter parte de cero, así no arrastra el tiempo de un ensayo, y un clic en el cronómetro lo pone en cero.
- Mover el texto a mano lo detiene hasta tocar **Volver al ritmo** o hasta la lámina siguiente. **A−** y **A+**, a los lados de **Tamaño**, cambian la letra entre 60 y 180 %. El tamaño, la velocidad, **Avanza solo** y el negro se guardan en ese aparato y en la nube: un teleprompter abierto en otro aparato los toma en dos o tres segundos, y uno nuevo abre con ellos. Si ese teleprompter se está editando, el texto no se mueve: el tamaño, la velocidad y el avance llegan al terminar, y el negro, de inmediato.
- **Editar guion** deja cambiar el texto de la lámina actual. Se guarda al escribir, en ese navegador y en la nube, igual que en el presentador, y aparece en uno o dos segundos en los otros aparatos abiertos. Mientras se edita, el texto no avanza, y ninguna tecla ni las flechas ‹ y › mueven la presentación. Si la presentación cambia de lámina, la vista se queda en el texto hasta tocar **Listo** o Esc. El control remoto (AvPág y RePág) tampoco hace nada hasta terminar, y si se sigue tecleando justo al terminar, esas teclas no cuentan. Con `?original` no aparece.
- **Cambiar de lámina en el teleprompter también cambia la presentación**, como con el celular (desde el 13 de diciembre). Sirven las mismas teclas del presentador y las flechas **‹** y **›**, a los costados del texto, que en un iPad se tocan con el dedo. En un celular van en la barra. Funciona en otra pestaña y en otro aparato por internet, y no cuenta como celular. Desde otra pestaña o por internet, si el celular avanza al mismo tiempo, la presentación avanza una sola vez, y con dos presentaciones abiertas mueve solo la que sigue. El teleprompter cambia de lámina cuando la presentación avisa que llegó. Si no contesta en 3,5 segundos, avisa en rosado: “La presentación no respondió. Prueba otra vez.” ‹ se esconde en la primera lámina y › en la última, y las dos mientras se edita o si no hay presentación; en un celular quedan tenues. Sin presentación, ↑ y ↓ mueven el texto.
- En la barra dice si la sigue en este computador o por internet, o si hay dos presentaciones abiertas. En pantallas de menos de 1600 px, la barra muestra solo el punto, verde si todo está bien, y el texto aparece al dejar el puntero encima. Bajo 1400 px, además, “Tamaño” muestra solo el número, entre A− y A+. Un problema, como dos presentaciones abiertas, se avisa en rosado bajo la barra, sin mover el texto. Así la barra cabe en una fila desde 1180 px. Si hay dos presentaciones abiertas, sigue a la que se movió último, y abrir otra sin moverla no se lo quita. Antes de presentar conviene cerrar la que sobra. Si la que sigue se corta, como en un corte de wifi, la espera 25 segundos antes de pasar a otra. Si en ese rato se le pide cambiar de lámina y no contesta, pasa de inmediato a la otra. Si se recarga, o se cierra y se abre de nuevo, la sigue igual.
- Las láminas ocultas no aparecen. El respaldo aparece solo mientras está abierto.

## Controlar desde el celular

El celular sirve de control remoto, por internet. No hace falta que esté en la misma red wifi que el computador, y no hay código que escanear.

1. En el computador, abrir la presentación.
2. En el celular, abrir la misma dirección de internet y tocar **Control**. En el computador aparece “Celular conectado” y el punto de la barra se pone verde.
3. En el celular se ve la lámina que está en pantalla, el número de lámina, cuál sigue y un cronómetro. Desde el 13 de diciembre en la noche no muestra el guion: el celular solo controla la presentación, y el guion está en el presentador y en el teleprompter. La lista de **Láminas** dice la parte de cada una. **Siguiente** avanza y la flecha vuelve. También se puede deslizar el dedo sobre la lámina.
4. **Láminas** abre la lista para saltar a cualquiera, también a las del respaldo. **Negro** deja la pantalla en negro; con la pantalla en negro, Siguiente o la flecha solo la devuelven, sin avanzar. **Respaldo** abre el respaldo y, adentro, **Volver** regresa a donde se estaba.
5. La fila **Teleprompter** tiene dos botones: **Con texto** y **Solo lámina**. Muestran cómo está el teleprompter y lo cambian en todos los que estén abiertos, en un segundo más o menos. Tocar otra vez el que ya está marcado no cambia nada.

El cronómetro parte con el primer avance, se pone rosado a los 14 minutos y vuelve a cero al abrir el control con la presentación en la portada, o si la portada queda a la vista 20 segundos, así no arrastra el tiempo de un ensayo. Un paso atrás sin querer hasta la portada no lo borra. Tocarlo lo pausa o lo sigue; en Láminas está **Reiniciar cronómetro**. Mientras la página está abierta, la pantalla del celular no se apaga.

Cómo funciona:

- El computador y el celular se hablan por Realtime de Supabase, en el mismo proyecto de los cambios de texto (`repaso-relevo`), siempre en el mismo canal (`relevo-presentacion-control`). No se guarda nada en el servidor.
- La presentación sigue obedeciendo al celular aunque su pestaña quede en segundo plano. Chrome frena los relojes de una pestaña oculta: uno por segundo y, pasados unos minutos, uno por minuto. Por eso el latido de la conexión y la respuesta al celular usan un reloj en un Worker, que Chrome no frena. Además, la presentación, el control y el teleprompter piden un Web Lock, para que el ahorro de energía de Chrome no congele la pestaña.
- Cada orden del celular dice desde qué lámina se mandó. Si la presentación ya estaba en otra, no se mueve. Así, un toque atrasado no salta dos láminas.
- Si hay dos presentaciones abiertas, el celular y el inicio lo avisan, para cerrar una. Recargar la página no cuenta como otra; una pestaña duplicada sí.
- Si la presentación no responde en tres segundos y medio, el celular lo avisa y abre una conexión nueva, así el toque siguiente llega. Si se corta internet, los dos se reconectan solos, y al volver de bloqueados o dormidos abren una conexión nueva. Si una conexión queda muerta sin cerrarse, cada uno lo nota en menos de 10 segundos y abre otra. Si el computador tiene otra versión de la página, el celular y el presentador lo avisan: hay que recargar. Si la presentación se recarga, vuelve a la misma lámina y el celular y la ventana del presentador la encuentran solos. Las teclas, el mouse y un control de diapositivas siguen funcionando igual.
- En el celular la lámina se ve sin las grabaciones, para no gastar datos.

## Cambiar textos

Los textos de las láminas y el guion se pueden cambiar sin tocar el código. Los cambios se guardan en la nube y aparecen en cualquier computador o celular que abra la presentación, también en el que se use el día del examen. Si otro aparato ya la tiene abierta, el cambio le llega en uno o dos segundos, sin recargar. Hay dos maneras:

- **El editor** (`laminas.html?editor`, desde el inicio). Muestra cada lámina y cada estado en una columna, con su guion al lado. Arriba dice cuánto dura el guion completo y en qué minuto parte cada parte. Debajo de cada guion dice cuántos segundos dura esa lámina a 2,7 palabras por segundo. Los textos de las láminas se cambian con un clic, como con la tecla E. La barra de arriba queda fija al bajar por la página, y sus botones **A−** y **A+** cambian la letra del texto elegido, también la de un texto dentro de un dibujo. **Volver al guion original** deshace el cambio de un guion. **Versiones** permite volver a una versión anterior y **Presentar** abre la presentación.
- **Dentro de la presentación**, con **E** o el botón **Editar** de la barra:
  1. Cada texto que se puede cambiar se marca en celeste al pasar el mouse, y la lámina se muestra completa.
  2. Hacer clic en un texto y escribir. **Enter** termina; **Mayúscula + Enter** hace un salto de línea. Los textos dentro de un dibujo, como los de la línea de la lámina 4, se cambian en un cuadro que aparece encima. Mientras se edita, solo los textos reciben el clic: un dibujo o un paso que no se ve no los tapa. En la lámina 2, cada definición se cambia en su paso: con → se pasa a la siguiente.
  3. Con un texto elegido, **A−** y **A+** cambian su letra de 5 en 5 %, entre 60 y 160 %, y la barra dice el tamaño. Lo que va dentro con otra letra, como el “de 45” junto a una cifra, crece con ella. El tamaño se guarda igual que el texto.
  4. La barra dice si el cambio quedó guardado en la nube o solo en este equipo, cuando no hay internet. Lo que quedó en el equipo se sube solo al volver la conexión.
  5. **Original** deja el texto elegido como estaba, también su tamaño. **Versiones** muestra el día y la hora de las últimas 30 versiones guardadas, para volver a una, y permite quitar todos los cambios.
  6. **Listo**, **E** o **Esc** terminan. Los textos cambiados quedan con un borde rosado mientras se edita.

El guion también se cambia en la vista del presentador (P), con el botón **Editar guion**, y ahí **A−** y **A+** cambian el tamaño de su letra, entre 60 y 220 %. Si cambia el guion de una lámina, el momento en que aparece cada cosa se calcula con el texto nuevo.

Cómo funciona:

- Se guarda solo lo que cambió. El texto original sigue en `laminas.html`, y la dirección `laminas.html?original` muestra la presentación sin ningún cambio. Ahí no se puede editar nada, ni el guion, y no se guarda nada.
- Cada cambio queda en el navegador (`localStorage`, clave `relevo-presentacion-cambios`) y en el servidor de Supabase de Repaso Relevo (`repaso-relevo`), con la misma clave fija de esa página. Si dos equipos cambian el mismo texto, queda el cambio más reciente.
- El tamaño de un texto se guarda en la misma sección que los textos (`t`), con la llave del texto y `|tam`. La letra del presentador y la del teleprompter, su velocidad, si avanza solo y su negro van en la sección del guion (`n`), con llaves que empiezan con `ajuste|`: no cuentan como cambios de la presentación y volver a una versión no las toca.
- Quien guarda en la nube avisa por el canal en tiempo real (evento `cambios`, sin textos), y los aparatos abiertos traen los cambios al tiro. Si el aviso no llega, cada uno revisa la nube cada uno o dos minutos y al volver a la pestaña.
- La página del guion para ensayar ([`guion.html`](guion.html)) también muestra el guion cambiado, marcado “Cambiado en la presentación”, y las claves que siguen en el texto quedan en negrita. El PDF del guion no cambia: es el del archivo.
- Las funciones del servidor están en [`servidor-supabase.sql`](servidor-supabase.sql). Cada vez que se guarda, la versión anterior pasa a un historial con las últimas 200.
- Solo se aceptan negritas, cursivas y saltos de línea. Lo que se pega entra como texto simple, con la letra de la parte donde se pega.
- El PDF de la barra se arma con los cambios. Los PDF de esta carpeta se hicieron sin cambios. Para que un cambio quede para siempre en el archivo, se puede pedir a Claude que lo pase a `laminas.html`.

## Mostrar u ocultar láminas

Cada lámina de la presentación se puede apagar sin borrarla. Se hace en **Configuración** (`laminas.html?configuracion`), desde el inicio, desde el botón **Configuración** de la barra o desde el editor:

1. La página muestra las 32 láminas en una grilla, en orden y con el nombre de cada parte. Debajo están las 10 de respaldo, con su tema. Arriba dice cuántas están a la vista, cuánto dura su guion y cuántas de respaldo quedan.
2. El interruptor de cada lámina la apaga o la enciende. También sirve hacer clic en la lámina. La apagada queda tenue, sin número y con la palabra “Oculta”.
3. **Mostrar todas** las vuelve a encender.

En el editor, cada lámina tiene el mismo interruptor junto a su título.

Qué pasa con una lámina oculta:

- No sale al avanzar ni al volver, con las teclas, el mouse, un control de diapositivas o el celular. Las demás se numeran seguidas, en la lámina, en la barra y en el celular.
- No sale en el PDF de la barra. Los PDF de esta carpeta tienen todas las láminas.
- Sigue en **Todas** (G), con la marca “Oculta” donde iría su número, y en la lista del celular. Si una pregunta de la comisión la necesita, se abre desde ahí; al avanzar, la presentación sigue con la próxima a la vista.
- Siempre queda al menos una lámina a la vista, y una de respaldo. `laminas.html?original` las muestra todas.

La elección se guarda como los cambios de texto: en el navegador y en la nube, así que vale en cualquier computador o celular. Va en la sección `l` de los cambios, una entrada por lámina, y si dos equipos la cambian queda la más reciente. **Versiones** también la devuelve, y **Quitar todos los cambios** vuelve a mostrar todas las láminas.

El respaldo se oculta igual, desde el 12 de diciembre. R abre la primera de respaldo a la vista, las flechas saltan las ocultas y las demás se numeran R1, R2… El PDF del respaldo de la barra las deja fuera.

## Video en loop

[`video.html`](video.html) muestra las visuales del proyecto (2 min 6 s) en loop, sin que se note el empalme: dos copias del video se turnan. **F** o doble clic pone la pantalla completa, la barra espaciadora pausa y **Esc** vuelve al inicio. El cursor y los botones se esconden a los 1,5 segundos, y la pantalla no se apaga mientras corre.

El video pesa 46 MB y va solo en el sitio publicado, no en la rama de trabajo. `publicar.sh` lo toma de `Documentos/Relevo visuales examen/relevo-visuales-web.mp4` y, si no está, conserva el que ya estaba publicado. Desde el disco, la página avisa que el video está solo en el sitio. El botón **Guardar sin internet** deja el video en el navegador de ese equipo, para verlo sin conexión en la misma página; no crea un archivo. El botón **Descargar** sí lo baja como archivo (en el iPad queda en Archivos). El video llena toda la pantalla, sin barras: en un iPad recorta un poco los costados. En el iPad y el celular se repite con una sola copia y, si se queda parado sin que nadie lo pause, sigue solo. El botón **Con barras / Sin barras** cambia entre ver el video entero, con barras negras, y llenar la pantalla; el equipo lo recuerda. En el iPad, **Pantalla completa** abre el reproductor del iPad, que no muestra la batería ni la X de Safari; ahí un doble toque cambia entre llenar y ver entero.

## Sin internet

[`sw.js`](sw.js) guarda en el navegador el inicio, las láminas, la página del video, el guion, la página de conceptos, las letras, las imágenes y las grabaciones de la app la primera vez que se abre la dirección de internet en un computador. Si después falla la conexión, todo se abre igual en ese navegador. Si la red no contesta en 4 segundos, como pasa con un wifi conectado que no anda, o si el servidor responde con un error, se abre la copia guardada. El video en loop se guarda solo con su botón, porque pesa más. Conviene abrir la dirección una vez el día del examen, antes de empezar, en el computador donde se va a presentar. Si todo falla, están `laminas.html` desde el disco y el PDF.

## Las grabaciones de la app

Hay ocho grabaciones de la app 4.8.2, sacadas de las [capturas de la 4.8.2](../../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md). Están aceleradas a 1,2 veces dentro del mismo archivo, así que se ven igual en cualquier navegador. Cada una parte desde el comienzo cuando aparece. La de Preparar avanza con el guion y se detiene al final, y la de Decidir se detiene en la decisión sin elegir. Las demás se repiten sin fin.

| Lámina | Archivo | Tramo de la grabación original | Duración |
| --- | --- | --- | --- |
| 15 · Preparar | [`videos/app-preparar.mp4`](videos/app-preparar.mp4) | `01-primera-vez`, de 0:33,4 a 1:20,8: las seis preguntas para leer | 41 s |
| 15 · Seguir en el teléfono | [`videos/app-seguir.mp4`](videos/app-seguir.mp4) | `02-cuando-suena`: Inicio cuenta el tiempo, la persona pasa a la pantalla de inicio del teléfono y vuelve | 7 s |
| 15 · Oír la señal | [`videos/app-oir.mp4`](videos/app-oir.mp4) | `04-relevo-activo-y-aviso-sonando`, de 0:26,3 a 0:33,6: la pantalla que suena, sin la cortina de notificaciones | 6 s |
| 15 · Decidir | [`videos/app-decidir.mp4`](videos/app-decidir.mp4) | `02-cuando-suena`, de 0:20,2 a 0:32,4: las preguntas breves y la decisión, sin elegir | 10 s |
| 16 · La primera vez | [`videos/app-primera-vez.mp4`](videos/app-primera-vez.mp4) | `01-primera-vez`, de 0:03 a 0:27,5: la bienvenida, el consentimiento y el permiso | 21 s |
| 16 · Actividades | [`videos/app-actividades.mp4`](videos/app-actividades.mp4) | `06-actividades-y-nueva-actividad`, de 0:05,5 al final | 27 s |
| 16 · Ayuda | [`videos/app-ayuda.mp4`](videos/app-ayuda.mp4) | `07-perfil-y-ayuda`, de 0:13,6 a 0:53,8: cómo funciona Relevo y cómo usar el Tag | 35 s |
| 16 · Ajustes | [`videos/app-ajustes.mp4`](videos/app-ajustes.mp4) | `08-ajustes`, de 0:02,6 al final: sonido, horas sin sonar, avisos, permisos y datos | 31 s |

En Preparar, cuando el guion nombra una pregunta, la lista de la izquierda la marca y la grabación salta a esa pantalla. En el PDF, cada grabación es una captura de la misma versión, y la nota de la lámina 19 dice “Capturas” en vez de “Grabaciones” (clases `no-pdf` y `solo-pdf`).

Las grabaciones se hicieron en el emulador de Android, así que los textos del sistema salen en inglés y el aviso suena en el teléfono, porque el perfil de prueba no tiene Tag (ver las [notas de la grabación](../../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md#lo-que-hay-que-saber)). Las láminas 15, 16 y 19 lo dicen abajo. La pantalla de “Todo listo” en Criterios (lámina 19) sigue siendo de la 4.7.2, la versión de la prueba, porque dice “15 min en Chrome”, el mismo ejemplo del dibujo de la lámina 15.

## Color

Los colores significan lo mismo en toda la presentación, como en el logo: amarillo, el tiempo; celeste, el primer paso, lo que la persona quiere hacer; verde, el lugar, la señal y el Tag, y rosa, la decisión. El teléfono y los datos van en tinta, y lo demás es neutro. El fondo de cada lámina es un *mesh gradient* sutil: manchas de luz suaves sobre el papel, y en la portada, el aporte y “Gracias”, manchas de los colores del logo. Ninguna superficie es de un color plano: cada una es un *mesh*, con un tono más claro arriba a la izquierda y uno más hondo abajo a la derecha, y los puntos y los círculos tienen un brillo arriba a la izquierda. Solo el logo mantiene sus colores planos. Los textos secundarios van en un gris oscuro y ningún texto mide menos de 22 px, salvo las fuentes y las notas al pie, para que se lean bien en un proyector.

## Sombras y tamaño

No hay sombras desde el 13 de diciembre en la noche: con un proyector grande se ven como manchas. Las superficies blancas llevan un borde fino (`--sombra` es ese borde). La letra es un poco más chica que antes y hay más aire: títulos de 60 px, bajadas de 29 px y textos de 25 a 28 px; lo más chico sigue en 20 a 22 px.

## Movimiento

- La lámina nueva aparece sobre la anterior en menos de medio segundo, sin pasar por negro.
- Casi todas las láminas llegan completas y quietas, como en el PDF. Los tres conceptos (lámina 2) y los cuatro momentos de la lámina 18 cambian con la tecla; en Seguir en el teléfono, las barras de Chrome, Mensajes y Chrome crecen una tras otra.
- Desde el 13 de diciembre en la noche, todas las láminas con figuras las arman al llegar, en unos tres segundos, mientras los textos ya están: las líneas y flechas se dibujan (el problema, el marco teórico, la pregunta, la hipótesis, el proceso, los criterios, el sistema), las barras crecen y los puntos se llenan (la encuesta y los resultados). La identidad queda quieta: el logo ya no se anima. Al volver atrás, la lámina aparece completa.
- Las demás láminas llevan la clase `fija` (todas menos las de `MUEVE`, en `laminas.html`): sus `data-p`, `data-e`, `data-ritmo` y `data-figuras` no mueven nada.
- Solo la grabación de Preparar (lámina 18) sigue al guion: salta a cada pregunta cuando se nombra. Esas frases están en `ANCLAS`, dentro de `laminas.html`.
- Nada se atenúa: todo queda a la vista. En la lámina 18, el momento actual lleva un anillo y su nombre en negrita. No hay subrayados ni desenfoques: lo importante va en negrita.
- En el PDF y en el editor todo se ve completo y sin movimiento.
- Si el computador tiene activado “Reducir movimiento”, todo aparece con un fundido simple.

## Cómo rehacer los PDF

La dirección `laminas.html?pdf` pone cada lámina y cada estado en una página de 1920 × 1080, y `laminas.html?pdf=respaldo` hace lo mismo con el respaldo. Chrome las imprime sin ventana. Conviene usar la dirección del archivo (`file://`) y no un servidor local, para que las imágenes alcancen a cargar:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --virtual-time-budget=15000 --print-to-pdf=presentacion-relevo-examen.pdf "file://$PWD/laminas.html?pdf"
```

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --virtual-time-budget=15000 --print-to-pdf=respaldo-para-preguntas.pdf "file://$PWD/laminas.html?pdf=respaldo"
```

Si la carpeta tiene espacios en la ruta, hay que escribirlos como `%20` en la dirección.

En el PDF, el fondo de papel es una imagen JPEG que se arma junto con la página, y los demás *mesh* se simplifican a un degradado. Dibujados por el navegador, los *mesh gradients* hacían un PDF de 26,6 MB; así pesa 6,8 MB.

## Contenido de la carpeta

- `index.html`: el inicio del sitio, con las ocho entradas y el estado en vivo de la presentación.
- `guion.html` y `guion-para-ensayar.pdf`: el guion para estudiar, generado por [`55_guion-para-ensayar`](../55_guion-para-ensayar/).
- `conceptos.html`: todo el proyecto explicado para estudiarlo ([documento 56](../56_todo-el-proyecto-explicado-2026-12.md)).
- `laminas.html`: las láminas, los estilos, el guion (`NOTAS`), las frases que mueven la grabación de Preparar (`ANCLAS`) y el código, en un solo archivo. El mismo archivo es el control (`?control`), el editor (`?editor`), la configuración (`?configuracion`) y el PDF (`?pdf`).
- `video.html`: el video en loop. El video mismo está solo en el sitio publicado.
- `sw.js`: guarda el sitio en el navegador para abrirlo sin internet. Solo funciona en la dirección de internet.
- `servidor-supabase.sql`: las tablas y funciones del servidor que guardan los cambios de texto y las láminas ocultas. No se publica en el sitio.
- `imagenes/`: fotos del Tag, modelos de Relevo Home y Go, planos, el logo, el logo de la Escuela, la pantalla “Todo listo”, el primer cuadro de cada grabación y la captura que la reemplaza en el PDF.
- `videos/`: las ocho grabaciones de la app.
- `fuentes/`: Instrument Sans en cinco pesos, con licencia SIL Open Font License dentro de cada archivo.

## Registro de cambios (disclaimer)

### 2026-12-15 — Las grabaciones de la app reintentan partir

- **Qué cambió:** si el navegador bloquea un video (Safari en ahorro de energía o un avance desde el control), se vuelve a intentar cada segundo y con el primer toque, clic o tecla.
- **Cómo estaba antes:** se intentaba una sola vez al llegar a la lámina.
- **Por qué:** el autor vio las grabaciones quietas antes del examen.

### 2026-12-14 — Problema de diseño y pregunta más legible

- **Qué cambió:** la lámina 14 tiene letra grande (40 y 48 px), sin flecha, y la definición de recuerdo oportuno va en un recuadro de 30 px.
- **Cómo estaba antes:** rótulos chicos, una flecha y la definición en letra pequeña.
- **Por qué:** el autor la encontró chica y rara.

### 2026-12-14 — Vuelve el mapa del estado del arte

- **Qué cambió:** el estado del arte vuelve a ser el mapa que compara las herramientas, con la letra más grande.
- **Cómo estaba antes:** por una hora fue de tres tarjetas.
- **Por qué:** el autor prefirió el mapa.

### 2026-12-14 — Láminas juntas y rediseñadas

- **Qué cambió:** el estado del arte (13) se rediseñó en tres grupos con letra grande y “Lo que falta” destacado; la hipótesis se escribe como una sola frase, con los supuestos explicados como lo que tiene que pasar para que se cumpla; los degradados de color quedaron más suaves. Objetivos y método se juntó con Proceso (el objetivo general y las etapas Entender, Diseñar y Probar y ajustar), y la tabla de decisiones pasó al respaldo con su ejemplo en Criterios. La presentación tiene 30 láminas y el guion unos 13 min 33 s.
- **Cómo estaba antes:** 32 láminas; el estado del arte era un mapa con nombres chicos, la hipótesis iba en columnas Si, entonces y porque, y objetivos y decisiones tenían lámina propia.
- **Por qué:** el autor pidió letra más grande, una hipótesis que se vea bien, menos degradado y juntar láminas que no aportaban por sí solas.

### 2026-12-14 — Con barras o sin barras

- **Qué cambió:** se puede elegir entre ver el video entero con barras negras o llenar la pantalla, y en el iPad la pantalla completa usa el reproductor del iPad.
- **Cómo estaba antes:** solo llenaba la pantalla, y la pantalla completa de Safari dejaba a la vista la batería y una X.
- **Por qué:** el autor quiere las dos opciones y una pantalla completa limpia en el iPad.

### 2026-12-14 — Video en loop en el iPad

- **Qué cambió:** el video llena la pantalla, se puede descargar y en el iPad no se queda parado.
- **Cómo estaba antes:** se veía entero con barras, solo se podía guardar en el navegador y en el iPad las dos copias podían dejarlo detenido.
- **Por qué:** el autor lo quiere a pantalla completa en un iPad de 11 pulgadas.

### 2026-12-14 — El control funciona con la presentación en segundo plano

- **Qué cambió:** se explica que la conexión con el celular usa un reloj en un Worker y un Web Lock.
- **Cómo estaba antes:** con la pestaña de la presentación oculta, Chrome frenaba los relojes. La revisión de “7 s sin noticias” cortaba una conexión sana y, al rato, el celular dejaba de mover la presentación.
- **Por qué:** el autor notó que con la presentación en segundo plano el control se desactivaba.

### 2026-12-14 — El marco teórico explica conceptos

- **Qué cambió:** el PDF oficial se reimprimió con las láminas 7 y 8 nuevas; tiene 38 páginas y pesa 4,2 MB.
- **Cómo estaba antes:** decía 35 páginas y 6,8 MB, cifras de antes del 13 de diciembre en la noche.
- **Por qué:** el autor pidió que el marco teórico hable de conceptos y no de datos.

### 2026-12-13 (noche) — Marco teórico en cuatro láminas, pregunta e hipótesis separadas

- **Qué cambió:** la presentación tiene 32 láminas; los números de lámina de este README siguen el orden nuevo (Cómo funciona Relevo es la 18). “Movimiento” dice que todas las figuras se arman al llegar y que la identidad queda quieta. Se suma “Sombras y tamaño”.
- **Cómo estaba antes:** 29 láminas, Cómo funciona Relevo era la 15 y se movían cinco figuras, entre ellas el logo.
- **Por qué:** el autor dijo que el guion de la lámina 12 se sentía disperso y la lámina abarrotada, pidió explicar bien el marco teórico, volver a las animaciones de líneas y flechas, quitar lo descartado y la animación del logo, explicar los colores y, por el proyector grande, letra un poco más chica, más aire y sin sombras.

### 2026-12-13 (noche) — Solo lámina desde el celular

- **Qué cambió:** **Solo lámina** se guarda en la nube. Los teleprompter abiertos lo siguen y el control del celular suma la fila **Teleprompter**, con **Con texto** y **Solo lámina**. En un celular horizontal angosto, los botones Láminas, Negro y Respaldo quedan sin ícono para caber. Una prueba con un celular, la presentación y dos teleprompter en Chrome, con una nube falsa, midió menos de un segundo entre el toque y el cambio, en los dos sentidos.
- **Cómo estaba antes:** Solo lámina quedaba guardado en cada aparato y no se podía cambiar desde el celular. En un celular horizontal de 667 px, el botón Respaldo se salía de la pantalla.
- **Por qué:** el autor pidió que, al ocultar el texto desde el celular, se oculte en el teleprompter que esté abierto.

### 2026-12-13 (noche) — Editar los textos tapados

- **Qué cambió:** mientras se edita, con E o en el editor, solo los textos reciben el clic, y los textos de un paso que no se ve no reciben nada. Una prueba con Chrome recorrió todas las láminas y estados con E y el editor completo: ningún texto queda tapado. Otra escribió en siete textos de las láminas 2, 15, 18 y 19, y cada clic escribió en el texto elegido.
- **Cómo estaba antes:** en la lámina 2 las tres definiciones están una sobre otra, y las que no se veían quedaban encima de la visible. Al hacer clic en la definición de ocio digital se escribía en la de *phygital*, invisible. En las láminas 15, 18, 19, 26 y el respaldo R10, un dibujo o un panel transparente tapaba textos, que no se podían elegir. En el editor había 71 textos tapados.
- **Por qué:** el autor notó que no podía editar el texto de algunos conceptos de la lámina 2.

### 2026-12-13 (noche) — Control sin guion, Solo lámina y guion natural

- **Qué cambió:** el control del celular ya no muestra el guion: muestra la lámina, la posición, el cronómetro y los botones, con Siguiente más grande, y la lista de láminas dice la parte de cada una. El teleprompter suma **Solo lámina**, que oculta el texto y deja la lámina entera; se guarda en ese aparato. Para que la barra siga en una fila desde 1180 px, el estado se lee entero desde 1600 px (antes 1400) y bajo 1400 px “Tamaño” muestra solo el número. El guion (`NOTAS`) se reescribió sin “arriba”, “abajo” ni “a la izquierda”, con cada parte anunciada y con el problema, la pregunta de diseño, el problema de diseño, la pregunta, la hipótesis y los objetivos tal cual la memoria. Las láminas 5, 11, 12, 13, 25 y R2 se alinearon con la memoria final. `VERSION_PRES` pasa a “2026-12-13 20:00” y el caché sin internet, a `relevo-presentacion-2026-12-13-guion-natural`.
- **Cómo estaba antes:** el celular mostraba el guion bajo la lámina y la lista de láminas traía el comienzo de su guion. El teleprompter mostraba siempre el texto sobre la lámina. El estado se leía entero desde 1400 px. El guion decía dónde mirar y resumía la hipótesis y los objetivos.
- **Por qué:** el autor pidió que el control solo controle la presentación, que el teleprompter pueda ocultar el texto y mostrar solo la lámina, que los textos de la formulación estén tal cual la memoria final y que el guion suene natural y ordenado.

### 2026-12-13 (tarde) — El teleprompter se abre solo desde el inicio

- **Qué cambió:** la presentación ya no muestra el teleprompter. Se quitaron el botón Teleprompter de la barra de controles, la tecla T y su mención en la ayuda de teclas. El teleprompter se abre solo desde la tarjeta del inicio y sigue cambiando la lámina de la presentación. La tecla E ya no nombra el teleprompter, porque abierto desde el inicio nunca la bloqueó. La versión de la página pasa a `2026-12-13 18:00` y la caché del sitio a `relevo-presentacion-2026-12-13-sin-tp`.
- **Cómo estaba antes:** la presentación tenía el botón Teleprompter en la barra, la tecla T lo abría en otra ventana y la ayuda decía “T teleprompter”.
- **Por qué:** el autor pidió que el teleprompter no se vea en la vista de la presentación y que se abra solo cuando él lo abra desde el inicio.

### 2026-12-13 (tarde) — El teleprompter cambia la lámina de la presentación

- **Qué cambió:** al cambiar de lámina en el teleprompter, la presentación también cambia, como con el celular. Funciona abierto con T, en otra pestaña y en otro aparato por internet. Sirven las teclas del presentador y dos flechas nuevas, ‹ y ›, a los costados del texto; en un celular van en la barra. Cada cambio dice a qué presentación va y desde qué lámina se pidió: no mueve otra que esté abierta, y si el celular avanza al mismo tiempo, avanza una sola vez. Si la presentación no contesta en 3,5 segundos, el teleprompter avisa en rosado. Sigue sin contar como celular. La versión de la página pasa a `2026-12-13 16:30` y la caché del sitio a `relevo-presentacion-2026-12-13-tp-mueve`.
- **Cómo estaba antes:** solo el teleprompter abierto con T movía la presentación. Abierto desde el inicio, en otra pestaña o en otro aparato, solo la seguía: sus flechas ↑ y ↓ movían el texto y no había botones para cambiar de lámina.
- **Por qué:** el autor pidió que, si cambia de lámina en el teleprompter, también cambie en la presentación, tal como lo hace el control.

### 2026-12-13 — Guion y Conceptos en el inicio

- **Qué cambió:** el inicio pasa de seis a ocho tarjetas. Suma **Guion** (`guion.html`) y **Conceptos** (`conceptos.html`, la página nueva que explica todo el proyecto). El enlace “Guion para ensayar” sale de la línea de abajo, porque ya tiene su tarjeta. El sitio guarda también la página de conceptos para abrirla sin internet.
- **Cómo estaba antes:** el inicio tenía seis tarjetas y el guion era un enlace chico abajo. No había una página con los conceptos y el marco teórico.
- **Por qué:** el autor pidió el guion en el panel, bien redactado y con cada lámina clara, y una página con todos los conceptos y el marco teórico para aprenderlo todo en un día.

### 2026-12-12 (noche) — El respaldo también se oculta

- **Qué cambió:** las láminas de respaldo también se apagan en Configuración, en una segunda grilla, y en el editor. R abre la primera a la vista, las flechas saltan las ocultas, las demás se numeran R1, R2… en la lámina, la barra, el presentador, el teleprompter y el celular, y el PDF del respaldo las deja fuera. El respaldo pasa de 11 a 10 láminas: sale el modelo paramétrico, y la del uso de IA pasa a ser R10, “El rol del diseño frente a la IA”. La lámina 17 ya no dice que el modelo es paramétrico, y su guion tampoco. El guion dura unos 13 min 48 s. Se generaron de nuevo los dos PDF, `guion.html` y `guion-para-ensayar.pdf`. La versión de la página pasa a `2026-12-12 21:30` y la caché del sitio a `relevo-presentacion-2026-12-12-rol-ia`.
- **Cómo estaba antes:** solo se podían ocultar las 29 láminas de la presentación, y el respaldo tenía 11 láminas, con R10 sobre el modelo paramétrico y R11 sobre lo propio y lo hecho con IA. El guion duraba unos 13 min 54 s.
- **Por qué:** el autor pidió poder desactivar láminas, porque puede que no use las nuevas, sacar lo paramétrico, porque no es un tema que maneje, y profundizar la lámina del rol del diseño frente a la IA.

### 2026-12-12 — Láminas para la comisión

- **Qué cambió:** el respaldo pasa de 9 a 11 láminas: R10, el modelo paramétrico, y R11, lo que hizo el autor y lo que hicieron las herramientas de IA. La lámina 17 dice que el modelo 3D es paramétrico, y la 23, por qué hay conteos y no porcentajes. El guion de esas dos láminas cambió un poco y dura unos 13 min 54 s, y la nota de R3 dice Claude Code. Se generaron de nuevo los dos PDF, `guion.html` y `guion-para-ensayar.pdf`. La versión de la página pasa a `2026-12-12 17:10` y la caché del sitio a `relevo-presentacion-2026-12-12-comision`.
- **Cómo estaba antes:** había 9 láminas de respaldo, y esas dos ideas de las láminas 17 y 23 solo estaban en el guion.
- **Por qué:** el autor preguntó si la presentación estaba pensada para su comisión y pidió, si era válido, alguna lámina adaptada a sus integrantes.

### 2026-12-12 — Teleprompter: la lámina de fondo

- **Qué cambió:** detrás del texto del teleprompter se ve la lámina que se proyecta, entera, con un negro al 85 % encima. **Negro**, con − y +, lo cambia entre 50 y 100 % y se guarda en la nube como los otros ajustes. La portada se ve de fondo sin el negro, y el negro vuelve si se mueve el texto a mano. La sección del teleprompter y la de la nube lo explican. Una revisión independiente no encontró fallas de funcionamiento, pero sí cuatro detalles, y se corrigieron: la barra pasaba a dos filas en 1280 px; en la portada, − y + no mostraban nada; al dejar la portada, la lámina siguiente se veía un instante sin el negro, y la pantalla en negro no se notaba con el negro al 100 %. Ahora, en pantallas de menos de 1400 px, el estado de la barra es solo el punto, y un problema se avisa bajo la barra, sin moverla. Otro aviso dice **Pantalla en negro**.
- **Cómo estaba antes:** la portada era una imagen propia dentro del texto, y desde la lámina 2 había una vista chica de lo proyectado, arriba a la derecha.
- **Por qué:** el autor aclaró que pensaba en toda la lámina detrás del texto, con un negro encima con opacidad, para que el texto se lea.

### 2026-12-12 — Letra ajustable, todo en la nube y algunas animaciones

- **Qué cambió:** al editar las láminas, A− y A+ cambian la letra del texto elegido. El presentador tiene A− y A+ para la letra del guion. Los ajustes del teleprompter se guardan también en la nube. Los cambios llegan en uno o dos segundos a los aparatos abiertos. La página del guion para ensayar muestra el guion cambiado. Cinco láminas más se mueven al llegar (4, 8, 18, 21 y 22). “Teleprompter”, “Cambiar textos” y “Movimiento” lo explican. Una revisión independiente encontró ocho fallas, y se corrigieron: pegar sobre un texto agrandado dejaba el tamaño dentro del texto; la barra del editor no quedaba fija; `?original` dejaba escribir el guion y borraba los cambios del navegador; un texto con el cursor no tomaba el tamaño de otro aparato; apagar “Avanza solo” movía los otros teleprompter; la lista de versiones contaba los ajustes de lectura; lo hecho sin internet tardaba un minuto en subir, y la página del guion juntaba los párrafos.
- **Cómo estaba antes:** la letra de las láminas y la del presentador no se podían cambiar. Los ajustes del teleprompter quedaban solo en ese aparato. Un cambio llegaba a otro aparato abierto recién en su revisión de cada uno o dos minutos. La página del guion no mostraba los cambios, y solo se movían las láminas 2 y 15.
- **Por qué:** el autor pidió poder editar el texto y agrandar o achicar la letra, que todo se guarde en la nube y en todos lados, y alguna que otra animación en la presentación.

### 2026-12-11 — Teleprompter: portada sola, vista chica y ajustes

- **Qué cambió:** en el teleprompter, la lámina 1 muestra solo la portada, lo más grande que cabe. Desde la lámina 2 hay una vista chica de lo que se proyecta, arriba a la derecha. Los ajustes dicen **Tamaño** y **Velocidad**, con su valor, y **Editar guion** cambia el guion de la lámina actual. Con dos presentaciones abiertas, sigue a la que se movió último, y abrir otra sin moverla no se lo quita.
- **Cómo estaba antes:** la lámina 1 mostraba la portada con su guion debajo, no había vista de lo proyectado, el botón de la velocidad decía “Ritmo” y el guion solo se editaba en el presentador o en el editor.
- **Por qué:** el autor pidió que la lámina 1 mostrara solo la portada, poder ajustar el tamaño, la velocidad y el guion, y una vista previa muy pequeña de lo que hay en pantalla en el resto de las láminas.

### 2026-12-11 — Teleprompter

- **Qué cambió:** se suma el teleprompter (tecla T, botón en la barra de controles y tarjeta en el inicio), con su sección. El inicio pasa de cinco a seis tarjetas, y la línea de los enlaces de abajo suma Guion para ensayar, que faltaba.
- **Cómo estaba antes:** el guion se leía en la vista del presentador, en letra de 27 px junto a las láminas, o en el celular.
- **Por qué:** el autor pidió un teleprompter sincronizado con cada lámina, cuya primera lámina fuera la portada tal cual.

### 2026-12-11 — Grabaciones recortadas y guion para ensayar

- **Qué cambió:** las grabaciones de Seguir (7 s), Oír (6 s) y Decidir (10 s) tienen tramos nuevos, y la de Decidir se detiene al final. “Las grabaciones de la app” dice que las láminas 15, 16 y 19 explican el emulador. La carpeta suma `guion.html` y `guion-para-ensayar.pdf`, el [guion para ensayar](../55_guion-para-ensayar-examen-2026-12.md), con un enlace desde el inicio.
- **Cómo estaba antes:** Seguir terminaba en la app Reloj, Oír mostraba la cortina de notificaciones y Decidir partía y terminaba en Inicio y se repetía. Solo la lámina 16 hablaba del emulador.
- **Por qué:** el autor pidió asegurarse de que las grabaciones se vean bien y un guion para aprenderlo y practicarlo; el detalle está en el [documento 53](../53_presentacion-oficial-examen-2026-12.md).

### 2026-12-10 — Revisión crítica completa

- **Qué cambió:** la lámina 2 se llama Tres conceptos, y este README dice “los tres conceptos” y “el concepto siguiente”. Cambiaron los textos de 19 láminas y el guion, para que calcen con la memoria y respondan las prioridades de los profesores guía; el detalle está en el [documento 53](../53_presentacion-oficial-examen-2026-12.md#2026-12-10--revisión-crítica-completa). Los controles no cambiaron. La versión de la página es `2026-12-10 17:35` y la caché del sitio, `relevo-presentacion-2026-12-10-revision`. Los dos PDF se armaron de nuevo: la presentación pesa 6,8 MB.
- **Cómo estaba antes:** la lámina 2 se llamaba Tres palabras, y el PDF pesaba 6,7 MB.
- **Por qué:** el autor pidió revisar la presentación completa y perfeccionarla. El sitio necesita una caché nueva para que los equipos que ya abrieron la presentación reciban los textos nuevos.

### 2026-12-09 — Menos movimiento, textos directos y controles a prueba

- **Qué cambió:** “Movimiento” dice que solo se mueven las láminas 2 y 15. El inicio lleva solo los nombres. Para presentar, primero se abre el presentador (P) y después la pantalla completa (F). La tabla de teclas suma el punto, F5, la grilla y lo que funciona en la ventana del presentador. “Controlar desde el celular” dice qué pasa con la pantalla en negro, que el cronómetro vuelve a cero en la portada y cómo se recupera la conexión. “Sin internet” dice qué pasa si la red no contesta.
- **Cómo estaba antes:** las figuras de casi todas las láminas se movían al llegar, cada tarjeta del inicio tenía una frase y B solo se apagaba con B. El cronómetro del celular podía arrastrar el tiempo de un ensayo, al recargar la presentación el celular avisaba por 25 segundos que había dos abiertas, Esc en pantalla completa sacaba de la pantalla completa y una E sin querer abría la edición.
- **Por qué:** el autor pidió que no todo tuviera animación ni fuera tan descriptivo, y que todo, también los controles, funcionara sin errores el día del examen.

### 2026-12-09 — Se entiende con solo verla y leerla

- **Qué cambió:** “Las grabaciones de la app” dice que la nota de la lámina 16 cambia en el PDF. El PDF pesa 6,7 MB.
- **Cómo estaba antes:** la nota decía “Grabaciones… a 1,2 veces su velocidad” también en el PDF, que solo tiene capturas. El PDF pesaba 6,9 MB.
- **Por qué:** el autor pidió que la comisión entienda todo con solo ver y leer la presentación; el detalle de los cambios está en el [documento 53](../53_presentacion-oficial-examen-2026-12.md).

### 2026-12-09 — Mostrar u ocultar láminas

- **Qué cambió:** se suma la sección “Mostrar u ocultar láminas”. El inicio tiene una quinta tarjeta, Configuración, y la barra de controles un botón con ese nombre. La tabla de teclas aclara que Inicio y Fin van a la primera y la última lámina a la vista.
- **Cómo estaba antes:** todas las láminas salían siempre. Para quitar una había que pedir un cambio en el archivo.
- **Por qué:** el autor pidió poder desactivar o activar láminas específicas en la configuración de la presentación.

### 2026-12-08 — Mesh gradients y textos que se leen

- **Qué cambió:** “Color” explica los *mesh gradients* y el tamaño mínimo de los textos. “Movimiento” dice cómo se marca el momento actual de la lámina 15. “Cómo rehacer los PDF” explica el fondo como imagen. El PDF pesa 6,9 MB.
- **Cómo estaba antes:** “Color” hablaba de degradados suaves, sin tamaños de letra. El PDF pesaba 6,4 MB.
- **Por qué:** el autor pidió láminas que se entiendan fácil, sin texto que abrume, y *mesh gradients* sutiles.

### 2026-12-08 — Solo se mueven las figuras

- **Qué cambió:** “Cómo presentar” y “Movimiento” dicen que lo que se lee llega con la lámina y que solo se mueven las figuras, una tras otra y con calma, en menos de cuatro segundos. Se explican `data-ritmo` y `data-figuras`. El PDF pesa 6,4 MB.
- **Cómo estaba antes:** decían que todo entraba en una cascada breve, que cada parte subía 14 píxeles y que las cifras contaban hasta su valor. El PDF pesaba 6,1 MB.
- **Por qué:** el autor pidió que no todo tuviera animación, que no fueran demasiado rápidas y que la presentación fuera lo más visual posible.

### 2026-12-08 — Todo a la vista en menos de dos segundos

- **Qué cambió:** “Cómo presentar” y “Movimiento” dicen que lo de cada lámina entra solo, en una cascada breve en orden de lectura, y queda completo en menos de dos segundos. `ANCLAS` queda solo para la grabación de Preparar y ya nada se atenúa. “Color” suma el gris oscuro de los textos secundarios. El PDF pesa 6,1 MB.
- **Cómo estaba antes:** lo de cada lámina aparecía cuando el guion lo nombraba, con `ANCLAS` para todas las láminas, y lo anterior se atenuaba en algunas. El PDF pesaba 6,2 MB.
- **Por qué:** el autor pidió que todo apareciera casi a la vez, sin esperas de 5 o 10 segundos, y un diseño más legible.

### 2026-12-08 — Más rápida, sin destacador ni desenfoque, y con color que significa algo

- **Qué cambió:** la sección “Movimiento” dice que lo de cada lámina aparece apenas llega, en medio segundo y sin desenfoque, y que ya no hay subrayados. Se suma la sección “Color”, con lo que significa cada color y los degradados. Criterios pasó a la lámina 19 y la tabla de decisiones a la 20, porque el objeto va ahora después de la app. El PDF pesa 6,2 MB.
- **Cómo estaba antes:** lo de adentro subía, se enfocaba y un subrayado amarillo pasaba bajo la palabra clave. Los colores no tenían un significado fijo. Criterios era la lámina 18 y el PDF pesaba 5,8 MB.
- **Por qué:** el autor pidió que las animaciones partieran antes, sin abusar del desenfoque ni del subrayado amarillo, con degradados sutiles, colores con una asociación real y todo ordenado de forma natural.

### 2026-12-08 — Inicio del sitio, láminas replanteadas y control sin código QR

- **Qué cambió:** la dirección de internet abre un inicio con cuatro entradas: la presentación, el control, el editor y el video en loop. La presentación pasó a `laminas.html` y tiene 29 láminas. Lo de cada lámina aparece cuando el guion lo nombra, con microanimaciones con un fin. El control del celular usa siempre el mismo canal, sin código QR ni tecla T, y avisa si hay dos presentaciones abiertas. Se suman el editor con todas las láminas y su guion, la página del video en loop y el PDF de 35 páginas. Se reescribieron las secciones de este README.
- **Cómo estaba antes:** la presentación estaba en `index.html`, con 28 láminas. Lo de cada lámina entraba cada unos 1,9 segundos, sin relación con el guion. El celular se conectaba escaneando un código QR que aparecía con la tecla T. No había editor aparte ni video en loop en el sitio.
- **Por qué:** el autor pidió una presentación perfectamente planeada en orden, textos, animaciones y microanimaciones, y un sitio con un inicio que reúna el editor, la presentación, el video en loop y el control, sin código QR.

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
