"""Lengua y Literatura EPJA Media Nivel 2, módulo 4: OAD-15, construir una estrategia para dialogar argumentativamente. Situaciones y diálogos inventados."""
from __future__ import annotations

from epja_leli_nm2_d_common import build

O = "EPJA-LELI-NM2-OAD-15"

# ============================================================ clase 1
F1 = ("Conversación A (inventada). Nora: «Deberíamos turnarnos para limpiar el casino». Iván: «Tú siempre quieres mandar». Nora: «¡Y tú nunca haces nada!». "
      "Conversación B. Nora: «Propongo turnos, porque el viernes quedó sucio y reclamaron dos personas». Iván: «Entiendo que te preocupe el viernes. Yo salgo tarde; ¿mi turno podría ser temprano?». "
      "Nora: «Sí, probemos así dos semanas».")

build(
    O, 1, F1,
    use="Hoy parto de las discusiones que ya vivo y distingo cuándo se pelea y cuándo se dialoga con razones.",
    prior=["He discutido acuerdos en la casa o en el trabajo.", "Sé que dar una razón ayuda a que me escuchen.", "Noto cuando una conversación se vuelve pelea."],
    explain=[
        "Dialogar argumentativamente es conversar sobre un asunto en que hay posturas distintas, dando razones y escuchando las de otros para avanzar. No se trata de ganar a gritos, sino de construir una respuesta mejor que la que había al comienzo.",
        "Tú ya argumentas cuando explicas por qué conviene cambiar un turno o comprar en otro lugar. Una estrategia es un plan: qué quiero lograr, qué postura tengo, con qué la apoyo y cómo responderé si alguien no está de acuerdo.",
        "Una señal de diálogo es que se responde a la idea y no a la persona. Frases como «entiendo que…», «¿qué te parece si…?» o «estoy de acuerdo en esto, pero…» mantienen abierta la conversación.",
    ],
    vocab=[("postura", "lo que alguien opina sobre un asunto discutible"), ("razón", "motivo que apoya una postura"), ("estrategia", "plan para lograr un objetivo"), ("acuerdo", "decisión que las partes aceptan")],
    worked=[
        ("Transformar un ataque en idea", "Frase (inventada): «Eres un desordenado».", ["Identifico el problema real: las herramientas quedan fuera.", "Lo digo sin calificar a la persona y propongo."], "Las herramientas quedan fuera; ¿acordamos guardarlas al terminar?"),
        ("Reconocer un asunto discutible", "Enunciados: «El casino abre a las 12» y «El casino debería abrir antes».", ["El primero es un dato que se comprueba.", "El segundo admite posturas distintas."], "Se puede dialogar sobre si debería abrir antes"),
    ],
    mistakes=[("Creer que argumentar es hablar más fuerte.", "El volumen no agrega razones.", "Di tu motivo y escucha el del otro."),
              ("Atacar a la persona en vez de la idea.", "La otra persona se defiende y se abandona el tema.", "Habla del hecho y de la propuesta.")],
    T=[
        ("abc", "{F} ¿En qué conversación se dan razones?", "En la Conversación B", "En la Conversación A", "En ninguna de las dos", "Nora explica por qué propone turnos y cita hechos."),
        ("{F} Según la Conversación B, ¿cuántas personas reclamaron? Escribe el número.", "2", "Nora menciona los reclamos de dos personas."),
        ("abc", "{F} ¿Qué frase de la Conversación A ataca a la persona?", "Tú siempre quieres mandar", "Deberíamos turnarnos", "para limpiar el casino", "Juzga el carácter de Nora y no responde a su propuesta."),
        ("abc", "{F} ¿Cuál es la postura de Nora?", "Que conviene turnarse para limpiar", "Que Iván nunca llega tarde", "Que el casino debe cerrar", "Es lo que propone en ambas conversaciones."),
        ("abc", "{F} ¿Qué hace Iván antes de pedir su turno temprano?", "Reconoce la preocupación de Nora", "Niega que haya suciedad", "Se retira de la conversación", "Muestra que escuchó y recién entonces plantea su necesidad."),
        ("abc", "{F} ¿Qué logró la Conversación B?", "Un acuerdo a prueba", "Que una persona ganara y otra callara", "Ningún cambio en la idea inicial", "Terminan probando turnos por dos semanas."),
        ("abc", "¿Cuál de estos asuntos admite posturas distintas?", "Si conviene que la reunión sea los lunes", "Cuántos días tiene una semana", "En qué fecha se firmó un acta ya escrita", "Es una decisión con razones a favor y en contra."),
        ("abc", "Una compañera dice: «Nunca me escuchas». ¿Qué respuesta abre el diálogo?", "¿Qué parte sientes que no estoy escuchando?", "Eso es mentira, como todo lo que dices cada vez que discutimos", "No voy a hablar contigo", "Pide precisar y muestra disposición a escuchar."),
        ("abc", "Antes de una conversación importante, ¿qué parte del plan va primero?", "Definir qué quiero lograr", "Pensar en cómo interrumpir", "Elegir un insulto de respaldo", "El objetivo orienta la postura y las razones."),
        ("abc", "{F} ¿Por qué la propuesta de probar dos semanas ayuda?", "Permite revisar el acuerdo con la experiencia", "Impide que el grupo pueda cambiar la decisión una vez que fue tomada", "Evita que Iván tenga turno", "Un plazo de prueba deja abierta la mejora."),
        ("abc", "{F} ¿Qué razón de Nora podría comprobarse?", "Que el viernes el casino quedó sucio y hubo reclamos", "Que Iván quiere que las demás personas limpien mientras él no hace nada", "Que limpiar es aburrido", "Son hechos con día y número que se pueden revisar."),
        ("abc", "Una persona cambia de opinión al oír un buen argumento. ¿Cómo se interpreta?", "Es parte válida del diálogo", "Es una derrota vergonzosa", "Muestra que no tenía derecho a opinar", "Dialogar sirve para construir y ampliar ideas."),
        ("abc", "¿Qué frase expresa acuerdo parcial?", "Coincido en el problema, pero propongo otra solución", "Estás completamente equivocada y no tiene sentido seguir hablando de esto", "Me da igual lo que digas", "Separa lo que se comparte de lo que se discute."),
    ],
    ctx=("abc", "En el grupo del edificio hay enojo por las bicicletas en el pasillo. ¿Cómo empiezas la conversación?", "Describo el problema con un ejemplo y pregunto cómo lo resolvemos", "Escribo en mayúsculas el nombre de quienes creo que son culpables del desorden", "Amenazo con botar las bicicletas", "Parte del hecho y abre espacio para razones ajenas."),
    sc=[("¿Qué distingue un diálogo argumentativo de una pelea?", "Se dan razones y se escucha para avanzar", "En la pelea se ataca a la persona."),
        ("En Lengua y Literatura: ¿qué es una postura?", "La opinión sobre un asunto discutible", "Las razones se usan para apoyarla ante otros."),
        ("¿Qué incluye una estrategia para dialogar?", "Objetivo, postura, apoyo y respuesta a objeciones", "Planificar evita improvisar ataques o perder el tema.")],
    op=("Reescribe la Conversación A como un diálogo de cuatro turnos en que haya una razón, una señal de escucha y un acuerdo. {F}",
        "Nora: Propongo turnos porque el viernes quedó sucio. Iván: Entiendo, aunque yo salgo tarde. Nora: ¿Te sirve limpiar antes de entrar? Iván: Sí, probemos dos semanas.",
        ["cuatro turnos", "al menos una razón y una señal de escucha", "ningún ataque personal"],
        ["diálogo escrito"],
        ["que una persona solo diga «bueno»", "mantener «tú siempre»"],
        "Pregunta: «¿Qué turno muestra que escucharon al otro?»."),
    reinforce="Cambia tres frases que empiecen con «tú nunca» por descripciones del hecho.",
    extend="Elige una decisión pendiente de un grupo inventado y escribe tu objetivo y dos razones.",
)

