"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 11 (expresión oral con apoyo visual o digital).

Textos originales; lo que se «escucha» lo lee un adulto. La producción oral libre va en la tarea abierta.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 11"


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


lesson(
    1,
    "Papel, lápices de colores y una persona de tu casa que escuche.",
    "Aprenderé a distinguir si voy a hablar en un diálogo, en una presentación o en un grupo, y qué apoyo visual me ayuda. Así elijo las palabras según quién me escucha.",
    ["Sé saludar con hello y despedirme con goodbye.", "Conozco palabras como school, family y food."],
    [
        "Cuando hablas en inglés, primero piensa en el propósito (purpose: para qué hablas) y en el público (audience: quién te escucha). En un diálogo (dialogue) dos personas se turnan: una pregunta y la otra contesta. En una presentación (presentation) una persona habla a varias y las demás escuchan. En una actividad de grupo (group activity) varias personas colaboran para hacer algo juntas.",
        "Cada situación tiene frases típicas. Un diálogo suele tener preguntas como What's your favourite food? Una presentación empieza con Hello, everyone. Today I'm going to talk about... y termina con Thank you. En un grupo se dice It's your turn (es tu turno) o Let's start (empecemos).",
        "El apoyo visual (visual support) es algo que se mira mientras se habla: un dibujo, una foto, un afiche (poster) o una diapositiva (slide). Sirve si muestra lo mismo que dices. Si hablas de tu comida favorita, un dibujo de esa comida ayuda; un dibujo de un bus no ayuda.",
    ],
    [("dialogue", "diálogo: dos personas se turnan"), ("presentation", "presentación: una persona expone"), ("group activity", "actividad de grupo"), ("audience", "público: quienes escuchan"), ("poster", "afiche"), ("slide", "diapositiva digital"), ("everyone", "todos")],
    [
        ("Reconocer la situación", "«Hello, everyone. Today I'm going to talk about my house.» ¿Es diálogo, presentación o actividad de grupo?", ["Leo Hello, everyone: habla a muchas personas.", "Today I'm going to talk about anuncia un tema.", "Nadie contesta por turnos."], "Es el comienzo de una presentación"),
        ("Escoger el apoyo visual", "Benjamín va a decir: «There are four rooms in my house». ¿Qué dibujo lo apoya: un plano con cuatro piezas o un plato de sopa?", ["Busco las palabras clave: four rooms, house.", "El plano muestra cuatro piezas de una casa.", "El plato de sopa no muestra nada de lo dicho."], "El plano con cuatro piezas"),
    ],
    [
        ("Elegir un dibujo bonito aunque no tenga relación con lo que se dice.", "El público mira una cosa y oye otra, y se confunde.", "Comprueba que el dibujo muestre una palabra clave de tu frase."),
        ("Empezar una presentación diciendo Goodbye.", "Goodbye es para despedirse, no para abrir.", "Empieza con Hello, everyone y deja Goodbye o Thank you para el final."),
    ],
    [
        ("«A: Do you like apples? B: Yes, I do.» ¿Qué situación es? a) un diálogo b) una presentación c) una lista", "a) un diálogo", "Hay dos personas que se turnan para preguntar y contestar."),
        ("¿Qué frase sirve para comenzar a exponer ante el curso? a) Hello, everyone. b) See you tomorrow. c) You're welcome.", "a) Hello, everyone.", "Saluda a todo el público antes de dar el tema."),
        ("En un juego de grupo te dicen It's your turn. ¿Qué significa? a) Es tu turno b) Es tu casa c) Es tu cumpleaños", "a) Es tu turno", "Turn quiere decir turno para participar."),
    ],
    [
        ("«Let's make the poster together. You draw the sun and I write the words.» ¿Qué situación es? a) una actividad de grupo b) una presentación al curso c) una despedida", "a) una actividad de grupo", "Together y el reparto de tareas muestran que colaboran."),
        ("Isidora quiere contar al curso cómo es el clima de su ciudad. ¿Cuál es su propósito? a) informar sobre el clima b) pedir permiso c) vender un paraguas", "a) informar sobre el clima", "Quiere que el curso sepa cómo es el clima."),
        ("«Today I'm going to talk about my family.» ¿De qué tratará la presentación? a) de la familia b) de la comida c) de la escuela", "a) de la familia", "Family significa familia y es el tema anunciado."),
    ],
    [
        ("Vas a decir «My favourite food is pizza». ¿Qué apoyo visual eliges? a) un dibujo de una pizza b) un mapa del colegio c) la foto de un zapato", "a) un dibujo de una pizza", "Muestra la palabra clave de la frase."),
        ("Completa la apertura con una palabra del banco (talk, eat, sleep): «Today I'm going to ___ about my school.»", "talk", "Talk about significa hablar acerca de algo."),
        ("Ordena el diálogo: (1) I like bananas. (2) What fruit do you like? ¿Cuál va primero? a) la frase 2 b) la frase 1", "a) la frase 2", "La pregunta va antes que su respuesta."),
    ],
    [
        ("Gaspar muestra un afiche de un perro mientras dice «My school has a big library». ¿Qué debe cambiar? a) el afiche, por uno de la biblioteca b) el idioma, por español c) nada, está bien", "a) el afiche, por uno de la biblioteca", "El apoyo visual debe mostrar lo mismo que se dice."),
        ("¿Por qué «What about you?» es útil en un diálogo? a) invita a la otra persona a contestar b) termina la conversación c) anuncia un tema al curso", "a) invita a la otra persona a contestar", "Devuelve la pregunta y mantiene los turnos."),
    ],
    [
        ("Tres frases: (1) Thank you for listening. (2) Hello, everyone. (3) My town has a river. Escribe los números en el orden de una presentación.", "2, 3, 1", "Primero se saluda, luego se informa y al final se agradece."),
        ("Corrige la despedida equivocada: «Hello, and thank you for listening» está al final de la charla. ¿Qué palabra reemplaza a Hello? a) Goodbye b) Excuse c) Today", "a) Goodbye", "Al terminar corresponde despedirse, no saludar."),
    ],
    [
        ("En la feria del colegio explicarás a visitantes cómo reciclar. ¿Qué apoyo sirve más? a) un afiche con tres basureros rotulados paper, plastic y glass b) una hoja en blanco", "a) un afiche con tres basureros rotulados paper, plastic y glass", "El afiche muestra las palabras que se explicarán."),
    ],
    [
        ("¿Cuál frase abre una actividad de grupo? a) Let's start. b) Good night. c) I'm sorry.", "a) Let's start.", "Let's start invita a empezar juntos."),
        ("En una presentación, ¿quiénes son la audience? a) quienes escuchan b) quienes dibujan el afiche c) las palabras clave", "a) quienes escuchan", "Audience significa público."),
        ("¿Qué significa slide en esta clase? a) diapositiva b) silla c) puerta", "a) diapositiva", "Es un apoyo digital que se muestra al hablar."),
    ],
    task(
        "Escoge UNA situación: (A) un diálogo sobre tu fruta favorita, (B) una mini presentación de tu pieza, (C) un trabajo de grupo para dibujar el clima. Dibuja un apoyo visual y di en voz alta tres frases a una persona de tu casa. Frases modelo: What fruit do you like? / This is my room. / Let's draw a cloud.",
        "Situación B: dibujo de una pieza. «Hello! This is my room. There is a bed and a blue lamp. Thank you.»",
        ["La frase de inicio corresponde a la situación elegida.", "Dices tres frases en inglés.", "Señalas en el dibujo lo que nombras."],
        "El dibujo y las tres frases dichas en voz alta.",
        ["Leer sin mirar a quien escucha.", "Mostrar un dibujo sin relación con las frases."],
        "Di qué parte del dibujo ayudó a entender y repite una frase mejorada.",
    ),
    "Practica decir en voz alta tres inicios: What do you like?, Hello, everyone y Let's start.",
    "Prepara una segunda versión de tu tarea en otra situación y compara qué frases cambiaron.",
)

