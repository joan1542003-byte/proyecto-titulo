#!/usr/bin/env python3
"""Pone los enlaces en un PDF de la memoria exportado desde Affinity (1 de diciembre de 2026).

Affinity no importa los hipervínculos de un IDML: conserva su texto y pierde su destino. Esta herramienta los vuelve a
poner en el PDF ya exportado, aunque el texto se haya corregido en Affinity: busca en cada página las direcciones, las
citas y las filas de los índices, y agrega un enlace encima de cada una. No cambia nada de lo que se ve: agrega los
enlaces al final del archivo y deja intacto todo lo demás (una actualización incremental del PDF).

  - Una dirección lleva a su página web.
  - Una cita (Lukoff et al., 2018) lleva a la fuente de su referencia. Si la obra no tiene dirección, como un libro, lleva
    a su entrada en Referencias.
  - Cada fila de los índices lleva a su página.

Uso:   python3 poner-enlaces.py memoria.pdf            → escribe «memoria con enlaces.pdf» al lado
       python3 poner-enlaces.py --crear-datos borrador.md   → vuelve a escribir enlaces.json desde las referencias
       python3 poner-enlaces.py --limpiar memoria.pdf       → quita de ese PDF los enlaces que no tienen texto debajo
Necesita pdftotext (Poppler). Lee enlaces.json, en la misma carpeta que este archivo.
"""
import html
import json
import os
import re
import subprocess
import sys
import zlib

AQUI = os.path.dirname(os.path.abspath(__file__))


# ------------------------------------------------------------------ Datos: referencias y sus destinos

