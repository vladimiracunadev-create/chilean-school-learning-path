"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 12 (diálogos y funciones del nivel).

Reparto: clase 1 cortesía e instrucciones; 2 rutinas, gustos y posesiones; 3 cantidades y preguntas;
4 apariencia, posición y clima; 5 información sobre un tema y recontar un cuento.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 12"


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
    "Una persona de tu casa para turnarse, papel y lápiz.",
    "Podré saludar, despedirme, agradecer, disculparme, pedir permiso y dar instrucciones sencillas en un diálogo.",
    ["Conozco hello y goodbye.", "Sé que en un diálogo hay turnos."],
    [
        "Para saludar se dice Hello o Hi; según la hora, Good morning (en la mañana), Good afternoon (en la tarde) y Good evening (al comenzar la noche). Good night sirve para despedirse antes de dormir. Otras despedidas son Goodbye, Bye y See you tomorrow (nos vemos mañana).",
        "Thank you agradece y se contesta You're welcome (de nada). Sorry o I'm sorry pide disculpas y se puede contestar That's OK (está bien). Para pedir permiso se usa May I + acción: May I go to the bathroom? May I open the window? La respuesta puede ser Yes, you may o Sorry, not now.",
        "Una instrucción empieza con el verbo, sin decir you: Sit down (siéntate), Stand up (ponte de pie), Close the door, Open your book, Listen. Si agregas please suena amable: Close the door, please. Para prohibir se pone Don't delante: Don't run.",
    ],
    [("Good afternoon", "buenas tardes"), ("See you tomorrow", "nos vemos mañana"), ("You're welcome", "de nada"), ("That's OK", "está bien"), ("May I...?", "¿puedo...?"), ("sit down", "siéntate"), ("stand up", "ponte de pie"), ("don't", "no (prohibición)")],
    [
        ("Pedir permiso", "Quieres tomar agua durante la clase. Pídelo en inglés.", ["Es un permiso: uso May I.", "La acción es drink water.", "Agrego please al final."], "May I drink water, please?"),
        ("Dar una instrucción amable", "Quieres que tu hermano cierre su cuaderno (notebook).", ["La instrucción parte con el verbo close.", "Agrego your notebook.", "Termino con please."], "Close your notebook, please"),
    ],
    [
        ("Decir Good night al llegar al colegio en la mañana.", "Good night se usa para despedirse antes de dormir.", "Al llegar en la mañana di Good morning."),
        ("Preguntar May I to go?", "Después de May I va el verbo sin to.", "Di May I go?"),
    ],
    [
        ("Son las nueve de la mañana y entra tu profesor. ¿Qué dices? a) Good morning. b) Good night. c) You're welcome.", "a) Good morning.", "Es el saludo propio de la mañana."),
        ("Pisaste sin querer a un compañero. ¿Qué corresponde? a) I'm sorry. b) Thank you. c) Good evening.", "a) I'm sorry.", "Es la fórmula para disculparse."),
        ("Alguien te dice Thank you. ¿Qué contestas? a) You're welcome. b) May I? c) Stand up.", "a) You're welcome.", "Significa de nada."),
    ],
    [
        ("«A: May I use your ruler? B: Yes, you may.» ¿Puede A usar la regla? a) sí b) no", "a) sí", "Yes, you may concede el permiso."),
        ("«Don't run in the library.» ¿Qué pide la instrucción? a) no correr en la biblioteca b) correr hacia la biblioteca c) leer corriendo", "a) no correr en la biblioteca", "Don't delante del verbo prohíbe la acción."),
        ("«A: Sorry I'm late. B: That's OK. Sit down, please.» ¿Qué debe hacer A? a) sentarse b) irse c) ponerse de pie", "a) sentarse", "Sit down significa siéntate."),
    ],
    [
        ("Completa con el banco (May, Do, Am): «___ I open the window?»", "May", "May I introduce el pedido de permiso."),
        ("Pide a tu compañera que se ponga de pie. a) Stand up, please. b) Sit down, please. c) Close up, please.", "a) Stand up, please.", "Stand up significa ponerse de pie."),
        ("Tu prima te presta su lápiz. ¿Qué dices al recibirlo? a) Thank you. b) I'm sorry. c) Good night.", "a) Thank you.", "Se agradece el préstamo."),
    ],
    [
        ("Hace frío y la puerta está abierta. ¿Qué instrucción resuelve el problema? a) Close the door, please. b) Open your book, please.", "a) Close the door, please.", "Cerrar la puerta evita que entre el frío."),
        ("¿Por qué «Give me that!» suena peor que «May I have that, please?»? a) porque ordena sin pedir permiso b) porque es más largo c) porque está en pasado", "a) porque ordena sin pedir permiso", "May I y please muestran respeto."),
    ],
    [
        ("Ordena: I / go / May / to the office / ?", "May I go to the office?", "El orden es May, sujeto y verbo."),
        ("Completa con dos expresiones del banco (Thank you, You're welcome): «A: Here is your bag. B: ___. A: ___.»", "Thank you, You're welcome", "B agradece y A responde de nada."),
    ],
    [
        ("Son las ocho de la noche, vas a dormir y te despides de tu abuela. ¿Qué dices? a) Good night, grandma. b) Good morning, grandma.", "a) Good night, grandma.", "Es la despedida antes de dormir."),
    ],
    [
        ("¿Cuál es una despedida? a) See you tomorrow. b) Good morning. c) May I?", "a) See you tomorrow.", "Anuncia un próximo encuentro al partir."),
        ("¿Con qué empieza una instrucción como Listen? a) con el verbo b) con la palabra you c) con May", "a) con el verbo", "Las instrucciones omiten el sujeto."),
        ("¿Qué respuesta niega un permiso con amabilidad? a) Sorry, not now. b) Yes, you may.", "a) Sorry, not now.", "Se disculpa y dice que en ese momento no."),
    ],
    task(
        "Representa con una persona de tu casa UNA escena de seis turnos: (A) llegas atrasado a clases, (B) pides prestado un libro, (C) eres docente y das instrucciones. Incluye un saludo o despedida y al menos dos de estas funciones: agradecer, disculparse, pedir permiso, dar instrucciones.",
        "Escena B: «Hello! — Hi! — May I borrow your book? — Yes, you may. — Thank you. — You're welcome.»",
        ["Hay seis turnos.", "Incluye saludo o despedida.", "Usa dos funciones distintas de la lista."],
        "El diálogo representado o escrito.",
        ["Usar Good night como saludo.", "Poner to después de May I."],
        "Cambia de rol y repite la escena con un permiso distinto.",
    ),
    "Practica en voz alta cinco instrucciones haciendo la acción.",
    "Crea una escena en la tienda con saludo, pedido, agradecimiento y despedida.",
)

