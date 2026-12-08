"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 02 (identificar en textos escuchados).

Las «escuchas» las lee un adulto; el guion va escrito en el enunciado y el estudiante lo tapa. Textos originales.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN06 OA 02"
ADULT = "Un adulto lee en voz alta (tapa el guion): "
MAT = "Los guiones escritos en cada ejercicio, que lee un adulto; una hoja para taparlos y lápiz."


def E(rows):
    return [r if isinstance(r, dict) else ex(*r) for r in rows]


def lesson(n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        OA, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


# ---------------------------------------------------------------- clase 1: tema e idea general
PENGUIN = "«Penguins are birds, but they cannot fly. They swim very well. Some penguins live on the coast of Chile. We must not touch them or give them food.» (penguin = pingüino, fly = volar, coast = costa, must not = no debemos)"
JOBS = "«In our street many people help us. The baker makes bread. The firefighter puts out fires. The vet looks after our pets.» (firefighter = bombero, puts out = apaga, vet = veterinario, looks after = cuida, pets = mascotas)"
SCREEN = "«Phones are useful, but too much screen time is bad for sleep. Turn off your phone one hour before bed and read a book instead.» (screen time = tiempo de pantalla, useful = útiles, instead = en cambio)"

lesson(
    1, MAT,
    "Aprenderé a decir el tema y la idea general de un texto oral. Sirve para entender lo principal sin perderme en los detalles.",
    ["Conozco birds, bread y phone.", "Sé escuchar buscando palabras repetidas."],
    [
        "El tema (topic) responde «¿de qué se habla?» y se dice en pocas palabras: los pingüinos, los trabajos del barrio. La idea general (main idea) responde «¿qué se dice sobre ese tema?» y es una oración completa.",
        "Para hallar el tema, escucha las palabras que vuelven una y otra vez. Para hallar la idea general, junta lo que dicen todas las frases. Si cada frase presenta una persona que ayuda, la idea es que muchas personas ayudan en el barrio.",
        "Un detalle (detail) es un solo dato, como que los pingüinos nadan bien. No lo confundas con la idea general. Las palabras but (pero) y we must (debemos) suelen señalar lo importante: un contraste o un consejo.",
    ],
    [("topic", "tema"), ("main idea", "idea general"), ("detail", "detalle"), ("penguin", "pingüino"), ("firefighter", "bombero o bombera"), ("vet", "veterinario o veterinaria")],
    [
        ("Hallar el tema", ADULT + JOBS + " ¿Cuál es el tema?", ["Oigo baker, firefighter y vet.", "Todos son trabajos de personas que ayudan."], "Las personas que ayudan en el barrio"),
        ("Hallar la idea general", ADULT + SCREEN + " ¿Cuál es la idea general?", ["El tema es el uso del teléfono.", "But anuncia el problema: demasiada pantalla daña el sueño.", "El final aconseja apagarlo."], "Usar mucho la pantalla afecta el sueño y conviene apagar el teléfono antes de dormir"),
    ],
    [("Decir un detalle como si fuera la idea general.", "El detalle llama la atención.", "Comprueba que tu frase sirva para todo el texto."), ("Dar un tema demasiado amplio como «cosas».", "No se escuchan las repeticiones.", "Usa la palabra que más vuelve: penguins, phone.")],
    [
        (ADULT + PENGUIN + " ¿Cuál es el tema? a) los pingüinos b) los aviones", "a) los pingüinos", "Penguins se repite y el texto habla de ellos."),
        (ADULT + JOBS + " ¿Cuántos trabajadores se mencionan? a) tres b) cinco", "a) tres", "Son baker, firefighter y vet."),
        (ADULT + SCREEN + " ¿Cuánto tiempo antes de dormir se debe apagar el teléfono? a) una hora b) un día entero", "a) una hora", "Se oye one hour before bed."),
    ],
    [
        (ADULT + PENGUIN + " ¿Cuál es la idea general? a) son aves que no vuelan, nadan bien y hay que respetarlas b) todos los pingüinos viven en el desierto c) los pingüinos vuelan muy alto", "a) son aves que no vuelan, nadan bien y hay que respetarlas", "Resume todas las frases del texto."),
        (ADULT + "«Our city has a new bike lane. It is safe, it is quiet and children can ride to school.» (bike lane = ciclovía, safe = segura, ride = ir en bicicleta). ¿Qué idea resume mejor? a) la nueva ciclovía permite ir seguro en bicicleta b) los niños ya no van a la escuela", "a) la nueva ciclovía permite ir seguro en bicicleta", "Reúne lo que dicen las dos frases."),
        (ADULT + SCREEN + " Además del problema, ¿qué cosa buena dice el texto de los teléfonos? a) que son útiles b) que son baratos c) que ayudan a dormir", "a) que son útiles", "Empieza con Phones are useful."),
    ],
    [
        (ADULT + PENGUIN + " Escribe un detalle sobre lo que los pingüinos hacen bien.", "Nadan muy bien", "El texto dice They swim very well."),
        (ADULT + SCREEN + " ¿Qué actividad propone en reemplazo? a) leer un libro b) jugar videojuegos", "a) leer un libro", "Read a book instead significa leer en cambio."),
        (ADULT + "«On Mondays we sort glass, paper and plastic at school. Each bin has a color.» (sort = separamos, bin = basurero). ¿Cuál es el tema? a) el reciclaje en la escuela b) los colores del arcoíris", "a) el reciclaje en la escuela", "Sort, glass, paper y bin hablan de reciclar."),
    ],
    [
        ("Javiera dice que la idea general del texto de los pingüinos es «nadan bien». ¿Qué tiene su respuesta? a) es solo un detalle b) es completa", "a) es solo un detalle", "Deja fuera que no vuelan y que hay que respetarlos."),
        (ADULT + SCREEN + " ¿Qué palabra introduce el problema? a) but b) one", "a) but", "But contrasta lo útil con lo dañino."),
    ],
    [
        (ADULT + "«My grandpa grows tomatoes and mint. He waters them early. Sometimes snails eat the leaves.» (mint = menta, snails = caracoles). ¿Qué título resume mejor? a) Grandpa's garden b) Snails in the city", "a) Grandpa's garden", "Todo el texto habla del huerto del abuelo; los caracoles son un detalle."),
        (ADULT + JOBS + " Escribe en inglés el trabajo de quien cuida mascotas.", "vet", "El texto dice The vet looks after our pets."),
    ],
    [(ADULT + "«Notice: the health center will teach first aid on Saturday. Neighbors are invited.» (first aid = primeros auxilios, invited = invitados). Una vecina pregunta de qué trata el aviso: ¿qué le respondes en español?", "De un curso de primeros auxilios el sábado para los vecinos", "Reúne la actividad, el día y los destinatarios.")],
    [("¿Qué pregunta responde el topic?", "De qué se habla", "El tema se dice en pocas palabras."), ("¿Qué es un detail?", "Un dato puntual", "Apoya la idea general."), ("¿A qué persona se le llama vet?", "Veterinario o veterinaria", "Es quien cuida animales.")],
    task("Un adulto lee dos veces: «Walking to the market is good for you. You move your legs, you see your neighbors and you save money.» (save money = ahorrar dinero). Escribe en una hoja el tema en tres palabras como máximo, la idea general en una oración y un detalle.", "Tema: caminar al mercado. Idea: caminar al mercado trae varios beneficios. Detalle: se ahorra dinero.", ["tema breve", "idea general en oración", "detalle del texto"], ["hoja con tres partes", "explicación oral"], ["repetir un detalle como idea", "agregar beneficios no dichos"], "Di qué parte quedó clara y revisen juntos si la idea cubre los tres beneficios."),
    "Pide que te lean el texto de los trabajos y cuenta con los dedos cada persona que oigas.",
    "Escribe un título en inglés de tres palabras para cada uno de los textos de la clase.",
)

# ---------------------------------------------------------------- clase 2: personas, lugares, tiempo, acciones
PLAN = "«Mum: Nico, your cousin Paz arrives on Friday at six. Please meet her at the bus station. Nico: OK. Will Uncle Raúl drive us home? Mum: Yes, he will.» (arrives = llega, meet = ir a buscar, drive = llevar en auto)"
DAY = "«Mr. Lee is a chef. He starts work at nine in a hotel kitchen. At noon he cooks soup. In the evening he cycles home.» (chef = cocinero, starts = empieza, noon = mediodía, cycles = va en bicicleta)"

lesson(
    2, MAT + " Una tabla con las columnas Who, Where, When y What.",
    "Aprenderé a ubicar quién, dónde, cuándo y qué hace. Sirve para anotar datos de un plan o de una rutina.",
    ["Sé decir el tema de un texto.", "Conozco los números del 1 al 12."],
    [
        "Cada pregunta pide un tipo de dato. Who (quién) pide una persona; where (dónde), un lugar; when (cuándo), un momento; what ... do (qué hace), una acción. Si sabes qué tipo de dato buscas, lo reconoces al escucharlo.",
        "Los lugares suelen ir tras at o in: at the bus station, in a hotel kitchen. Los momentos llevan on para días (on Friday), at para horas (at six) e in the evening o in the morning para partes del día.",
        "Las acciones son verbos: arrive (llegar), meet (ir a buscar), drive (conducir), cook (cocinar), cycle (andar en bicicleta). En rutinas con he o she el verbo lleva s: he starts, she cooks.",
    ],
    [("who / where / when", "quién / dónde / cuándo"), ("arrive", "llegar"), ("bus station", "terminal de buses"), ("chef", "cocinero o cocinera"), ("noon", "mediodía"), ("evening", "tarde-noche")],
    [
        ("Completar la tabla", ADULT + "«The school concert is on Sunday at four in the town hall. Your brother Tito will sing.» (town hall = municipalidad, sing = cantar). ¿Quién canta, cuándo es el concierto y dónde?", ["Who: brother Tito.", "When: on Sunday at four.", "Where: the town hall."], "Canta Tito el domingo a las cuatro en la municipalidad"),
        ("Seguir la rutina", ADULT + DAY + " ¿Qué hace Mr. Lee al mediodía?", ["La pregunta pide una acción.", "Busco At noon.", "Oigo he cooks soup."], "Cocina sopa"),
    ],
    [("Anotar una persona cuando preguntan un lugar.", "No se atiende a la palabra interrogativa.", "Antes de oír, marca who, where, when o what."), ("Confundir la hora de inicio con la de otra acción.", "Hay varios momentos seguidos.", "Une cada hora con su verbo.")],
    [
        (ADULT + PLAN + " ¿Quién llega? a) la prima Paz b) la abuela Rosa", "a) la prima Paz", "Mamá dice your cousin Paz arrives."),
        (ADULT + DAY + " ¿Cuál es el trabajo de Mr. Lee? a) cocinero b) chofer", "a) cocinero", "Mr. Lee is a chef."),
        (ADULT + DAY + " ¿A qué hora empieza a trabajar? a) a las nueve b) a las cinco", "a) a las nueve", "Se oye at nine."),
    ],
    [
        (ADULT + PLAN + " ¿Dónde debe esperar Nico a su prima? a) en la terminal de buses b) en la escuela c) en el aeropuerto", "a) en la terminal de buses", "Mamá pide meet her at the bus station."),
        (ADULT + PLAN + " ¿Quién los llevará a casa? a) el tío Raúl b) el papá", "a) el tío Raúl", "Mamá responde Yes, he will sobre Uncle Raúl."),
        (ADULT + DAY + " ¿Cómo vuelve a casa? a) en bicicleta b) caminando", "a) en bicicleta", "He cycles home."),
    ],
    [
        (ADULT + DAY + " ¿En qué lugar trabaja? Escribe en inglés las dos últimas palabras del lugar.", "hotel kitchen", "Se oye in a hotel kitchen."),
        (ADULT + PLAN + " ¿Qué día llega Paz? Escribe en inglés.", "Friday", "El guion dice arrives on Friday."),
        (ADULT + "«Sara and Ben swim at the city pool on Tuesdays after school.» (pool = piscina). ¿Dónde nadan? a) en la piscina de la ciudad b) en el río", "a) en la piscina de la ciudad", "Se oye at the city pool."),
    ],
    [
        ("Para anotar la respuesta de «When does the match start?», ¿qué dato buscas? a) una hora o un día b) un nombre de persona", "a) una hora o un día", "When pregunta por un momento."),
        (ADULT + DAY + " ¿Qué pasa primero? a) empieza a trabajar b) cocina la sopa", "a) empieza a trabajar", "A las nueve ocurre antes que al mediodía."),
    ],
    [
        (ADULT + "«Dr. Ana works at the clinic on Mondays and at the school on Wednesdays.» (clinic = consultorio). ¿Dónde está los miércoles? a) en la escuela b) en el consultorio", "a) en la escuela", "Wednesdays va unido a at the school."),
        (ADULT + "«Tom washes the car, Lu feeds the dog and Dad cooks.» (feeds = alimenta). ¿Quién alimenta al perro?", "Lu", "El guion dice Lu feeds the dog."),
    ],
    [(ADULT + "«The train to Rancagua leaves from platform two at half past eight.» (platform = andén, half past eight = ocho y media). Estás en la estación: ¿desde qué andén sale?", "Del andén dos", "Se oye from platform two.")],
    [("¿Qué pide Where?", "Un lugar", "Es la pregunta de dónde."), ("Para decir el día en que alguien llega, ¿qué preposición usas?", "on", "Se dice on Friday."), ("¿Qué significa noon?", "Mediodía", "Son las doce del día.")],
    task("Un adulto lee dos veces: «My neighbor Rita is a gardener. On Saturdays she plants flowers in the square at ten.» (gardener = jardinera, square = plaza). Completa una tabla Who, Where, When, What con palabras en inglés.", "Who: Rita. Where: square. When: Saturdays at ten. What: plants flowers.", ["completa las cuatro columnas", "usa datos oídos", "escribe en inglés legible"], ["tabla llena", "lectura en voz alta"], ["cambiar la hora", "poner el lugar en When"], "Marca las columnas bien resueltas y vuelve a oír preguntando solo por la que faltó."),
    "Haz a una persona de tu casa preguntas con Where y When sobre su semana, en español o en inglés.",
    "Cuenta en inglés la rutina de un trabajo inventado usando at para la hora y una acción con s.",
)

# ---------------------------------------------------------------- clase 3: familias de palabras y expresiones
FARM = "«Ana's family are farmers. They farm potatoes. Their farm is near a lake. How lovely! Ana says: See you at the farm!» (farmer = agricultor, to farm = cultivar, lovely = lindo, see you = nos vemos)"
SWIM = "«Leo loves to swim. He is a good swimmer. He goes to swimming lessons. Coach: Well done, Leo! Leo: Thanks a lot!» (lesson = clase, well done = bien hecho, thanks a lot = muchas gracias)"

lesson(
    3, MAT,
    "Aprenderé a reconocer familias de palabras y expresiones frecuentes. Sirve para adivinar palabras nuevas a partir de una conocida.",
    ["Conozco farm, swim, paint y teach.", "Sé ubicar personas y acciones."],
    [
        "Una familia de palabras (word family) comparte una parte: farm (granja o cultivar), farmer (agricultor); swim (nadar), swimmer (nadador), swimming (natación); paint (pintar), painter (pintor); teach (enseñar), teacher (profesor).",
        "La terminación -er suele convertir una acción en la persona que la hace. La forma -ing suele nombrar la actividad: swimming. Al duplicar la consonante en swimmer, la raíz swim se sigue reconociendo.",
        "Las expresiones frecuentes (everyday expressions) se entienden enteras: Well done! (¡Bien hecho!), Thanks a lot (muchas gracias), See you! (¡nos vemos!), No problem (no hay problema), Of course (por supuesto), Never mind (no importa).",
    ],
    [("farm / farmer", "granja o cultivar / agricultor"), ("swim / swimmer", "nadar / nadador"), ("paint / painter", "pintar / pintor"), ("Well done!", "¡Bien hecho!"), ("Of course", "por supuesto"), ("Never mind", "no importa")],
    [
        ("Armar la familia", ADULT + SWIM + " ¿Qué palabras de la familia de swim oyes?", ["Oigo to swim.", "Oigo swimmer.", "Oigo swimming lessons."], "swim, swimmer y swimming"),
        ("Entender una expresión", ADULT + SWIM + " ¿Qué quiere decir el entrenador con Well done?", ["Habla a Leo, buen nadador.", "Es un elogio."], "Que Leo lo hizo muy bien"),
    ],
    [("Traducir palabra por palabra una expresión.", "Se cree que cada palabra funciona sola.", "Aprende la expresión completa y cuándo se usa."), ("Pensar que farmer y farm no se relacionan.", "No se mira la raíz.", "Subraya la parte común y di qué agrega la terminación.")],
    [
        (ADULT + FARM + " ¿Qué es la familia de Ana? a) agricultores b) pintores", "a) agricultores", "Dice are farmers."),
        (ADULT + SWIM + " ¿Qué le gusta a Leo? a) nadar b) cantar", "a) nadar", "Se oye loves to swim."),
        ("La palabra painter nombra a: a) quien pinta b) la pintura de una pared", "a) quien pinta", "La terminación -er indica persona que hace la acción."),
    ],
    [
        (ADULT + FARM + " ¿Qué expresión de la despedida usa Ana? a) See you b) Never mind c) Of course", "a) See you", "See you at the farm sirve para despedirse."),
        (ADULT + SWIM + " ¿Cómo agradece Leo? a) Thanks a lot b) No problem", "a) Thanks a lot", "Es la respuesta al elogio."),
        ("¿Qué palabra es la persona que enseña? a) teacher b) teaching", "a) teacher", "Teacher une teach con -er."),
    ],
    [
        ("Completa con la familia de sing: A person who sings is a ___.", "singer", "Se agrega -er a sing."),
        ("Elige la expresión para decir «por supuesto» ante Can I borrow your pencil? a) Of course b) Well done", "a) Of course", "Of course acepta el pedido."),
        (ADULT + "«My sister dances. She is a dancer. Dancing makes her happy.» ¿Qué palabra nombra a la persona? Escríbela en inglés.", "dancer", "Se oye She is a dancer."),
    ],
    [
        ("¿Cuál de estas palabras no pertenece a la familia de farm? a) fish b) farmer c) farming", "a) fish", "Fish no comparte la raíz farm."),
        ("Tu amigo dice «Sorry, I lost your eraser» y tú no estás molesto. ¿Qué respondes? a) Never mind b) Well done", "a) Never mind", "Never mind resta importancia al problema."),
    ],
    [
        (ADULT + "«He drives a bus. He is a very careful driver.» (careful = cuidadoso). Escribe en inglés la palabra de la persona y la de la acción, en ese orden.", "driver, drives", "Ambas vienen de drive."),
        ("Completa: I love reading. I am a good ___. Banco: reader, read, reads.", "reader", "Se necesita el nombre de la persona."),
    ],
    [("Un vecino te dice «Thank you for carrying my bags» (carrying = llevar). ¿Con qué expresión de la clase le respondes que no hay problema?", "No problem", "Responde con amabilidad a un agradecimiento.")],
    [("¿Qué terminación suele nombrar a la persona?", "-er", "Aparece en farmer, swimmer y painter."), ("¿Qué significa Never mind?", "No importa", "Quita importancia a un problema."), ("¿Cuál es la raíz de swimming?", "swim", "La actividad viene del verbo.")],
    task("Un adulto lee dos veces: «Pia paints every day. She is a painter. Painting is fun. Her friend says: Well done!» Haz un árbol de la familia paint con las palabras que oigas y escribe la expresión con su significado.", "paints, painter, painting. Well done! = ¡bien hecho!", ["anota tres palabras de la familia", "agrupa por raíz", "explica la expresión"], ["árbol dibujado", "explicación oral"], ["incluir palabras de otra familia", "traducir Well done palabra por palabra"], "Reconoce la raíz bien marcada y piensen juntos qué agrega cada terminación."),
    "Inventa un gesto para Well done, Never mind y See you y practícalos con alguien.",
    "Busca en tu memoria otra familia, como cook y cooking, y di una oración con cada palabra.",
)

# ---------------------------------------------------------------- clase 4: sonidos ch/sh y b/v
lesson(
    4, MAT,
    "Aprenderé a distinguir los sonidos ch y sh, y b y v, que cambian el significado. Sirve para no confundir palabras como chip y ship.",
    ["Conozco shop, boat y very.", "Sé escuchar palabras clave."],
    [
        "En inglés, ch empieza con la punta de la lengua pegada detrás de los dientes de arriba, como una t, y suelta el aire de golpe: chip (papita frita), chair (silla), cheap (barato). La sh se parece a pedir silencio, «shhh»: la lengua no se pega y el aire sale seguido: ship (barco), shoe (zapato), sheep (oveja).",
        "La b se hace juntando los dos labios y soltando el aire: boat (bote), berry (baya). La v se hace tocando el labio inferior con los dientes de arriba y dejando vibrar el aire: vote (votar), very (muy).",
        "Cuando escuches, fíjate en la frase completa: We sail on a ship tiene sentido, pero We sail on a chip no. Practica pares de palabras mirando la boca del lector. El objetivo es entenderse, no sonar de una manera perfecta.",
    ],
    [("chip / ship", "papita frita / barco"), ("cheap / sheep", "barato / oveja"), ("chair / share", "silla / compartir"), ("boat / vote", "bote / votar"), ("berry / very", "baya / muy"), ("shoe", "zapato")],
    [
        ("Elegir por el contexto", ADULT + "«I eat a chip.» (eat = como). ¿Se habla de un barco o de una papita?", ["Oigo el sonido ch.", "Además, un barco no se come."], "De una papita"),
        ("Mirar la boca", ADULT + "«vote». ¿Los labios se juntan o los dientes tocan el labio?", ["La palabra empieza con v.", "En v los dientes de arriba tocan el labio inferior."], "Los dientes tocan el labio"),
    ],
    [("Decir ship y chip igual.", "En español ch y sh se mezclan según la región.", "Comienza ch con un golpe de lengua y sh con aire continuo."), ("Pronunciar la v como la b.", "En español suenan igual.", "Apoya los dientes en el labio inferior para v.")],
    [
        (ADULT + "«sheep». ¿Qué oíste? a) sheep, oveja b) cheap, barato", "a) sheep, oveja", "La palabra empieza con aire continuo, el sonido sh."),
        (ADULT + "«boat». ¿Qué palabra es? a) boat, bote b) vote, votar", "a) boat, bote", "Los labios se juntan al inicio, sonido b."),
        (ADULT + "«chair». ¿Qué oíste? a) chair, silla b) share, compartir", "a) chair, silla", "Empieza con el golpe del sonido ch."),
    ],
    [
        (ADULT + "«The ship is on the sea.» ¿Qué está en el mar? a) un barco b) una papita", "a) un barco", "Ship con sh es barco y encaja con sea."),
        (ADULT + "«We vote for the class leader.» (class leader = delegado). ¿Qué hacen? a) votan b) reman en bote", "a) votan", "Vote con v y la frase habla de elegir."),
        ("¿Para hacer el sonido b qué se juntan? a) los dos labios b) los dientes con la lengua c) la nariz y los labios", "a) los dos labios", "Es un sonido de los dos labios."),
    ],
    [
        ("Completa con chip o ship: The ___ sails to the island.", "ship", "Solo un barco navega."),
        ("Completa con berry o very: This soup is ___ hot.", "very", "Very significa muy."),
        (ADULT + "«I sit on the chair and share my lunch.» Escribe la palabra que significa compartir.", "share", "Es la palabra con sh de la frase."),
    ],
    [
        ("¿En cuál palabra el primer sonido es distinto de las demás? a) cheap b) shop c) shoe", "a) cheap", "Cheap empieza con ch; las otras con sh."),
        ("Marcos quiere decir «oveja» y suena como «barato». ¿Qué palabra debe decir? a) sheep b) cheap", "a) sheep", "Sheep, con sh, es oveja."),
    ],
    [
        (ADULT + "«The boy has a boat and a vest.» (vest = chaleco). ¿Qué palabra empieza con v?", "vest", "Boy y boat empiezan con b; vest con v."),
        (ADULT + "«These shoes are cheap.» ¿Qué dice la frase? a) que los zapatos son baratos b) que las ovejas usan zapatos", "a) que los zapatos son baratos", "Shoes tiene sh y cheap tiene ch."),
    ],
    [(ADULT + "En la feria del colegio oyes: «Please vote for the best boat.» (best = mejor). ¿Qué te piden hacer?", "Votar por el mejor bote", "Vote empieza con v y boat con b.")],
    [("¿Qué sonido se parece a pedir silencio?", "sh", "Es aire continuo como en ship."), ("¿Dónde apoyas los dientes para la v?", "En el labio inferior", "Los dientes de arriba tocan el labio de abajo."), ("¿Qué significa boat?", "Bote", "Es la palabra con b del par boat y vote.")],
    task("Un adulto lee en voz alta, en cualquier orden, estas palabras: ship, chip, boat, vote, sheep, cheap. Dibuja cada una cuando la oigas y escribe debajo ch, sh, b o v. Luego léelas tú.", "Barco sh, papita ch, bote b, urna de votación v, oveja sh, etiqueta de precio bajo ch.", ["seis dibujos", "sonido inicial correcto", "intenta pronunciar la diferencia"], ["hoja de dibujos", "lectura oral"], ["rotular b donde va v", "dibujar siempre lo mismo para ship y chip"], "Reconoce los pares que distinguiste y practica con espejo el que se mezcló."),
    "Frente a un espejo, di boat y vote cinco veces mirando tus labios.",
    "Inventa una oración divertida en inglés con sheep y ship y léela despacio.",
)

# ---------------------------------------------------------------- clase 5: integración y repetición de sonidos
RHY = "«Dibujo descrito: una rana salta sobre un tronco en una laguna. Rhyme: A frog on a log / hops in the fog. / Hop, hop, hop, / he can't stop!» (frog = rana, log = tronco, fog = neblina, hop = saltar, stop = parar)"
MARKET = "«Dad: Let's buy fish on Sunday at the port market. Sofi: Great! Can we get shrimp, too? Dad: No, shrimp is too expensive. We'll buy hake.» (port = puerto, shrimp = camarones, expensive = caro, hake = merluza)"

lesson(
    5, MAT,
    "Aprenderé a juntar todo: tema, datos, palabras del tema y sonidos que se repiten. Sirve para comprender textos cortos sin ayuda.",
    ["Sé hallar tema y datos.", "Reconozco familias de palabras y los sonidos ch/sh, b/v."],
    [
        "Escucha en tres vueltas. Primera: decide el tema. Segunda: anota quién, dónde, cuándo y qué. Tercera: fíjate en cómo suena: qué palabras se repiten y cuáles terminan igual.",
        "La rima usa finales parecidos: frog, log y fog; hop y stop. Repetir un sonido ayuda a recordar. El vocabulario temático (topic words) reúne palabras de un mismo asunto: en un mercado, fish, port, market y hake.",
        "Revisa tus respuestas con la pregunta: ¿qué parte del texto lo demuestra? Las expresiones como Let's... (vamos a), Great! (¡genial!) y too (también o demasiado) aparecen mucho. Too antes de un adjetivo significa demasiado: too expensive.",
    ],
    [("rhyme", "rima"), ("frog / log / fog", "rana / tronco / neblina"), ("Let's", "vamos a"), ("too expensive", "demasiado caro"), ("hake", "merluza"), ("port", "puerto")],
    [
        ("Oír los finales", ADULT + RHY + " ¿Qué palabras terminan en -og?", ["Escucho el primer par: frog, log.", "En el segundo verso, fog."], "frog, log y fog"),
        ("Datos del mercado", ADULT + MARKET + " ¿Qué comprarán y por qué no camarones?", ["Oigo We'll buy hake.", "Oigo shrimp is too expensive."], "Merluza, porque los camarones son demasiado caros"),
    ],
    [("Creer que toda palabra repetida es el tema.", "Hop se repite, pero es una acción.", "Pregunta de qué trata todo el texto."), ("Entender too siempre como «también».", "Tiene dos usos.", "Si va antes de un adjetivo, es demasiado.")],
    [
        (ADULT + RHY + " ¿Qué animal salta? a) una rana b) un conejo", "a) una rana", "Dice A frog y el dibujo muestra una rana."),
        (ADULT + MARKET + " ¿Cuándo irán al mercado? a) el domingo b) el viernes", "a) el domingo", "Se oye on Sunday."),
        (ADULT + MARKET + " ¿Dónde está el mercado? a) en el puerto b) en la montaña", "a) en el puerto", "Dad dice at the port market."),
    ],
    [
        (ADULT + RHY + " ¿Qué no puede hacer la rana? a) parar b) saltar c) ver", "a) parar", "El verso dice he can't stop."),
        (ADULT + MARKET + " ¿Cuál es el tema? a) comprar pescado b) pescar en un bote", "a) comprar pescado", "Se repiten buy, fish y market."),
        (ADULT + MARKET + " ¿Quién pregunta por camarones? a) Sofi b) el papá", "a) Sofi", "La pregunta Can we get shrimp es de Sofi."),
    ],
    [
        (ADULT + RHY + " Escribe en inglés la palabra que rima con hop.", "stop", "Ambas terminan en -op."),
        ("¿Cuál palabra rima con cat? a) hat b) cup", "a) hat", "Cat y hat terminan en el mismo sonido."),
        (ADULT + MARKET + " Escribe en inglés la palabra con que el papá propone comprar pescado.", "Let's", "Empieza con Let's buy fish."),
    ],
    [
        (ADULT + "«This box is too heavy for me.» (box = caja, heavy = pesada). ¿Qué quiere decir too en esta frase? a) demasiado b) también", "a) demasiado", "Va antes del adjetivo heavy."),
        (ADULT + "«She sells shiny shells.» (shiny = brillantes, shells = conchas). ¿Qué sonido inicial se repite en she, shiny y shells? a) sh b) ch", "a) sh", "Las tres empiezan con el sonido continuo sh."),
    ],
    [
        (ADULT + "«Bring a big bag of vegetables.» Escribe en inglés la palabra que empieza con v.", "vegetables", "Bring, big y bag empiezan con b."),
        (ADULT + RHY + " ¿Cómo está el tiempo en la laguna? a) con neblina b) con mucho sol", "a) con neblina", "Hops in the fog indica neblina."),
    ],
    [(ADULT + "«Let's meet at the shoe shop at five.» (meet = juntémonos). Una amiga te envía este audio: ¿dónde la encuentras?", "En la zapatería", "Shoe shop es la tienda de zapatos.")],
    [("¿Qué hago en la primera escucha?", "Decidir el tema", "Primero lo general."), ("¿Qué son palabras que riman?", "Palabras con sonido final parecido", "Como frog y log."), ("¿Qué significa Let's?", "Vamos a", "Sirve para proponer algo.")],
    task("Un adulto lee tres veces: «Ben the baker bakes big buns on Saturday in a van.» (bakes = hornea, buns = bollos, van = furgón). Anota el tema, quién, cuándo y dónde, encierra las palabras que empiezan con b y subraya la que empieza con v.", "Tema: un panadero. Quién: Ben. Cuándo: Saturday. Dónde: van. Con b: Ben, baker, bakes, big, buns. Con v: van.", ["identifica tema y datos", "separa sonidos b y v", "lee en voz alta la oración"], ["ficha con datos", "lectura oral"], ["poner van con las palabras de b", "omitir el lugar"], "Celebra los datos encontrados y repasa van frente al espejo."),
    "Recita la rima de la rana saltando en cada hop.",
    "Escribe dos versos propios en inglés que terminen con palabras que rimen, por ejemplo con cat.",
)
