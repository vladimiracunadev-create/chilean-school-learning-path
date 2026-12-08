"""Lengua y Literatura EPJA Media Nivel 2, módulo 3: OAD-11, escribir un comentario con la propia postura sobre un texto analizado. Columnas y textos inventados."""
from __future__ import annotations

from epja_leli_nm2_c_common import build

O = "EPJA-LELI-NM2-OAD-11"

F1 = ("Titular y bajada (inventados) del periódico comunal «El Faro»: «Biblioteca del barrio abrirá hasta las 22:00. Medida busca que trabajadores puedan usarla; algunos vecinos temen ruidos». "
      "Opiniones recogidas: Ximena, cajera: «Salgo a las 20:00, antes era imposible ir». Don Aurelio, vecino del frente: «A esa hora quiero descansar».")

F2 = ("Columna (inventada) de Daniela Poblete, bibliotecaria, en «El Faro»: «Una biblioteca que cierra cuando la gente sale de trabajar atiende a pocos. Abrir hasta las 22:00 es devolverle un espacio a quienes sostienen el barrio durante el día. "
      "Es cierto que habrá más movimiento; por eso proponemos sala silenciosa y salida ordenada. Leer no debería ser un privilegio de quien tiene la tarde libre».")

F3 = ("Columna (inventada) de Rodrigo Cea, ingeniero en prevención, en el boletín de una empresa ficticia: «Las pausas activas no son recreo. Diez minutos para mover el cuerpo y mirar lejos de la pantalla ayudan a llegar mejor al final del turno. "
      "Quienes dicen que se pierde producción olvidan que el cansancio también cuesta. Propongo probarlas un mes y preguntar a los equipos».")

F4 = ("Columna (inventada) de Pilar Ayala, comerciante, en «El Faro»: «Cerrar la calle Mayor a los autos los sábados parece lindo, pero ¿quién pensó en los repartos? Mis proveedores llegan ese día. "
      "No me opongo a que las familias paseen: pido un horario de carga antes de las 10:00 y que se pregunte a quienes trabajamos aquí».")

F5 = ("Columna (inventada) de Hernán Vidal, profesor jubilado, en «El Faro»: «Prohibir el celular en la sala de espera del consultorio sería exagerado. El problema no es el aparato, sino el volumen. Un afiche claro y audífonos resuelven más que una prohibición». "
      "Pauta de comentario: 1) presento texto y autor; 2) digo mi postura; 3) doy dos argumentos; 4) considero la otra posición; 5) cierro con propuesta.")

F6 = ("Borrador (inventado) de un comentario de Susana sobre una columna que pide talleres nocturnos en la sede vecinal: «la columna de Marta habla de talleres. yo estoy de acuerdo porque si. Muchos no podemos de dia, muchos trabajamos, muchos no podemos. "
      "Algunos dicen que es caro, pero ellos no saben nada. Entonces, sin embargo, hay que hacerlos.»")

