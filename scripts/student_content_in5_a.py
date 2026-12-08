"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 01 (información explícita en textos orales).

Las escuchas las lee un adulto en voz alta: el guion va en el enunciado y el estudiante lo tapa.
Textos originales con pista en español.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 01"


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


# ------------------------------------------------------------------ clase 1: tipo de texto y contexto
HOUSE = L("«Mum: Ben, where are your shoes? Ben: Under the bed, Mum. Mum: Put them on, please. It is time for school.» (shoes = zapatos, under = debajo de, put them on = póntelos)")
RAIN = L("«Drip, drop, on the top. Drip, drop, never stop. Drip, drop, grab your hat. Drip, drop, run, little cat.» (drip, drop = sonido de las gotas, grab = toma, hat = gorro)")
SCHOOL = L("«Our school has ten classrooms. It has a library and a small gym. Lunch is at one o'clock.» (library = biblioteca, gym = gimnasio, lunch = almuerzo)")
TURTLE = L("«Once there was a slow turtle named Pip. Pip wanted to visit her grandma. She walked and walked. At night, she arrived. Grandma gave her a big hug.» (once there was = había una vez, hug = abrazo)")

lesson(
    OA, 1,
    "Los guiones escritos en los ejercicios (los lee un adulto), una hoja para taparlos y lápiz.",
    "Aprenderé a reconocer si escucho un diálogo, una rima, un cuento o un texto que informa, y de qué trata. Así sé qué esperar antes de buscar datos.",
    ["Conozco palabras de la casa, la familia y la escuela.", "Sé distinguir en español un cuento de una conversación."],
    [
        "Antes de entender cada dato conviene saber qué clase de texto escuchas. En un diálogo (dialogue) dos o más personas hablan por turnos. Una rima (rhyme) repite sonidos al final de las líneas, como top y stop, y se escucha casi como un juego. Un cuento (story) tiene un personaje y cosas que le pasan; a veces empieza con Once there was, que significa «había una vez».",
        "Un texto expositivo (information text) explica o informa: dice cómo es algo con frases como Our school has o Lunch is at one o'clock. No tiene personaje con aventuras ni turnos de conversación.",
        "El contexto responde dónde y sobre qué se habla. Las palabras familiares ayudan: Mum, bed y shoes hacen pensar en la casa; classrooms y library, en la escuela. No necesitas traducir todo: escucha las palabras que ya conoces y las que se repiten. El gesto o el dibujo de quien lee también ayuda.",
    ],
    [("dialogue", "diálogo: personas que hablan por turnos"), ("rhyme", "rima: líneas que terminan con sonidos parecidos"), ("story", "cuento: un personaje y lo que le pasa"), ("information text", "texto que informa o explica"), ("home", "casa, hogar"), ("school", "escuela, colegio"), ("listen", "escuchar con atención")],
    [
        ("Reconocer un diálogo", HOUSE + "¿Qué tipo de texto es?", ["Oigo dos nombres: Mum y Ben.", "Hablan por turnos: Mum pregunta y Ben contesta.", "Por eso no es un cuento ni una rima."], "Es un diálogo entre Mum y Ben"),
        ("Descubrir el lugar", SCHOOL + "¿De qué lugar habla el texto y qué palabras lo muestran?", ["Escucho Our school.", "Oigo classrooms y library, que son partes de una escuela."], "De la escuela: lo muestran school, classrooms y library"),
    ],
    [
        ("Creer que todo texto con un animal es una rima.", "Los cuentos también tienen animales.", "Fíjate en si se repiten sonidos al final o si se cuenta lo que le pasa a un personaje."),
        ("Querer traducir palabra por palabra antes de responder.", "Mientras traduces una palabra, pierdes las siguientes.", "Escucha primero las palabras conocidas y decide de qué trata."),
    ],
    [
        (RAIN + "¿Qué escuchaste? a) una rima b) un diálogo c) un horario", "a) una rima", "Las líneas repiten sonidos como top y stop."),
        (TURTLE + "¿Qué escuchaste? a) un aviso b) un cuento c) una receta", "b) un cuento", "Hay un personaje, Pip, y se cuenta lo que le pasa."),
        (SCHOOL + "¿Qué escuchaste? a) un cuento b) una rima c) un texto que informa", "c) un texto que informa", "Dice cómo es la escuela y a qué hora se almuerza."),
    ],
    [
        (HOUSE + "¿Dónde están Mum y Ben? a) en una playa b) en la casa c) en una tienda", "b) en la casa", "Ben dice que los zapatos están debajo de la cama."),
        (HOUSE + "¿Quiénes hablan? a) dos profesoras b) un médico y un paciente c) una mamá y su hijo", "c) una mamá y su hijo", "Ben la llama Mum, que significa mamá."),
        (RAIN + "¿Con qué tiempo se relaciona el sonido drip, drop? a) con la lluvia b) con la nieve c) con el calor", "a) con la lluvia", "Drip, drop imita las gotas que caen."),
    ],
    [
        (TURTLE + "¿Para qué sirve principalmente un texto como este? a) para dar una orden b) para pedir un permiso c) para entretener con una historia", "c) para entretener con una historia", "Cuenta una pequeña aventura con un final feliz."),
        (HOUSE + "¿Para qué habla Mum al final? a) para que Ben se ponga los zapatos b) para que Ben se acueste c) para que Ben coma", "a) para que Ben se ponga los zapatos", "Dice Put them on, please, y se refiere a los zapatos."),
        (SCHOOL + "¿Qué dato entrega el texto? a) el nombre de la directora b) la hora del almuerzo c) el color del gimnasio", "b) la hora del almuerzo", "Se escucha Lunch is at one o'clock."),
    ],
    [
        (RAIN + "¿Qué pista muestra mejor que es una rima? a) hat y cat suenan parecido al final b) aparece un animal c) tiene la palabra your", "a) hat y cat suenan parecido al final", "La repetición de sonidos finales es propia de una rima."),
        (TURTLE + "Un compañero dice que es un diálogo. ¿Por qué se equivoca? a) porque aparece una abuela b) porque nadie habla por turnos c) porque el texto ocurre de noche", "b) porque nadie habla por turnos", "Una voz cuenta lo que pasa; no hay conversación."),
    ],
    [
        (L("«Girl: Is this your lunch box? Boy: No, it isn't. My lunch box is green. Girl: Oh, this one is red. It is Tom's.» (lunch box = caja de colación, this one = esta)") + "¿De qué hablan? a) de qué hay para cenar b) de pintar una caja c) de quién es una caja de colación", "c) de quién es una caja de colación", "Preguntan si es suya y deciden que es de Tom."),
        (L("«A frog has four legs. It lives near water. It eats insects.» (frog = rana, near = cerca de, insects = insectos)") + "¿Qué tipo de texto es y cómo lo sabes? a) es un cuento, porque hay una rana b) informa, porque describe cómo es un animal c) es un diálogo, porque hay tres frases", "b) informa, porque describe cómo es un animal", "Dice datos generales de las ranas, sin aventura ni turnos."),
    ],
    [(L("«Dad: Dinner is ready! Wash your hands, please. Lily: Coming, Dad!» (dinner = cena, ready = lista, wash = lava, coming = ya voy)") + "En tu casa, ¿en qué momento escucharías un diálogo así? a) al salir de vacaciones b) al terminar una prueba c) antes de comer", "c) antes de comer", "Dinner is ready avisa que la comida está servida.")],
    [
        (L("«Teacher: Open your books, please. Pupil: Which page? Teacher: Page six.» (pupil = alumno, page = página)") + "¿Dónde ocurre? a) en una sala de clases b) en una cocina c) en un bus", "a) en una sala de clases", "Hablan una profesora y un alumno sobre libros."),
        ("¿Cuál de estas palabras en inglés significa «cuento»? a) rhyme b) school c) story", "c) story", "Story es la historia con un personaje."),
        (L("«Star so bright, in the night, shining light, what a sight.» (bright = brillante, sight = vista)") + "¿Qué escuchaste? a) una rima b) un horario c) una conversación", "a) una rima", "Bright, night, light y sight terminan con el mismo sonido."),
    ],
    task("Un adulto lee dos veces este texto: «Anna: Grandpa, can I help you? Grandpa: Yes! Water the plants, please. Anna: Okay. Which plants? Grandpa: The tomatoes.» (water = riega, plants = plantas). Dibuja la escena y escribe debajo: el tipo de texto, quiénes hablan y una palabra que te dio la pista del lugar.",
         "Dibujo de una niña regando tomates junto a su abuelo. Es un diálogo. Hablan Anna y Grandpa. Palabra pista: plants.",
         ["Nombra correctamente el tipo de texto.", "Identifica a las dos personas que hablan.", "Anota una palabra del guion como pista."],
         "El dibujo con las tres anotaciones.",
         ["Decir que es un cuento porque hay un abuelo.", "Anotar una palabra que no se escuchó."],
         "Si el tipo no coincide, vuelve a escuchar y cuenta cuántas voces se turnan."),
    "Un adulto lee una frase de la casa o de la escuela y tú muestras con un gesto de qué lugar se trata.",
    "Escucha a una persona de tu casa contar algo en español y di en inglés si fue story o dialogue.",
)

