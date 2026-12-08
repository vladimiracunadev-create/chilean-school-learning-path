"""Lengua y Literatura EPJA Media Nivel 2, módulo 4: OAD-13, investigar con un propósito y evaluar la confiabilidad de las fuentes. Todas las fuentes son inventadas."""
from __future__ import annotations

from epja_leli_nm2_d_common import build

O = "EPJA-LELI-NM2-OAD-13"

# ============================================================ clase 1
F1 = ("Situación (inventada): en un edificio circula la noticia de que cortarán el agua. Fuente 1, mensaje reenviado en un grupo: «¡URGENTE! Mañana no habrá agua en toda la comuna. Pásalo». No tiene autor ni fecha. "
      "Fuente 2, aviso de la empresa sanitaria de ejemplo, con fecha 3 de mayo: «El 5 de mayo, de 9:00 a 13:00, se suspenderá el agua en calle Los Aromos por cambio de una válvula». "
      "Fuente 3, comentario de un vecino: «Mi primo dice que serán tres días».")

build(
    O, 1, F1,
    use="Hoy parto de algo que ya hago: averiguar si una noticia es cierta antes de organizar mi día.",
    prior=["Recibo mensajes y avisos en la casa o en el trabajo.", "A veces pregunto a otra persona antes de creer algo.", "Sé que un rumor puede cambiar al pasar de boca en boca."],
    explain=[
        "Investigar no es solo cosa de laboratorios. Cuando preguntas el horario real de un trámite o confirmas un corte de agua, ya investigas: tienes una duda, buscas información y decides. La diferencia está en hacerlo de forma ordenada y poder explicar por qué confías en una respuesta.",
        "Toda investigación parte con un propósito, es decir, para qué quiero saber. De ahí sale una pregunta concreta, como «¿qué día y a qué hora cortarán el agua en mi calle?». Una pregunta concreta indica qué información sirve y cuál sobra.",
        "Una fuente es el lugar o la persona de donde viene la información. Para saber si es confiable pregunta quién lo dice, cuándo lo dijo y cómo lo sabe. Si no hay respuesta a esas preguntas, conviene no reenviar y buscar otra fuente.",
    ],
    vocab=[("fuente", "persona, documento o lugar de donde viene una información"), ("propósito", "para qué quiero saber algo"), ("rumor", "información que circula sin que se sepa si es cierta"), ("confiable", "que merece crédito porque se puede comprobar")],
    worked=[
        ("Pasar de una duda a una pregunta", "Duda (inventada): «Algo pasa con el bus del turno de noche».", ["Pienso para qué quiero saber: llegar a la hora.", "Pregunto algo concreto: qué recorrido, qué día y a qué hora."], "¿A qué hora pasa hoy el último bus del recorrido que uso para el turno de noche?"),
        ("Revisar una fuente", "Mensaje (inventado) sin firma: «La feria se suspende para siempre».", ["Quién lo dice: no se sabe.", "Cuándo: no se sabe.", "Cómo lo sabe: no lo explica."], "No basta para creerlo: hay que consultar a quien organiza la feria"),
    ],
    mistakes=[("Creer algo porque muchas personas lo reenvían.", "Que se repita no demuestra que sea cierto: pueden venir todos del mismo mensaje.", "Busca quién lo dijo primero y cómo lo sabe."),
              ("Buscar sin saber qué se quiere averiguar.", "Sin pregunta, cualquier dato parece útil y se pierde tiempo.", "Escribe la pregunta antes de buscar.")],
    T=[
        ("abc", "{F} ¿Cuál fuente indica autor, fecha y horario?", "La Fuente 2, el aviso de la empresa", "La Fuente 1, el mensaje reenviado", "La Fuente 3, el comentario del vecino", "Solo el aviso dice quién informa, cuándo y entre qué horas."),
        ("{F} Según el aviso, ¿cuántas horas durará el corte? Escribe el número.", "4", "De las 9:00 a las 13:00 pasan cuatro horas."),
        ("ab", "En Lengua y Literatura: ¿qué es una fuente?", "El origen de donde viene una información", "La conclusión que uno saca al final", "La fuente es de dónde viene el dato, no lo que concluyo."),
        ("abc", "{F} ¿Cuál es la pregunta de investigación más útil para un residente?", "¿Qué día y a qué hora cortarán el agua en mi calle?", "¿Qué se puede decir sobre el agua en el mundo?", "¿Por qué los vecinos conversan tanto en el grupo?", "Es concreta y responde al propósito de organizar el día."),
        ("abc", "{F} ¿Por qué el dato de la Fuente 3 es débil?", "Viene de oídas y no dice cómo se sabe", "Lo dijo un vecino que vive en el edificio", "Menciona una cantidad de días", "La información pasó por un primo y nadie explica su origen."),
        ("abc", "{F} ¿Qué palabra de la Fuente 1 busca apurar a quien lee?", "URGENTE", "agua", "comuna", "La palabra en mayúsculas presiona a reenviar antes de revisar."),
        ("abc", "Quieres saber los requisitos para renovar un permiso municipal. ¿Qué fuente conviene primero?", "La municipalidad que entrega el permiso", "Un comentario sin firma en internet", "Un conocido que lo hizo hace muchos años", "Quien entrega el permiso conoce los requisitos vigentes."),
        ("abc", "Tu propósito es decidir si llevar agua guardada al trabajo mañana. ¿Qué dato necesitas más?", "La fecha, hora y sector del corte", "El nombre de quien creó el grupo", "El precio de una válvula nueva", "Con fecha, hora y sector puedes decidir qué hacer."),
        ("ab", "Una compañera dice: «Lo vi escrito, así que es verdad». ¿Qué respuesta es mejor?", "Estar escrito no basta: hay que ver quién lo escribió", "Tiene razón: lo escrito siempre fue revisado antes", "Cualquier persona puede escribir un mensaje sin comprobar nada."),
        ("abc", "{F} ¿El aviso permite afirmar que toda la comuna quedará sin agua?", "No: solo menciona la calle Los Aromos", "Sí: una empresa siempre avisa por comuna completa", "Sí: el mensaje reenviado lo confirma", "El aviso limita el corte a una calle."),
        ("abc", "{F} ¿Qué razonamiento justifica mejor confiar en la Fuente 2?", "Firma quien opera el servicio, tiene fecha y explica el motivo", "Es el texto más corto y fácil de leer entre los tres que circulan en el edificio", "Coincide con lo que uno quisiera que pasara", "Autor responsable, fecha y motivo son apoyos que se pueden comprobar."),
        ("abc", "El 10 de mayo alguien reenvía el aviso del 3 de mayo diciendo «mañana cortan el agua». ¿Qué ocurre?", "El aviso es antiguo: la fecha anunciada ya pasó", "El aviso se vuelve falso desde su origen", "El corte se repite cada semana", "La información era para el 5 de mayo y ya no sirve."),
        ("abc", "Dos mensajes dicen lo mismo, pero ambos copian al mismo rumor. ¿Cuántas fuentes independientes hay en la práctica?", "Una sola, porque comparten el origen", "Dos, porque llegaron por separado", "Tres, contando a quien lee", "Las copias no suman apoyo: el origen es uno."),
    ],
    ctx=("abc", "En tu trabajo corre la voz de que cambian los turnos la próxima semana. ¿Qué conviene hacer antes de reorganizar tu casa?", "Preguntar a quien asigna los turnos y pedir el aviso escrito", "Esperar a que más compañeros repitan la noticia", "Reorganizar de inmediato según el primer comentario", "Quien asigna los turnos es la fuente responsable de ese dato."),
    sc=[("¿Qué tres preguntas haces a una fuente?", "Quién lo dice, cuándo y cómo lo sabe", "Esas preguntas muestran si hay algo que comprobar."),
        ("En Lengua y Literatura: ¿qué orienta la búsqueda de información?", "Un propósito y una pregunta concreta", "La pregunta indica qué dato sirve y cuál sobra."),
        ("¿Qué haces con un mensaje sin autor ni fecha?", "No lo reenvío y busco otra fuente", "Sin origen ni fecha no hay cómo comprobar lo que afirma.")],
    op=("Escribe una pregunta de investigación sobre el corte de agua, elige la fuente que usarías y justifica en tres oraciones por qué descartas las otras. {F}",
        "Pregunta: ¿cuándo y a qué hora cortan el agua en mi calle? Uso la Fuente 2 porque tiene responsable, fecha y horario. Descarto la 1 porque no tiene autor ni fecha, y la 3 porque es de oídas.",
        ["la pregunta es concreta", "elige una fuente y da una razón comprobable", "explica por qué descarta las otras dos"],
        ["una pregunta y tres oraciones"],
        ["elegir por gusto sin razón", "agregar datos que la ficha no trae"],
        "Pregunta: «¿Qué dato de la fuente podrías comprobar?»."),
    reinforce="Anota un aviso que hayas escuchado esta semana y responde: quién lo dijo, cuándo y cómo lo sabía.",
    extend="Transforma tres dudas amplias de tu vida diaria en tres preguntas concretas con su propósito.",
)

