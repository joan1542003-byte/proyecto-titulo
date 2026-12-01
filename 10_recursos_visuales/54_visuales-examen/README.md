# Visuales para el examen

Un loop de 1 minuto y 48 segundos para una pantalla secundaria o para el fondo del examen. Es gráfica en movimiento con shaders, plana y casi sin palabras.

## Cómo se usa

El video y la página que lo reproduce están en la carpeta del autor, en Documentos: `Relevo visuales examen`.

1. Abrir `Relevo visuales.html` en Chrome.
2. Llevar la ventana a la pantalla secundaria y pulsar **F**.
3. Dejarlo andar. El video se repite sin que se note el empalme, el cursor se esconde y la pantalla no se apaga.

También se puede abrir `relevo-visuales.mp4` en QuickTime o en Keynote, en bucle.

## Qué se ve

Son dos vueltas de 54 segundos. La primera es leer, en azul. La segunda es dibujar, en naranja y rosa. Nadie explica nada: se entiende por lo que pasa.

| Momento | Qué se ve |
| --- | --- |
| El flujo | Una pantalla se vuelve un muro de TikTok, Instagram, Shorts y YouTube que corre cada vez más rápido, hasta ser solo líneas de color |
| El punto | Las líneas se juntan en una, la línea en un punto y el punto es Relevo |
| Preparar | La app, grabada. Un vidrio líquido recoge cada respuesta y la lleva al objeto, que completa su anillo |
| Seguir | El teléfono cambia de app y su luz se derrama alrededor. El anillo junta el tiempo |
| La señal | El objeto suena: la onda dobla la pantalla y el color de la actividad la inunda como un líquido |
| Decidir | Tres caminos de vidrio, del mismo tamaño. Uno se elige |
| La marca | La frase de marca, con el color adentro, y el logotipo. Se entra por su centro y vuelve el flujo |

El único texto es el de las pantallas, la frase de marca y el logotipo.

## De dónde sale cada cosa

- **Relevo:** las grabaciones de la app 4.8.2 ([videos y GIF](../../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md)): `01-primera-vez` para leer y `03-crear-un-relevo` para dibujar.
- **TikTok y Shorts:** videos reales de Monterey Bay Aquarium y MBARI, con su interfaz real. Se capturó por separado en sus páginas públicas, con sus cuentas, textos y cifras del 1 de diciembre de 2026. La barra de abajo de TikTok también es una captura.
- **Instagram:** su página pública Explorar, capturada por tramos. El muro de publicaciones personales pide iniciar sesión.
- **YouTube:** una búsqueda y la página de un video, capturadas.
- **El color:** los cielos de las actividades de la app (D-126), algo más intensos.
- **Los tres íconos de la decisión:** los de la app, de Lucide.

Los videos, las pantallas capturadas y el MP4 no van en el repositorio, por sus derechos y por su peso.

## Cómo se rehace

Hace falta Node, Chrome, ffmpeg y Python con Pillow. [`capturar-clips.js`](capturar-clips.js), [`capturar-interfaces.js`](capturar-interfaces.js) y [`capturar-paginas.js`](capturar-paginas.js) vuelven a capturar el material, y [`recortar-interfaces.py`](recortar-interfaces.py) separa cada interfaz de su video. Las grabaciones de la app se pasan a cuadros en `rel/`. [`gl3.js`](gl3.js) tiene los efectos y [`film3.js`](film3.js), la coreografía. Después:

```bash
node corre.js video relevo-visuales.mp4 --hasta 108 --n 1 --crf 18 --preset medium
```

## Registro de cambios (disclaimer)

### 2026-12-01 — Cuarta versión: efectos, más apps y casi sin palabras

- **Qué cambió:** el loop se cuenta con efectos y pantallas reales de TikTok, Instagram, Shorts, YouTube y la app grabada. Solo quedan la frase de marca y el logotipo.
- **Cómo estaba antes:** la tercera versión se contaba con frases grandes (“Querías leer.”, “Suena en el velador”) y textos de la app.
- **Por qué:** al autor las frases le parecieron vacías y poco naturales. Pidió más efecto, más apps reales, usar las grabaciones de la app y sacar los textos de la app.

### 2026-12-01 — Tercera versión: plana, con pantallas reales

- **Qué cambió:** las visuales son un loop plano con tipografía, pantallas reales y pocas palabras.
- **Cómo estaba antes:** la primera versión era abstracta, con testigos, construcción del logo, vidrio y modo oscuro. La segunda era una escena 3D. Ninguna se publicó.
- **Por qué:** el autor pidió sacar el modo oscuro, los palitos, la construcción del logo y el 3D, usar frases breves y capturas reales de apps, y llegar al minimalismo y la comunicación de Apple (D-197).
