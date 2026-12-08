"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 01 (escuchar: información explícita).

Las «escuchas» las lee un adulto en voz alta con gestos; el guion va escrito en el enunciado y el estudiante lo tapa.
El apoyo visual se entrega como descripción escrita de dibujos. Textos originales con pista en español.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN06 OA 01"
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


# ---------------------------------------------------------------- clase 1: propósito y contexto
BAKER = "«Waiter: Good morning! What would you like? Girl: A cheese sandwich and a glass of water, please. Waiter: Anything else? Girl: No, thank you.» (waiter = garzón, what would you like? = ¿qué desea?, glass = vaso, anything else = algo más)"
NURSE = "«My aunt is a nurse. She works at the hospital next to the library. She helps sick people. She takes the bus to work.» (nurse = enfermera, hospital = hospital, library = biblioteca, sick = enfermas)"
BREAD = "«Bread, bread, warm and sweet, / the baker sells it on our street. / Bread, bread, one for me, / bread, bread, with my tea.» (bread = pan, baker = panadero, warm = tibio, street = calle). Dibujo descrito: un panadero con delantal blanco entrega un pan humeante en una calle."

lesson(
    1, MAT,
    "Aprenderé a notar quién habla, dónde está y para qué habla antes de buscar datos. Sirve para entender un texto oral aunque haya palabras nuevas.",
    ["Conozco palabras de comida como bread, water y sandwich.", "Sé decir hello, please y thank you."],
    [
        "Antes de buscar datos, pregúntate tres cosas: quién habla (speaker), dónde está (place) y para qué habla (purpose). Un diálogo (dialogue) tiene dos personas que se turnan. Un texto expositivo explica o informa sobre alguien o algo. Una rima (rhyme) juega con sonidos que se repiten.",
        "Las pistas están en las primeras palabras y en los gestos del lector. What would you like? se oye en un café o restaurante. She works at the hospital habla de un trabajo (job) y de un lugar de la ciudad. Si oyes street y sweet al final de dos líneas, estás ante una rima.",
        "El propósito de un diálogo en un café es pedir comida; el de una explicación sobre una enfermera es informar sobre su trabajo; el de una rima es entretener. No necesitas traducir cada palabra: escucha las que se repiten y mira o imagina el dibujo.",
    ],
    [("dialogue", "diálogo: dos personas se turnan"), ("rhyme", "rima: versos con sonidos parecidos al final"), ("waiter", "garzón"), ("nurse", "enfermera o enfermero"), ("baker", "panadero o panadera"), ("library", "biblioteca")],
    [
        ("Descubrir el lugar", ADULT + BAKER + " ¿Dónde ocurre este diálogo?", ["Oigo waiter y What would you like?", "La niña pide un sandwich y agua.", "Esas pistas indican un lugar donde se sirve comida."], "En un café o restaurante"),
        ("Reconocer la rima", ADULT + BREAD + " ¿Cómo sabes que es una rima?", ["Escucho el final de los versos: sweet y street.", "Luego me y tea.", "Los sonidos finales se parecen y bread se repite."], "Porque los finales de los versos suenan parecido y se repiten palabras"),
    ],
    [("Querer entender cada palabra antes de saber de qué se trata.", "Se cree que sin todas las palabras no hay comprensión.", "Primero decide quién habla, dónde y para qué."), ("Creer que si se nombra un lugar el texto ocurre allí.", "Una persona puede hablar de un lugar sin estar en él.", "Separa dónde se habla de dónde trabaja la persona nombrada.")],
    [
        (ADULT + BAKER + " ¿Quiénes hablan? a) un garzón y una niña b) un médico y un niño", "a) un garzón y una niña", "Los nombres de turno son Waiter y Girl."),
        (ADULT + NURSE + " ¿Sobre qué trabajo informa el texto? a) enfermera b) panadera", "a) enfermera", "Empieza con My aunt is a nurse."),
        (ADULT + BREAD + " ¿Qué alimento se repite? a) el pan b) la fruta", "a) el pan", "Bread aparece muchas veces y se ve en el dibujo."),
    ],
    [
        (ADULT + BAKER + " ¿Para qué habla la niña? a) para pedir comida y bebida b) para vender un sandwich c) para preguntar una dirección", "a) para pedir comida y bebida", "Pide un sandwich y un vaso de agua."),
        (ADULT + NURSE + " ¿Qué tipo de texto es? a) uno que informa sobre una persona b) un diálogo de dos personas", "a) uno que informa sobre una persona", "Solo una voz explica dónde trabaja la tía."),
        (ADULT + BREAD + " ¿Para qué sirve este texto? a) para entretener con sonidos b) para dar una receta", "a) para entretener con sonidos", "Es una rima: juega con finales parecidos y no da pasos."),
    ],
    [
        (ADULT + NURSE + " ¿Junto a qué lugar está el hospital?", "Junto a la biblioteca", "El texto dice next to the library."),
        (ADULT + BAKER + " ¿Qué bebida pide la niña? a) agua b) jugo", "a) agua", "Pide a glass of water."),
        (ADULT + BREAD + " ¿Dónde vende el panadero? a) en la calle del que habla b) en el hospital", "a) en la calle del que habla", "El verso dice sells it on our street."),
    ],
    [
        ("Un compañero dice: «El texto de la tía ocurre en la biblioteca». ¿Es correcto? Responde sí o no.", "No", "La biblioteca solo sirve para ubicar el hospital donde ella trabaja."),
        (ADULT + "«Sit down, please. Open your mouth and say ah.» (sit down = siéntate, mouth = boca). ¿Quién habla probablemente? a) un doctor b) un chofer de bus", "a) un doctor", "Pedir abrir la boca y decir ah es propio de una consulta."),
    ],
    [
        (ADULT + BAKER + " ¿Qué pregunta del garzón busca saber si falta algo más? a) Anything else b) What would you like", "a) Anything else", "Anything else significa algo más."),
        (ADULT + "«Next stop: Central Market. Please hold the rail.» (next stop = próximo paradero, market = mercado, hold the rail = sujétese). ¿Dónde se oye este aviso? a) en un bus b) en una cocina", "a) en un bus", "Next stop anuncia el próximo paradero."),
    ],
    [(ADULT + "«Hello! I am your pharmacist. Take one tablet after lunch.» (pharmacist = farmacéutico, tablet = pastilla, after = después de). En una farmacia te dicen esto: ¿cuándo debe tomarse la pastilla?", "Después del almuerzo", "El guion dice after lunch.")],
    [("¿Qué tres preguntas ayudan antes de buscar datos?", "Quién habla, dónde y para qué", "Dan el contexto y el propósito del texto."), ("¿Qué es un dialogue?", "Una conversación por turnos", "Dos o más personas hablan una después de otra."), ("En español, ¿qué trabajo nombra la palabra nurse?", "Enfermera o enfermero", "Es una ocupación del área de la salud.")],
    task("Un adulto lee dos veces: «Driver: Good afternoon! Where are you going? Boy: To the museum, please. Driver: Sit here. It is the third stop.» (driver = conductor, third stop = tercer paradero). Escribe quiénes hablan, dónde están y para qué habla el niño.", "Hablan el conductor y un niño, en un bus. El niño dice adónde va para que le indiquen.", ["nombra a los dos hablantes", "propone un lugar con una pista", "explica el propósito"], ["hoja con tres respuestas", "pista citada"], ["decir que ocurre en el museo", "olvidar quién habla"], "Celebra la pista bien usada y vuelve a oír solo la primera frase si el lugar no quedó claro."),
    "Pide que te lean la rima del pan y levanta la mano cada vez que oigas bread.",
    "Inventa en voz alta un diálogo de tres turnos en un café usando What would you like? y please.",
)