# ============================================================ clase 2
F2 = ("Ficha (inventada). A: relato de una trabajadora: «Yo estuve en la reunión del 8 de junio y el jefe anunció el nuevo reloj de control». "
      "B: boletín del sindicato que resume el acta de esa reunión. C: columna de opinión: «Los relojes de control son una pésima idea porque desconfían de la gente». "
      "Argumento de la columna: Todo control demuestra desconfianza. El reloj es un control. Por lo tanto, el reloj demuestra desconfianza.")

build(
    O, 2, F2,
    use="Hoy aprendo las palabras para evaluar fuentes y reconocer cómo está armado un argumento.",
    prior=["Sé que una investigación parte de una pregunta.", "Puedo distinguir lo que alguien vio de lo que le contaron.", "Reconozco cuando una persona opina."],
    explain=[
        "Una fuente primaria entrega información de primera mano: quien estuvo ahí, el documento original, la grabación. Una fuente secundaria cuenta, resume o comenta lo que dicen otras. Ninguna es buena por sí sola: la primaria puede recordar mal y la secundaria puede ordenar muy bien.",
        "Un hecho se puede comprobar; una opinión es un juicio de alguien. Un argumento es una opinión o tesis apoyada en razones. Las premisas son las ideas de partida y la conclusión es lo que se desprende de ellas.",
        "La selección léxica son las palabras que el autor elige. Decir «control de asistencia» suena neutro; decir «vigilancia» carga el texto de sospecha. Fijarse en esas palabras ayuda a ver la intención de la fuente antes de usarla.",
    ],
    vocab=[("fuente primaria", "información de primera mano o documento original"), ("fuente secundaria", "texto que resume o comenta otras fuentes"), ("premisa", "idea de la que parte un razonamiento"), ("conclusión", "idea que se desprende de las premisas"), ("selección léxica", "elección de las palabras de un texto")],
    worked=[
        ("Clasificar una fuente", "Documento (inventado): acta firmada de una asamblea.", ["Es el registro original de lo tratado.", "No comenta otra fuente."], "Es una fuente primaria"),
        ("Separar premisas y conclusión", "«Quien trabaja de noche necesita transporte seguro. Rosa trabaja de noche. Entonces Rosa necesita transporte seguro».", ["Premisa 1: regla general.", "Premisa 2: caso de Rosa.", "La conclusión empieza con «entonces»."], "Dos premisas y una conclusión"),
    ],
    mistakes=[("Creer que una fuente primaria nunca se equivoca.", "Un testigo puede ver solo una parte o recordar mal.", "Compárala con otra fuente."),
              ("Aceptar una conclusión solo porque está bien ordenada.", "Si una premisa es falsa o exagerada, la conclusión queda sin apoyo.", "Revisa cada premisa por separado.")],
    T=[
        ("abc", "{F} ¿Cuál es una fuente primaria sobre la reunión?", "A, el relato de quien estuvo", "B, el boletín que resume el acta", "C, la columna de opinión", "La trabajadora presenció la reunión y la cuenta de primera mano."),
        ("abc", "{F} ¿Qué tipo de fuente es el boletín B?", "Secundaria, porque resume el acta", "Primaria, porque lo escribe un sindicato", "No es fuente, porque es un resumen", "Resume otro documento, así que es de segunda mano."),
        ("{F} ¿Cuántas premisas tiene el argumento de la columna? Escribe el número.", "2", "Son dos ideas de partida antes del «por lo tanto»."),
        ("abc", "{F} ¿Cuál es la conclusión del argumento?", "El reloj demuestra desconfianza", "Todo control demuestra desconfianza", "El reloj es un control", "Aparece después de «por lo tanto» y se desprende de las premisas."),
        ("abc", "{F} ¿Qué premisa conviene discutir porque generaliza demasiado?", "Todo control demuestra desconfianza", "El reloj es un tipo de control", "El jefe anunció el nuevo reloj", "La palabra «todo» no admite excepciones, como controles de seguridad."),
        ("abc", "{F} ¿Qué expresión de la columna es valorativa?", "pésima idea", "reloj de control", "la gente", "«Pésima» juzga; no describe algo que se pueda medir."),
        ("abc", "¿Cuál de estas frases es un hecho comprobable?", "La reunión duró cuarenta minutos", "La reunión fue demasiado aburrida", "El anuncio cayó muy mal", "La duración se puede medir o revisar en el acta."),
        ("abc", "¿Qué frase nombra la misma medida con una palabra más neutra que «vigilancia»?", "registro de asistencia", "persecución del personal", "espionaje en la entrada", "«Registro» describe la acción sin sugerir mala intención."),
        ("ab", "En Lengua y Literatura: ¿qué diferencia una opinión de un argumento?", "El argumento da razones que apoyan la postura", "El argumento se dice en voz más alta", "Una opinión sola afirma; el argumento la sostiene con razones."),
        ("abc", "«Llovió toda la noche. Cuando llueve así, la calle se inunda. Entonces ___». ¿Qué conclusión corresponde?", "es probable que la calle esté inundada", "nunca volverá a llover", "todas las ciudades están inundadas", "La conclusión se limita a lo que permiten las dos premisas."),
        ("abc", "Un testigo y un acta no coinciden en la hora de un anuncio. ¿Qué es razonable?", "Buscar un tercer apoyo y señalar la diferencia", "Quedarse con el testigo porque habla con seguridad", "Descartar toda la reunión como inventada", "La contradicción se informa y se intenta resolver con más evidencia."),
        ("abc", "«Mi cuñado compró ese celular y falló. Todos esos celulares fallan». ¿Qué problema tiene?", "Un solo caso no permite afirmar algo de todos", "Un familiar nunca puede servir como fuente", "No dice de qué color era el aparato comprado", "La conclusión es mucho más amplia que la evidencia."),
        ("abc", "{F} Si quisieras saber qué se acordó exactamente, ¿qué documento pedirías?", "El acta original de la reunión", "Otra columna de opinión", "Un mensaje sin firma", "El acta es el registro directo de los acuerdos."),
    ],
    ctx=("abc", "En la junta de vecinos alguien cuenta lo que «le dijeron» sobre una obra. ¿Qué pides para tener una fuente primaria?", "El documento oficial de la obra", "Que lo repita otra persona del grupo", "Un resumen hecho por un tercero", "El documento original permite comprobar sin intermediarios."),
    sc=[("En un texto argumentativo, ¿qué es una premisa?", "Una idea de partida de un razonamiento", "Sobre las premisas se apoya la conclusión que se saca."),
        ("En Lengua y Literatura: ¿para qué mirar la selección léxica?", "Para notar la intención o valoración del autor", "Las palabras elegidas pueden inclinar al lector sin dar razones."),
        ("¿Un resumen de un informe es fuente primaria o secundaria?", "Secundaria", "El resumen cuenta lo que dice otro documento original.")],
    op=("Reescribe la columna C en dos oraciones con palabras neutras y agrega una razón que se pueda comprobar, a favor o en contra del reloj. {F}",
        "El reloj de control registrará las entradas y salidas. Conviene revisar quién podrá ver esos registros, porque son datos del personal.",
        ["usa palabras sin insultos ni juicios extremos", "incluye una razón comprobable", "no inventa hechos de la reunión"],
        ["dos o tres oraciones"],
        ["cambiar solo una palabra", "dar la opinión sin razón"],
        "Pregunta: «¿Cómo podría alguien comprobar tu razón?»."),
    reinforce="Escribe dos premisas y una conclusión sobre una decisión de tu semana.",
    extend="Elige tres palabras que suenen a juicio y escribe para cada una una alternativa neutra.",
)

