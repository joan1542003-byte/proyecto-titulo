# Suma a claves-final.json lo general (método, control, tal cual, preguntas y fuentes), los títulos que faltan y cuánto
# ahorra cada versión corta. Uso: python3 general.py <datos.json> <claves.json>
import json, sys

D = json.load(open(sys.argv[1], encoding="utf-8"))
C = json.load(open(sys.argv[2], encoding="utf-8"))
L = {l["id"]: l for l in D["laminas"]}
mm = lambda x: f"{int(round(x)) // 60}:{int(round(x)) % 60:02d}"
pal = lambda t: len(t.split())

for k, t in {"portada": "Portada", "definiciones": "Tres conceptos", "aporte": "Aporte", "gracias": "Gracias"}.items():
    C[k]["titulo"] = t

# Lo que ahorra cada versión corta, a 2,7 palabras por segundo
C["app"]["ahorra"] = round((pal(L["app"]["notas"][0]) - pal(C["app"]["corto"])) / 2.7)
ini_id = L["identidad"]["notas"][0]
C["identidad"]["ahorra"] = round((pal(ini_id) - pal(C["identidad"]["corto"])) / 2.7)
C["sigue"]["ahorra"] = round((pal(L["sigue"]["notas"][0]) - pal(C["sigue"]["corto"])) / 2.7)
a15 = C["app"]["ahorra"] + C["identidad"]["ahorra"]

t15, t22, t28 = L["como"]["inicio"], L["prueba"]["inicio"], L["aporte"]["inicio"]
t27 = L["sigue"]["inicio"]
r = lambda x: mm(round(x / 10) * 10)  # a la decena de segundos, para recordarlo fácil
n = lambda k: L[k]["n"]  # número de la lámina, para que no quede desfasado si se agregan láminas

G = {}
G["metodo"] = """<details class="caja" open>
<summary>Cómo ensayarlo</summary>
<p>No se aprende palabra por palabra. Se aprende el orden de las láminas, la idea de cada una y unas pocas frases fijas. Lo demás se dice con las palabras de la lámina, como contándoselo a alguien. Así aprenden sus textos los actores, y así se recuerda mejor (Noice y Noice, 2006).</p>
<p><b>Tres formas de ver el guion, de más ayuda a menos:</b></p>
<ol>
<li><b>Texto.</b> Todo el guion. Sirve para entender cada lámina y decirla en voz alta. Decir un texto se recuerda mejor que leerlo en silencio (MacLeod et al., 2010).</li>
<li><b>Claves.</b> La primera frase y las ideas en orden. Di la lámina completa y después abre el texto para ver qué faltó.</li>
<li><b>Solo lámina.</b> Mira la lámina y dila entera, sin ayuda. Si te trabas, abre las claves. Intentar recordar antes de mirar fija más que releer (Roediger y Karpicke, 2006).</li>
</ol>
<p>Marca “La digo sin mirar” cuando digas una lámina entera sin abrir nada. Las que fallan se repiten ese mismo día y las que salen, al día siguiente. Lo marcado queda guardado en este navegador.</p>
<p><b>Cuándo,</b> ahora que queda poco:</p>
<ul>
<li><b>Hoy, domingo 13, en la tarde:</b> <a href="conceptos.html">Todo el proyecto, explicado</a>, sección por sección. Así sabes qué hay detrás de cada lámina.</li>
<li><b>Hoy en la noche (30 min):</b> Texto, con el guion nuevo. Una vuelta entera, de pie y en voz alta, con la presentación abierta. Después, Claves en las láminas que se te enredaron.</li>
<li><b>Si el examen es el lunes 14:</b> en la mañana, Solo lámina (20 min) y lo de “Tal cual” en voz alta. Nada nuevo.</li>
<li><b>Si es el martes 15:</b> el lunes, Claves y Solo lámina, y un ensayo completo con cronómetro, de pie y ante otra persona. El martes, solo lo de “Tal cual” y las frases fijas.</li>
</ul>
<p>Ensayar ante otra persona se asocia a mejores presentaciones (Smith y Frymier, 2006), y practicar con comentarios de otros mejora la presentación oral (van Ginkel et al., 2015). Para los ensayos completos, abre la presentación y pulsa P: el presentador muestra el guion y un cronómetro que se pone rosado a los 14 minutos. Desde el inicio, la tarjeta Teleprompter abre el guion en letra grande, al paso de las láminas, que dice si vas antes o después del guion. Con “Solo lámina” oculta el texto y deja ver solo la lámina. Úsalo como apoyo y míralo solo si te trabas. En el Pase te pasaste un minuto y medio: si en un ensayo completo pasas de 14:30, usa desde ese día las versiones cortas.</p>
</details>"""
G["control"] = [[f"La lámina {n('como')} parte a los", r(t15)], [f"La lámina {n('prueba')} parte a los", r(t22)], [f"La lámina {n('aporte')} parte a los", r(t28)]]
G["aprieta"] = (f"Los tres tiempos van redondeados para recordarlos. Mira el cronómetro solo al llegar a esas tres láminas. Si en la {n('como')} va más de 30 segundos tarde, di las versiones cortas de la {n('app')} y la {n('identidad')}: ahorras unos {a15} segundos. "
                f"Si en la {n('sigue')} pasa de los {r(t27 + 20)}, di la versión corta de la {n('sigue')}: ahorras unos {C['sigue']['ahorra']} segundos. "
                f"El cronómetro se pone rosado a los 14:00, y la exposición dura 15 minutos. A tu ritmo del guion, unas 2,7 palabras por segundo, terminas en {mm(D['total'])}.")