build(
    O, 1, F1,
    use="Hoy parto de mis propias opiniones: distingo reaccionar de sostener una postura sobre un asunto de la comunidad.",
    prior=["Opino sobre asuntos del barrio o del trabajo.", "Escucho opiniones distintas.", "Analizo quién habla."],
    explain=[
        "Todos tomamos posición: sobre un turno, un arriendo o una obra en la calle. Una postura es lo que sostienes frente a un tema discutible. Se vuelve más sólida cuando das razones que otros pueden examinar.",
        "Antes de opinar conviene comprender: qué se propone, quiénes se ven afectados y qué se sabe. Dos personas pueden tener buenas razones y llegar a conclusiones distintas porque viven situaciones distintas.",
        "Un comentario es un texto breve que da tu opinión sobre otro texto o hecho. Escribirlo tiene responsabilidad: lo leerán personas reales. Se puede discrepar con firmeza sin insultar ni inventar datos.",
    ],
    vocab=[("postura", "lo que sostienes sobre un tema discutible"), ("argumento", "razón que apoya una postura"), ("tema discutible", "asunto que admite posiciones distintas"), ("comentario", "texto que opina sobre otro texto o hecho")],
    worked=[
        ("Pasar de reacción a postura", "«¡Qué mala idea!» sobre subir una cuota.", ["Nombro qué idea y qué sostengo.", "Agrego un porqué comprobable."], "No conviene subir la cuota ahora, porque no se ha informado en qué se gastará"),
        ("Considerar a otros", "Propuesta: cambiar el día de la feria.", ["Pregunto a quiénes afecta.", "Feriantes y compradores pueden necesitar días distintos."], "La postura debe considerar a ambos grupos"),
    ],
    mistakes=[("Opinar sin haber entendido la propuesta.", "Se discute algo que nadie planteó.", "Resume la propuesta en una línea antes de opinar."),
              ("Creer que «es mi opinión» basta como razón.", "No permite que otros la evalúen.", "Agrega un porqué apoyado en hechos o experiencia.")],
    T=[
        ("abc", "{F} ¿Qué se propone?", "Abrir la biblioteca hasta las 22:00", "Cerrar la biblioteca a las 20:00", "Construir una biblioteca nueva", "El titular anuncia la extensión del horario."),
        ("{F} ¿A qué hora sale de trabajar Ximena?", "20:00", "Ella misma señala que sale a las ocho de la noche."),
        ("abc", "{F} ¿Cuál es el tema discutible?", "Si conviene extender el horario", "Si la biblioteca tiene libros", "Si Ximena es cajera", "Admite posiciones distintas, como muestran las opiniones."),
        ("abc", "{F} ¿Qué razón apoya la postura de Ximena?", "Con el horario anterior no podía asistir", "Los libros que busca son muy antiguos y escasos", "Vive frente a la biblioteca", "Su razón nace de su horario de trabajo."),
        ("ab", "{F} ¿Cuál es la preocupación de don Aurelio?", "El descanso por los posibles ruidos", "El precio de los libros que se prestan", "Vive al frente y quiere descansar a esa hora."),
        ("abc", "{F} ¿Cuál es una postura con razón?", "«Apoyo la medida porque permite asistir a quienes trabajan de día»", "«La medida me parece lo máximo, es obvio que está buena y punto»", "«Que hagan lo que quieran, me da igual»", "Declara qué sostiene y entrega un porqué examinable."),
        ("abc", "{F} ¿Qué propuesta atiende a las dos opiniones?", "Abrir hasta las 22:00 con sala silenciosa y salida sin ruidos", "Abrir toda la noche con música en la entrada para atraer más público", "Cerrar a las 18:00 para que nadie moleste", "Mantiene el acceso y cuida el descanso."),
        ("{F} ¿Quién vive frente a la biblioteca?", "Don Aurelio", "El texto lo presenta como el vecino del frente."),
        ("abc", "Alguien escribe: «Los que se quejan son unos egoístas». ¿Cuál es el problema?", "Ataca a las personas en vez de responder a su razón", "Es demasiado largo para un comentario", "Usa una palabra relacionada con la biblioteca", "El insulto no discute el argumento del descanso."),
        ("abc", "{F} ¿Qué dato ayudaría a decidir mejor?", "Cuántas personas usarían el horario nuevo y cuánto ruido se produce", "Qué color tendrá la fachada y cuántos estantes nuevos llegarán", "Cuántos años lleva Ximena como cajera", "Permite pesar el beneficio y la molestia."),
        ("ab", "{F} ¿Es posible que Ximena y don Aurelio tengan razones válidas a la vez?", "Sí, porque hablan de necesidades distintas", "No, porque solo una opinión puede tener razones", "Acceso y descanso son intereses legítimos que conviene conciliar."),
        ("abc", "{F} Si tú fueras quien trabaja de noche, ¿qué cambiaría en tu análisis?", "Quizá pedirías también horarios de mañana", "El titular diría otra cosa", "Don Aurelio dejaría de querer descansar", "La propia situación muestra necesidades que el debate omite."),
        ("{F} ¿Cómo se llama la razón que apoya una postura?", "Argumento", "El argumento es el porqué que sostiene lo que se afirma."),
    ],
    ctx=("abc", "En la reunión de apoderados proponen cambiar la hora de reuniones. ¿Qué haces antes de opinar?", "Entender la propuesta y a quiénes afecta", "Votar en contra de inmediato", "Esperar y repetir lo que diga la mayoría", "Comprender primero permite construir una postura propia."),
    sc=[("En Lengua y Literatura: ¿qué es una postura?", "Lo que se sostiene sobre un tema discutible", "Se distingue de una reacción porque puede fundamentarse."),
        ("En Lengua y Literatura: ¿qué convierte una opinión en argumentada?", "Las razones que la apoyan", "Las razones permiten que otros la examinen."),
        ("En Lengua y Literatura: ¿qué conviene hacer antes de opinar?", "Comprender la propuesta y a quién afecta", "Así se discute lo que realmente se plantea.")],
    op=("{F} Escribe tu postura sobre el horario en cuatro a seis líneas: qué sostienes, por qué y qué le responderías a quien piensa distinto.",
        "Apoyo extender el horario, porque quienes salen a las 20:00 hoy quedan fuera. Entiendo el temor al ruido; por eso pediría sala silenciosa y salida ordenada.",
        ["postura clara", "al menos una razón", "considera la otra posición con respeto"],
        ["postura escrita"], ["opinar sin porqué", "descalificar a la otra parte"],
        "Busca la palabra «porque» en tu texto: lo que sigue debe ser una razón y no una repetición."),
    reinforce="Convierte tres reacciones («qué lata», «genial», «no sirve») en posturas con razón.",
    extend="Anota una postura sobre un asunto de tu entorno y la mejor razón de quien opinaría distinto.",
)