# ============================================================ clase 3
F3 = ("Pregunta de investigación (de ejemplo): «¿Conviene instalar un punto de reciclaje en el pasaje?». "
      "Fuente A: guía de la municipalidad de ejemplo, de este año: indica que un punto se autoriza si un grupo vecinal se hace cargo del aseo. "
      "Fuente B: folleto de una empresa que vende contenedores: «Nuestros contenedores resuelven toda la basura del barrio». "
      "Fuente C: encuesta de la directiva vecinal, de hace un mes: 18 de 30 hogares dicen que separarían residuos.")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo se evalúan fuentes para responder una pregunta concreta.",
    prior=["Distingo fuente primaria y secundaria.", "Reconozco premisas y conclusiones.", "Noto palabras que exageran."],
    explain=[
        "El primer paso es escribir el propósito y la pregunta. El segundo, reunir al menos dos o tres fuentes de origen distinto. El tercero, evaluarlas con cuatro preguntas: quién la produce, cuándo, para qué y con qué apoyo.",
        "La pregunta «para qué» descubre intereses. Quien vende un producto puede dar datos útiles, pero busca que compres. Eso no vuelve falso todo lo que dice; obliga a confirmar sus afirmaciones en otra parte.",
        "El cuarto paso es registrar en una tabla lo que cada fuente aporta y sus límites. El quinto es responder la pregunta con una conclusión del tamaño de la evidencia: si solo hay datos de un pasaje, no se habla de toda la comuna.",
    ],
    vocab=[("interés", "beneficio que alguien puede obtener con lo que dice"), ("vigencia", "que una información todavía vale"), ("contrastar", "comparar fuentes para ver en qué coinciden o difieren"), ("límite", "lo que una fuente no permite saber")],
    worked=[
        ("Evaluar un folleto", "Folleto (inventado) de una academia: «Con nosotros todos encuentran trabajo».", ["Quién: la academia que cobra el curso.", "Para qué: atraer inscripciones.", "Apoyo: no entrega cifras ni método."], "Sirve para conocer la oferta, no para probar que todos encuentran trabajo"),
        ("Concluir sin exagerar", "Dato (inventado): 12 de 20 personas del turno prefieren entrar más temprano.", ["La cifra describe a ese turno.", "No dice nada de otras empresas."], "En este turno, la mayoría consultada prefiere entrar más temprano"),
    ],
    mistakes=[("Descartar una fuente solo porque tiene un interés.", "Puede traer datos ciertos que conviene confirmar.", "Anota el interés y contrasta."),
              ("Usar una sola fuente para responder todo.", "Cada fuente tiene límites que otra puede cubrir.", "Reúne fuentes de origen distinto.")],
    T=[
        ("abc", "{F} ¿Qué fuente informa las condiciones para autorizar el punto?", "La Fuente A", "La Fuente B", "La Fuente C", "La guía municipal señala el requisito del grupo a cargo del aseo."),
        ("abc", "{F} ¿Qué fuente tiene un interés comercial evidente?", "La Fuente B", "La Fuente A", "La Fuente C", "La empresa vende los contenedores que recomienda."),
        ("=", "{F} Según la Fuente C, ¿cuántos hogares encuestados no dijeron que separarían residuos?", "30 - 18", "Se restan los que sí respondieron al total de hogares."),
        ("=", "{F} ¿Qué porcentaje de los hogares encuestados dice que separaría residuos?", "18 * 100 / 30", "Dieciocho de treinta equivale a seis de cada diez.", "%"),
        ("abc", "{F} ¿Cuál es un límite de la Fuente C?", "Muestra lo que dicen que harían, no lo que harán", "No indica cuántos hogares respondieron la consulta", "Es poco válida porque la hizo gente del pasaje", "Una intención declarada puede no cumplirse después."),
        ("abc", "{F} ¿Qué palabra de la Fuente B exagera el alcance?", "toda", "contenedores", "barrio", "Prometer resolver «toda la basura» no está respaldado."),
        ("abc", "¿Cuál es el primer paso del método de esta clase?", "Escribir el propósito y la pregunta", "Redactar la conclusión final", "Elegir la fuente más larga", "La pregunta guía qué fuentes se buscan después."),
        ("abc", "Una guía de trámite no tiene fecha y menciona una oficina que ya cerró. ¿Qué problema muestra?", "Puede no estar vigente", "Es una opinión personal", "Es una fuente primaria perfecta", "El dato de la oficina cerrada indica que quedó desactualizada."),
        ("abc", "{F} ¿Qué dos fuentes conviene usar para decidir con más apoyo?", "A y C: requisitos y disposición de los hogares", "Solo B, porque describe bien los contenedores", "B y otro folleto de la empresa, para confirmar", "Cubren aspectos distintos y no buscan vender."),
        ("abc", "{F} ¿Qué conclusión corresponde a la evidencia?", "Puede convenir si un grupo asume el aseo; hay disposición en varios hogares", "Conviene con total seguridad y terminará con la basura de todo el pasaje en pocos días", "No conviene porque nadie quiere separar", "Reconoce el requisito y la disposición sin prometer de más."),
        ("abc", "{F} ¿Qué dato falta averiguar antes de decidir?", "Quiénes se harán cargo del aseo del punto", "El color preferido de los contenedores", "La edad de quien escribió el folleto", "Sin responsables no se cumple el requisito de la guía."),
        ("abc", "Una fuente de la empresa trae las medidas de un contenedor. ¿Cómo la tratas?", "La uso para las medidas y confirmo sus promesas aparte", "La descarto por completo, porque quien vende nunca dice la verdad", "La creo entera porque da números", "Un dato técnico sirve, pero las promesas requieren otro apoyo."),
        ("abc", "«Como hay muchos hogares dispuestos aquí, toda la ciudad reciclará». ¿Qué falla?", "Extiende un dato de un pasaje a toda la ciudad", "Usa una cifra de hogares dentro del razonamiento", "Habla del reciclaje en futuro y no en presente", "La conclusión supera por mucho a la evidencia."),
    ],
    ctx=("abc", "Tu sindicato quiere pedir un casillero nuevo y encuentra solo el catálogo de un vendedor. ¿Qué agregarías?", "Una consulta al personal y las reglas internas sobre casilleros", "Un segundo catálogo del mismo vendedor, para confirmar los precios y las medidas que ofrece", "Una foto del vendedor", "Se necesitan fuentes de origen distinto para contrastar."),
    sc=[("¿Cuáles son las cuatro preguntas para evaluar una fuente?", "Quién, cuándo, para qué y con qué apoyo", "Revisan origen, vigencia, intención y respaldo de lo afirmado."),
        ("En Lengua y Literatura: ¿qué es contrastar?", "Comparar fuentes para ver coincidencias y diferencias", "Contrastar permite descubrir errores o vacíos de una sola fuente."),
        ("¿De qué tamaño debe ser una conclusión?", "Del tamaño de la evidencia", "No se afirma más de lo que muestran los datos.")],
    op=("Haz una tabla con las fuentes A, B y C y las columnas quién, para qué y límite. Luego responde la pregunta de investigación en dos oraciones. {F}",
        "A: municipalidad, informar requisitos, no dice si hay vecinos dispuestos. B: empresa, vender, no prueba su promesa. C: directiva, consultar, son intenciones. Respuesta: puede convenir si un grupo asume el aseo; varios hogares dicen que separarían.",
        ["tres filas completas", "cada límite sale de la ficha", "la respuesta menciona la condición del aseo"],
        ["tabla y respuesta"],
        ["confundir interés con falsedad", "concluir sin condiciones"],
        "Pregunta: «¿Qué parte de tu respuesta se apoya en cada fuente?»."),
    reinforce="Aplica las cuatro preguntas a un folleto o aviso que recuerdes, sin copiar datos personales.",
    extend="Propón una cuarta fuente para esta pregunta y explica qué vacío cubriría.",
)