# ============================================================ clase 2
F2 = ("Intervención de ejemplo en la asamblea de una feria: «Pienso que conviene tener un punto de agua común (1). Los puestos de verduras necesitan lavar sus mesones (2). "
      "En la revisión del mes pasado, 9 de 15 puestos dijeron no tener agua cerca (3). Es cierto que instalarlo tiene un costo (4), "
      "pero se puede repartir entre quienes lo usen (5)».")

build(
    O, 2, F2,
    use="Hoy aprendo los nombres de las partes de un argumento para armar y revisar el mío.",
    prior=["Distingo postura de pelea.", "Sé dar un motivo.", "Reconozco un dato que se puede comprobar."],
    explain=[
        "La tesis es la postura que se defiende. Las razones o premisas explican por qué. La evidencia es el apoyo que se puede revisar: un dato, un ejemplo observado, un documento.",
        "El contraargumento es la objeción que otra persona puede plantear. Conceder es reconocer que esa objeción tiene algo cierto. Refutar es responder mostrando por qué no basta para abandonar la tesis.",
        "También importa la selección léxica. «Podría convenir», «probablemente» y «según la revisión» muestran cuánta seguridad hay. «Siempre», «jamás» o «sin duda» afirman mucho y son fáciles de discutir con una sola excepción.",
    ],
    vocab=[("tesis", "postura que se defiende en un argumento"), ("evidencia", "dato, ejemplo o documento que apoya"), ("contraargumento", "objeción a una postura"), ("conceder", "reconocer lo que la objeción tiene de cierto"), ("refutar", "responder una objeción con razones")],
    worked=[
        ("Nombrar las partes", "«Conviene abrir a las 8, porque muchos pasan antes de trabajar».", ["Tesis: conviene abrir a las 8.", "Razón: muchos pasan antes del trabajo."], "Hay tesis y razón; falta evidencia"),
        ("Conceder y responder", "Objeción (inventada): «Abrir antes cansa al personal».", ["Reconozco: es cierto que hay que madrugar.", "Respondo: se puede rotar el turno."], "Es cierto que cansa, pero con turnos rotados se reparte"),
    ],
    mistakes=[("Confundir la razón con la repetición de la tesis.", "«Es bueno porque es bueno» no agrega apoyo.", "La razón debe aportar algo distinto."),
              ("Ignorar las objeciones.", "Quien escucha pensará en ellas igual.", "Nombra la principal y respóndela.")],
    T=[
        ("{F} ¿Qué número marca la tesis? Escribe el número.", "1", "La parte uno expresa la postura que se defiende."),
        ("abc", "{F} ¿Qué parte entrega un dato como evidencia?", "La parte 3", "La parte 1", "La parte 4", "Da cantidades de una revisión que se puede comprobar."),
        ("abc", "{F} ¿Qué es la parte 4?", "Una concesión a un contraargumento", "La tesis de quien interviene", "Un dato de la revisión mensual", "Reconoce que la objeción del costo es cierta."),
        ("abc", "{F} ¿Qué es la parte 5?", "La respuesta a la objeción", "La pregunta inicial", "Un insulto a quien objeta", "Muestra cómo manejar el costo sin abandonar la tesis."),
        ("abc", "{F} ¿Qué función cumple la parte 2?", "Da una razón", "Presenta la objeción", "Cierra la asamblea", "Explica por qué conviene el punto de agua."),
        ("abc", "{F} ¿Qué conector introduce la respuesta a la objeción?", "pero", "porque", "además", "Marca el giro desde lo reconocido a la respuesta."),
        ("=", "{F} ¿Cuántos puestos de la revisión no dijeron que les faltara agua cerca?", "15 - 9", "Se restan del total los que reportaron la falta."),
        ("abc", "{F} ¿Cuál frase expresa la tesis con prudencia?", "Conviene evaluar un punto de agua común", "Sin ninguna duda es lo único posible", "Quien se oponga no entiende nada", "Afirma la postura sin exagerar ni descalificar."),
        ("abc", "¿Cuál es un contraargumento a abrir la biblioteca de noche?", "Faltaría alguien que la atienda a esa hora", "La biblioteca tiene libros para prestar", "Abrir de noche es lo mismo que abrir tarde", "Plantea una dificultad real contra la propuesta."),
        ("abc", "«El bus debe pasar antes porque debe pasar más temprano». ¿Qué falla?", "La razón repite la tesis", "Usa la palabra bus", "No tiene verbo", "No agrega un motivo distinto de la propia postura."),
        ("abc", "{F} ¿Qué evidencia nueva reforzaría la intervención?", "Una cotización del costo y cuántos puestos aportarían", "El color y el tamaño de las llaves de agua que se instalarían en la feria", "Una frase como «todos lo saben»", "Apoya justamente la respuesta sobre el costo."),
        ("abc", "{F} ¿Qué palabra haría la tesis más fácil de refutar?", "siempre", "probablemente", "según", "Una sola excepción bastaría para discutirla."),
        ("abc", "Una persona responde: «Tienes razón en que cuesta». ¿Qué hace?", "Concede", "Refuta", "Presenta su tesis", "Reconoce la validez de lo que otro planteó."),
    ],
    ctx=("abc", "En una reunión de trabajo propones usar cuaderno de novedades. Alguien dice que quita tiempo. ¿Qué respuesta concede y refuta?", "Es verdad que toma unos minutos, pero evita repetir explicaciones en cada cambio de turno", "No toma tiempo, porque quien trabaja bien escribe las novedades sin darse cuenta y sin dejar de atender su puesto", "Entonces no propongo nada nunca más", "Reconoce el costo y lo compara con un beneficio."),
    sc=[("En Lengua y Literatura: ¿qué es la tesis de un argumento?", "La postura que se defiende", "Todo lo demás en el argumento la apoya."),
        ("En Lengua y Literatura: ¿qué diferencia conceder de refutar?", "Conceder reconoce; refutar responde con razones", "Se pueden usar juntas ante una objeción."),
        ("¿Qué palabras muestran prudencia?", "Podría, probablemente, según", "Indican que la afirmación tiene un alcance limitado.")],
    op=("Escribe tu propio argumento sobre el punto de agua, a favor o en contra, con tesis, razón, evidencia o dato por averiguar, una objeción y una respuesta. {F}",
        "En contra por ahora: conviene esperar. Razón: falta saber el costo. Dato por averiguar: una cotización. Objeción: hay puestos sin agua cerca. Respuesta: es cierto, por eso propongo cotizar este mes.",
        ["las cinco partes se distinguen", "no inventa cifras", "responde a la objeción"],
        ["argumento escrito"],
        ["repetir la tesis como razón", "descalificar a quien objeta"],
        "Pregunta: «¿Qué parte apoya directamente tu tesis?»."),
    reinforce="Subraya tesis y razón en tres opiniones inventadas por ti sobre el transporte.",
    extend="Para una misma tesis, escribe dos contraargumentos distintos y respóndelos.",
)

