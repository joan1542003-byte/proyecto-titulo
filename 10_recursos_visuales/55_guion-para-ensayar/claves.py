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

lam("portada", "Quién presenta, qué es Relevo y las cuatro partes.", ["Soy Johan Yantén", "les presento Relevo", "un sistema phygital", "recuperar intenciones personales durante el ocio digital", "Son cuatro partes", "El problema, lo que investigué, la propuesta y la prueba", "Antes, tres conceptos"],
    ancla="Hola. Soy Johan Yantén y les presento Relevo…", literal=True)
lam("definiciones", "Tres conceptos que se repiten en toda la presentación.")
lam("definiciones.0", paso="Ocio digital", ancla="El primero es ocio digital…", claves=["tiempo disponible", "descansar, entretenernos o hablar con otros", "Su valor depende del motivo, no solo de cuánto dura"])
lam("definiciones.1", paso="Intenciones personales", ancla="El segundo es intenciones personales.", claves=["lo que uno se propone hacer", "como leer o dibujar", "mientras descansa con el celular"])
lam("definiciones.2", paso="Phygital", ancla="Y el tercero es phygital…", claves=["junta lo físico y lo digital", "una aplicación para Android y un objeto"])
lam("origen", "Parte 1. El problema: lo que se pierde es una decisión.", ["Primera parte, el problema", "¿Dónde nace?", "De mi experiencia", "De otras personas", "del contexto", "99,1 %", "El problema es que", "vuelve cuando la oportunidad ya pasó", "Lo que se pierde no son horas, sino una decisión"],
    fija="Lo que se pierde no son horas, sino una decisión.", nota="El problema se dice tal cual, como en la memoria.")
lam("ejemplo", "La intención no se abandona: vuelve tarde.", ["Les doy un ejemplo", "Antes", "quiere dibujar en la tarde", "Durante", "deja de estar presente", "Después", "ya es tarde para empezar", "Nunca decidió no dibujar"])
lam("causas", "Tres causas y el desafío de diseño.", ["Hay tres causas", "La atención ocupada", "La continuidad sostenida por la interfaz", "el ocio juzgado con la vara de la productividad", "el desafío de diseño", "sin bloquear lo que está haciendo, sin decidir por ella y sin intervenir cuando el ocio digital conserva sentido"],
    nota="El desafío se dice tal cual, como en la memoria.")
lam("marco", "Parte 2. El marco teórico, ordenado en tres ámbitos.", ["Segunda parte, lo que investigué", "el marco teórico", "tres ámbitos", "condiciones para una ayuda"])
lam("ambito1", "Primer ámbito: importa el motivo, no las horas. El mismo uso puede descansar o pesar.", ["el primero es la experiencia del ocio digital", "Importa el motivo", "sigue por costumbre", "volver a decidir", "descansar o pesar", "Si uno descansa, suma", "resta"])
lam("ambito2", "Segundo ámbito: autonomía, una ayuda que deja elegir. De un plan, Relevo toma el cómo y el dónde.", ["el diseño de la atención", "Las interfaces definen", "la autonomía", "actuar por voluntad propia", "Elegir fortalece la motivación", "Una fricción", "Relevo toma el cómo y el dónde"])
lam("ambito3", "Tercer ámbito: memoria prospectiva. Una señal del entorno trae de vuelta la intención.", ["recordar con objetos y lugares", "La memoria prospectiva", "sin que nadie lo pida", "dos caminos", "Vigilarla", "una señal del entorno", "Relevo usa este segundo camino"])
lam("condiciones", "Lo que pide cada ámbito y la idea de diseño que dejan juntas.", ["Cada ámbito pide algo", "Mirar el sentido de cada sesión", "Crear una ocasión de decidir", "una señal en el momento oportuno", "una idea de diseño", "Devolver a tiempo lo que la persona quería hacer", "desde fuera de la pantalla", "desde el lugar donde la actividad comienza", "con la decisión en sus manos"],
    nota="La idea de diseño se dice tal cual, como en la memoria (Figura 5).")
lam("encuesta", "Casi todos sabían su primer paso y aun así no empezaron.", ["ocho entrevistas y una encuesta a 53 personas", "39 de 45", "estaban en la casa", "42 de 43", "la acción breve con que empieza una actividad", "en 21 de 43 casos no empezaron", "Por eso cada relevo se prepara con su primer paso"],
    fija="Aun así, en 21 de 43 casos no empezaron. Por eso cada relevo se prepara con su primer paso.")
