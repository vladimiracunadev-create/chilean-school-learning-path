"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 06 (lectura de textos no literarios).

Textos originales (notas, postales, invitaciones, tarjetas, menús, recetas, diálogos, instrucciones, emails) con pista en español.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 06"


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


# ------------------------------------------------------------------ clase 1: tipo de texto y propósito
NOTE = "«Mum, I'm at Grandma's house. I will be back at seven. Love, Bruno.» (be back = volver)"
POST = "«Hello from Pucón! The lake is beautiful and the weather is sunny. I miss you. See you soon, Aunt Carla.» (miss = echar de menos, soon = pronto)"
INVITE = "«Come to my birthday party! Saturday at 4 p.m., 25 Lemon Street. Please tell me if you can come. Martina.» (party = fiesta)"
CARD = "«Dear Grandpa, Happy Birthday! I wish you a wonderful day. With love, Pedro.» (wish = desear)"
INSTR = "«Library computers. First, sit down. Next, type your class code. Then, open the reading folder. Finally, close the session.» (type = escribir en el teclado, folder = carpeta, session = sesión)"

lesson(
    1,
    "Los textos breves escritos en cada ejercicio, hoja y lápiz.",
    "Aprenderé a reconocer qué texto estoy leyendo (nota, postal, invitación, tarjeta o instrucciones) y para qué fue escrito. Así sé qué buscar.",
    ["Sé leer mensajes cortos en inglés con ayuda.", "Conozco palabras como birthday, house y day."],
    [
        "Antes de leer palabra por palabra, mira la forma del texto. Una nota (note) es muy corta y avisa algo a alguien cercano. Una postal (postcard) se envía desde un lugar y cuenta cómo está. Una invitación (invitation) pide que alguien vaya a una actividad y da día, hora y lugar.",
        "Una tarjeta de saludo (greeting card) felicita o desea algo bueno: Happy Birthday, Get well soon o Congratulations. Las instrucciones (instructions) dicen los pasos de una tarea y usan verbos como sit, type u open, a menudo con First, Next, Then y Finally.",
        "El propósito (purpose) responde «¿para qué se escribió?»: avisar, saludar, felicitar, invitar o explicar cómo hacer algo. Las palabras clave (key words) lo muestran: Come to indica invitación, Happy indica felicitación y First indica el comienzo de unos pasos.",
    ],
    [("note", "nota"), ("postcard", "postal"), ("invitation", "invitación"), ("greeting card", "tarjeta de saludo"), ("instructions", "instrucciones"), ("purpose", "propósito: para qué se escribe"), ("key word", "palabra clave")],
    [
        ("Reconocer una invitación", "Lee: " + INVITE + " ¿Qué texto es y para qué se escribió?", ["Leo la primera frase: Come to my birthday party.", "Veo día, hora y dirección."], "Es una invitación: pide ir a una fiesta"),
        ("Reconocer unas instrucciones", "Lee: " + INSTR + " ¿Qué pistas muestran que son instrucciones?", ["Busco palabras de orden: First, Next, Then, Finally.", "Busco verbos que mandan hacer algo: sit, type, open, close."], "Las palabras de orden y los verbos que dicen qué hacer"),
    ],
    [
        ("Creer que todo texto con un nombre al final es una tarjeta de saludo.", "Notas, postales e invitaciones también pueden ir firmadas.", "Mira qué hace el texto: avisar, contar desde un lugar, invitar o felicitar."),
        ("Querer traducir cada palabra antes de decidir el propósito.", "El propósito se reconoce con pocas palabras clave.", "Subraya la primera frase y las palabras repetidas o conocidas."),
    ],
    [
        ("Lee: " + NOTE + " ¿Qué texto es? a) una receta b) una nota c) un menú", "b) una nota", "Es un aviso corto para la mamá."),
        ("Lee: " + CARD + " ¿Para qué se escribió? a) para pedir ayuda b) para vender algo c) para felicitar", "c) para felicitar", "Happy Birthday y wish muestran un saludo."),
        ("Lee: " + POST + " ¿Qué texto es? a) una postal b) una receta c) unas instrucciones", "a) una postal", "Saluda desde un lugar y cuenta cómo está."),
    ],
    [
        ("Lee: " + NOTE + " ¿Para qué escribió Bruno? a) para invitar a una fiesta b) para dar una receta c) para avisar dónde está", "c) para avisar dónde está", "Dice que está donde la abuela y cuándo volverá."),
        ("Lee: " + INVITE + " ¿Qué expresión muestra que Martina invita? a) Come to b) Lemon Street c) the party time", "a) Come to", "Come to pide a la persona que vaya."),
        ("Lee: " + INSTR + " ¿Dónde se usarían estos pasos? a) en la cocina de una casa particular b) en el computador de la biblioteca c) en la cancha", "b) en el computador de la biblioteca", "El título es Library computers."),
    ],
    [
        ("Un compañero se ganó un concurso de dibujo. ¿Qué frase pondrías en su tarjeta? a) Get well soon! b) Congratulations! c) I'm sorry!", "b) Congratulations!", "Congratulations se usa para felicitar un logro."),
        ("Tu amiga está resfriada en cama. ¿Qué frase le escribes en una tarjeta? a) Happy New Year! b) Well done! c) Get well soon!", "c) Get well soon!", "Get well soon desea que se mejore."),
        ("Quieres que tu vecino vaya a tu obra de teatro. ¿Qué texto le envías? a) una invitación b) una receta c) una postal de vacaciones", "a) una invitación", "La invitación pide asistir a una actividad."),
    ],
    [
        ("Lee: " + POST + " ¿Qué dato muestra que la tía Carla está lejos de quien lee? a) The lake b) sunny c) I miss you", "c) I miss you", "Se echa de menos a quien no está cerca."),
        ("Una tarjeta dice «Thank you for the lovely present.» (present = regalo). ¿Cuál es su propósito? a) agradecer b) invitar c) pedir perdón", "a) agradecer", "Thank you se usa para dar las gracias."),
    ],
    [
        ("Lee dos textos. Texto 1: «Please come to the school play on Friday.» Texto 2: «The school play was great. Well done!» (play = obra de teatro). ¿Cuál es una invitación? a) el texto 2 b) el texto 1 c) los dos", "b) el texto 1", "Please come pide asistir; el otro felicita después."),
        ("Lee: «I'm sorry I tore your drawing. I can help you make another one. Dani.» (tore = rompí, drawing = dibujo). ¿Para qué se escribió esta nota? a) para felicitar b) para pedir disculpas c) para invitar", "b) para pedir disculpas", "I'm sorry es la expresión para disculparse."),
    ],
    [("Encuentras en el refrigerador: «Lunch is in the oven. Be careful, it's hot! Dad.» (oven = horno). ¿Para qué dejó papá la nota? a) para invitar a toda la familia a comer afuera b) para felicitar c) para avisar dónde está el almuerzo", "c) para avisar dónde está el almuerzo", "La nota informa dónde está la comida.")],
    [
        ("¿Qué significa purpose? a) propósito b) pasos c) saludo", "a) propósito", "Es la razón por la que se escribe."),
        ("¿Qué texto suele dar día, hora y lugar para asistir a algo? a) greeting card b) instructions c) invitation", "c) invitation", "Quien va necesita saber cuándo y dónde."),
        ("¿Qué palabra suele marcar el último paso? a) Finally b) First c) Next", "a) Finally", "Finally anuncia el cierre."),
    ],
    task("Elige una situación y escribe en inglés un texto de 2 o 3 líneas: (1) invitar a un picnic el domingo; (2) felicitar a un primo por su cumpleaños; (3) avisar que fuiste a la casa de un vecino. Debajo escribe en español qué tipo de texto es y su propósito.",
         "Come to our picnic on Sunday at noon. Bring a hat! Sol. (Invitación: invitar a un picnic.)",
         ["El texto corresponde a la situación elegida.", "Usa al menos una expresión clave de ese tipo de texto.", "Se nombran bien el tipo y el propósito."],
         "El texto escrito y la explicación en español.",
         ["Escribir una invitación sin día ni lugar.", "Usar Happy Birthday en un aviso."],
         "Lee tu texto como si lo recibieras: ¿entiendes qué debes hacer o sentir?"),
    "Vuelve a leer la nota y la invitación y subraya la palabra que más ayuda a saber el propósito.",
    "Escribe un segundo texto de otro tipo para la misma situación.",
)

