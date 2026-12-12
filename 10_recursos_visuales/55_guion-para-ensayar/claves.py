# Escribe claves.json: para cada lámina, la idea, las claves en orden, la frase fija y la versión corta.
# Uso: python3 claves.py <datos.json> <claves.json>
import json, sys, unicodedata

datos = json.load(open(sys.argv[1], encoding="utf-8"))
texto = {}
for l in datos["laminas"]:
    if len(l["notas"]) > 1:
        for k, t in enumerate(l["notas"]):
            texto[f'{l["id"]}.{k}'] = t
    else:
        texto[l["id"]] = l["notas"][0]

C = {}
def lam(clave, idea=None, claves=(), paso=None, ancla=None, fija=None, corto=None, literal=False, nota=None):
    e = {"claves": list(claves)}
    if idea: e["idea"] = idea
    if paso: e["paso"] = paso
    if ancla: e["ancla"] = ancla
    if fija: e["fija"] = fija
    if corto: e["corto"] = corto
    if literal: e["literal"] = True
    if nota: e["nota"] = nota
    C[clave] = e

lam("portada", "Quién presenta y qué es Relevo.", ["Soy Johan Yantén", "les presento Relevo", "un sistema phygital", "recuperar intenciones personales durante el ocio digital", "Primero, tres conceptos"],
    ancla="Hola. Soy Johan Yantén y les presento Relevo…", literal=True)
lam("definiciones", "Tres conceptos que se repiten en toda la presentación.")
lam("definiciones.0", paso="Ocio digital", ancla="El primero es ocio digital.", claves=["tiempo disponible", "descansar, entretenernos o hablar con otros", "para qué lo usamos, no solo de cuánto dura"])
lam("definiciones.1", paso="Intenciones personales", ancla="El segundo es intenciones personales.", claves=["lo que uno se propone hacer", "como leer o dibujar", "mientras descansa con el celular"])
lam("definiciones.2", paso="Phygital", ancla="Y el tercero es phygital…", claves=["junta lo físico y lo digital", "una aplicación para Android y un objeto"])
lam("origen", "El problema: lo que se pierde es una decisión.", ["el problema, lo que investigué, la propuesta y la prueba", "mi experiencia", "De otras personas", "del contexto", "99,1 %", "vuelve cuando la oportunidad ya pasó", "Lo que se pierde no son horas, sino una decisión"],
    fija="Lo que se pierde no son horas, sino una decisión.")
lam("ejemplo", "La intención no se abandona: vuelve tarde.", ["Antes", "quiere dibujar en la tarde", "Durante", "la intención se va apagando", "Después", "ya es tarde para empezar", "Nunca decidió no dibujar"])
lam("causas", "Tres causas y el desafío de diseño.", ["¿Por qué pasa esto?", "La atención ocupada", "La continuidad sostenida por la interfaz", "el ocio juzgado", "el desafío de diseño", "sin bloquear, sin decidir por la persona y sin intervenir cuando el ocio digital conserva sentido"])
lam("ambito1", "Primer ámbito: el motivo se pierde mientras se usa.", ["Para entender el problema revisé tres ámbitos", "la experiencia del ocio digital", "se abre a propósito", "por costumbre", "un estudio con 45 personas", "2 de cada 3 veces", "solo 1 de cada 2"])
lam("ambito2", "Segundo ámbito: una ayuda que deja elegir. Relevo arma un plan.", ["el diseño de la atención", "da órdenes", "la motivación se debilita", "Cuando deja elegir, se fortalece", "aceptar, ajustar o rechazar", "Una fricción", "un plan de cuándo, dónde y cómo actuar", "Relevo arma ese plan"])
lam("ambito3", "Tercer ámbito: una señal del entorno trae de vuelta la intención.", ["recordar con objetos y lugares", "La memoria prospectiva", "dos caminos", "vigilarla todo el rato", "una señal del entorno", "Relevo usa este segundo camino", "fuera de la pantalla, en el lugar de la actividad y que deje decidir"])
lam("encuesta", "Casi todos sabían su primer paso y aun así no empezaron.", ["ocho entrevistas y una encuesta a 53 personas", "39 de 45", "estaban en la casa", "42 de 43", "la acción breve con que empieza una actividad", "en 21 de 43 casos no empezaron la actividad", "Por eso cada relevo se prepara con su primer paso"],
    fija="Aunque lo sabían, en 21 de 43 casos no empezaron la actividad. Por eso cada relevo se prepara con su primer paso.")