# ---------------------------------------------------------------- clase 2: palabras clave (salud)
HANDS = "«Germs are very small. You cannot see them. Wash your hands with soap before you eat and after you use the toilet. Brush your teeth after every meal.» (germs = gérmenes, soap = jabón, teeth = dientes, meal = comida)"
SPORT = "«Coach: Why do you run every morning, Iris? Iris: It makes my heart strong, and I sleep better. Coach: Great! Remember to drink water.» (coach = entrenador, heart = corazón, strong = fuerte, sleep better = dormir mejor)"
PLATE = "«A healthy plate has vegetables, some rice or potatoes, and fish or beans. Fruit is a good dessert. Sweets are only for special days.» (healthy = saludable, plate = plato, beans = porotos, dessert = postre, sweets = dulces)"

lesson(
    2, MAT,
    "Aprenderé a pescar palabras clave sobre higiene, ejercicio y alimentación. Sirve para responder preguntas exactas sobre salud.",
    ["Sé notar quién habla y para qué.", "Conozco palabras como water, fruit y run."],
    [
        "Las palabras clave (key words) son las que llevan la información: nombres de cosas, acciones y momentos. Antes de escuchar, lee la pregunta y decide qué palabra esperas. Si la pregunta es sobre cuándo lavarse las manos, espera before (antes de) o after (después de).",
        "En temas de salud se repiten verbos como wash (lavar), brush (cepillar), run (correr), drink (beber) y eat (comer). También sustantivos como soap, teeth, heart, vegetables y water. Cuando el lector hace un gesto de cepillarse, el gesto te ayuda a confirmar la palabra.",
        "Cuidado con las palabras parecidas en el mismo texto: si oyes before you eat y after you use the toilet, anota las dos. Una respuesta correcta usa lo que el texto dice, no lo que tú ya sabes sobre salud.",
    ],
    [("wash / brush", "lavar / cepillar"), ("soap", "jabón"), ("teeth", "dientes"), ("heart", "corazón"), ("healthy", "saludable"), ("before / after", "antes de / después de"), ("vegetables", "verduras")],
    [
        ("Cazar el momento", ADULT + HANDS + " ¿Cuándo hay que cepillarse los dientes?", ["La pregunta pide un momento.", "Oigo Brush your teeth after every meal.", "After every meal es la clave."], "Después de cada comida"),
        ("Cazar la razón", ADULT + SPORT + " ¿Por qué corre Iris?", ["La pregunta Why pide una razón.", "Oigo heart strong y sleep better.", "Esas son sus dos razones."], "Porque le fortalece el corazón y duerme mejor"),
    ],
    [("Responder con lo que uno sabe y no con lo escuchado.", "El tema es conocido y la memoria se adelanta.", "Busca en el texto la palabra que respalda tu respuesta."), ("Confundir before con after.", "Suenan en frases parecidas.", "Asocia before con «antes» y after con «después» y haz un gesto al oírlas.")],
    [
        (ADULT + HANDS + " ¿Con qué se lavan las manos? a) con jabón b) con leche", "a) con jabón", "El texto dice with soap."),
        (ADULT + SPORT + " ¿Cuándo corre Iris? a) cada mañana b) cada noche", "a) cada mañana", "El entrenador dice every morning."),
        (ADULT + PLATE + " ¿Qué postre se recomienda? a) fruta b) dulces", "a) fruta", "Dice Fruit is a good dessert."),
    ],
    [
        (ADULT + HANDS + " ¿Cómo son los gérmenes? a) muy pequeños y no se ven b) grandes y de colores", "a) muy pequeños y no se ven", "Dice very small y You cannot see them."),
        (ADULT + SPORT + " ¿Qué le recuerda el entrenador? a) tomar agua b) dormir en clase c) comer dulces", "a) tomar agua", "Remember to drink water es su recomendación."),
        (ADULT + PLATE + " ¿Cuándo son los dulces? a) solo en días especiales b) en todas las comidas", "a) solo en días especiales", "El texto dice only for special days."),
    ],
    [
        (ADULT + HANDS + " Escribe en inglés el nombre de aquello tan pequeño que no se puede ver.", "germs", "Se oye Germs are very small."),
        (ADULT + PLATE + " ¿Qué dos alimentos pueden acompañar las verduras en vez de pan? a) arroz o papas b) torta o helado", "a) arroz o papas", "El texto dice some rice or potatoes."),
        (ADULT + SPORT + " ¿Quién hace la pregunta a Iris? a) el entrenador b) su hermano", "a) el entrenador", "El turno de la pregunta es de Coach."),
    ],
    [
        ("Pablo oyó «Wash your hands before you eat» y dibujó a un niño lavándose después de almorzar. ¿Qué palabra entendió mal?", "before", "Before significa antes de, no después."),
        (ADULT + "«I never drink soda at night. I drink milk.» (soda = bebida gaseosa, never = nunca). ¿Qué toma de noche? a) leche b) bebida gaseosa", "a) leche", "Never niega la bebida y la segunda frase dice milk."),
    ],
    [
        (ADULT + HANDS + " ¿En qué dos momentos se lavan las manos? a) antes de comer y después del baño b) antes de dormir y después de correr", "a) antes de comer y después del baño", "Se oye before you eat y after you use the toilet."),
        (ADULT + "«Dad walks to work. My brother rides his bike. I play football on Fridays.» (rides = anda en). ¿Quién usa bicicleta? a) el hermano b) el papá c) quien habla", "a) el hermano", "La frase del medio dice My brother rides his bike."),
    ],
    [(ADULT + "En una charla de salud oyes: «Eight hours of sleep help children learn.» (sleep = sueño, learn = aprender). Si te preguntan cuántas horas se mencionan, ¿qué respondes?", "Ocho horas", "El guion dice eight hours.")],
    [("En una rutina de higiene, ¿qué indica after?", "Después de", "Marca lo que ocurre más tarde."), ("¿Qué haces antes de escuchar?", "Leer la pregunta y esperar una palabra clave", "Así sabes qué buscar."), ("¿Qué quiere decir heart?", "Corazón", "Es una palabra frecuente en temas de ejercicio.")],
    task("Un adulto lee dos veces: «Before bed, I take a shower, I brush my teeth and I drink a little water. Then I read.» (bed = cama, shower = ducha). Dibuja las acciones en orden y escribe debajo la palabra clave de cada una.", "Cuatro dibujos: shower, teeth, water, read.", ["dibuja las cuatro acciones", "respeta el orden oído", "escribe una palabra clave por dibujo"], ["hoja con dibujos", "palabras rotuladas"], ["cambiar el orden", "agregar acciones no dichas"], "Destaca las palabras bien capturadas y escucha otra vez para ordenar con first y then."),
    "Pide que lean el texto de las manos y haz el gesto de lavar o cepillar cuando corresponda.",
    "Di en inglés dos cosas que haces por tu salud empezando con I.",
)

