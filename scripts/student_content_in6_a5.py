"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 05 (leer textos no literarios con las funciones del año).

Textos originales no literarios; el apoyo visual se describe por escrito. Cada ejercicio incluye el texto que necesita.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN06 OA 05"
MAT = "Los textos escritos en cada ejercicio, lápiz y papel."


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


# ---------------------------------------------------------------- clase 1: propósito; can / can't
POSTER = "Texto: «SUMMER SPORTS CLUB. Can you swim? Can you ride a bike? Join us! We teach children who can't swim yet. Mondays, city pool.» Dibujo: un niño con flotador. (join = únete, yet = todavía)"
PROFILE = "Texto: «Our helper dog, Luna. Luna can find lost keys. She can open doors. She can't climb ladders.» Dibujo: una perra con un llavero. (keys = llaves, ladder = escalera de mano)"

lesson(
    1, MAT,
    "Aprenderé a reconocer para qué sirve un afiche o una ficha y a entender lo que alguien puede o no puede hacer. Sirve para decidir si un anuncio es para mí.",
    ["Conozco swim, bike y open.", "Sé que un afiche anuncia algo."],
    [
        "Antes de leer en detalle, mira el título, el dibujo y los datos destacados. Un afiche (poster) invita o anuncia; una ficha (profile) informa sobre alguien o algo.",
        "Para expresar habilidad (ability) se usa can: Luna can open doors (puede). Para la inhabilidad (inability) se usa can't o cannot: She can't climb ladders (no puede). El verbo que sigue queda sin s y sin to: she can swim.",
        "En preguntas, can va al principio: Can you swim? Las respuestas cortas son Yes, I can. o No, I can't. En un afiche, estas preguntas buscan captar a los lectores que quieren aprender algo.",
    ],
    [("poster / profile", "afiche / ficha"), ("can / can't", "puede / no puede"), ("join", "unirse"), ("yet", "todavía"), ("climb", "trepar"), ("ride a bike", "andar en bicicleta")],
    [
        ("Descubrir el propósito", POSTER + " ¿Para qué se hizo este texto?", ["Veo el título Summer Sports Club y Join us.", "Da un día y un lugar."], "Para invitar a niños a un club de deportes"),
        ("Separar lo que puede y no puede", PROFILE + " ¿Qué no puede hacer Luna?", ["Busco can't.", "Leo She can't climb ladders."], "No puede subir escaleras de mano"),
    ],
    [("Escribir She cans swim.", "Se agrega la s de tercera persona.", "Can no cambia: she can swim."), ("Leer can't como can.", "Se pasa por alto la letra t.", "Mira el apóstrofo y la t: indican «no».")],
    [
        (POSTER + " ¿Qué día se reúne el club? a) los lunes b) los sábados", "a) los lunes", "El afiche dice Mondays."),
        (PROFILE + " ¿Qué animal es Luna? a) una perra b) una gata", "a) una perra", "Helper dog es perro de ayuda."),
        (PROFILE + " ¿Qué puede encontrar Luna? a) llaves perdidas b) huesos antiguos", "a) llaves perdidas", "Luna can find lost keys."),
    ],
    [
        (POSTER + " ¿Para quién es especialmente útil? a) para quien todavía no sabe nadar b) para quien quiere pintar c) para quien vende bicicletas", "a) para quien todavía no sabe nadar", "We teach children who can't swim yet."),
        (PROFILE + " ¿Qué tipo de texto es? a) una ficha informativa b) una invitación a una fiesta", "a) una ficha informativa", "Describe habilidades de Luna."),
        (POSTER + " ¿Dónde es el club? a) en la piscina de la ciudad b) en la biblioteca", "a) en la piscina de la ciudad", "El afiche dice city pool."),
    ],
    [
        ("Completa con can o can't: «A fish ___ walk.»", "can't", "Los peces no caminan."),
        ("Ordena las palabras para preguntar: you / cook / can / ?", "Can you cook?", "En preguntas can va primero."),
        (PROFILE + " Completa: Can Luna open doors? Yes, she ___.", "can", "La ficha dice que puede abrir puertas."),
    ],
    [
        ("Texto: «Our class rabbit can jump and can smell carrots. It can't read.» (rabbit = conejo, smell = oler). ¿Puede el conejo leer su nombre en el plato? a) no, porque no sabe leer b) sí, porque puede oler", "a) no, porque no sabe leer", "El texto dice It can't read."),
        ("Corrige: My grandpa can to play chess.", "My grandpa can play chess.", "Después de can no va to."),
    ],
    [
        ("Texto: «Robot Bip: speaks two languages, moves boxes, does not cook.» ¿Qué oración es verdadera? a) Bip can't cook b) Bip can't speak", "a) Bip can't cook", "Does not cook expresa que no cocina."),
        ("Texto: «Wanted: helpers who can paint. You can't be shy!» (wanted = se buscan, shy = tímido). ¿Qué piden? a) saber pintar y no ser tímido b) saber cantar y ser callado", "a) saber pintar y no ser tímido", "Can paint y can't be shy describen el perfil."),
    ],
    [(POSTER + " Tu primo sabe nadar bien y busca un curso para aprender a andar a caballo. ¿Le sirve este afiche para su objetivo? Responde sí o no.", "No", "El club menciona natación y bicicleta, no caballos.")],
    [("¿Cómo se expresa que no se puede?", "Con can't o cannot", "Es la forma negativa."), ("¿Lleva s el verbo después de can?", "No", "Se usa la forma base."), ("¿Para qué sirve un afiche?", "Para invitar o anunciar", "Destaca datos importantes.")],
    task("Escribe una ficha en inglés de un personaje que elijas entre un pingüino, un robot o una abuela deportista: dos cosas que puede hacer y una que no.", "My robot can dance. It can count. It can't swim.", ["usa can dos veces", "usa can't una vez", "no agrega s ni to"], ["ficha escrita", "lectura en voz alta"], ["escribir cans", "olvidar el apóstrofo"], "Destaca las oraciones correctas y revisen juntos el verbo que sigue a can."),
    "Di tres cosas que puedes y una que todavía no puedes hacer.",
    "Haz un afiche de un club inventado con una pregunta que empiece con Can you.",
)