build(
    O, 2, F2,
    use="Hoy reconozco en una columna su tesis, sus argumentos y su concesión, con el vocabulario necesario para comentarla.",
    prior=["Distingo postura y razón.", "Analizo enunciador y audiencia.", "Reconozco palabras valorativas."],
    explain=[
        "Una columna de opinión es un texto firmado donde alguien defiende una idea en un medio. La tesis es esa idea principal. Los argumentos son las razones. A menudo la tesis aparece al comienzo o al final.",
        "La concesión reconoce algo de la posición contraria antes de responder: «es cierto que…; por eso…». No es rendirse. Muestra que se pensó en las objeciones y suele volver más confiable al autor.",
        "El posicionamiento de quien escribe se nota en su cargo o experiencia y en sus palabras. «Devolverle un espacio» sugiere que ese espacio ya les pertenecía. Para comentar bien, identifica estas piezas antes de dar tu opinión.",
    ],
    vocab=[("columna", "texto de opinión firmado en un medio"), ("tesis", "idea principal que se defiende"), ("concesión", "reconocer parte de la postura contraria"), ("objeción", "razón en contra de una postura")],
    worked=[
        ("Hallar la tesis", "«El parque debe tener baños. Sin ellos, las familias se van pronto».", ["La primera oración afirma lo que debe hacerse.", "La segunda explica por qué."], "Tesis: el parque debe tener baños"),
        ("Hallar la concesión", "«Cuestan dinero, es verdad; pero su falta también tiene costos».", ["«Es verdad» admite la objeción del gasto.", "«Pero» introduce la respuesta."], "Concede el costo y responde"),
    ],
    mistakes=[("Confundir el tema con la tesis.", "«La biblioteca» es el tema, no lo que se defiende.", "Escribe la tesis como una oración que se pueda discutir."),
              ("Creer que la concesión contradice al autor.", "Es un paso para responder una objeción.", "Lee qué viene después de «por eso» o «pero».")],
    T=[
        ("abc", "{F} ¿Cuál es la tesis de Daniela?", "Conviene que la biblioteca abra hasta las 22:00", "La biblioteca debe comprar más libros para quienes trabajan", "Los vecinos hacen mucho ruido", "Todo el texto defiende la extensión del horario."),
        ("{F} ¿Qué oficio tiene la autora?", "Bibliotecaria", "La columna la presenta como bibliotecaria."),
        ("abc", "{F} ¿Qué oración contiene una concesión?", "«Es cierto que habrá más movimiento»", "«Leer no debería ser un privilegio»", "«Atiende a pocos»", "Admite el efecto que preocupa a la posición contraria."),
        ("abc", "{F} ¿Cuál es su primer argumento?", "Si cierra al terminar la jornada, atiende a pocos", "Los libros nuevos son caros y muchos no pueden comprarlos", "La sala silenciosa ya está construida", "Explica que el horario actual deja fuera a muchos."),
        ("abc", "{F} ¿Qué propone frente a la objeción?", "Sala silenciosa y salida ordenada", "Cerrar antes los fines de semana", "Cobrar entrada después de las 20:00", "Son las medidas que ofrece para el movimiento."),
        ("ab", "{F} ¿Qué sugiere «devolverle un espacio»?", "Que ese lugar también les corresponde a quienes trabajan", "Que la biblioteca volverá a funcionar en su antigua dirección", "El verbo supone algo que debía ser suyo y no tenían."),
        ("abc", "{F} ¿Cómo influye que escriba una bibliotecaria?", "Aporta conocimiento del uso del lugar y también un interés en él", "Vuelve indiscutible lo que afirma, porque nadie conoce mejor el tema", "Hace que su opinión no valga nada", "El cargo da experiencia sin eximir de dar razones."),
        ("{F} ¿Qué palabra de la última oración nombra una ventaja injusta?", "Privilegio", "Dice que leer no debería ser un privilegio."),
        ("abc", "{F} ¿Qué objeción NO responde la columna?", "Quién pagará las horas extra de atención", "El aumento de movimiento", "Que se produzca desorden a la salida", "La columna no menciona los costos de personal."),
        ("abc", "{F} ¿Cuál resumen respeta la columna?", "Poblete defiende abrir hasta las 22:00 para incluir a quienes trabajan y propone medidas contra el ruido", "Poblete rechaza el nuevo horario porque habrá más movimiento en el barrio y propone dejar la sala silenciosa solo de día", "Poblete cuenta que le gusta leer en las tardes libres", "Recoge tesis, razón y respuesta a la objeción sin cambiar nada."),
        ("abc", "{F} ¿Qué argumento nuevo reforzaría la tesis?", "«En la consulta de ejemplo, 40 de 60 vecinos podrían ir solo después de las 19:00»", "«Mi color favorito es el de los muros de la sala, y por eso conviene quedarse hasta tarde»", "«Quien no está de acuerdo no sabe leer»", "Un dato del uso posible apoya la extensión sin ofender."),
        ("ab", "{F} ¿Quién sería la audiencia principal de esta columna?", "Los habitantes de la comuna que leen el periódico", "Los fabricantes de estantes y muebles de lectura", "Se publica en el periódico comunal sobre un servicio local."),
        ("{F} ¿Cómo se llama la idea principal que defiende una columna?", "Tesis", "La tesis es la afirmación que los argumentos sostienen."),
    ],
    ctx=("abc", "Una carta dice: «Entiendo que reparar cuesta, pero el ascensor sin arreglo deja encerradas a las personas mayores». ¿Qué parte es la concesión?", "«Entiendo que reparar cuesta»", "«Deja encerradas a las personas mayores»", "«El ascensor sin arreglo»", "Allí admite la objeción del gasto antes de responder."),
    sc=[("En Lengua y Literatura: ¿qué es la tesis?", "La idea principal que se defiende", "Los argumentos existen precisamente para poder sostenerla."),
        ("En Lengua y Literatura: ¿para qué sirve una concesión?", "Para reconocer una objeción y responderla", "Muestra que se consideró la otra posición."),
        ("En Lengua y Literatura: ¿qué es una columna de opinión?", "Un texto firmado que defiende una idea", "Aparece en un medio y expresa la postura de su autor.")],
    op=("{F} Haz un esquema de la columna (tesis, dos argumentos, concesión, propuesta) y escribe una línea con tu primera reacción razonada.",
        "Tesis: abrir hasta las 22:00. Argumentos: hoy atiende a pocos; da espacio a quienes trabajan. Concesión: habrá movimiento. Propuesta: sala silenciosa. Me convence, aunque falta el costo.",
        ["tesis escrita como oración", "distingue argumentos de concesión", "reacción con razón"],
        ["esquema escrito"], ["poner el tema como tesis", "agregar ideas que la autora no dijo"],
        "Lee tu tesis en voz alta: ¿alguien podría estar en desacuerdo? Si no, quizá es solo el tema."),
    reinforce="Escribe tres concesiones que empiecen con «es cierto que» sobre temas del barrio.",
    extend="Redacta la objeción más fuerte contra la columna y una respuesta posible.",
)