# ---------------------------------------------------------------- clase 3: estrategia con cuento y viaje
FOX = "«Dibujo 1: un zorro con mochila mira un tren. Dibujo 2: el zorro, triste, ve el tren alejarse. Dibujo 3: el zorro sonríe en un bote. Story: Rolo the fox wanted to visit the sea. He ran to the train, but the train left. Rolo was sad. Then he saw a boat. He sailed on the river to the sea. He was happy!» (fox = zorro, left = partió, boat = bote, sailed = navegó)"
POEM = "«Dibujo: una niña en la ventana de un bus saluda a los cerros. Poem: Go, bus, go, up the hill. / Go, bus, go, I sit still. / Go, bus, go, I see the sky. / Go, bus, go, goodbye, goodbye!» (hill = cerro, still = quieta, sky = cielo)"

lesson(
    3, MAT,
    "Aprenderé a seguir un cuento y un poema con tres ayudas: dibujos, gestos y repeticiones. Sirve para entender el orden de los hechos y los sentimientos.",
    ["Sé buscar palabras clave.", "Conozco sad y happy."],
    [
        "Una estrategia útil tiene tres pasos. Uno: antes de escuchar, lee la descripción de los dibujos y nombra en voz baja lo que ves. Dos: mientras escuchas, mira los gestos del lector y espera las palabras repetidas. Tres: después, cuenta los hechos en orden.",
        "En un cuento los verbos suelen estar en pasado (past): wanted (quería), ran (corrió), left (partió), saw (vio), sailed (navegó), was (estaba). Palabras como but (pero) anuncian un problema y then (entonces) anuncia lo que sigue.",
        "Los sentimientos se dicen con was más un adjetivo: He was sad (estaba triste), he was happy (estaba feliz). En un poema, la línea que se repite te ayuda a seguir el ritmo; lo nuevo de cada verso es lo que cambia después de la repetición.",
    ],
    [("story", "cuento"), ("poem", "poema"), ("sad / happy", "triste / feliz"), ("but / then", "pero / entonces"), ("train / boat / bus", "tren / bote / bus"), ("wanted", "quería")],
    [
        ("Ordenar un cuento", ADULT + FOX + " ¿Qué pasó antes de que Rolo viera el bote?", ["Miro los tres dibujos.", "Oigo He ran to the train, but the train left.", "Eso ocurre antes de Then he saw a boat."], "Perdió el tren y se puso triste"),
        ("Usar la repetición", ADULT + POEM + " ¿Qué línea se repite y qué cambia?", ["Oigo cuatro veces Go, bus, go.", "Después cambia lo que sigue: la subida, quedarse quieta, el cielo, la despedida."], "Se repite Go, bus, go y cambia el final de cada verso"),
    ],
    [("Contar los hechos en cualquier orden.", "Se recuerdan imágenes sueltas.", "Apóyate en but y then y en los dibujos numerados."), ("Decir que el cuento está pasando ahora.", "No se atiende a los verbos en pasado.", "Escucha wanted, ran, saw y was.")],
    [
        (ADULT + FOX + " ¿Qué animal es Rolo? a) un zorro b) un gato", "a) un zorro", "Se llama Rolo the fox y el dibujo muestra un zorro."),
        (ADULT + FOX + " ¿Adónde quería ir Rolo? a) al mar b) a la escuela", "a) al mar", "Dice wanted to visit the sea."),
        (ADULT + POEM + " ¿En qué medio de transporte viaja la niña? a) en bus b) en tren", "a) en bus", "Se repite Go, bus, go."),
    ],
    [
        (ADULT + FOX + " ¿Cómo se sintió Rolo al final del cuento? a) feliz b) triste c) con sueño", "a) feliz", "La última frase dice He was happy."),
        (ADULT + FOX + " ¿En qué llegó al mar? a) en un bote b) en el tren c) en avión", "a) en un bote", "Vio un bote y sailed on the river."),
        (ADULT + POEM + " ¿Qué hace quien habla mientras sube el bus? a) se queda quieta en su asiento b) corre por el pasillo", "a) se queda quieta en su asiento", "El verso dice I sit still."),
    ],
    [
        (ADULT + FOX + " Ordena con 1, 2, 3 en esta lista: A) saw a boat, B) ran to the train, C) was happy. Escribe las letras en orden.", "B, A, C", "Primero corre al tren, luego ve el bote y al final está feliz."),
        (ADULT + FOX + " ¿Por dónde navegó Rolo? a) por el río b) por un lago", "a) por el río", "Se oye on the river."),
        (ADULT + POEM + " Completa el verso: I see the ___. Banco: sky, tree, dog.", "sky", "El tercer verso dice I see the sky."),
    ],
    [
        (ADULT + FOX + " ¿Qué palabra avisa que hay un problema? a) but b) the", "a) but", "But introduce que el tren partió."),
        ("Camila dice que el poema del bus es una despedida porque termina en goodbye. ¿Qué dato apoya su idea? a) goodbye se dice dos veces al final b) la palabra bus es corta", "a) goodbye se dice dos veces al final", "Goodbye se usa para despedirse y se repite."),
    ],
    [
        (ADULT + "«Lia lost her red kite. She looked in the park. A boy gave it back, and Lia was very glad.» (kite = volantín, gave it back = lo devolvió, glad = contenta). ¿Quién devolvió el volantín?", "Un niño", "El guion dice A boy gave it back."),
        (ADULT + "«Yesterday the plane was late, so Dad was tired. Today he is at home.» (plane = avión, late = atrasado, tired = cansado). ¿Por qué estaba cansado el papá? a) porque el avión se atrasó b) porque corrió en el parque", "a) porque el avión se atrasó", "So une la causa con el resultado."),
    ],
    [(ADULT + "«Last Sunday we went to Valparaíso by bus. We saw the port and ate empanadas. I felt excited.» (port = puerto, felt = me sentí, excited = entusiasmado). Tu familia cuenta este paseo: ¿qué vieron?", "El puerto", "Se oye We saw the port.")],
    [("¿Qué hago antes de escuchar un cuento ilustrado?", "Mirar o leer la descripción de los dibujos", "Anticipa personajes y lugares."), ("¿Qué significa then?", "Entonces o después", "Anuncia lo que sigue."), ("¿Qué verbo indica que alguien estaba?", "was", "Es el pasado de is.")],
    task("Un adulto lee dos veces: «Beni the puppy went to the market. He smelled bread. He was hungry. A woman gave him water and a small piece.» (puppy = cachorro, smelled = olió, hungry = hambriento, piece = trozo). Dibuja tres viñetas y escribe una palabra en inglés bajo cada una, incluido el sentimiento o estado de Beni.", "Viñeta 1: market. Viñeta 2: hungry. Viñeta 3: water.", ["tres viñetas en orden", "una palabra en inglés por viñeta", "muestra cómo estaba Beni"], ["viñetas", "relato oral breve"], ["cambiar el orden", "inventar otro animal"], "Valora el orden logrado y revisa con el adulto la palabra que describe cómo estaba Beni."),
    "Relee con un adulto el poema del bus haciendo un gesto distinto para cada verso.",
    "Cuenta en inglés el cuento del zorro con tres frases cortas en pasado usando wanted, saw y was.",
)