lam("situaciones", "El público y dos situaciones de uso.", ["definí el público", "de 19 a 30 años", "en su casa", "el usuario principal", "Necesita recordarla a tiempo", "el usuario límite", "como en una videollamada", "poder no activar o ignorar la señal"])
lam("referentes", "Casi todo limita o trabaja en la pantalla. Relevo suena junto al primer paso.", ["lo que existe", "lo que limita el uso del celular", "lo que recuerda lo que la persona quería hacer", "fuera de la pantalla", "hay solo dos, y ahí está Relevo", "dependen del reloj", "del tiempo que la persona se dio", "suena junto al primer paso"])
lam("pregunta", "La pregunta, el recuerdo oportuno, la hipótesis y sus tres supuestos.", ["Con esto formulé la pregunta", "Recuerdo oportuno quiere decir", "antes de leerlo en la pantalla", "La hipótesis", "una intención se recupera cuando aparece una señal asociada a ella", "Asociación", "Decisión", "soporte"],
    literal=True, nota="La pregunta se dice tal cual, en cuatro partes (ver “Tal cual”). La hipótesis va resumida; la exacta está en Repaso Relevo.")
lam("objetivos", "Diseñar y evaluar Relevo: cuatro objetivos y una prueba formativa.", ["diseñar y evaluar Relevo", "Los específicos son cuatro", "Entender cuándo", "Diseñar una aplicación y un objeto", "Comparar el sonido", "probar en hogares", "Investigué a través del diseño", "la prueba fue formativa"])
lam("proceso", "El giro: de alejar el celular a que la intención vuelva a tiempo.", ["cambió de rumbo", "En el Seminario", "un lugar donde dejar el celular", "vino el giro", "hacer que la intención vuelva a tiempo", "En septiembre", "un llavero Bluetooth comercial", "En octubre, la prueba"])
lam("como", "Cómo funciona Relevo, momento a momento, con la app funcionando.")
lam("como.0", paso="Los cuatro momentos", ancla="Entonces, ¿cómo funciona Relevo?", claves=["una aplicación para Android y un objeto que suena junto al primer paso", "se llama un relevo", "cuatro momentos", "Preparar, seguir en el celular, oír la señal y decidir"],
    fija="Es una aplicación para Android y un objeto que suena junto al primer paso de una actividad.")
lam("como.1", paso="Preparar", ancla="Primero, preparar.", claves=["Qué quiere hacer", "Cómo empieza", "En qué lugar", "Cuándo suena", "dónde suena", "Todo con opciones", "Al final deja"],
    nota="Las seis claves hacen saltar la grabación: dilas tal cual y en este orden.")
lam("como.2", paso="Seguir en el teléfono", ancla="Segundo, seguir en el celular.", claves=["usa su celular como siempre", "suma solo el tiempo en las aplicaciones que eligió", "Nunca ve lo que pasa dentro de ellas", "solo cuenta lo amarillo"])
lam("como.3", paso="Oír la señal", ancla="Tercero, oír la señal.", claves=["unos treinta segundos", "como este Tag", "El sonido avisa. El lugar y el primer paso dicen qué hacer", "Se calla con su botón o desde la aplicación"],
    nota="Con “como este Tag”, muestra el Tag real.")
lam("como.4", paso="Decidir", ancla="Y cuarto, decidir.", claves=["unas preguntas breves que se pueden saltar", "comencé la actividad, la dejé para después o cambié de idea", "ninguna viene marcada", "ninguna respuesta es mejor que otra"])
lam("app", "La aplicación tiene más que el relevo.", ["más que el relevo", "La primera vez", "consentimiento", "las actividades, la ayuda para usar el Tag y los ajustes", "donde se borran los datos"],
    corto="La aplicación tiene más que el relevo: la primera vez, las actividades, la ayuda y los ajustes.")
lam("objeto", "Del Tag de la prueba al objeto Relevo, en dos variantes.", ["el Tag comercial", "el objeto Relevo", "una carcasa propia para la placa del Tag", "Relevo Home", "Relevo Go", "toda la cara es el botón", "una persona nunca encontró el botón del Tag", "con ayuda de Claude Code", "Son paramétricos", "Todavía no se imprimen"],
    corto="Sin la frase “Son paramétricos. O sea, si la placa mide otra cosa, las piezas se recalculan.”")
