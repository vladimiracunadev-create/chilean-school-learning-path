"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 04 (reaccionar a textos escuchados).

Las «escuchas» las lee un adulto; el guion va escrito en el enunciado. Los ejercicios cerrados piden elegir,
completar o corregir; la opinión propia va en la actividad abierta. Textos originales.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN06 OA 04"
ADULT = "Un adulto lee en voz alta (tapa el guion): "
MAT = "Los guiones escritos en cada ejercicio, que lee un adulto; una hoja, lápiz y alguien con quien conversar."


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


# ---------------------------------------------------------------- clase 1: sentimientos
PUPPY = "«Yesterday Mateo found his lost puppy under the stairs. The puppy licked his face. Mateo laughed and hugged it.» (found = encontró, stairs = escaleras, licked = lamió, hugged = abrazó)"
TEST = "«Rocío has a spelling test tomorrow. Her hands are cold and she cannot eat her dinner.» (spelling test = prueba de ortografía, dinner = cena)"

lesson(
    1, MAT,
    "Aprenderé a decir cómo me hace sentir un texto y por qué. Sirve para compartir reacciones con respeto.",
    ["Conozco happy y sad.", "Sé seguir un cuento corto."],
    [
        "Reaccionar es contar qué te pasa con lo que oíste. Para los sentimientos usa I feel... (me siento...) y un adjetivo: happy (feliz), sad (triste), worried (preocupado), surprised (sorprendido), relieved (aliviado), excited (entusiasmado).",
        "Agrega una razón con because: I feel happy because Mateo found his puppy. Para hablar de un personaje usa He feels... o She feels...; con he y she, feel lleva s.",
        "No hay un sentimiento correcto para ti, pero tu razón debe apoyarse en el texto. Para el personaje, en cambio, las pistas indican qué siente: laughed muestra alegría; cold hands y no poder comer muestran nervios.",
    ],
    [("I feel...", "me siento..."), ("worried", "preocupado o preocupada"), ("surprised", "sorprendido"), ("relieved", "aliviado"), ("nervous", "nervioso"), ("because", "porque")],
    [
        ("Leer las pistas del personaje", ADULT + PUPPY + " ¿Cómo se siente Mateo al final?", ["Oigo laughed y hugged.", "Son señales de alegría."], "He feels happy"),
        ("Armar mi reacción", "Quiero decir que me siento aliviado porque encontró al cachorro. ¿Cómo lo digo?", ["Empiezo con I feel relieved.", "Agrego because y el hecho."], "I feel relieved because he found his puppy"),
    ],
    [("Decir I am feel happy.", "Se mezcla am con feel.", "Di I feel happy o I am happy."), ("Dar un sentimiento sin razón.", "Se responde con una sola palabra.", "Agrega because y un hecho del texto.")],
    [
        (ADULT + PUPPY + " ¿Dónde estaba el cachorro? a) bajo la escalera b) en el techo", "a) bajo la escalera", "Se oye under the stairs."),
        (ADULT + TEST + " ¿Cómo se siente Rocío? a) nerviosa b) aburrida", "a) nerviosa", "Manos frías y no poder comer son señales de nervios."),
        ("¿Qué significa I feel worried? a) me siento preocupado b) me siento feliz", "a) me siento preocupado", "Worried es preocupado."),
    ],
    [
        (ADULT + PUPPY + " ¿Qué hecho explica la alegría? a) encontró a su cachorro b) subió una escalera c) perdió un juguete", "a) encontró a su cachorro", "Es la causa que cuenta el texto."),
        (ADULT + TEST + " ¿Qué le preocupa? a) una prueba de mañana b) una fiesta de ayer", "a) una prueba de mañana", "Tiene un spelling test tomorrow."),
        ("¿Qué oración da sentimiento y razón? a) I feel sad because it is raining b) It is raining on the street", "a) I feel sad because it is raining", "Une I feel con because."),
    ],
    [
        ("Completa con la forma correcta: She ___ nervous. (feel)", "feels", "Con she el verbo lleva s."),
        ("Corrige el error: I am feel excited.", "I feel excited", "Sobra am antes de feel."),
        ("Elige el conector: I feel surprised ___ the puppy was under the stairs. Banco: because, but, or.", "because", "Se necesita unir con la razón."),
    ],
    [
        (ADULT + TEST + " ¿Qué respuesta muestra apoyo? a) Don't worry, you can practise tonight b) I like pizza", "a) Don't worry, you can practise tonight", "Responde a su preocupación con ayuda."),
        (ADULT + PUPPY + " Un compañero dice «I feel happy because the puppy ran away». ¿Qué está mal? a) la razón contradice el texto b) la palabra happy no existe", "a) la razón contradice el texto", "El cachorro fue encontrado, no escapó."),
    ],
    [
        (ADULT + "«Leo opened the box and saw a new bike! He did not expect it.» (expect = esperaba). Completa: Leo feels ___. Banco: surprised, tired, hungry.", "surprised", "No lo esperaba, así que se sorprende."),
        (ADULT + "«The lost wallet is back. All the money is there. Uncle Juan smiles.» (wallet = billetera). ¿Qué siente el tío? a) alivio b) miedo", "a) alivio", "Recuperó lo perdido y sonríe."),
    ],
    [("Tu amiga cuenta: «My grandma is coming today!» y salta. ¿Qué respuesta en inglés encaja? a) You are excited b) You are sick", "a) You are excited", "Saltar y la visita muestran entusiasmo.")],
    [("¿Cómo empiezo a contar un sentimiento?", "I feel...", "Luego va un adjetivo."), ("¿Qué agrego para explicar?", "because y una razón", "Conecta con el texto."), ("¿Qué significa relieved?", "Aliviado", "Se usa cuando termina una preocupación.")],
    task("Un adulto lee: «Clara planted a seed and waited. After a week, a small green leaf appeared.» (seed = semilla, leaf = hoja). Di o escribe cómo te sientes y por qué, y cómo crees que se siente Clara.", "I feel happy because the seed grew. Clara feels excited because she waited a week.", ["usa I feel", "da una razón del texto", "habla de Clara con feels"], ["dos oraciones", "conversación breve"], ["no dar razón", "escribir I am feel"], "Agradece su reacción y ayúdale a revisar la s en feels sin corregir su sentimiento."),
    "Haz caras de cinco sentimientos y que otra persona los nombre en inglés.",
    "Cuenta un momento en que te sentiste aliviado usando I felt y because.",
)