# ============================================================ clase 4
F4 = ("Pregunta (de ejemplo): «¿Qué hacer con las pantallas durante la colación en el taller?». "
      "Nota 1, crónica sin firma de un sitio de entretención: «Expertos aseguran que el celular destruye la mente». No nombra a ningún experto. "
      "Nota 2, informe interno de prevención, de este año: en seis meses se anotaron 4 tropiezos de personas que caminaban mirando el celular en la zona de máquinas. "
      "Nota 3, opinión de un trabajador: «En la colación uso el teléfono para hablar con mis hijos; quitarlo sería injusto».")

build(
    O, 4, F4,
    use="Hoy practico con apoyo cómo evaluar tres fuentes muy distintas sobre un asunto del trabajo.",
    prior=["Conozco las cuatro preguntas de evaluación.", "Distingo hecho de opinión.", "Sé que la conclusión no debe exagerar."],
    explain=[
        "Practiquemos juntos. La expresión «expertos aseguran» parece un apoyo, pero si no se sabe quiénes son, no se puede comprobar. Se llama apelar a una autoridad sin identificarla. Un nombre, un cargo y un documento permitirían revisar la afirmación.",
        "Un registro de incidentes sirve para lo que registra: cuántas veces pasó algo, dónde y cuándo. No dice por sí solo qué ocurre en otros lugares ni durante la colación, si los tropiezos fueron en otro momento.",
        "Una opinión personal es evidencia de una necesidad o experiencia. No representa a todo el equipo, pero muestra algo que una buena solución debe considerar. Por eso cada fuente aporta una pieza distinta.",
    ],
    vocab=[("autoridad identificada", "persona o entidad que se nombra y se puede consultar"), ("registro", "anotación ordenada de hechos ocurridos"), ("testimonio", "relato de la experiencia propia"), ("representar", "valer como muestra de un grupo mayor")],
    worked=[
        ("Revisar una apelación a expertos", "Frase (inventada): «Los científicos dicen que el café es malísimo».", ["No dice qué científicos ni dónde.", "«Malísimo» es un juicio sin medida."], "No es un apoyo comprobable: hay que pedir la fuente"),
        ("Usar bien un testimonio", "Frase (inventada): «A mí el turno largo me deja sin dormir».", ["Muestra la experiencia de una persona.", "No dice lo que vive el resto."], "Sirve para plantear una pregunta al equipo, no para afirmar algo de todos"),
    ],
    mistakes=[("Dar más valor a la frase más alarmante.", "El tono fuerte no agrega pruebas.", "Busca nombres, datos y método."),
              ("Mezclar la zona de máquinas con la colación.", "Son momentos y lugares que pueden ser distintos.", "Mira de qué situación habla cada dato.")],
    T=[
        ("abc", "{F} ¿Qué nota carece de autor y no identifica a sus expertos?", "La Nota 1", "La Nota 2", "La Nota 3", "La crónica no tiene firma ni nombra a quienes cita."),
        ("{F} ¿Cuántos tropiezos anota el informe en seis meses? Escribe el número.", "4", "La Nota 2 registra cuatro tropiezos en ese período."),
        ("abc", "{F} ¿Qué es la Nota 3?", "Un testimonio con una opinión", "Un registro de incidentes", "Un estudio con expertos", "La persona cuenta su experiencia y juzga que sería injusto."),
        ("abc", "{F} ¿Qué verbo de la Nota 1 suena más extremo?", "destruye", "aseguran", "nombra", "«Destruye» sugiere un daño total que no se demuestra."),
        ("abc", "{F} ¿Sobre qué lugar informa la Nota 2?", "La zona de máquinas", "El comedor de la colación", "Las casas del personal", "El informe ubica los tropiezos junto a las máquinas."),
        ("abc", "{F} ¿Qué necesidad hace visible la Nota 3?", "Comunicarse con la familia en la colación", "Caminar rápido entre las máquinas", "Tener un teléfono más nuevo", "La persona usa ese rato para hablar con sus hijos."),
        ("abc", "{F} ¿Qué propuesta usa a la vez las Notas 2 y 3?", "No usar el celular al caminar entre máquinas y permitirlo sentado en la colación", "Prohibir todo teléfono en cualquier momento y lugar, incluida la colación en el comedor", "Permitirlo en toda la planta sin condiciones", "Atiende el riesgo registrado y la necesidad de comunicación."),
        ("abc", "{F} ¿Para qué sirve la Nota 1 en esta investigación?", "Casi nada: no permite comprobar lo que afirma", "Para probar que existe un daño mental", "Para contar los incidentes del taller", "Sin autor ni expertos no aporta evidencia sobre la pregunta."),
        ("abc", "¿Qué dato permitiría comprobar una frase como «un estudio demuestra»?", "El nombre del estudio, sus autores y el año", "El número de veces que se compartió", "El color del titular", "Con esos datos se puede buscar y leer el estudio."),
        ("abc", "{F} Alguien dice: «El informe demuestra que usar el celular sentado es peligroso». ¿Es correcto?", "No: registra tropiezos al caminar, no uso sentado", "Sí, porque el informe de prevención registra todo uso del celular en el taller", "Sí: lo confirma el trabajador", "El dato se refiere a otra conducta."),
        ("abc", "{F} ¿Qué pregunta ayudaría a saber si la Nota 3 representa al equipo?", "¿Cuántas personas usan la colación para comunicarse?", "¿Qué marca y modelo de teléfono prefiere usar cada persona?", "¿Quién escribió la crónica?", "Consultar a más personas muestra si la experiencia es común."),
        ("abc", "Cuatro tropiezos en seis meses: ¿qué afirmación es prudente?", "Hubo incidentes que conviene prevenir", "Casi todo el personal se ha caído", "No existe ningún riesgo", "La cifra muestra que ocurrió, sin decir proporciones."),
        ("abc", "¿Qué haces si la evidencia no alcanza para responder?", "Lo digo y propongo qué dato falta buscar", "Completo el vacío con lo que me parece probable", "Respondo según la nota que suene más alarmante", "Reconocer un vacío es parte de investigar con honestidad."),
    ],
    ctx=("abc", "En la reunión alguien dice «todos saben que las pantallas bajan el rendimiento». ¿Qué respuesta ayuda?", "Preguntar en qué dato se basa y si es de este taller", "Asentir, porque es una idea que se escucha en muchas partes", "Responder que solo lo dice por mala voluntad con el equipo", "Pedir el apoyo concreto permite evaluar la afirmación sin atacar."),
    sc=[("¿Por qué «expertos dicen» no basta?", "Porque no se sabe quiénes ni cómo comprobarlo", "Una autoridad sin identificar no se puede revisar."),
        ("En Lengua y Literatura: ¿qué aporta un testimonio?", "La experiencia o necesidad de una persona", "Muestra algo real, pero no representa a todos."),
        ("¿Qué limita a un registro de incidentes?", "Solo informa de lo anotado, en ese lugar y período", "Fuera de esa situación no permite concluir.")],
    op=("Escribe un mensaje de cuatro oraciones a tu equipo con una propuesta sobre el celular, usando la Nota 2 y la Nota 3 y explicando por qué no usas la Nota 1. {F}",
        "Propongo no usar el celular al caminar entre máquinas, porque se anotaron cuatro tropiezos. En la colación se podrá usar sentado, ya que hay quien habla con su familia. No uso la crónica porque no nombra a sus expertos. Conviene preguntar al resto antes de decidir.",
        ["usa dos fuentes con datos correctos", "explica el descarte de la Nota 1", "la propuesta no exagera"],
        ["cuatro oraciones"],
        ["usar la Nota 1 como prueba", "inventar cifras"],
        "Pregunta: «¿Qué nota apoya cada parte de tu propuesta?»."),
    reinforce="Cambia una frase alarmante inventada por una versión medida y comprobable.",
    extend="Diseña dos preguntas de consulta al personal que no sugieran la respuesta.",
)