# ---------------------------------------------------------------- clase 4: Chile, naturaleza y ambiente
GEO = "«Chile is long and narrow. The Andes Mountains are in the east and the Pacific Ocean is in the west. The north is very dry. The south is rainy and cold. The center has hot summers and rainy winters.» (long = largo, narrow = angosto, east = este, west = oeste, dry = seco, rainy = lluvioso)"
WET = "«Our wetland is home to ducks, frogs and tall plants. Some people leave bottles there. Please take your rubbish home and keep your dog on a lead.» (wetland = humedal, frogs = ranas, rubbish = basura, lead = correa)"

lesson(
    4, MAT + " Una tabla dibujada con las columnas north, center y south.",
    "Aprenderé a completar una tabla mientras escucho sobre el relieve, el clima y la naturaleza. Sirve para organizar datos de Geografía en inglés.",
    ["Sé que Chile tiene cordillera y mar.", "Conozco cold, hot y rainy."],
    [
        "Cuando un texto compara lugares, una tabla ayuda: escribe antes los nombres de las columnas (north, center, south) y deja espacio. Mientras escuchas, anota solo una palabra por casilla, como dry o rainy.",
        "Las palabras de relieve (landforms) y clima (climate) que oirás son mountains (montañas), ocean (océano), desert (desierto), dry (seco), rainy (lluvioso), cold (frío) y hot (caluroso). East es este y west es oeste.",
        "Para el medio ambiente se usan instrucciones cortas: take your rubbish home (llévate tu basura) y keep your dog on a lead (lleva a tu perro con correa). Keep aquí significa mantener, y please las hace amables.",
    ],
    [("mountains", "montañas"), ("ocean", "océano"), ("dry / rainy", "seco / lluvioso"), ("east / west", "este / oeste"), ("wetland", "humedal"), ("rubbish", "basura"), ("frog", "rana")],
    [
        ("Llenar la tabla", ADULT + GEO + " ¿Qué escribirías en la casilla del norte?", ["Preparo north, center, south.", "Oigo The north is very dry.", "Anoto una sola palabra."], "dry"),
        ("Ubicar el relieve", ADULT + GEO + " ¿Qué hay al oeste de Chile?", ["Busco la palabra west.", "Oigo the Pacific Ocean is in the west."], "El océano Pacífico"),
    ],
    [("Intentar escribir la oración completa en cada casilla.", "Se quiere copiar todo y se pierde lo que sigue.", "Anota una palabra clave por casilla."), ("Confundir east con west.", "Son palabras cortas y parecidas.", "Marca en tu dibujo que east va hacia los Andes en Chile.")],
    [
        (ADULT + GEO + " ¿Cómo es la forma de Chile? a) largo y angosto b) redondo y pequeño", "a) largo y angosto", "Se oye long and narrow."),
        (ADULT + GEO + " ¿Dónde están los Andes? a) al este b) al oeste", "a) al este", "Dice The Andes Mountains are in the east."),
        (ADULT + WET + " ¿Qué animales se nombran? a) patos y ranas b) leones y monos", "a) patos y ranas", "Se oyen ducks y frogs."),
    ],
    [
        (ADULT + GEO + " ¿Cómo es el sur? a) lluvioso y frío b) seco y caluroso c) sin lluvia ni frío", "a) lluvioso y frío", "El texto dice rainy and cold."),
        (ADULT + GEO + " ¿Cómo son los inviernos del centro? a) lluviosos b) secos", "a) lluviosos", "Se oye rainy winters."),
        (ADULT + WET + " ¿Qué problema se menciona? a) hay personas que dejan botellas b) faltan plantas", "a) hay personas que dejan botellas", "Dice Some people leave bottles there."),
    ],
    [
        (ADULT + GEO + " Escribe en inglés la palabra del texto que significa angosto.", "narrow", "El texto dice long and narrow."),
        (ADULT + GEO + " ¿Qué tipo de veranos tiene el centro? Escribe la palabra en inglés.", "hot", "El texto dice hot summers."),
        (ADULT + WET + " ¿Qué pide el aviso sobre los perros? a) llevarlos con correa b) bañarlos en el agua", "a) llevarlos con correa", "Keep your dog on a lead."),
    ],
    [
        (ADULT + GEO + " Un viajero lleva paraguas para el invierno. ¿En qué zonas del texto tiene sentido? a) centro y sur b) solo el norte", "a) centro y sur", "El centro tiene inviernos lluviosos y el sur es lluvioso."),
        (ADULT + WET + " ¿Para qué se pide llevarse la basura? a) para cuidar el hogar de los animales b) para vender las botellas", "a) para cuidar el hogar de los animales", "El humedal es presentado como casa de patos y ranas."),
    ],
    [
        (ADULT + "«My trees need a lot of rain all year.» (need = necesitan, all year = todo el año). Según el texto sobre Chile, ¿qué zona les conviene más? Escribe en inglés north o south.", "south", "El sur es la zona rainy del texto sobre Chile."),
        (ADULT + WET + " ¿Cuáles son las dos peticiones? a) llevarse la basura y usar correa b) no entrar y no mirar", "a) llevarse la basura y usar correa", "Son take your rubbish home y keep your dog on a lead."),
    ],
    [(ADULT + "«This weekend: sunny in the mountains but very cold at night. Bring a jacket.» (jacket = chaqueta). Vas de paseo: ¿qué debes llevar?", "Una chaqueta", "El aviso dice Bring a jacket porque la noche es fría.")],
    [("¿Qué significa narrow?", "Angosto", "Describe algo de poco ancho."), ("¿Qué palabra en inglés significa oeste?", "west", "Es la dirección contraria a east."), ("¿Qué se anota en cada casilla de la tabla?", "Una palabra clave", "Permite seguir escuchando.")],
    task("Un adulto lee dos veces: «In my region there is a river and a green valley. Winters are cool and wet. Farmers grow grapes.» (valley = valle, wet = húmedo, grow = cultivan). Haz una ficha con tres filas: landforms, climate, plants, y completa con palabras en inglés.", "landforms: river, valley. climate: cool, wet. plants: grapes.", ["completa las tres filas", "usa palabras oídas", "no mezcla relieve con clima"], ["ficha completa", "lectura en voz alta"], ["escribir en español todas las casillas", "agregar datos no dichos"], "Reconoce las filas correctas y vuelve a escuchar buscando solo el clima si faltó."),
    "Dibuja el contorno largo de Chile y marca east, west, north y south mientras escuchas el texto otra vez.",
    "Describe en tres frases cortas el paisaje cercano a tu casa usando there is.",
)