build(
    O, 3, F3,
    use="Hoy sigo paso a paso cómo se pasa del análisis de una columna a un comentario propio.",
    prior=["Identifico tesis y argumentos.", "Reconozco la concesión.", "Tengo experiencia en jornadas de trabajo o del hogar."],
    explain=[
        "Paso uno: analiza. Quién escribe, dónde, para quién, qué tesis defiende y con qué razones. Paso dos: toma postura. Puedes estar de acuerdo, en desacuerdo o de acuerdo en parte.",
        "Paso tres: escribe. Presenta el texto y su autor, declara tu postura, argumenta y cierra. Un buen argumento se relaciona con la tesis: explica por qué la apoya o la debilita.",
        "Para discutir una columna cita con comillas una frase breve o resume con tus palabras, y atribuye: «según Cea». No le hagas decir lo que no dijo. Aquí no se evalúa si una pausa es buena para tu salud en particular.",
    ],
    vocab=[("acuerdo parcial", "apoyar una parte y discutir otra"), ("atribuir", "indicar quién dijo una idea"), ("paráfrasis", "decir con tus palabras lo que otro dijo"), ("pertinente", "que tiene relación con lo que se discute")],
    worked=[
        ("Parafrasear y atribuir", "Texto: «El ruido cansa más de lo que creemos».", ["Cambio las palabras sin cambiar la idea.", "Agrego quién lo dice."], "El autor sostiene que el ruido agota más de lo que se suele pensar"),
        ("Declarar acuerdo parcial", "Propuesta: reuniones solo por videollamada.", ["Reconozco lo útil: ahorra traslado.", "Señalo el límite: no todos tienen conexión."], "Apoyo en parte: sirve, siempre que haya alternativa presencial"),
    ],
    mistakes=[("Comentar sin decir qué texto se comenta.", "La persona lectora no entiende a qué respondes.", "Presenta título o tema y autor al inicio."),
              ("Dar argumentos que no tocan la tesis.", "Aunque sean ciertos, no apoyan tu postura.", "Pregunta: ¿esto explica por qué estoy de acuerdo o no?")],
    T=[
        ("abc", "{F} ¿Cuál es la tesis de Cea?", "Las pausas activas convienen y vale la pena probarlas", "Las pausas activas deberían reemplazar el turno", "Las pantallas deben prohibirse en la empresa", "Defiende las pausas y propone una prueba."),
        ("{F} ¿Cuánto dura la pausa que describe? Escribe el número de minutos.", "10", "La columna habla de diez minutos."),
        ("abc", "{F} ¿Qué objeción anticipa el autor?", "Que se pierde producción", "Que no hay espacio para moverse", "Que las pausas cuestan dinero en equipos", "Menciona a quienes temen que se produzca menos."),
        ("abc", "{F} ¿Cómo responde a esa objeción?", "Señala que el cansancio también tiene un costo", "Dice que la producción importa menos que sentirse bien", "Promete que se producirá el doble", "Contrapone otro costo que no se estaba considerando."),
        ("abc", "{F} ¿Cuál es una paráfrasis fiel?", "Cea sostiene que detenerse un momento ayuda a terminar el turno en mejor estado", "Cea afirma que las pausas curan todas las dolencias del trabajo y permiten producir el doble", "Cea dice que en los recreos nadie trabaja", "Mantiene la idea sin exagerarla ni cambiarla."),
        ("ab", "{F} ¿Dónde aparece la columna?", "En el boletín de una empresa", "En el periódico comunal", "El texto indica que se publica en el boletín de la empresa ficticia."),
        ("abc", "{F} ¿Qué presentación abre bien un comentario?", "«En su columna sobre pausas activas, Rodrigo Cea propone probarlas un mes»", "«Yo creo que sí, totalmente, porque desde siempre he pensado que hay que descansar»", "«Como todos saben, el trabajo cansa mucho»", "Ubica texto, autor y propuesta antes de opinar."),
        ("{F} ¿Por cuánto tiempo propone probar las pausas?", "Un mes", "La propuesta final es probarlas durante un mes."),
        ("abc", "{F} ¿Qué argumento es pertinente para apoyar a Cea?", "«En turnos de pie, un corte breve permite cambiar de postura»", "«El boletín tiene un diseño ordenado y la columna se lee con mucha facilidad»", "«Mi vecino trabaja en otra comuna»", "Se relaciona directamente con por qué la pausa ayudaría."),
        ("abc", "{F} ¿Cuál expresa un acuerdo parcial?", "«Apoyo la prueba, siempre que los turnos de atención puedan alternarse»", "«Apoyo absolutamente todo lo que plantea, sin ninguna condición ni duda posible»", "«Rechazo la columna completa desde el título»", "Acepta la idea y agrega una condición."),
        ("abc", "{F} Alguien comenta: «Cea quiere que trabajemos menos horas». ¿Qué falla?", "Le atribuye algo que la columna no dice", "No usa signos de exclamación para marcar su molestia", "Menciona el apellido del autor", "La columna habla de pausas, no de reducir la jornada."),
        ("ab", "{F} ¿Qué dato permitiría evaluar la prueba de un mes?", "La opinión de los equipos y el registro de tareas cumplidas", "El número de páginas que dedique el boletín al tema", "Combina la experiencia de quienes participan con el trabajo realizado."),
        ("{F} ¿Cómo se llama decir con tus palabras lo que otro dijo?", "Paráfrasis", "La paráfrasis reformula sin alterar la idea."),
    ],
    ctx=("abc", "Debes comentar en el boletín del sindicato una columna sobre cambio de uniforme. ¿Por dónde empiezas?", "Analizando qué propone y con qué razones", "Escribiendo el cierre con una consigna", "Copiando la columna completa", "El análisis previo permite tomar postura con fundamento."),
    sc=[("En Lengua y Literatura: nombra los tres pasos para comentar.", "Analizar, tomar postura y escribir", "Cada paso prepara lo que viene en el siguiente."),
        ("En Lengua y Literatura: ¿qué significa atribuir una idea?", "Indicar quién la dijo", "Evita confundir tu voz con la del autor."),
        ("En Lengua y Literatura: ¿qué posturas puedes tomar?", "Acuerdo, desacuerdo o acuerdo parcial", "No siempre hay que aceptar o rechazar todo.")],
    op=("{F} Escribe el plan de tu comentario: presentación, postura, dos argumentos pertinentes y cierre.",
        "Presentación: Cea propone pausas de diez minutos. Postura: de acuerdo en parte. Argumentos: ayudan a cambiar de postura; en atención de público hay que turnarse. Cierre: probar un mes con turnos.",
        ["las cinco piezas del plan", "argumentos pertinentes", "no atribuye ideas falsas"],
        ["plan escrito"], ["repetir la columna sin opinar", "dar argumentos ajenos al tema"],
        "Al lado de cada argumento escribe «a favor» o «matiza» para ver si apoya tu postura."),
    reinforce="Parafrasea tres oraciones de la columna atribuyéndolas al autor.",
    extend="Escribe el argumento que daría alguien en total desacuerdo y valora su fuerza.",
)