# ============================================================ clase 3
F3 = ("Asunto (de ejemplo): ¿conviene que el taller tenga una pausa activa de cinco minutos? "
      "Material: a) Un encargado anotó que el equipo está de pie varias horas. b) Dos talleres vecinos hacen una pausa y dicen que se organizan sin atrasos. "
      "c) Objeción de un maestro: «Perderemos producción». d) La mutualidad de ejemplo recomienda en su folleto alternar posturas.")

build(
    O, 3, F3,
    use="Hoy veo paso a paso cómo preparar una estrategia de diálogo antes de conversar.",
    prior=["Conozco tesis, razón y evidencia.", "Sé qué es un contraargumento.", "Puedo conceder y responder."],
    explain=[
        "Paso 1: fija el objetivo, por ejemplo acordar una prueba. Paso 2: formula la tesis. Paso 3: elige dos razones y su evidencia. Paso 4: anticipa la objeción más fuerte. Paso 5: prepara la respuesta y algo que podrías ceder.",
        "Los razonamientos se apoyan de distintos modos. Por causa: «si se está mucho de pie, aparece cansancio». Por ejemplo: «otro taller lo hace». Por autoridad: «una institución lo recomienda». Cada tipo tiene límites: el ejemplo ajeno no asegura que aquí resulte igual.",
        "La pausa que aquí se discute es un caso para argumentar. Qué ejercicio conviene a cada persona depende de su condición; ante dudas o molestias se consulta en el centro de salud.",
    ],
    vocab=[("razonamiento por causa", "apoya con lo que provoca algo"), ("razonamiento por ejemplo", "apoya con casos observados"), ("razonamiento por autoridad", "apoya con quien conoce el tema y se identifica"), ("ceder", "aceptar un cambio para llegar a acuerdo")],
    worked=[
        ("Preparar la respuesta a una objeción", "Objeción (inventada): «Reunirse quita horas».", ["Reconozco que usa tiempo.", "Ofrezco algo: reunión corta, quincenal.", "Propongo medir el efecto."], "Es cierto que usa tiempo; probemos 20 minutos cada quince días y revisemos"),
        ("Reconocer el tipo de apoyo", "«La biblioteca del barrio vecino abrió de noche y asistió gente».", ["Es un caso observado en otro lugar.", "No es una causa general ni una autoridad."], "Razonamiento por ejemplo"),
    ],
    mistakes=[("Preparar solo las razones propias.", "La conversación se traba ante la primera objeción.", "Anticípala y prepara respuesta."),
              ("Tratar un ejemplo ajeno como prueba segura.", "Las condiciones pueden ser distintas.", "Di que es un antecedente y propón probar.")],
    T=[
        ("abc", "{F} ¿Qué material es un razonamiento por ejemplo?", "El b, sobre los talleres vecinos", "El c, la objeción del maestro", "El d, el folleto de la mutualidad", "Presenta casos observados en otros lugares distintos."),
        ("abc", "{F} ¿Qué material apela a una autoridad identificada?", "El d, el folleto de la mutualidad", "El a, la anotación del encargado", "El c, la objeción del maestro", "Una institución nombrada recomienda alternar posturas."),
        ("abc", "{F} ¿Qué material es la objeción?", "El c", "El a", "El b", "Es el reparo de que se perderá producción."),
        ("abc", "{F} ¿Cuál es un buen objetivo para la conversación?", "Acordar una prueba y cómo revisarla", "Lograr que el maestro se quede callado", "Imponer la pausa sin consultar", "Un objetivo de acuerdo permite construir con otros."),
        ("abc", "{F} ¿Qué tesis es clara?", "Conviene probar una pausa breve durante un mes", "Las pausas, no sé, tal vez, quizás algo", "El taller es un lugar", "Dice qué se propone y con qué plazo."),
        ("abc", "{F} ¿Qué razonamiento por causa se puede armar con el material a?", "Estar de pie por horas cansa, así que cambiar de postura puede aliviar", "Otros talleres hacen la pausa, así que queda demostrado que en este también funcionará igual", "Lo dice un folleto, así que es ley", "Une una situación con su efecto probable."),
        ("abc", "{F} ¿Qué respuesta a la objeción concede y propone?", "Es cierto que usa minutos; midamos la producción en el mes de prueba", "No se perderá ni un minuto de producción, porque una pausa siempre hace que el equipo trabaje más rápido", "La producción no importa", "Reconoce el costo y propone comprobarlo."),
        ("abc", "{F} ¿Qué límite tiene el material b?", "Lo que resultó allá puede no resultar igual aquí", "Que no menciona ningún taller y por eso no se puede relacionar con este caso", "Es una opinión del maestro", "Las condiciones de cada taller pueden diferir."),
        ("abc", "{F} ¿Qué podrías ceder para llegar a acuerdo?", "El horario de la pausa, para ajustarlo a la producción", "Que no se revise nunca el resultado de la prueba una vez que comience", "La consulta a las personas", "Flexibiliza un detalle sin perder la idea central."),
        ("abc", "{F} Alguien afirma que la pausa curará los dolores de espalda de todos. ¿Qué respondes?", "Ningún material permite asegurar eso; ante molestias, hay que consultar en el centro de salud", "Sí, porque el folleto recomienda alternar posturas y eso basta para asegurar que a todo el equipo se le quitará el dolor", "Entonces nadie necesita controles", "El folleto solo recomienda alternar posturas."),
        ("abc", "¿Qué paso sigue a elegir razones y evidencia?", "Anticipar la objeción más fuerte", "Dar por cerrada la conversación", "Cambiar a un tema más sencillo", "Así se llega preparado a responderla."),
        ("abc", "{F} ¿Qué combinación de apoyos es más sólida?", "Causa, antecedente y recomendación, reconociendo límites", "Una sola frase muy convincente repetida varias veces durante la conversación", "Solo el entusiasmo del grupo", "Apoyos distintos se complementan y se declaran sus límites."),
        ("abc", "¿Qué falla en «Lo dijo alguien muy famoso, así que la pausa sirve»?", "La fama no significa conocer el tema", "Usa un conector de consecuencia", "No menciona un taller", "La autoridad debe saber sobre el asunto discutido."),
    ],
    ctx=("abc", "Vas a pedir un cambio de horario a tu jefatura. ¿Qué preparas además de tus razones?", "La posible objeción, una respuesta y una alternativa", "Una lista de reproches antiguos para usarla si la jefatura dice que no", "Nada, para sonar natural", "La estrategia incluye prever y negociar."),
    sc=[("¿Cuáles son los cinco pasos de la estrategia?", "Objetivo, tesis, razones, objeción y respuesta", "Cada paso prepara el siguiente de la conversación."),
        ("En Lengua y Literatura: ¿qué es un razonamiento por causa?", "El que apoya mostrando lo que provoca algo", "Relaciona una situación con su efecto."),
        ("¿Para qué sirve decidir qué ceder?", "Para facilitar un acuerdo", "Permite ajustar detalles sin abandonar el objetivo.")],
    op=("Completa en tu cuaderno la ficha de estrategia: objetivo, tesis, dos razones con su apoyo, objeción, respuesta y algo que cederías. {F}",
        "Objetivo: acordar una prueba. Tesis: conviene probar un mes. Razones: se está de pie horas (anotación); otros talleres se organizan (ejemplo). Objeción: se pierde producción. Respuesta: la medimos. Cedería el horario.",
        ["los seis campos completos", "apoyos tomados del material", "respuesta que no promete de más"],
        ["ficha de estrategia"],
        ["usar solo opinión", "olvidar la objeción"],
        "Pregunta: «¿Qué harías si la producción bajara en la prueba?»."),
    reinforce="Escribe un razonamiento por causa y otro por ejemplo sobre separar la basura.",
    extend="Prepara la ficha de estrategia desde la postura del maestro que objeta.",
)