# ---------------------------------------------------------------- clase 2: opiniones
MUSIC = "«I think music lessons are great because we play together. My brother disagrees. He thinks they are too noisy.» (disagrees = no está de acuerdo, noisy = ruidosas)"
FOOD = "«In my opinion, the school should sell more fruit. Fruit is fresh and cheap. Chips are not good every day.» (in my opinion = en mi opinión, should = debería, fresh = fresca)"

lesson(
    2, MAT,
    "Aprenderé a dar mi opinión sobre un texto y a decir si estoy de acuerdo. Sirve para conversar sin pelear.",
    ["Sé decir cómo me siento.", "Conozco great, good y because."],
    [
        "Una opinión (opinion) es lo que piensas; un hecho (fact) se puede comprobar. Para opinar usa I think... (pienso que...) o In my opinion... (en mi opinión...). Agrega adjetivos: interesting, useful, boring, fun.",
        "Para responder a otro: I agree (estoy de acuerdo), I disagree (no estoy de acuerdo), I'm not sure (no estoy segura). Agrega una razón con because y usa un tono amable: I see your point (entiendo tu punto).",
        "No digas I am agree: agree ya es un verbo y no lleva am. Tampoco I think is good: la oración necesita un sujeto, como I think it is good.",
    ],
    [("opinion / fact", "opinión / hecho"), ("I think...", "pienso que..."), ("I agree / I disagree", "estoy de acuerdo / en desacuerdo"), ("useful", "útil"), ("boring", "aburrido"), ("I see your point", "entiendo tu punto")],
    [
        ("Separar hecho y opinión", ADULT + FOOD + " «Fruit is fresh» y «the school should sell more fruit»: ¿cuál es el deseo u opinión?", ["Should expresa lo que alguien cree que debe hacerse.", "Además empieza con In my opinion."], "The school should sell more fruit"),
        ("Responder con respeto", ADULT + MUSIC + " ¿Cómo responder si pienso distinto del hermano?", ["Reconozco su punto.", "Digo I disagree y doy una razón."], "I see your point, but I disagree because playing together is fun"),
    ],
    [("Decir I am agree.", "En español se dice «estoy de acuerdo».", "Di I agree, sin am."), ("Contestar que el otro está mal sin razones.", "Se confunde opinar con atacar.", "Usa I disagree because... y un tono amable.")],
    [
        (ADULT + MUSIC + " ¿Quién cree que las clases de música son geniales? a) quien habla b) el hermano", "a) quien habla", "Dice I think music lessons are great."),
        (ADULT + FOOD + " ¿Qué comida no es buena para todos los días? a) las papitas b) la fruta", "a) las papitas", "Se oye Chips are not good every day."),
        ("¿Qué significa I agree? a) estoy de acuerdo b) tengo hambre", "a) estoy de acuerdo", "Agree es concordar."),
    ],
    [
        (ADULT + MUSIC + " ¿Por qué opina así quien habla? a) porque tocan juntos b) porque son silenciosas c) porque duran poco", "a) porque tocan juntos", "Because we play together."),
        (ADULT + MUSIC + " ¿Qué piensa el hermano? a) que son demasiado ruidosas b) que son baratas", "a) que son demasiado ruidosas", "He thinks they are too noisy."),
        ("¿Cuál es una opinión? a) I think running is fun b) A week has seven days", "a) I think running is fun", "La primera depende de quien habla; la otra se comprueba."),
    ],
    [
        ("Corrige el error: I am agree with you.", "I agree with you", "Agree no lleva am."),
        ("Completa: In my ___, the story is interesting. Banco: opinion, fruit, music.", "opinion", "In my opinion introduce lo que pienso."),
        ("Ordena las palabras: think / is / I / it / useful.", "I think it is useful", "La opinión empieza con I think y lleva sujeto."),
    ],
    [
        (ADULT + FOOD + " ¿Qué razón apoya la opinión? a) la fruta es fresca y barata b) las papitas son de colores", "a) la fruta es fresca y barata", "Son las dos razones que se dicen."),
        ("Ana dice «I think recess is too short». Tú piensas igual. ¿Qué respondes? a) I agree b) I disagree", "a) I agree", "Compartes la misma opinión."),
    ],
    [
        (ADULT + "«Tablets are useful at school, but they can distract us.» (distract = distraer). ¿Qué respuesta considera ambos lados? a) They are useful, but we must pay attention b) They are only bad", "a) They are useful, but we must pay attention", "Recoge la ventaja y el riesgo del texto."),
        ("Corrige la oración: I think is boring.", "I think it is boring.", "Después de I think falta el sujeto it."),
    ],
    [("En una conversación de curso oyes: «I think we should plant trees in the yard.» Tú estás de acuerdo porque dan sombra. (shade = sombra) ¿Qué oración dices? a) I agree because they give shade b) I disagree because they give shade", "a) I agree because they give shade", "La sombra es una razón a favor.")],
    [("¿Cómo introduzco mi opinión?", "I think o In my opinion", "Son las dos fórmulas."), ("¿Qué diferencia un hecho de una opinión?", "El hecho se puede comprobar", "La opinión depende de cada persona."), ("¿Cómo digo que no estoy segura?", "I'm not sure", "La frase muestra una duda.")],
    task("Un adulto lee: «Some people say dogs are the best pets. They are friendly, but they need walks every day.» (walks = paseos). Di si estás de acuerdo y da una razón; luego responde a la opinión de otra persona con respeto.", "I disagree because cats are quieter. I see your point, dogs are friendly.", ["usa I think, I agree o I disagree", "da una razón", "responde con respeto"], ["conversación", "dos oraciones escritas"], ["usar I am agree", "descalificar a la otra persona"], "Valora el respeto y la razón, sin exigir una opinión determinada."),
    "Escucha una frase de opinión de alguien de tu casa y responde I agree o I disagree.",
    "Escribe tres oraciones sobre un tema ambiental, una que sea hecho y dos opiniones.",
)