# ---------------------------------------------------------------- clase 2: direcciones, posición y hora
GUIDE = "Texto: «Visitor guide. The museum is on Prat Street, next to the library. From the square, go straight and turn left at the bank. The museum is opposite the park.» Dibujo: plano con plaza, banco, biblioteca. (opposite = frente a, square = plaza)"
SCHED = "Texto: «Train times. Leaves: quarter past eight. Arrives: half past nine. Ticket office opens at seven o'clock.» (ticket office = boletería)"

lesson(
    2, MAT,
    "Aprenderé a leer direcciones, posiciones y horas. Sirve para llegar a un lugar a tiempo.",
    ["Sé números hasta 60.", "Conozco park, bank y library."],
    [
        "Para dar direcciones se usan verbos en imperativo: go straight (sigue derecho), turn left (dobla a la izquierda), turn right (a la derecha), cross (cruza). Para indicar posición: next to (junto a), opposite (frente a), between (entre), behind (detrás de), on the corner (en la esquina).",
        "La hora se pregunta con What time is it? y se responde It's... Las horas exactas: seven o'clock. Y cuarto: quarter past eight (8:15). Y media: half past nine (9:30). Menos cuarto: quarter to ten (9:45).",
        "Al leer un horario, distingue leaves (sale), arrives (llega) y opens (abre). Marca con el dedo cada dato y une la hora con su verbo.",
    ],
    [("go straight", "sigue derecho"), ("turn left / right", "dobla a la izquierda / derecha"), ("opposite", "frente a"), ("quarter past / half past", "y cuarto / y media"), ("quarter to", "menos cuarto"), ("leaves / arrives", "sale / llega")],
    [
        ("Seguir el recorrido", GUIDE + " ¿Qué se hace al llegar al banco?", ["Leo go straight and turn left at the bank.", "Al llegar al banco, la orden es turn left."], "Doblar a la izquierda"),
        ("Leer la hora", SCHED + " ¿A qué hora sale el tren, en números?", ["Busco Leaves.", "Quarter past eight son las ocho y cuarto."], "8:15"),
    ],
    [("Confundir quarter past con quarter to.", "Ambas dicen quarter.", "Past es después de la hora; to es antes de la siguiente."), ("Leer opposite como «al lado».", "Se mezcla con next to.", "Opposite es al frente, al otro lado.")],
    [
        (GUIDE + " ¿En qué calle está el museo? a) Prat b) Lemon", "a) Prat", "Dice on Prat Street."),
        (GUIDE + " ¿Qué está junto al museo? a) la biblioteca b) la farmacia", "a) la biblioteca", "Next to the library."),
        (SCHED + " ¿A qué hora abre la boletería? a) a las siete b) a las ocho", "a) a las siete", "El texto dice seven o'clock."),
    ],
    [
        (GUIDE + " ¿Qué hay frente al museo? a) el parque b) el banco c) la plaza", "a) el parque", "The museum is opposite the park."),
        (SCHED + " ¿A qué hora llega el tren? a) 9:30 b) 8:30 c) 9:15", "a) 9:30", "Half past nine."),
        (GUIDE + " ¿Desde dónde empieza el recorrido? a) desde la plaza b) desde el museo", "a) desde la plaza", "From the square."),
    ],
    [
        ("Escribe en números: quarter to four.", "3:45", "Faltan quince minutos para las cuatro."),
        ("Completa: The shop is ___ the bank and the café. Banco: between, opposite, behind.", "between", "Hay dos referencias unidas por and."),
        ("Completa la orden para seguir sin doblar: Go ___.", "straight", "Go straight es seguir derecho."),
    ],
    [
        (SCHED + " Llegas a la boletería a las 6:45. ¿Está abierta? a) no, abre a las siete b) sí, abre a las seis", "a) no, abre a las siete", "Faltan quince minutos."),
        (SCHED + " ¿Cuánto dura el viaje? a) una hora y quince minutos b) quince minutos", "a) una hora y quince minutos", "De 8:15 a 9:30 hay 75 minutos."),
    ],
    [
        ("Texto: «The pharmacy is behind the school. The school is on the corner.» ¿Dónde está la farmacia? a) detrás de la escuela b) en la esquina sin escuela", "a) detrás de la escuela", "Behind indica detrás."),
        ("Texto: «The show starts at half past four and ends at quarter to six.» Escribe en números la hora en que termina.", "5:45", "Quarter to six es un cuarto antes de las seis."),
    ],
    [("Texto del cine: «Next film: quarter past five.» Son las 5:00. ¿Cuántos minutos faltan?", "15 minutos", "Quarter past five es 5:15.")],
    [("¿Qué significa turn right?", "Dobla a la derecha", "Es una indicación de ruta."), ("¿Cómo se pregunta la hora?", "What time is it?", "Es la pregunta usual."), ("¿Qué hora es half past two?", "2:30", "Media hora después de las dos.")],
    task("Mira este plano descrito: la escuela al centro, la panadería a la izquierda, el parque a la derecha y la posta detrás. Escribe en inglés dos indicaciones desde la escuela y una hora en que abre la panadería.", "Turn left for the bakery. The health center is behind the school. The bakery opens at seven o'clock.", ["dos indicaciones o posiciones", "una hora bien escrita", "coherente con el plano"], ["tarjeta de indicaciones", "recorrido en voz alta"], ["confundir left y right", "usar mal quarter to"], "Recorran el plano siguiendo exactamente sus indicaciones para detectar el desvío."),
    "Mira un reloj y di la hora en inglés tres veces al día.",
    "Escribe indicaciones desde tu puerta hasta tu cama usando go straight y turn.",
)