lesson(
    2,
    "Papel, lápiz y tres objetos tuyos (por ejemplo, mochila, cuaderno y polera).",
    "Podré contar en un diálogo qué hago cada día, qué me gusta o no y qué cosas son mías o de otros.",
    ["Sé saludar.", "Conozco apple, bag y book."],
    [
        "Para las acciones de todos los días usa I + verbo: I get up, I run, I eat, I study, I play, I sleep. Para preguntar: What do you do in the morning? Con they es igual: They run. Con he o she el verbo suma s: She sleeps.",
        "Para gustos di I like...; para lo que no te gusta, I don't like... Puedes unirlo a cosas (I like grapes) o a acciones con -ing (I like swimming). La pregunta es Do you like...? y se contesta Yes, I do o No, I don't.",
        "Para las posesiones: This is my bag (cerca) y That is your bag (lejos). My significa mi y your, tu. También se usa have (tener): I have a bike. They have two cats. Si juntas dos ideas, usa and: This is my cap and that is your cap.",
    ],
    [("get up", "levantarse"), ("study", "estudiar"), ("sleep", "dormir"), ("like", "gustar"), ("this", "esto, este (cerca)"), ("that", "eso, ese (lejos)"), ("my / your", "mi / tu"), ("have", "tener")],
    [
        ("Contar un gusto negativo", "No te gusta la cebolla (onions). Dilo.", ["Empiezo con I.", "Es negativo: don't like.", "Agrego la comida en plural."], "I don't like onions"),
        ("Cerca y lejos", "Tu gorro está en tu mano y el de Matías, al otro lado de la sala.", ["El mío está cerca: this.", "El suyo está lejos: that.", "Le hablo a Matías: your."], "This is my cap and that is your cap"),
    ],
    [
        ("Decir I no like fish.", "En inglés la negación del presente necesita don't.", "Di I don't like fish."),
        ("Contestar Yes, I like a la pregunta Do you like milk?", "La respuesta corta repite el auxiliar do.", "Di Yes, I do."),
    ],
    [
        ("¿Qué significa I get up? a) Me levanto b) Me acuesto c) Me baño", "a) Me levanto", "Get up es levantarse de la cama."),
        ("¿Cuál frase dice que algo te gusta? a) I like strawberries. b) I have to go. c) I am ten.", "a) I like strawberries.", "Like expresa gusto."),
        ("Respuesta corta negativa a «Do you like soup?» a) No, I don't. b) No, I like. c) No, it isn't.", "a) No, I don't.", "La pregunta usa do."),
    ],
    [
        ("«I get up at seven and I have breakfast. I don't like coffee; I drink milk.» ¿Qué bebe quien habla? a) leche b) café c) jugo", "a) leche", "Dice I drink milk y rechaza el café."),
        ("«That is your kite.» ¿De quién es el volantín? a) de la persona que escucha b) de quien habla", "a) de la persona que escucha", "Your significa tu."),
        ("«They have a small garden.» ¿Qué se informa? a) que ellos tienen un jardín pequeño b) que a ellos no les gustan los jardines", "a) que ellos tienen un jardín pequeño", "Have indica posesión."),
    ],
    [
        ("Completa con el banco (don't, do, am): «I ___ like rainy days; I stay inside and I am bored.»", "don't", "El aburrimiento muestra que no le gustan."),
        ("Preguntan «What do you do at night?» Elige la respuesta lógica. a) I sleep. b) I like blue. c) I have a bag.", "a) I sleep.", "Responde con una acción de la noche."),
        ("El estuche está en tu mano. a) This is my pencil case. b) That is your pencil case.", "a) This is my pencil case.", "Está cerca y es tuyo."),
    ],
    [
        ("«A: Do you like football? B: No, I don't. I like reading.» ¿Qué invitación le gustará más a B? a) ir a la biblioteca b) jugar un partido", "a) ir a la biblioteca", "B disfruta la lectura y no el fútbol."),
        ("¿Cuál oración está bien para ella (she)? a) She runs in the park. b) She run in the park. c) She running in the park.", "a) She runs in the park.", "Con she el verbo en presente suma s."),
    ],
    [
        ("Ordena: like / Do / dancing / you / ?", "Do you like dancing?", "La pregunta parte con Do."),
        ("Corrige el único error: «They has three books.»", "They have three books", "Con they se usa have."),
    ],
    [
        ("Hay dos mochilas iguales. La roja está en tu espalda y la verde en la mesa lejana de Sara. Dile cuál es cuál. a) This is my bag and that is your bag. b) That is my bag and this is your bag.", "a) This is my bag and that is your bag.", "This señala lo cercano y that lo lejano."),
    ],
    [
        ("¿Qué palabra significa tu? a) your b) my c) they", "a) your", "Se usa para lo de la persona que escucha."),
        ("¿Cómo dices que estudias? a) I study. b) I sleep. c) I run.", "a) I study.", "Study es estudiar."),
        ("¿Qué respuesta afirma un gusto? a) Yes, I do. b) Yes, it is. c) Yes, he is.", "a) Yes, I do.", "Contesta preguntas con Do you."),
    ],
    task(
        "Conversa con una persona de tu casa (ella puede preguntar leyendo estas tarjetas): What do you do in the morning? / Do you like...? / Is this your...? Responde con tus datos o inventados. Incluye dos rutinas, un gusto, un disgusto y una posesión.",
        "«In the morning I get up and I eat bread. Do I like eggs? No, I don't. I like cheese. This is my notebook.»",
        ["Dos acciones cotidianas.", "Un I like y un I don't like.", "Una frase con my, your o have."],
        "El diálogo dicho en voz alta.",
        ["Olvidar don't.", "Usar this para algo lejano."],
        "Haz tú las preguntas y comprueba que las respuestas cortas sean correctas.",
    ),
    "Nombra objetos cercanos y lejanos con this is y that is.",
    "Cuenta la rutina de otra persona inventada usando he o she y verbos con s.",
)