# ============================================================ clase 4
F4 = ("Diálogo de práctica (inventado) en una reunión de apoderados de un jardín infantil. "
      "Turno 1, Ana: «Propongo que los avisos vayan por escrito, porque los recados de palabra se pierden». "
      "Turno 2, Beto: «Entonces, a usted le preocupa que no llegue la información, ¿cierto? Yo agregaría que no todos revisan la mochila». "
      "Turno 3, Carla: «¿Qué pasó la última vez?». Turno 4, Ana: «Dos familias no supieron del cambio de horario». Turno 5, Beto: «Podríamos usar nota y mensaje».")

build(
    O, 4, F4,
    use="Hoy practico con apoyo las jugadas del diálogo: parafrasear, preguntar, ampliar y proponer.",
    prior=["Preparo tesis, razones y respuestas.", "Distingo conceder de refutar.", "Sé responder a la idea y no a la persona."],
    explain=[
        "Parafrasear es devolver con tus palabras lo que entendiste antes de responder. Evita discutir con algo que la otra persona no dijo. Se puede iniciar con «si entiendo bien…».",
        "Las preguntas abiertas piden explicar: «¿qué pasó?», «¿cómo lo imaginas?». Las preguntas que ya traen la respuesta, como «¿verdad que es una mala idea?», empujan en vez de averiguar.",
        "Ampliar es sumar algo a la idea de otra persona: «a eso agregaría…». Así el diálogo construye. También se cuida el turno: se espera que termine, se responde breve y se invita a quien no ha hablado.",
    ],
    vocab=[("parafrasear en el diálogo", "repetir con palabras propias lo entendido"), ("pregunta abierta", "la que pide explicar y no solo decir sí o no"), ("ampliar", "sumar algo a la idea de otra persona"), ("turno de habla", "momento en que cada persona participa")],
    worked=[
        ("Parafrasear antes de disentir", "Dicho (inventado): «No voy los sábados porque cuido a alguien».", ["Devuelvo lo entendido.", "Pido confirmación."], "Si entiendo bien, el sábado no puedes por un cuidado, ¿es así?"),
        ("Convertir una pregunta dirigida", "«¿No crees que tu idea es cara?».", ["La pregunta ya trae el juicio.", "La abro para que explique."], "¿Cuánto calculas que costaría tu idea?"),
    ],
    mistakes=[("Responder antes de entender.", "Se discute con algo que no se dijo.", "Parafrasea y confirma."),
              ("Dejar que hablen siempre las mismas personas.", "Se pierden ideas y el acuerdo es débil.", "Invita con respeto, sin obligar.")],
    T=[
        ("abc", "{F} ¿En qué turno alguien parafrasea?", "En el turno 2", "En el turno 1", "En el turno 4", "Beto devuelve la preocupación y pide confirmación."),
        ("abc", "{F} ¿Quién hace una pregunta abierta?", "Carla", "Ana", "Ninguna persona", "Pregunta qué pasó, lo que pide explicar."),
        ("{F} ¿Cuántas familias no supieron del cambio de horario? Escribe el número.", "2", "Ana lo informa en el turno cuatro."),
        ("abc", "{F} ¿Qué turno aporta un hecho como apoyo?", "El turno 4", "El turno 3", "El turno 5", "Cuenta lo que ocurrió con dos familias."),
        ("abc", "{F} ¿Qué hace Beto al decir «Yo agregaría…»?", "Amplía la idea de Ana", "Refuta a Ana", "Cambia de tema", "Suma una dificultad relacionada sin rechazar lo dicho."),
        ("abc", "{F} ¿Qué logra la propuesta del turno 5?", "Combina dos vías para que la información llegue", "Elimina los avisos escritos y deja solo los recados de palabra en la puerta", "Culpa a las familias", "Nota y mensaje atienden la preocupación planteada."),
        ("abc", "{F} ¿Qué diría una persona que parafrasea el turno 5?", "Si entiendo bien, propone avisar por dos medios", "Usted no sabe de lo que habla, porque nunca revisa la mochila", "Yo prefiero hablar de otra cosa", "Reformula la propuesta con otras palabras."),
        ("abc", "{F} ¿Qué pregunta abierta ayudaría después del turno 5?", "¿Cómo avisaríamos a quien no tiene teléfono?", "¿Verdad que es la mejor idea que hemos oído?", "¿Están de acuerdo con la propuesta, sí o no?", "Pide explicar un aspecto sin sugerir la respuesta."),
        ("abc", "Alguien no ha hablado en toda la reunión. ¿Cómo lo invitas?", "¿Quiere agregar algo? Si prefiere, puede hacerlo después", "Hable ahora mismo, por favor, porque todo el grupo está esperando su opinión", "Se nota que no le importa", "Abre el espacio sin presionar ni juzgar."),
        ("abc", "{F} Una persona interrumpe a Ana antes de que dé su razón. ¿Qué se pierde?", "El motivo que permite responder a la idea completa", "El nombre de la reunión y la hora exacta en que cada persona pidió la palabra", "El horario del jardín", "Sin escuchar la razón se responde a una idea a medias."),
        ("abc", "«Ustedes los de siempre solo reclaman». ¿Qué reemplazo cuida el diálogo?", "Escucho varias quejas; ¿cuál es la más urgente?", "Ustedes, los de siempre, mejor guarden silencio hasta que termine la reunión", "Mejor no reclamen nada", "Se centra en el contenido y no etiqueta a nadie."),
        ("abc", "{F} ¿Qué orden de jugadas muestra el diálogo?", "Propuesta, paráfrasis, pregunta, hecho y propuesta combinada", "Primero un insulto, después silencio, luego otro insulto y al final alguien se retira", "Propuesta repetida cinco veces", "Cada turno se apoya en el anterior."),
        ("abc", "Si no estás de acuerdo con una idea, ¿qué haces primero?", "Confirmo que la entendí", "Digo que es absurda", "Miro hacia otro lado", "Entender evita refutar algo que no se dijo."),
    ],
    ctx=("abc", "Un cliente dice molesto: «Nunca llegan a la hora». ¿Qué respuesta usa paráfrasis y pregunta abierta?", "Entiendo que la entrega se atrasó; ¿qué día ocurrió?", "Eso no es cierto, porque nosotros siempre llegamos a la hora", "¿Y usted nunca se atrasa?", "Reconoce lo entendido y pide el dato."),
    sc=[("¿Para qué parafrasear?", "Para comprobar que entendí", "Así se responde a lo que de verdad se dijo."),
        ("En Lengua y Literatura: ¿qué es una pregunta abierta?", "Una que pide explicar", "No se responde solo con sí o no."),
        ("¿Qué significa ampliar una idea?", "Sumar algo a lo dicho por otra persona", "El diálogo construye sobre los aportes.")],
    op=("Agrega tres turnos al diálogo: uno que parafrasee, uno que pregunte abiertamente y uno que cierre con un acuerdo revisable. {F}",
        "Carla: Si entiendo bien, proponen dos medios. Ana: ¿Cómo sabremos si llegó? Beto: Probemos un mes y cada familia firma la nota.",
        ["tres turnos con las tres jugadas", "se conectan con lo anterior", "acuerdo con forma de revisión"],
        ["tres turnos escritos"],
        ["turnos que ignoran lo dicho", "acuerdo vago"],
        "Pregunta: «¿A qué turno responde cada uno de los tuyos?»."),
    reinforce="Convierte tres preguntas de sí o no en preguntas abiertas.",
    extend="Practica con otra persona o por escrito: cada respuesta debe empezar parafraseando.",
)