build(
    O, 4, F4,
    use="Hoy practico con apoyo a tomar postura y ordenar argumentos antes de redactar.",
    prior=["Planifico un comentario.", "Distingo concesión y tesis.", "Parafraseo sin alterar."],
    explain=[
        "Un plan de escritura evita que las ideas salgan en desorden. Anota tu postura en una oración. Debajo, pon cada razón con un ejemplo o dato que la apoye. Elige primero la más fuerte o déjala para el final.",
        "Una razón es fuerte cuando se relaciona con el tema, se puede comprobar o se entiende desde una experiencia concreta. Es débil si solo repite la postura, ataca a la persona o generaliza: «todos», «siempre», «nadie».",
        "Considerar la otra posición mejora tu texto. Piensa qué diría quien no está de acuerdo y responde. Si descubres que tiene parte de razón, puedes ajustar tu postura: cambiar de idea con razones también es argumentar.",
    ],
    vocab=[("plan de escritura", "esquema previo de lo que se dirá"), ("generalización", "afirmar de todos lo visto en algunos"), ("contraargumento", "razón que responde a la postura"), ("respaldo", "ejemplo o dato que sostiene una razón")],
    worked=[
        ("Fortalecer una razón", "«Es mejor porque es bueno».", ["La razón repite la postura.", "Busco un efecto concreto."], "Es mejor porque reduce la espera de quienes tienen hora temprana"),
        ("Corregir una generalización", "«Todos los choferes se estacionan mal».", ["No conozco a todos.", "Limito a lo observado."], "Algunos vehículos se estacionan en la zona de carga"),
    ],
    mistakes=[("Juntar razones sin respaldo.", "La lista no convence ni se puede revisar.", "Agrega un ejemplo o dato a cada una."),
              ("Presentar la postura contraria en forma ridícula.", "Se responde a una idea que nadie defiende.", "Resúmela como la diría quien la sostiene.")],
    T=[
        ("abc", "{F} ¿Qué preocupa a Pilar?", "Los repartos de sus proveedores", "El paseo de las familias", "El ruido de los sábados por la noche", "Pregunta quién pensó en los repartos."),
        ("{F} ¿Qué día se cerraría la calle?", "Sábado", "La columna habla del cierre los sábados."),
        ("abc", "{F} ¿Cuál es su postura?", "Acepta el paseo si se resuelve la carga y se consulta", "Rechaza toda actividad familiar en la calle porque espanta clientes", "Pide cerrar la calle todos los días", "Declara que no se opone y pone condiciones."),
        ("abc", "{F} ¿Qué respaldo concreto entrega?", "Que sus proveedores llegan ese día", "Que las familias no pasean", "Que la calle es muy angosta", "Es el hecho de su experiencia que sostiene la preocupación."),
        ("ab", "{F} ¿Qué función cumple «No me opongo a que las familias paseen»?", "Concede y evita que se la crea contraria al paseo", "Niega lo que preguntó antes sobre los repartos", "Reconoce el valor de la medida antes de pedir cambios."),
        ("abc", "{F} ¿Qué razón es más fuerte para apoyar su pedido?", "«Si la carga no tiene horario, la mercadería fresca puede no llegar»", "«Las calles cerradas se ven feas y a ninguna persona del barrio le gustan»", "«Mi pedido es bueno porque es lo correcto»", "Señala una consecuencia concreta y relacionada."),
        ("abc", "{F} ¿Cuál es una generalización que habría que corregir?", "«Todos los comerciantes se arruinarán»", "«Mis proveedores llegan el sábado»", "«Pido un horario de carga»", "Afirma de todos algo que no se ha comprobado."),
        ("{F} ¿Hasta qué hora pide permitir la carga?", "Antes de las 10:00", "Solicita un horario de carga previo a las diez."),
        ("abc", "{F} ¿Qué contraargumento daría un vecino que apoya el cierre?", "«La carga temprana resuelve los repartos y la calle queda libre para el paseo»", "«Los repartos casi no existen, así que esa preocupación es un invento»", "«Quien reclama solo piensa en su dinero»", "Responde a la preocupación sin atacar a la persona."),
        ("abc", "{F} ¿Qué orden de plan es mejor?", "Postura, razón con respaldo, otra posición, cierre con propuesta", "Cierre con propuesta, saludo, otra posición y por último el tema del que se habla", "Ejemplo suelto, título, firma, postura", "Permite que la persona lectora siga el razonamiento."),
        ("abc", "{F} Descubres que la mayoría de los proveedores puede llegar temprano. ¿Qué haces con tu postura?", "La ajusto: apoyo el cierre con horario de carga y reviso los casos restantes", "La mantengo exactamente igual y no menciono ese dato para no debilitarla", "Dejo de opinar para siempre sobre la calle", "Un dato nuevo permite matizar sin abandonar las razones."),
        ("ab", "{F} ¿Pilar y la audiencia comparten interés en la calle?", "Sí, quienes leen el periódico comunal también la usan", "No, porque el periódico lo leen sobre todo personas de otras comunas", "Es un asunto de la comuna publicado en un medio local."),
        ("{F} ¿Cómo se llama la razón que responde a una postura contraria?", "Contraargumento", "Sirve para contestar lo que sostiene la otra parte."),
    ],
    ctx=("abc", "Vas a opinar sobre un cambio de recorrido de micro. ¿Qué respaldo usas?", "El tiempo de caminata hasta el nuevo paradero en tu ejemplo anotado", "La frase «todo el mundo en el barrio sabe que ese cambio es malo»", "El color de las micros nuevas", "Un dato concreto y relacionado puede ser revisado."),
    sc=[("En Lengua y Literatura: ¿cuándo es débil una razón?", "Si repite la postura, ataca o generaliza", "En esos casos no aporta nada que examinar."),
        ("En Lengua y Literatura: ¿para qué un plan de escritura?", "Para ordenar las ideas antes de redactar", "Ordenar primero facilita que se entienda."),
        ("En Lengua y Literatura: ¿está mal ajustar la postura?", "No, si hay razones nuevas", "Argumentar incluye revisar lo que se pensaba.")],
    op=("{F} Elige postura sobre el cierre de la calle y escribe un plan con dos razones respaldadas, un contraargumento y tu respuesta.",
        "Apoyo el cierre con carga temprana. Razón 1: espacio seguro para pasear. Razón 2: la carga antes de las 10:00 protege el comercio. Contra: algunos repartos no pueden. Respuesta: permiso puntual acordado.",
        ["postura en una oración", "cada razón con respaldo", "responde un contraargumento sin ridiculizar"],
        ["plan argumentativo"], ["generalizar", "omitir la otra posición"],
        "Subraya cada «todos» o «nadie»: ¿puedes demostrarlo? Si no, cámbialo."),
    reinforce="Mejora tres razones débiles inventadas por ti agregando un respaldo.",
    extend="Escribe el plan desde la postura contraria a la tuya, con la misma calidad.",
)