# ------------------------------------------------------------------ clase 2: palabras clave e información explícita
MENU = "«Green Café. Sandwiches: cheese $2.000, chicken $2.500. Drinks: orange juice $1.500, milk $1.000. Dessert: apple pie $1.800. Today: free water with every sandwich.» (cheese = queso, chicken = pollo, pie = tarta, free = gratis)"
RECIPE = "«Banana Milkshake. Ingredients: 2 bananas, 1 cup of milk, 1 spoon of honey. Steps: Peel the bananas. Put everything in the blender. Blend for one minute. Serve cold.» (peel = pelar, blender = licuadora, spoon = cucharada, honey = miel)"
EMAIL = "«From: Coach Rivas. To: Blue Team. Subject: Training. Hi team, training is on Wednesday at 5 p.m. in the gym. Please bring sports shoes and a bottle of water. Thanks.» (coach = entrenador, training = entrenamiento)"

lesson(
    2,
    "El menú, la receta y el email escritos en los ejercicios, hoja y lápiz.",
    "Aprenderé a encontrar datos que el texto dice claramente (precios, cantidades, horas y lugares) usando palabras clave.",
    ["Sé los números en inglés hasta cien.", "Reconozco algunas comidas y días de la semana."],
    [
        "La información explícita (explicit information) es la que el texto dice con sus palabras: no hay que imaginarla. Para encontrarla, lee primero la pregunta y decide qué buscas: una hora, un precio, un lugar, una cantidad o una cosa.",
        "Después recorre el texto con los ojos buscando esa señal (scan = buscar rápido un dato). Los precios llevan el signo $; las horas suelen decir a.m. o p.m.; los lugares van después de in o at; las cosas que hay que llevar aparecen después de bring.",
        "En un menú (menu) los grupos tienen títulos como Drinks o Dessert. Una receta (recipe) separa Ingredients (lo que necesitas) de Steps (lo que haces). Un email muestra From (quién lo envía), To (para quién) y Subject (de qué trata).",
    ],
    [("menu", "carta de comidas"), ("recipe", "receta"), ("ingredients", "ingredientes"), ("subject", "asunto de un email"), ("drinks", "bebidas"), ("dessert", "postre"), ("bring", "traer o llevar")],
    [
        ("Buscar un precio", "Lee: " + MENU + " ¿Cuánto cuesta la leche?", ["La leche es una bebida: voy a Drinks.", "Busco milk y leo el precio a su lado."], "$1.000"),
        ("Usar las partes de un email", "Lee: " + EMAIL + " ¿Para quién es el mensaje?", ["La pregunta pide el destinatario.", "Busco la línea To."], "Para el equipo azul (Blue Team)"),
    ],
    [
        ("Responder con lo que a uno le parece, por ejemplo suponer que el café vende helado.", "Se agrega información que no está escrita.", "Señala con el dedo la palabra del texto que apoya tu respuesta."),
        ("Confundir Ingredients con Steps.", "Una parte lista cosas y la otra dice acciones.", "Pregunta: ¿es algo que necesito o algo que hago?"),
    ],
    [
        ("Lee: " + MENU + " ¿Cuánto cuesta el sándwich de queso? a) $2.500 b) $2.000 c) $1.500", "b) $2.000", "Junto a cheese dice $2.000."),
        ("Lee: " + RECIPE + " ¿Cuántos plátanos pide la receta? a) uno b) dos c) tres", "b) dos", "Ingredients dice 2 bananas."),
        ("Lee: " + EMAIL + " ¿Qué día es el entrenamiento? a) martes b) jueves c) miércoles", "c) miércoles", "Wednesday significa miércoles."),
    ],
    [
        ("Lee: " + MENU + " ¿Qué recibe gratis quien compra un sándwich hoy? a) agua b) jugo c) tarta", "a) agua", "La línea Today dice free water."),
        ("Lee: " + RECIPE + " ¿Qué se hace justo después de pelar los plátanos? a) servir frío b) licuar un minuto c) poner todo en la licuadora", "c) poner todo en la licuadora", "Es la segunda frase de Steps."),
        ("Lee: " + EMAIL + " ¿Dónde es el entrenamiento? a) en el gimnasio b) en la biblioteca c) en el parque", "a) en el gimnasio", "El texto dice in the gym."),
    ],
    [
        ("Lee: " + MENU + " Escribe en inglés el nombre del postre.", "apple pie", "Aparece después de Dessert."),
        ("Lee: " + EMAIL + " Escribe en inglés las dos cosas que hay que llevar.", "sports shoes y a bottle of water", "Van después de Please bring."),
        ("Lee: " + RECIPE + " Completa con la palabra del texto: «Blend for one ___.»", "minute", "La receta indica el tiempo de licuado."),
    ],
    [
        ("Lee: " + MENU + " Tienes $2.000 y quieres una bebida y nada más. ¿Qué dato te importa mirar? a) el título del café b) los precios de Drinks c) el precio de la tarta", "b) los precios de Drinks", "Solo las bebidas responden a tu necesidad."),
        ("Lee: " + EMAIL + " ¿Qué línea permite saber de qué trata el mensaje sin leerlo entero? a) From b) Subject c) To", "b) Subject", "Subject resume el asunto."),
    ],
    [
        ("Lee: " + MENU + " Pides un sándwich de pollo y un jugo de naranja. ¿Cuánto pagas en total?", "$4.000", "Son $2.500 del sándwich más $1.500 del jugo."),
        ("Lee: " + RECIPE + " Si preparas el doble de la receta, ¿cuántas tazas de leche usas?", "2", "La receta usa una taza y el doble son dos."),
    ],
    [("Lee: " + EMAIL + " Es miércoles y tu hermano sale con zapatos de vestir y sin botella. Según el email, ¿qué debe cambiar? a) llevar solo un cuaderno b) llegar a las 8 a.m. c) llevar zapatillas y agua", "c) llevar zapatillas y agua", "El email pide sports shoes y water.")],
    [
        ("¿Qué parte de una receta lista lo que necesitas? a) Ingredients b) Steps c) Subject", "a) Ingredients", "Allí van los alimentos y cantidades."),
        ("¿Qué signo ayuda a encontrar un precio? a) @ b) % c) $", "c) $", "El signo peso acompaña los precios."),
        ("En un email, ¿qué indica From? a) quién lo envía b) quién lo recibe c) el asunto", "a) quién lo envía", "From significa de parte de."),
    ],
    task("Usa este menú: «Soup $1.800. Salad $2.200. Lemonade $1.200. Yogurt $900.» (soup = sopa, salad = ensalada). Arma un almuerzo con dos cosas y escribe en inglés qué pides y en español cuánto pagas y dónde miraste cada dato.",
         "I want soup and lemonade, please. Pago $3.000: la sopa vale $1.800 y la limonada $1.200.",
         ["Elige dos cosas del menú.", "La suma es correcta.", "Escribe la petición en inglés con please."],
         "La petición escrita y la suma.",
         ["Pedir algo que no está en el menú.", "Sumar precios de otro plato."],
         "Comprueba cada precio volviendo al menú."),
    "Subraya en la receta las cantidades con un color y las acciones con otro.",
    "Escribe un menú original de cuatro cosas y tres preguntas para una persona de tu casa.",
)