lesson(
    2,
    "Papel, lápiz y tarjetas hechas con hojas dobladas.",
    "Aprenderé bloques de palabras (chunks) para exponer y para trabajar en grupo, y usaré palabras clave en tarjetas para recordarlos.",
    ["Sé que una presentación tiene público.", "Conozco This is y I like."],
    [
        "Un chunk es un grupo de palabras que se aprende y se dice junto, como una sola pieza. Al hablar, usar chunks te evita armar cada frase palabra por palabra. Para exponer: This is... (esto es), Here you can see... (aquí puedes ver), My favourite part is... (mi parte favorita es), Any questions? (¿alguna pregunta?).",
        "Para trabajar en grupo: I think... (yo creo), I agree (estoy de acuerdo), I don't agree (no estoy de acuerdo), Can you help me? (¿me ayudas?), Here you are (aquí tienes). Después de This is va una sola cosa; para varias cosas se dice These are...: This is a map, pero These are my drawings.",
        "Una tarjeta de apoyo (cue card) no tiene oraciones completas, solo palabras clave (key words) y quizá un dibujo. Por ejemplo, la tarjeta «market – fruit – Saturday» te recuerda decir: This is the market. You can buy fruit. It opens on Saturday. Miras la tarjeta un momento y luego miras a tu público.",
    ],
    [("chunk", "grupo de palabras que se dice junto"), ("here you can see", "aquí puedes ver"), ("any questions?", "¿alguna pregunta?"), ("I agree", "estoy de acuerdo"), ("I think", "yo creo"), ("key word", "palabra clave"), ("cue card", "tarjeta de apoyo")],
    [
        ("Escoger entre This is y These are", "Muestras dos fotos de animales. ¿Qué chunk usas antes de «my photos»?", ["Cuento las cosas que muestro: dos fotos.", "Son varias.", "Para varias cosas se usa These are."], "These are my photos"),
        ("De la tarjeta a la oración", "Tarjeta: «library – books – quiet». Di una oración con la palabra quiet.", ["La tarjeta habla de la biblioteca.", "Quiet significa tranquilo.", "Armo la oración con The library is."], "The library is quiet"),
    ],
    [
        ("Escribir en la tarjeta todo el discurso y leerlo.", "Al leer se pierde el contacto con el público y la voz suena plana.", "Deja tres palabras clave y un dibujo por tarjeta."),
        ("Decir This are my shoes.", "This es para una cosa y are para varias: no combinan.", "Di These are my shoes o This is my shoe."),
    ],
    [
        ("¿Qué chunk invita a preguntar al final de una exposición? a) Any questions? b) Here you are. c) I agree.", "a) Any questions?", "Pregunta si alguien quiere saber algo más."),
        ("¿Qué significa I agree? a) Estoy de acuerdo b) Tengo hambre c) No sé", "a) Estoy de acuerdo", "Agree es compartir la opinión de otro."),
        ("Entregas las tijeras a tu compañera. ¿Qué dices? a) Here you are. b) Any questions? c) Good night.", "a) Here you are.", "Se usa al pasar algo a alguien."),
    ],
    [
        ("Completa con This o These: «___ is my favourite photo.»", "This", "Hay una sola foto y el verbo es is."),
        ("Completa con This o These: «___ are the animals of my poster.»", "These", "Animals está en plural y el verbo es are."),
        ("«Here you can see a volcano.» ¿Qué hace quien habla? a) señala algo en su apoyo visual b) se despide c) pide permiso", "a) señala algo en su apoyo visual", "Here you can see invita a mirar la imagen."),
    ],
    [
        ("Tu grupo quiere usar color verde y te parece bien. ¿Qué respondes? a) I agree. b) I don't agree. c) Goodbye.", "a) I agree.", "Expresa que aceptas la idea."),
        ("No alcanzas el pegamento y necesitas apoyo. ¿Qué dices? a) Can you help me? b) My favourite part is glue. c) Thank you for listening.", "a) Can you help me?", "Es la forma de pedir ayuda."),
        ("Completa con el banco (think, are, you): «I ___ the title is too small.»", "think", "I think introduce una opinión."),
    ],
    [
        ("¿Cuál es la mejor tarjeta de apoyo? a) «penguin – cold – fish» b) «Hello, my name is Rita and today I am going to talk about the penguin» c) una tarjeta vacía", "a) «penguin – cold – fish»", "Tiene pocas palabras clave que se miran de un vistazo."),
        ("Tarjeta: «grandma – garden – tomatoes». ¿Qué oración sale de ella? a) My grandma grows tomatoes in the garden. b) My uncle drives a red truck. c) I swim in the sea.", "a) My grandma grows tomatoes in the garden.", "Usa las tres palabras clave de la tarjeta."),
    ],
    [
        ("Ordena las palabras: see / Here / can / you / a bridge", "Here you can see a bridge", "El orden es Here, sujeto, can y verbo."),
        ("Corrige cambiando solo la primera palabra: «These is my family.»", "This is my family", "Family se trata aquí como una sola cosa y el verbo es is."),
    ],
    [
        ("Tu compañero propone poner la foto al centro, pero tú prefieres ponerla arriba. ¿Qué dices con respeto? a) I don't agree. I think at the top is better. b) No! Bad idea!", "a) I don't agree. I think at the top is better.", "Dice que no está de acuerdo y propone otra opción."),
    ],
    [
        ("¿Qué es un chunk? a) un grupo de palabras que se dice junto b) una letra sola c) un tipo de dibujo", "a) un grupo de palabras que se dice junto", "Se aprende y se usa como una pieza."),
        ("¿Qué lleva una cue card? a) palabras clave b) todo el discurso c) la lista del curso", "a) palabras clave", "Solo ayuda a recordar las ideas."),
        ("¿Qué chunk presenta tu parte preferida? a) My favourite part is... b) Can you help me? c) Here you are.", "a) My favourite part is...", "Favourite part significa parte preferida."),
    ],
    task(
        "Haz dos tarjetas de apoyo para hablar de UNA opción: (A) «park – trees – play», (B) «kitchen – bread – morning», (C) «beach – sand – summer». En cada tarjeta pon palabras clave y un dibujo. Di cuatro oraciones usando al menos dos chunks de la clase.",
        "Opción A: «This is the park. Here you can see big trees. I play there. Any questions?»",
        ["Las tarjetas no tienen oraciones completas.", "Usas al menos dos chunks.", "Dices cuatro oraciones relacionadas con las palabras clave."],
        "Las dos tarjetas y las cuatro oraciones dichas.",
        ["Leer un texto completo.", "Usar These are con una sola cosa."],
        "Marca el chunk que dijiste con más seguridad y repite el que te costó.",
    ),
    "Repasa los chunks en parejas: una persona dice la situación y la otra dice la frase.",
    "Agrega una tercera tarjeta y responde una pregunta que te hagan sobre tu tema.",
)