# ------------------------------------------------------------------ clase 2: palabras y pistas (ropa y clima)
SAM = L("«Today it is cold and windy. Sam is wearing a blue jacket, brown boots and a red scarf. He is not wearing gloves.» (windy = ventoso, is wearing = lleva puesto, jacket = chaqueta, scarf = bufanda, gloves = guantes)")
MIA = L("«It is hot and sunny. Mia puts on her yellow T-shirt and white shorts. Then she takes her green cap.» (T-shirt = polera, shorts = pantalones cortos, cap = jockey)")
SHOP = L("«Woman: Can I help you? Girl: Yes, I need a raincoat. It is rainy in my town. Woman: We have a purple raincoat. Girl: Great, I love purple!» (raincoat = impermeable, town = pueblo)")

lesson(
    OA, 2,
    "Los guiones de los ejercicios (los lee un adulto), lápices de colores y una hoja.",
    "Aprenderé a pescar palabras y grupos de palabras sobre la ropa y el clima para responder datos que se dicen claramente.",
    ["Conozco algunos colores en inglés.", "Sé que no necesito entender todo para encontrar un dato."],
    [
        "La información explícita es la que el texto dice directamente. Para encontrarla escucha trozos de lenguaje (chunks), es decir, grupos de palabras que van juntas, como it is cold, a blue jacket o is wearing. Si oyes el grupo completo, entiendes más rápido que palabra por palabra.",
        "Para el clima, la pista suele venir después de it is: sunny (soleado), rainy (lluvioso), windy (ventoso), cold (frío), hot (caluroso). Para la ropa, después de is wearing, puts on o I need: jacket, boots, raincoat. En inglés el color va antes de la prenda: a red scarf es una bufanda roja.",
        "Ten cuidado con la palabra not, que niega: He is not wearing gloves quiere decir que no lleva guantes. Oír la palabra gloves no basta; hay que escuchar lo que se dice de ella. Escucha dos veces: la primera para el clima y la segunda para las prendas y sus colores.",
    ],
    [("sunny", "soleado"), ("rainy", "lluvioso"), ("windy", "ventoso"), ("jacket", "chaqueta"), ("scarf", "bufanda"), ("raincoat", "impermeable"), ("not", "no (niega)")],
    [
        ("Unir color y prenda", SAM + "¿De qué color es la chaqueta de Sam?", ["Busco el grupo de palabras con jacket.", "Oigo a blue jacket: el color está justo antes."], "Azul (blue)"),
        ("Cuidado con not", SAM + "¿Lleva guantes Sam?", ["Escucho la palabra gloves.", "Antes se dice He is not wearing, que niega."], "No, no lleva guantes"),
    ],
    [
        ("Responder con la primera prenda que se oye.", "Se deja de escuchar cuando aparece una palabra conocida.", "Escucha la frase completa y comprueba de qué prenda pregunta la actividad."),
        ("Pensar que a red scarf es una prenda llamada red.", "Se espera el orden del español, con el color al final.", "Recuerda que en inglés el color va antes del nombre."),
    ],
    [
        (SAM + "¿Cómo está el clima? a) caluroso y soleado b) frío y ventoso c) lluvioso", "b) frío y ventoso", "Se dice cold and windy al comienzo."),
        (MIA + "¿De qué color es la polera de Mia? a) amarilla b) blanca c) verde", "a) amarilla", "El grupo de palabras es yellow T-shirt."),
        (SHOP + "¿Qué prenda necesita la niña? a) una bufanda b) un impermeable c) unas botas", "b) un impermeable", "Ella dice I need a raincoat."),
    ],
    [
        (MIA + "¿Qué toma Mia al final? a) una chaqueta verde b) un jockey blanco c) un jockey verde", "c) un jockey verde", "Se escucha she takes her green cap."),
        (SAM + "¿Cómo son las botas de Sam? a) de color rojo b) de color café c) de color azul", "b) de color café", "Se dice brown boots."),
        (SHOP + "¿Por qué necesita esa prenda? a) porque hace mucho calor b) porque va a nadar c) porque llueve en su pueblo", "c) porque llueve en su pueblo", "Explica It is rainy in my town."),
    ],
    [
        (L("«I am wearing black trousers and a grey sweater. My socks are orange.» (trousers = pantalones, sweater = chaleco, socks = calcetines)") + "¿Qué prenda es de color naranjo? a) los calcetines b) los pantalones c) el chaleco", "a) los calcetines", "La última frase dice socks are orange."),
        (L("«On Monday it is rainy. On Tuesday it is sunny. On Wednesday it is windy.» (Monday = lunes, Tuesday = martes, Wednesday = miércoles)") + "¿Qué día conviene usar paraguas? a) el martes b) el miércoles c) el lunes", "c) el lunes", "El lunes es el único día anunciado como lluvioso."),
        (L("«Leo has two caps. One cap is black and one cap is pink. Today he is wearing the pink one.» (the pink one = el rosado)") + "¿De qué color es el jockey que usa hoy Leo? a) rosado b) negro c) gris", "a) rosado", "Se escucha he is wearing the pink one."),
    ],
    [
        (MIA + "¿Qué grupo de palabras explica mejor por qué usa pantalones cortos? a) her green cap b) hot and sunny c) puts on", "b) hot and sunny", "El calor es la razón para vestir ropa liviana."),
        (SAM + "Una niña dibuja a Sam con guantes rojos. ¿Qué parte no escuchó bien? a) que Sam no lleva guantes b) que la chaqueta es azul c) que hace frío", "a) que Sam no lleva guantes", "La palabra not niega los guantes; lo rojo es la bufanda."),
    ],
    [
        (L("«It is snowy in the mountains. Paula is not wearing sandals. She is wearing thick socks and big boots.» (snowy = con nieve, thick = gruesos, sandals = sandalias)") + "¿Qué NO lleva Paula? a) botas b) sandalias c) calcetines", "b) sandalias", "La negación not acompaña solo a sandals."),
        (L("«Nico: Is it cold today? Ana: No, it isn't. It is warm, so I don't need my coat.» (warm = templado, coat = abrigo)") + "¿Qué decide Ana? a) usar abrigo porque hace frío b) comprar un abrigo nuevo c) no usar abrigo porque está templado", "c) no usar abrigo porque está templado", "Responde que no hace frío y que no necesita su abrigo."),
    ],
    [(L("«Mum: It is rainy. Take your boots, not your sneakers.» (take = lleva, sneakers = zapatillas)") + "Vas a salir. ¿Qué calzado preparas? a) las zapatillas b) las botas c) las sandalias", "b) las botas", "Pide boots y descarta las zapatillas con not.")],
    [
        (L("«My sister is wearing a white dress.» (dress = vestido)") + "¿Qué lleva la hermana? a) una falda blanca b) un vestido negro c) un vestido blanco", "c) un vestido blanco", "El grupo de palabras es a white dress."),
        ("¿Qué palabra en inglés significa «ventoso»? a) windy b) sunny c) rainy", "a) windy", "Wind es viento, y windy describe un día con viento."),
        (L("«Dan is not wearing a hat.» (hat = sombrero)") + "¿Qué se informa? a) Dan lleva un sombrero b) Dan perdió dos sombreros c) Dan no lleva sombrero", "c) Dan no lleva sombrero", "La palabra not convierte la frase en negativa."),
    ],
    task("Un adulto lee dos veces: «It is cool and cloudy. Eli is wearing green trousers, a white shirt and black shoes. He is not wearing a cap.» (cool = fresco, cloudy = nublado, shirt = camisa). Dibuja y pinta a Eli y escribe el clima en inglés.",
         "Dibujo de Eli con pantalones verdes, camisa blanca, zapatos negros y sin jockey; arriba nubes y la frase It is cool and cloudy.",
         ["Pinta las tres prendas con el color escuchado.", "No dibuja jockey.", "Escribe el clima con dos palabras en inglés."],
         "El dibujo pintado y rotulado.",
         ["Cambiar los colores entre prendas.", "Dibujar el jockey porque se oyó la palabra cap."],
         "Escuchen otra vez y señalen cada prenda cuando se nombre."),
    "Un adulto dice una prenda con color, como a red sock, y tú señalas algo parecido en tu casa.",
    "Describe en voz alta lo que llevas hoy usando I am wearing y dos colores.",
)

