# Visuales para el examen

Un loop de 87 segundos para una pantalla secundaria o para el fondo del examen. Es gráfica en movimiento plana: tipografía, pantallas reales y color. No tiene 3D, ilustraciones ni modo oscuro.

![Cuadros del loop](vista-previa.jpg)

## Cómo se usa

El video y la página que lo reproduce están en la carpeta del autor, en Documentos: `Relevo visuales examen`.

1. Abrir `Relevo visuales.html` en Chrome.
2. Llevar la ventana a la pantalla secundaria y pulsar **F**.
3. Dejarlo andar. El video se repite sin que se note el empalme, el cursor se esconde y la pantalla no se apaga.

También se puede abrir `relevo-visuales.mp4` en QuickTime o en Keynote, en bucle.

## Qué cuenta

Son dos historias con la misma gramática: leer y dibujar. Nadie explica nada: se entiende por lo que pasa.

| Momento | Qué se ve |
| --- | --- |
| Querías leer. | La frase, sola |
| El flujo | Los teléfonos suben y la tapan |
| Quieres leer. | Los teléfonos se van y la frase sigue ahí. Solo cambia el tiempo del verbo |
| Preparar | Cada respuesta en la app completa la frase: “Quieres leer en el velador después de 15 min de TikTok” |
| El punto | El punto final de la frase se vuelve Relevo y su anillo junta el tiempo |
| La señal | Suena ahí. Las ondas doblan la imagen y el color de la actividad llena la pantalla |
| Decidir | “Comencé la actividad”, “La dejé para después” y “Cambié de idea”, con el mismo tamaño |
| La respuesta | “Queda anotado. Gracias por decirlo.” El punto pasa a la historia siguiente |

La segunda historia termina en “La dejé para después”: ninguna respuesta es mejor que otra. El loop cierra con la frase de marca y el logotipo.

## De dónde sale cada cosa

- **Relevo:** capturas de la app 4.8.2 ([pantallas](../../06_desarrollo_y_factibilidad/app-android/capturas/interfaz-4.8.2/README.md)). [`preparar-pantallas.py`](preparar-pantallas.py) les cambia cuatro datos: la app elegida (“Clock” por TikTok o YouTube), el lugar donde suena (“Notificaciones” por Tag), el aviso de Inicio y los íconos del emulador en la barra de estado.
- **Los textos:** las frases grandes se arman con las respuestas de la app (“Leer”, “En el velador”, “15 min”). La decisión, las respuestas y la frase de marca son textuales. Lo nuevo es “Querías”, “Quieres” y “Suena”.
- **TikTok y YouTube:** videos reales de Monterey Bay Aquarium y MBARI, capturados cuadro a cuadro en sus reproductores públicos, sin personas. Los me gusta, comentarios y descripciones son los que tenían el 1 de diciembre de 2026. La barra, los botones y la lista de abajo están redibujados al tamaño del teléfono.
- **Instagram:** pide iniciar sesión, así que no aparece.
- **El color:** los cielos de las actividades de la app (D-126), algo más intensos para que el texto blanco se lea.

Los videos capturados y el MP4 no van en el repositorio, por sus derechos y por su peso.

## Cómo se rehace

Hace falta Node, Chrome, ffmpeg y Python con Pillow. [`capturar-clips.js`](capturar-clips.js) vuelve a capturar los videos en `clips/`. Después:

```bash
node corre.js video relevo-visuales.mp4 --hasta 87.2 --n 1
```

Un cuadro suelto, por ejemplo el del segundo 25:

```bash
node corre.js foto cuadros 1 25
```

## Registro de cambios (disclaimer)

### 2026-12-01 — Tercera versión: plana, con pantallas reales

- **Qué cambió:** las visuales son un loop plano con tipografía, pantallas reales y pocas palabras.
- **Cómo estaba antes:** la primera versión era abstracta, con testigos, construcción del logo, vidrio y modo oscuro. La segunda era una escena 3D. Ninguna se publicó.
- **Por qué:** el autor pidió sacar el modo oscuro, los palitos, la construcción del logo y el 3D, usar frases breves y capturas reales de apps, y llegar al minimalismo y la comunicación de Apple (D-197).