G["literal"] = """<p>La barra / marca una pausa breve. Lo demás se dice con tus palabras.</p>
<ol class="literal-lista">
<li><b>Apertura, lámina 1.</b> “Hola. Soy Johan Yantén / y les presento Relevo, / un sistema phygital / para recuperar intenciones personales durante el ocio digital.”</li>
<li><b>La pregunta de diseño, lámina §referentes§.</b> “¿Vuelve mejor una intención / si la trae una señal desde el lugar donde la actividad comienza / que si la trae una notificación?”</li>
<li><b>La pregunta, lámina §pregunta§, en cuatro partes.</b> “¿Cuál es el efecto de un sistema phygital / que vincula una actividad pendiente con su lugar de inicio / sobre el recuerdo oportuno de esa actividad / durante el ocio digital?”</li>
<li><b>La hipótesis, lámina §hipotesis§.</b> “Si se diseña un sistema phygital / que vincula una actividad que la persona quiere hacer con el lugar donde comienza, / entonces la persona la recordará a tiempo durante el ocio digital, / porque una intención se recupera cuando aparece una señal asociada a ella.”</li>
<li><b>El cierre, lámina §aporte§.</b> “Para cerrar, este proyecto convirtió una tensión cotidiana, / entre descansar con el celular y hacer lo que uno quería, / en decisiones de diseño que se pueden comprobar.”</li>
</ol>
<p>El problema (lámina §origen§), el desafío (lámina §causas§), la idea de diseño (lámina §criterios§), el problema de diseño (lámina §pregunta§) y el objetivo general (lámina §proceso§) también están tal cual la memoria en el guion y en las láminas: dilos con esas palabras.</p>
<p><b>Cuatro frases fijas.</b> Son los puntos de apoyo del recorrido: si pierdes el hilo, retomas desde la siguiente.</p>
<ol class="literal-lista">
<li><b>Lámina §origen§.</b> “Lo que se pierde no son horas, sino una decisión.”</li>
<li><b>Lámina §encuesta§.</b> “Aun así, en 21 de 43 casos no empezaron. Por eso cada relevo se prepara con su primer paso.”</li>
<li><b>Lámina §como§.</b> “Es una aplicación para Android y un objeto que suena junto al primer paso de una actividad.”</li>
<li><b>Lámina §respuesta§.</b> “La hipótesis es compatible con los resultados, pero no está probada.”</li>
</ol>"""
G["preguntas"] = """<p>Lo que las láminas invitan a preguntar, con la respuesta corta. Las 101 preguntas, con su dato y su límite, están en <a href="../">Repaso Relevo</a>.</p>
<dl class="preguntas">
<dt>¿Por qué suena el teléfono en las grabaciones? ¿No era el Tag?</dt>
<dd>Son del emulador de Android, con un perfil sin Tag. Con el Tag, suena el Tag, y el celular vibra una vez y muestra una notificación. <span>Láminas §como§ y §sistema§ · a4</span></dd>
<dt>Con el teléfono, ¿la actividad no estaba escrita?</dt>
<dd>La notificación de esa semana era genérica: solo “Relevo” y “Es momento de volver a elegir”. La actividad estaba en la pantalla de la app que suena. Por eso se preguntó si supo qué quería hacer antes de leerlo en la pantalla. <span>Lámina §resultados-telefono§ · j9</span></dd>
<dt>¿Por qué la hipótesis no está probada?</dt>
<dd>No se puede atribuir al Tag, porque con el celular recordaron igual, ni al lugar, porque el Tag nunca estuvo lejos de la actividad. Además fueron tres personas, el relevo se preparaba poco antes de sonar y el celular vino siempre después. <span>Lámina §respuesta§ · j10</span></dd>
<dt>¿Cómo se mide el recuerdo oportuno?</dt>
<dd>Con la proporción de respuestas a la señal en que supieron qué querían hacer antes de mirar la pantalla y recordaron cómo empezar. También se registra en qué proporción de esas respuestas empezaron la actividad. <span>Láminas §prueba§, §resultados-tag§ y §resultados-telefono§ y respaldo R2</span></dd>
<dt>Si dos de tres prefirieron que sonara el teléfono, ¿fracasó el objeto?</dt>
<dd>No fracasó, pero el soporte se cumplió solo en parte. La segunda persona, la única que dijo que el objeto la ayudó más, prefirió el celular por el ruido en su casa. La señal que alcanza a alguien absorto también alcanza a los demás. <span>Lámina §respuesta§ · qd23</span></dd>
<dt>¿Cómo sabrías si ayuda el lugar?</dt>
<dd>Con la próxima prueba: seis personas, tres semanas en distinto orden, con el objeto junto al primer paso, el mismo objeto en otro lugar y una notificación genérica. Así se comparan sin que pese el orden. <span>Lámina §sigue§</span></dd>
<dt>¿Qué cambió desde el Seminario?</dt>
<dd>El rumbo: en el Seminario el objeto era un lugar donde dejar el celular, y ahora hace que la intención vuelva a tiempo. Y pasé de mostrar un prototipo en HTML a diseñar y probar un sistema con tres personas en sus casas. <span>Lámina §proceso§ y R1 · c1</span></dd>
<dt>¿Qué hizo Claude Code y qué hiciste tú?</dt>
<dd>El código de la aplicación lo escribieron herramientas de IA, sobre todo Claude Code, desde mis prototipos. Los modelos 3D se hicieron con ayuda de Claude Code, a partir de mis bocetos. El problema, la investigación, los criterios, las pruebas y las decisiones son trabajo propio. Está declarado en el capítulo 10 y en el Anexo E. <span>Lámina §objeto§ y respaldo R10</span></dd>
</dl>"""
G["fuentes"] = "<p>MacLeod, C. M., Gopie, N., Hourihan, K. L., Neary, K. R. y Ozubko, J. D. (2010). The production effect: Delineation of a phenomenon. <i>Journal of Experimental Psychology: Learning, Memory, and Cognition</i>, <i>36</i>(3), 671–685. <a href=\"https://doi.org/10.1037/a0018785\">https://doi.org/10.1037/a0018785</a></p>\n<p>Noice, H. y Noice, T. (2006). What studies of actors and acting can tell us about memory and cognitive functioning. <i>Current Directions in Psychological Science</i>, <i>15</i>(1), 14–18. <a href=\"https://doi.org/10.1111/j.0963-7214.2006.00398.x\">https://doi.org/10.1111/j.0963-7214.2006.00398.x</a></p>\n<p>Roediger, H. L., III y Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. <i>Psychological Science</i>, <i>17</i>(3), 249–255. <a href=\"https://doi.org/10.1111/j.1467-9280.2006.01693.x\">https://doi.org/10.1111/j.1467-9280.2006.01693.x</a></p>\n<p>Smith, T. y Frymier, A. B. (2006). Get ‘real’: Does practicing speeches before an audience improve performance? <i>Communication Quarterly</i>, <i>54</i>(1), 111–125. <a href=\"https://doi.org/10.1080/01463370500270538\">https://doi.org/10.1080/01463370500270538</a></p>\n<p>van Ginkel, S., Gulikers, J., Biemans, H. y Mulder, M. (2015). Towards a set of design principles for developing oral presentation competence: A synthesis of research in higher education. <i>Educational Research Review</i>, <i>14</i>, 62–80. <a href=\"https://doi.org/10.1016/j.edurev.2015.02.002\">https://doi.org/10.1016/j.edurev.2015.02.002</a></p>"
import re
for k in ("literal", "preguntas"):
    G[k] = re.sub(r"§([a-z0-9-]+)§", lambda m: str(n(m.group(1))), G[k])
C["_general"] = G
json.dump(C, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ahorra", {k: C[k]["ahorra"] for k in ("app", "identidad", "sigue")}, "a15", a15, "control", G["control"], "total", mm(D["total"]))