# ------------------------------------------------------------------ clase 3: estrategia (alimentación)
BREAK = L("«For breakfast, Rosa eats bread with avocado and a banana. She drinks milk. She does not drink soda.» (breakfast = desayuno, bread = pan, avocado = palta, soda = bebida)")
PLATE = L("«A healthy plate has many colours. Vegetables, vegetables, eat your vegetables! Add some rice or potatoes. Add some fish, beans or chicken. Drink water.» (healthy = saludable, add = agrega, beans = porotos)")
MARKET = L("«Man: Good morning. What do you want? Boy: Six apples and two tomatoes, please. Man: Anything else? Boy: Yes, one big lettuce.» (anything else = algo más, lettuce = lechuga)")

lesson(
    OA, 3,
    "Los guiones de los ejercicios (los lee un adulto), una hoja para anotar con dibujos y lápiz.",
    "Aprenderé una estrategia para escuchar: leer la pregunta antes, esperar la palabra clave y comprobar. La uso con textos sobre una alimentación equilibrada.",
    ["Conozco algunos nombres de alimentos en inglés.", "En Ciencias aprendí que conviene comer de forma variada."],
    [
        "Una estrategia es un plan para entender mejor. La nuestra tiene tres pasos. Primero, antes de escuchar, lee la pregunta y piensa qué tipo de respuesta necesitas: ¿una comida, una cantidad o una bebida? Segundo, mientras escuchas, espera las palabras clave y marca con un dibujo o un número. Tercero, en la segunda lectura, comprueba.",
        "Las palabras que se repiten suelen ser las más importantes. Si alguien dice vegetables tres veces, el texto quiere destacar las verduras. Los gestos también ayudan: quien lee puede señalar la boca al decir eat o hacer como que toma un vaso al decir drink.",
        "Para las cantidades, escucha el número antes del alimento: six apples son seis manzanas. En plural, muchas palabras terminan en s: tomato, tomatoes. Una alimentación variada incluye verduras, frutas, cereales o papas, alimentos como pescado y porotos, y agua.",
    ],
    [("breakfast", "desayuno"), ("vegetables", "verduras"), ("healthy", "saludable"), ("beans", "porotos"), ("water", "agua"), ("eat", "comer"), ("drink", "beber, tomar"), ("keyword", "palabra clave")],
    [
        ("Anticipar el tipo de respuesta", MARKET + "Pregunta: How many apples does the boy want?", ["Antes de escuchar veo How many: necesito un número.", "Espero la palabra apples.", "Oigo six apples."], "Six (seis)"),
        ("Seguir la palabra que se repite", PLATE + "¿Qué grupo de alimentos destaca más el texto?", ["Escucho todo una vez sin traducir.", "Noto que vegetables se repite tres veces."], "Las verduras (vegetables)"),
    ],
    [
        ("Escuchar sin haber leído la pregunta.", "Todo parece igual de importante y se olvidan los datos.", "Lee primero la pregunta y decide si buscas comida, número o bebida."),
        ("Anotar frases completas mientras se escucha.", "Escribir mucho impide seguir oyendo.", "Haz un dibujo pequeño o un número y completa después."),
    ],
    [
        (BREAK + "What does Rosa drink? (¿Qué toma Rosa?) a) milk b) soda c) juice", "a) milk", "Dice She drinks milk."),
        (MARKET + "How many tomatoes does the boy want? (¿Cuántos tomates?) a) six b) two c) one", "b) two", "El grupo de palabras es two tomatoes."),
        (PLATE + "Según el texto, ¿qué se debe tomar? a) agua b) bebida gaseosa c) café", "a) agua", "La última frase dice Drink water."),
    ],
    [
        ("Vas a escuchar un texto y la pregunta es «How many eggs?». ¿Qué debes esperar oír? a) un color b) un número c) un lugar", "b) un número", "How many pregunta por la cantidad."),
        ("La pregunta es «What does he drink?». ¿Qué palabra del guion conviene atrapar? a) una prenda b) un animal c) una bebida", "c) una bebida", "Drink se refiere a lo que se toma."),
        (BREAK + "¿Qué come Rosa además de pan con palta? a) una manzana b) un plátano c) un huevo", "b) un plátano", "Se nombra a banana."),
    ],
    [
        (L("«Max eats soup for lunch. Soup with carrots, soup with pumpkin. He loves hot soup.» (soup = sopa, carrots = zanahorias, pumpkin = zapallo)") + "¿Qué palabra se repite más? a) carrots b) hot c) soup", "c) soup", "Soup se oye cuatro veces y marca el tema."),
        (MARKET + "¿Qué compra el niño cuando le preguntan Anything else? a) una lechuga grande b) seis manzanas c) un pan grande", "a) una lechuga grande", "Responde one big lettuce."),
        (L("«On the table there are three oranges, four eggs and one fish.» (table = mesa, eggs = huevos)") + "¿De qué hay cuatro unidades? a) naranjas b) pescados c) huevos", "c) huevos", "El número four va antes de eggs."),
    ],
    [
        (BREAK + "¿Por qué sería un error anotar soda como bebida de Rosa? a) porque se dice does not drink soda b) porque soda no se menciona c) porque Rosa toma jugo", "a) porque se dice does not drink soda", "La palabra existe en el texto, pero va negada."),
        (PLATE + "¿Qué plato sigue mejor lo escuchado? a) pastel, dulces y bebida b) ensalada, arroz, porotos y agua c) solo papas fritas", "b) ensalada, arroz, porotos y agua", "Reúne verduras, arroz, porotos y agua."),
    ],
    [
        (L("«Tina has an apple, then a yogurt. Her brother has a pear, then bread.» (then = después, pear = pera)") + "¿Qué come el hermano después de la pera? a) pan b) yogur c) manzana", "a) pan", "Hay que seguir la segunda frase, que habla del hermano."),
        (L("«I like grapes, but today I am eating a kiwi.» (grapes = uvas, but = pero, am eating = estoy comiendo)") + "¿Qué fruta come hoy? a) uvas b) un kiwi c) un melón", "b) un kiwi", "Después de but today viene lo que come ahora."),
    ],
    [(L("«Cook: Today the school lunch is lentils with salad, and fruit for dessert.» (cook = cocinera, lentils = lentejas, dessert = postre)") + "Quieres saber el postre. ¿Qué respondes? a) lentejas b) ensalada c) fruta", "c) fruta", "Se dice fruit for dessert.")],
    [
        ("¿Cuál es el primer paso de la estrategia? a) traducir cada palabra b) leer la pregunta antes de escuchar c) escribir todo el guion", "b) leer la pregunta antes de escuchar", "Saber qué buscas guía la atención."),
        (L("«Please buy five lemons.» (buy = compra, lemons = limones)") + "¿Cuántos limones se piden? a) cuatro b) nueve c) cinco", "c) cinco", "Five significa cinco."),
        ("¿Qué significa «beans»? a) porotos b) betarragas c) panes", "a) porotos", "Beans son porotos, un alimento del plato variado."),
    ],
    task("Antes de escuchar, lee las preguntas: 1) ¿Qué come? 2) ¿Qué toma? 3) ¿Cuántas frutillas? Luego un adulto lee dos veces: «For my snack, I eat a cheese sandwich and eight strawberries. I drink water.» (snack = colación, strawberries = frutillas). Responde con dibujos y números y explica qué paso de la estrategia te ayudó.",
         "1) dibujo de un sándwich de queso y frutillas; 2) un vaso de agua; 3) 8. Me ayudó leer antes la pregunta de cantidad.",
         ["Responde las tres preguntas con datos del guion.", "Usa dibujos o números como apunte.", "Nombra un paso de la estrategia."],
         "La hoja de apuntes con su comentario.",
         ["Anotar jugo porque suele acompañar la colación.", "Responder la cantidad sin escuchar el número."],
         "Comparen el apunte con el guion después de la segunda escucha."),
    "Un adulto nombra cantidades con alimentos y tú muestras el número con los dedos.",
    "Arma en voz alta un plato variado diciendo cuatro alimentos en inglés.",
)