lam("situaciones", "El público y dos situaciones de uso.", ["definí el público", "en su casa", "dos situaciones de uso", "El usuario principal", "Necesita recordarla a tiempo", "El usuario límite", "como en una videollamada", "poder no activar o ignorar la señal"])
lam("referentes", "Casi todo limita o trabaja en la pantalla. De ahí, la pregunta de diseño.", ["lo que ya existe", "limitan el uso o trabajan en la pantalla", "Solo dos", "The Tangible Reminder y Wobble", "dependen del reloj", "del tiempo que la persona quiso darse", "una pregunta de diseño", "¿Vuelve mejor una intención"],
    nota="La pregunta de diseño se dice tal cual (ver “Tal cual”).")
lam("pregunta", "Parte 3. El problema de diseño, la pregunta y qué es recuerdo oportuno.", ["Tercera parte, la propuesta", "El problema de diseño es", "con el teléfono libre y la decisión en manos de la persona", "la pregunta que guía el proyecto", "Recuerdo oportuno quiere decir", "antes de leerlo en la pantalla"],
    literal=True, nota="El problema de diseño y la pregunta se dicen tal cual, como en la memoria (ver “Tal cual”).")
lam("hipotesis", "La hipótesis, en qué se apoya y sus tres supuestos.", ["se apoya en la memoria prospectiva", "Si se diseña", "entonces la persona la recordará a tiempo", "una intención se recupera cuando aparece una señal asociada a ella", "tres supuestos", "Asociación", "Decisión", "soporte"],
    literal=True, nota="La hipótesis se dice tal cual, como en la memoria (ver “Tal cual”).")
lam("objetivos", "El objetivo general, los cuatro específicos y el método.", ["El objetivo general es diseñar y evaluar Relevo", "Los específicos son cuatro", "Uno, entender cuándo", "Dos, diseñar una aplicación y un objeto", "Tres, comparar el sonido del objeto", "cuatro, probar en hogares", "investigación a través del diseño", "una prueba formativa"],
    literal=True, nota="Los objetivos se dicen tal cual están en la lámina, que es igual a la memoria.")
lam("proceso", "El giro: de alejar el celular a que la intención vuelva a tiempo.", ["¿Cómo llegué a Relevo?", "En el Seminario", "un lugar donde dejar el celular", "vino el giro", "que la intención vuelva a tiempo", "En septiembre", "un llavero Bluetooth comercial", "en octubre, la prueba"])
lam("como", "Cómo funciona Relevo, momento a momento, con la app funcionando.")
lam("como.0", paso="Los cuatro momentos", ancla="Entonces, ¿cómo funciona Relevo?", claves=["una aplicación para Android y un objeto que suena junto al primer paso", "se llama un relevo", "cuatro momentos", "Preparar, seguir en el celular, oír la señal y decidir"],
    fija="Es una aplicación para Android y un objeto que suena junto al primer paso de una actividad.")
lam("como.1", paso="Preparar", ancla="Primero, preparar…", claves=["una pregunta por pantalla", "Qué quiere hacer", "Cómo empieza", "En qué lugar", "Cuándo suena", "dónde suena", "Al final deja"],
    nota="Qué quiere hacer, Cómo empieza, En qué lugar, Cuándo suena, dónde suena y Al final deja hacen saltar la grabación: dilas tal cual y en este orden.")
lam("como.2", paso="Seguir en el teléfono", ancla="Segundo, seguir en el celular.", claves=["lo usa como siempre", "suma solo el tiempo en las aplicaciones que eligió", "sin ver lo que pasa dentro de ellas", "cuenta solo el tiempo en Chrome"])
lam("como.3", paso="Oír la señal", ancla="Tercero, oír la señal.", claves=["unos treinta segundos", "como este Tag", "El sonido avisa, y el lugar y el primer paso dicen qué hacer", "Se calla con su botón o desde la aplicación"],
    nota="Con “como este Tag”, muestra el Tag real.")
lam("como.4", paso="Decidir", ancla="Y cuarto, decidir.", claves=["unas preguntas breves que se pueden saltar", "comencé la actividad, la dejé para después o cambié de idea", "ninguna viene marcada", "ninguna respuesta es mejor que otra"])
lam("app", "La aplicación tiene más que el relevo.", ["más que el relevo", "La primera vez", "consentimiento", "las actividades, la ayuda para usar el Tag y los ajustes", "donde se borran los datos"],
    corto="La aplicación tiene más que el relevo. Pide consentimiento la primera vez y tiene actividades, ayuda y ajustes.")