lesson(
    3,
    "Una hoja, lápiz y una persona que haga de compañera de conversación.",
    "Aprenderé qué hacer cuando no entiendo, olvido una palabra o me pongo nervioso al hablar: pedir ayuda en inglés, usar gestos y ensayar.",
    ["Conozco chunks como I think y Here you are.", "Sé usar palabras clave."],
    [
        "Todas las personas que aprenden un idioma se traban a veces. Lo importante es seguir comunicándose. Si no oíste bien, di Can you repeat, please? (¿puedes repetir?). Si hablan muy rápido, di Slower, please (más lento). Si no sabes una palabra, pregunta How do you say... in English? (¿cómo se dice... en inglés?).",
        "Si olvidas una palabra, puedes señalar tu dibujo, hacer un gesto (gesture) o describirla con palabras que sí sabes. Si olvidas umbrella (paraguas), puedes decir: You use it when it rains. Para ganar un momento de tiempo, di Let me think (déjame pensar).",
        "Antes de exponer, ensaya (rehearse) dos o tres veces. Habla claro, no muy rápido, haz una pausa después de cada idea y mira al público. No necesitas imitar un acento: basta con que se entienda. Corregirte mientras hablas está bien: puedes decir Sorry, I mean... (perdón, quiero decir).",
    ],
    [("Can you repeat, please?", "¿puedes repetir, por favor?"), ("slower", "más lento"), ("How do you say...?", "¿cómo se dice...?"), ("Let me think", "déjame pensar"), ("gesture", "gesto"), ("rehearse", "ensayar"), ("I mean", "quiero decir")],
    [
        ("Pedir repetición", "Tu profesora dice una instrucción y solo entiendes la primera palabra. ¿Qué dices?", ["No oí o no entendí el resto.", "Necesito oírlo otra vez.", "Uso la frase para pedir repetición, con please."], "Can you repeat, please?"),
        ("Describir una palabra olvidada", "Quieres decir fridge (refrigerador) y no te acuerdas. Dilo de otro modo.", ["Pienso para qué sirve.", "Sirve para guardar comida fría.", "Armo la idea con palabras conocidas."], "It is in the kitchen and the milk is cold there"),
    ],
    [
        ("Quedarse callado y abandonar la presentación al olvidar una palabra.", "El público no sabe si terminaste y se pierde la idea.", "Di Let me think, señala el dibujo o descríbela."),
        ("Hablar muy rápido para terminar pronto.", "Las palabras se juntan y el público no entiende.", "Habla más lento y haz una pausa después de cada idea."),
    ],
    [
        ("¿Qué frase usas si alguien habla demasiado rápido? a) Slower, please. b) Louder, please. c) Goodbye.", "a) Slower, please.", "Slower pide una velocidad menor."),
        ("¿Qué significa Let me think? a) Déjame pensar b) Déjame salir c) Déjame comer", "a) Déjame pensar", "Think es pensar y da un momento de tiempo."),
        ("Quieres saber la palabra inglesa para «volantín». ¿Qué preguntas? a) How do you say «volantín» in English? b) How old is «volantín»?", "a) How do you say «volantín» in English?", "Esa pregunta pide la palabra en inglés."),
    ],
    [
        ("«A: My favourite animal is the owl. B: Sorry, can you repeat, please?» ¿Qué le pasó a B? a) no entendió bien b) quiere irse c) está de acuerdo", "a) no entendió bien", "Pide que A diga la frase de nuevo."),
        ("«I have two cats... sorry, I mean two dogs.» ¿Cuántos perros tiene según la corrección? Responde con el número en inglés.", "two", "Después de I mean viene el dato correcto: two dogs."),
        ("¿Qué quiere decir rehearse? a) ensayar b) borrar c) correr", "a) ensayar", "Es practicar antes de presentar."),
    ],
    [
        ("Olvidaste la palabra scissors (tijeras) mientras expones. ¿Qué descripción ayuda? a) You use them to cut paper. b) They are very happy.", "a) You use them to cut paper.", "Dice para qué sirven y el público adivina."),
        ("Completa con el banco (repeat, sleep, jump): «Can you ___ the last word, please?»", "repeat", "Repeat pide volver a decir algo."),
        ("Dijiste «My brother is six... » y era tu hermana. ¿Cómo te corriges? a) Sorry, I mean my sister. b) Thank you, my sister. c) Slower, my sister.", "a) Sorry, I mean my sister.", "I mean introduce la corrección."),
    ],
    [
        ("Vicente mira solo el suelo y habla muy bajo. ¿Qué consejo le sirve más? a) mirar al público y hablar más fuerte b) hablar más rápido c) quitar el dibujo", "a) mirar al público y hablar más fuerte", "Así lo oyen y notan que les habla."),
        ("¿Por qué conviene ensayar con un reloj? a) para saber si hablas demasiado rápido o te alargas b) para aprender la hora en francés c) para no usar dibujos", "a) para saber si hablas demasiado rápido o te alargas", "El tiempo muestra el ritmo de la exposición."),
    ],
    [
        ("Ordena las palabras para pedir ayuda: you / say / do / How / «cuchara» / in English / ?", "How do you say «cuchara» in English?", "La pregunta empieza con How do you say."),
        ("Completa el diálogo con dos palabras: «A: It is under the chair. B: Slower, ___. Can you ___ it?» (banco: please, repeat)", "please, repeat", "Please suaviza el pedido y repeat solicita oírlo otra vez."),
    ],
    [
        ("Haces un trabajo de grupo por videollamada del curso y el sonido se corta. ¿Qué dices? a) Sorry, I can't hear you. Can you repeat, please? b) I like your shirt.", "a) Sorry, I can't hear you. Can you repeat, please?", "Explica el problema y pide la frase de nuevo."),
    ],
    [
        ("¿Qué puedes hacer si te falta una palabra? a) hacer un gesto o describirla b) terminar sin avisar c) hablar más rápido", "a) hacer un gesto o describirla", "La idea se entiende por otro camino."),
        ("¿Es necesario imitar un acento extranjero? a) no, basta con hablar claro b) sí, siempre", "a) no, basta con hablar claro", "El objetivo es comunicar el significado."),
        ("¿Qué frase corrige algo que dijiste mal? a) Sorry, I mean... b) Here you can see... c) Any questions?", "a) Sorry, I mean...", "Anuncia que viene la versión correcta."),
    ],
    task(
        "Juego de la palabra escondida. Escoge TRES de estas palabras sin decirlas: bed, apple, rain, shoe, book, sun. Descríbelas en inglés o con gestos para que una persona de tu casa las adivine (puede responder en español). Usa al menos una vez Let me think.",
        "Para rain: «Let me think. It is water. It falls from the clouds. You need an umbrella.»",
        ["No dices la palabra escondida.", "Das al menos dos pistas por palabra.", "Usas Let me think."],
        "Las pistas dichas y las palabras adivinadas.",
        ["Traducir la palabra directamente.", "Rendirse en vez de probar otra pista."],
        "Pregunta cuál pista ayudó más y cámbiala por una aún más clara.",
    ),
    "Practica las cuatro frases de ayuda hasta decirlas sin mirar.",
    "Describe dos palabras más difíciles usando You use it to... o You can see it in...",
)