# ============================================================ clase 5
F5 = ("Caso (inventado): una comunidad debate instalar cámaras en la entrada del condominio. "
      "Documento 1, registro de conserjería del último año: 3 robos de bicicletas, todos en el estacionamiento trasero. "
      "Documento 2, cotización de una empresa instaladora: «Con cámaras en la entrada, cero delitos». "
      "Documento 3, reglamento interno de ejemplo: toda cámara debe avisarse con un letrero y se debe acordar quién ve las imágenes.")

build(
    O, 5, F5,
    use="Hoy aplico la evaluación de fuentes a una decisión de comunidad donde hay dinero y privacidad en juego.",
    prior=["Sé evaluar autor, fecha, propósito y apoyo.", "Reconozco promesas exageradas.", "Puedo proponer algo según la evidencia."],
    explain=[
        "En una decisión colectiva las fuentes deben conectarse con la pregunta exacta. Aquí no basta preguntar si las cámaras sirven: hay que preguntar dónde ocurrió el problema, qué solución lo atiende y qué reglas se deben respetar.",
        "Una relación entre ideas puede ser de causa, condición o contraste. «Como los robos fueron atrás, una cámara en la entrada podría no verlos» une un hecho con una consecuencia. Revisa que el conector exprese la relación que de verdad existe. Una premisa oculta es una idea no dicha que une el dato con la conclusión: conviene escribirla y comprobarla.",
        "El uso ético de la información incluye cuidar a las personas. Los registros pueden citar hechos sin publicar nombres. Para dudas sobre normas de privacidad, conviene consultar a la institución correspondiente según la norma vigente.",
    ],
    vocab=[("privacidad", "derecho a decidir quién conoce asuntos propios"), ("cotización", "propuesta de precio y condiciones de quien vende"), ("conector", "palabra que une ideas y muestra su relación"), ("pertinente", "que sirve para la pregunta que se investiga")],
    worked=[
        ("Conectar un dato con la propuesta", "Dato (inventado): las goteras aparecen solo en el último piso.", ["Ubico el problema: último piso.", "Evalúo la propuesta de pintar la entrada: no lo atiende."], "Como las goteras están arriba, pintar la entrada no las resuelve"),
        ("Citar sin exponer a nadie", "Registro (inventado) que incluye el nombre del afectado.", ["El dato útil es el hecho, el lugar y la fecha.", "El nombre no ayuda a decidir."], "Informo el hecho sin el nombre"),
    ],
    mistakes=[("Aceptar «cero delitos» porque viene en un documento formal.", "Es una promesa de quien vende y no se puede garantizar.", "Pide evidencia y compara con el registro."),
              ("Olvidar las reglas al evaluar una solución.", "Una medida puede ser útil y aun así requerir condiciones.", "Revisa el reglamento como fuente.")],
    T=[
        ("abc", "{F} ¿Dónde ocurrieron los robos registrados?", "En el estacionamiento trasero", "En la entrada principal", "En los departamentos", "El registro sitúa los tres robos en la parte trasera."),
        ("abc", "{F} ¿Qué documento promete más de lo que puede asegurar?", "El Documento 2", "El Documento 1", "El Documento 3", "Nadie puede garantizar que no habrá ningún delito."),
        ("abc", "{F} ¿Qué exige el reglamento de ejemplo?", "Avisar con letrero y acordar quién ve las imágenes", "Publicar las grabaciones en el grupo de la comunidad", "Instalar una cámara en cada acceso del condominio", "Son las dos condiciones que enumera el Documento 3."),
        ("abc", "{F} ¿Qué relación hay entre el Documento 1 y la propuesta de cámara en la entrada?", "La cámara propuesta no apunta al lugar donde hubo robos", "El registro confirma que la entrada es el problema", "El registro prohíbe usar cámaras", "El lugar vigilado y el lugar del problema no coinciden."),
        ("abc", "{F} Completa: «Los robos fueron atrás; ___, conviene revisar la ubicación de la cámara».", "por lo tanto", "sin embargo", "por ejemplo", "La segunda idea es consecuencia de la primera."),
        ("abc", "{F} ¿Qué documento es un registro de hechos?", "El Documento 1", "El Documento 2", "Ninguno de los tres", "La conserjería anotó lo que ocurrió durante el año."),
        ("abc", "{F} ¿Qué alternativa respeta las tres fuentes?", "Evaluar una cámara atrás, con letrero y acuerdo sobre las imágenes", "Instalar en la entrada, porque la cotización promete que no habrá más delitos", "Compartir las imágenes con todos para mayor control", "Atiende el lugar, cumple el reglamento y no promete de más."),
        ("abc", "¿Cómo informarías un robo sin dañar la privacidad?", "Con lugar y fecha, sin nombre de la persona afectada", "Con el nombre completo y el departamento de la persona afectada", "Con una foto de quien lo sufrió", "El hecho ayuda a decidir; la identidad no es necesaria."),
        ("abc", "{F} ¿Qué dato falta para comparar costos y alternativas?", "Cuánto cuestan otras medidas, como mejorar la luz atrás", "El nombre y los años de experiencia de la persona que instala", "El horario del conserje de otro edificio", "Para decidir hay que comparar opciones que atiendan el problema."),
        ("abc", "{F} ¿Por qué la cotización no es suficiente como única fuente?", "Quien la hace gana si se aprueba la instalación", "Está escrita aparte del registro de la conserjería", "No trae dibujos ni fotos de las cámaras que ofrece", "El interés comercial exige contrastar sus afirmaciones."),
        ("abc", "Alguien razona: «Hubo robos; luego, cualquier cámara los evitará». ¿Qué premisa oculta es dudosa?", "Que toda cámara sirve sin importar dónde esté", "Que durante el año hubo robos registrados", "Que las cámaras sirven para grabar imágenes", "Esa idea no dicha es la que une el dato con la conclusión y no está probada."),
        ("abc", "¿Cuál frase usa léxico más preciso para un informe?", "Se registraron tres robos de bicicletas", "Esto es una ola de delincuencia terrible", "Nadie está a salvo en ningún lado", "Da cantidad y tipo de hecho sin alarmar."),
        ("abc", "{F} ¿Qué harías ante una duda sobre las reglas de grabación?", "Consultar a la institución competente según la norma vigente", "Preguntar solamente a la empresa que vende las cámaras, porque conoce el tema", "Decidirlo según el mensaje más votado", "Las reglas se confirman con quien tiene competencia."),
    ],
    ctx=("abc", "En tu lugar de trabajo proponen un reloj de huella porque «así nadie llegará tarde». ¿Qué investigarías primero?", "Cuántos atrasos hay hoy y cómo se cuidarían esos datos", "Cuál de los relojes disponibles tiene el diseño más moderno", "Quién llegó tarde, para publicarlo", "Primero se mide el problema y se revisa el cuidado de los datos."),
    sc=[("¿Qué significa que una fuente sea pertinente?", "Que sirve para la pregunta investigada", "Un dato cierto puede no servir para lo que se quiere decidir."),
        ("En Lengua y Literatura: ¿qué conector expresa consecuencia?", "Por lo tanto", "Introduce lo que se desprende de una idea anterior."),
        ("¿Qué cuidas al citar registros con personas?", "No exponer datos que no sean necesarios", "El uso ético de la información protege a quienes aparecen.")],
    op=("Redacta un informe de cinco oraciones para la asamblea: problema, evidencia, reparo a la cotización, condición del reglamento y propuesta. {F}",
        "El problema son los robos de bicicletas. El registro anota tres en el estacionamiento trasero. La cotización promete cero delitos, algo que no puede asegurar. Toda cámara requiere letrero y acuerdo sobre las imágenes. Propongo evaluar la zona trasera y comparar con mejorar la luz.",
        ["incluye las cinco partes", "cita bien los datos", "no promete resultados"],
        ["informe de cinco oraciones"],
        ["repetir la promesa de la empresa", "olvidar la privacidad"],
        "Pregunta: «¿Tu propuesta atiende el lugar donde ocurrió el problema?»."),
    reinforce="Escribe tres oraciones con «porque», «por lo tanto» y «sin embargo» sobre el caso.",
    extend="Planifica una investigación breve sobre un problema de tu entorno: pregunta, dos fuentes y un cuidado ético.",
)

