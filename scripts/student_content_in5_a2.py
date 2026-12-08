"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 02 (tema, ideas, datos específicos, vocabulario y sonidos).

Las escuchas las lee un adulto en voz alta: el guion va en el enunciado y el estudiante lo tapa.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 02"


def E(rows):
    return [ex(*r) for r in rows]


def lesson(oa, n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        oa, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


def L(text):
    return "Un adulto lee en voz alta (tapa el guion): " + text + " "


# ------------------------------------------------------------------ clase 1: tema e idea general
PETS = L("«I have two pets. My cat sleeps on my bed. My rabbit eats carrots in the garden. I feed them every day.» (pets = mascotas, rabbit = conejo, feed = doy de comer)")
ROOM = L("«This is my bedroom. There is a bed, a desk and a small shelf. My books are on the shelf. I like my room because it is quiet.» (bedroom = dormitorio, shelf = repisa, quiet = tranquilo)")
SPORT = L("«On Fridays our class has sports. We run, we jump and we play volleyball. Everybody has fun.» (Fridays = viernes, run = corremos, everybody = todos)")
BEES = L("«Bees are small but important. They visit flowers. They help plants make fruit. We can plant flowers to help bees.» (bees = abejas, flowers = flores)")

lesson(
    OA, 1,
    "Los guiones de los ejercicios (los lee un adulto), una hoja y lápiz.",
    "Aprenderé a decir de qué trata un texto oral (el tema) y cuál es su idea general, sin perderme en los detalles.",
    ["Sé reconocer si escucho un diálogo, un cuento o una descripción.", "Conozco palabras de animales, casa y deporte."],
    [
        "El tema (topic) es aquello de lo que se habla, y se dice con pocas palabras: pets, my bedroom, sports. La idea general (main idea) es lo más importante que se dice sobre ese tema: por ejemplo, que alguien cuida a sus mascotas. Un detalle (detail) es un dato pequeño, como que el conejo come zanahorias.",
        "Para encontrar el tema, escucha qué palabras pertenecen a un mismo grupo. Cat, rabbit y feed hablan de mascotas. Run, jump y play hablan de deporte. La primera frase muchas veces presenta el tema y la última puede resumir la idea.",
        "Para elegir la idea general, pregúntate si la opción sirve para todo el texto. Si solo sirve para una frase, es un detalle. Si habla de algo que no se escuchó, no corresponde. Escucha una vez completa antes de decidir.",
    ],
    [("topic", "tema: de qué se habla"), ("main idea", "idea general o principal"), ("detail", "detalle: dato pequeño"), ("pets", "mascotas"), ("bedroom", "dormitorio"), ("important", "importante")],
    [
        ("Encontrar el tema", PETS + "¿Cuál es el tema?", ["Agrupo las palabras: cat, rabbit, feed.", "Todas se relacionan con animales de la casa."], "Las mascotas (pets)"),
        ("Separar idea general y detalle", BEES + "¿Es «visitan flores» la idea general?", ["La frase sobre las flores explica una parte.", "Todo el texto dice que las abejas son importantes."], "No, es un detalle; la idea general es que las abejas son importantes"),
    ],
    [
        ("Dar como tema la última palabra escuchada.", "Es la que queda en la memoria.", "Busca la palabra que une la mayoría de las frases."),
        ("Elegir como idea general un dato curioso.", "Los detalles llamativos se recuerdan más.", "Comprueba si tu opción abarca todo el texto."),
    ],
    [
        (ROOM + "¿Cuál es el tema? a) el dormitorio de quien habla b) una biblioteca pública c) una tienda de muebles", "a) el dormitorio de quien habla", "Comienza con This is my bedroom y describe sus cosas."),
        (SPORT + "¿De qué trata? a) de una prueba de matemática b) del deporte de la clase c) de un viaje en bus", "b) del deporte de la clase", "Se nombran correr, saltar y jugar vóleibol."),
        (BEES + "¿Cuál es el tema? a) las frutas b) los perros c) las abejas", "c) las abejas", "Casi todas las frases hablan de ellas."),
    ],
    [
        (PETS + "¿Cuál es la idea general? a) los gatos duermen mucho b) quien habla tiene mascotas y las cuida c) las zanahorias son sanas", "b) quien habla tiene mascotas y las cuida", "Resume el gato, el conejo y la alimentación diaria."),
        (ROOM + "¿Cuál de estas opciones es solo un detalle? a) se describe un dormitorio b) a quien habla le gusta su pieza c) los libros están en la repisa", "c) los libros están en la repisa", "Es un dato pequeño sobre un objeto."),
        (SPORT + "¿Qué título le pondrías? a) Sports Friday b) My Lunch c) A Rainy Night", "a) Sports Friday", "Habla del deporte de los viernes."),
    ],
    [
        (L("«First I wash the dishes. Then I make my bed. I help at home on Saturdays.» (dishes = platos, make my bed = hago la cama)") + "¿Cuál es la idea general? a) cocina para un restaurante b) compra una cama nueva c) ayuda en las tareas de la casa", "c) ayuda en las tareas de la casa", "Las acciones y la frase I help at home apuntan a eso."),
        (L("«It is June. It is cold. We wear coats and drink hot soup.» (June = junio, coats = abrigos)") + "¿Cuál es el tema? a) los días fríos b) las vacaciones en la playa c) una fiesta de cumpleaños", "a) los días fríos", "Cold, coats y hot soup forman ese grupo."),
        (L("«My aunt is a nurse. She works in a clinic. She helps sick people.» (nurse = enfermera, sick = enfermas)") + "¿De qué trata? a) de una enfermedad de la tía b) del trabajo de la tía c) de la casa de la tía", "b) del trabajo de la tía", "Las tres frases explican a qué se dedica."),
    ],
    [
        (BEES + "¿Por qué «plantar flores» no resume todo el texto? a) porque es solo una forma de ayudar b) porque nunca se menciona c) porque habla de perros", "a) porque es solo una forma de ayudar", "Es la última sugerencia, una parte de la idea."),
        (SPORT + "¿Qué palabras permiten reconocer el tema? a) our, on, has b) run, jump, volleyball c) bed, desk, shelf", "b) run, jump, volleyball", "Son palabras del mismo grupo: actividades físicas."),
    ],
    [
        (L("«Tom likes his garden. There is a lemon tree. It is sunny today. Tom waters the garden and takes care of it.» (waters = riega, takes care = cuida)") + "¿Cuál es la idea general? a) hay un limonero b) Tom no tiene jardín c) Tom cuida su jardín", "c) Tom cuida su jardín", "El limonero es un detalle de esa idea."),
        (L("«Where is my sock? It is not under the chair. It is not in the box. Oh! It is on my foot!» (sock = calcetín, foot = pie)") + "¿Qué pasa en general? a) alguien compra calcetines b) alguien busca un calcetín que ya lleva puesto c) alguien ordena una caja de sillas", "b) alguien busca un calcetín que ya lleva puesto", "El final revela que estaba en su pie."),
    ],
    [(L("«Library news: from today you can borrow three books. Come to the library and choose your favourite stories.» (borrow = pedir prestado)") + "Debes contarle a tu curso el tema del aviso. ¿Qué dices? a) las reglas del gimnasio b) el menú del almuerzo c) los préstamos de la biblioteca", "c) los préstamos de la biblioteca", "El aviso habla de pedir libros prestados.")],
    [
        ("¿Qué es «topic»? a) el tema b) un detalle c) un sonido", "a) el tema", "Topic es de lo que trata el texto."),
        (L("«I play the piano, I sing and I dance. Music is fun.» (dance = bailo)") + "¿Cuál es el tema? a) la comida b) el clima c) la música", "c) la música", "Piano, sing y dance son de música."),
        ("¿Qué debe cumplir la idea general? a) servir para todo el texto b) ser la última palabra c) nombrar un número", "a) servir para todo el texto", "Resume el conjunto, no una sola frase."),
    ],
    task("Un adulto lee dos veces: «My family has a Sunday walk. We go to the square. My little brother takes his ball. We buy fruit and we talk.» (square = plaza, walk = paseo). Escribe o di el tema, la idea general y un detalle.",
         "Tema: the Sunday walk (el paseo del domingo). Idea general: la familia pasea junta. Detalle: el hermano lleva su pelota.",
         ["El tema se expresa con pocas palabras.", "La idea general abarca todo el texto.", "El detalle aparece en el guion."],
         "Las tres respuestas anotadas.",
         ["Dar la fruta como tema.", "Repetir la misma frase como idea y como detalle."],
         "Si la idea solo explica una frase, muévanla a la casilla del detalle."),
    "Un adulto dice tres palabras de un grupo y tú nombras el tema.",
    "Cuenta en tres frases sencillas algo de tu casa y que otra persona diga el tema.",
)

# ------------------------------------------------------------------ clase 2: personas, lugares y tiempo
PARTY = L("«Hi, this is Carla. My party is on Saturday at five o'clock. It is at my uncle's house. My friend Pedro is bringing a cake.» (party = fiesta, uncle = tío, bringing = va a traer)")
PLAN = L("«Dad: Where is your sister? Ben: She is at the dentist. Dad: When does she come back? Ben: At half past six. Mum is with her.» (dentist = dentista, come back = vuelve, half past six = seis y media)")
CLUB = L("«The chess club meets in the library on Tuesdays and Thursdays. Mrs. Rojas teaches it. It starts at three.» (chess = ajedrez, teaches = enseña)")

lesson(
    OA, 2,
    "Los guiones (los lee un adulto), una hoja dividida en Who, Where, When y lápiz.",
    "Aprenderé a encontrar datos de personas, lugares y tiempo en lo que escucho.",
    ["Sé reconocer el tema de un texto oral.", "Conozco los números del uno al doce."],
    [
        "Tres preguntas ordenan casi cualquier mensaje. Who pregunta por la persona (quién), Where por el lugar (dónde) y When por el momento (cuándo). Antes de escuchar, escribe esas tres palabras en tu hoja y deja un espacio bajo cada una.",
        "Las personas se reconocen por nombres propios y palabras de familia: uncle, sister, Mrs. Rojas. Los lugares suelen venir después de at o in: at the dentist, in the library. El momento puede ser un día, precedido por on (on Saturday), o una hora, precedida por at (at five o'clock).",
        "La hora en punto se dice con o'clock: five o'clock son las cinco. Half past six significa seis y media. Cuando hay varias personas o varios horarios, une cada dato con su dueño: no basta con oír el nombre, hay que saber qué hace esa persona.",
    ],
    [("who", "quién"), ("where", "dónde"), ("when", "cuándo"), ("o'clock", "en punto (hora)"), ("half past", "y media"), ("on Saturday", "el sábado"), ("uncle", "tío")],
    [
        ("Anotar las tres columnas", PARTY + "Completa Who, Where, When de la fiesta.", ["Who: habla Carla.", "Where: at my uncle's house.", "When: on Saturday at five o'clock."], "Carla; casa de su tío; sábado a las cinco"),
        ("Unir persona y acción", PARTY + "¿Quién lleva la torta?", ["Escucho cake y miro qué nombre está en la misma frase.", "Oigo My friend Pedro is bringing a cake."], "Pedro"),
    ],
    [
        ("Confundir el día con la hora.", "Ambos responden a When.", "Anota los dos: el día va con on y la hora con at."),
        ("Entender half past six como las cinco y media.", "Se piensa que past mira la hora siguiente.", "Past significa pasada: son las seis y además treinta minutos."),
    ],
    [
        (PARTY + "When is the party? (¿Qué día es?) a) on Sunday b) on Saturday c) on Friday", "b) on Saturday", "Carla dice on Saturday."),
        (CLUB + "Where does the club meet? (¿Dónde?) a) in the library b) in the gym c) in the garden", "a) in the library", "Se dice meets in the library."),
        (PLAN + "Who is with the sister? (¿Quién la acompaña?) a) Dad b) Mum c) Ben", "b) Mum", "La última frase es Mum is with her."),
    ],
    [
        (PLAN + "¿Dónde está la hermana? a) en la escuela b) en la casa del tío c) en el dentista", "c) en el dentista", "Ben contesta She is at the dentist."),
        (CLUB + "¿Qué días hay ajedrez? a) lunes y viernes b) martes y jueves c) solo los martes", "b) martes y jueves", "Se escuchan Tuesdays and Thursdays."),
        (CLUB + "¿Quién enseña? a) el señor Rojas b) una alumna c) la señora Rojas", "c) la señora Rojas", "Mrs. se usa para una señora."),
    ],
    [
        (L("«Lola goes to swimming class on Wednesday at four.» (swimming = natación)") + "En una agenda, ¿qué escribes? a) miércoles a las cuatro b) martes a las cuatro c) miércoles a las dos", "a) miércoles a las cuatro", "Wednesday es miércoles y four, cuatro."),
        (L("«The match starts at half past ten in the stadium.» (match = partido, stadium = estadio)") + "¿A qué hora empieza el partido? a) 9:30 b) 10:00 c) 10:30", "c) 10:30", "Half past ten son las diez y media."),
        (L("«Marta is in the kitchen and her brother is in the yard.» (yard = patio)") + "¿Dónde está el hermano de Marta? a) en el patio b) en la cocina c) en el baño", "a) en el patio", "La segunda parte de la frase habla del hermano."),
    ],
    [
        (PARTY + "Una niña anota «Pedro's house». ¿Cómo se corrige? a) la fiesta es en la escuela b) la fiesta es en la casa del tío c) la anotación está bien", "b) la fiesta es en la casa del tío", "Pedro solo lleva la torta; la casa es del tío."),
        (PLAN + "¿Qué dato responde a When? a) at half past six b) at the dentist c) your sister", "a) at half past six", "Es el único que indica un momento."),
    ],
    [
        (L("«Luis has music on Monday, art on Tuesday and sports on Friday.»") + "¿Qué tiene Luis el martes? a) música b) arte c) deporte", "b) arte", "Tuesday va unido a art."),
        (L("«Nina: The bus leaves at eight. Not from the school, from the square.» (leaves = sale)") + "¿Desde dónde sale el bus? a) desde la escuela b) desde la casa de Nina c) desde la plaza", "c) desde la plaza", "Primero se niega la escuela y luego se nombra square."),
    ],
    [(L("«Message: Grandma arrives on Sunday at noon. Please meet her at the train station.» (arrives = llega, noon = mediodía, meet = esperar a alguien)") + "¿A dónde debe ir tu familia? a) al aeropuerto b) a la estación de tren c) al paradero", "b) a la estación de tren", "Se pide esperarla at the train station.")],
    [
        ("¿Qué palabra pregunta por el lugar? a) who b) when c) where", "c) where", "Where significa dónde."),
        (L("«Our cousin Raúl visits us on Thursday.»") + "¿Quién visita? a) el primo Raúl b) el tío Raúl c) el abuelo Raúl", "a) el primo Raúl", "Cousin significa primo."),
        ("¿Cómo se dice «a las tres en punto»? a) on three o'clock b) at half past three c) at three o'clock", "c) at three o'clock", "La hora va con at y en punto es o'clock."),
    ],
    task("Dibuja las columnas Who, Where, When. Un adulto lee dos veces: «Hello, it is Diego. My sister Ana sings in a concert on Friday at seven. It is in the town hall. My parents are going.» (town hall = municipalidad, parents = padres). Completa las columnas y responde quién canta.",
         "Who: Diego (habla), Ana, parents. Where: town hall. When: Friday at seven. Canta Ana.",
         ["Cada columna tiene un dato correcto.", "Anota día y hora.", "Identifica quién canta."],
         "La tabla completa y la respuesta.",
         ["Creer que canta Diego porque él habla.", "Anotar solo la hora sin el día."],
         "Subrayen en el guion la palabra que respalda cada dato."),
    "Un adulto dice un día y una hora y tú los anotas con número.",
    "Deja un recado oral inventado con quién, dónde y cuándo para una persona de tu casa.",
)

# ------------------------------------------------------------------ clase 3: familias de palabras y expresiones
COOK = L("«My mum is a good cook. She cooks rice and beans. Today we are cooking together. The cooker is hot, so I only wash the vegetables.» (cooker = cocina o artefacto, hot = caliente)")
PLAY = L("«Come and play! The players are in the playground. They are playing with a ball. It is playtime.» (playground = patio de juegos, playtime = hora de jugar)")
GREET = L("«Boy: Good morning! How are you? Girl: I'm fine, thanks. And you? Boy: Very well. See you later! Girl: Bye!» (very well = muy bien, see you later = nos vemos)")

lesson(
    OA, 3,
    "Los guiones (los lee un adulto), una hoja para dibujar un árbol de palabras y lápiz.",
    "Aprenderé a usar familias de palabras y expresiones frecuentes como estrategia para entender lo que oigo.",
    ["Puedo anotar quién, dónde y cuándo.", "Conozco saludos como hello y bye."],
    [
        "Una familia de palabras (word family) es un grupo que comparte una parte: cook, cooks, cooking, cooker; play, player, playing, playground. Si conoces la palabra base, puedes adivinar el sentido de las otras cuando las escuchas.",
        "Algunas terminaciones dan pistas. Con -ing, junto a am, is o are, la acción está ocurriendo: we are cooking quiere decir que estamos cocinando. Con -er, a menudo se nombra a la persona que hace algo: player es jugador y teacher es profesor. Cuidado: cooker no es una persona, sino el artefacto para cocinar; la persona es el cook.",
        "Las expresiones frecuentes (everyday expressions) se aprenden enteras: How are you? pregunta cómo estás, I'm fine, thanks responde bien, gracias, y See you later es nos vemos. No las traduzcas palabra por palabra: reconoce el bloque completo y qué respuesta suele venir.",
    ],
    [("word family", "familia de palabras"), ("cook", "cocinero; cocinar"), ("player", "jugador"), ("playground", "patio de juegos"), ("How are you?", "¿cómo estás?"), ("See you later", "nos vemos"), ("thanks", "gracias")],
    [
        ("Descubrir la palabra base", PLAY + "¿Qué palabra base comparten players, playing y playtime?", ["Comparo el comienzo de las tres.", "Todas empiezan con play, que es jugar."], "play"),
        ("Reconocer una expresión", GREET + "¿Qué contesta la niña cuando le preguntan cómo está?", ["Escucho How are you como un solo bloque.", "La respuesta es I'm fine, thanks."], "I'm fine, thanks (bien, gracias)"),
    ],
    [
        ("Pensar que cooker es la persona que cocina.", "La terminación -er suele nombrar personas, pero no siempre.", "Para la persona di cook; cooker es el artefacto."),
        ("Traducir How are you como «cómo es usted».", "Se traduce cada palabra por separado.", "Aprende el bloque entero: sirve para preguntar cómo está alguien."),
    ],
    [
        (COOK + "¿Qué palabra base se repite en distintas formas? a) cook b) wash c) rice", "a) cook", "Se oyen cook, cooks, cooking y cooker."),
        (GREET + "¿Qué expresión se usa para despedirse? a) How are you b) See you later c) I'm fine", "b) See you later", "Significa nos vemos."),
        (PLAY + "¿Qué lugar de la familia de play se nombra? a) playground b) player c) playing", "a) playground", "Ground significa terreno o patio."),
    ],
    [
        (COOK + "¿Qué están haciendo hoy? a) comprando una cocina b) cocinando juntos c) comiendo en la escuela", "b) cocinando juntos", "Se escucha we are cooking together."),
        ("Si teach significa enseñar, ¿qué es un teacher? a) una sala b) una tarea c) quien enseña", "c) quien enseña", "La terminación -er nombra aquí a la persona."),
        ("Alguien te dice «How are you?». ¿Qué respondes? a) See you later b) I'm fine, thanks c) My name is Sam", "b) I'm fine, thanks", "La pregunta es por tu estado."),
    ],
    [
        ("Completa la familia: sing, singing, ___ (la persona que canta). a) singed b) sings c) singer", "c) singer", "Con -er se nombra a quien canta."),
        ("Escuchas «The painter is painting a wall». ¿Qué pasa? a) quien pinta está pintando un muro b) alguien compra pintura c) un muro se cae", "a) quien pinta está pintando un muro", "Painter y painting vienen de paint, pintar."),
        ("Vas saliendo de la casa de un amigo. ¿Qué expresión usas? a) Good morning, how are you b) Nice to meet you c) Bye, see you tomorrow", "c) Bye, see you tomorrow", "Es una despedida con la promesa de verse mañana."),
    ],
    [
        (COOK + "¿Por qué el niño solo lava las verduras? a) porque la cocina está caliente b) porque no le gusta el arroz c) porque la mamá no está", "a) porque la cocina está caliente", "So indica la consecuencia de que el artefacto esté caliente."),
        ("No conoces la palabra «swimmer», pero sí «swim» (nadar). ¿Qué deduces? a) que es una piscina b) que es una persona que nada c) que es un traje", "b) que es una persona que nada", "La base swim más -er nombra al nadador."),
    ],
    [
        (L("«A farmer works on a farm. Farming is hard but nice.» (hard = duro)") + "¿Cuál palabra nombra a la persona? a) farmer b) farm c) farming", "a) farmer", "Farm es la granja y farmer, quien trabaja en ella."),
        (L("«Woman: Thank you for the flowers! Man: You're welcome.» (flowers = flores)") + "¿Qué significa aquí «You're welcome»? a) bienvenida a casa b) de nada c) hasta luego", "b) de nada", "Es la respuesta frecuente a Thank you."),
    ],
    [(L("«Teacher: Excuse me, Tom. Can you help me, please? Tom: Of course!» (of course = por supuesto)") + "¿Qué hace Tom? a) se despide b) pide disculpas c) acepta ayudar", "c) acepta ayudar", "Of course es una forma de decir que sí.")],
    [
        ("¿Qué palabra pertenece a la familia de «read»? a) ready-made b) reader c) road", "b) reader", "Reader es quien lee."),
        ("¿Qué significa «See you later»? a) mucho gusto b) buenas noches c) nos vemos", "c) nos vemos", "Se usa al despedirse."),
        ("«They are dancing» indica que… a) ahora están bailando b) bailaron ayer c) no saben bailar", "a) ahora están bailando", "Are con -ing muestra una acción en curso."),
    ],
    task("Un adulto lee dos veces: «Hi! My friend Leo is a runner. He runs in the park. Today he is running with his dog. See you!» (park = parque). Dibuja un árbol con la palabra run en el tronco y las formas que oíste en las ramas. Anota también la expresión de despedida.",
         "Tronco: run. Ramas: runner (corredor), runs (corre), running (corriendo). Despedida: See you!",
         ["Anota al menos tres formas de la familia.", "Explica una de ellas en español.", "Reconoce la despedida."],
         "El árbol de palabras.",
         ["Agregar una palabra de otra familia como park.", "Olvidar la forma con -ing."],
         "Lean las ramas en voz alta y comprueben que comparten run."),
    "Un adulto dice play, player o playing y tú muestras un gesto para cada una.",
    "Busca en tu cabeza otra familia que conozcas, por ejemplo con swim, y dila en voz alta.",
)

# ------------------------------------------------------------------ clase 4: sonidos que riman y vocales
RHYME = L("«The cat in the hat sat on a mat. The bee in the tree can see me.» (hat = sombrero, mat = alfombrita, bee = abeja)")
SHEEP = L("«A sheep is on a ship. The ship is big. The sheep sleeps.» (sheep = oveja, ship = barco, sleeps = duerme)")

lesson(
    OA, 4,
    "Las palabras y frases de los ejercicios (las lee un adulto, despacio) y una hoja.",
    "Empezaré a familiarizarme con sonidos del inglés: palabras que riman y la diferencia entre la i corta y la i larga.",
    ["Sé reconocer familias de palabras.", "En español reconozco cuando dos palabras riman."],
    [
        "Dos palabras riman (rhyme) cuando terminan con el mismo sonido: cat y hat; tree y see; day y play. En inglés importa cómo suena, no cómo se escribe: two (dos, suena «tu») y shoe (zapato, suena «shu») riman aunque sus letras finales sean distintas. Ayudas para leer en voz alta: tree «tri», see «si», day «déi», play «pléi», night «náit», kite «káit».",
        "El inglés tiene sonidos que se parecen y cambian el significado. En ship (barco) la i es corta y relajada, un poco más abierta que la i del español, casi hacia la e. En sheep (oveja) el sonido es largo y tenso, como una i estirada: «shiip». Otros pares son sit (sentarse) y seat (asiento), y live (vivir) y leave (irse).",
        "Para comparar, pide que la persona que lee diga las dos palabras despacio y escucha cuánto dura la vocal. Repite en voz baja, sin vergüenza: no se trata de imitar un acento perfecto, sino de notar la diferencia. Una sonrisa amplia ayuda a producir la i larga.",
    ],
    [("rhyme", "rimar: terminar con el mismo sonido"), ("sound", "sonido"), ("ship", "barco (i corta)"), ("sheep", "oveja (i larga)"), ("tree", "árbol"), ("shoe", "zapato")],
    [
        ("Encontrar rimas", RHYME + "Nombra las palabras que riman con cat.", ["Escucho el final de cat: suena «at».", "Hat, sat y mat terminan igual."], "hat, sat, mat"),
        ("Comparar vocales", SHEEP + "¿Cuál palabra tiene la i larga, ship o sheep?", ["Pido oírlas despacio.", "En sheep la vocal dura más."], "sheep"),
    ],
    [
        ("Decidir la rima mirando solo las letras.", "En español la escritura y el sonido casi siempre coinciden.", "Di las dos palabras en voz alta y compara el final."),
        ("Pronunciar ship y sheep exactamente igual.", "El español tiene una sola i.", "Estira la vocal en sheep y acórtala en ship."),
    ],
    [
        (RHYME + "¿Qué palabra rima con tree? a) hat b) cat c) see", "c) see", "Tree y see terminan en i larga."),
        ("¿Qué palabra rima con «day»? a) play b) dog c) desk", "a) play", "Day y play terminan con el sonido «ei»."),
        (SHEEP + "¿Qué animal duerme? a) un barco b) una oveja c) un gato", "b) una oveja", "Sheep, con la i larga, es la oveja."),
    ],
    [
        ("¿Cuáles dos palabras riman? a) two y shoe b) two y toe c) shoe y show", "a) two y shoe", "Ambas terminan con el sonido «u» largo."),
        ("¿Qué par se diferencia solo en el largo de la vocal i? a) cat y dog b) ship y sheep c) day y play", "b) ship y sheep", "Una es corta y la otra larga."),
        ("¿Qué palabra tiene el mismo sonido de vocal que «seat»? a) ship b) sit c) sheep", "c) sheep", "Seat y sheep tienen la i larga."),
    ],
    [
        ("Completa la rima: «I can see a bee on a ___». a) flower b) tree c) table", "b) tree", "Tree rima con see y bee."),
        ("Completa la rima: «The dog sat on a ___» (log = tronco). a) bed b) chair c) log", "c) log", "Log, que es un tronco, rima con dog."),
        ("Quieres pedir un asiento. ¿Qué palabra necesitas con i larga? a) seat b) sit c) set", "a) seat", "Seat significa asiento y su vocal es larga."),
    ],
    [
        ("¿Por qué «shoe» y «two» riman si se escriben distinto? a) porque tienen las mismas letras b) porque nombran lo mismo c) porque el sonido final es igual", "c) porque el sonido final es igual", "La rima depende del sonido."),
        ("¿Qué frase cambia de significado si alargas mal la i de «ship»? a) I see a ship b) I see a cat c) I see a tree", "a) I see a ship", "Podría entenderse sheep, una oveja."),
    ],
    [
        (L("«Night, light, kite, tree.» (kite = volantín)") + "¿Qué palabra NO rima con las demás? a) night b) tree c) kite", "b) tree", "Las otras tres terminan con el sonido «ait»."),
        (L("«I live here. I leave at six.» (leave = me voy)") + "¿En cuál frase se oye la i larga? a) en la segunda b) en la primera c) en ninguna", "a) en la segunda", "Leave tiene vocal larga y live, corta."),
    ],
    [("Escribes una tarjeta que rime: «Roses are red, I go to ___». a) sleep b) bed c) school", "b) bed", "Red y bed terminan con el mismo sonido.")],
    [
        ("¿Qué significa «rhyme»? a) correr b) dibujar c) rimar", "c) rimar", "Es terminar con sonidos iguales."),
        ("¿Cuál rima con «car»? a) cat b) star c) cup", "b) star", "Car y star terminan en el sonido «ar»."),
        ("¿Qué palabra es «barco»? a) sheep b) shoe c) ship", "c) ship", "Se dice con i corta."),
    ],
    task("Un adulto lee despacio estas palabras: cat, bee, hat, tree, mat, see. Escríbelas en dos grupos según rimen y dibuja una escena que use una palabra de cada grupo. Luego di en voz alta ship y sheep.",
         "Grupo 1: cat, hat, mat. Grupo 2: bee, tree, see. Dibujo de un gato mirando un árbol. Digo ship corto y sheep largo.",
         ["Agrupa las seis palabras por su sonido final.", "El dibujo usa una de cada grupo.", "Intenta marcar la diferencia de largo."],
         "Los dos grupos, el dibujo y la lectura en voz alta.",
         ["Mezclar bee con hat.", "Decir ship y sheep con igual duración."],
         "Repitan cada grupo seguido para oír si suena parejo."),
    "Un adulto dice dos palabras y tú levantas el pulgar si riman.",
    "Di una rima corta propia con day y play.",
)

# ------------------------------------------------------------------ clase 5: sonidos iniciales y repaso autónomo
SHOP = L("«She sells shoes in a small shop. The shoes are cheap. A child chooses a cheese sandwich next door.» (sells = vende, cheap = barato, next door = al lado)")
THREE = L("«Three thin birds think about a thick book. This is their book.» (thin = flaco, thick = grueso, their = de ellos)")
FAIR = L("«Welcome to the school fair! The music show is in the gym at two. Miss Vera sells cheese pies near the big tree.» (fair = feria, pies = empanadas o tartas)")

lesson(
    OA, 5,
    "Las frases de los ejercicios (las lee un adulto) y una hoja para apuntes.",
    "Escucharé con autonomía: reconoceré sonidos iniciales como sh, ch y th, y también el tema y los datos de un texto.",
    ["Sé reconocer rimas.", "Puedo anotar quién, dónde y cuándo."],
    [
        "Algunos sonidos del inglés se escriben con dos letras. Sh suena como cuando se pide silencio: she, shoes, shop. Ch suena como en la palabra chileno: cheese, child, chair. Con solo ese primer sonido, shop (tienda) y chop (cortar en trozos) son palabras distintas.",
        "Th es nuevo para muchos hablantes de español. La lengua toca suavemente los dientes y sale aire: three, think, thin. En this y their la voz además vibra, parecido a la d de «cada». Si cambias th por t, three (tres) puede sonar como tree (árbol).",
        "La repetición de un mismo sonido inicial se llama aliteración: she sells shoes. Escucharla ayuda a fijar el oído. Cuando además te pregunten por el sentido, vuelve a lo conocido: tema, idea general, personas, lugares y horas.",
    ],
    [("sh", "sonido de shoes (zapatos)"), ("ch", "sonido de cheese (queso)"), ("th", "sonido de three (tres)"), ("shop", "tienda"), ("chair", "silla"), ("thin", "delgado")],
    [
        ("Agrupar por sonido inicial", SHOP + "¿Qué palabras empiezan como she?", ["Escucho el soplo suave del comienzo.", "Shoes y shop empiezan igual; cheap y cheese no."], "shoes, shop"),
        ("Distinguir th y t", THREE + "¿Se dice three birds o tree birds?", ["Escucho si sale aire entre la lengua y los dientes.", "El texto habla de la cantidad de pájaros."], "Three birds: tres pájaros"),
    ],
    [
        ("Pronunciar shoes como «chus».", "En Chile la sh se confunde a veces con ch.", "No cierres del todo la boca: deja salir el aire continuo."),
        ("Decir tree cuando quieres decir three.", "El sonido th no es habitual en español.", "Apoya la punta de la lengua en los dientes y sopla."),
    ],
    [
        (SHOP + "¿Qué palabra empieza con el sonido ch? a) cheese b) shop c) shoes", "a) cheese", "Su comienzo suena como en chileno."),
        (THREE + "¿Cuántos pájaros hay? a) dos b) trece c) tres", "c) tres", "Se escucha three, con th."),
        ("¿Qué palabra empieza con el mismo sonido que «shop»? a) ship b) chip c) tip", "a) ship", "Ambas comienzan con sh."),
    ],
    [
        (FAIR + "¿Cuál es el tema? a) una clase de música b) la feria de la escuela c) una receta de queso", "b) la feria de la escuela", "Comienza dando la bienvenida a la feria."),
        (FAIR + "¿Dónde es el show de música? a) en el gimnasio b) junto al árbol c) en la biblioteca", "a) en el gimnasio", "Se dice in the gym."),
        (FAIR + "¿Quién vende las empanadas de queso? a) un niño b) Miss Vera c) la banda", "b) Miss Vera", "Su nombre está en la frase con sells."),
    ],
    [
        ("Clasifica «chicken» según su sonido inicial. a) como she b) como three c) como cheese", "c) como cheese", "Chicken empieza con ch."),
        ("¿Qué palabra usas para el número 3? a) tree b) three c) free", "b) three", "Free significa libre y tree, árbol."),
        ("¿Qué frase repite el sonido sh al comienzo de dos palabras? a) The child has a chair b) Tom has a toy c) She has a shell", "c) She has a shell", "She y shell empiezan igual."),
    ],
    [
        (SHOP + "¿Qué idea tiene sentido según lo escuchado? a) se venden zapatos baratos b) se regalan zapatos caros c) se arreglan sillas", "a) se venden zapatos baratos", "Se dice sells y cheap."),
        (THREE + "Alguien entiende que hay árboles flacos. ¿Qué sonido confundió? a) sh con ch b) b con v c) th con t", "c) th con t", "Three se oyó como tree."),
    ],
    [
        (L("«Chip, ship, chip, chip.»") + "¿Cuál de las cuatro palabras es distinta? a) la segunda b) la primera c) la cuarta", "a) la segunda", "Solo la segunda empieza con sh."),
        (L("«My mother and my father are here with their baby.»") + "¿Qué palabras de esta frase comparten el sonido th con voz? a) my, baby, here b) mother, father, their c) are, and, baby", "b) mother, father, their", "Las tres tienen la th vibrada."),
    ],
    [(FAIR + "Quieres ver el show. ¿A qué hora vas y a qué lugar? a) a las dos, al gimnasio b) a las dos, junto al árbol c) a las tres, al gimnasio", "a) a las dos, al gimnasio", "El aviso une music show con gym y two.")],
    [
        ("¿Qué palabra empieza con th? a) tent b) think c) ship", "b) think", "Think significa pensar."),
        ("¿Qué significa «chair»? a) tienda b) queso c) silla", "c) silla", "Chair empieza con ch."),
        ("¿Qué haces para pronunciar th? a) cerrar los labios b) tocar los dientes con la lengua y soplar c) toser suavemente", "b) tocar los dientes con la lengua y soplar", "Así sale el aire propio de ese sonido."),
    ],
    task("Sin ayuda, escucha dos veces: «On Saturday, Shirley and Charlie go to the market. They buy cherries and three shirts.» (cherries = cerezas, shirts = camisas). Anota quién, dónde y cuándo; agrupa las palabras con sh y con ch; y lee las dos listas en voz alta.",
         "Quién: Shirley y Charlie. Dónde: market. Cuándo: Saturday. Con sh: Shirley, shirts. Con ch: Charlie, cherries.",
         ["Responde quién, dónde y cuándo.", "Forma los dos grupos de sonido.", "Lee los grupos intentando diferenciarlos."],
         "Los apuntes y la lectura oral.",
         ["Poner Shirley en el grupo ch.", "Confundir el mercado con la escuela."],
         "Escuchen de nuevo cada par y marquen el comienzo con un color."),
    "Un adulto dice she o chip y tú señalas la letra inicial correcta escrita en un papel.",
    "Inventa una frase corta donde dos palabras empiecen con sh y léela.",
)
