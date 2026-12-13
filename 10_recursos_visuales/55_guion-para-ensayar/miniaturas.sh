#!/bin/bash
# Miniaturas del guion: una por lámina, una por estado en las láminas que cambian con la tecla y una por lámina de
# respaldo. Uso: miniaturas.sh <laminas.html> <datos.json> <carpeta>
L="$1"; DATOS="$2"; OUT="$3"; AQUI="$(cd "$(dirname "$0")" && pwd)"
URL="file://$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$L")"
IDS=$(node -e 'const d=JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")); console.log(d.laminas.flatMap(l=>l.notas.length>1?l.notas.map((_,k)=>l.id+"."+k):[l.id]).concat((d.respaldo||[]).map(r=>r.id)).join(" "))' "$DATOS")
rm -rf "$OUT/png" && mkdir -p "$OUT/png" && node "$AQUI/foto.js" "$URL" "$OUT/png" 0.3 $IDS
python3 - "$DATOS" "$OUT" <<'PY'
import json, sys, os
from PIL import Image
d = json.load(open(sys.argv[1])); out = sys.argv[2]
for l in d["laminas"]:
    for k in range(len(l["notas"])):
        src = f'{out}/png/{l["id"]}.{k}.png' if len(l["notas"]) > 1 else f'{out}/png/{l["id"]}.png'
        dst = f'{out}/{l["n"]:02d}-{l["id"]}' + (f'-{k}' if len(l["notas"]) > 1 else '') + '.jpg'
        Image.open(src).convert("RGB").save(dst, quality=82, optimize=True, progressive=True)
for r in d.get("respaldo", []):
    Image.open(f'{out}/png/{r["id"]}.png').convert("RGB").save(f'{out}/R{r["r"]:02d}-{r["id"]}.jpg', quality=82, optimize=True, progressive=True)
print(len([f for f in os.listdir(out) if f.endswith(".jpg")]), "miniaturas")
PY