lesson(
    3,
    "Veinte porotos o papelitos para contar, papel y lápiz.",
    "Podré decir cuántas cosas hay, contar hasta veinte y pedir y dar información sobre edad, objetos y lugares.",
    ["Sé contar hasta diez.", "Conozco my y your."],
    [
        "Del once al veinte: eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen, twenty. Para una cosa se dice There is a book o There is an orange (an va antes de sonido vocal) o There is one book. Para varias: There are two chairs, There are twenty students.",
        "It is a... o It is an... sirve para identificar una cosa: It is a ruler. It is an eraser. Para pedir información: What is this? (¿qué es esto?), Where is the map? (¿dónde está?), Where are my shoes? (con plural, are).",
        "Para la edad se pregunta How old are you? y se responde I am eleven (o I'm eleven years old). Para cantidades: How many pencils are there? (¿cuántos lápices hay?). Se contesta There are fifteen. La pregunta What y la pregunta Where piden cosas distintas: What pide un nombre de cosa y Where pide un lugar.",
    ],
    [("there is / there are", "hay (uno / varios)"), ("twelve", "doce"), ("fifteen", "quince"), ("twenty", "veinte"), ("How old...?", "¿qué edad...?"), ("How many...?", "¿cuántos...?"), ("What", "qué"), ("Where", "dónde")],
    [
        ("Elegir there is o there are", "En la mesa ves 14 cucharas (spoons).", ["Catorce es más de una.", "Uso There are.", "14 se dice fourteen."], "There are fourteen spoons"),
        ("a o an", "Identifica un huevo (egg).", ["Egg empieza con sonido vocal.", "Corresponde an.", "Uso It is."], "It is an egg"),
    ],
    [
        ("Decir I have eleven years.", "En inglés la edad se dice con el verbo be, no con have.", "Di I am eleven."),
        ("Decir There is three dogs.", "Is es singular y three dogs es plural.", "Di There are three dogs."),
    ],
    [
        ("¿Qué número es thirteen? a) 13 b) 30 c) 3", "a) 13", "Thirteen es trece."),
        ("¿Qué pregunta pide la edad? a) How old are you? b) Where are you? c) What is this?", "a) How old are you?", "How old pregunta la edad."),
        ("Completa con a o an: «It is ___ apple.»", "an", "Apple empieza con sonido vocal."),
    ],
    [
        ("«There are eighteen desks and one board.» ¿Cuántas mesas hay? Escribe la cifra.", "18", "Eighteen es dieciocho."),
        ("«A: Where is the glue? B: It is in the box.» ¿Qué quería saber A? a) el lugar del pegamento b) el color del pegamento c) cuántos hay", "a) el lugar del pegamento", "Where pregunta dónde."),
        ("«A: What is this? B: It is a compass.» (compass = compás) ¿Qué hace B? a) identifica el objeto b) dice cuántos hay", "a) identifica el objeto", "It is a nombra lo que es."),
    ],
    [
        ("Completa con el banco (is, are): «There ___ twelve chairs.»", "are", "Twelve chairs es plural."),
        ("En un estuche hay 9 lápices rojos y 7 azules. ¿Qué dices del total? a) There are sixteen pencils. b) There are sixty pencils. c) There are seventeen pencils.", "a) There are sixteen pencils.", "Nueve más siete son dieciséis, sixteen."),
        ("Quieres saber dónde están tus llaves (keys). a) Where are my keys? b) Where is my keys? c) How old are my keys?", "a) Where are my keys?", "Keys es plural y pide are."),
    ],
    [
        ("«A: How many cups are there? B: ___» Se ven 20 tazas. a) There are twenty. b) I am twenty. c) It is twenty.", "a) There are twenty.", "How many se contesta con There are."),
        ("Julián tiene 11 años y le preguntan How old are you? ¿Cuál respuesta es correcta? a) I'm eleven. b) I have eleven. c) There are eleven.", "a) I'm eleven.", "La edad usa el verbo be."),
    ],
    [
        ("Ordena: many / How / are / windows / there / ?", "How many windows are there?", "How many va seguido del plural y de are there."),
        ("Corrige el único error: «There are a clock on the wall.»", "There is a clock on the wall", "A clock es uno solo."),
    ],
    [
        ("Para un cumpleaños hay 12 platos y 15 invitados. a) There are twelve plates, so we need three more. b) There are fifteen plates.", "a) There are twelve plates, so we need three more.", "Faltan tres platos para llegar a quince."),
    ],
    [
        ("¿Qué número es twenty? a) 20 b) 12 c) 2", "a) 20", "Twenty es veinte."),
        ("¿Qué palabra pregunta por un lugar? a) Where b) What c) How old", "a) Where", "Where significa dónde."),
        ("Para una sola naranja, ¿qué dices? a) There is an orange. b) There are an orange.", "a) There is an orange.", "Es singular y orange pide an."),
    ],
    task(
        "Pon sobre la mesa porotos o papelitos en dos grupos (entre 1 y 20 cada uno) y dos objetos. Una persona de tu casa pregunta How many...?, What is this?, Where is...? y How old are you? Responde con oraciones completas.",
        "«How many beans are there? There are seventeen. What is this? It is a spoon.»",
        ["Cuentas correctamente en inglés.", "Usas there is o there are según el número.", "Respondes las cuatro preguntas."],
        "Las preguntas y respuestas dichas.",
        ["Usar have para la edad.", "Confundir thirteen con thirty."],
        "Cuenta de nuevo y corrige el número o el verbo que falló.",
    ),
    "Cuenta del uno al veinte hacia adelante y desde el diez hacia atrás.",
    "Cambia de rol y formula tú cuatro preguntas sobre tu pieza.",
)