# ------------------------------------------------------------------ clase 3: ideas generales y estrategia
LOST = "«LOST CAT! Her name is Nube. She is small and white with a black tail. She likes fish. I last saw her near the school on Monday. If you find her, please come to the green house. Thank you! Josefa.» (lost = perdido, tail = cola, find = encontrar)"
CLEAN = "«Dear neighbors, our park has a lot of litter. Let's clean it together on Saturday at 10. We will give you gloves and bags. Children are welcome with an adult. The Park Club.» (litter = basura, gloves = guantes)"
RAINY = "«Hi Leo, it is raining here, so we can't play outside. Do you want to play board games at my house? Mum is making popcorn. Write back soon. Isi.» (outside = afuera, board games = juegos de mesa, popcorn = cabritas)"

lesson(
    3,
    "El cartel, la carta y el mensaje escritos en los ejercicios, hoja y lápiz.",
    "Aprenderé una estrategia en tres miradas para saber de qué trata un texto completo y distinguir la idea general de los detalles.",
    ["Sé reconocer el propósito de una nota o invitación.", "Sé buscar un dato escrito."],
    [
        "La idea general (main idea) es lo más importante que dice el texto completo. Un detalle (detail) es un dato pequeño que la acompaña, como un color, un día o una comida. Un cartel puede tener muchos detalles y una sola idea general.",
        "Estrategia de tres miradas. Primera: lee el título, el saludo o la firma. Segunda: busca las palabras que se repiten o que conoces, y no te detengas en las difíciles. Tercera: di en una frase corta «El texto trata de…» y comprueba que sirve para todo el texto.",
        "Para probar tu idea, pregunta: si quito este dato, ¿el texto sigue tratando de lo mismo? Si sí, era un detalle. En un cartel de gato perdido, el color de la cola es un detalle; que se busca a una gata es la idea general.",
    ],
    [("main idea", "idea general"), ("detail", "detalle"), ("title", "título"), ("poster", "cartel"), ("message", "mensaje"), ("neighbors", "vecinos"), ("together", "juntos")],
    [
        ("Tres miradas a un cartel", "Lee: " + LOST + " ¿Cuál es la idea general?", ["Miro el título: LOST CAT.", "Veo palabras sobre la gata: name, white, find, call.", "Digo: el texto busca a una gata perdida."], "Josefa busca a su gata perdida"),
        ("Separar un detalle", "En el mismo cartel, ¿She likes fish es idea general o detalle?", ["Quito la frase y el cartel sigue buscando a la gata.", "Entonces es un dato que acompaña."], "Es un detalle"),
    ],
    [
        ("Elegir como idea general el último dato leído.", "El final suele traer un agradecimiento o un detalle.", "Vuelve al título y resume el texto completo."),
        ("Dar una idea tan amplia como «habla de animales».", "No dice qué pasa con ese animal.", "Agrega la acción: se busca a una gata."),
    ],
    [
        ("Lee: " + CLEAN + " ¿De qué trata la carta? a) de vender guantes y bolsas a los vecinos b) de limpiar juntos el parque c) de un campeonato", "b) de limpiar juntos el parque", "Let's clean it together resume la carta."),
        ("Lee: " + LOST + " ¿Qué palabras del título dan el tema? a) green house b) LOST CAT c) Thank you", "b) LOST CAT", "El título anuncia un gato perdido."),
        ("Lee: " + RAINY + " ¿Quién firma el mensaje? a) Leo b) Mum c) Isi", "c) Isi", "El nombre aparece al final."),
    ],
    [
        ("Lee: " + RAINY + " ¿Cuál es la idea general? a) Isi invita a Leo a jugar en su casa b) Isi explica cómo hacer cabritas c) Leo está enfermo", "a) Isi invita a Leo a jugar en su casa", "La pregunta Do you want to play lo muestra."),
        ("Lee: " + CLEAN + " ¿Cuál de estos es un detalle? a) El parque necesita limpieza entre todos. b) We will give you gloves and bags.", "b) We will give you gloves and bags.", "Es un dato de apoyo para la actividad."),
        ("Lee: " + LOST + " ¿Qué dato ayuda a reconocer a la gata? a) on Monday b) Thank you c) white with a black tail", "c) white with a black tail", "Describe cómo se ve."),
    ],
    [
        ("Lee: " + CLEAN + " ¿Qué título resume mejor la carta? a) Park clean-up day b) My new gloves c) A day at school", "a) Park clean-up day", "Nombra la actividad principal, clean-up (limpieza)."),
        ("Lee: " + RAINY + " Completa en español: Leo no puede jugar afuera con Isi porque está ___.", "lloviendo", "El mensaje dice it is raining."),
        ("Lee: " + LOST + " Escribe en inglés el nombre de la gata.", "Nube", "La frase Her name is lo presenta."),
    ],
    [
        ("Lee: «The library opens a comic corner. There are new comics, soft chairs and a quiet table. Come after class.» (corner = rincón, quiet = tranquilo). ¿Qué opción es la idea general? a) las sillas del nuevo rincón son muy blandas b) la biblioteca abre un rincón de cómics c) hay una mesa tranquila", "b) la biblioteca abre un rincón de cómics", "Las otras dos solo describen el rincón."),
        ("Una niña no entiende la palabra litter en la carta del parque. ¿Qué estrategia le sirve? a) dejar de leer apenas aparece una palabra nueva b) leer las palabras cercanas, como clean y bags c) cambiar de texto", "b) leer las palabras cercanas, como clean y bags", "Las palabras vecinas dan pistas del significado."),
    ],
    [
        ("Lee: «Our class has a new pet: a rabbit. We feed it every morning. We clean its house on Fridays. Please wash your hands after you touch it.» (feed = alimentar). ¿Qué frase en español da la idea general? a) por qué los viernes hay clases b) dónde se pueden comprar conejos para el colegio c) cómo cuida el curso a su nueva mascota", "c) cómo cuida el curso a su nueva mascota", "Alimentar, limpiar y lavarse son cuidados."),
        ("En el texto del conejo (Our class has a new pet… We clean its house on Fridays…), ¿qué día se limpia la casa? Responde en inglés.", "Friday", "El dato está en la frase On Fridays."),
    ],
    [("Lee: " + CLEAN + " Tu hermana pequeña quiere ir sola el sábado. Según la carta, ¿puede? a) no, debe ir con una persona adulta b) sí, puede ir sola c) no, la carta dice que los niños no pueden ir", "a) no, debe ir con una persona adulta", "Dice Children are welcome with an adult.")],
    [
        ("¿Qué es main idea? a) un dato pequeño b) el precio c) la idea general", "c) la idea general", "Resume el texto completo."),
        ("¿Cuál es la primera mirada de la estrategia? a) título, saludo o firma b) traducir todo c) contar letras", "a) título, saludo o firma", "Orientan antes de leer."),
        ("Un color o una hora suele ser… a) la idea general b) un detalle c) el título", "b) un detalle", "Acompaña la idea principal."),
    ],
    task("Elige un texto de esta clase (gata perdida, parque o juegos). Haz un dibujo de la idea general, escribe una frase en español que la diga y copia dos detalles en inglés.",
         "Dibujo: personas recogiendo basura. Idea: los vecinos van a limpiar el parque. Detalles: on Saturday at 10; gloves and bags.",
         ["El dibujo muestra la idea general.", "La frase sirve para todo el texto.", "Los dos detalles están copiados sin cambios."],
         "El dibujo, la frase y los detalles.",
         ["Poner un detalle como idea general.", "Inventar datos que no están."],
         "Tapa los detalles: ¿tu frase sigue contando de qué trata el texto?"),
    "Haz las tres miradas en voz alta con el mensaje de Isi.",
    "Escribe un cartel original de tres líneas sobre un objeto perdido y pide a alguien la idea general.",
)

