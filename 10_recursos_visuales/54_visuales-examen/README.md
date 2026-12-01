# Visuales para el examen

Un loop de 2 minutos y 6 segundos para una pantalla secundaria o para el fondo del examen. Es gráfica en movimiento con shaders, plana y con poco texto. Está hecho para repetirse durante toda la presentación.

## Cómo se usa

El video y la página que lo reproduce están en la carpeta del autor, en Documentos: `Relevo visuales examen`.

1. Abrir `Relevo visuales.html` en Chrome.
2. Llevar la ventana a la pantalla secundaria y pulsar **F**.
3. Dejarlo andar. El video se repite sin que se note el empalme, el cursor se esconde y la pantalla no se apaga.

También se puede abrir `relevo-visuales.mp4` en QuickTime o en Keynote, en bucle.

## Qué se ve

Son dos vueltas de 63 segundos. La primera es leer, en azul. La segunda es dibujar, en naranja y rosa.

| Momento | Qué se ve | Qué se lee |
| --- | --- | --- |
| La idea | Una nube de pensamiento, de vidrio | “Quiero leer un libro” |
| El flujo | Un video sube, deshace la nube y la frase se esfuma. Se abre un muro de TikTok, Instagram, Shorts y YouTube que corre hasta ser solo líneas de color | |
| Relevo | Las líneas se juntan en un punto y el punto se abre en la marca, plana | El logotipo y el descriptor: “Un recordatorio físico preparado desde el teléfono” |
| Preparar | La app, grabada. Un vidrio recoge cada respuesta y la lleva a la marca, que completa su anillo | “Qué quieres hacer”, “Dónde empieza” y “Cuándo te avisa” |
| Seguir | El teléfono cambia de app y su luz se derrama alrededor. El anillo junta el tiempo | “Sigues en el teléfono” |
| La señal | La onda dobla la pantalla y el color de la actividad la inunda como un líquido | “Relevo suena junto a tu libro” |
| Decidir | Tres cápsulas de vidrio iguales. Una se elige | “¿Quieres seguir viendo reels?”, “¿Empezamos a leer?” y “¿Cambiaste de idea?” |
| El cierre | La frase, con el color adentro, y el logotipo. Se entra por su centro y empieza la otra vuelta | “Relevo te devuelve la agencia” |

La primera vuelta elige empezar y la segunda, cambiar de idea: ninguna pesa más que otra. El logotipo siempre es plano: nunca se dibuja como objeto.

## De dónde sale cada cosa

- **Relevo:** las grabaciones de la app 4.8.2 ([videos y GIF](../../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md)): `01-primera-vez` para leer y `03-crear-un-relevo` para dibujar.
- **TikTok y Shorts:** videos reales de Monterey Bay Aquarium y MBARI, con su interfaz real. Se capturó por separado en sus páginas públicas, con sus cuentas, textos y cifras del 1 de diciembre de 2026. La barra de abajo de TikTok también es una captura.
- **Instagram:** su página pública Explorar, capturada por tramos. El muro de publicaciones personales pide iniciar sesión.
- **YouTube:** una búsqueda y la página de un video, capturadas.
- **El color:** los cielos de las actividades de la app (D-126), algo más intensos.
- **Los textos:** las ideas, las tres preguntas y la frase final salen del pedido del autor. El descriptor es el de la marca (documento 42).

Los videos, las pantallas capturadas y el MP4 no van en el repositorio, por sus derechos y por su peso.

## Cómo se rehace

Hace falta Node, Chrome, ffmpeg y Python con Pillow. [`capturar-clips.js`](capturar-clips.js), [`capturar-interfaces.js`](capturar-interfaces.js) y [`capturar-paginas.js`](capturar-paginas.js) vuelven a capturar el material, y [`recortar-interfaces.py`](recortar-interfaces.py) separa cada interfaz de su video. Las grabaciones de la app se pasan a cuadros en `rel/`. [`gl4.js`](gl4.js) tiene los efectos y [`film4.js`](film4.js), la coreografía. Después:

```bash
node corre.js video relevo-visuales.mp4 --hasta 126 --n 1 --crf 19 --preset medium
```

## Registro de cambios (disclaimer)

### 2026-12-01 — Quinta versión: la idea que se esfuma, texto de contexto y el logo plano

- **Qué cambió:** el loop parte con una nube de pensamiento que el flujo deshace, suma textos breves de contexto, escribe las tres opciones como preguntas y termina en “Relevo te devuelve la agencia”. El logotipo es plano, sin cuerpo ni sombras. El empalme es exacto: entre el último cuadro y el primero hay la misma diferencia que entre dos cuadros seguidos (0,16 de 255). En el video, la compresión la deja en 0,8 de 255, que no se ve.
- **Cómo estaba antes:** casi no había texto, las opciones eran solo íconos, el logo se veía como el objeto y el muro de pantallas saltaba en el empalme.
- **Por qué:** al autor le gustó la cuarta versión y pidió esos cambios. El video se repite durante todo el examen.

### 2026-12-01 — Cuarta versión: efectos, más apps y casi sin palabras

- **Qué cambió:** el loop se cuenta con efectos y pantallas reales de TikTok, Instagram, Shorts, YouTube y la app grabada. Solo quedan la frase de marca y el logotipo.
- **Cómo estaba antes:** la tercera versión se contaba con frases grandes (“Querías leer.”, “Suena en el velador”) y textos de la app.
- **Por qué:** al autor las frases le parecieron vacías y poco naturales. Pidió más efecto, más apps reales, usar las grabaciones de la app y sacar los textos de la app.

### 2026-12-01 — Tercera versión: plana, con pantallas reales

- **Qué cambió:** las visuales son un loop plano con tipografía, pantallas reales y pocas palabras.
- **Cómo estaba antes:** la primera versión era abstracta, con testigos, construcción del logo, vidrio y modo oscuro. La segunda era una escena 3D. Ninguna se publicó.
- **Por qué:** el autor pidió sacar el modo oscuro, los palitos, la construcción del logo y el 3D, usar frases breves y capturas reales de apps, y llegar al minimalismo y la comunicación de Apple (D-197).