# ---------------------------------------------------------------- clase 3: conexiones con experiencias
CAMP = "«Last January Elisa camped near a lake. At night she heard frogs and could not sleep. In the morning she saw a beautiful sunrise.» (camped = acampó, heard = oyó, sunrise = amanecer)"
COOK = "«Benjamín helped his grandma cook bean soup. He cut the pumpkin with her help and nothing burnt. They ate together.» (pumpkin = zapallo, burnt = quemó)"

lesson(
    3, MAT,
    "Aprenderé a conectar lo que oigo con mi propia experiencia. Sirve para comprender mejor y compartir historias.",
    ["Sé opinar y decir sentimientos.", "Conozco algunos verbos en pasado, como was y saw."],
    [
        "Conectar es decir qué parecido o distinto hay entre el texto y tu vida. Frases útiles: Me too! (yo también), I also... (yo también...), This reminds me of... (esto me recuerda...), It is different for me (para mí es distinto).",
        "Para contar algo pasado usa verbos en pasado: camp -> camped, help -> helped, cook -> cooked. Otros cambian: see -> saw, hear -> heard, go -> went, eat -> ate, feel -> felt.",
        "En las preguntas de pasado se usa Did: Did you camp? Yes, I did. / No, I didn't. Después de did el verbo vuelve a su forma base: Did you see, no Did you saw.",
    ],
    [("Me too!", "¡yo también!"), ("This reminds me of...", "esto me recuerda..."), ("camped / helped", "acampé / ayudé"), ("saw / heard / went", "vi / oí / fui"), ("Did you...?", "¿tú ...? (pasado)"), ("different", "distinto")],
    [
        ("Hallar el parecido", ADULT + CAMP + " Si tú también viste un amanecer, ¿qué puedes decir?", ["Elisa vio un amanecer: she saw a sunrise.", "Digo Me too! y agrego mi experiencia."], "Me too! I saw a sunrise at the beach"),
        ("Preguntar por la experiencia", "Quiero preguntar a un compañero si acampó. ¿Cómo lo digo?", ["Uso Did you.", "El verbo queda en forma base: camp."], "Did you camp last summer?"),
    ],
    [("Decir Did you saw.", "Se pone el pasado dos veces.", "Con did usa see."), ("Contar una experiencia sin relación con el texto.", "Se habla de lo primero que se recuerda.", "Une con una palabra del texto, como camp o cook.")],
    [
        (ADULT + CAMP + " ¿Qué oyó Elisa de noche? a) ranas b) camiones", "a) ranas", "She heard frogs."),
        (ADULT + COOK + " ¿Qué cocinaron? a) sopa de porotos b) una torta", "a) sopa de porotos", "Dice cook bean soup."),
        ("¿Qué significa Me too? a) yo también b) para mí no", "a) yo también", "Expresa que compartes la experiencia."),
    ],
    [
        (ADULT + CAMP + " ¿Cuál es el pasado de hear usado en el texto? a) heard b) hear c) heared", "a) heard", "Hear es irregular y su pasado es heard."),
        (ADULT + COOK + " ¿Quién ayudó a quién? a) Benjamín a su abuela b) la abuela a un vecino", "a) Benjamín a su abuela", "Helped his grandma."),
        ("¿Qué respuesta conecta con la historia de cocinar? a) This reminds me of cooking with my dad b) The sky is grey", "a) This reminds me of cooking with my dad", "Relaciona la historia con una experiencia propia."),
    ],
    [
        ("Completa en pasado: Yesterday I ___ my uncle. (help)", "helped", "Help es regular y suma -ed."),
        ("Corrige el error: Did you went to the lake?", "Did you go to the lake?", "Después de did va la forma base."),
        ("Completa con el pasado de see: Last night I ___ a bright star.", "saw", "See es irregular: saw."),
    ],
    [
        (ADULT + CAMP + " Un niño dice «I camped near the sea». ¿Es igual a Elisa? a) parecido: acampó, pero en otro lugar b) idéntico en todo", "a) parecido: acampó, pero en otro lugar", "Elisa acampó junto a un lago."),
        ("Te preguntan «Did you cook?» y no cocinaste. ¿Qué respuesta corta corresponde? a) No, I didn't b) No, I don't", "a) No, I didn't", "La pregunta está en pasado."),
    ],
    [
        (ADULT + "«Marta went to her first concert and felt very small in the crowd.» (crowd = multitud). Completa la conexión: It is different for me; I ___ very happy at a concert. (feel, en pasado)", "felt", "Felt es el pasado de feel."),
        (ADULT + COOK + " ¿Qué frase usarías si tú nunca has cocinado? a) It is different for me: I never cook b) Me too, I cooked soup", "a) It is different for me: I never cook", "Muestra una diferencia honesta."),
    ],
    [("Un compañero cuenta: «I went to the zoo and saw a penguin.» Tú también fuiste. ¿Cómo empiezas tu respuesta? a) Me too b) It is boring", "a) Me too", "Anuncia una experiencia compartida.")],
    [("¿Qué hago al conectar un texto?", "Comparar con mi experiencia", "Busco parecidos o diferencias."), ("¿Qué forma va tras did?", "La forma base", "El pasado ya lo marca did."), ("Al contar un paseo, ¿qué forma toma go si ya ocurrió?", "went", "Es un verbo irregular.")],
    task("Un adulto lee: «Last winter it rained a lot. Pablo read comics and drank hot chocolate with his sister.» Cuenta un parecido y una diferencia con tu invierno usando verbos en pasado. Puedes inventar si prefieres no contar algo personal.", "Me too! I drank hot milk. It is different for me: I played board games.", ["hay un parecido", "hay una diferencia", "usa verbos en pasado"], ["relato oral", "dos oraciones"], ["usar presente para ayer", "cambiar de tema"], "Escucha la historia con interés y repasa un solo verbo en pasado cada vez."),
    "Pregunta a alguien Did you play today? y responde tú también la pregunta.",
    "Escribe cuatro oraciones sobre un paseo real o inventado con went, saw, ate y felt.",
)