# ------------------------------------------------------------------ clase 4: expresiones de uso común en diálogos e instrucciones
SHOP = "«Seller: Good morning. Can I help you? Boy: Yes, please. How much is this notebook? Seller: It's one thousand pesos. Boy: Here you are. Seller: Thank you. Boy: You're welcome. Bye!» (seller = vendedor, notebook = cuaderno)"
BUMP = "«Girl: Oh! I'm sorry. Did I step on your foot? Man: That's OK. Girl: Excuse me, where is the toilet? Man: It's next to the stairs. Girl: Thank you very much.» (step on = pisar, toilet = baño, stairs = escalera)"
GAME = "«Memory game. Put the cards face down. Take turns. Turn over two cards. If they are the same, keep them. If not, turn them back. The player with more cards wins.» (face down = boca abajo, take turns = jugar por turnos, keep = quedarse con, wins = gana)"

lesson(
    4,
    "Los dos diálogos y las instrucciones escritos en los ejercicios; cartas de papel hechas en casa si quieres jugar.",
    "Aprenderé expresiones de uso común para pedir perdón, pedir permiso, preguntar y agradecer, y a reconocerlas en diálogos e instrucciones.",
    ["Sé saludar y despedirme en inglés.", "Sé buscar un dato escrito."],
    [
        "En los diálogos (dialogues) cada línea comienza con el nombre de quien habla. Hay expresiones que se aprenden completas, como un bloque: I'm sorry (lo siento) se usa cuando hiciste algo que molestó; Excuse me (disculpe) se usa para llamar la atención antes de preguntar o pasar.",
        "Para pedir algo con cortesía se agrega please. Para agradecer: Thank you o Thank you very much; se responde You're welcome (de nada). Si alguien se disculpa, puedes contestar That's OK (está bien). En una tienda oirás Can I help you? y How much is this? Al entregar algo se dice Here you are.",
        "Las instrucciones de un juego usan verbos al comienzo: Put, Take, Turn, Keep. La palabra If (si) abre una condición: If they are the same, keep them. Lee la condición y después lo que hay que hacer.",
    ],
    [("I'm sorry", "lo siento"), ("Excuse me", "disculpe"), ("please", "por favor"), ("You're welcome", "de nada"), ("That's OK", "está bien"), ("How much is this?", "¿cuánto cuesta esto?"), ("Here you are", "aquí tiene")],
    [
        ("Elegir la expresión según la situación", "Quieres preguntar la hora a una persona que está leyendo. ¿Qué dices primero?", ["Todavía no hice nada que moleste: no es I'm sorry.", "Necesito llamar su atención con cortesía."], "Excuse me"),
        ("Seguir una condición", "Lee: " + GAME + " Sacas un perro y un gato. ¿Qué haces?", ["Las cartas no son iguales.", "Busco la frase If not."], "Doy vuelta las cartas boca abajo otra vez"),
    ],
    [
        ("Usar Excuse me para disculparse por romper algo.", "Excuse me sirve para pedir atención o permiso.", "Si ya causaste un daño, di I'm sorry."),
        ("Responder Thank you con Please.", "Please se usa al pedir, no al contestar un gracias.", "Contesta You're welcome."),
    ],
    [
        ("Lee: " + BUMP + " ¿Qué dice la niña al pisar al hombre? a) Excuse me b) I'm sorry c) You're welcome", "b) I'm sorry", "Se disculpa por algo que hizo."),
        ("Lee: " + SHOP + " ¿Qué quiere saber el niño? a) la hora b) el nombre del vendedor c) el precio del cuaderno", "c) el precio del cuaderno", "How much is this pregunta el precio."),
        ("¿Qué se contesta a Thank you? a) You're welcome b) I'm sorry c) How much", "a) You're welcome", "Equivale a de nada."),
    ],
    [
        ("Lee: " + BUMP + " ¿Dónde está el baño? a) junto a la puerta b) en el patio c) junto a la escalera", "c) junto a la escalera", "El hombre dice next to the stairs."),
        ("Lee: " + SHOP + " ¿Cuándo dice el niño Here you are? a) al entregar el dinero b) al entrar a la tienda c) al preguntar la hora", "a) al entregar el dinero", "Viene justo después de saber el precio."),
        ("Lee: " + GAME + " ¿Quién gana? a) quien empieza b) quien tiene más cartas c) quien tiene menos cartas", "b) quien tiene más cartas", "La última frase lo dice."),
    ],
    [
        ("Completa el diálogo: «A: ___, can I pass? B: Sure.» (pass = pasar; sure = claro)", "Excuse me", "Se pide permiso para pasar."),
        ("Completa: «A: How much is the pencil? B: It's two hundred pesos. A: OK. Here you ___.»", "are", "La expresión completa es Here you are."),
        ("Completa: «A: I'm sorry I'm late. B: That's ___. Sit down.» (late = atrasado)", "OK", "That's OK acepta la disculpa."),
    ],
    [
        ("Lee: " + SHOP + " ¿Qué línea del vendedor ofrece ayuda? a) It's one thousand pesos. b) Can I help you? c) Thank you.", "b) Can I help you?", "Help significa ayudar."),
        ("Lee: " + GAME + " ¿Por qué un jugador se queda con dos cartas? a) porque es su cumpleaños b) porque perdió c) porque son iguales", "c) porque son iguales", "Es la condición If they are the same."),
    ],
    [
        ("Ordena las líneas y escribe las letras: (A) It's five hundred pesos. (B) Can I help you? (C) How much is this eraser? (eraser = goma)", "B, C, A", "Primero se ofrece ayuda, luego se pregunta y se responde."),
        ("Un compañero escribió: «You're welcome, I broke your pencil.» Corrige solo la expresión del comienzo.", "I'm sorry", "Romper algo pide una disculpa."),
    ],
    [("En la feria quieres saber cuánto cuesta una pulsera. Elige la mejor pregunta: a) Excuse me, how much is this, please? b) I'm sorry, where is the toilet? c) You're welcome, bye!", "a) Excuse me, how much is this, please?", "Llama la atención y pregunta el precio con cortesía.")],
    [
        ("¿Qué significa Excuse me? a) de nada b) adiós c) disculpe", "c) disculpe", "Sirve para pedir atención."),
        ("¿Qué palabra abre una condición en las instrucciones? a) If b) Put c) Keep", "a) If", "If significa si."),
        ("¿Quién habla en cada línea de un diálogo? a) el nombre antes de los dos puntos b) el último nombre del texto", "a) el nombre antes de los dos puntos", "Así se marca cada turno."),
    ],
    task("Escribe un diálogo de 4 o 5 líneas para una de estas situaciones: (1) comprar un jugo en el kiosco; (2) chocar con alguien en el pasillo; (3) pedir prestada una regla. Usa al menos dos expresiones de la clase y léelo en voz alta con alguien o haciendo las dos voces.",
         "A: Excuse me, can I borrow your ruler, please? B: Sure. Here you are. A: Thank you. B: You're welcome.",
         ["El diálogo corresponde a la situación.", "Usa dos expresiones correctamente.", "Cada línea muestra quién habla."],
         "El diálogo escrito y la lectura en voz alta.",
         ["Usar I'm sorry sin haber causado molestia.", "No indicar quién habla."],
         "Cambia la situación en una línea y ajusta la expresión."),
    "Repite en voz alta las expresiones y haz un gesto para cada una.",
    "Escribe tres instrucciones para un juego de tu invención, una de ellas con If.",
)