# ------------------------------------------------------------------ clase 4: con apoyo (lugares y clima de Chile)
NORTH = L("«I live in Arica, in the north of Chile. It is near the sea. It is usually mild and dry. There are beaches and tall palm trees.» (usually = normalmente, mild = templado, dry = seco, palm trees = palmeras)")
SOUTH = L("«I live in Punta Arenas, in the south of Chile. It is often cold and very windy. People wear warm jackets.» (often = a menudo, warm = abrigado)")
VALPO = L("«Boy: Where are you? Girl: I am in Valparaíso. There are many hills and colourful houses. I can see the port. Boy: Is it raining? Girl: No, it is foggy.» (hills = cerros, port = puerto, foggy = con neblina)")

lesson(
    OA, 4,
    "Los guiones de los ejercicios (los lee un adulto), una hoja para dibujar una tabla de apoyo y lápiz.",
    "Aprenderé a usar una tabla y dibujos como apoyo para entender descripciones de lugares y climas de Chile.",
    ["En Geografía vi que Chile tiene zonas con climas distintos.", "Sé describir el clima con palabras como cold y rainy."],
    [
        "Cuando un texto describe un lugar, entrega datos que puedes ordenar. Dibuja una tabla de tres columnas antes de escuchar: Place (lugar), Weather (clima) y Things (cosas que hay). Mientras escuchas, pones una palabra o un dibujo en cada columna. Ese apoyo evita que tengas que recordarlo todo de memoria.",
        "Las descripciones usan frases que se repiten. I live in anuncia el lugar. It is anuncia cómo es el clima o la ubicación: near the sea significa cerca del mar. There is se usa para una cosa y there are para varias: there are beaches quiere decir que hay playas.",
        "North es norte y south es sur. Palabras como usually (normalmente) y often (a menudo) muestran que algo pasa muchas veces, no todos los días. Si quien lee señala hacia arriba en un mapa al decir north y hacia abajo al decir south, ese gesto confirma lo que oyes.",
    ],
    [("north", "norte"), ("south", "sur"), ("near the sea", "cerca del mar"), ("hill", "cerro"), ("dry", "seco"), ("foggy", "con neblina"), ("there are", "hay (varias cosas)")],
    [
        ("Completar la tabla", SOUTH + "Completa Place y Weather.", ["Escucho I live in y anoto Punta Arenas en Place.", "Escucho It is often cold and very windy.", "Anoto cold, windy en Weather."], "Place: Punta Arenas. Weather: cold, windy"),
        ("Distinguir cosas y clima", NORTH + "¿Qué va en la columna Things?", ["Escucho There are, que anuncia lo que hay.", "Oigo beaches y palm trees."], "Playas y palmeras"),
    ],
    [
        ("Poner el nombre de la ciudad en la columna del clima.", "Se anota en orden de llegada sin mirar el título de cada columna.", "Antes de escribir pregúntate si la palabra es un lugar, un clima o una cosa."),
        ("Suponer que en el sur siempre llueve porque lo has oído antes.", "Se responde con lo que uno cree y no con lo escuchado.", "Anota solo el clima que dice el guion."),
    ],
    [
        (NORTH + "¿En qué parte de Chile vive? a) en el sur b) en una isla c) en el norte", "c) en el norte", "Se dice in the north of Chile."),
        (SOUTH + "¿Qué ropa usa la gente? a) chaquetas abrigadas b) trajes de baño c) pantalones cortos", "a) chaquetas abrigadas", "El texto dice People wear warm jackets."),
        (VALPO + "¿En qué ciudad está la niña? a) Arica b) Valparaíso c) Punta Arenas", "b) Valparaíso", "Ella dice I am in Valparaíso."),
    ],
    [
        (NORTH + "¿Cómo es normalmente el clima allí? a) templado y seco b) frío y lluvioso c) nevado y ventoso", "a) templado y seco", "Se escucha usually mild and dry."),
        (VALPO + "¿Cómo está el tiempo en este momento? a) con lluvia b) con neblina c) con nieve", "b) con neblina", "Responde que no llueve y que está foggy."),
        (VALPO + "¿Qué puede ver la niña? a) un volcán b) un desierto c) el puerto", "c) el puerto", "Ella dice I can see the port."),
    ],
    [
        (L("«In my town there is a big lake and there are two small islands.» (lake = lago, islands = islas)") + "Para la columna Things, ¿qué anotas? a) dos lagos y una isla b) un lago y dos islas c) un río y dos puentes", "b) un lago y dos islas", "There is anuncia un lago y there are, dos islas."),
        (L("«It is sunny in the morning, but it is cloudy in the afternoon.» (morning = mañana, afternoon = tarde)") + "En una tabla por momento del día, ¿qué va en la tarde? a) soleado b) lluvioso c) nublado", "c) nublado", "Después de but se informa cloudy para la tarde."),
        (L("«My village is in the mountains. There is snow in winter.» (village = aldea, winter = invierno)") + "¿Cuándo hay nieve allí? a) en invierno b) en verano c) todo el año", "a) en invierno", "Se dice snow in winter."),
    ],
    [
        (NORTH + SOUTH + "¿Qué diferencia se escucha entre ambos lugares? a) uno está en Chile y el otro no b) los dos son muy ventosos c) uno es templado y el otro frío", "c) uno es templado y el otro frío", "Se oye mild en el primero y cold en el segundo."),
        (VALPO + "¿Qué apoyo ayudaría más a recordar hills y houses? a) dibujar cerros con casas de colores b) copiar el nombre del niño c) contar las palabras del guion", "a) dibujar cerros con casas de colores", "El dibujo representa lo que se describe."),
    ],
    [
        (L("«Girl A: I live near a river. Girl B: I live near the sea. Girl C: I live near a forest.» (river = río, forest = bosque)") + "¿Quién vive cerca de un bosque? a) la niña A b) la niña C c) la niña B", "b) la niña C", "La tercera voz dice near a forest."),
        (L("«It is a place with very little rain. There is a lot of sand. It is hot at noon and cold at night.» (little rain = poca lluvia, sand = arena, noon = mediodía)") + "¿Qué lugar se describe? a) un desierto b) un bosque lluvioso c) un glaciar", "a) un desierto", "Poca lluvia y mucha arena son rasgos de un desierto."),
    ],
    [(L("«Aunt: Our trip is to the south. It is often rainy there, so pack your raincoat.» (aunt = tía, pack = guarda en la maleta)") + "¿Qué pones en tu maleta según la tía? a) el traje de baño b) el impermeable c) las sandalias", "b) el impermeable", "Pide pack your raincoat porque suele llover.")],
    [
        ("¿Qué significa «There are beaches»? a) no hay playas b) voy a la playa c) hay playas", "c) hay playas", "There are presenta varias cosas que existen."),
        (L("«The park is in the north of the city.» (park = parque, city = ciudad)") + "¿Dónde está el parque? a) en el sur b) en el norte c) en el centro", "b) en el norte", "La palabra north significa norte."),
        ("¿En qué columna anotas la palabra windy? a) Place b) Things c) Weather", "c) Weather", "Windy describe el clima."),
    ],
    task("Dibuja una tabla con Place, Weather y Things. Un adulto lee dos veces: «I live in a village in the centre of Chile. It is warm and sunny in summer. There are vineyards and there is an old church.» (village = aldea, vineyards = viñas, church = iglesia, summer = verano). Completa la tabla y haz un dibujo.",
         "Place: village, centre of Chile. Weather: warm, sunny (summer). Things: vineyards, old church. Dibujo de viñas y una iglesia.",
         ["Cada columna tiene al menos un dato del guion.", "No mezcla clima con cosas.", "El dibujo coincide con lo escuchado."],
         "La tabla completa y el dibujo.",
         ["Agregar playa o nieve que no se mencionan.", "Olvidar que el clima es de verano."],
         "Si falta una columna, escuchen solo la frase que la contiene."),
    "Señala en un dibujo de tu pieza dónde está algo cuando oigas there is.",
    "Describe oralmente tu barrio con una frase de lugar, una de clima y una con there are.",
)

