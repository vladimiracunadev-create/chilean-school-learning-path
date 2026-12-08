"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 08 (reaccionar a los textos leídos).

Preferencias y conexiones con la experiencia, en forma oral, escrita o con dibujos. Textos originales con pista en español.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 08"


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


# ------------------------------------------------------------------ clase 1: preferencias
ROBOT = "Cuento: «Beto the robot wants to cook. He makes a soup with socks! Everybody laughs. Then Grandma teaches him to use potatoes and carrots.» (cook = cocinar, teaches = enseña)"
WHALE = "Texto: «The blue whale is the biggest animal on Earth. It lives in the ocean. It eats very small animals called krill.» (whale = ballena, Earth = la Tierra, krill = kril, animalitos parecidos a camarones)"
NICO = "Opinión de Nico: «I like the robot story. My favourite part is the sock soup because it is funny. I don't like the end.» (favourite = favorito, funny = divertido)"

lesson(
    1,
    "El cuento, el texto informativo y la opinión escritos en los ejercicios; hoja y lápices de colores.",
    "Aprenderé a decir qué me gusta y qué no me gusta de un texto, y a reconocer las preferencias de otras personas.",
    ["Sé entender cuentos cortos con ayuda.", "Conozco I like."],
    [
        "Reaccionar a un texto es decir qué piensas o sientes después de leerlo. Para expresar gustos usa I like (me gusta) y I don't like (no me gusta). Para elegir lo que más te gusta: My favourite part is… (mi parte favorita es) o My favourite character is… (mi personaje favorito es).",
        "Una preferencia (preference) se entiende mejor con una razón. Agrega because (porque) y una idea corta: because it is funny (divertido), interesting (interesante), exciting (emocionante) o sad (triste).",
        "No hay un gusto correcto: dos personas pueden pensar distinto sobre el mismo texto. Lo que sí se puede revisar es que lo que nombras esté en el texto y que la frase en inglés esté bien armada: I like the whale, no I like whale the.",
    ],
    [("I like", "me gusta"), ("I don't like", "no me gusta"), ("My favourite", "mi favorito"), ("because", "porque"), ("funny", "divertido"), ("interesting", "interesante"), ("part", "parte")],
    [
        ("Leer una preferencia", NICO + " ¿Cuál es la parte favorita de Nico y por qué?", ["Busco My favourite part is.", "Busco la razón después de because."], "La sopa de calcetines, porque es divertida"),
        ("Armar una preferencia con razón", WHALE + " Quiero decir que me gusta porque aprendo algo.", ["Empiezo con I like the text.", "Agrego because it is interesting."], "I like the text because it is interesting."),
    ],
    [
        ("Decir I no like.", "En inglés la negación de like usa don't.", "Di I don't like."),
        ("Creer que la opinión distinta de un compañero está mala.", "Los gustos pueden ser diferentes.", "Revisa solo si lo nombrado está en el texto."),
    ],
    [
        (NICO + " ¿Le gusta a Nico el cuento del robot? a) sí b) no c) no dice nada", "a) sí", "Empieza con I like."),
        ("¿Qué frase significa «no me gusta»? a) I like b) My favourite c) I don't like", "c) I don't like", "Don't niega el gusto."),
        ("¿Qué palabra introduce la razón? a) because b) but c) and", "a) because", "Because significa porque."),
    ],
    [
        (NICO + " ¿Qué parte no le gusta a Nico? a) la sopa b) el final c) el título", "b) el final", "Escribe I don't like the end."),
        (ROBOT + " Una lectora dice: «My favourite character is Grandma.» ¿A quién prefiere? a) a Beto b) a la abuela c) a las zanahorias", "b) a la abuela", "Character es personaje y Grandma es abuela."),
        (WHALE + " ¿Qué opinión se refiere a este texto? a) I like the sock soup. b) I like Beto. c) I like the part about krill.", "c) I like the part about krill.", "Solo el texto de la ballena nombra krill."),
    ],
    [
        (ROBOT + " Completa con funny o sad: «I like the story because it is ___. Everybody laughs!»", "funny", "La risa muestra que es divertido."),
        ("Ordena las palabras para decir un gusto: the / I / whale / like.", "I like the whale", "Primero quién, luego el gusto y la cosa."),
        ("Corrige el error: «I not like the end.»", "I don't like the end", "La negación usa don't antes de like."),
    ],
    [
        (NICO + " ¿Qué parte de la opinión es la razón? a) because it is funny b) I like the robot story c) I don't like the end", "a) because it is funny", "Explica por qué prefiere la sopa."),
        (WHALE + " Ana escribe «I like it because the whale can fly.» ¿Qué problema tiene? a) le falta decir que le gusta b) no se puede opinar de animales c) la razón no está en el texto", "c) la razón no está en el texto", "El texto dice que vive en el océano, no que vuela."),
    ],
    [
        (ROBOT + " Completa la opinión de alguien que prefiere a Beto: «My favourite ___ is Beto because he is funny.»", "character", "Beto es un personaje."),
        ("Une las dos ideas con because: «I like the poem. It is short.»", "I like the poem because it is short.", "La segunda idea explica la primera."),
    ],
    [("En la biblioteca te preguntan qué texto quieres volver a leer. Prefieres aprender sobre animales reales. ¿Cuál frase te sirve? a) My favourite text is the whale text because it is interesting. b) My favourite text is the robot story because it has animals. c) I don't like whales.", "a) My favourite text is the whale text because it is interesting.", "El texto de la ballena informa sobre un animal real.")],
    [
        ("¿Qué significa because? a) pero b) porque c) también", "b) porque", "Introduce una razón."),
        ("¿Cómo dices tu parte favorita? a) The part like b) My favourite part is c) I am part", "b) My favourite part is", "Es la expresión completa."),
        ("¿Qué adjetivo significa interesante? a) sad b) funny c) interesting", "c) interesting", "Se parece a la palabra en español."),
    ],
    task("Elige el cuento del robot o el texto de la ballena. Di en voz alta y escribe: una cosa que te gusta, tu parte favorita con because y, si quieres, algo que no te gusta. Haz un dibujo de tu parte favorita.",
         "I like the whale text. My favourite part is the krill because it is interesting.",
         ["Expresa un gusto con I like o My favourite.", "Da una razón con because.", "Lo nombrado aparece en el texto elegido."],
         "Las frases, la lectura en voz alta y el dibujo.",
         ["Decir I no like.", "Nombrar algo que no está en el texto."],
         "Pide a alguien que mire tu dibujo y adivine tu parte favorita."),
    "Repite I like y I don't like señalando cosas de la mesa.",
    "Compara tu gusto con el de una persona de tu casa usando I like… She likes… o He likes…",
)

