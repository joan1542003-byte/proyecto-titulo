#!/bin/bash
# Miniaturas del guion: una por lámina y una por estado en las láminas que cambian con la tecla. Uso: miniaturas.sh <laminas.html> <datos.json> <carpeta>
L="$1"; DATOS="$2"; OUT="$3"; AQUI="$(cd "$(dirname "$0")" && pwd)"
URL="file://$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$L")"
IDS=$(node -e 'const d=JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")); console.log(d.laminas.flatMap(l=>l.notas.length>1?l.notas.map((_,k)=>l.id+"."+k):[l.id]).join(" "))' "$DATOS")
rm -rf "$OUT/png" && mkdir -p "$OUT/png" && node "$AQUI/foto.js" "$URL" "$OUT/png" 0.25 $IDS
python3 - "$DATOS" "$OUT" <<'PY'
import json, sys, os
from PIL import Image
d = json.load(open(sys.argv[1])); out = sys.argv[2]
for l in d["laminas"]:
    for k in range(len(l["notas"])):
        src = f'{out}/png/{l["id"]}.{k}.png' if len(l["notas"]) > 1 else f'{out}/png/{l["id"]}.png'
        dst = f'{out}/{l["n"]:02d}-{l["id"]}' + (f'-{k}' if len(l["notas"]) > 1 else '') + '.jpg'
        Image.open(src).convert("RGB").save(dst, quality=84, optimize=True, progressive=True)
print(len([f for f in os.listdir(out) if f.endswith(".jpg")]), "miniaturas")
PY