# ------------------------------------------------------------------ clase 5: lectura independiente
MAIL = "«From: Sofi. To: Nico. Subject: Sunday picnic. Hi Nico! We are having a picnic on Sunday at 1 p.m. in River Park. My dad is making sandwiches. Can you bring some fruit? Please answer by Friday. Bye, Sofi.» (picnic = picnic, by Friday = a más tardar el viernes)"
RULES = "«Swimming pool rules. Take a shower before you swim. Walk, don't run. Children under ten must come with an adult. No food near the water. The pool closes at 6 p.m.» (shower = ducha, under = menores de, near = cerca de)"
POST2 = "«Dear Tomás, greetings from La Serena! We walk on the beach every morning. Yesterday I saw a big lighthouse. I have a shell for you. Love, Grandma.» (greetings = saludos, lighthouse = faro, shell = concha)"

lesson(
    5,
    "El email, las reglas y la postal escritos en los ejercicios, hoja y lápiz.",
    "Aprenderé a leer por mi cuenta un texto nuevo y a decir su tipo, propósito, idea general y datos, mostrando la pista que usé.",
    ["Sé reconocer varios tipos de texto.", "Sé buscar datos y la idea general."],
    [
        "Ahora usas todo junto. Paso uno: mira la forma. From, To y Subject muestran un email; un título con la palabra rules muestra reglas; Dear y greetings from muestran una carta o postal.",
        "Paso dos: di el propósito y la idea general en una frase. Paso tres: lee la pregunta, busca la palabra clave y copia el dato. Si la pregunta dice when, busca un día o una hora; where pide un lugar; what pide una cosa o acción; who pide una persona.",
        "Las reglas (rules) usan órdenes: Take, Walk. Don't y No indican algo prohibido; must indica obligación. Al final comprueba cada respuesta señalando la línea del texto. Si no encuentras la pista, vuelve a leer antes de adivinar.",
    ],
    [("when", "cuándo"), ("where", "dónde"), ("who", "quién"), ("what", "qué"), ("rules", "reglas"), ("must", "deber, estar obligado"), ("answer", "responder")],
    [
        ("Usar la palabra de la pregunta", "Lee: " + MAIL + " Where is the picnic?", ["Where pide un lugar.", "Busco después de in: River Park."], "In River Park"),
        ("Leer una prohibición", "Lee: " + RULES + " ¿Se puede correr?", ["Busco run.", "La regla dice Walk, don't run."], "No, hay que caminar"),
    ],
    [
        ("Leer Walk, don't run como permiso para correr.", "Se pasó por alto don't.", "Marca las palabras don't y no antes de responder."),
        ("Responder when con un lugar.", "When pregunta por el tiempo.", "Antes de buscar, traduce la palabra de la pregunta."),
    ],
    [
        ("Lee: " + MAIL + " Who writes the email? a) Nico b) Sofi c) Dad", "b) Sofi", "La línea From lo dice."),
        ("Lee: " + RULES + " What time does the pool close? a) 1 p.m. b) 6 p.m. c) 10 a.m.", "b) 6 p.m.", "La última regla da la hora."),
        ("Lee: " + POST2 + " Where is Grandma? a) in River Park b) at school c) in La Serena", "c) in La Serena", "Saluda desde La Serena."),
    ],
    [
        ("Lee: " + MAIL + " ¿Cuál es el propósito? a) invitar a un picnic y pedir fruta b) enseñar a hacer sándwiches c) contar cómo fue un viaje que ya pasó", "a) invitar a un picnic y pedir fruta", "Anuncia el picnic y pide traer algo."),
        ("Lee: " + RULES + " ¿Qué hay que hacer antes de nadar? a) comer b) correr c) ducharse", "c) ducharse", "Take a shower before you swim."),
        ("Lee: " + POST2 + " ¿Qué tiene la abuela para Tomás? a) una concha b) un faro c) un sándwich", "a) una concha", "Escribe I have a shell for you."),
    ],
    [
        ("Lee: " + MAIL + " Escribe en inglés qué debe llevar Nico.", "some fruit", "Sofi pregunta Can you bring some fruit."),
        ("Lee: " + MAIL + " ¿Hasta qué día debe responder Nico? Escríbelo en inglés.", "Friday", "Dice answer by Friday."),
        ("Lee: " + RULES + " Una niña tiene ocho años. ¿Con quién debe ir? Responde en inglés.", "with an adult", "Los menores de diez van acompañados."),
    ],
    [
        ("Lee: " + POST2 + " ¿Qué frase habla de algo que la abuela hizo ayer? a) We walk on the beach b) I saw a big lighthouse c) I have a shell", "b) I saw a big lighthouse", "Yesterday acompaña a saw, un pasado."),
        ("Lee: " + RULES + " ¿Por qué alguien con un helado no debe sentarse junto al agua? a) porque el helado es frío b) porque no se permite comida cerca del agua c) porque la piscina cierra apenas alguien come algo", "b) porque no se permite comida cerca del agua", "La regla es No food near the water."),
    ],
    [
        ("Lee: " + MAIL + " Nico responde: «See you on Saturday at 1 p.m.» Corrige la única palabra equivocada.", "Sunday", "El picnic es el domingo, no el sábado."),
        ("Lee: " + RULES + " Son las 6:30 p.m. ¿Puede Pablo nadar? Responde Yes o No y escribe la hora de cierre.", "No, 6 p.m.", "La piscina ya cerró a las seis."),
    ],
    [("Recibes el email de Sofi (picnic el domingo a la 1 p.m. en River Park; llevar fruta; responder antes del viernes). ¿Qué respuesta sirve? a) Happy birthday to you! b) Walk, don't run. c) Yes, I can come. I will bring apples.", "c) Yes, I can come. I will bring apples.", "Acepta la invitación y ofrece fruta.")],
    [
        ("¿Qué pregunta pide un lugar? a) where b) when c) who", "a) where", "Where significa dónde."),
        ("¿Qué indica must? a) un precio b) un saludo c) obligación", "c) obligación", "Es algo que se debe hacer."),
        ("Antes de entregar una respuesta conviene… a) señalar la línea que la apoya b) adivinar rápido c) borrar la pregunta", "a) señalar la línea que la apoya", "La pista demuestra la respuesta."),
    ],
    task("Responde por escrito al email de Sofi en 3 o 4 líneas en inglés (saludo, si vas o no, qué llevas o una disculpa, despedida). Después anota en español qué datos del email usaste.",
         "Hi Sofi! I'm sorry, I can't come on Sunday. I have a family lunch. Have fun! Nico. (Usé el día del picnic.)",
         ["La respuesta tiene saludo y despedida.", "Responde la invitación con claridad.", "Usa al menos un dato correcto del email."],
         "El email de respuesta y la nota de datos usados.",
         ["Cambiar el día o la hora del picnic.", "No decir si va o no."],
         "Relee el email original y revisa cada dato de tu respuesta."),
    "Haz los tres pasos con la postal y di en voz alta cada pista.",
    "Escribe cuatro reglas para un lugar de tu casa usando Don't y must.",
)