# ------------------------------------------------------------------ clase 2: sentimientos y pistas
KITTEN = "Cuento: «Dina's kitten climbed a tall tree. It could not come down. Dina felt worried. A firefighter came with a ladder. Soon the kitten was safe in her arms, and Dina felt happy.» (kitten = gatito, worried = preocupada, firefighter = bombero, ladder = escalera, safe = a salvo)"
RACE = "Cuento: «Hugo trained for the school race every day. On race day, he fell. He got up and finished last. His friends clapped and shouted, “Well done!”» (trained = entrenó, fell = se cayó, last = último, clapped = aplaudieron)"
FEEL = "Sentimientos: happy (feliz), sad (triste), worried (preocupado), proud (orgulloso), surprised (sorprendido)."

lesson(
    2,
    "Los dos cuentos y la lista de sentimientos escritos en los ejercicios; hoja y lápiz.",
    "Aprenderé a decir cómo me hace sentir un texto y a señalar las palabras que provocan esa reacción.",
    ["Sé decir I like y because.", "Conozco happy y sad."],
    [
        "Además de gustar o no gustar, un texto produce sentimientos (feelings). Puedes decir I feel happy (me siento feliz) o The story makes me feel worried (el cuento me hace sentir preocupado). Los adjetivos de sentimiento van después de feel.",
        "Distingue dos cosas: lo que siente el personaje y lo que sientes tú. Para el personaje usa su nombre o he y she: Dina feels happy. Para ti usa I: I feel proud of Hugo (me siento orgulloso de Hugo).",
        "Toda reacción puede apoyarse en una pista (clue): una palabra o frase del texto. Si dices I feel worried, señala could not come down. Así los demás entienden de dónde viene tu respuesta, aunque ellos sientan otra cosa.",
    ],
    [("feel", "sentir"), ("worried", "preocupado"), ("proud", "orgulloso"), ("surprised", "sorprendido"), ("safe", "a salvo"), ("clue", "pista"), ("makes me feel", "me hace sentir")],
    [
        ("Distinguir personaje y lector", KITTEN + " Escribe cómo se siente Dina al final.", ["Hablo del personaje: uso su nombre.", "Busco la última emoción del texto: happy."], "Dina feels happy."),
        ("Apoyar la propia reacción", RACE + " Me siento orgulloso. ¿Qué pista lo apoya?", ["Pienso qué me produjo orgullo.", "Hugo se cayó, se levantó y terminó."], "He got up and finished"),
    ],
    [
        ("Escribir Dina feel happy.", "Con una sola persona, que no sea I ni you, el verbo lleva s.", "Escribe Dina feels happy."),
        ("Dar un sentimiento sin ninguna pista.", "Nadie puede entender por qué reaccionaste así.", "Copia las palabras del texto que lo provocan."),
    ],
    [
        (KITTEN + " ¿Cómo se siente Dina cuando el gatito no puede bajar? a) worried b) proud c) happy", "a) worried", "El texto dice felt worried."),
        (FEEL + " ¿Qué palabra significa orgulloso? a) sad b) surprised c) proud", "c) proud", "Está en la lista de sentimientos."),
        (RACE + " ¿Qué gritan los amigos? a) Well done! b) Oh no! c) Goodbye!", "a) Well done!", "Felicitan a Hugo."),
    ],
    [
        (KITTEN + " ¿Qué pista muestra que había un problema? a) in her arms b) It could not come down c) Dina felt happy", "b) It could not come down", "El gatito estaba atrapado arriba."),
        (RACE + " Un lector dice «I feel proud of Hugo.» ¿De quién es el sentimiento? a) de Hugo b) del lector c) de los árboles", "b) del lector", "Usa I, habla de sí mismo."),
        ("¿Qué frase habla del sentimiento de un personaje? a) I feel sad. b) I like races. c) Hugo feels sad.", "c) Hugo feels sad.", "Nombra al personaje."),
    ],
    [
        (KITTEN + " Completa: «Dina ___ happy.» Usa feel o feels.", "feels", "Dina es una sola persona."),
        (FEEL + " Completa con surprised o sad: «A bird talks in the story! I feel ___.»", "surprised", "Algo inesperado sorprende."),
        ("Ordena las palabras: me / The / makes / story / happy / feel.", "The story makes me feel happy", "Primero el cuento, después lo que provoca."),
    ],
    [
        (RACE + " ¿Por qué alguien podría sentirse feliz aunque Hugo llegó último? a) porque no abandonó y sus amigos lo apoyaron b) porque ganó la medalla de oro delante de todo el colegio c) porque no corrió", "a) porque no abandonó y sus amigos lo apoyaron", "Terminó y lo aplaudieron."),
        ("Dos niñas leen el cuento de Hugo. Una siente tristeza y otra orgullo. ¿Qué es correcto? a) solo sirve la opinión de la que habló primero b) ninguna puede opinar c) las dos pueden tener razones válidas", "c) las dos pueden tener razones válidas", "Cada reacción puede apoyarse en una pista distinta."),
    ],
    [
        ("Corrige la frase: «I feels proud.»", "I feel proud", "Con I el verbo va sin s."),
        (KITTEN + " Escribe en inglés la herramienta que usa quien rescata al gatito.", "a ladder", "El bombero llegó con una escalera."),
    ],
    [("Tu amigo cuenta que se cayó en un juego y terminó igual. Quieres reaccionar como los amigos de Hugo. ¿Qué dices? a) Well done! b) I don't like you. c) Where is the ladder?", "a) Well done!", "Reconoce su esfuerzo con una expresión de ánimo.")],
    [
        ("¿Qué significa worried? a) feliz b) preocupado c) orgulloso", "b) preocupado", "Es inquietud por algo."),
        ("¿Qué verbo usas para sentir? a) read b) feel c) run", "b) feel", "I feel + sentimiento."),
        ("¿Qué es una clue? a) un animal b) una escalera c) una pista del texto", "c) una pista del texto", "Apoya la respuesta."),
    ],
    task("Elige el cuento del gatito o el de Hugo. Dibuja dos caras: cómo se siente el personaje y cómo te sientes tú. Escribe una frase en inglés bajo cada una y copia la pista del texto.",
         "Hugo feels sad (he fell). I feel proud (he got up and finished).",
         ["Distingue personaje y lector.", "Usa feel o feels correctamente.", "Cada cara tiene una pista del texto."],
         "El dibujo con las frases y pistas.",
         ["Usar el mismo sentimiento sin pensar.", "Olvidar la pista."],
         "Explica a alguien tu cara usando because."),
    "Muestra con la cara cada sentimiento de la lista y nómbralo.",
    "Cuenta un momento en que te sentiste como Dina o como Hugo con una frase en inglés.",
)