lesson(
    4,
    "Una caja, un objeto pequeño no peligroso (una goma), papel y lápices.",
    "Podré describir cómo son y dónde están las cosas, personas y lugares, hablar del clima y responder preguntas de sí o no.",
    ["Sé usar there is y there are.", "Conozco algunos colores."],
    [
        "Para describir usa The... is + adjetivo: The tree is tall (alto). La cualidad va después de is o antes del nombre: It is a tall tree. Puedes agregar información con and: It is big and black. Adjetivos útiles: big, small, tall, short, long, old, new, happy.",
        "La posición se dice con on (sobre), in (dentro) y under (debajo): The ball is on the table. The socks are in the drawer. The cat is under the bed. El clima se describe con Today is sunny, cloudy, rainy, windy o cold.",
        "Para preguntas de sí o no se pone Is o Are al comienzo: Is he your father? Yes, he is / No, he isn't. Are they students? Yes, they are / No, they aren't. Is this your hat? Yes, it is / No, it isn't. La respuesta corta usa el mismo sujeto (he, they, it) y el mismo verbo.",
    ],
    [("tall / short", "alto / bajo"), ("old / new", "viejo / nuevo"), ("on / in / under", "sobre / dentro / debajo"), ("sunny", "soleado"), ("cloudy", "nublado"), ("rainy", "lluvioso"), ("windy", "ventoso"), ("isn't / aren't", "no es / no son")],
    [
        ("Agregar información", "Un perro es pequeño y café (brown).", ["Parto con It is.", "Digo el tamaño: small.", "Agrego el color con and."], "It is small and brown"),
        ("Respuesta corta", "«Is he your uncle?» Señalan a un hombre que sí es tu tío.", ["La pregunta usa Is y he.", "La respuesta es afirmativa.", "Repito sujeto y verbo."], "Yes, he is"),
    ],
    [
        ("Contestar Yes, he's a la pregunta Is he your brother?", "En la respuesta corta afirmativa no se contrae.", "Di Yes, he is."),
        ("Decir The book is in the table cuando está apoyado encima.", "In es dentro; sobre una superficie es on.", "Di The book is on the table."),
    ],
    [
        ("¿Qué significa under? a) debajo b) encima c) dentro", "a) debajo", "Indica un lugar más bajo que otra cosa."),
        ("¿Cómo se dice que hoy está nublado? a) Today is cloudy. b) Today is sunny. c) Today is windy.", "a) Today is cloudy.", "Cloudy viene de cloud, nube."),
        ("¿Cuál es lo contrario de new? a) old b) big c) tall", "a) old", "New es nuevo y old es viejo."),
    ],
    [
        ("«The lamp is on the desk and the bag is under the desk.» ¿Dónde está la mochila? a) debajo del escritorio b) sobre el escritorio c) dentro del escritorio", "a) debajo del escritorio", "El texto dice under the desk."),
        ("«It is long, thin and green. You can eat it. It is a ___.» (banco: cucumber, orange, egg; cucumber = pepino)", "cucumber", "Es el único alargado y verde."),
        ("«A: Are they your cousins? B: No, they aren't. They are my neighbours.» ¿Quiénes son? a) vecinos b) primos c) hermanos", "a) vecinos", "Neighbours significa vecinos y niega que sean primos."),
    ],
    [
        ("Llueve y todo está mojado. a) Today is rainy. b) Today is sunny. c) Today is dry.", "a) Today is rainy.", "Rainy describe un día de lluvia."),
        ("Completa con in, on o under: «The fish swims ___ the fishbowl.»", "in", "El pez está dentro de la pecera."),
        ("«Is this your jacket?» No es tuya. a) No, it isn't. b) No, he isn't. c) No, I don't.", "a) No, it isn't.", "La chaqueta se reemplaza por it."),
    ],
    [
        ("Pista: «The park is big and quiet. There are old trees.» ¿Qué dibujo corresponde? a) un parque amplio con árboles viejos b) una calle estrecha llena de autos", "a) un parque amplio con árboles viejos", "Coinciden el tamaño, la calma y los árboles."),
        ("«Is she your teacher?» ¿Qué respuesta usa el sujeto correcto? a) Yes, she is. b) Yes, he is. c) Yes, they are.", "a) Yes, she is.", "She repite el sujeto de la pregunta."),
    ],
    [
        ("Ordena, nombrando primero el tamaño y después el color: and / is / The / white / house / small", "The house is small and white", "Primero el sujeto, luego is y los dos adjetivos unidos con and."),
        ("Corrige el único error: «Are they happy? Yes, they is.»", "Yes, they are", "They va con are."),
    ],
    [
        ("Tu mamá busca sus lentes (glasses). Están encima del libro. a) They are on the book. b) They are under the book. c) It is in the book.", "a) They are on the book.", "Glasses es plural y están encima."),
    ],
    [
        ("¿Qué palabra une dos descripciones? a) and b) on c) is", "a) and", "And agrega otra cualidad."),
        ("¿Qué significa windy? a) ventoso b) caluroso c) nevado", "a) ventoso", "Viene de wind, viento."),
        ("Respuesta negativa a «Is he your father?» a) No, he isn't. b) No, he aren't.", "a) No, he isn't.", "He lleva isn't."),
    ],
    task(
        "Esconde una goma en, sobre o debajo de la caja sin que miren. La otra persona pregunta Is it in the box?, Is it on...? hasta acertar y tú contestas con respuesta corta. Después describe la goma con dos adjetivos y di cómo está el clima hoy.",
        "«Is it in the box? No, it isn't. Is it under the box? Yes, it is. It is small and white. Today is sunny.»",
        ["Respuestas cortas correctas.", "Usa in, on o under según la posición real.", "Descripción con and.", "Una frase de clima verdadera."],
        "El juego de preguntas y la descripción.",
        ["Confundir in con on.", "Contestar solo yes sin sujeto ni verbo."],
        "Repite con otra posición y corrige la preposición si hizo falta.",
    ),
    "Describe tres objetos de tu casa con color, tamaño y lugar.",
    "Describe un lugar real o imaginario con cuatro oraciones y el clima que tiene.",
)