# ------------------------------------------------------------------ clase 5: independiente (cultura, ambiente, tecnología, cuento y canto)
JAPAN = L("«Hello, I am Yuki from Japan. In my house we take off our shoes at the door. I eat rice with chopsticks. I love it.» (take off = nos sacamos, chopsticks = palillos)")
RECYCLE = L("«At our school we have three bins. The blue bin is for paper. The yellow bin is for plastic. The green bin is for glass. Please help the planet.» (bin = basurero, paper = papel, glass = vidrio)")
PHONE = L("«Grandma: How do you talk to your cousin? Joe: I send him messages and we have video calls on Sundays. Grandma: Do you play online? Joe: Only for one hour.» (cousin = primo, video calls = videollamadas)")
ROBOT = L("«Bip is a little robot. Bip can count, Bip can sing, but Bip cannot jump. One day, a bird says: Try with me! Bip tries and tries. Now Bip can jump.» (count = contar, jump = saltar, try = intentar)")

lesson(
    OA, 5,
    "Los guiones de los ejercicios (los lee un adulto) y una hoja para tus apuntes.",
    "Escucharé con autonomía textos sobre otras culturas, el cuidado del ambiente, la tecnología y un cuento, aplicando lo aprendido en las clases anteriores.",
    ["Puedo reconocer el tipo de texto y las palabras clave.", "Sé anotar con dibujos o una tabla mientras escucho."],
    [
        "Ahora tú eliges la estrategia. Antes de escuchar, mira la pregunta y decide qué dato buscas: una persona, un objeto, un color, un día o una acción. Durante la primera escucha piensa en el tema; en la segunda, atrapa el dato exacto. Si no entiendes una palabra, sigue escuchando: casi siempre lo importante se repite o se explica.",
        "Los temas de hoy van más lejos. Un texto puede contar costumbres de otro país con In my house we. Puede dar reglas para cuidar el planeta con The blue bin is for, que significa «el basurero azul es para». Puede hablar de tecnología con messages, video calls y online.",
        "En una canción (song), como en una rima, hay frases que se repiten con ritmo, y esa repetición muestra el mensaje. En un cuento aparecen can (puede) y cannot (no puede). Son parecidas, así que escucha con atención el final de la palabra. La repetición, como tries and tries, indica que algo se hace muchas veces. Responde solo con lo que se dijo, aunque tú sepas más del tema.",
    ],
    [("culture", "cultura, costumbres"), ("planet", "planeta"), ("bin", "basurero"), ("message", "mensaje"), ("video call", "videollamada"), ("online", "en línea, por internet"), ("can / cannot", "puede / no puede")],
    [
        ("Buscar un color asociado a una regla", RECYCLE + "¿Dónde va una botella de plástico?", ["Busco la palabra plastic.", "La frase completa es The yellow bin is for plastic."], "En el basurero amarillo"),
        ("Seguir un cambio en un cuento", ROBOT + "¿Qué puede hacer Bip al final que antes no podía?", ["Al principio oigo cannot jump.", "Al final oigo Now Bip can jump."], "Saltar (jump)"),
    ],
    [
        ("Confundir can con cannot.", "Las dos empiezan igual y se parecen mucho.", "Escucha si después de can se oye not; la palabra but también puede avisar una dificultad."),
        ("Responder con una costumbre que conoces y no se dijo.", "El conocimiento propio reemplaza a lo escuchado.", "Señala la frase del texto que apoya tu respuesta."),
    ],
    [
        (JAPAN + "¿De qué país es Yuki? a) Japón b) China c) Perú", "a) Japón", "Dice I am Yuki from Japan."),
        (RECYCLE + "¿Qué va en el basurero verde? a) papel b) plástico c) vidrio", "c) vidrio", "La frase es green bin is for glass."),
        (PHONE + "¿Qué día hace videollamadas Joe? a) los domingos b) los sábados c) los lunes", "a) los domingos", "Se escucha on Sundays."),
    ],
    [
        (JAPAN + "¿Qué hacen en su casa al llegar a la puerta? a) comen arroz b) se sacan los zapatos c) se ponen un gorro", "b) se sacan los zapatos", "Dice we take off our shoes at the door."),
        (PHONE + "¿Con quién habla Joe por mensajes? a) con su primo b) con su abuela c) con su profesor", "a) con su primo", "La pregunta es por your cousin y Joe responde con him."),
        (ROBOT + "¿Quién anima a Bip? a) un niño b) un pájaro c) otro robot", "b) un pájaro", "El texto dice a bird says: Try with me."),
    ],
    [
        (RECYCLE + "Tienes un cuaderno viejo sin nada de plástico. ¿Qué basurero usas? a) el amarillo b) el verde c) el azul", "c) el azul", "El cuaderno es de papel y va en el azul."),
        (L("«In Mexico, my family makes tortillas. My dad makes them and I put cheese on top.» (makes = hace, on top = encima)") + "¿Qué pone el niño encima? a) palta b) queso c) tomate", "b) queso", "Dice I put cheese on top."),
        (L("«I use a tablet to read stories. I do not use it at dinner.» (use = uso, at dinner = en la cena)") + "¿Cuándo no usa la tableta? a) al leer cuentos b) nunca la usa c) en la cena", "c) en la cena", "La negación se refiere a la hora de la cena."),
    ],
    [
        (PHONE + "¿Qué respuesta de Joe muestra que pone un límite? a) Only for one hour b) I send him messages c) on Sundays", "a) Only for one hour", "Only significa solamente y limita el tiempo de juego."),
        (ROBOT + "¿Qué muestra la repetición tries and tries? a) que Bip se rinde pronto b) que hay dos robots c) que Bip insiste muchas veces", "c) que Bip insiste muchas veces", "Repetir el verbo indica esfuerzo continuado."),
    ],
    [
        (L("(Canción corta original; el adulto puede cantarla o decirla con ritmo) «Save the water, drip, drop, drip. Close the tap, tap, tap, tap. Save the water every day.» (tap = llave del agua, close = cierra, save = ahorra)") + "¿Cuál es el mensaje principal? a) ahorrar agua b) comprar un cepillo c) lavar la ropa", "a) ahorrar agua", "Save the water se repite y resume el consejo."),
        (L("«Kofi lives in Ghana. He plays the drums and he plays football, but he does not play the guitar.» (drums = tambores)") + "¿Qué instrumento toca Kofi? a) la guitarra b) los tambores c) el piano", "b) los tambores", "Football es un deporte y la guitarra aparece negada."),
    ],
    [(L("«Radio: This Saturday, families can clean the river. Bring gloves and a big bag.» (clean = limpiar, bag = bolsa)") + "Tu familia quiere ir. ¿Qué llevan? a) guantes y una bolsa grande b) un balde y una pala c) comida y un mantel", "a) guantes y una bolsa grande", "El aviso pide gloves and a big bag.")],
    [
        ("¿Qué significa «cannot»? a) puede b) no puede c) quiere", "b) no puede", "Es la forma negativa de can."),
        (L("«Send me a message after school.» (after = después de)") + "¿Qué se pide? a) una llamada antes de clases b) una carta el fin de semana c) un mensaje después de clases", "c) un mensaje después de clases", "Message es mensaje y after school, después de clases."),
        (L("«In winter, my cousin in Canada plays in the snow.» (winter = invierno)") + "¿Dónde juega en la nieve el primo? a) en Japón b) en Canadá c) en Ghana", "b) en Canadá", "Se nombra my cousin in Canada."),
    ],
    task("Sin ayuda, escucha dos veces: «Hi, I am Sofia. I live in Italy. I walk to school to help the planet. After school, I call my grandpa on the computer. We read a story together.» (walk = camino, together = juntos). Decide cómo anotar y responde: de dónde es, cómo cuida el planeta, qué tecnología usa y para qué.",
         "Apunte con cuatro dibujos: Italia; una niña caminando; un computador; un abuelo y un libro. Es de Italia, camina para cuidar el planeta y usa el computador para llamar a su abuelo y leer un cuento.",
         ["Responde los cuatro datos con lo escuchado.", "Usa un apunte propio (dibujo o tabla).", "No agrega datos inventados."],
         "Los apuntes y las cuatro respuestas, dichas o escritas.",
         ["Decir que va en bicicleta cuando el guion dice walk.", "Cambiar al abuelo por la abuela."],
         "Marquen qué dato salió en la primera escucha y cuál en la segunda."),
    "Vuelve a escuchar un guion de la clase y levanta la mano al oír la palabra clave.",
    "Cuenta una costumbre de tu casa empezando con In my house we.",
)
