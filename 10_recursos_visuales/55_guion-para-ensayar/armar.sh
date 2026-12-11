#!/usr/bin/env bash
# Vuelve a generar el guion para ensayar (guion.html y guion-para-ensayar.pdf, en la carpeta de la presentación) desde el
# guion de laminas.html. Necesita Google Chrome, Node 22 o más nuevo y Python 3 con Pillow.
# Uso, desde cualquier carpeta:  bash 10_recursos_visuales/55_guion-para-ensayar/armar.sh
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
PRES="$(cd "$AQUI/../53_presentacion-oficial-examen" && pwd)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
node "$AQUI/datos.js" "$PRES/laminas.html" > "$TMP/datos.json"
python3 "$AQUI/claves.py" "$TMP/datos.json" "$TMP/claves.json"
python3 "$AQUI/general.py" "$TMP/datos.json" "$TMP/claves.json"
mkdir -p "$TMP/mini" && bash "$AQUI/miniaturas.sh" "$PRES/laminas.html" "$TMP/datos.json" "$TMP/mini"
node "$AQUI/armar.js" "$TMP/datos.json" "$TMP/claves.json" "$PRES/guion.html" "$TMP/mini"
URL="file://$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$PRES/guion.html")"
"$CHROME" --user-data-dir="$TMP/perfil" --host-resolver-rules="MAP * ~NOTFOUND, EXCLUDE localhost" --headless=new --no-pdf-header-footer \
  --virtual-time-budget=8000 --print-to-pdf="$PRES/guion-para-ensayar.pdf" "$URL?imprimir" >/dev/null 2>&1
echo "Listo: $PRES/guion.html y guion-para-ensayar.pdf"