lam("sistema", "Cómo se conecta todo, y la privacidad.", ["lo que ve la persona", "por Bluetooth", "sonar y callar", "lo que no ve", "Supabase", "un panel", "la privacidad", "Sin correo ni contraseña", "cada celular ve solo sus datos"])
lam("criterios", "Cada decisión responde a un criterio.", ["¿Por qué la aplicación es así?", "ocho criterios", "la pantalla que resume un relevo", "toma poco esfuerzo", "elige qué quiere hacer", "un paso concreto", "el lugar", "decide cuándo suena"])
lam("decisiones", "La tabla: cada decisión, su fundamento y lo descartado.", ["su fundamento y lo que descarté", "un sonido que termina solo", "alcanza a quien mira una pantalla"])
lam("identidad", "El logo: cuatro círculos que se pasan el turno.", ["sale del nombre", "pasar algo de una mano a otra", "de la pantalla a la actividad", "cuatro círculos que se pasan el turno", "Amarillo, el tiempo", "Celeste, el primer paso", "Verde, el lugar", "rosa, la decisión"],
    corto="El logo son cuatro círculos que se pasan el turno: el tiempo, el primer paso, el lugar y la decisión.")
lam("prueba", "Tres personas, cinco semanas: primero con el Tag, después con el celular.", ["tres personas", "cinco semanas", "Primero con el Tag", "solo con una notificación en el celular", "tocar guitarra o dibujar", "si supo qué quería hacer, si recordó cómo empezar y qué decidió", "el indicador del objetivo 4"])
lam("resultados-tag", "Con el Tag casi siempre recordaron a tiempo.", ["¿Qué pasó con el Tag?", "Casi siempre recordaron a tiempo", "En 19 de 21", "En las 21 recordaron cómo empezar", "en 10 empezaron la actividad", "lo que decidió cada persona", "conteos y no porcentajes"])
lam("resultados-telefono", "Con el celular recordaron igual, pero lo notaron tarde.", ["recordaron igual", "dos de tres personas respondieron más tarde", "la mediana de segundos", "tres o cuatro veces más", "en 10 de 21 respuestas notaron el aviso tarde o no lo notaron", "Con el celu veía el aviso", "en 13 empezaron, frente a 10 con el Tag", "Empezar dependió del momento más que de la señal"])
lam("respuesta", "No se puede atribuir al Tag ni al lugar: compatible, pero no probada.", ["¿qué respondió el proyecto?", "19 de 21 respuestas", "no puedo atribuirlo al Tag", "Tampoco al lugar", "compatible con los resultados, pero no está probada", "Fueron tres personas", "poco antes de sonar", "se sostienen", "solo en parte", "comparar se cumplió en parte"],
    fija="La hipótesis es compatible con los resultados, pero no está probada.")
lam("hallazgos", "Dos límites: la señal depende del objeto y recordar no obliga a empezar.", ["dos límites", "la señal depende del objeto", "fuera de la casa", "suena el celular", "recordar no obliga a empezar", "la motivación y la capacidad del momento", "Relevo actúa sobre la facilidad"])
lam("sigue", "La próxima prueba y la factibilidad en tres etapas.", ["¿Qué sigue?", "Seis personas, tres semanas en distinto orden", "el objeto junto al primer paso, el mismo objeto en otro lugar y una notificación genérica", "sin que pese el orden", "Con Relevo impreso", "sin señal", "prototipo, piloto y producto", "si la anterior da evidencia"],
    corto="¿Qué sigue? Seis personas, tres semanas en distinto orden: el objeto junto al primer paso, el mismo objeto en otro lugar y una notificación genérica. Y cada etapa de la factibilidad parte solo si la anterior da evidencia.")
lam("aporte", "El aporte: decisiones de diseño que se pueden comprobar.", ["Para cerrar", "una tensión cotidiana", "decisiones de diseño que se pueden comprobar", "qué se recuerda, cuándo, dónde y con qué objeto, y con qué opciones decidir", "Sin reducirla a una cuestión de disciplina"],
    literal=True)
lam("gracias", "Termina aquí. Después vienen las preguntas.", ["Muchas gracias", "Quedo atento a sus preguntas"])

# Comprobación: cada clave tiene que estar tal cual en su texto (sin importar mayúsculas)
def norm(s): return s.lower()
malas = []
for k, e in C.items():
    t = texto.get(k)
    if t is None:
        if e["claves"]: malas.append((k, "sin texto"))
        continue
    pos = 0
    for c in e["claves"]:
        i = norm(t).find(norm(c), 0)
        if i < 0: malas.append((k, c))
    for f in [e.get("fija")]:
        if f and norm(f) not in norm(t): malas.append((k, "FIJA: " + f))
if malas:
    for m in malas: print("NO ESTÁ:", m)
    sys.exit(1)
json.dump(C, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(C), "entradas")