# ---------------------------------------------------------------- clase 3: pedir y contrastar información, cantidades
CHART = "Texto: «Two food stalls. Stall A: apples are cheap, but there are not many. Stall B: there are a lot of apples, but they are expensive. How many do you need?» (stall = puesto)"
FAQ = "Texto: «Library questions. How much is a card? It's free. How many books can I take? Three. Is there any internet? Yes, there is.» (free = gratis)"

lesson(
    3, MAT,
    "Aprenderé a pedir información, comparar dos datos opuestos y entender cantidades. Sirve para elegir bien al comprar o usar un servicio.",
    ["Sé leer horas y lugares.", "Conozco números y comidas."],
    [
        "Para pedir información usa preguntas: How much is...? (¿cuánto cuesta?), How many...? (¿cuántos?), Is there...? (¿hay?, singular) y Are there...? (plural). Where...? pregunta el lugar y What time...? la hora.",
        "Para contrastar se une con but (pero): Stall A is cheap, but there are not many apples. Se compara un lado bueno y uno malo. And suma ideas; but las opone.",
        "Cantidades: a lot of (mucho), some (algunos), a few (unos pocos, contables), a little (un poco, no contables como water o milk), not any (ninguno). How many se usa con cosas contables y how much con no contables o precios.",
    ],
    [("How much / How many", "cuánto / cuántos"), ("Is there / Are there", "hay (singular / plural)"), ("but", "pero"), ("a lot of", "mucho, muchos"), ("a few / a little", "unos pocos / un poco"), ("free", "gratis")],
    [
        ("Contrastar dos puestos", CHART + " ¿Qué diferencia hay entre A y B?", ["A: barato pero pocas.", "B: muchas pero caras."], "A es barato con pocas manzanas; B tiene muchas pero son caras"),
        ("Elegir la pregunta", "Quiero saber el precio de la entrada. ¿Qué pregunto?", ["Busco precio.", "Uso How much is."], "How much is the ticket?"),
    ],
    [("Usar how many con water.", "Se piensa en vasos.", "Water es no contable: how much water."), ("Escribir There is two books.", "No se cuida el plural.", "Usa There are two books.")],
    [
        (FAQ + " ¿Cuánto cuesta la tarjeta? a) nada, es gratis b) tres pesos", "a) nada, es gratis", "La respuesta dice It's free."),
        (FAQ + " ¿Cuántos libros se pueden llevar? a) tres b) diez", "a) tres", "La respuesta es Three."),
        (CHART + " ¿Qué fruta se vende en los dos puestos? a) manzanas b) naranjas", "a) manzanas", "Los dos puestos hablan de apples."),
    ],
    [
        (CHART + " Si quieres ahorrar y solo necesitas una, ¿cuál puesto conviene? a) A b) B c) ninguno vende manzanas", "a) A", "En A son baratas y una basta."),
        (CHART + " ¿Qué palabra une lo bueno con lo malo? a) but b) many", "a) but", "But opone las dos ideas."),
        (FAQ + " ¿Qué pregunta trata sobre cantidad? a) How many books can I take b) Is there any internet", "a) How many books can I take", "How many pide un número."),
    ],
    [
        ("Completa: How ___ milk do you need? Banco: much, many.", "much", "Milk es no contable."),
        ("Completa: ___ there any chairs? Banco: Are, Is.", "Are", "Chairs es plural."),
        ("Completa: I have a ___ pencils, only two. Banco: few, little.", "few", "Pencils se pueden contar."),
    ],
    [
        ("Une con la conjunción que opone: The bike is fast ___ it is very old. Banco: but, and, because.", "but", "Rápida y vieja contrastan."),
        (CHART + " Ana necesita veinte manzanas para el curso. ¿Qué puesto le sirve más y por qué? a) B, porque tiene muchas b) A, porque tiene muy pocas", "a) B, porque tiene muchas", "La cantidad importa más para ella."),
    ],
    [
        ("Texto: «There is some juice, but there are not any cups.» (cups = vasos). ¿Qué falta? a) vasos b) jugo", "a) vasos", "Not any cups significa que no hay ninguno."),
        ("Corrige: There is five students in the line.", "There are five students in the line.", "Con plural va there are."),
    ],
    [(FAQ + " Quieres saber si hay computadores, que en inglés es computers. ¿Qué pregunta escribes? a) Are there any computers b) How much are there computers", "a) Are there any computers", "Computers es plural y se pregunta con Are there.")],
    [("¿Qué usas con cosas que se cuentan?", "How many", "Por ejemplo apples."), ("Al comparar dos puestos, ¿para qué sirve but?", "Contrasta dos ideas", "Introduce lo opuesto."), ("¿Qué significa a little?", "Un poco", "Se usa con no contables.")],
    task("Con estos datos escribe tres preguntas y una comparación en inglés. Pool: open Monday, free, small. Gym: open every day, $1.000, big. (gym = gimnasio)", "How much is the gym? Is there a pool? What day is the pool open? The pool is free, but it is small.", ["tres preguntas distintas", "un contraste con but", "usa datos dados"], ["preguntas escritas", "juego de preguntar y responder"], ["usar how many para el precio", "inventar horarios"], "Responde sus preguntas con los datos y marca la que obtuvo mejor información."),
    "Jueguen a la tienda preguntando How much y How many.",
    "Compara dos frutas de tu casa con una oración que use but.",
)

