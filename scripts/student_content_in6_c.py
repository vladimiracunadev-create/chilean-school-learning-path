"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 11 (expresión oral).

Los guiones los lee un adulto. Textos originales con pista en español.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN06 OA 11"
ADULT = "Un adulto lee en voz alta (tapa el guion): "


def m(q, right, *wrong, why):
    """Alternativas: la correcta se escribe primero y register() la reubica."""
    options = " ".join(f"{letter}) {text.rstrip('.?!')}" for letter, text in zip("abc", (right, *wrong)))
    return ex(f"{q} {options}", f"a) {right.rstrip('.?!')}", why)


def E(rows):
    return [r if isinstance(r, dict) else ex(*r) for r in rows]


def lesson(oa, n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        oa, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


FAIR = "«Hello, everyone! Welcome to our science fair stand. My name is Renata and this is my partner, Bruno. Today we are going to talk about bees.» (science fair = feria científica, stand = puesto, partner = compañero, bees = abejas)"
CHAT = "«Bruno: Hey, Renata! Did you bring the pictures? Renata: Yes, I did. They are in my bag. Bruno: Cool! Let's put them on the table.» (bring = traer, bag = mochila, cool = genial)"

# ------------------------------------------------------------------ clase 1
lesson(
    OA, 1,
    "Los guiones escritos en los ejercicios, una hoja para taparlos, lápiz y una persona que haga de público.",
    "Aprenderé a decidir cómo hablar según el propósito, el público y la situación: un diálogo, una presentación o un trabajo en grupo. Sirve para no sonar demasiado informal ni demasiado serio.",
    ["Sé saludar y decir mi nombre en inglés.", "Conozco today, my name is y thank you."],
    [
        "Antes de hablar pregúntate tres cosas: para qué hablo (purpose, propósito), quién me escucha (audience, público) y en qué situación estoy. Con un amigo mantienes un diálogo (dialogue): turnos cortos, Hey!, Cool!, y preguntas. Frente al curso haces una presentación (presentation): saludas a todos, anuncias el tema y hablas en orden.",
        "En un trabajo en grupo (group work) no basta con decir lo tuyo: pides y ofreces ideas con Let's... (hagamos), What do you think? (¿qué opinas?) y I can... (yo puedo). Cada situación tiene sus frases útiles (chunks), que son grupos de palabras que se dicen juntas.",
        "Una presentación suele comenzar con Hello, everyone! y Today I am going to talk about..., y terminar con Thank you for listening. Any questions? Un diálogo con un amigo termina con See you! o Bye! Elegir bien las frases ayuda a que el mensaje se entienda.",
    ],
    [("audience", "público: quienes escuchan"), ("purpose", "propósito: para qué hablas"), ("Hello, everyone", "hola a todos"), ("Today I am going to talk about", "hoy voy a hablar sobre"), ("Thank you for listening", "gracias por escuchar"), ("What do you think?", "¿qué opinas?"), ("Let's", "hagamos / vamos a")],
    [
        ("Identificar la situación", ADULT + FAIR + " ¿Es un diálogo entre amigos o una presentación?", ["Saluda a muchas personas: Hello, everyone!", "Anuncia el tema: we are going to talk about bees.", "Eso es propio de presentar algo a un público."], "Es una presentación"),
        ("Elegir la frase según el público", "Vas a exponer sobre tu deporte frente al curso. ¿Cómo empiezas: «Hey, dude» o «Hello, everyone»?", ["El público es todo el curso.", "Hey, dude es muy informal y se dirige a una persona.", "Hello, everyone saluda a todos."], "Hello, everyone"),
    ],
    [
        ("Empezar una presentación sin saludar ni anunciar el tema.", "Se piensa que el público ya sabe de qué se hablará.", "Di primero Hello, everyone! y Today I am going to talk about..."),
        ("Hablar en grupo sin escuchar a los demás.", "Se confunde trabajo en grupo con monólogo.", "Termina tu idea con What do you think? y espera la respuesta."),
    ],
    [
        m("¿Qué frase abre una presentación?", "Hello, everyone", "See you tomorrow", "Thank you for listening", why="Saluda al público antes de comenzar."),
        m("¿Qué frase cierra una presentación?", "Thank you for listening", "Today I am going to talk about", "Nice to meet you", why="Agradece la atención al final."),
        m("Al preparar una charla, ¿quiénes son tu audience?", "el público que escucha", "el tema de la charla", "la lámina de apoyo", why="Audience son las personas que oyen."),
    ],
    [
        m(ADULT + CHAT + " ¿Qué tipo de situación es?", "un diálogo entre dos compañeros", "una presentación al público", "un aviso por altavoz", why="Se hacen preguntas y responden por turnos."),
        m(ADULT + FAIR + " ¿Para qué habla Renata?", "para presentar su tema a los visitantes", "para pedir permiso para salir", "para despedirse del curso", why="Da la bienvenida y anuncia que hablarán de abejas."),
        m("En un grupo quieres saber la opinión de tu compañera. ¿Qué dices?", "What do you think", "Thank you for listening", "My name is Bruno", why="Es la pregunta que pide una opinión."),
    ],
    [
        ("Completa el comienzo de una presentación con going, everyone o about: «Hello, ___! Today I am ___ to talk ___ volcanoes.» (volcanoes = volcanes)", "everyone, going, about", "La frase fija es I am going to talk about."),
        ("Ordena las partes de una presentación: (1) Thank you for listening. (2) Hello, everyone! (3) Today I am going to talk about tennis. Escribe los números en orden.", "2, 3, 1", "Primero se saluda, luego se anuncia el tema y al final se agradece."),
        m("Tu equipo prepara un afiche. Quieres proponer dibujar un mapa. ¿Qué dices?", "Let's draw a map", "I drew a map yesterday", "Where is the map", why="Let's sirve para proponer una acción al grupo."),
    ],
    [
        m("Leo le habla a la directora de la escuela y dice «Hey, what's up?». ¿Qué conviene cambiar?", "usar Good morning y su apellido", "hablar mucho más rápido", "decirlo en voz muy baja", why="El público es una autoridad y pide un saludo formal."),
        m("¿En cuál caso necesitas turnarte y preguntar, no solo informar?", "al planear un juego con tu grupo", "al leer un aviso grabado", "al recitar una rima solo", why="Planear con otros exige intercambiar ideas."),
    ],
    [
        ("Corrige la frase de apertura: «Today I going to talk about robots.» (robots = robots)", "Today I am going to talk about robots", "Falta am en la estructura I am going to."),
        ("Una visitante dice «Any questions?» al terminar. ¿Qué espera del público? Responde en español.", "Que hagan preguntas", "Questions significa preguntas y any invita a hacerlas."),
    ],
    [("La familia ya escuchó tu explicación sobre el agua y se va de tu puesto. Entre «Goodbye», «Hello, everyone» y «Today I am going to talk about», ¿qué dices ahora?", "Goodbye", "Es la única frase de despedida.")],
    [
        ("¿Qué tres cosas pienso antes de hablar?", "Propósito, público y situación", "Las tres deciden qué frases conviene usar."),
        ("¿Cómo propongo una acción al grupo en inglés?", "Con Let's más el verbo", "Let's invita a hacer algo juntos."),
        ("¿Qué digo al terminar de exponer?", "Thank you for listening", "Agradece y marca el final de la charla."),
    ],
    task("Elige una situación: (a) presentar tu fruta favorita al curso, (b) conversar con un amigo sobre tu fin de semana o (c) planear con tu grupo un afiche sobre el parque. Di en voz alta cuatro frases en inglés que sirvan para esa situación. Frases de apoyo: Hello, everyone / Today I am going to talk about... / Hey! / Let's... / What do you think? / Bye!", "(a) Hello, everyone! Today I am going to talk about mangoes. Mangoes are sweet and yellow. Thank you for listening.", ["las frases calzan con la situación elegida", "hay un comienzo y un final claros", "se entiende aunque el acento no sea perfecto"], ["audio o relato oral ante un adulto", "lista de las frases usadas"], ["mezclar saludo informal con público formal", "leer sin mirar a quien escucha"], "Destaca una frase bien elegida y practica de nuevo solo el comienzo, mirando a tu oyente."),
    "Repite en voz alta tres veces el comienzo Hello, everyone! Today I am going to talk about..., cambiando cada vez el tema.",
    "Presenta el mismo tema dos veces: primero a un amigo y luego a un público formal, y comenta en español qué frases cambiaste.",
)

# ------------------------------------------------------------------ clase 2
CARDS = "Tarjeta de apuntes: PANDA / black and white / China / eats bamboo / sleeps a lot (bamboo = bambú)"
SLIDE = "Lámina: foto de una bicicleta roja; abajo dice «My bike · red · two wheels · I ride on Sundays» (wheels = ruedas, ride = andar)"

lesson(
    OA, 2,
    "Las tarjetas y láminas descritas en los ejercicios, papel para copiar una tarjeta de apuntes y lápiz.",
    "Aprenderé a usar palabras clave y apoyo visual (una lámina, un dibujo o una pantalla) para hablar sin leer todo. Sirve para exponer con seguridad y que el público siga la idea.",
    ["Sé abrir y cerrar una presentación.", "Conozco colores y verbos como eat, sleep y ride."],
    [
        "Una palabra clave (key word) guarda la idea principal: no es la oración entera. En una tarjeta de apuntes (cue card) anotas pocas palabras y al hablar armas la oración completa. Con PANDA / eats bamboo dices The panda eats bamboo.",
        "El apoyo visual (visual aid) puede ser un dibujo, una foto o una diapositiva digital. Ayuda cuando señalas y dices Look at this picture (mira esta imagen) o Here you can see... (aquí pueden ver...). La lámina lleva poco texto y lo demás lo explicas hablando.",
        "Para convertir claves en oraciones agrega sujeto y verbo correcto: red, two wheels pasa a ser My bike is red and it has two wheels. Con it, he o she el verbo lleva s: it eats, he sleeps, she rides. La idea y la imagen deben coincidir; si hablas de la bicicleta, no muestres un panda.",
    ],
    [("key word", "palabra clave"), ("cue card", "tarjeta de apuntes"), ("visual aid", "apoyo visual"), ("slide", "diapositiva"), ("Look at this picture", "miren esta imagen"), ("Here you can see", "aquí pueden ver"), ("point at", "señalar")],
    [
        ("De claves a oraciones", CARDS + ". Usa «black and white» y «eats bamboo» para decir dos oraciones.", ["El sujeto es the panda o it.", "Para el color se usa is.", "Para la comida, el verbo lleva s: eats."], "The panda is black and white. It eats bamboo"),
        ("Señalar la lámina", SLIDE + ". Presenta la lámina con dos frases.", ["Primero invito a mirar: Look at this picture.", "Luego describo con la clave red."], "Look at this picture. This is my bike and it is red"),
    ],
    [
        ("Escribir todas las oraciones en la tarjeta y leerlas.", "Da miedo olvidar algo.", "Anota solo palabras clave y arma la oración al hablar."),
        ("Decir «it eat» al convertir una clave.", "La clave trae el verbo sin s.", "Con it, he y she agrega s: it eats."),
    ],
    [
        m("¿Qué es una cue card?", "una tarjeta con apuntes breves", "una foto del público", "una nota del profesor", why="Sirve para recordar ideas al hablar."),
        m(CARDS + ". ¿Qué clave habla de la comida?", "eats bamboo", "black and white", "sleeps a lot", why="Eats significa come."),
        m("¿Qué frase invita a mirar tu imagen?", "Look at this picture", "Close your books", "Thank you very much", why="Look at significa miren."),
    ],
    [
        m(CARDS + ". ¿Qué oración sale de la clave «sleeps a lot»?", "It sleeps a lot", "It sleep a lot", "It sleeping a lot", why="Con it el verbo lleva s."),
        m(SLIDE + ". ¿Qué dato está escrito en la lámina?", "I ride on Sundays", "I ride to school", "My bike is new", why="La lámina menciona los domingos."),
        m("Tu lámina muestra un volcán. ¿Qué texto es mejor para ella?", "Volcano · mountain · hot lava", "Un párrafo largo de diez líneas", "My favourite pizza", why="Pocas claves del tema apoyan sin distraer."),
    ],
    [
        ("Convierte en una oración con it las claves «has / two wheels» (wheels = ruedas).", "It has two wheels", "Con it se usa has, no have."),
        ("Completa con see o at: «Look ___ this picture. Here you can ___ a red bike.»", "at, see", "Se dice look at y you can see."),
        ("Nota: WHALE / big / lives in the sea (whale = ballena, sea = mar). Dilo en una oración que empiece con «The whale is big and».", "The whale is big and it lives in the sea", "Se unen las dos claves con and y se agrega s a live."),
    ],
    [
        m("Amanda tiene en su tarjeta tres párrafos completos. ¿Por qué conviene cambiarla?", "con claves puede mirar al público", "con claves hablará sin pensar", "los párrafos no se pueden imprimir", why="Pocas palabras permiten levantar la vista."),
        m("La lámina muestra un gato negro y tú dices «My dog is white». ¿Qué falla?", "la imagen y las palabras no coinciden", "falta saludar al curso", "la frase es demasiado corta", why="El apoyo visual debe mostrar lo que se dice."),
    ],
    [
        ("De la oración «My school has a big green garden», quita my, has, a y big. Escribe las tres palabras clave que quedan, en el mismo orden.", "school, green, garden", "Quedan las palabras que llevan la idea principal."),
        ("Corrige: «Here you can to see my family.»", "Here you can see my family", "Después de can va el verbo sin to."),
    ],
    [("En la pantalla muestras un parque con las claves «trees, lake, ducks» (trees = árboles, lake = lago, ducks = patos). Completa en ese orden: «Here you can see ___, a ___ and some ___.»", "trees, lake, ducks", "Las tres claves se enumeran con coma y and.")],
    [
        ("¿Qué anoto en una cue card?", "Palabras clave", "Las claves recuerdan la idea sin que leas todo."),
        ("¿Qué verbo uso con it para eat?", "Eats", "La tercera persona lleva s."),
        ("¿Para qué sirve un apoyo visual?", "Para ayudar a entender la idea", "La imagen muestra lo que dices."),
    ],
    task("Elige uno de estos juegos de claves: (a) RABBIT / white / long ears / eats carrots, (b) SKATEBOARD / blue / four wheels / I use it on Saturdays o (c) LIBRARY / quiet / many books / I read there. Dibuja una lámina sencilla, copia las claves y presenta el tema en voz alta con cuatro oraciones sin leer oraciones completas.", "(a) Look at this picture. This is a rabbit. It is white and it has long ears. It eats carrots.", ["usa las cuatro claves", "forma oraciones con is, has o verbo con s", "señala el dibujo al hablar"], ["lámina dibujada", "relato oral ante un adulto"], ["leer una hoja con todo escrito", "olvidar la s en it eats"], "Marca la clave que mejor convertiste en oración y repite la que te costó, mirando a tu oyente."),
    "Tapa las claves de una tarjeta de panda y vuelve a decir las tres ideas mirando solo el dibujo.",
    "Prepara en el computador, si tienes uno, una diapositiva con tres claves y una imagen dibujada, y expónla.",
)

# ------------------------------------------------------------------ clase 3
LOST = "«Ignacio: Can you say that again, please? Teacher: Sure. Draw a triangle under the sun. Ignacio: Sorry, what does under mean? Teacher: Look. Under is here, below. Ignacio: Oh, I see. Thank you.» (again = otra vez, below = abajo)"

lesson(
    OA, 3,
    "El guion que lee un adulto, una hoja para taparlo y una persona con quien practicar.",
    "Aprenderé estrategias para seguir hablando cuando no entiendo o no sé una palabra: pedir repetición, preguntar significados, ganar tiempo y usar gestos. Sirve para no quedarte callado.",
    ["Sé presentar un tema con claves.", "Conozco please, sorry y thank you."],
    [
        "Una estrategia de comunicación es un recurso para que la conversación siga. Si no oíste bien, di Can you say that again, please? o Slower, please (más lento, por favor). Si no conoces una palabra, pregunta What does ... mean? (¿qué significa...?).",
        "Si quieres decir algo y te falta la palabra en inglés, pregunta How do you say ... in English? También puedes describirla: It is a thing to cut paper (es una cosa para cortar papel) en vez de callarte, o mostrarla con un gesto o señalar un dibujo.",
        "Para ganar tiempo al pensar usa Well... (bueno...), Let me think (déjame pensar) o Um... Para comprobar que te entienden pregunta Do you understand? Todas estas frases son parte de hablar bien: pedir ayuda no es un error.",
    ],
    [("Can you say that again?", "¿puedes repetirlo?"), ("What does ... mean?", "¿qué significa...?"), ("How do you say ... in English?", "¿cómo se dice ... en inglés?"), ("Let me think", "déjame pensar"), ("Slower, please", "más lento, por favor"), ("I see", "ya entiendo"), ("gesture", "gesto")],
    [
        ("Pedir repetición", "El profesor habla muy rápido y no entiendes la instrucción. ¿Qué dices?", ["El problema es la velocidad.", "Pido que repita con cortesía.", "Agrego slower."], "Can you say that again, please? Slower, please"),
        ("Describir una palabra que no sabes", "No sabes decir «tijeras» en inglés y quieres pedirlas.", ["Describo para qué sirve.", "Uso It is a thing to... y hago el gesto de cortar."], "I need a thing to cut paper"),
    ],
    [
        ("Quedarse en silencio al no saber una palabra.", "Se cree que hay que saber todo antes de hablar.", "Pregunta How do you say...? o describe la cosa."),
        ("Preguntar «What means under?».", "Se copia el orden del español.", "Di What does under mean?"),
    ],
    [
        m("No oíste el número de la sala. ¿Qué dices?", "Can you say that again, please", "Thank you for listening", "I am ten years old", why="Pide que repitan lo dicho."),
        m("¿Qué frase gana tiempo para pensar?", "Let me think", "See you later", "Open the door", why="Significa déjame pensar."),
        m("¿Qué significa «I see» en una conversación?", "ya entiendo", "yo miro la sala", "no quiero ver", why="En diálogos indica que comprendiste."),
    ],
    [
        m(ADULT + LOST + " ¿Qué le pide Ignacio primero al profesor?", "que repita", "que dibuje por él", "que abra la ventana", why="Can you say that again pide repetir."),
        m(ADULT + LOST + " ¿Qué palabra no entendía Ignacio?", "under", "triangle", "sun", why="Pregunta what does under mean."),
        m(ADULT + LOST + " ¿Cómo explicó el profesor la palabra?", "mostrando el lugar y diciendo below", "traduciendo todo el dibujo", "borrando la instrucción", why="Dice Look y señala abajo."),
    ],
    [
        ("Completa con does y mean: «What ___ ladder ___?» (ladder = escalera de mano)", "does, mean", "La pregunta fija es What does ... mean."),
        ("Completa con say: «How do you ___ goma in English?»", "say", "How do you say pide la palabra en inglés."),
        m("Quieres nombrar un paraguas y no sabes la palabra. ¿Qué descripción ayuda?", "a thing you use in the rain", "a thing you eat at night", "a place with many books", why="Describe el uso del paraguas bajo la lluvia."),
    ],
    [
        m("Julieta no entiende y responde «yes» a todo. ¿Qué riesgo tiene?", "hacer algo distinto de lo pedido", "hablar demasiado lento", "aprender muchas palabras", why="Sin aclarar la duda puede equivocarse en la tarea."),
        m("¿Cuándo conviene preguntar «Do you understand?»", "después de explicar una regla a tu grupo", "antes de saludar a nadie", "cuando quieres irte a casa", why="Comprueba que tu explicación se entendió."),
    ],
    [
        ("Corrige: «How you say mochila in English?»", "How do you say mochila in English", "Las preguntas en presente necesitan do."),
        ("Una compañera dice «It is a thing to tell the time. You put it on your arm.» (arm = brazo). ¿Qué objeto describe? Responde en español.", "Un reloj de pulsera", "Sirve para dar la hora y se pone en el brazo."),
    ],
    [("En una videollamada escolar la voz se corta justo cuando dicen la página. Ordena la petición: again / you / Can / that / say / please", "Can you say that again, please", "La pregunta empieza con Can y termina con please.")],
    [
        ("¿Cómo pregunto el significado de una palabra?", "What does ... mean", "Es la pregunta fija para pedir significados."),
        ("¿Qué puedo hacer si me falta una palabra?", "Describirla, hacer un gesto o preguntar cómo se dice", "Así la conversación no se detiene."),
        ("¿Es un error pedir que repitan?", "No", "Es una estrategia para entender mejor."),
    ],
    task("Juega con una persona de tu casa: elige tres objetos de esta lista y descríbelos en inglés sin decir su nombre en ningún idioma: spoon (cuchara), pillow (almohada), clock (reloj), shoe (zapato), cup (taza). Usa It is a thing to... o You use it when... La otra persona adivina; si no oye, pide Can you say that again?", "It is a thing to drink tea. It is small. (cup)", ["describe sin decir el nombre", "usa al menos una frase de estrategia", "la otra persona logra adivinar o pide aclaración"], ["lista de descripciones dichas", "comentario de quien adivinó"], ["decir el nombre en español", "rendirse sin describir"], "Celebra cada intento de explicar y añade un dato (color, uso o lugar) cuando no adivinen."),
    "Practica las cuatro frases de ayuda diciendo cada una con un gesto distinto.",
    "Pide a un adulto que lea el guion de Ignacio y responde tú con una estrategia diferente a la suya.",
)

# ------------------------------------------------------------------ clase 4
GROUP = "«Paz: Let's make a poster about healthy food. Nico: Good idea! I can draw the fruit. Sara: I think we need a title. Paz: What about Eat well, feel well? Nico: I like it!» (healthy = saludable, title = título, well = bien, I like it = me gusta)"

lesson(
    OA, 4,
    "El guion del grupo que lee un adulto, papel para un afiche y, si hay, una persona o dos para practicar.",
    "Aprenderé a participar en una actividad grupal y a presentar lo acordado con un apoyo visual: proponer, aceptar, discrepar con respeto y repartir turnos. Sirve para trabajar en equipo en inglés.",
    ["Sé pedir ayuda cuando no entiendo.", "Conozco Let's y I can."],
    [
        "En un grupo cada persona aporta. Para proponer usa Let's... o What about...? (¿qué tal...?). Para aceptar: Good idea! o I agree (estoy de acuerdo). Para discrepar con respeto: I'm not sure (no estoy seguro) o Maybe we can... (quizás podamos...), y ofrece otra opción.",
        "Para repartir tareas di I can draw (yo puedo dibujar), You can write the title (tú puedes escribir el título). Para dar turnos: It's your turn (es tu turno) y Go ahead (adelante). Así nadie queda fuera.",
        "Al presentar lo del grupo, cada integrante dice una parte y señala el afiche o la diapositiva: This part shows... (esta parte muestra...). Terminen con Thank you. No se trata de recitar de memoria, sino de comunicar la idea que acordaron.",
    ],
    [("What about...?", "¿qué tal...?"), ("I agree", "estoy de acuerdo"), ("I'm not sure", "no estoy seguro"), ("It's your turn", "es tu turno"), ("Go ahead", "adelante"), ("poster", "afiche"), ("This part shows", "esta parte muestra")],
    [
        ("Discrepar con respeto", "Una compañera propone pintar todo negro y tú prefieres colores. ¿Qué dices?", ["No digo solo No.", "Muestro duda con I'm not sure.", "Propongo otra idea con Maybe we can."], "I'm not sure. Maybe we can use green and yellow"),
        ("Presentar un afiche", "Tu afiche tiene una parte con frutas. Preséntala.", ["Señalo el dibujo.", "Digo qué muestra con This part shows."], "This part shows healthy fruit"),
    ],
    [
        ("Responder «No, bad idea» a una propuesta.", "Se traduce el desacuerdo sin suavizarlo.", "Usa I'm not sure y ofrece una alternativa."),
        ("Que una sola persona hable en la presentación.", "El más seguro toma todo.", "Repartan partes y digan It's your turn."),
    ],
    [
        m("¿Qué frase muestra que estás de acuerdo?", "I agree", "I'm late", "Go away", why="Agree significa estar de acuerdo."),
        m("¿Cómo propones un título?", "What about this title", "Where is this title from", "How old is the title", why="What about introduce una propuesta."),
        m("Le das la palabra a tu compañero. ¿Qué dices?", "It's your turn", "It's my pencil", "It's four o'clock", why="Turn significa turno."),
    ],
    [
        m(ADULT + GROUP + " ¿Sobre qué es el afiche?", "comida saludable", "deportes de invierno", "animales marinos", why="Paz dice about healthy food."),
        m(ADULT + GROUP + " ¿Qué hará Nico?", "dibujar la fruta", "escribir el título", "comprar la comida", why="Dice I can draw the fruit."),
        m(ADULT + GROUP + " ¿Qué opina Sara que falta?", "un título", "una foto de Nico", "más tiempo", why="Dice we need a title."),
    ],
    [
        ("Completa con about o agree: «What ___ a picture of an apple? — I ___.»", "about, agree", "What about propone y I agree acepta."),
        ("Completa con can: «I ___ write the title and you ___ colour it.» (colour = colorear)", "can, can", "Can indica lo que cada uno puede hacer."),
        m("Tu grupo quiere poner veinte dibujos en un afiche pequeño. ¿Cómo discrepas con respeto?", "I'm not sure, maybe we can use five", "No, that is very silly", "I am five years old", why="Expresa duda y ofrece otra opción."),
    ],
    [
        m("En un grupo de tres, Diego habla siempre y Mia no. ¿Qué frase ayuda?", "Mia, it's your turn", "Diego, you are tall", "Mia, goodbye", why="Da el turno a quien no ha hablado."),
        m("¿Qué hace que una presentación grupal se entienda mejor?", "que cada parte señale algo del afiche", "que todos hablen al mismo tiempo", "que nadie mire al público", why="Señalar une las palabras con la imagen."),
    ],
    [
        ("Corrige el error de esta respuesta en el grupo: «I am agree with Nico.»", "I agree with Nico", "Agree es un verbo y no lleva am."),
        ("Ordena el intercambio: (1) Good idea! (2) Let's make a map. (3) I can draw the river. (river = río). Escribe los números.", "2, 1, 3", "Primero se propone, luego se acepta y después se reparte la tarea."),
    ],
    [("Tu equipo presenta un afiche sobre el reciclaje y te toca señalar las botellas. Completa con bottles y shows: «This part ___ ___.»", "shows, bottles", "La fórmula es This part shows más lo que se señala.")],
    [
        ("¿Cómo propongo una idea?", "Con Let's o What about", "Ambas invitan al grupo a considerarla."),
        ("¿Cómo discrepo sin ofender?", "Con I'm not sure y otra propuesta", "Suaviza el desacuerdo y aporta."),
        ("¿Quién habla en una presentación grupal?", "Todos, por turnos", "Así cada integrante muestra su aporte."),
    ],
    task("Planea con una o dos personas (o haciendo dos voces) un afiche sobre uno de estos temas: una semana saludable, mi barrio o los animales del campo. Usen en inglés una propuesta, un acuerdo, un desacuerdo respetuoso y un reparto de tareas. Luego presenten el dibujo, una parte cada uno.", "A: Let's draw my street. B: Good idea! A: What about a big car? B: I'm not sure. Maybe we can draw the park. A: OK. I can draw the trees. Presentación: This part shows the park.", ["hay propuesta, respuesta y reparto en inglés", "el desacuerdo es respetuoso", "cada persona presenta una parte señalando el dibujo"], ["afiche dibujado", "relato oral o grabación familiar si se autoriza"], ["decidir todo en español", "interrumpir sin dar turnos"], "Reconoce una frase que mantuvo la conversación y acuerden una nueva frase para el próximo intento."),
    "Lee con un adulto el guion de Paz, Nico y Sara cambiando el tema del afiche.",
    "Haz la presentación con una diapositiva digital y responde una pregunta del público con I think...",
)