lesson(
    4,
    "Una hoja grande o una diapositiva, lápices de colores y alguien que escuche.",
    "Prepararé y daré una presentación corta con inicio, desarrollo y cierre, con apoyo visual, y responderé una pregunta del público.",
    ["Conozco chunks para exponer.", "Sé pedir que repitan una pregunta."],
    [
        "Una presentación corta tiene tres partes. El inicio (opening) saluda y anuncia el tema: Hello, everyone. Today I'm going to talk about recycling. El desarrollo (body) da dos o tres ideas. El cierre (closing) agradece y abre preguntas: Thank you. Any questions?",
        "Los conectores ordenan las ideas: First (primero), Next (luego), Also (además) y Finally (por último). Escucha el modelo: First, we put paper in the blue box. Next, we wash the plastic bottles. Finally, we take them to the recycling point (punto limpio). Los colores de los contenedores del ejemplo son solo de este modelo.",
        "El apoyo visual puede ser un afiche o una diapositiva digital: un título grande, tres dibujos y pocas palabras. Señala cada dibujo cuando lo nombras y sigue el mismo orden. Al final escucha la pregunta, pide repetirla si hace falta y contesta con una oración corta, por ejemplo: Yes, we do. o It is in my school.",
    ],
    [("opening", "inicio de la presentación"), ("body", "desarrollo"), ("closing", "cierre"), ("first", "primero"), ("next", "luego"), ("also", "además"), ("finally", "por último"), ("question", "pregunta")],
    [
        ("Armar el orden", "Ideas: (a) Finally, I eat my sandwich. (b) First, I wash my hands. (c) Next, I cut the bread with an adult. Ordénalas.", ["First marca el comienzo: b.", "Next sigue: c.", "Finally cierra: a."], "b, c, a"),
        ("Contestar una pregunta", "Presentaste el huerto del colegio y preguntan: «Are there carrots?» En tu afiche hay zanahorias. Contesta.", ["La pregunta empieza con Are there.", "La respuesta es afirmativa según el afiche.", "Contesto con Yes, there are."], "Yes, there are"),
    ],
    [
        ("Terminar de golpe después de la última idea.", "El público no sabe que acabaste.", "Cierra con Thank you y Any questions?"),
        ("Llenar la diapositiva con párrafos.", "El público lee en vez de escucharte.", "Deja un título, dibujos y palabras sueltas."),
    ],
    [
        ("¿Cuál es una frase de cierre? a) Thank you for listening. b) Today I'm going to talk about water. c) First, open the tap.", "a) Thank you for listening.", "Agradece cuando la exposición termina."),
        ("En una presentación oyes Finally antes de una idea. ¿Qué significa? a) Por último b) Primero c) Nunca", "a) Por último", "Anuncia la idea que cierra la serie."),
        ("¿En qué parte va «Today I'm going to talk about healthy food»? a) inicio b) cierre c) preguntas", "a) inicio", "Anuncia el tema antes de desarrollarlo."),
    ],
    [
        ("«First, I get up. Next, I have breakfast. Finally, I walk to school.» ¿Qué se hace en segundo lugar? a) desayunar b) levantarse c) caminar al colegio", "a) desayunar", "Next introduce have breakfast."),
        ("«We eat vegetables. We also drink water.» ¿Para qué sirve also? a) para añadir otra idea b) para despedirse c) para preguntar", "a) para añadir otra idea", "Also suma información a lo anterior."),
        ("Diapositiva: título «My town», dibujos de una plaza, un río y un puente. ¿Qué oración corresponde? a) There is a bridge in my town. b) There is a rocket in my town.", "a) There is a bridge in my town.", "El puente aparece en la diapositiva."),
    ],
    [
        ("Completa con el banco (First, Finally, Thank): «___, we turn on the computer. Next, we write a title.»", "First", "Es el primer paso de la serie."),
        ("Completa el inicio: «Hello, everyone. Today I'm going to ___ about sea animals.» (banco: talk, thank, think)", "talk", "La fórmula es talk about."),
        ("Preguntan «Is the whale big?» sobre tu afiche de una ballena enorme. a) Yes, it is. b) Yes, he does. c) No, it isn't.", "a) Yes, it is.", "La pregunta usa is y la ballena es grande."),
    ],
    [
        ("Amparo dice las ideas en otro orden que el de sus dibujos. ¿Qué problema causa? a) el público no sabe qué dibujo mirar b) la voz suena más baja c) se acaba el papel", "a) el público no sabe qué dibujo mirar", "Voz e imagen dejan de coincidir."),
        ("¿Qué diapositiva ayuda más? a) título y tres dibujos con una palabra cada uno b) diez líneas de texto pequeño", "a) título y tres dibujos con una palabra cada uno", "Se mira rápido y deja escuchar."),
    ],
    [
        ("Ordena las cuatro partes: (1) Any questions? (2) First, plants need water. (3) Today I'm going to talk about plants. (4) Next, they need light. Escribe los números.", "3, 2, 4, 1", "Se anuncia el tema, se desarrolla en orden y se abren preguntas."),
        ("Corrige el único conector mal puesto: una charla EMPIEZA su primera idea con «Finally, I have a pet.»", "First, I have a pet", "La primera idea se introduce con First."),
    ],
    [
        ("Presentas a visitantes de otro país una comida que comes en casa. Elige el mejor inicio. a) Hello! Today I'm going to talk about a food from my home. b) Thank you, goodbye.", "a) Hello! Today I'm going to talk about a food from my home.", "Saluda y anuncia el tema antes de dar detalles."),
    ],
    [
        ("¿Cuántas partes tiene la presentación modelo? Responde con el número en inglés.", "three", "Son inicio, desarrollo y cierre."),
        ("¿Qué conector va entre la primera y la última idea? a) Next b) Goodbye c) Hello", "a) Next", "Introduce el paso que sigue."),
        ("¿Qué haces si no entiendes una pregunta del público? a) pido que la repitan b) invento cualquier respuesta", "a) pido que la repitan", "Can you repeat, please? permite contestar bien."),
    ],
    task(
        "Prepara una presentación de cinco a siete oraciones sobre UNO de estos temas, con un afiche o diapositiva de tres dibujos: (A) My balanced lunch (rice, salad, fruit), (B) Taking care of water (close the tap, short shower, water plants), (C) My favourite technology (tablet, camera, radio). Preséntala y contesta una pregunta.",
        "Tema B: «Hello, everyone. Today I'm going to talk about water. First, close the tap. Next, take a short shower. Finally, water plants in the evening. Thank you. Any questions?»",
        ["Tiene inicio, desarrollo y cierre.", "Usa al menos dos conectores.", "Los dibujos siguen el orden de las ideas.", "Contesta una pregunta con una oración corta."],
        "El apoyo visual y la presentación dicha (grabada solo si un adulto lo permite).",
        ["Leer párrafos desde la diapositiva.", "Olvidar el cierre."],
        "Pide a quien escuchó que repita una idea; si no puede, di esa parte más lento.",
    ),
    "Practica el inicio y el cierre hasta decirlos sin tarjeta.",
    "Presenta otro de los temas cambiando de público: ahora a una persona menor, con oraciones más cortas.",
)