# ---------------------------------------------------------------- clase 5: autonomía, cultura y tecnología
JAPAN = "«Hi! I'm Aiko and I live in Japan. At home we take off our shoes at the door. Yesterday I made a video call to my friend in Chile. We showed each other our lunch.» (take off = nos sacamos, door = puerta, video call = videollamada, each other = el uno al otro)"
SONG = "«Dibujo: niños plantan un árbol junto a una escuela. Song: Plant a tree, one, two, three, / water it, you and me. / Plant a tree, watch it grow, / green above and roots below.» (plant = plantar, grow = crecer, above = arriba, roots = raíces)"
FAIR = "«Last Saturday our town had a science fair. Students showed a small robot that picks up paper. The mayor said it was a great idea. Many families took photos.» (fair = feria, picks up = recoge, mayor = alcalde, took photos = sacaron fotos)"

lesson(
    5, MAT,
    "Aprenderé a responder por mi cuenta sobre cultura, tecnología, medio ambiente y hechos pasados. Sirve para comprobar que entiendo textos nuevos sin ayuda.",
    ["Sé usar dibujos, repeticiones y palabras clave.", "Sé ordenar hechos de un cuento."],
    [
        "Ahora usa solo tu plan. Antes: mira el tema y predice dos palabras. Durante: escucha una vez entera para saber de qué trata y una segunda vez para buscar datos. Después: revisa que cada respuesta tenga respaldo en lo oído.",
        "Muchos textos actuales hablan de tecnología (video call, robot, photos), de costumbres de otros países (customs) y del cuidado de la naturaleza. Los hechos pasados usan verbos como had, showed, said, took y made; yesterday (ayer) y last Saturday (el sábado pasado) lo confirman.",
        "Si una palabra se te escapa, no te detengas: sigue y usa lo que rodea. En una canción, la repetición de la primera línea te da tiempo para ubicarte y las palabras nuevas llegan después.",
    ],
    [("customs", "costumbres"), ("video call", "videollamada"), ("robot", "robot"), ("roots", "raíces"), ("yesterday / last Saturday", "ayer / el sábado pasado"), ("mayor", "alcalde o alcaldesa")],
    [
        ("Dato de cultura", ADULT + JAPAN + " ¿Qué costumbre cuenta Aiko?", ["Predigo: shoes, lunch o school.", "Oigo take off our shoes at the door."], "Se sacan los zapatos en la puerta"),
        ("Dato de un hecho pasado", ADULT + FAIR + " ¿Qué hacía el robot?", ["Escucho una vez: feria de ciencias.", "Segunda vez: robot that picks up paper."], "Recogía papel"),
    ],
    [("Rendirse al oír una palabra desconocida.", "Se cree que una palabra bloquea todo.", "Sigue escuchando y usa las frases vecinas."), ("Mezclar quién dijo cada cosa.", "Varios personajes aparecen seguidos.", "Anota el nombre junto a la acción.")],
    [
        (ADULT + JAPAN + " ¿En qué país vive Aiko? a) en Japón b) en Perú", "a) en Japón", "Dice I live in Japan."),
        (ADULT + SONG + " ¿Qué se planta en la canción? a) un árbol b) una flor", "a) un árbol", "Se repite Plant a tree."),
        (ADULT + FAIR + " ¿Cuándo fue la feria? a) el sábado pasado b) el próximo lunes", "a) el sábado pasado", "Se oye Last Saturday."),
    ],
    [
        (ADULT + JAPAN + " ¿Con quién hizo una videollamada? a) con una amistad de Chile b) con su profesor c) con su abuelo", "a) con una amistad de Chile", "Dice to my friend in Chile."),
        (ADULT + SONG + " ¿Qué hay que hacer con el árbol después de plantarlo? a) regarlo b) cortarlo", "a) regarlo", "La canción dice water it."),
        (ADULT + FAIR + " ¿Qué opinó el alcalde? a) que era una gran idea b) que el robot era ruidoso", "a) que era una gran idea", "Dice it was a great idea."),
    ],
    [
        (ADULT + SONG + " ¿Qué parte del árbol queda abajo? Escribe la palabra en inglés.", "roots", "El último verso dice roots below."),
        (ADULT + JAPAN + " ¿Qué se mostraron? a) su almuerzo b) sus tareas", "a) su almuerzo", "We showed each other our lunch."),
        (ADULT + FAIR + " ¿Qué hicieron muchas familias? a) sacaron fotos b) plantaron árboles", "a) sacaron fotos", "Many families took photos."),
    ],
    [
        (ADULT + FAIR + " ¿Quiénes presentaron el robot? a) los estudiantes b) el alcalde", "a) los estudiantes", "Se oye Students showed a small robot."),
        (ADULT + JAPAN + " ¿Qué palabra muestra que la llamada ya ocurrió? a) Yesterday b) friend", "a) Yesterday", "Yesterday significa ayer y acompaña a made."),
    ],
    [
        (ADULT + "«I use my tablet to read news, but I turn it off at dinner. Then we talk.» (news = noticias, turn it off = la apago, dinner = cena). ¿Cuándo apaga la tablet quien habla?", "En la cena", "Se oye turn it off at dinner."),
        (ADULT + SONG + " ¿Qué dos partes del árbol contrasta el último verso? a) lo verde arriba y las raíces abajo b) las flores delante y las hojas atrás", "a) lo verde arriba y las raíces abajo", "El verso final opone above y below."),
    ],
    [(ADULT + "«Radio news: on Friday, our school will collect old phones to recycle them.» (collect = juntará, old phones = teléfonos viejos). En casa preguntan qué se puede llevar el viernes. ¿Qué respondes?", "Teléfonos viejos", "La noticia dice collect old phones.")],
    [("¿Cuántas veces conviene escuchar y para qué?", "Dos: primero el tema y luego los datos", "Separa la idea general de los detalles."), ("¿A qué día se refiere yesterday?", "Ayer", "Marca un hecho pasado."), ("Al escuchar en inglés aparece una palabra desconocida. ¿Qué hago?", "Seguir y usar el contexto", "Las demás frases ayudan.")],
    task("Un adulto lee dos veces y tú no miras: «In Mexico, families often eat tortillas. Last week Pedro cooked beans with his dad. He felt proud.» (often = a menudo, cooked = cocinó, proud = orgulloso). Escribe tres datos que hayas oído y una palabra en inglés para cada uno.", "En México se comen tortillas (tortillas). Pedro cocinó porotos (beans). Se sintió orgulloso (proud).", ["tres datos correctos", "una palabra en inglés por dato", "trabaja sin mirar el guion"], ["hoja de datos", "nota del adulto"], ["inventar datos", "confundir quién cocinó"], "Comenta qué dato recuperaste bien y vuelve a escuchar una vez para el que faltó."),
    "Canta o recita con ritmo la canción del árbol marcando con palmas Plant a tree.",
    "Graba o di en voz alta un mensaje de tres frases sobre algo que hiciste el sábado pasado.",
)