# ------------------------------------------------------------------ clase 3: conexiones con la experiencia
MARKET = "Texto: «On Saturdays, Rosa goes to the market with her grandfather. They buy tomatoes, peaches and bread. Rosa carries the small bag. Then they drink juice on a bench.» (market = feria o mercado, peaches = duraznos, bench = banca)"
BIKE = "Texto: «Yesterday was Iván's first day on a bike without help. He was nervous. His mum ran next to him. After ten minutes, he rode alone and smiled.» (bike = bicicleta, rode = anduvo)"

lesson(
    3,
    "Los dos textos escritos en los ejercicios; hoja y lápiz.",
    "Aprenderé una estrategia para unir lo que leo con mi vida: algo parecido, algo distinto o algo que me recuerda.",
    ["Sé decir gustos y sentimientos.", "Sé usar because."],
    [
        "Una conexión (connection) une el texto con algo que tú viviste o conoces. Usa This reminds me of… (esto me recuerda a…), I also… (yo también…) o Me too (yo también) cuando es parecido. Usa In my case… o I don't… cuando es distinto.",
        "Estrategia en tres pasos. Uno: elige una parte del texto. Dos: piensa si algo parecido te ha pasado. Tres: di la parte del texto y después tu experiencia: Rosa goes to the market. I also go to the market. Si nunca te pasó, también puedes decirlo y comparar.",
        "No tienes que contar cosas privadas. Puedes elegir algo sencillo, como una comida o un juego, o inventar un ejemplo y decir que es imaginado. Lo importante es que la conexión tenga relación con el texto y no sea cualquier idea.",
    ],
    [("connection", "conexión"), ("This reminds me of", "esto me recuerda a"), ("I also", "yo también"), ("Me too", "yo también (respuesta)"), ("In my case", "en mi caso"), ("similar", "parecido"), ("different", "distinto")],
    [
        ("Conectar por parecido", MARKET + " Una niña compra fruta los domingos. Haz su conexión.", ["Elijo la parte: Rosa compra fruta en el mercado.", "Uso I also."], "Rosa buys fruit. I also buy fruit, on Sundays."),
        ("Conectar por diferencia", BIKE + " Un niño no sabe andar en bicicleta. Haz su conexión.", ["Elijo la parte: Iván anda solo.", "Digo en qué es distinto."], "Iván can ride a bike. In my case, I can't ride yet."),
    ],
    [
        ("Contar algo sin relación, como I have a red pencil, después de leer sobre bicicletas.", "No une la experiencia con el texto.", "Nombra primero la parte del texto que te lo recordó."),
        ("Decir I also don't para decir que a uno le pasa lo mismo.", "Mezcla afirmación y negación.", "Para lo parecido usa I also seguido del verbo afirmativo."),
    ],
    [
        (MARKET + " ¿Con quién va Rosa al mercado? a) con su abuelo b) con su profesora c) sola", "a) con su abuelo", "Grandfather significa abuelo."),
        (BIKE + " ¿Cómo se sentía Iván al comienzo? a) bored b) hungry c) nervous", "c) nervous", "El texto dice He was nervous."),
        ("¿Qué expresión significa «esto me recuerda a»? a) This reminds me of b) In my case c) Because of that", "a) This reminds me of", "Es la frase para conectar."),
    ],
    [
        (MARKET + " ¿Cuál es una conexión con este texto? a) I have a blue chair. b) I also buy bread with my aunt. c) The sky is blue.", "b) I also buy bread with my aunt.", "Comparte la acción de comprar pan."),
        (BIKE + " ¿Cuál conexión muestra una diferencia? a) Me too, I was nervous. b) In my case, nobody ran next to me. c) I also smiled.", "b) In my case, nobody ran next to me.", "Cuenta algo que fue distinto."),
        ("Tu compañera dice «I was nervous on my first day of school.» A ti te pasó igual. ¿Qué contestas? a) You're welcome. b) Excuse me. c) Me too.", "c) Me too.", "Expresa que te ocurrió lo mismo."),
    ],
    [
        (MARKET + " Completa: «This reminds me ___ my grandmother's garden.»", "of", "La expresión completa es reminds me of."),
        (BIKE + " A ti te pasa lo mismo que a Iván. Completa con also o don't: «Iván was nervous. I ___ get nervous with new things.»", "also", "Indica que algo es parecido."),
        ("Ordena las palabras: case / my / In / swim / I.", "In my case I swim", "La frase empieza presentando la propia situación."),
    ],
    [
        (BIKE + " Leo dice: «This reminds me of the day I learned to skate.» (skate = patinar). ¿Por qué es una buena conexión? a) porque los dos aprendían algo nuevo b) porque los dos comen duraznos c) porque Leo no leyó el texto", "a) porque los dos aprendían algo nuevo", "Se parecen en la experiencia de aprender."),
        (MARKET + " Una niña nunca ha ido a un mercado. ¿Qué puede decir con verdad? a) Me too, I go every Saturday. b) nada, no puede reaccionar c) In my case, we buy food in a shop.", "c) In my case, we buy food in a shop.", "Compara su experiencia distinta."),
    ],
    [
        (MARKET + " Escribe en inglés las tres cosas que compran.", "tomatoes, peaches and bread", "La segunda frase las enumera."),
        (BIKE + " Corrige solo la primera palabra de esta conexión: «Me also was nervous.»", "I", "Quien hace la acción se nombra con I."),
    ],
    [("En una conversación del curso, otra persona cuenta que cocina con su papá. Tú lees sobre Rosa y su abuelo y quieres unir las dos cosas. ¿Cuál sirve? a) Rosa helps her grandfather, and you also help your dad. b) I don't like bananas, and I don't like peaches or tomatoes either. c) What time is it?", "a) Rosa helps her grandfather, and you also help your dad.", "Compara las dos experiencias de ayudar a alguien.")],
    [
        ("¿Qué significa different? a) parecido b) distinto c) difícil", "b) distinto", "Se usa al comparar."),
        ("¿Cuál es el primer paso de la estrategia? a) cerrar el cuaderno antes de pensar b) elegir una parte del texto c) contar palabras", "b) elegir una parte del texto", "La conexión parte del texto."),
        ("¿Es obligatorio contar algo privado? a) no, se puede usar un ejemplo sencillo o imaginado b) sí, siempre", "a) no, se puede usar un ejemplo sencillo o imaginado", "La conexión no exige datos personales."),
    ],
    task("Haz una tabla de dos columnas: «Text» y «Me». Con el texto del mercado o de la bicicleta, anota una cosa parecida y una distinta. Después dilas en voz alta con I also e In my case. Puedes usar un ejemplo imaginado.",
         "Text: Rosa carries the bag. Me: I also carry bags. / Text: they drink juice. Me: In my case, I drink water.",
         ["Cada conexión parte de una parte del texto.", "Hay una semejanza y una diferencia.", "Usa las expresiones de la clase."],
         "La tabla y las dos frases orales.",
         ["Escribir ideas sin relación con el texto.", "Copiar el texto sin agregar la propia columna."],
         "Revisa que cada fila hable del mismo asunto en las dos columnas."),
    "Practica Me too respondiendo a tres frases que diga alguien de tu casa.",
    "Dibuja una escena propia parecida a la del texto y escribe This reminds me of…",
)