lam("objeto", "Del Tag de la prueba al objeto Relevo, en dos variantes.", ["el objeto Relevo", "una carcasa propia para la placa del Tag", "Relevo Home", "Relevo Go", "toda la cara es el botón", "una persona nunca encontró el botón del Tag", "con ayuda de Claude Code", "aún no se imprimen"])
lam("sistema", "Cómo se conecta todo, y la privacidad.", ["el sistema completo", "La persona ve la aplicación y el Tag", "por Bluetooth", "sonar y callar", "Lo que no ve son los datos", "Supabase", "un panel", "la privacidad", "no pide correo ni contraseña", "cada celular ve solo sus datos"])
lam("criterios", "Cada decisión responde a un criterio.", ["¿Y por qué la aplicación es así?", "ocho criterios", "la pantalla que resume un relevo", "toma poco esfuerzo", "elige qué quiere hacer", "un paso concreto", "el lugar", "decide cuándo suena"])
lam("decisiones", "La tabla: cada decisión con su fundamento.", ["cada decisión con su fundamento", "un sonido que termina solo", "alcanza a quien mira una pantalla"])
lam("identidad", "El logo y qué significa cada color.", ["sale del nombre", "algo pasa de una mano a otra", "de la pantalla a la actividad", "cuatro círculos que se pasan el turno", "Cada color significa siempre lo mismo", "Amarillo, el tiempo", "Celeste, el primer paso", "Verde, el lugar", "rosa, la decisión", "Siguen la señalética", "ningún momento vale más que otro"],
    corto="El logo son cuatro círculos que se pasan el turno. Cada color significa siempre lo mismo: el tiempo, el primer paso, el lugar y la decisión.")
lam("prueba", "Parte 4. Tres personas, cinco semanas: primero con el Tag, después con el celular.", ["Cuarta parte, la prueba", "Tres personas", "cinco semanas", "Primero con el Tag", "solo con una notificación en el celular", "tocar guitarra o dibujar", "si recordó cómo empezar y qué decidió", "Así medí el recuerdo oportuno"])
lam("resultados-tag", "Con el Tag casi siempre recordaron a tiempo.", ["¿Qué pasó con el Tag?", "Casi siempre recordaron a tiempo", "Cada punto es una respuesta", "En 19 de 21", "En las 21 recordaron cómo empezar", "en 10 empezaron la actividad", "conteos y no porcentajes"])
lam("resultados-telefono", "Con el celular recordaron igual, pero lo notaron tarde.", ["recordaron igual", "dos de tres personas respondieron más tarde", "tres o cuatro veces más", "en 10 de 21 respuestas notaron el aviso tarde o no lo notaron", "con el celu veía el aviso", "en 13 empezaron, frente a 10 con el Tag", "empezar dependió del momento más que de la señal"])
lam("respuesta", "No se puede atribuir al Tag ni al lugar: compatible, pero no probada.", ["¿qué respondió el proyecto?", "19 de 21 respuestas", "no se puede atribuir al Tag", "Tampoco al lugar", "compatible con los resultados, pero no está probada", "Fueron tres personas", "poco antes de sonar", "la asociación es compatible", "la decisión se sostiene", "el soporte, solo en parte", "comparar se cumplió solo en parte"],
    fija="La hipótesis es compatible con los resultados, pero no está probada.")
lam("hallazgos", "Dos límites: la señal depende del objeto y recordar no obliga a empezar.", ["dos límites", "la señal depende del objeto", "fuera de la casa", "suena el celular", "recordar no obliga a empezar", "la motivación y la capacidad del momento", "Relevo actúa sobre la facilidad", "la decisión sigue siendo de la persona"])
lam("sigue", "La próxima prueba y la factibilidad en tres etapas.", ["¿Qué sigue?", "la próxima prueba", "Seis personas pasan por tres semanas", "el objeto, el lugar y la notificación", "sin que pese el orden", "Con Relevo impreso", "sin señal", "Prototipo, piloto y producto", "si la anterior da evidencia"],
    corto="¿Qué sigue? Una próxima prueba con seis personas, que compara el objeto, el lugar y la notificación sin que pese el orden. Y cada etapa de la factibilidad parte solo si la anterior da evidencia.")
lam("aporte", "Cierre. El aporte: decisiones de diseño que se pueden comprobar.", ["Para cerrar", "una tensión cotidiana", "decisiones de diseño que se pueden comprobar", "qué se recuerda, cuándo, dónde y con qué objeto, y con qué opciones decidir", "sin reducir esa tensión a una cuestión de disciplina"],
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