# ============================================================ clase 5
F5 = ("Caso (inventado): en una bodega se discute prohibir el uso del teléfono durante todo el turno. "
      "Datos: en tres meses se anotaron 5 errores de despacho, 2 de ellos mientras alguien miraba el teléfono. "
      "Una trabajadora debe estar ubicable por un familiar a su cuidado. El encargado dice: «Con prohibición total se acaban los errores».")

build(
    O, 5, F5,
    use="Hoy aplico la estrategia a una conversación de trabajo con intereses distintos.",
    prior=["Preparo una ficha de estrategia.", "Parafraseo y pregunto.", "Cuido que la conclusión no exagere."],
    explain=[
        "En el trabajo, dialogar bien incluye distinguir posiciones e intereses. La posición es lo que se pide («prohibir»); el interés es para qué («evitar errores»). Si se descubre el interés, aparecen más soluciones.",
        "Revisa las premisas ocultas. Quien dice que prohibir acabará con los errores supone que todos vienen del teléfono. Si solo 2 de 5 ocurrieron así, esa premisa no se sostiene entera. Revisa también el falso dilema: presentar solo dos salidas cuando hay más.",
        "La selección léxica ayuda: «propongo», «me preocupa», «¿podríamos probar?» invitan a responder. «Exijo», «es inaceptable» o «cualquiera se da cuenta» cierran puertas. Hay momentos para ser firme, pero con razones.",
    ],
    vocab=[("posición", "lo que alguien pide en una discusión"), ("interés", "la necesidad que hay detrás de lo que se pide"), ("premisa oculta", "idea no dicha que sostiene el razonamiento"), ("excepción", "caso que queda fuera de una regla")],
    worked=[
        ("Separar posición e interés", "Vecino (inventado): «Quiero que se prohíba la música».", ["Posición: prohibir la música.", "Pregunto para qué: quiere dormir después del turno de noche."], "El interés es descansar; se puede acordar un horario"),
        ("Hallar la premisa oculta", "«Hubo un atraso; hay que cambiar de proveedor».", ["Une un atraso con cambiar.", "Supone que el atraso fue culpa del proveedor."], "La premisa oculta es que el proveedor causó el atraso"),
    ],
    mistakes=[("Discutir solo las posiciones.", "Queda un sí contra un no sin salida.", "Pregunta para qué se pide."),
              ("Usar un caso personal para anular toda regla.", "La excepción se puede atender sin quitar el acuerdo.", "Propón la regla y su excepción.")],
    T=[
        ("=", "{F} ¿Cuántos errores no ocurrieron mientras alguien miraba el teléfono?", "5 - 2", "Se restan los asociados al teléfono del total."),
        ("abc", "{F} ¿Cuál es la posición del encargado?", "Prohibir el teléfono en todo el turno", "Reducir los errores de despacho", "Cuidar a un familiar", "Es la medida concreta que pide."),
        ("abc", "{F} ¿Cuál es su interés probable?", "Reducir los errores de despacho", "Que nadie tenga familia", "Comprar teléfonos", "Su frase vincula la medida con acabar los errores."),
        ("abc", "{F} ¿Qué premisa oculta sostiene el encargado?", "Que todos los errores vienen del teléfono", "Que la bodega despacha productos", "Que se anotaron errores", "Sin ella no se concluye que se acabarán."),
        ("abc", "{F} ¿Qué dato permite cuestionar esa premisa?", "Solo 2 de 5 errores ocurrieron mirando el teléfono", "La bodega lleva tres meses anotando cada error de despacho", "Una trabajadora cuida a un familiar", "Los otros tres errores ocurrieron en otra situación."),
        ("abc", "{F} ¿Cuál es el interés de la trabajadora?", "Poder ser ubicada por una urgencia de cuidado", "Poder revisar videos y mensajes mientras hace los despachos", "Que se anoten más errores", "Necesita estar localizable por su familiar."),
        ("abc", "{F} ¿Qué propuesta atiende ambos intereses?", "No usar el teléfono al despachar y dejar un número de la bodega para urgencias", "Prohibir el teléfono en todo momento y no dejar ninguna otra vía para avisar urgencias de la familia", "Permitirlo siempre mientras se despacha", "Cuida la atención y mantiene la ubicación."),
        ("abc", "{F} ¿Qué frase inicia mejor la intervención de la trabajadora?", "Comparto evitar errores; propongo ver cómo recibir urgencias", "Es inaceptable que se atrevan a proponer esto sin pensar en la gente que cuida a su familia", "Cualquiera ve que se equivocan", "Reconoce el interés ajeno antes de plantear el suyo."),
        ("abc", "{F} ¿Qué se debería averiguar sobre los otros errores?", "Qué estaba ocurriendo en cada uno", "Quién tiene el teléfono más caro", "Qué música se escuchaba en casa", "Conocer sus causas permite una solución completa."),
        ("abc", "{F} ¿Se puede concluir que el teléfono no importa?", "No: dos errores ocurrieron mientras se miraba", "Sí: porque dos de cinco es menos de la mitad", "Sí: porque la trabajadora debe estar ubicable", "Una parte de los errores sigue asociada a esa conducta."),
        ("abc", "{F} ¿Qué acuerdo permite revisar la decisión?", "Probar la regla dos meses y comparar los errores anotados", "Aplicar la regla desde ahora y para siempre, sin anotar lo que ocurra después", "Decidir quién gritó más fuerte", "El registro aporta evidencia para mantener o cambiar."),
        ("abc", "{F} Alguien dice: «Si no prohibimos todo, habrá caos». ¿Qué falla?", "Presenta solo dos salidas cuando hay otras", "Menciona la bodega sin describir primero cuántas personas trabajan ahí", "Usa el futuro del verbo", "Existen reglas parciales entre prohibir todo y no hacer nada."),
        ("abc", "{F} ¿Qué harías con la información sobre el familiar?", "Compartir solo lo necesario, si ella quiere", "Contar su situación a todo el edificio", "Exigir que muestre documentos en la reunión", "El diálogo respeta la privacidad de las personas."),
    ],
    ctx=("abc", "Dos compañeros pelean por la ventana abierta. Uno tiene calor y otro frío por la corriente. ¿Qué ayuda?", "Identificar el interés de cada uno y buscar otra forma de ventilar", "Votar de inmediato sin escuchar razones y dejar la ventana como diga quien tenga más votos", "Romper la ventana", "Con los intereses claros aparecen alternativas."),
    sc=[("¿Qué diferencia posición de interés?", "La posición es lo pedido; el interés, para qué", "Descubrir el interés abre más soluciones."),
        ("En Lengua y Literatura: ¿qué es una premisa oculta?", "Una idea no dicha que sostiene el razonamiento", "Conviene sacarla a la vista y revisarla."),
        ("En un diálogo argumentativo, ¿qué es un falso dilema?", "Presentar solo dos salidas habiendo otras", "Obliga a elegir entre extremos sin considerar alternativas.")],
    op=("Escribe un diálogo de seis turnos entre el encargado y la trabajadora que muestre intereses, un dato y un acuerdo con revisión. {F}",
        "Encargado: Propongo prohibir. Trabajadora: Entiendo que quiere evitar errores. Encargado: Sí. Trabajadora: Solo 2 de 5 fueron con teléfono, y debo estar ubicable. Encargado: ¿Qué propone? Trabajadora: No usarlo al despachar, un número de urgencias y revisar en dos meses.",
        ["seis turnos conectados", "usa el dato correctamente", "acuerdo con revisión"],
        ["diálogo escrito"],
        ["que una parte solo ceda sin razón", "inventar cifras"],
        "Pregunta: «¿Qué interés de cada parte queda cuidado?»."),
    reinforce="Escribe posición e interés de tres pedidos inventados del barrio.",
    extend="Reescribe tu diálogo como si la jefatura respondiera con una objeción nueva.",
)