# ============================================================ clase 6
F6 = ("Informe de un grupo (inventado). Pregunta: «¿Los turnos rotativos afectan el descanso en nuestra bodega?». "
      "«Preguntamos a 5 amigos del mismo turno. Los 5 dijeron dormir mal. Además, un video decía que los turnos arruinan la vida. "
      "Conclusión: está demostrado que los turnos rotativos enferman a todos los trabajadores del país».")

build(
    O, 6, F6,
    use="Hoy reviso una investigación con errores, compruebo lo que he logrado y decido qué practicar.",
    prior=["Sé formular preguntas de investigación.", "Evalúo fuentes con cuatro preguntas.", "Distingo premisas, conclusión y exageración."],
    explain=[
        "Revisar una investigación es preguntarse si la conclusión se sigue de la evidencia. Tres puntos ayudan: a quiénes se consultó, qué fuentes se usaron y qué tan grande es lo que se afirma.",
        "Consultar solo a amigos de un turno puede inclinar el resultado, porque se parecen entre sí. Un video sin autor conocido no sostiene una afirmación de salud. Y pasar de cinco personas a todo un país es generalizar sin base.",
        "Corregir no es botar el trabajo. Se puede escribir una conclusión modesta y proponer pasos: consultar a personas de todos los turnos, usar documentos con autor y fecha y, si hay molestias de salud, derivar a un centro de salud.",
    ],
    vocab=[("muestra", "grupo consultado para conocer algo de un grupo mayor"), ("sesgo", "inclinación que hace ver solo una parte"), ("generalizar", "afirmar de muchos lo que se vio en pocos"), ("autoevaluación", "revisar el propio avance con criterios")],
    worked=[
        ("Detectar un sesgo", "«Preguntamos en la fila del casino si el casino es bueno; casi todos dijeron que sí».", ["Quienes no lo usan quedaron fuera.", "La respuesta se inclina a favor."], "La muestra deja fuera a quienes no van"),
        ("Ajustar una conclusión", "«Dos vecinas se quejan del ruido: toda la ciudad es ruidosa».", ["La evidencia son dos personas de un lugar.", "Reduzco el alcance."], "Dos vecinas consultadas dicen que les molesta el ruido en su sector"),
    ],
    mistakes=[("Decir «está demostrado» tras pocas respuestas.", "Pocas respuestas parecidas no prueban una regla general.", "Usa «en este grupo» o «según lo consultado»."),
              ("Creer que revisar es solo corregir ortografía.", "También se revisa si las razones sostienen la conclusión.", "Lee primero las ideas y después la forma.")],
    T=[
        ("{F} ¿A cuántas personas consultó el grupo? Escribe el número.", "5", "El informe dice que preguntaron a cinco amigos."),
        ("abc", "{F} ¿Qué tienen en común las personas consultadas?", "Son amigas del grupo y del mismo turno", "Son personas de todos los turnos", "Son especialistas en temas de sueño", "El informe indica que eran amigos de un mismo turno."),
        ("abc", "{F} ¿Qué fuente del informe no permite identificar a su autor?", "El video", "La pregunta inicial", "La conclusión", "El video se menciona sin decir quién lo hizo."),
        ("abc", "{F} ¿Cuál es el error principal de la conclusión?", "Generaliza de cinco personas a todo el país", "Usa la palabra «turnos» al responder", "Responde la pregunta en una sola oración", "El alcance de la afirmación supera la evidencia."),
        ("abc", "{F} ¿Qué sesgo tiene la muestra?", "Deja fuera a quienes trabajan en otros turnos", "Mezcla las respuestas de demasiados turnos", "Consulta a personas que el grupo no conoce", "Sin otros turnos no se puede comparar."),
        ("abc", "{F} ¿Qué conclusión es adecuada?", "Los cinco consultados de ese turno dicen dormir mal", "Los turnos rotativos enferman a todas las personas que trabajan en el país", "Nadie en la bodega duerme mal", "Se limita a quienes respondieron y a lo que dijeron."),
        ("abc", "{F} ¿Qué mejora permitiría comparar?", "Consultar a personas de todos los turnos", "Preguntar de nuevo a los mismos cinco", "Buscar videos parecidos", "Comparar turnos muestra si la diferencia existe."),
        ("abc", "¿Qué pregunta de consulta no sugiere la respuesta?", "¿Cómo describirías tu descanso esta semana?", "¿Verdad que el turno te deja pésimo?", "¿No crees que dormimos muy mal?", "La primera deja libre la respuesta."),
        ("abc", "{F} Una persona consultada cuenta que le duele la cabeza hace semanas. ¿Qué corresponde?", "Sugerir que consulte en su centro de salud, sin diagnosticar", "Anotar en el informe que el turno rotativo le causó una enfermedad", "Recomendarle un remedio de un video", "El informe no puede diagnosticar; eso corresponde a profesionales."),
        ("abc", "{F} ¿Qué premisa necesitaría la conclusión del grupo para sostenerse y no está probada?", "Que esos cinco representan a todo el país", "Que existen los turnos rotativos", "Que alguien vio un video", "Sin esa premisa, el salto de cinco a todos no se justifica."),
        ("abc", "¿Qué título es más fiel a la evidencia?", "Cómo describen su descanso cinco personas de un turno", "Los turnos rotativos destruyen la salud de toda la gente de Chile", "Prueba definitiva contra los turnos", "Anuncia el alcance real del trabajo."),
        ("abc", "Si encuentras un dato que contradice tu idea inicial, ¿qué haces?", "Lo incluyo y reviso mi conclusión", "Lo omito para no confundir", "Lo cambio para que coincida", "La honestidad exige informar también lo que no calza."),
        ("abc", "{F} ¿Cuál es una buena meta siguiente para el grupo?", "Reunir respuestas de cada turno y un documento con autor y fecha", "Repetir la misma conclusión con letras más grandes y colores llamativos", "Sumar más palabras fuertes", "Mejora la muestra y las fuentes, que eran las debilidades."),
    ],
    ctx=("abc", "Antes de enviar un informe a tu jefatura notas la frase «todos están descontentos». Consultaste a 4 de 40. ¿Qué escribes?", "Cuatro de cuarenta personas consultadas dicen estar descontentas", "Todo el personal está muy descontento, como ya se sabe desde hace bastante tiempo", "Nadie más importa para este informe", "Informa la cantidad real y no atribuye opiniones a quienes no hablaron."),
    sc=[("En Lengua y Literatura: ¿qué es generalizar sin base?", "Afirmar de muchos lo visto en muy pocos", "La conclusión queda más grande que la evidencia."),
        ("¿Qué revisas primero en una investigación?", "Si la evidencia sostiene la conclusión", "Una conclusión sin apoyo no mejora con buena ortografía."),
        ("¿Qué haces con un video sin autor conocido?", "No lo uso como prueba", "Sin autor no se puede evaluar quién afirma ni cómo lo sabe.")],
    op=("Corrige el informe del grupo: escribe una nueva conclusión y dos pasos siguientes. Termina diciendo qué te resulta claro y qué quieres repasar sobre evaluar fuentes. {F}",
        "Conclusión: cinco personas de un turno dicen dormir mal; no sabemos qué pasa en los otros. Pasos: consultar a todos los turnos y buscar un documento con autor y fecha. Me resulta claro revisar el alcance; quiero repasar cómo reconocer un sesgo.",
        ["conclusión limitada a la evidencia", "dos pasos concretos", "una fortaleza y un aspecto por repasar"],
        ["texto de cinco o seis oraciones"],
        ["mantener «todos los trabajadores del país»", "proponer pasos vagos"],
        "Pregunta: «¿Qué palabra de tu conclusión marca su alcance?»."),
    reinforce="Marca en una afirmación tuya la palabra que generaliza y cámbiala por una más precisa.",
    extend="Haz una lista de cotejo de cinco puntos para revisar cualquier investigación antes de compartirla.",
)
