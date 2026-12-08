#!/usr/bin/env bash
# Publica Repaso Relevo en GitHub Pages, en la rama gh-pages: la página (../52_repaso-relevo.html) como index.html,
# más el manifiesto, el service worker y los íconos de esta carpeta. Desde el 8 de diciembre de 2026 publica también
# la presentación del examen (../53_presentacion-oficial-examen) en presentacion/, con sus letras, imágenes,
# grabaciones y PDF. Desde el mismo día, presentacion/ abre en un inicio (index.html) con la presentación
# (laminas.html), el control, el editor y el video en loop (video.html). El video en loop pesa 46 MB y va solo en el
# sitio: se toma de "Relevo visuales examen" en Documentos (o de RELEVO_LOOP) y, si no está, se conserva el que ya
# estaba publicado. No cambia la rama de trabajo ni los archivos.
# Uso, desde la raíz del repositorio:  bash 10_recursos_visuales/52_repaso-relevo-sitio/publicar.sh
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
cd "$AQUI"
cd "$(git rev-parse --show-toplevel)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
PADRE=""
if git fetch -q origin gh-pages 2>/dev/null; then PADRE="$(git rev-parse FETCH_HEAD)"; fi
export GIT_INDEX_FILE="$TMP/indice"
git read-tree --empty
agregar() { local blob; blob="$(git hash-object -w "$1")"; git update-index --add --cacheinfo "100644,$blob,$2"; }
agregar "$AQUI/../52_repaso-relevo.html" index.html
for f in manifest.webmanifest sw.js icono-180.png icono-192.png icono-512.png icono-maskable-512.png; do agregar "$AQUI/$f" "$f"; done
PRES="$(cd "$AQUI/../53_presentacion-oficial-examen" && pwd)"
for f in "$PRES"/*.html "$PRES"/sw.js "$PRES"/*.pdf "$PRES"/fuentes/* "$PRES"/imagenes/* "$PRES"/videos/*; do
  case "$f" in */relevo-visuales-loop.mp4) continue ;; esac
  agregar "$f" "presentacion/${f#"$PRES"/}"
done
LOOP="presentacion/videos/relevo-visuales-loop.mp4"
FUENTE_LOOP="${RELEVO_LOOP:-$HOME/Documents/Relevo visuales examen/relevo-visuales-web.mp4}"
if [ -f "$FUENTE_LOOP" ]; then agregar "$FUENTE_LOOP" "$LOOP"
elif [ -n "$PADRE" ] && BLOB="$(git rev-parse -q --verify "$PADRE:$LOOP" 2>/dev/null)"; then git update-index --add --cacheinfo "100644,$BLOB,$LOOP"
else echo "Aviso: no encontré el video en loop; el sitio queda sin él." >&2; fi
: > "$TMP/vacio"
agregar "$TMP/vacio" .nojekyll
ARBOL="$(git write-tree)"
if [ -n "$PADRE" ] && [ "$(git rev-parse "$PADRE^{tree}")" = "$ARBOL" ]; then echo "Nada nuevo que publicar."; exit 0; fi
COMMIT="$(git commit-tree "$ARBOL" ${PADRE:+-p "$PADRE"} -m "Publica Repaso Relevo y la presentación del examen ($(date +%F))")"
git push -q origin "$COMMIT:refs/heads/gh-pages"
echo "Publicado en https://joan1542003-byte.github.io/proyecto-titulo/ y en .../proyecto-titulo/presentacion/ (GitHub tarda uno o dos minutos en mostrarlo)."
