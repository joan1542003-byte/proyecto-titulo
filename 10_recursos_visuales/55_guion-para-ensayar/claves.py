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
lam("causas", "Tres causas y el desafío de diseño.", ["Hay tres causas", "La atención ocupada, porque la sesión", "El contenido que sigue solo, porque", "Y el ocio juzgado con la", "Por eso, el desafío de diseño"],
    nota="El desafío se dice tal cual, como en la memoria.")
lam("marco", "Parte 2. El marco teórico, ordenado en tres ámbitos.", ["Segunda parte, lo que investigué", "el marco teórico", "tres ámbitos", "condiciones para una ayuda"])
lam("ambito1", "Primer ámbito: importa el motivo, no las horas. El mismo uso puede descansar o pesar.", ["Respecto al marco teórico, el primero", "Lo que importa es para qué", "Uno la abre con un motivo", "Y el mismo uso puede hacer", "Si la persona descansa, le hace", "Si siente que está postergando algo"])
lam("ambito2", "Segundo ámbito: autonomía, una ayuda que deja elegir. De un plan, Relevo toma el cómo y el dónde.", ["El segundo es el diseño de", "Las aplicaciones están hechas para que", "Aquí la idea clave es la", "Cuando uno elige, se motiva más", "Cuando le ordenan, se motiva menos", "Una fricción, como una pausa antes", "Y lo que más ayuda es"])
lam("ambito3", "Tercer ámbito: memoria prospectiva. Una señal del entorno trae de vuelta la intención.", ["recordar con objetos y lugares", "La memoria prospectiva", "sin que nadie lo pida", "dos caminos", "Vigilarla", "una señal del entorno", "Relevo usa este segundo camino"])
lam("condiciones", "Lo que pide cada ámbito y la idea de diseño que dejan juntas.", ["Cada ámbito le pide algo a", "Mirar el sentido de cada sesión", "Dar una ocasión para decidir", "Y una señal en el momento"],
    nota="La idea de diseño se dice tal cual, como en la memoria (Figura 5).")
lam("encuesta", "Casi todos sabían su primer paso y aun así no empezaron.", ["Después escuché a las personas, con", "Lo más importante fue esto", "Casi todas se quedan en una", "Casi todas sabían cuál habría sido", "Y aun así, la mitad de", "El problema no es no saber", "Por eso cada relevo se prepara"],
    fija="El problema no es no saber qué hacer, sino que eso no vuelva a tiempo.")
lam("situaciones", "El público y dos situaciones de uso.", ["Con eso definí el público, personas", "En la principal, la persona quiere", "Ahí hace falta que vuelva a", "En la situación límite, el celular", "Ahí la ayuda no debe molestar"])
lam("referentes", "Casi todo limita o trabaja en la pantalla. De ahí, la pregunta de diseño.", ["Por último, revisé lo que ya", "Casi todas las herramientas limitan el", "Están pensadas para usar menos el", "Muy pocas recuerdan algo desde fuera", "Lo que falta es una señal"],
    nota="La pregunta de diseño se dice tal cual (ver “Tal cual”).")
lam("pregunta", "Parte 3. El problema de diseño, la pregunta y qué es recuerdo oportuno.", ["Ahora, la propuesta", "El problema de diseño es ayudar", "De ahí nace la pregunta que", "¿Cuál es el efecto de un", "Recuerdo oportuno quiere decir que, con"],
    literal=True, nota="El problema de diseño y la pregunta se dicen tal cual, como en la memoria (ver “Tal cual”).")
lam("hipotesis", "La hipótesis, en qué se apoya y sus tres supuestos.", ["La hipótesis es esta", "Si se diseña un sistema phygital", "Para que se cumpla, hay tres", "Asociación, que al oír la señal", "Decisión, que elija con libertad", "Y soporte, que el objeto ayude"],
    literal=True, nota="La hipótesis se dice tal cual, como en la memoria (ver “Tal cual”).")
lam("objetivos", "El objetivo general, los cuatro específicos y el método.", ["El objetivo general es diseñar y", "Para eso, primero entendí el problema", "Después diseñé la aplicación y el", "Y al final los probé en"],
    literal=True, nota="Los objetivos se dicen tal cual están en la lámina, que es igual a la memoria.")
lam("proceso", "El giro: de alejar el celular a que la intención vuelva a tiempo.", ["¿Cómo llegué a Relevo", "Al principio era un objeto donde", "Con lo que fui aprendiendo, la", "Ya no se trataba de alejar", "En septiembre llegaron la señal sonora", "Y en octubre, la prueba"])
lam("como", "Cómo funciona Relevo, momento a momento, con la app funcionando.")
lam("como.0", paso="Los cuatro momentos", ancla="Entonces, ¿cómo funciona Relevo?", claves=["Entonces, ¿cómo funciona Relevo", "Son cuatro momentos"],
    fija="Son cuatro momentos.")
lam("como.1", paso="Preparar", ancla="Primero, preparar…", claves=["una pregunta por pantalla", "Qué quiere hacer", "Cómo empieza", "En qué lugar", "Cuándo suena", "dónde suena", "Al final deja"],
    nota="Qué quiere hacer, Cómo empieza, En qué lugar, Cuándo suena, dónde suena y Al final deja hacen saltar la grabación: dilas tal cual y en este orden.")