# ============================================================ clase 6
F6 = ("Intervenciones (inventadas) sobre cambiar la fecha de la feria. "
      "P: «Usted propone el cambio porque es flojo». Q: «Una vez llovió en abril, así que en abril siempre llueve». "
      "R: «O cambiamos la fecha o la feria desaparece». S: «Propongo cambiarla porque el registro de ejemplo muestra lluvia en 3 de las últimas 4 ferias de junio; entiendo que algunos ya compraron insumos».")

build(
    O, 6, F6,
    use="Hoy reviso mis aprendizajes: reconozco razonamientos débiles y evalúo mi estrategia.",
    prior=["Sé preparar una estrategia.", "Parafraseo, pregunto y amplío.", "Distingo posición de interés."],
    explain=[
        "Algunos razonamientos parecen buenos, pero fallan. Atacar a la persona en lugar de su idea. Generalizar de un caso a todos. Plantear un falso dilema, es decir, solo dos salidas cuando hay más.",
        "Reconocerlos sirve para corregirse, no para humillar. Se puede responder: «¿Hay otra opción?», «¿Pasó más de una vez?» o «Volvamos a la propuesta».",
        "Para evaluar tu estrategia usa criterios: ¿mi tesis fue clara?, ¿di evidencia?, ¿escuché y respondí a lo dicho?, ¿usé palabras respetuosas?, ¿quedó un acuerdo o una pregunta para seguir? Elige un aspecto para mejorar.",
    ],
    vocab=[("ataque personal", "criticar a quien habla en vez de su idea"), ("generalización apresurada", "sacar una regla de muy pocos casos"), ("falso dilema", "mostrar solo dos salidas habiendo más"), ("criterio", "aspecto con el que se evalúa")],
    worked=[
        ("Corregir un ataque", "«Dices eso porque no sabes nada».", ["Quito el juicio sobre la persona.", "Pregunto por el fundamento."], "¿En qué te basas para decirlo?"),
        ("Abrir un falso dilema", "«O subimos la cuota o cerramos».", ["Presenta solo dos salidas.", "Busco otras: reducir gastos o pedir apoyo."], "También podríamos revisar gastos o buscar apoyo antes de decidir"),
    ],
    mistakes=[("Acusar «falacia» para ganar la discusión.", "Nombrar el error sin explicar no ayuda.", "Explica qué falta y pregunta."),
              ("Autoevaluarse solo con «bien» o «mal».", "No indica qué mejorar.", "Usa criterios y un ejemplo.")],
    T=[
        ("abc", "{F} ¿Cuál es un ataque personal?", "La intervención P", "La intervención Q", "La intervención S", "Califica a quien propone en vez de discutir el cambio."),
        ("abc", "{F} ¿Cuál generaliza desde un solo caso?", "La intervención Q", "La intervención R", "La intervención S", "De una lluvia saca una regla para siempre."),
        ("abc", "{F} ¿Cuál plantea un falso dilema?", "La intervención R", "La intervención P", "La intervención S", "Deja a quien escucha solo dos salidas extremas."),
        ("abc", "{F} ¿Qué hace bien la intervención S?", "Da evidencia y reconoce una dificultad", "Evita decir su propuesta", "Descalifica a quienes compraron", "Apoya con un registro y considera a quienes gastaron."),
        ("=", "{F} Según el registro citado en S, ¿en cuántas de las 4 ferias no llovió?", "4 - 3", "Se restan las lluviosas de las ferias revisadas."),
        ("abc", "{F} ¿Qué pregunta responde con respeto a Q?", "¿Ha llovido en otros abriles o fue solo una vez?", "¿Siempre dice las cosas sin pensarlas antes?", "¿Para qué opina si no sabe del tiempo?", "Pide más casos sin atacar a quien habla."),
        ("abc", "{F} ¿Qué respuesta abre el dilema de R?", "¿Podríamos poner toldos o fijar una fecha alternativa?", "Entonces aceptemos que la feria desaparezca, porque no vale la pena buscar ninguna otra fecha", "No hay nada que hacer", "Muestra que existen más caminos que esos dos."),
        ("abc", "{F} ¿Qué respuesta corrige P?", "¿Qué razones tiene para proponer el cambio?", "El flojo es usted, que tampoco ha propuesto nada para mejorar la feria", "No le conteste a nadie", "Devuelve la atención a las razones."),
        ("abc", "{F} ¿Qué objeción debería responder S?", "Qué pasa con los insumos ya comprados", "De qué color serán los toldos", "Qué edad tiene quien propone", "Ella misma reconoce esa dificultad en su intervención."),
        ("abc", "{F} ¿Basta el registro de S para asegurar que lloverá este junio?", "No: muestra un antecedente, no el futuro", "Sí: tres de cuatro ya es una certeza", "Sí: porque el registro se citó con firmeza", "Los casos pasados indican riesgo, no seguridad."),
        ("abc", "¿Qué criterio permite revisar la escucha?", "Si respondí a lo que la otra persona dijo", "Si logré hablar más tiempo que los demás", "Si terminé mi intervención antes que el resto", "Escuchar se nota en la respuesta."),
        ("abc", "{F} ¿Cuál es una meta de mejora concreta?", "Parafrasear una vez antes de discrepar", "Ser una persona mucho mejor al dialogar", "No equivocarme jamás", "Describe una acción que se puede observar."),
        ("abc", "Al terminar un diálogo sin acuerdo, ¿qué es útil?", "Anotar en qué se coincide y qué queda pendiente", "Declarar ganadora a la persona que haya hablado durante más tiempo", "Prohibir volver a hablar", "Permite continuar la conversación desde lo ya avanzado."),
    ],
    ctx=("abc", "En un grupo alguien escribe: «Si no apoyas la rifa de ejemplo, no te importa el barrio». ¿Qué respondes?", "Me importa; se puede apoyar de otras formas, como ayudar a ordenar", "Entonces no me importa el barrio y prefiero salirme del grupo antes que discutir sobre la rifa", "Tú eres el que no sirve", "Muestra que hay más de dos opciones y no ataca."),
    sc=[("En Lengua y Literatura: ¿qué es generalizar de forma apresurada?", "Sacar una regla de muy pocos casos", "Faltan observaciones para afirmarlo de todos."),
        ("En Lengua y Literatura: ¿qué es un ataque personal?", "Criticar a quien habla en vez de su idea", "Desvía la conversación del asunto que se discute."),
        ("¿Para qué sirven los criterios al autoevaluarse?", "Para saber qué lograste y qué mejorar", "Dan puntos concretos en lugar de un juicio general.")],
    op=("Reescribe P, Q y R como intervenciones válidas y luego evalúa con dos criterios tu propia forma de dialogar. {F}",
        "P: ¿Qué razones hay para cambiar? Q: En abril llovió una vez; revisemos más años. R: Además de cambiar la fecha, podríamos usar toldos. Logro dar razones; quiero mejorar en no interrumpir.",
        ["las tres corregidas sin ataques ni extremos", "dos criterios con ejemplo", "una meta concreta"],
        ["tres frases y autoevaluación"],
        ["solo nombrar el error", "autoevaluación sin ejemplo"],
        "Pregunta: «¿Qué cambiaste para que la frase invite a responder?»."),
    reinforce="Inventa una frase con falso dilema y ábrela con una tercera opción escrita por ti.",
    extend="Elabora una pauta de cinco criterios para observar una reunión.",
)
