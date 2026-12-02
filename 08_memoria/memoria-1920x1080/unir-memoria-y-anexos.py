#!/usr/bin/env python3
"""Une la memoria y los anexos en el PDF que se entrega (2 de diciembre de 2026).

La Escuela pide un solo PDF de 15 MB como máximo. El orden es: la memoria hasta su página «Anexos» (77), los anexos
completos y, al final, la contraportada. Recomprime las fotos y capturas sin tocar el texto, los vectores ni los enlaces,
suma marcadores (capítulos y cada anexo) y enlaza cada mención «Anexo X» de la memoria con la primera página de ese anexo.

Uso:  /usr/bin/python3 unir-memoria-y-anexos.py memoria-con-enlaces.pdf anexos.pdf salida.pdf
Necesita pypdf y Pillow (están en el Python del sistema) y pdftotext (Poppler). La memoria debe traer sus enlaces
(poner-enlaces.py) antes de unirla.
"""
import html, io, os, re, subprocess, sys, tempfile
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from PIL import Image

# Primera página de cada anexo en el PDF de anexos (la del índice de los anexos).
INICIO = {'A': 6, 'B': 29, 'C': 37, 'D': 53, 'E': 58, 'F': 60, 'G': 76, 'H': 92, 'I': 122}
CAPITULOS = [('Portada', 1), ('Agradecimientos', 2), ('Resumen', 3), ('Abstract', 4), ('Índice', 5),
    ('1. Motivación personal', 6), ('2. Introducción', 7), ('3. Antecedentes y estado de la cuestión', 9),
    ('4. Marco teórico por ámbitos', 12), ('5. Planteamiento del problema', 16), ('6. Justificación', 19),
    ('7. Usuario, contexto y hallazgos de entrevistas', 20), ('8. Estado del arte y referentes', 26),
    ('9. Criterios de diseño', 29), ('10. Formulación', 31), ('11. Bajada proyectual: decisiones de diseño', 37),
    ('12. Factibilidad y límites', 53), ('13. Plan de desarrollo y validación', 58), ('14. Conclusiones', 67),
    ('Referencias', 70), ('Índice de tablas y figuras', 74), ('Glosario', 75)]


def comprimir(origen, destino, lado, calidad):
    """Recomprime las imágenes opacas: lado mayor hasta `lado` píxeles y JPEG de `calidad`. Deja las que tienen
    transparencia y los fondos de portada (2480 × 1754)."""
    w = PdfWriter(clone_from=origen)
    hechos = set()
    for page in w.pages:
        for img in page.images:
            ref = img.indirect_reference
            if ref is None or ref.idnum in hechos: continue
            hechos.add(ref.idnum)
            obj = ref.get_object()
            filt = obj.get('/Filter')
            filt = [str(f) for f in (filt if isinstance(filt, list) else [filt])]
            if '/SMask' in obj or '/Mask' in obj: continue
            if '/DCTDecode' not in filt and '/FlateDecode' not in filt: continue
            if '/FlateDecode' in filt and int(obj.get('/BitsPerComponent', 8)) != 8: continue
            pil = img.image
            if pil.mode not in ('RGB', 'L'): continue
            W, H = pil.size
            if max(W, H) > lado and (W, H) != (2480, 1754):
                k = lado / max(W, H)
                pil = pil.resize((max(1, round(W * k)), max(1, round(H * k))), Image.LANCZOS)
            img.replace(pil, quality=calidad, optimize=True)
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    with open(destino, 'wb') as f: w.write(f)


def palabras(pdf, ultima):
    salida = subprocess.run(['pdftotext', '-bbox', '-f', '1', '-l', str(ultima), pdf, '-'], capture_output=True, text=True).stdout
    return re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', salida, re.S)


def unir(memoria, anexos, salida):
    tmp = tempfile.mkdtemp()
    mc, ac = os.path.join(tmp, 'm.pdf'), os.path.join(tmp, 'a.pdf')
    comprimir(memoria, mc, 1600, 80)
    comprimir(anexos, ac, 1300, 80)
    mem, anx = PdfReader(mc), PdfReader(ac)
    nM, nA = len(mem.pages), len(anx.pages)
    w = PdfWriter()
    w.append(mem, pages=(0, nM - 1), import_outline=False)
    w.append(anx, import_outline=False)
    w.append(mem, pages=(nM - 1, nM), import_outline=False)
    dest = {k: nM - 1 + v - 1 for k, v in INICIO.items()}
    for t, p in CAPITULOS: w.add_outline_item(t, p - 1)
    raiz = w.add_outline_item('Anexos', nM - 2)
    nombres = [o.title for o in (anx.outline or []) if not isinstance(o, list)]
    for k in 'ABCDEFGHI':
        w.add_outline_item(next((n for n in nombres if n.startswith(f'Anexo {k}')), f'Anexo {k}'), dest[k], parent=raiz)
    w.add_outline_item('Contraportada', nM - 1 + nA)
    n = 0
    def enlace(i, x0, y0, x1, y1, H, k):
        nonlocal n
        w.add_annotation(i, Link(rect=(x0 - 1, H - y1 - 1, x1 + 1, H - y0 + 1), border=[0, 0, 0], target_page_index=dest[k])); n += 1
    for i, (_, H, cuerpo) in enumerate(palabras(mc, nM - 1)):
        H = float(H)
        ws = [(float(a), float(b), float(c), float(d), html.unescape(t)) for a, b, c, d, t in
              re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', cuerpo)]
        for j, (x0, y0, x1, y1, t) in enumerate(ws):
            base = t.strip('(').lower()
            if base in ('anexo', 'anexos') and j + 1 < len(ws):
                sig = ws[j + 1]; L = sig[4].strip('.,;:)')
                if L in dest and abs(sig[1] - y0) < 3:
                    enlace(i, x0, min(y0, sig[1]), sig[2], max(y1, sig[3]), H, L)
                    if base == 'anexos' and j + 3 < len(ws) and ws[j + 2][4] == 'y':
                        s2 = ws[j + 3]; L2 = s2[4].strip('.,;:)')
                        if L2 in dest: enlace(i, s2[0], s2[1], s2[2], s2[3], H, L2)
        if i == nM - 2:
            for (x0, y0, x1, y1, t) in ws:
                if t in dest and (y1 - y0) > 20: enlace(i, x0, y0, x1, y1, H, t)
    w.add_metadata({k: v for k, v in (PdfReader(memoria).metadata or {}).items()})
    w.add_metadata({'/Title': 'Relevo · Memoria de título y anexos'})
    w.page_mode = '/UseOutlines'
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    with open(salida, 'wb') as f: w.write(f)
    print(f'{salida}: {len(w.pages)} páginas, {os.path.getsize(salida) / 1e6:.1f} MB, {n} enlaces a los anexos')


if __name__ == '__main__':
    unir(*sys.argv[1:4])