build(
    O, 5, F5,
    use="Hoy aplico la pauta y redacto un comentario para el periódico de la comunidad, cuidando conectores y registro.",
    prior=["Tengo un plan de escritura.", "Atribuyo ideas.", "Adecuo el registro."],
    explain=[
        "La cohesión es la unión visible entre las ideas. Los conectores la construyen: «porque» y «ya que» dan causa; «sin embargo» y «aunque» oponen; «por lo tanto» concluye; «además» agrega.",
        "Un conector mal elegido cambia el sentido. «Hace falta un afiche, sin embargo ayuda» confunde, porque no hay oposición. Antes de elegir, pregunta qué relación hay entre las dos ideas.",
        "La audiencia del periódico es amplia: usa un registro formal y claro, sin abreviaturas ni insultos. La primera persona es válida en un comentario: «considero», «en mi experiencia». La identidad que construyas debe ser la de alguien que escucha y razona.",
    ],
    vocab=[("cohesión", "unión entre las partes de un texto"), ("conector", "palabra que relaciona ideas"), ("párrafo", "grupo de oraciones sobre una misma idea"), ("cierre", "final que retoma la postura o propone")],
    worked=[
        ("Elegir conector", "«La sala está llena. ___ conviene bajar el volumen».", ["La segunda idea es consecuencia de la primera.", "Uso un conector de consecuencia."], "Por lo tanto"),
        ("Dar registro formal", "«Ta mal prohibir, onda, nada que ver».", ["Elimino las muletillas.", "Escribo la postura completa."], "Considero que prohibir no es la medida adecuada"),
    ],
    mistakes=[("Poner «sin embargo» entre ideas que no se oponen.", "La persona lectora espera un contraste que no llega.", "Usa «además» o «por lo tanto» según la relación."),
              ("Escribir todo en un solo bloque.", "No se distinguen postura, razones y cierre.", "Separa en párrafos, uno por función.")],
    T=[
        ("abc", "{F} ¿Qué rechaza Vidal?", "Prohibir el celular en la sala de espera", "Poner un afiche que pida bajar el volumen", "Usar audífonos al escuchar", "La columna califica de exagerada esa prohibición."),
        ("{F} Según Vidal, ¿cuál es el verdadero problema?", "El volumen", "Dice que no es el aparato sino el volumen."),
        ("abc", "{F} ¿Qué propone?", "Un afiche claro y audífonos", "Guardias que retiren teléfonos", "Cerrar la sala de espera", "Son las dos medidas que nombra."),
        ("abc", "Completa: «Apoyo su idea, ___ muchas personas esperan noticias de su familia».", "porque", "aunque", "por lo tanto", "La segunda parte explica la causa del apoyo."),
        ("abc", "Completa: «El afiche ayuda; ___, algunas personas quizá no lo lean».", "sin embargo", "además", "ya que", "Introduce un límite que se opone a la idea anterior."),
        ("abc", "Completa: «El ruido molesta a quienes se sienten mal; ___, hay que pedir volumen bajo».", "por lo tanto", "aunque", "en cambio", "La petición es la consecuencia de la molestia."),
        ("abc", "{F} ¿Cuál es el registro adecuado para el periódico?", "«Comparto la postura de Vidal, aunque agregaría una zona para llamadas»", "«Buena po, el profe la hizo con esa columna, na que agregar de mi parte»", "«Obvio, solo un tonto prohibiría los celu»", "Es claro, respetuoso y apto para lectores diversos."),
        ("{F} Según la pauta, ¿qué va en el paso 4?", "Considerar la otra posición", "La pauta ubica allí la posición contraria."),
        ("abc", "{F} ¿Cuál oración presenta bien texto y autor?", "«En su columna, Hernán Vidal rechaza prohibir el celular en la sala de espera»", "«Un caballero dijo en el diario algo sobre los teléfonos y la gente que espera»", "«Prohibir o no prohibir, esa es la cosa»", "Nombra el género, el autor y su postura."),
        ("abc", "{F} ¿Qué párrafo cumple el paso 4 con concesión y respuesta?", "«Es cierto que un afiche puede ignorarse; aun así, es un primer paso antes de prohibir»", "«Me gusta ese consultorio porque queda cerca de mi casa y la sala de espera es amplia y luminosa»", "«Hay que prohibir todo y no discutir»", "Admite una debilidad y la responde."),
        ("abc", "{F} ¿Cuál cierre cumple el paso 5?", "«Propongo probar el afiche y recoger opiniones antes de pensar en prohibiciones»", "«Y eso es todo lo que tenía que decir sobre este asunto de los teléfonos, muchas gracias»", "«El celular se inventó hace tiempo»", "Retoma la postura y plantea una acción."),
        ("ab", "¿Qué diferencia hay entre «aunque llueve, voy» y «porque llueve, voy»?", "La primera presenta un obstáculo; la segunda, un motivo", "Ninguna, porque ambos conectores expresan un motivo para ir", "Cambiar el conector cambia la relación entre las dos ideas."),
        ("{F} Escribe un conector de adición.", "Además", "Sirve para sumar una idea a la anterior; también «asimismo»."),
    ],
    ctx=("abc", "Vas a enviar tu comentario al mural del trabajo. ¿Qué revisas antes?", "Que se entienda la postura, haya razones y el trato sea respetuoso", "Que tenga muchas palabras difíciles para que se note que está bien pensado", "Que no mencione el texto comentado", "Claridad, fundamento y respeto son lo que pide la audiencia."),
    sc=[("En Lengua y Literatura: da un conector de oposición.", "Sin embargo", "Introduce una idea que contrasta con la anterior."),
        ("En Lengua y Literatura: ¿qué es la cohesión?", "La unión entre las partes de un texto", "Permite seguir el hilo de las ideas."),
        ("En Lengua y Literatura: ¿se puede usar primera persona en un comentario?", "Sí", "El comentario expresa la postura de quien escribe.")],
    op=("{F} Redacta tu comentario siguiendo los cinco pasos de la pauta, en 100 a 150 palabras, con al menos tres conectores.",
        "En su columna, Hernán Vidal rechaza prohibir el celular. Comparto su postura, porque muchas personas esperan noticias. Además, un afiche educa. Es cierto que alguien puede ignorarlo; sin embargo, conviene probarlo primero. Propongo evaluarlo en un mes.",
        ["cumple los cinco pasos", "usa conectores con sentido", "registro formal y respetuoso"],
        ["comentario completo"], ["omitir la otra posición", "usar conectores sin relación real"],
        "Encierra los conectores y di qué relación marca cada uno."),
    reinforce="Une cinco pares de oraciones con el conector que corresponda.",
    extend="Adapta tu comentario a un mensaje de audio de 40 palabras para el mismo asunto.",
)