# ------------------------------------------------------------------ clase 4: compartir oral, escrito e ilustrado
LIGHT = "Cuento: «Sam lived near a lighthouse. Every night he watched its light. One foggy night, the light went out. Sam quickly told the keeper, and a fishing boat got home safely.» (lighthouse = faro, foggy = con niebla, keeper = farero, fishing boat = bote pesquero)"
CARD = "Reacción de Maite: «Title: Sam and the light. I like this story because Sam helps. My favourite part is the boat coming home. I feel proud. This reminds me of the day I helped a neighbor.» (neighbor = vecino)"

lesson(
    4,
    "El cuento y la ficha de reacción escritos en los ejercicios; hoja, lápices de colores.",
    "Aprenderé a compartir mi reacción completa a un texto: la digo, la escribo y la acompaño con un dibujo.",
    ["Sé expresar gustos y sentimientos.", "Sé hacer una conexión."],
    [
        "Una ficha de reacción reúne cuatro piezas: gusto (I like… because…), parte favorita (My favourite part is…), sentimiento (I feel…) y conexión (This reminds me of…). Puedes usarlas todas o elegir las que mejor muestren lo que piensas.",
        "Para decirlo en voz alta, empieza nombrando el título (The title is…), habla despacio y mira a quien escucha. Si no recuerdas una palabra, usa tu dibujo o la ficha. Quien escucha puede responder Me too, I think so (creo que sí) o I don't think so (no lo creo).",
        "El dibujo (illustration) no es un adorno: debe mostrar la parte del texto de la que hablas. Una etiqueta (label) en inglés, como boat o light, une el dibujo con tus frases.",
    ],
    [("title", "título"), ("share", "compartir"), ("illustration", "ilustración, dibujo"), ("label", "etiqueta"), ("I think so", "creo que sí"), ("I don't think so", "no lo creo"), ("listen", "escuchar")],
    [
        ("Reconocer las piezas", CARD + " ¿Qué frase es la conexión?", ["Busco This reminds me of.", "Copio la frase completa."], "This reminds me of the day I helped a neighbor."),
        ("Elegir la ilustración", CARD + " ¿Qué dibujo muestra la parte favorita?", ["La parte favorita es the boat coming home.", "El dibujo debe tener el bote volviendo."], "Un bote que llega a la orilla, con la etiqueta boat"),
    ],
    [
        ("Hacer un dibujo bonito de otra cosa.", "El dibujo no comunica la reacción.", "Dibuja la parte que nombras y ponle una etiqueta."),
        ("Leer la ficha muy rápido y sin mirar.", "Quien escucha no alcanza a entender.", "Haz pausas después de cada pieza."),
    ],
    [
        (CARD + " ¿Por qué le gusta el cuento a Maite? a) porque hay un robot b) porque es corto c) porque Sam ayuda", "c) porque Sam ayuda", "Va después de because."),
        (LIGHT + " ¿Dónde vivía Sam? a) cerca de un faro b) en un mercado c) en la cordillera", "a) cerca de un faro", "Near a lighthouse."),
        (CARD + " ¿Cómo se siente Maite? a) worried b) bored c) proud", "c) proud", "Escribe I feel proud."),
    ],
    [
        (LIGHT + " ¿Qué pasó la noche de niebla? a) se apagó la luz del faro b) Sam se perdió c) no hubo botes", "a) se apagó la luz del faro", "The light went out."),
        (CARD + " ¿Cuál es la parte favorita? a) la niebla b) el bote que vuelve a casa c) el vecino", "b) el bote que vuelve a casa", "The boat coming home."),
        ("¿Qué respuesta muestra que alguien piensa distinto? a) Me too. b) I don't think so. c) I think so.", "b) I don't think so.", "Don't niega la idea de la otra persona."),
    ],
    [
        (LIGHT + " Completa: «My favourite part is when Sam tells the ___.» Usa keeper o market.", "keeper", "Sam avisa al farero."),
        ("Ordena las piezas de la presentación y escribe las letras: (A) I like it because Sam helps. (B) The title is Sam and the light. (C) Thank you for listening.", "B, A, C", "Se presenta el título, se opina y se agradece."),
        ("Completa con think o feel: «I ___ so. Sam is brave.» (brave = valiente)", "think", "I think so expresa acuerdo."),
    ],
    [
        (CARD + " Si Maite quitara because Sam helps, ¿qué faltaría? a) el título b) la conexión c) la razón de su gusto", "c) la razón de su gusto", "Because introduce la razón."),
        (LIGHT + " ¿Qué dibujo comunica mejor «I feel worried»? a) la niebla y el faro apagado b) Sam comiendo un helado muy contento c) un sol en un parque", "a) la niebla y el faro apagado", "Es el momento del peligro."),
    ],
    [
        ("Corrige la frase: «I like this story because helps Sam.» Quieres decir que Sam ayuda.", "I like this story because Sam helps", "En inglés quien hace la acción va antes del verbo."),
        (LIGHT + " Escribe en inglés una etiqueta para dibujar la construcción que da luz a los botes.", "lighthouse", "Es el faro del cuento."),
    ],
    [("Vas a compartir tu reacción con una persona de tu casa que no sabe inglés. ¿Qué ayuda más a que te entienda? a) hablar muy rápido para terminar luego la ficha b) esconder la ficha c) un dibujo con etiquetas junto a tus frases", "c) un dibujo con etiquetas junto a tus frases", "La ilustración apoya el significado.")],
    [
        ("¿Qué significa label? a) etiqueta b) faro c) título", "a) etiqueta", "Nombra algo del dibujo."),
        ("¿Con qué conviene empezar al hablar? a) con la despedida b) con el título c) con un precio", "b) con el título", "Ubica a quien escucha."),
        ("¿Qué pieza usa This reminds me of? a) el título b) la conexión c) la despedida", "b) la conexión", "Une el texto con tu vida."),
    ],
    task("Haz tu ficha de reacción sobre el cuento de Sam con al menos tres piezas en inglés, un dibujo con dos etiquetas y preséntala en voz alta.",
         "The title is Sam and the light. I like it because the boat gets home. I feel happy. This reminds me of a night with fog.",
         ["Incluye tres piezas con sentido.", "El dibujo muestra la parte nombrada y tiene etiquetas.", "La presenta de forma comprensible."],
         "La ficha, el dibujo y la presentación oral.",
         ["Omitir la razón.", "Dibujar algo ajeno al cuento."],
         "Pide a quien escuchó que repita una cosa que entendió."),
    "Ensaya dos veces: primero con la ficha y después solo con el dibujo.",
    "Reacciona a otro cuento que hayas leído en este cuaderno usando las mismas piezas.",
)