# ---------------------------------------------------------------- clase 4: acciones ahora y en el pasado; describir
BLOG = "Texto: «Fire station blog. Today the firefighters are cleaning the truck. Marta is carefully checking the hoses. Yesterday they rescued a cat and arrived quickly.» Foto descrita: una bombera alta de pelo corto con una manguera. (hose = manguera, rescued = rescataron)"
NEWS = "Texto: «School news. Mr. Díaz is young and friendly. He is teaching a new dance now. Last week the students danced happily in the yard.»"

lesson(
    4, MAT,
    "Aprenderé a distinguir lo que ocurre ahora de lo que ya pasó, y a describir personas y cómo hacen las cosas. Sirve para entender noticias y blogs.",
    ["Conozco is, are y algunos pasados.", "Sé describir con tall o short."],
    [
        "Lo que ocurre al momento de hablar usa am, is o are + verbo con -ing: She is checking. Palabras como now (ahora) y today (hoy) acompañan. Lo pasado usa el verbo en pasado, a menudo con -ed: rescued, arrived, danced, con yesterday o last week.",
        "Para describir personas usa to be o has: She is tall. She has short hair. Los adjetivos describen cómo es alguien: young, friendly, strong.",
        "Para decir cómo se hace una acción usa adverbios, que muchas veces terminan en -ly: carefully (con cuidado), quickly (rápidamente), happily (felizmente), slowly (lentamente). Algunos no: well (bien) y fast (rápido).",
    ],
    [("now / yesterday", "ahora / ayer"), ("-ing", "terminación de la acción en curso"), ("carefully", "con cuidado"), ("quickly / slowly", "rápido / lento"), ("firefighter", "bombero o bombera"), ("friendly", "amable")],
    [
        ("Ahora o antes", BLOG + " «rescued a cat»: ¿ocurre ahora o ya pasó?", ["Miro el verbo: rescued termina en -ed.", "Además dice Yesterday."], "Ya pasó"),
        ("Cómo se hace", BLOG + " ¿Cómo revisa Marta las mangueras?", ["Busco el adverbio.", "Leo is carefully checking."], "Con cuidado"),
    ],
    [("Leer cualquier verbo con -ing como pasado.", "No se mira el verbo be.", "Con is o are + -ing es algo en curso."), ("Usar un adjetivo para decir cómo: She runs quick.", "Se confunden adjetivo y adverbio.", "Di She runs quickly.")],
    [
        (BLOG + " ¿Qué hacen hoy los bomberos? a) limpian el camión b) rescatan un gato", "a) limpian el camión", "Today ... are cleaning the truck."),
        (BLOG + " ¿Cómo es Marta según la foto? a) alta y de pelo corto b) baja y de pelo largo", "a) alta y de pelo corto", "La foto descrita lo indica."),
        (NEWS + " ¿Cómo es el profesor Díaz? a) joven y amable b) viejo y serio", "a) joven y amable", "Young and friendly."),
    ],
    [
        (NEWS + " ¿Cuándo bailaron los estudiantes en el patio? a) la semana pasada b) hoy c) mañana", "a) la semana pasada", "El texto dice Last week."),
        (NEWS + " ¿Qué está enseñando ahora? a) un baile nuevo b) una canción antigua", "a) un baile nuevo", "He is teaching a new dance now."),
        (NEWS + " ¿Cómo bailaron los estudiantes? a) felizmente b) lentamente", "a) felizmente", "El texto dice danced happily."),
    ],
    [
        ("Completa con la acción en curso: Look! The baby is ___ now. (sleep)", "sleeping", "Con is y now va -ing."),
        ("Completa en pasado: Last night we ___ at home. (stay)", "stayed", "Last night pide pasado."),
        ("Convierte en adverbio para completar: She writes ___. (careful)", "carefully", "Se agrega -ly al adjetivo."),
    ],
    [
        (BLOG + " ¿Qué palabra muestra que llegaron con rapidez? a) quickly b) carefully", "a) quickly", "Quickly describe cómo llegaron."),
        ("Corrige: Right now the boys is playing.", "Right now the boys are playing.", "Boys es plural y pide are."),
    ],
    [
        ("Texto: «Ema usually walks, but today she is cycling.» ¿Qué hace en este momento? a) anda en bicicleta b) camina", "a) anda en bicicleta", "Today she is cycling describe lo actual."),
        ("Completa: He plays the piano very ___. Banco: well, good.", "well", "Well es el adverbio de good."),
    ],
    [("Un mensaje dice: «I am waiting at the bus stop.» ¿La persona ya se fue o sigue esperando?", "Sigue esperando", "Am waiting indica una acción en curso.")],
    [("¿Qué verbo acompaña a -ing?", "am, is o are", "Forman la acción en curso."), ("¿Qué terminación suele tener el pasado regular?", "-ed", "Como en danced."), ("¿Qué responde un adverbio?", "Cómo se hace la acción", "Por ejemplo slowly.")],
    task("Elige una de estas fotos descritas: (A) un jardinero regando una huerta, (B) una niña tocando tambor. Escribe tres oraciones en inglés: cómo es la persona, qué está haciendo y cómo lo hace; agrega una cuarta sobre ayer.", "He is old and kind. He is watering the plants slowly. Yesterday he planted tomatoes.", ["describe a la persona", "usa be + -ing", "incluye adverbio y pasado"], ["cuatro oraciones", "lectura en voz alta"], ["omitir is", "usar adjetivo por adverbio"], "Lean cada oración preguntando ¿ahora o antes? y festejen las bien resueltas."),
    "Mira a alguien de tu casa y di qué está haciendo en inglés.",
    "Escribe un mini blog de cuatro líneas sobre un oficio usando today y yesterday.",
)