# ---------------------------------------------------------------- clase 4: respuesta integrada
RIVER = "«Our neighbors cleaned the river on Saturday. They filled ten bags with rubbish. Now the ducks are back.» (filled = llenaron, back = de vuelta)"
APP = "«Nadia uses an app to learn new words. She loves it, but her eyes get tired after a long time.» (app = aplicación, tired = cansados)"

lesson(
    4, MAT + " Una ficha con tres líneas: I feel, I think, This reminds me of.",
    "Aprenderé a responder un texto con sentimiento, opinión y conexión juntos, de forma oral o escrita. Sirve para armar un comentario completo.",
    ["Sé usar I feel, I think y Me too.", "Conozco algunos pasados."],
    [
        "Una respuesta completa tiene tres partes. Uno: el sentimiento, I feel... because... Dos: la opinión, I think... Tres: la conexión, This reminds me of... o I also... No es necesario escribir mucho: una oración por parte.",
        "Puedes apoyarte en una plantilla (frame): I feel ___ because ___. I think ___. This reminds me of ___. Cambia los huecos según el texto. Si hablas, mira a tu compañero y deja turnos.",
        "Para seguir la conversación usa What about you? (¿y tú?) y Why do you think so? (¿por qué piensas eso?). Antes de entregar una respuesta escrita revisa la mayúscula, el punto y que cada razón venga del texto.",
    ],
    [("frame", "plantilla de oración"), ("I feel / I think", "me siento / pienso"), ("This reminds me of...", "esto me recuerda..."), ("What about you?", "¿y tú?"), ("Why do you think so?", "¿por qué piensas eso?"), ("proud", "orgulloso")],
    [
        ("Llenar la plantilla", ADULT + RIVER + " Arma la línea del sentimiento.", ["Elijo happy.", "La razón: the ducks are back."], "I feel happy because the ducks are back"),
        ("Seguir el turno", "Acabo de dar mi opinión. ¿Cómo pido la del compañero?", ["Ya dije lo mío y quiero oír al otro.", "Uso una pregunta de turno."], "What about you?"),
    ],
    [("Poner tres oraciones sobre el mismo punto.", "Se repite el sentimiento.", "Reparte: sentimiento, opinión y conexión."), ("Copiar la plantilla sin cambiar los huecos.", "No se lee lo escrito.", "Rellena cada hueco con algo del texto o tuyo.")],
    [
        (ADULT + RIVER + " ¿Quiénes limpiaron el río? a) los vecinos b) los turistas", "a) los vecinos", "Our neighbors cleaned the river."),
        (ADULT + APP + " ¿Para qué usa la aplicación? a) para aprender palabras b) para dibujar", "a) para aprender palabras", "To learn new words."),
        ("¿Qué línea muestra una opinión? a) I think it is a good idea b) I feel sad", "a) I think it is a good idea", "I think introduce una opinión."),
    ],
    [
        (ADULT + RIVER + " ¿Cuál es una conexión? a) This reminds me of cleaning our yard b) I think rivers are important", "a) This reminds me of cleaning our yard", "Relaciona el texto con una experiencia."),
        (ADULT + APP + " ¿Qué problema menciona? a) los ojos se cansan b) la aplicación no funciona c) las palabras son repetidas", "a) los ojos se cansan", "Her eyes get tired."),
        ("¿Qué pregunta pide la razón? a) Why do you think so b) What about you", "a) Why do you think so", "Why pide el porqué."),
    ],
    [
        ("Completa la plantilla: I feel proud ___ my neighbors helped. Banco: because, but, so.", "because", "Falta unir la razón."),
        ("Ordena las partes de un comentario: A) This reminds me of my uncle. B) I feel glad because they helped. C) I think it was useful. Pon primero el sentimiento, luego la opinión y al final la conexión.", "B, C, A", "Sigue el orden de la ficha."),
        ("Corrige: i think the app is useful", "I think the app is useful.", "La oración necesita mayúscula en I y punto."),
    ],
    [
        (ADULT + APP + " (takes breaks = hace pausas) ¿Qué opinión equilibra lo bueno y lo malo? a) I think it is useful if she takes breaks b) I think apps are perfect", "a) I think it is useful if she takes breaks", "Reconoce la utilidad y el cansancio."),
        (ADULT + RIVER + " Un alumno escribe «I feel sad because the ducks are back». ¿Qué debe revisar? a) que la razón calce con el sentimiento b) que ducks lleva mayúscula", "a) que la razón calce con el sentimiento", "El regreso de los patos suele ser una buena noticia en el texto."),
    ],
    [
        (ADULT + "«Tito lost the race, but he finished it.» (race = carrera, finished = terminó, brave = valiente). Elige la respuesta que se apoya en el texto: a) I think Tito is brave because he finished b) I think Tito won the race", "a) I think Tito is brave because he finished", "El texto dice que terminó aunque perdió."),
        ("Corrige la conexión: This remind me of my school.", "This reminds me of my school.", "Con this el verbo lleva s."),
    ],
    [("Una compañera dice: «I felt scared in the dark». Quieres seguir la conversación preguntando la razón. ¿Qué dices? a) Why did you feel scared b) What time is it", "a) Why did you feel scared", "Pregunta por el motivo de su sentimiento.")],
    [("Nombra las tres partes.", "Sentimiento, opinión y conexión", "Forman una respuesta completa."), ("¿Qué pregunto para dar turno?", "What about you?", "Invita a responder."), ("¿Qué reviso al escribir?", "Mayúscula, punto y razón del texto", "Son los controles finales.")],
    task("Elige uno de estos textos, que un adulto lee: (1) «A girl taught her grandpa to send photos.» (taught = enseñó) (2) «A class painted a wall with flowers.» Responde por escrito o hablando con las tres partes de la ficha.", "I feel happy because she helped her grandpa. I think it is useful. This reminds me of teaching my aunt.", ["incluye las tres partes", "la razón viene del texto", "usa oraciones completas"], ["ficha completa", "grabación o relato oral"], ["omitir la conexión", "respuesta que ignora el texto"], "Nombra una parte lograda y propone mejorar una sola de las otras."),
    "Di las tres líneas sobre algo que escuchaste hoy en casa.",
    "Intercambia fichas con alguien y respondan con I agree o I disagree a la opinión del otro.",
)