build(
    O, 6, F6,
    use="Hoy reviso y corrijo un comentario, reviso lo logrado y decido qué mejorar en mi propia escritura.",
    prior=["Redacto con una pauta.", "Uso conectores.", "Argumento con respeto."],
    explain=[
        "Revisar no es solo corregir tildes. Primero mira siempre el fondo: ¿se entiende qué texto comento?, ¿hay postura?, ¿las razones la apoyan?, ¿trato con respeto la otra posición?",
        "Después mira la forma: mayúsculas al iniciar oración y en nombres propios, tildes, puntuación, repeticiones y conectores. Leer en voz baja ayuda a notar frases cortadas o contradictorias.",
        "La identidad discursiva también se revisa. «Ellos no saben nada» muestra a alguien que descalifica. «Entiendo la preocupación por el costo» muestra a alguien que escucha. Pregunta qué imagen de ti deja tu texto.",
    ],
    vocab=[("revisar", "volver sobre el texto para mejorarlo"), ("redundancia", "repetición que no agrega"), ("descalificar", "atacar a la persona en vez de su razón"), ("reescritura", "nueva versión mejorada de un texto")],
    worked=[
        ("Quitar redundancia", "«Es gratis, no se paga, no cuesta nada».", ["Las tres expresiones dicen lo mismo.", "Dejo la más clara."], "Es gratuito"),
        ("Cambiar una descalificación", "«Quien opina eso no piensa».", ["Ataca a la persona.", "Respondo a la razón."], "Esa objeción no considera a quienes trabajan de día"),
    ],
    mistakes=[("Corregir solo la ortografía y dejar la postura sin razones.", "El texto queda prolijo pero no argumenta.", "Revisa primero el contenido."),
              ("Borrar la otra posición para que no estorbe.", "El comentario pierde reflexión y confianza.", "Respóndela con respeto.")],
    T=[
        ("abc", "{F} ¿Qué falla en «estoy de acuerdo porque si»?", "No entrega ninguna razón", "Es demasiado larga", "Nombra al autor equivocado", "«Porque sí» no explica nada de la postura."),
        ("{F} Susana escribió «estoy de acuerdo porque si.». Corrige la tilde y escribe las dos últimas palabras.", "porque sí", "El «sí» de afirmación lleva tilde."),
        ("abc", "{F} ¿Qué redundancia hay?", "Se repite que muchos no pueden o trabajan", "Se repite el nombre de la autora", "Se repite la palabra talleres cinco veces", "La misma idea aparece varias veces sin avanzar."),
        ("abc", "{F} ¿Cuál reescritura elimina la redundancia?", "«Muchos trabajamos de día y no podemos asistir»", "«Muchos de muchos no podemos porque no podemos»", "«De día es de día para los que trabajan de día»", "Dice la idea una sola vez y con claridad."),
        ("abc", "{F} ¿Qué frase descalifica?", "«Ellos no saben nada»", "«Es caro»", "«Hay que hacerlos»", "Ataca a quienes objetan en vez de responder."),
        ("ab", "{F} ¿Qué conector sobra en el cierre?", "«sin embargo», porque no hay oposición", "«Entonces», porque nunca se puede usar al concluir", "Dos conectores de sentido distinto juntos confunden la conclusión."),
        ("abc", "{F} ¿Cuál respuesta a la objeción del costo es mejor?", "«El costo importa; se podría partir con un taller y monitores voluntarios»", "«El costo da lo mismo, porque quienes queremos talleres somos más y eso basta»", "«Los que hablan de plata siempre estorban»", "Reconoce la objeción y propone una salida."),
        ("{F} ¿Con qué letra debe comenzar el borrador? Escribe la primera palabra corregida.", "La", "Toda oración inicial comienza con mayúscula."),
        ("abc", "{F} ¿Qué falta en la presentación del texto comentado?", "Decir qué propone Marta sobre los talleres", "Contar quién es Marta, dónde vive y desde cuándo escribe", "Copiar la columna entera", "«Habla de talleres» no informa su tesis."),
        ("abc", "{F} ¿Qué orden de revisión conviene?", "Primero fondo (postura y razones), después forma", "Primero las tildes y las comas, y con eso ya está revisado", "Primero contar palabras y luego firmar", "Corregir forma en frases que se cambiarán es trabajo perdido."),
        ("abc", "{F} ¿Cuál versión muestra una identidad de quien escucha?", "«Entiendo que preocupe el gasto; propongo conversarlo con cifras a la vista»", "«Ya dije que estoy de acuerdo y no necesito escuchar más argumentos sobre el costo»", "«Que se queden callados los que critican»", "Muestra disposición a razonar con la otra parte."),
        ("ab", "{F} ¿El borrador ya tiene una postura reconocible?", "Sí, apoya los talleres, aunque casi sin fundamento", "No, porque el borrador rechaza los talleres por caros", "Dice estar de acuerdo; lo débil son las razones."),
        ("{F} ¿Cómo se llama la repetición que no agrega información?", "Redundancia", "El vocabulario nombra así la repetición innecesaria."),
    ],
    ctx=("abc", "Tu compañero te pide revisar su carta de opinión. ¿Qué retroalimentación ayuda?", "«Tu postura se entiende; agrega un ejemplo a la segunda razón»", "«Está mala, mejor bórrala y empieza otra vez desde el comienzo»", "«Está perfecta», sin haberla leído completa", "Señala un logro y un paso concreto para mejorar."),
    sc=[("En Lengua y Literatura: ¿qué se revisa primero?", "El contenido: postura y razones", "La forma se afina cuando las ideas están claras."),
        ("En Lengua y Literatura: ¿qué es descalificar?", "Atacar a la persona en vez de su razón", "Daña el diálogo y no responde al argumento."),
        ("En Lengua y Literatura: nombra dos aspectos de forma.", "Mayúsculas y puntuación", "También se revisan tildes, repeticiones y conectores.")],
    op=("{F} Reescribe el comentario de Susana corregido (80 a 120 palabras). Anota después qué mejorarás en tus propios textos.",
        "La columna de Marta propone talleres nocturnos en la sede. Estoy de acuerdo, porque muchas personas trabajamos de día. Además, la sede queda libre a esa hora. Entiendo la preocupación por el costo; se podría partir con un taller. Por eso apoyo hacer una prueba.",
        ["presenta la tesis comentada", "da razones sin redundancia", "responde la objeción con respeto"],
        ["texto reescrito y meta de mejora"], ["dejar «porque sí»", "mantener la descalificación"],
        "Compara las dos versiones y marca tres cambios de fondo."),
    reinforce="Corrige mayúsculas, tildes y puntuación del borrador sin cambiar sus ideas.",
    extend="Revisa un comentario propio anterior con la misma pauta y escribe una segunda versión.",
)