# ---------------------------------------------------------------- clase 5: necesidad, posesión e integración
EMAIL = "Texto: «Subject: Camp trip. Dear families, every child needs a sleeping bag and has to bring a hat. Ours is a small camp, so we share the tents. Paula's tent is green. The bus leaves at half past eight. Regards, Ms. Rojas.» (tent = carpa, has to = tiene que, ours = el nuestro)"
LABEL = "Texto: «Lost and found. This is my backpack. That blue bottle is his. The red gloves are hers. Please take your things.» Dibujo: una mesa con objetos. (gloves = guantes, hers = de ella)"

lesson(
    5, MAT,
    "Aprenderé a entender qué se necesita y de quién es cada cosa, leyendo un correo y un cartel. Sirve para prepararme para una salida.",
    ["Sé leer horas, cantidades y acciones.", "Conozco my y your."],
    [
        "La necesidad se expresa con need (necesitar) y have to o has to (tener que): I need a hat. She has to bring water. Con he, she o every child se usa needs y has to.",
        "La posesión se indica con adjetivos: my, your, his (de él), her (de ella), our (nuestro), their (de ellos). Van antes del sustantivo: her bottle. Los pronombres posesivos reemplazan al sustantivo: mine, yours, his, hers, ours, theirs. Se escribe Paula's tent con apóstrofo y s.",
        "Al leer un correo busca primero el asunto (Subject) y quién escribe. Después marca lo obligatorio y los datos prácticos: qué llevar, de quién es y a qué hora salir.",
    ],
    [("need", "necesitar"), ("has to", "tiene que"), ("his / her", "su (de él) / su (de ella)"), ("mine / hers", "el mío / el de ella"), ("Paula's", "de Paula"), ("tent", "carpa")],
    [
        ("Buscar lo necesario", EMAIL + " ¿Qué dos cosas debe llevar cada niño?", ["Leo needs a sleeping bag.", "Leo has to bring a hat."], "Un saco de dormir y un sombrero"),
        ("Descubrir de quién es", LABEL + " ¿De quién son los guantes rojos?", ["Busco gloves.", "Leo are hers: de ella."], "De una mujer o niña"),
    ],
    [("Confundir his con her.", "En español «su» sirve para ambos.", "His es de él; her es de ella."), ("Escribir She have to.", "No se cambia a la tercera persona.", "Di She has to.")],
    [
        (EMAIL + " ¿Quién escribe el correo? a) Ms. Rojas b) Paula", "a) Ms. Rojas", "Firma al final."),
        (EMAIL + " ¿De qué color es la carpa de Paula? a) verde b) azul", "a) verde", "Paula's tent is green."),
        (LABEL + " ¿De quién es la mochila según quien escribe? a) de quien escribe b) de otra persona", "a) de quien escribe", "This is my backpack."),
    ],
    [
        (EMAIL + " ¿Cuál es el asunto del correo? a) una salida de campamento b) una reunión de apoderados c) una venta de carpas", "a) una salida de campamento", "Subject: Camp trip."),
        (EMAIL + " ¿Por qué comparten carpas? a) porque el campamento es pequeño b) porque hace calor", "a) porque el campamento es pequeño", "Ours is a small camp, so we share."),
        (LABEL + " ¿Qué botella es de un niño u hombre? a) la azul b) la roja", "a) la azul", "That blue bottle is his."),
    ],
    [
        ("Completa: This is Tom's cap. It is ___ cap. Banco: his, her, their.", "his", "Tom es un nombre de niño, y su gorro es his."),
        ("Completa con la forma correcta: My sister ___ to study tonight. (have)", "has", "Con she o my sister va has."),
        ("Reescribe con apóstrofo: the ball of Diego.", "Diego's ball", "Se agrega apóstrofo y s al dueño."),
    ],
    [
        (EMAIL + " Un niño llega a las 9:00. ¿Alcanza el bus? a) no, sale a las 8:30 b) sí, sale a las 9:30", "a) no, sale a las 8:30", "Half past eight son las 8:30."),
        ("¿Qué oración equivale a «That is my pencil»? a) That pencil is mine b) That pencil is my", "a) That pencil is mine", "Mine reemplaza a my pencil."),
    ],
    [
        ("Texto: «The twins need their raincoats; the sky is grey.» ¿De quiénes son los impermeables? a) de los mellizos b) de quien escribe", "a) de los mellizos", "Their indica que son de ellos."),
        ("Corrige: Pedro need a new notebook.", "Pedro needs a new notebook.", "Con tercera persona singular se agrega s."),
    ],
    [(EMAIL + " Tienes saco de dormir y carpa compartida, pero no tienes sombrero. ¿Estás listo según el correo? Responde sí o no.", "No", "El correo dice que cada niño tiene que llevar un sombrero.")],
    [("¿Qué significa has to?", "Tiene que", "Expresa obligación con he o she."), ("¿Qué indica el apóstrofo en Paula's?", "Que algo es de Paula", "El apóstrofo marca posesión."), ("¿Cuál es el posesivo de «ella» antes de un sustantivo?", "her", "Por ejemplo her bag.")],
    task("Escribe en inglés un correo corto para invitar a un paseo: asunto, dos cosas que se necesitan, de quién es un objeto que se prestará y la hora de salida.", "Subject: Picnic. You need a bottle of water. You have to bring a hat. Ana's blanket is big. We leave at ten o'clock.", ["incluye asunto y firma o saludo", "usa need o has to", "usa un posesivo y una hora"], ["correo escrito", "lectura por otra persona"], ["olvidar el apóstrofo", "usar have con she"], "Pide a quien lea que diga qué llevar; si lo sabe, el correo comunica bien."),
    "Toma tres objetos de la mesa y di de quién es cada uno con 's.",
    "Haz una lista de necesidades para un viaje a un lugar frío usando I need y I have to.",
)
