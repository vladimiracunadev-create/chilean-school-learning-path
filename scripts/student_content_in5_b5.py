"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 10 (reproducir y producir monólogos, canciones, rimas y diálogos).

Foco en sonidos del inglés. El modelo oral lo lee un adulto desde el texto escrito. Las guías de pronunciación en español son aproximaciones.
Canciones y rimas originales del proyecto.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 10"


def E(rows):
    return [ex(*r) for r in rows]


def lesson(n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        OA, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


# ------------------------------------------------------------------ clase 1: rima y ritmo
CAT = "Un adulto lee la rima: «A cat in a hat sat down on a mat. A frog on a log said hi to a dog.» (hat = sombrero, mat = felpudo, log = tronco)"
NIGHT = "Un adulto lee la rima: «The moon is bright, it shines at night. A star so far, I see your light.» (bright = brillante, shines = brilla, far = lejos)"

lesson(
    1,
    "Las dos rimas escritas en los ejercicios, leídas por un adulto o por ti en voz alta; tus manos para dar palmas.",
    "Aprenderé a escuchar y repetir palabras que riman y a seguir el ritmo de una rima en inglés.",
    ["Conozco palabras como cat, dog y night.", "Sé que una rima repite sonidos finales."],
    [
        "Dos palabras riman (rhyme) cuando terminan con el mismo sonido, aunque comiencen distinto: cat, hat, mat. En inglés manda el sonido, no las letras: night y light riman, y también star y far.",
        "La escritura puede engañar. En night y light las letras gh no suenan: se oye algo como «nait» y «lait» (aproximación). Escucha primero, repite y después mira cómo se escribe.",
        "El ritmo (rhythm) son los golpes fuertes que se sienten al decir un verso. Da una palmada en las palabras que suenan más fuerte: a CAT in a HAT. Las palabras pequeñas como a, in y on se dicen suaves y rápidas. No importa tener acento perfecto: importa que se entienda y disfrutar el sonido.",
    ],
    [("rhyme", "rimar, rima"), ("rhythm", "ritmo"), ("sound", "sonido"), ("clap", "aplaudir, dar palmas"), ("repeat", "repetir"), ("moon", "luna"), ("star", "estrella")],
    [
        ("Encontrar las rimas", CAT + " ¿Qué palabras riman con cat?", ["Escucho el final de cat.", "Busco el mismo final en la rima."], "hat, sat y mat"),
        ("Marcar el ritmo", "Di: a frog on a log. ¿En qué palabras das las palmas?", ["Digo la frase de forma natural.", "Las palabras fuertes son las que nombran cosas."], "En FROG y en LOG"),
    ],
    [
        ("Pensar que dos palabras riman porque empiezan igual, como cat y cap.", "La rima depende del final.", "Escucha cómo termina cada palabra."),
        ("Pronunciar las letras gh en night.", "En esa palabra no suenan.", "Repite el modelo antes de leer."),
    ],
    [
        (CAT + " ¿Qué palabra rima con frog? a) log b) cat c) hat", "a) log", "Terminan con el mismo sonido."),
        (NIGHT + " ¿Qué palabra rima con bright? a) moon b) night c) see", "b) night", "Comparten el final."),
        ("¿Qué par rima? a) moon y night b) star y far c) cat y dog", "b) star y far", "Los dos finales suenan igual."),
    ],
    [
        (CAT + " ¿Qué palabra NO rima con mat? a) sat b) hat c) dog", "c) dog", "Su final suena distinto."),
        (NIGHT + " ¿Qué letras no suenan en light? a) gh b) l c) t", "a) gh", "Se oye la l, la vocal y la t."),
        ("¿Cuáles palabras suelen sonar suaves y rápidas en un verso? a) cat, hat, mat b) frog, log, dog c) a, in, on", "c) a, in, on", "Son palabras pequeñas que unen."),
    ],
    [
        ("Completa para que rime: «I have a dog, it sits on a ___.» Usa log o mat.", "log", "Rima con dog."),
        ("Completa para que rime: «Look at the bee up in the ___.» Usa tree o flower.", "tree", "Rima con bee."),
        ("Escribe la palabra que rima con cake: bike, lake o cup.", "lake", "Cake y lake terminan igual."),
    ],
    [
        ("Night y kite se escriben distinto. ¿Por qué riman? a) porque terminan con el mismo sonido b) porque tienen las mismas letras c) porque las dos son del cielo", "a) porque terminan con el mismo sonido", "La rima se oye aunque la escritura cambie."),
        ("Marta da una palmada en cada letra de «a cat». ¿Qué debe cambiar? a) dar palmas más rápido b) dar palmas en las palabras fuertes c) no decir la frase", "b) dar palmas en las palabras fuertes", "El ritmo sigue los sonidos fuertes, no las letras."),
    ],
    [
        ("Ordena para que el verso termine rimando con day: play / We / and / run.", "We run and play", "Play rima con day."),
        (CAT + " Escribe todas las palabras de la primera oración que terminan como hat.", "cat, hat, sat, mat", "Las cuatro comparten el final."),
    ],
    [("Quieres hacer una tarjeta con dos versos que rimen. El primero es «You are my friend, so kind and true». ¿Cuál es el segundo? a) I like to eat a red apple. b) I like to sit and play with you. c) We go to school on Monday.", "b) I like to sit and play with you.", "You rima con true.")],
    [
        ("¿Qué significa rhythm? a) rima b) letra c) ritmo", "c) ritmo", "Son los golpes al hablar."),
        ("¿La rima depende de…? a) el sonido final b) la primera letra c) el color", "a) el sonido final", "Se reconoce al escuchar."),
        ("¿Qué significa clap? a) cantar b) dormir c) dar palmas", "c) dar palmas", "Sirve para marcar el ritmo."),
    ],
    task("Elige una de las dos rimas, repítela tres veces con palmas y dila de memoria o leyendo. Después inventa un verso que termine en una palabra que rime con cat o con night.",
         "My little rat is very fat. (rat = rata, fat = gordito) / I fly my kite late at night.",
         ["Se entiende lo que dice.", "Marca un ritmo regular.", "El verso nuevo rima."],
         "La rima dicha en voz alta y el verso escrito.",
         ["Decir todas las palabras con la misma fuerza.", "Inventar un final que no rima."],
         "Escucha tu verso: ¿suenan igual los finales?"),
    "Repite pares de palabras: cat-hat, frog-log, star-far.",
    "Haz una lista de cuatro palabras que rimen con day.",
)

# ------------------------------------------------------------------ clase 2: i corta e i larga, sh y ch
SHEEP = "Un adulto lee: «The sheep is on the ship. It sits on a seat. It eats a big green bean.» (sheep = oveja, ship = barco, seat = asiento, bean = poroto)"
SHOP = "Un adulto lee: «She sells cheese and chips in a shop. The children share a chocolate chip.» (sells = vende, chips = papas fritas, share = comparten)"

lesson(
    2,
    "Los dos textos escritos en los ejercicios, leídos por un adulto; un espejo irrompible si tienes.",
    "Aprenderé a distinguir y repetir dos pares de sonidos: la i corta y la i larga, y los sonidos sh y ch.",
    ["Sé repetir una rima.", "Conozco palabras como ship y she."],
    [
        "El inglés tiene una i corta y relajada, como en ship, sit y big, y una i larga con los labios estirados como al sonreír, como en sheep, seat y green. En español hay una sola i, por eso hay que escuchar con atención: ship es barco y sheep es oveja.",
        "Las letras ee suelen dar la i larga (green, bee) y muchas veces también ea (seat, eat, bean). Una sola i entre consonantes suele ser corta (sit, big). Son pistas útiles, no reglas sin excepción.",
        "Sh suena como cuando pides silencio: «shhh», como en she, shop y ship. Ch suele sonar como la ch de «chile», como en cheese, chip y children. Cambiar uno por otro cambia la palabra: ship es barco y chip es una papa frita o un trocito.",
    ],
    [("ship", "barco"), ("sheep", "oveja"), ("sit", "sentarse"), ("seat", "asiento"), ("shop", "tienda"), ("cheese", "queso"), ("chip", "papa frita, trocito")],
    [
        ("Clasificar la i", "¿La palabra bean tiene i corta o larga?", ["Veo las letras ea.", "La digo estirando los labios: suena larga."], "i larga"),
        ("Elegir sh o ch", "¿Con qué sonido empieza shop?", ["Se escribe con sh.", "Suena como pedir silencio."], "Con el sonido sh"),
    ],
    [
        ("Decir sheep y ship exactamente igual.", "Quien escucha puede entender oveja en vez de barco.", "Alarga y sonríe en sheep; hazlo corto en ship."),
        ("Pronunciar she como che.", "Se cambia sh por ch.", "Haz el sonido continuo de pedir silencio."),
    ],
    [
        (SHEEP + " ¿Qué animal está en el barco? a) una oveja b) un perro c) una abeja", "a) una oveja", "Sheep es oveja."),
        ("¿Qué palabra tiene i larga? a) ship b) sheep c) big", "b) sheep", "Las letras ee la alargan."),
        ("¿Qué palabra empieza con el sonido sh? a) chip b) shop c) cheese", "b) shop", "Se escribe con sh."),
    ],
    [
        ("¿Cuál par tiene la i corta y luego la larga? a) seat y sit b) green y bean c) sit y seat", "c) sit y seat", "Sit es corta y seat es larga."),
        (SHOP + " ¿Qué vende ella? a) queso y papas fritas b) barcos c) zapatos", "a) queso y papas fritas", "Sells cheese and chips."),
        ("¿Qué palabra empieza como chocolate en español? a) she b) ship c) cheese", "c) cheese", "Comienza con el sonido ch."),
    ],
    [
        ("Completa con ship o sheep: «The ___ has soft white wool.» (wool = lana)", "sheep", "La lana es de la oveja."),
        ("Completa con sit o seat: «Please, ___ down.»", "sit", "Es la acción de sentarse."),
        (SHEEP + " Escribe las dos palabras del texto con ee que tienen i larga.", "sheep y green", "Las dos llevan doble e."),
    ],
    [
        ("Alguien dice «I see a big sheep in the harbor, with sails.» (sails = velas). ¿Qué palabra quiso decir? a) ship b) shop c) seat", "a) ship", "Las velas son de un barco, con i corta."),
        ("¿Por qué conviene escuchar antes de leer bean? a) porque no se pronuncia b) porque las letras ea suenan como una i larga c) porque la b inicial es muda y solo se oye el final", "b) porque las letras ea suenan como una i larga", "La escritura no se lee como en español."),
    ],
    [
        (SHOP + " Escribe las palabras de la primera oración que empiezan con ch.", "cheese y chips", "She y shop usan sh."),
        ("Escribe en la columna correcta: eat, big, bee, sit. Primero las de i larga.", "eat y bee, luego big y sit", "Las dos primeras estiran la vocal."),
    ],
    [("En una tienda quieres pedir queso en inglés. ¿Qué palabra dices y con qué sonido empieza? a) she, con sh b) cheese, con ch c) seat, con s", "b) cheese, con ch", "Cheese es queso y empieza como chocolate.")],
    [
        ("¿Cuántos sonidos de i trabajamos? a) uno b) cinco c) dos", "c) dos", "Una corta y una larga."),
        ("¿Qué significa ship? a) barco b) oveja c) tienda", "a) barco", "Tiene la i corta."),
        ("¿Cómo suena sh? a) como una j fuerte b) no suena c) como pedir silencio", "c) como pedir silencio", "Es un sonido continuo."),
    ],
    task("Di cinco veces cada par (ship-sheep, sit-seat, ship-chip) mirando tus labios. Luego lee en voz alta uno de los dos textos y pide a quien escucha que señale dos palabras que reconoció.",
         "Ship (corta) - sheep (larga). The sheep is on the ship.",
         ["Diferencia la duración de las dos i.", "Diferencia sh de ch.", "Lee el texto de manera comprensible."],
         "La repetición de pares y la lectura en voz alta.",
         ["Decir los dos pares igual.", "Leer ee como dos e del español."],
         "Quien escucha dibuja oveja o barco según lo que oye; comparen."),
    "Estira una cuerda imaginaria con las manos en la i larga y junta las manos en la corta.",
    "Inventa una frase con sheep y shop y dila despacio.",
)

# ------------------------------------------------------------------ clase 3: th, h y sílaba fuerte
THANKS = "Un adulto lee: «This is my mother. That is my brother. I think they are happy. Thank you for the three thin books.» (thin = delgado)"
HOUSE = "Un adulto lee: «Harry has a hat. His house is on a high hill. He helps at home.» (high = alto, hill = cerro, helps = ayuda)"

lesson(
    3,
    "Los dos textos escritos en los ejercicios; tu mano frente a la boca para sentir el aire.",
    "Aprenderé una estrategia (escuchar, mirar la boca, repetir por partes) para los sonidos th y h y para la sílaba fuerte.",
    ["Sé distinguir pares de sonidos.", "Sé marcar el ritmo con palmas."],
    [
        "El sonido th no existe en el español de Chile. Pon la punta de la lengua entre los dientes, apenas, y sopla. En think, three y thank sale solo aire. En this, that y mother la garganta vibra. Si la mano en el cuello siente vibración, es el segundo.",
        "La h inglesa casi siempre suena como un soplo suave, más suave que nuestra j: hat, house, he. No es muda como en español. Hay algunas excepciones, como hour (hora), donde no suena.",
        "Las palabras de dos o más sílabas tienen una sílaba fuerte (stress): TA-ble, MO-ther, ba-NA-na, to-DAY. Estrategia: escucha, di solo la sílaba fuerte, luego agrega las otras y por último pon la palabra en una frase corta.",
    ],
    [("think", "pensar, creer"), ("three", "tres"), ("this", "este, esto"), ("mother", "mamá"), ("house", "casa"), ("stress", "sílaba o golpe fuerte"), ("banana", "plátano")],
    [
        ("Distinguir los dos th", "Di three y this con la mano en el cuello.", ["En three solo sale aire.", "En this la garganta vibra."], "Three no vibra y this sí vibra"),
        ("Marcar la sílaba fuerte", "¿Cuál es la sílaba fuerte de banana?", ["Separo: ba-na-na.", "Escucho cuál suena más larga y fuerte."], "La del medio: ba-NA-na"),
    ],
    [
        ("Decir tree cuando quieres decir three.", "Se cambia th por t y significa árbol.", "Saca un poco la lengua y sopla."),
        ("Leer house sin la h.", "En esa palabra la h sí suena.", "Siente el soplo en tu mano."),
    ],
    [
        (THANKS + " ¿Qué palabra del texto empieza con th y significa tres? a) three b) thin c) that", "a) three", "Three es el número tres."),
        (HOUSE + " ¿Cómo se llama el niño? a) Larry b) Harry c) Barry", "b) Harry", "El texto empieza con su nombre."),
        ("¿Qué palabra tiene una h que suena? a) hour b) house", "b) house", "En hour la h es muda."),
    ],
    [
        ("¿Qué th hace vibrar la garganta? a) el de think b) el de this c) el de three", "b) el de this", "Es el th sonoro."),
        ("¿Dónde va la lengua para decir th? a) en el fondo de la boca b) pegada al labio de abajo c) apenas entre los dientes", "c) apenas entre los dientes", "Así sale el aire correcto."),
        ("¿Cuál es la sílaba fuerte de today? a) la segunda b) la primera", "a) la segunda", "Se dice to-DAY."),
    ],
    [
        ("Completa con three o tree: «A bird is in the ___.»", "tree", "El pájaro está en un árbol."),
        (HOUSE + " Completa: «His house is on a high ___.»", "hill", "La casa está en un cerro."),
        ("Escribe en mayúsculas la sílaba fuerte de table separada así: ta-ble.", "TA-ble", "El golpe va al comienzo."),
    ],
    [
        ("Pedro dice «I tree you are right.» ¿Qué debe decir? a) I think b) I three c) I this", "a) I think", "Think significa creer y lleva th sin vibración."),
        ("¿Por qué ayuda decir primero la sílaba fuerte? a) porque las otras no existen b) porque acorta la palabra al escribirla c) porque guía el ritmo de toda la palabra", "c) porque guía el ritmo de toda la palabra", "Las demás se acomodan alrededor."),
    ],
    [
        (THANKS + " Escribe las dos palabras de familia que tienen th en el medio.", "mother y brother", "Las dos llevan el th sonoro."),
        (HOUSE + " Escribe cuatro palabras del texto que empiecen con h y sean cosas o lugares: elige entre hat, he, house, hill, home.", "hat, house, hill, home", "He es una persona, no cosa ni lugar."),
    ],
    [("Quieres agradecer en inglés a quien te prestó un libro. ¿Qué dices y qué sonido cuidas? a) Thank you, con la lengua entre los dientes b) Tank you, con una t fuerte c) Sank you, con una s larga y los dientes bien juntos", "a) Thank you, con la lengua entre los dientes", "Thank empieza con th sin vibración.")],
    [
        ("¿Qué significa stress en esta clase? a) un sonido mudo b) golpe fuerte de una sílaba c) una rima", "b) golpe fuerte de una sílaba", "Marca la parte que destaca."),
        ("¿La h inglesa en hat…? a) suena como un soplo b) es siempre muda", "a) suena como un soplo", "Es una aspiración suave."),
        ("¿Qué paso va primero en la estrategia? a) escribir b) escuchar c) traducir todo", "b) escuchar", "El oído guía la boca."),
    ],
    task("Practica con la estrategia seis palabras: three, this, house, helps, table, banana. Después di una frase propia con al menos una palabra con th y otra con h.",
         "This is my house. I have three bananas.",
         ["Pone la lengua en posición para th.", "Hace sonar la h.", "La frase se entiende."],
         "Las palabras y la frase dichas en voz alta.",
         ["Reemplazar th por t o s sin darse cuenta.", "Leer la h como muda."],
         "Revisa con la mano: ¿sentiste aire o vibración?"),
    "Pon la mano frente a la boca y siente el soplo al decir ha, he, hi.",
    "Busca en este cuaderno tres palabras con th y clasifícalas según vibren o no.",
)

# ------------------------------------------------------------------ clase 4: diálogos, entonación y -s final
PET = "Diálogo: «A: Do you have pets? B: Yes, I do. I have two cats and three dogs. A: Where do they sleep? B: In boxes next to my bed.» (pets = mascotas)"
BUS = "Diálogo: «A: Is this your bag? B: No, it isn't. A: What colour is your bag? B: It's red with two stars.»"

lesson(
    4,
    "Los dos diálogos escritos en los ejercicios; una persona para conversar o dos voces tuyas.",
    "Aprenderé a producir diálogos cuidando la entonación de las preguntas y los sonidos de la s final.",
    ["Sé repetir palabras con sonidos nuevos.", "Conozco preguntas como Do you have…?"],
    [
        "La entonación (intonation) es la subida y bajada de la voz. En las preguntas que se responden Yes o No, como Do you have pets? o Is this your bag?, la voz normalmente sube al final. En las preguntas con Where, What o Who, normalmente baja.",
        "La s del plural suena de tres formas. Como s suave de serpiente después de p, t, k o f: cats, books. Como una s que vibra, parecida a un zumbido, después de vocales y de sonidos como g, b o n: dogs, pens, stars. Y como una sílaba extra, «iz», después de sonidos como s, x, ch o sh: boxes, buses, dishes.",
        "En un diálogo, además, escucha tu turno: espera que la otra persona termine, responde y devuelve una pregunta. Hablar claro vale más que hablar rápido.",
    ],
    [("intonation", "entonación"), ("pets", "mascotas"), ("Yes, I do", "sí, tengo"), ("No, it isn't", "no, no es"), ("boxes", "cajas"), ("question", "pregunta"), ("turn", "turno")],
    [
        ("Elegir la entonación", "¿Sube o baja la voz en Is this your bag?", ["Se responde con Yes o No.", "Ese tipo de pregunta sube al final."], "Sube"),
        ("Contar el sonido extra", "¿Cuántas sílabas tiene boxes?", ["Box tiene una sílaba.", "Después de x la terminación suena «iz»."], "Dos: box-es"),
    ],
    [
        ("Terminar todas las preguntas subiendo la voz.", "Las preguntas con Where o What suelen bajar.", "Mira con qué palabra empieza la pregunta."),
        ("No pronunciar la s final en two cats.", "Se pierde la idea de plural.", "Exagera la s al practicar."),
    ],
    [
        (PET + " ¿Cuántos gatos tiene B? a) tres b) uno c) dos", "c) dos", "El diálogo dice two cats."),
        (BUS + " ¿De qué color es la mochila de B? a) roja b) azul c) verde", "a) roja", "B responde It's red."),
        ("¿Qué pregunta se contesta con Yes o No? a) Where do they sleep? b) What colour is it? c) Do you have pets?", "c) Do you have pets?", "Empieza con el auxiliar Do."),
    ],
    [
        (PET + " ¿En qué pregunta la voz suele bajar al final? a) Do you have pets? b) Where do they sleep?", "b) Where do they sleep?", "Empieza con Where."),
        ("¿En qué palabra la s final agrega una sílaba? a) boxes b) cats c) dogs", "a) boxes", "Después de x suena iz."),
        ("¿En qué palabra la s final suena sin vibrar? a) pens b) books c) stars", "b) books", "Va después de k."),
    ],
    [
        (PET + " Completa: «Do you have pets? Yes, I ___.»", "do", "La respuesta corta repite do."),
        (BUS + " Completa: «Is this your bag? No, it ___.»", "isn't", "Niega con is y not."),
        ("Escribe cuál agrega la sílaba iz: pens, buses o cats.", "buses", "Bus termina en s."),
    ],
    [
        ("Sofía pregunta What colour is your bag? subiendo mucho la voz, como si dudara de todo. ¿Qué es lo habitual? a) cantar la frase b) bajar la voz al final c) no decir la última palabra", "b) bajar la voz al final", "Las preguntas con What suelen bajar."),
        ("¿Por qué es importante oír la s en «two stars»? a) porque cambia el color b) porque convierte la frase en pregunta c) porque marca que hay más de una", "c) porque marca que hay más de una", "La s final indica plural."),
    ],
    [
        ("Ordena las líneas y escribe las letras: (A) Yes, I do. I have a fish. (B) Do you have a pet? (C) What is its name?", "B, A, C", "Se pregunta, se responde y se sigue la conversación."),
        ("Clasifica dishes, hats y pens según su sonido final y escribe la que suena con sílaba extra.", "dishes", "Termina en sh antes de agregar es."),
    ],
    [("Un compañero nuevo conversa contigo sobre mascotas. Quieres saber si tiene una. ¿Qué preguntas y cómo va la voz? a) Do you have a pet? subiendo al final b) Where is the pet? subiendo mucho c) I have a pet. bajando", "a) Do you have a pet? subiendo al final", "Es una pregunta de sí o no.")],
    [
        ("¿Qué significa intonation? a) invitación b) intención c) entonación", "c) entonación", "Es la melodía de la voz."),
        ("¿Cómo termina normalmente una pregunta con Where? a) gritando b) bajando", "b) bajando", "La voz desciende al final."),
        ("¿Cuántos sonidos de s final vimos? a) tres b) uno c) seis", "a) tres", "Suave, vibrante y sílaba extra."),
    ],
    task("Crea un diálogo de seis líneas sobre mascotas o mochilas con una pregunta de Yes o No y una con Where o What. Dilo con otra persona o haciendo dos voces.",
         "A: Do you have pets? B: No, I don't. A: What animal do you like? B: I like horses. A: Why? B: They are fast.",
         ["Incluye los dos tipos de pregunta.", "La voz sube o baja según el tipo.", "Pronuncia las s del plural."],
         "El diálogo escrito y representado.",
         ["Leer sin esperar el turno.", "Comerse las s finales."],
         "Pide a quien escucha que levante el dedo si tu voz subió."),
    "Dibuja en el aire una flecha hacia arriba o hacia abajo mientras preguntas.",
    "Agrega dos líneas al diálogo con un plural que termine en iz.",
)

# ------------------------------------------------------------------ clase 5: canción y monólogo propios
SONG = "Canción: «Splash, splash, in the rain, jumping down the little lane. Boots so yellow, sky so grey, splash, splash, we sing and play.» (splash = chapoteo, lane = callejón, boots = botas, grey = gris)"
MONO = "Monólogo: «Hi! I am Teo. This is my morning. I wake up at seven. I brush my teeth. Then I eat bread with cheese. I think breakfast is great!» (brush my teeth = cepillarme los dientes)"

lesson(
    5,
    "La canción y el monólogo escritos en los ejercicios; hoja y lápiz.",
    "Aprenderé a presentar por mi cuenta una canción o un monólogo y a producir uno propio, cuidando los sonidos aprendidos.",
    ["Sé reconocer rimas y ritmo.", "Conozco los sonidos th, sh, ch y la s final."],
    [
        "Un monólogo (monologue) es lo que dice una sola persona, sin turnos: se presenta, cuenta algo y cierra. Una canción repite partes y tiene rimas y ritmo. Puedes cantarla con una melodía que inventes o decirla como rima, marcando las palmas.",
        "Para preparar tu presentación: lee en silencio, marca las palabras difíciles, escúchalas o recuerda su sonido, y ensaya por trozos (chunks), por ejemplo I wake up / at seven. Haz una pausa breve en cada punto.",
        "Para crear el tuyo, toma el modelo y cambia piezas: el nombre, la hora, la comida o la rima. Conserva el orden de la frase en inglés. Revisa un sonido a la vez; no tienes que hacer todo perfecto en el primer intento.",
    ],
    [("monologue", "monólogo"), ("chunk", "trozo de frase"), ("pause", "pausa"), ("wake up", "despertar"), ("breakfast", "desayuno"), ("rain", "lluvia"), ("sing", "cantar")],
    [
        ("Dividir en trozos", MONO + " Divide en dos trozos: I brush my teeth.", ["Busco quién hace qué.", "Separo la acción de la cosa."], "I brush / my teeth"),
        ("Cambiar piezas del modelo", "Modelo: I wake up at seven. Una niña se levanta a las ocho.", ["Mantengo I wake up at.", "Cambio la hora."], "I wake up at eight."),
    ],
    [
        ("Decir todo el monólogo sin respirar.", "Quien escucha no separa las ideas.", "Haz una pausa en cada punto."),
        ("Cambiar el orden de las palabras al crear, como I at seven wake up.", "El inglés mantiene su propio orden.", "Reemplaza solo la pieza, no la estructura."),
    ],
    [
        (SONG + " ¿Qué palabra rima con rain? a) grey b) lane c) boots", "b) lane", "Terminan con el mismo sonido."),
        (MONO + " ¿A qué hora despierta Teo? a) a las ocho b) a las siete c) a las seis", "b) a las siete", "El monólogo dice at seven."),
        (SONG + " ¿Qué se repite? a) little lane b) sky so grey c) splash, splash", "c) splash, splash", "Abre y cierra la canción."),
    ],
    [
        (MONO + " ¿Qué hace Teo antes de comer? a) se cepilla los dientes b) sale a jugar c) canta", "a) se cepilla los dientes", "Después viene Then I eat."),
        (SONG + " ¿Qué palabra rima con grey? a) rain b) yellow c) play", "c) play", "Los finales suenan igual."),
        ("¿En qué se diferencia un monólogo de un diálogo? a) habla una sola persona b) no tiene palabras c) siempre se canta", "a) habla una sola persona", "El diálogo tiene turnos."),
    ],
    [
        (MONO + " Escribe la palabra del monólogo que empieza con th y significa creer.", "think", "I think breakfast is great."),
        (SONG + " Completa: «Boots so ___, sky so grey.»", "yellow", "Las botas son amarillas."),
        (MONO + " Completa tu versión con una palabra del modelo: «Then I ___ bread with cheese.»", "eat", "Es la acción de comer."),
    ],
    [
        ("Quieres cambiar el verso «splash, splash, in the rain» para un día de sol y conservar el ritmo. ¿Cuál sirve? a) I really do not like the very hot weather today b) clap, clap, in the sun c) rain", "b) clap, clap, in the sun", "Repite el patrón de dos golpes y una frase corta."),
        ("¿Por qué ensayar por trozos ayuda? a) porque así se pueden saltar las palabras difíciles b) porque se juntan palabras que van unidas c) porque se lee al revés", "b) porque se juntan palabras que van unidas", "Cada trozo tiene sentido propio."),
    ],
    [
        ("Ordena el monólogo y escribe las letras: (A) I eat an apple. (B) Hello, I am Mia. (C) Goodbye!", "B, A, C", "Presentación, contenido y cierre."),
        (SONG + " Escribe en el orden en que aparecen: grey, rain, play, lane.", "rain, lane, grey, play", "Son los cuatro finales de rima."),
    ],
    [("En el acto del curso tienes un minuto para presentarte en inglés. ¿Qué preparas? a) un diálogo largo que necesita cinco personas y muchos minutos de ensayo b) una lista de precios c) un monólogo corto con saludo, dos o tres frases y despedida", "c) un monólogo corto con saludo, dos o tres frases y despedida", "Lo puede decir una sola persona en poco tiempo.")],
    [
        ("¿Qué significa pause? a) pausa b) palma c) pasado", "a) pausa", "Es un descanso breve."),
        ("¿Qué es un chunk? a) un trozo de frase b) una letra muda", "a) un trozo de frase", "Se ensaya como una unidad."),
        ("Para crear tu texto conviene… a) cambiar piezas de un modelo b) mezclar palabras al azar", "a) cambiar piezas de un modelo", "Así se conserva la estructura."),
    ],
    task("Prepara y presenta una de estas opciones: (1) la canción de la lluvia con un verso nuevo; (2) un monólogo de cuatro o cinco frases sobre tu mañana, real o imaginada. Elige un sonido para cuidar (th, sh, ch, h o s final) y dilo antes de empezar.",
         "Hi! I am Alex. I wake up at eight. I wash my hands. I eat three grapes. Bye! (sonido: th en three)",
         ["Presenta de forma comprensible y con pausas.", "Produce al menos un verso o frase propia.", "Cuida el sonido elegido."],
         "La presentación oral y el texto escrito.",
         ["Copiar el modelo sin cambiar nada.", "Hablar tan rápido que no se entiende."],
         "Pregunta a quien escuchó qué frase entendió mejor y repite la otra más despacio."),
    "Di el monólogo trozo por trozo después de una persona que lo lea.",
    "Agrega a la canción una estrofa de dos versos que rimen.",
)