def crear_datos(md):
    t = open(md, encoding='utf-8').read()
    ref = t[t.index('\n# Referencias'):t.index('\n# Índice de tablas y figuras')]
    datos = []
    for l in ref.split('\n'):
        m = re.match(r'^(.*?)\.? \((s\. f\.(?:-[a-z])?|\d{4}[a-z]?)(?:,[^)]*)?\)\. ', l)
        if not m:
            continue
        ap = [a.strip() for a in re.findall(r'(?:^|, | y |… )([^,…]+?), (?:[A-ZÁÉÍÓÚÑ]\.(?:[ -](?=[A-ZÁÉÍÓÚÑ]\.))?)+', m.group(1) + '.')]
        nombre = m.group(1) if not ap else ap[0] if len(ap) == 1 else f'{ap[0]} y {ap[1]}' if len(ap) == 2 else f'{ap[0]} et al.'
        orig = re.search(r'\(Obra original publicada en (\d{4})\)', l)
        url = re.search(r'https?://\S+$', l)
        datos.append({'nombre': nombre, 'anio': f'{orig.group(1)}/{m.group(2)}' if orig else m.group(2),
                      'url': url.group(0) if url else None, 'inicio': re.sub(r'[*_]', '', l[:m.end()]).strip()})
    json.dump(datos, open(os.path.join(AQUI, 'enlaces.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'enlaces.json: {len(datos)} referencias, {sum(1 for d in datos if d["url"])} con dirección')


# ------------------------------------------------------------------ PDF: lo justo para leer y agregar

class Nombre(bytes):
    pass


class Num(bytes):
    pass


class Crudo(bytes):
    """Una cadena o una palabra clave, tal como estaba escrita."""


class Ref(tuple):
    pass


BLANCO = b'\x00\t\n\x0c\r '
DELIM = b'()<>[]{}/%'


def leer(d, i):
    """Lee un objeto desde la posición i. Devuelve (objeto, posición siguiente)."""
    while True:
        while i < len(d) and d[i:i + 1] in (b'\x00', b'\t', b'\n', b'\x0c', b'\r', b' '):
            i += 1
        if d[i:i + 1] == b'%':
            while i < len(d) and d[i:i + 1] not in (b'\r', b'\n'):
                i += 1
            continue
        break
    c = d[i:i + 1]
    if d[i:i + 2] == b'<<':
        i += 2
        o = {}
        while True:
            k, j = leer(d, i)
            if k is FIN_DIC:
                return o, j
            v, i = leer(d, j)
            o[bytes(k)] = v
    if d[i:i + 2] == b'>>':
        return FIN_DIC, i + 2
    if c == b'[':
        i += 1
        o = []
        while True:
            v, i = leer(d, i)
            if v is FIN_LISTA:
                return o, i
            o.append(v)
    if c == b']':
        return FIN_LISTA, i + 1
    if c == b'/':
        j = i + 1
        while j < len(d) and d[j] not in BLANCO and d[j] not in DELIM:
            j += 1
        return Nombre(d[i:j]), j
    if c == b'(':
        n, j = 1, i + 1
        while n:
            ch = d[j:j + 1]
            if ch == b'\\':
                j += 2
                continue
            n += (ch == b'(') - (ch == b')')
            j += 1
        return Crudo(d[i:j]), j
    if c == b'<':
        j = d.index(b'>', i) + 1
        return Crudo(d[i:j]), j
    j = i
    while j < len(d) and d[j] not in BLANCO and d[j] not in DELIM:
        j += 1
    tok = d[i:j]
    if re.fullmatch(rb'[+-]?(\d+\.?\d*|\.\d+)', tok):
        m = re.compile(rb'[\x00\t\n\x0c\r ]+(\d+)[\x00\t\n\x0c\r ]+R(?![^\x00\t\n\x0c\r ()<>\[\]{}/%])').match(d, j)
        if m and tok.isdigit():
            return Ref((int(tok), int(m.group(1)))), m.end()
        return Num(tok), j
    if not tok:
        raise ValueError(f'PDF: no se pudo leer en {i}: {d[i:i + 20]!r}')
    return Crudo(tok), j


FIN_DIC, FIN_LISTA = object(), object()


def escribir(o):
    if isinstance(o, dict):
        return b'<<' + b''.join(k + b' ' + escribir(v) for k, v in o.items()) + b'>>'
    if isinstance(o, list):
        return b'[' + b' '.join(escribir(v) for v in o) + b']'
    if isinstance(o, Ref):
        return b'%d %d R' % o
    return bytes(o)


class Pdf:
    def __init__(self, d):
        self.d = d
        self.x, self.flujos = {}, {}
        ini = int(re.search(rb'startxref\s+(\d+)\s+%%EOF\s*$', d[-1200:]).group(1))
        self.ultimo_xref, self.trailer, vistos, pend = ini, None, set(), [ini]
        self.clasico = d[ini:ini + 4] == b'xref'
        while pend:
            off = pend.pop(0)
            if off in vistos:
                continue
            vistos.add(off)
            tr = self.tabla(off) if d[off:off + 4] == b'xref' else self.flujo_xref(off)
            if self.trailer is None:
                self.trailer = tr
            for k in (b'/XRefStm', b'/Prev'):
                if k in tr:
                    pend.append(int(tr[k]))

    def tabla(self, off):
        i = off + 4
        while True:
            m = re.compile(rb'\s*(\d+) (\d+)\s*?\r?\n?').match(self.d, i)
            if not m:
                break
            n0, k, i = int(m.group(1)), int(m.group(2)), m.end()
            for j in range(k):
                e = self.d[i + 20 * j:i + 20 * j + 20]
                if e[17:18] == b'n':
                    self.x.setdefault(n0 + j, (1, int(e[:10]), int(e[11:16])))
                else:
                    self.x.setdefault(n0 + j, (0, 0, 0))
            i += 20 * k
        i = self.d.index(b'trailer', i) + 7
        return leer(self.d, i)[0]

    def datos_flujo(self, dic, i):
        i = self.d.index(b'stream', i) + 6
        i += 2 if self.d[i:i + 2] == b'\r\n' else 1
        largo = dic[b'/Length']
        n = int(self.objeto(largo[0])[0]) if isinstance(largo, Ref) else int(largo)
        s = self.d[i:i + n]
        f = dic.get(b'/Filter')
        if isinstance(f, list):
            f = f[0] if f else None
        if f == b'/FlateDecode':
            s = zlib.decompressobj().decompress(s)
            p = dic.get(b'/DecodeParms')
            if isinstance(p, list):
                p = p[0] if p else None
            if isinstance(p, dict) and int(p.get(b'/Predictor', b'1')) >= 10:
                c = int(p.get(b'/Columns', b'1'))
                out, prev = b'', bytes(c)
                for k in range(0, len(s) - c, c + 1):
                    t, fila = s[k], bytearray(s[k + 1:k + 1 + c])
                    for q in range(c):
                        a = fila[q - 1] if q else 0
                        b = prev[q]
                        cc = prev[q - 1] if q else 0
                        if t == 1:
                            fila[q] = (fila[q] + a) & 255
                        elif t == 2:
                            fila[q] = (fila[q] + b) & 255
                        elif t == 3:
                            fila[q] = (fila[q] + (a + b) // 2) & 255
                        elif t == 4:
                            e = a + b - cc
                            pa, pb, pc = abs(e - a), abs(e - b), abs(e - cc)
                            fila[q] = (fila[q] + (a if pa <= pb and pa <= pc else b if pb <= pc else cc)) & 255
                    prev = bytes(fila)
                    out += prev
                s = out
        elif f is not None:
            raise ValueError(f'PDF: filtro no previsto {f!r}')
        return s

    def flujo_xref(self, off):
        m = re.compile(rb'\s*\d+\s+\d+\s+obj').match(self.d, off)
        dic, i = leer(self.d, m.end())
        s = self.datos_flujo(dic, i)
        w = [int(v) for v in dic[b'/W']]
        idx = [int(v) for v in dic.get(b'/Index', [b'0', dic[b'/Size']])]
        p = 0
        for a, k in zip(idx[::2], idx[1::2]):
            for j in range(k):
                v = []
                for q, n in enumerate(w):
                    v.append(int.from_bytes(s[p:p + n], 'big') if n else (1 if q == 0 else 0))
                    p += n
                self.x.setdefault(a + j, tuple(v))
        return dic

    def objeto(self, n):
        """El objeto número n: (valor, generación)."""
        t, a, b = self.x[n]
        if t == 1:
            m = re.compile(rb'\s*\d+\s+\d+\s+obj').match(self.d, a)
            return leer(self.d, m.end())[0], b
        if t == 2:
            if a not in self.flujos:
                off = self.x[a][1]
                m = re.compile(rb'\s*\d+\s+\d+\s+obj').match(self.d, off)
                dic, i = leer(self.d, m.end())
                s = self.datos_flujo(dic, i)
                cab = [int(v) for v in s[:int(dic[b'/First'])].split()]
                self.flujos[a] = (s, int(dic[b'/First']), dict(zip(cab[::2], cab[1::2])))
            s, first, pos = self.flujos[a]
            return leer(s, first + pos[n])[0], 0
        raise ValueError(f'PDF: el objeto {n} no existe')

    def valor(self, o):
        return self.objeto(o[0])[0] if isinstance(o, Ref) else o

    def paginas(self):
        out = []

        def baja(ref, caja):
            o = self.valor(ref)
            caja = o.get(b'/MediaBox', caja)
            if o.get(b'/Type') == b'/Pages' or b'/Kids' in o:
                for k in self.valor(o[b'/Kids']):
                    baja(k, caja)
            else:
                out.append((ref[0], o, [float(v) for v in self.valor(caja)]))
        baja(self.valor(self.trailer[b'/Root'])[b'/Pages'], None)
        return out

    def agregar(self, nuevos):
        """Actualización incremental: { número: cuerpo }. Devuelve el PDF completo."""
        out = bytearray(self.d)
        if not out.endswith(b'\n'):
            out += b'\n'
        pos = {}
        for n, cuerpo in sorted(nuevos.items()):
            pos[n] = len(out)
            out += b'%d 0 obj\n' % n + cuerpo + b'\nendobj\n'
        size = max(int(self.trailer[b'/Size']), max(nuevos) + 1)
        base = {k: self.trailer[k] for k in (b'/Root', b'/Info', b'/ID') if k in self.trailer}
        ini = len(out)
        grupos = []
        for n in sorted(pos):
            if grupos and grupos[-1][-1] == n - 1:
                grupos[-1].append(n)
            else:
                grupos.append([n])
        if self.clasico:
            out += b'xref\n'
            for g in grupos:
                out += b'%d %d\n' % (g[0], len(g)) + b''.join(b'%010d 00000 n \n' % pos[n] for n in g)
            out += b'trailer\n' + escribir({**base, b'/Size': Num(b'%d' % size), b'/Prev': Num(b'%d' % self.ultimo_xref)})
        else:
            n = size
            pos[n] = ini
            if grupos[-1][-1] == n - 1:
                grupos[-1].append(n)
            else:
                grupos.append([n])
            filas = b''.join(b'\x01' + pos[q].to_bytes(5, 'big') + b'\x00\x00' for g in grupos for q in g)
            z = zlib.compress(filas, 9)
            dic = {b'/Type': Nombre(b'/XRef'), b'/W': [Num(b'1'), Num(b'5'), Num(b'2')], b'/Index': [Num(b'%d' % v) for g in grupos for v in (g[0], len(g))],
                   b'/Size': Num(b'%d' % (n + 1)), b'/Prev': Num(b'%d' % self.ultimo_xref), b'/Filter': Nombre(b'/FlateDecode'), b'/Length': Num(b'%d' % len(z)), **base}
            out += b'%d 0 obj\n' % n + escribir(dic) + b'\nstream\n' + z + b'\nendstream\nendobj'
        out += b'\nstartxref\n%d\n%%%%EOF\n' % ini
        return bytes(out)


# ------------------------------------------------------------------ Texto: palabras con su lugar

def palabras(pdf):
    x = subprocess.run(['pdftotext', '-bbox-layout', pdf, '-'], capture_output=True, check=True).stdout.decode('utf-8')
    pags = []
    for ancho, p in re.findall(r'<page width="([\d.]+)"[^>]*>(.*?)</page>', x, re.S):
        lineas = []
        for l in re.findall(r'<line[^>]*>(.*?)</line>', p, re.S):
            ws = [(float(a), float(b), float(c), float(e), html.unescape(t)) for a, b, c, e, t in
                  re.findall(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>', l, re.S)]
            if ws:
                lineas.append(ws)
        pags.append([(*w, li) for li, ws in enumerate(por_columnas(lineas, float(ancho))) for w in ws])
    return pags


def por_columnas(lineas, ancho):
    """Las líneas en el orden en que se leen, columna por columna.

    En el PDF de Affinity cada línea es un bloque aparte y Poppler las devuelve fila por fila, de una columna a la otra:
    una cita que sigue en la línea de abajo quedaría cortada. Cada línea se une a la que tiene justo debajo en su misma
    columna, y las cadenas se ordenan por columna y por altura."""
    cajas = [(min(w[0] for w in ws), min(w[1] for w in ws), max(w[2] for w in ws), max(w[3] for w in ws)) for ws in lineas]
    pares = []
    for i, (x0, y0, x1, y1) in enumerate(cajas):
        for j, (a0, b0, a1, b1) in enumerate(cajas):
            salto = (b0 + b1) / 2 - (y0 + y1) / 2
            comun = min(x1, a1) - max(x0, a0)
            if i != j and (y1 - y0) * 0.6 < salto < (y1 - y0) * 1.9 and comun > 0.4 * min(x1 - x0, a1 - a0):
                pares.append((abs(a0 - x0) > 60, salto, i, j))
    sig, previa = {}, {}
    for _, _, i, j in sorted(pares):
        if i not in sig and j not in previa:
            sig[i], previa[j] = j, i
    cadenas = []
    for i in range(len(lineas)):
        if i not in previa:
            cad, k = [], i
            while k is not None:
                cad.append(k)
                k = sig.get(k)
            cadenas.append(cad)
    cadenas.sort(key=lambda cad: (int((cajas[cad[0]][0] + 20) / (ancho / 3)), cajas[cad[0]][1]))
    return [lineas[k] for cad in cadenas for k in cad]


def rectangulos(ws, i, j):
    """Un rectángulo por línea para las palabras i..j (inclusive)."""
    out, act = [], None
    for w in ws[i:j + 1]:
        if act and w[5] == act[4]:
            act[2], act[1], act[3] = max(act[2], w[2]), min(act[1], w[1]), max(act[3], w[3])
        else:
            act = [w[0], w[1], w[2], w[3], w[5]]
            out.append(act)
    return [r[:4] for r in out]


def main(entrada):
    datos = json.load(open(os.path.join(AQUI, 'enlaces.json'), encoding='utf-8'))
    urls = sorted({d['url'] for d in datos if d['url']}, key=len, reverse=True)
    nombres = {}
    for d in datos:
        nombres.setdefault(d['nombre'], {})[d['anio']] = d
    citas = []
    for nombre, anios in nombres.items():
        a = '|'.join(re.escape(y) for y in sorted(anios, key=len, reverse=True))
        ini = nombre[0]
        pre = r'(?<!\w)(?:[A-ZÁÉÍÓÚÑ]\.(?:[ -]?[A-ZÁÉÍÓÚÑ]\.)* )?'
        citas.append((anios, re.compile(f'{pre}[{ini.upper()}{ini.lower()}]{re.escape(nombre[1:]).replace(chr(92) + "-", chr(92) + "- ?")}(?:,? \\(|, )((?:{a})(?:, (?:{a}))*)(?![\\d/a-z-])')))
    d = open(entrada, 'rb').read()
    pdf = Pdf(d)
    pags = pdf.paginas()
    textos = palabras(entrada)
    if len(textos) != len(pags):
        raise SystemExit('El texto y las páginas no coinciden.')
    # Dónde está cada referencia (página y alto), para las obras sin dirección.
    lugar = {}
    for p, ws in enumerate(textos):
        linea = {}
        for w in ws:
            linea.setdefault(w[5], []).append(w)
        for ws2 in linea.values():
            t = re.sub(r'\s+', ' ', ' '.join(w[4] for w in ws2)).replace(' ', ' ')
            for r in datos:
                if r['inicio'] not in lugar and t.startswith(r['inicio'][:28]):
                    lugar[r['inicio']] = (p, ws2[0][1])
    nuevos, sig = {}, int(pdf.trailer[b'/Size'])
    if not pdf.clasico:
        sig += 0
    cuenta = {'direcciones': 0, 'citas': 0, 'índices': 0}
    for p, ((n, dic, caja), ws) in enumerate(zip(pags, textos)):
        if not ws:
            continue
        enlaces, tomadas = [], set()
        # 1. Direcciones: pueden ocupar varias líneas.
        i = 0
        while i < len(ws):
            m = re.search(r'https?://', ws[i][4])
            if not m:
                i += 1
                continue
            acum, j, mejor = ws[i][4][m.start():], i, None
            while True:
                limpio = acum.replace('​', '')
                for u in urls:
                    if limpio.rstrip('.,;)') == u or limpio == u:
                        mejor = (j, u)
                        break
                if not any(u.startswith(limpio) for u in urls) or j + 1 >= len(ws):
                    break
                j += 1
                acum += ws[j][4]
            if not mejor:      # una dirección que no está en las referencias: la palabra sola
                sola = re.match(r'https?://[^\s«»“”]+', ws[i][4][m.start():])
                fin = i if sola or i + 1 >= len(ws) else i + 1
                u = (sola.group(0) if sola else ws[i][4][m.start():] + (ws[fin][4] if fin > i else '')).rstrip('.,;)')
                mejor = (fin, u)
            enlaces.append((rectangulos(ws, i, mejor[0]), mejor[1]))
            cuenta['direcciones'] += 1
            tomadas.update(range(i, mejor[0] + 1))
            i = mejor[0] + 1
        # 2. Citas.
        s, pos = '', []
        for k, w in enumerate(ws):
            s += w[4].replace(' ', ' ') + ' '
            pos += [k] * (len(w[4]) + 1)
        for anios, rx in citas:
            for m in rx.finditer(s):
                lista, q = m.group(1).split(', '), m.start(1)
                for k, a in enumerate(lista):
                    ini = m.start() if k == 0 else q
                    fin = q + len(a) - 1
                    q = fin + 3
                    r = anios[a]
                    destino = r['url'] or lugar.get(r['inicio'])
                    if destino and not (set(range(pos[ini], pos[fin] + 1)) & tomadas):
                        enlaces.append((rectangulos(ws, pos[ini], pos[fin]), destino))
                        cuenta['citas'] += 1
        # 3. Índices: cada fila lleva a su página.
        arriba = ' '.join(w[4] for w in sorted([w for w in ws if w[3] < caja[3] * 0.06], key=lambda w: w[0]))
        if re.search(r'Índice(?: de tablas y figuras)?$', arriba):
            etiquetas = [v for v in ws if v[4] in ('Tabla', 'Figura')]
            # El número de «Figura 7» es parte de la etiqueta, no la página: no se enlaza.
            nums = [w for w in ws if w[4].isdigit() and 0 < int(w[4]) <= len(pags) and w[1] > caja[3] * 0.07 and w[3] < caja[3] * 0.95
                    and not any(0 <= w[0] - v[2] < 30 and abs(v[1] - w[1]) < 3 for v in etiquetas)]
            col = {}
            for w in nums:
                col.setdefault(round(w[2] / 12), []).append(w)
            for w in [w for g in col.values() if len(g) >= 4 for w in g]:
                fila = [v for v in ws if abs((v[1] + v[3]) / 2 - (w[1] + w[3]) / 2) < (w[3] - w[1]) * 0.75 and v[2] <= w[2]]
                tope = max([v[2] for v in fila if v in nums and v[2] < w[0] - 60 and round(v[2] / 12) in {c for c, g in col.items() if len(g) >= 4}], default=0)
                fila = [v for v in fila if v[0] >= tope] + [w]
                # Si la fila empieza con «Tabla» o «Figura», el enlace parte ahí y no toma un título de la otra columna.
                propias = [v[0] for v in fila if v in etiquetas]
                if propias:
                    fila = [v for v in fila if v[0] >= max(propias)]
                enlaces.append(([[min(v[0] for v in fila), min(v[1] for v in fila), w[2], max(v[3] for v in fila)]], (int(w[4]) - 1, None)))
                cuenta['índices'] += 1
        if not enlaces:
            continue
        refs = []
        for rects, destino in enlaces:
            for x0, y0, x1, y1 in rects:
                c = b'[%.2f %.2f %.2f %.2f]' % (caja[0] + x0, caja[3] - y1, caja[0] + x1, caja[3] - y0)
                if isinstance(destino, str):
                    u = destino.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').encode('ascii', 'ignore')
                    ac = b'/A<</S/URI/URI(' + u + b')>>'
                else:
                    pag, y = destino
                    alto = pags[pag][2][3]
                    ac = b'/Dest[%d 0 R/XYZ null %s null]' % (pags[pag][0], b'%.1f' % (alto - y + 8) if y is not None else b'%.1f' % alto)
                nuevos[sig] = b'<</Type/Annot/Subtype/Link/Rect' + c + b'/Border[0 0 0]/F 4' + ac + b'>>'
                refs.append(Ref((sig, 0)))
                sig += 1
        previas = pdf.valor(dic[b'/Annots']) if b'/Annots' in dic else []
        nuevos[n] = escribir({**dic, b'/Annots': list(previas) + refs})
    salida = re.sub(r'\.pdf$', '', entrada, flags=re.I) + ' con enlaces.pdf'
    open(salida, 'wb').write(pdf.agregar(nuevos))
    print(f'{os.path.basename(salida)}: {cuenta["direcciones"]} direcciones, {cuenta["citas"]} citas y {cuenta["índices"]} filas de índice enlazadas, {os.path.getsize(salida) / 1e6:.1f} MB')
    return salida


def limpiar(entrada):
    """Quita los enlaces sin texto debajo. Chrome los repite, corridos, cuando una nota con enlaces va en dos columnas."""
    d = open(entrada, 'rb').read()
    pdf = Pdf(d)
    nuevos, quitados = {}, 0
    for (n, dic, caja), ws in zip(pdf.paginas(), palabras(entrada)):
        anotaciones = pdf.valor(dic[b'/Annots']) if b'/Annots' in dic else []
        quedan = []
        for ref in anotaciones:
            a = pdf.valor(ref)
            if a.get(b'/Subtype') == b'/Link' and b'/Rect' in a:
                r = [float(v) for v in pdf.valor(a[b'/Rect'])]
                x0, x1, y0, y1 = min(r[0], r[2]), max(r[0], r[2]), caja[3] - max(r[1], r[3]), caja[3] - min(r[1], r[3])
                if x1 - x0 > 12 and not any(min(x1, w[2]) - max(x0, w[0]) > 2 and y0 < (w[1] + w[3]) / 2 < y1 for w in ws):
                    quitados += 1
                    continue
            quedan.append(ref)
        if len(quedan) < len(anotaciones):
            nuevos[n] = escribir({**dic, b'/Annots': quedan})
    if nuevos:
        open(entrada, 'wb').write(pdf.agregar(nuevos))
    print(f'Enlaces sin texto debajo quitados del PDF: {quitados}.')


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == '--crear-datos':
        crear_datos(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == '--limpiar':
        limpiar(sys.argv[2])
    elif len(sys.argv) >= 2:
        main(sys.argv[1])
    else:
        print(__doc__)