lam("como.2", paso="Seguir en el teléfono", ancla="Segundo, seguir en el celular.", claves=["lo usa como siempre", "suma solo el tiempo en las aplicaciones que eligió", "sin ver lo que pasa dentro de ellas", "cuenta solo el tiempo en Chrome"])
lam("como.3", paso="Oír la señal", ancla="Tercero, oír la señal.", claves=["Tercero, oír la señal", "Cuando se cumple el tiempo, el", "El sonido avisa, y el lugar"],
    nota="Con “como este Tag”, muestra el Tag real.")
lam("como.4", paso="Decidir", ancla="Y cuarto, decidir.", claves=["Y cuarto, decidir", "Después vienen unas preguntas breves que", "Al final, la persona elige si"])
lam("app", "La aplicación tiene más que el relevo.", ["más que el relevo", "La primera vez", "consentimiento", "las actividades, la ayuda para usar el Tag y los ajustes", "donde se borran los datos"],
    corto="La aplicación tiene más que el relevo. Pide consentimiento la primera vez y tiene actividades, ayuda y ajustes.")
lam("objeto", "Del Tag de la prueba al objeto Relevo, en dos variantes.", ["La propuesta también es un objeto", "Relevo Home se deja junto al", "En los dos, toda la cara", "Son prototipos, y la idea se"])
lam("sistema", "Cómo se conecta todo, y la privacidad.", ["Ahora, el sistema completo", "La persona ve la aplicación y", "La aplicación lo hace sonar por", "Lo que no se ve son", "Los relevos y las respuestas se", "Así pude ver cómo lo usaron", "Y para cuidar la privacidad, no"])
lam("criterios", "Cada decisión responde a un criterio.", ["¿Y por qué la aplicación es", "Cada decisión responde a uno de", "Por ejemplo, prepararlo toma poco esfuerzo", "La persona elige qué quiere hacer", "Cada actividad empieza con un paso", "El objeto aporta el lugar, algo", "Y la persona decide cuándo suena", "Todo apunta a una idea, que"])
lam("decisiones", "La tabla: cada decisión con su fundamento.", ["La tabla junta cada decisión con", "Algunas salieron de la prueba", "Por ejemplo, una persona nunca encontró", "Por eso, en el objeto Relevo"])
lam("identidad", "El logo y qué significa cada color.", ["La identidad sale del nombre", "Un relevo es cuando algo pasa", "Por eso el logo son cuatro", "Cada color significa siempre lo mismo", "Amarillo, el tiempo, porque pide atención", "Celeste, el primer paso, porque el", "Verde, el lugar, porque indica dónde", "Y rosa, la decisión"],
    corto="El logo son cuatro círculos que se pasan el turno. Cada color significa siempre lo mismo: el tiempo, el primer paso, el lugar y la decisión.")
lam("prueba", "Parte 4. Tres personas, cinco semanas: primero con el Tag, después con el celular.", ["Cuarta parte, la prueba", "Tres personas usaron Relevo cinco semanas", "Primero con el Tag y después", "Cada una preparó sus relevos", "Después de cada señal, la aplicación", "Así medí el recuerdo oportuno"])
lam("resultados-tag", "Con el Tag casi siempre recordaron a tiempo.", ["¿Qué pasó con el Tag", "La señal cumplió su tarea", "Casi siempre, apenas sonaba, sabían qué", "Y siempre recordaron cómo empezar", "Pero recordar no es lo mismo", "Empezaron la actividad en la mitad"])
lam("resultados-telefono", "Con el celular recordaron igual, pero lo notaron tarde.", ["Con el celular también recordaron, pero", "Dos de las tres personas tardaron", "Y en la mitad de las", "Como escribió una persona, con el", "Aun así, empezaron un poco más", "O sea, empezar dependió más del"])
lam("respuesta", "No se puede atribuir al Tag ni al lugar: compatible, pero no probada.", ["Entonces, ¿qué respondió el proyecto", "Con el Tag, casi siempre hubo", "Pero no se puede decir que", "Por eso la hipótesis es compatible", "Fueron solo tres personas", "De los supuestos, la asociación se", "La decisión también, porque eligieron con", "Y el soporte, en parte, porque"],
    fija="La hipótesis es compatible con los resultados, pero no está probada.")
lam("hallazgos", "Dos límites: la señal depende del objeto y recordar no obliga a empezar.", ["Quedan dos límites para el diseño", "Primero, la señal depende del objeto", "Una vez el Tag no sonó", "Por eso ahora, si el Tag", "Segundo, recordar no obliga a empezar", "Una señal lleva a actuar solo", "Relevo hace más fácil empezar, y"])
lam("sigue", "La próxima prueba y la factibilidad en tres etapas.", ["¿Qué sigue", "Una prueba más grande", "Seis personas, tres semanas o más", "Y después, llevarlo a producto por"],
    corto="¿Qué sigue? Una próxima prueba con seis personas, que compara el objeto, el lugar y la notificación sin que pese el orden. Y cada etapa de la factibilidad parte solo si la anterior da evidencia.")
lam("aporte", "Cierre. El aporte: decisiones de diseño que se pueden comprobar.", ["Para cerrar, este proyecto convirtió una", "Qué se recuerda, cuándo, dónde y", "Y lo hizo sin reducir esa"],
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