lesson(
    5,
    "Papel, lápices y una persona que escuche.",
    "Podré dar información sobre un tema que conozco y volver a contar un cuento corto siguiendo sus ilustraciones.",
    ["Sé usar is, are y have.", "Sé describir posiciones."],
    [
        "Para informar sobre un tema conocido usa oraciones con is, are, have, eat o read: Penguins are birds. They have two wings. They eat fish. Si hablas de uno solo (the penguin, he, it) el verbo cambia: is, has, eats, reads. Con they o con un plural: are, have, eat, read.",
        "Volver a contar (retell) es narrar otra vez un cuento con tus palabras. Las ilustraciones ayudan: mira una por una, di quién aparece, dónde está y qué hace. Usa There is, There are y verbos como run, play, have: There is a girl. She has a kite.",
        "Cuento modelo con cuatro dibujos. Dibujo 1: «There is a boy, Leo, in the garden. He has a red ball.» Dibujo 2: «His dog runs and takes the ball.» Dibujo 3: «The ball is under a bush.» Dibujo 4: «Leo and the dog play together.» (bush = arbusto). Une las partes con First, Then (entonces) y In the end (al final).",
    ],
    [("retell", "volver a contar"), ("picture", "dibujo, ilustración"), ("bird", "ave"), ("wing", "ala"), ("has", "tiene (él, ella, eso)"), ("then", "entonces, después"), ("in the end", "al final")],
    [
        ("De uno a varios", "«The llama eats grass.» Dilo de las llamas.", ["Cambio The llama por Llamas.", "Con plural el verbo no lleva s.", "Mantengo el resto."], "Llamas eat grass"),
        ("Contar un dibujo", "Dibujo: una niña lee bajo un árbol.", ["Digo quién hay: There is a girl.", "Digo qué hace: She reads.", "Digo dónde: under a tree."], "There is a girl. She reads under a tree"),
    ],
    [
        ("Decir The cat have four legs.", "The cat es uno solo y pide has.", "Di The cat has four legs."),
        ("Contar el final antes que el comienzo.", "Quien escucha no entiende qué pasó primero.", "Señala los dibujos en orden y usa First, Then, In the end."),
    ],
    [
        ("¿Qué verbo corresponde? «Bees ___ honey.» a) make b) makes c) making", "a) make", "Bees es plural y el verbo no lleva s."),
        ("¿Qué significa then en un cuento? a) después b) nunca c) arriba", "a) después", "Introduce lo que ocurre a continuación."),
        ("¿Con cuál sujeto se usa has? a) the horse b) the horses c) they", "a) the horse", "Has acompaña a un solo animal o persona."),
    ],
    [
        ("Cuento modelo: «There is a boy, Leo, in the garden. He has a red ball. His dog runs and takes the ball.» ¿Quién toma la pelota? a) el perro b) Leo c) un gato", "a) el perro", "His dog takes the ball."),
        ("En el cuento de Leo, «The ball is under a bush». ¿Dónde está la pelota? a) debajo de un arbusto b) sobre un árbol c) dentro de la casa", "a) debajo de un arbusto", "Under significa debajo."),
        ("«Whales are big. They live in the sea.» ¿De qué informa el texto? a) de las ballenas b) de las aves c) de los barcos", "a) de las ballenas", "Whales es el sujeto."),
    ],
    [
        ("Completa con is o are: «The condor ___ a very big bird.»", "is", "El sujeto es uno solo."),
        ("Completa con has o have: «Spiders ___ eight legs.»", "have", "Spiders es plural."),
        ("Dibujo: dos niños juegan en la playa. a) There are two children. They play on the beach. b) There is two children. He plays on the beach.", "a) There are two children. They play on the beach.", "Son dos y concuerdan el verbo y el sujeto."),
    ],
    [
        ("Ordena el cuento de Leo: (1) Leo and the dog play together. (2) The dog takes the ball. (3) Leo has a red ball in the garden. Escribe los números.", "3, 2, 1", "Primero tiene la pelota, luego el perro la toma y al final juegan."),
        ("¿Qué oración NO informa sobre las aves? a) My chair is brown. b) Birds have feathers. c) Many birds fly.", "a) My chair is brown.", "Habla de una silla, no de aves."),
    ],
    [
        ("Corrige el único error: «My grandfather drink tea every morning.»", "My grandfather drinks tea every morning", "Con he el presente suma s."),
        ("Completa con el banco (First, Then, In the end): «___ there is a seed. ___ it grows. ___ there is a flower.»", "First, Then, In the end", "Los conectores siguen el orden del crecimiento."),
    ],
    [
        ("En una exposición sobre el desayuno saludable muestras un dibujo de niños que comen fruta. a) They eat fruit. b) They eats fruit. c) They is fruit.", "a) They eat fruit.", "Con they el verbo va sin s."),
    ],
    [
        ("¿Qué ayuda a volver a contar un cuento? a) las ilustraciones en orden b) el precio del libro", "a) las ilustraciones en orden", "Cada dibujo recuerda un hecho."),
        ("¿Qué oración presenta a un personaje? a) There is a girl. b) In the end.", "a) There is a girl.", "There is introduce a quien aparece."),
        ("¿Qué forma va con it? a) eats b) eat", "a) eats", "It es tercera persona singular."),
    ],
    task(
        "Dibuja cuatro viñetas de UNA historia: (A) una niña, su gato y una caja, (B) un niño planta una semilla, (C) dos amigos y un volantín. Cuéntala señalando cada dibujo y después di dos datos sobre un animal, objeto o planta de tu historia.",
        "Historia A: «There is a girl. She has a cat. Then the cat is in the box. In the end they play. Cats have four legs. They sleep a lot.»",
        ["Cuatro dibujos en orden.", "Al menos una oración por dibujo.", "Usa dos conectores.", "Dos datos con el verbo bien concordado."],
        "Los dibujos y el cuento contado.",
        ["Olvidar la s con he, she o it.", "Contar sin señalar el dibujo."],
        "Vuelve a contar sin leer, mirando solo los dibujos.",
    ),
    "Vuelve a contar el cuento de Leo a partir de cuatro dibujos tuyos.",
    "Cambia el final del cuento y cuéntalo de nuevo.",
)
