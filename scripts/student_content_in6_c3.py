"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 13 (vocabulario y expresiones de uso común)."""
from __future__ import annotations

from student_content_in6_c import ADULT, lesson, m
from student_content_ma01_b import task

OA = "IN06 OA 13"

# ------------------------------------------------------------------ clase 1: vocabulario temático
NOTICE = "«Our school week: On Monday we have biology in the lab. On Wednesday there is a geography quiz. On Friday we visit the pharmacy next to the bakery for a health project.» (lab = laboratorio, quiz = prueba corta, pharmacy = farmacia, bakery = panadería, health = salud)"

lesson(
    OA, 1,
    "Las listas y textos escritos en los ejercicios, papel y lápiz.",
    "Aprenderé a agrupar vocabulario por temas (escuela, salud y barrio) y a reconocer para qué situación sirve cada grupo. Sirve para recordar más palabras y encontrarlas cuando las necesito.",
    ["Conozco algunas materias y lugares en inglés.", "Sé leer textos cortos."],
    [
        "El vocabulario temático son las palabras de un mismo tema. En la escuela: biology (biología), geography (geografía), chemistry (química), textbook (libro de texto), worksheet (hoja de trabajo), quiz (prueba corta). En salud: headache (dolor de cabeza), cough (tos), fever (fiebre), medicine (remedio).",
        "En el barrio: bakery (panadería), pharmacy (farmacia), library (biblioteca), post office (oficina de correos), square (plaza). Agrupar ayuda a la memoria porque cada palabra queda junto a otras que aparecen en la misma situación.",
        "Primero mira el propósito del texto: un aviso escolar traerá palabras de escuela, una receta médica de salud. Cuando una palabra no encaja en el grupo, es la intrusa (odd one out). Para estudiar, haz un mapa: el tema en el centro y las palabras alrededor, cada una con un dibujo.",
    ],
    [("textbook", "libro de texto"), ("worksheet", "hoja de trabajo"), ("headache", "dolor de cabeza"), ("cough", "tos"), ("fever", "fiebre"), ("bakery", "panadería"), ("pharmacy", "farmacia"), ("odd one out", "la palabra que no pertenece")],
    [
        ("Encontrar la intrusa", "Grupo: fever, cough, headache, bakery. ¿Cuál sobra?", ["Fever, cough y headache son problemas de salud.", "Bakery es un lugar donde venden pan."], "Bakery"),
        ("Deducir el tema", NOTICE + " ¿Qué palabras del aviso son materias?", ["Busco asignaturas.", "Biology y geography se estudian en la escuela."], "biology y geography"),
    ],
    [
        ("Memorizar palabras sueltas sin grupo ni imagen.", "Parece más rápido, pero se olvidan.", "Agrupa por tema y dibuja cada palabra."),
        ("Confundir library con librería.", "Se parecen en la forma.", "Library es biblioteca; donde venden libros es bookshop."),
    ],
    [
        m("¿Qué es un headache?", "un dolor de cabeza", "un dolor de pie", "una sala de clases", why="Head es cabeza y ache dolor."),
        m("¿Dónde compras pan?", "at the bakery", "at the library", "at the pharmacy", why="Bakery es panadería."),
        m("¿Cuál es una materia escolar?", "chemistry", "fever", "square", why="Chemistry es química."),
    ],
    [
        m(NOTICE + " ¿Qué ocurre el miércoles?", "una prueba corta de geografía", "una visita a la farmacia", "una clase en el laboratorio", why="Dice on Wednesday there is a geography quiz."),
        m(NOTICE + " ¿Qué lugar está junto a la panadería?", "the pharmacy", "the lab", "the library", why="Dice pharmacy next to the bakery."),
        m("¿Cuál grupo es de salud?", "cough, fever, medicine", "quiz, lab, textbook", "square, bakery, library", why="Las tres se relacionan con estar enfermo."),
    ],
    [
        ("Clasifica en school o health: worksheet, cough, textbook, medicine. Escribe cada grupo.", "school: worksheet, textbook; health: cough, medicine", "Cada palabra pertenece a un tema."),
        ("Completa con library o pharmacy: «I borrow books at the ___ and buy medicine at the ___.» (borrow = pedir prestado)", "library, pharmacy", "En la biblioteca se prestan libros y en la farmacia hay remedios."),
        m("Tu amiga tiene tos. ¿Qué palabra usas?", "cough", "quiz", "bakery", why="Cough significa tos."),
    ],
    [
        m("Un texto tiene fever, medicine y doctor. ¿Cuál es su tema probable?", "una enfermedad", "una excursión", "una prueba", why="Las tres palabras son de salud."),
        m("¿Qué palabra es la intrusa: square, post office, library, chemistry?", "chemistry", "square", "library", why="Las otras son lugares del barrio."),
    ],
    [
        ("Corrige la elección: «I have a bakery. My head hurts.» (hurts = duele). Escribe la oración con la palabra de salud correcta.", "I have a headache", "El dolor de cabeza es headache, no una panadería."),
        ("Escribe en inglés, en este orden, el lugar del barrio donde puedes leer libros y el lugar donde envías una carta.", "library, post office", "Se lee en la biblioteca y se envían cartas en el correo."),
    ],
    [("Eres secretario del curso y debes avisar que el viernes habrá una prueba corta de biología. Completa: «On Friday we have a biology ___.»", "quiz", "Quiz es prueba corta.")],
    [
        ("¿Para qué agrupo palabras por tema?", "Para recordarlas y usarlas juntas", "El grupo refuerza la memoria."),
        ("¿Qué significa odd one out?", "La palabra que no pertenece", "Es la que no comparte el tema."),
        ("¿Dónde se piden libros prestados?", "En la library", "Library es biblioteca."),
    ],
    task("Elige uno de estos temas: escuela, salud o barrio. Dibuja un mapa de palabras con el tema al centro y al menos seis palabras de la clase de ese tema, cada una con un dibujo. Luego di en voz alta tres oraciones usando tres de ellas.", "Tema barrio: bakery, pharmacy, library, post office, square, bus stop. I buy bread at the bakery. I read at the library. I play in the square.", ["las palabras corresponden al tema", "cada palabra tiene dibujo o pista", "las oraciones usan bien las palabras"], ["mapa de palabras", "tres oraciones orales"], ["mezclar temas", "escribir solo en español"], "Encierra las palabras que usaste bien y repasa mañana las que no recordaste sin mirar."),
    "Tapa el significado en la tabla y dilo de memoria.",
    "Crea un segundo mapa con otro tema y busca una palabra que pueda pertenecer a los dos, explicando por qué.",
)

# ------------------------------------------------------------------ clase 2: familias de palabras y frecuentes
STORY = "«My aunt is a baker. She bakes bread every morning in her bakery. Her bread is fresh, so people always come early.» (aunt = tía, every morning = cada mañana, fresh = fresco, so = por eso, early = temprano)"

lesson(
    OA, 2,
    "Las palabras y textos escritos, papel y lápiz.",
    "Aprenderé a usar pistas: familias de palabras, palabras muy frecuentes y el contexto de la oración. Sirve para entender palabras nuevas sin traducir todo.",
    ["Sé agrupar palabras por tema.", "Conozco verbos como play, teach y read."],
    [
        "Una familia de palabras comparte una raíz: bake (hornear), baker (panadero), bakery (panadería). Teach (enseñar), teacher (profesor). Paint (pintar), painter (pintor), painting (pintura). La terminación -er suele indicar la persona que hace la acción.",
        "Las palabras frecuentes aparecen en casi cualquier texto y conviene reconocerlas al instante: the, and, but, because (porque), so (por eso), with (con), always (siempre), sometimes (a veces), never (nunca), before (antes), after (después). No tienen un tema propio, pero unen las ideas.",
        "El contexto son las palabras que rodean a la desconocida. En I was thirsty, so I drank water, drank y water ayudan a entender thirsty: tenía sed. Haz una suposición y comprueba si la oración tiene sentido; si no, busca otra pista o pregunta.",
    ],
    [("word family", "familia de palabras"), ("because", "porque"), ("so", "por eso"), ("always / sometimes / never", "siempre / a veces / nunca"), ("before / after", "antes / después"), ("thirsty", "con sed"), ("context", "contexto")],
    [
        ("Usar la familia", STORY + " ¿Cómo sé qué significa baker?", ["Reconozco bake, hornear.", "La terminación -er indica persona.", "Además dice que hace pan."], "Baker es la persona que hornea pan"),
        ("Usar el contexto", "«It was freezing, so I put on two sweaters.» (put on = me puse). ¿Qué significa freezing?", ["So indica una consecuencia.", "Ponerse dos chalecos ocurre cuando hace mucho frío."], "Que hacía muchísimo frío"),
    ],
    [
        ("Detenerse en cada palabra desconocida.", "Se cree que sin una palabra no se entiende nada.", "Lee la oración entera y usa las pistas."),
        ("Confundir never con always.", "Son frecuentes y opuestas.", "Always es siempre y never es nunca."),
    ],
    [
        m("¿Quién es un teacher?", "la persona que enseña", "el lugar donde se enseña", "la materia que se enseña", why="La terminación -er indica la persona."),
        m("Al unir dos ideas, ¿qué quiere decir because?", "porque", "pero", "antes", why="Because introduce una causa."),
        m("¿Qué palabra pertenece a la familia de paint?", "painter", "pencil", "paper", why="Comparte la raíz paint."),
    ],
    [
        m(STORY + " ¿Por qué la gente llega temprano?", "porque el pan está fresco", "porque la panadería cierra", "porque la tía es profesora", why="So une pan fresco con llegar temprano."),
        m("«Tomi never eats onions.» (onions = cebollas). ¿Qué sabemos?", "no las come en ningún momento", "las come todos los días", "las come a veces", why="Never significa nunca."),
        m("«I wash my hands before lunch.» ¿Cuándo se lava?", "antes de almorzar", "después de almorzar", "mientras almuerza", why="Before significa antes."),
    ],
    [
        ("Completa con painter o painting: «The ___ finished a big ___ of a lake.»", "painter, painting", "El painter es la persona y painting la obra."),
        ("Completa con so o because: «I am tired ___ I ran a lot.»", "because", "Lo que sigue es la causa del cansancio."),
        ("Escribe la persona que hace la acción: play, read.", "player, reader", "Se agrega -er al verbo."),
    ],
    [
        m("«The soup was so salty that nobody ate it.» (soup = sopa, nobody = nadie). ¿Qué significa salty?", "con mucha sal", "muy fría", "muy dulce", why="La palabra comparte raíz con salt y nadie la comió."),
        m("¿Qué oración dice que algo pasa solo algunas veces?", "Sometimes I walk to school", "I always walk to school", "I never walk to school", why="Sometimes significa a veces."),
    ],
    [
        ("«A gardener works with plants.» (works = trabaja). ¿De qué palabra viene gardener y qué hace esa persona? Responde en español.", "Garden, cuida un jardín o huerto", "Gardener viene de garden y trabaja con plantas."),
        ("Corrige la lógica: «I was thirsty, so I put on a sweater.» Cambia la segunda parte para que tenga sentido con thirsty, usando drank water.", "I was thirsty, so I drank water", "La sed se resuelve bebiendo."),
    ],
    [("En un cartel del parque lees «Dog walkers must clean after their dogs.» (must = deben, clean = limpiar). Según la familia de walk, ¿quiénes son los dog walkers?", "Las personas que pasean perros", "Walker es quien camina, aquí con perros.")],
    [
        ("¿Qué suele indicar -er al final de bake o teach?", "La persona que hace la acción", "Baker hornea y teacher enseña."),
        ("¿Qué hago ante una palabra nueva?", "Buscar pistas en la oración", "El contexto ayuda a deducirla."),
        ("En «after class», ¿qué indica after?", "Después de la clase", "Es lo contrario de before."),
    ],
    task("Elige una raíz: sing (cantar), farm (granja) o drive (conducir). Escribe la acción, la persona que la hace (singer, farmer o driver) y dos oraciones propias en las que usen because, always, sometimes o never.", "farm: farmer. The farmer always wakes up early because the animals are hungry.", ["identifica la persona de la familia", "usa una palabra frecuente correctamente", "las oraciones tienen sentido"], ["lista de la familia", "dos oraciones"], ["inventar una terminación", "unir ideas sin relación"], "Subraya la pista que hace entendible tu oración y agrega otra si el sentido queda dudoso."),
    "Lee el texto de la tía panadera y señala tres palabras frecuentes.",
    "Escribe una oración con una palabra desconocida inventada y pide a alguien que adivine su sentido por las pistas.",
)

# ------------------------------------------------------------------ clase 3: expresiones
SICK = "«Yesterday Marco did not have breakfast. He took a shower with cold water and now he has caught a cold. Today he will take medicine and have a rest.» (breakfast = desayuno, shower = ducha, caught = pillado, rest = descanso)"

lesson(
    OA, 3,
    "Las expresiones y textos escritos, papel para tarjetas y lápiz.",
    "Aprenderé expresiones de uso común, como have lunch, catch a cold o do homework, que se aprenden como un solo bloque. Sirve para sonar natural al hablar de la rutina y la salud.",
    ["Conozco verbos como have, take, make y do.", "Sé usar contexto para entender."],
    [
        "Una expresión es un grupo de palabras que se usa junto. Con have: have breakfast (desayunar), have lunch (almorzar), have dinner (cenar), have fun (divertirse), have a rest (descansar). No se traducen palabra por palabra.",
        "Con take: take a shower (ducharse), take a photo (sacar una foto), take medicine (tomar un remedio). Con make: make the bed (hacer la cama), make a mistake (cometer un error), make friends (hacer amigos). Con do: do homework (hacer la tarea), do exercise (hacer ejercicio).",
        "En salud: catch a cold (resfriarse), have a headache (tener dolor de cabeza), feel better (sentirse mejor). Aprende cada expresión entera: si dices make homework o do the bed, se entiende raro. Con he o she cambia solo el verbo: she has lunch, he takes a shower.",
    ],
    [("have lunch", "almorzar"), ("catch a cold", "resfriarse"), ("take a shower", "ducharse"), ("make a mistake", "cometer un error"), ("do homework", "hacer la tarea"), ("make friends", "hacer amigos"), ("have fun", "divertirse"), ("feel better", "sentirse mejor")],
    [
        ("Elegir el verbo de la expresión", "Falta el verbo: «I ___ my homework after school.»", ["Homework pertenece a la expresión do homework.", "Con I no cambia."], "do"),
        ("Expresión en tercera persona", "Di que ella almuerza a la una (one o'clock).", ["La expresión es have lunch.", "Con she, have cambia a has."], "She has lunch at one o'clock"),
    ],
    [
        ("Decir «make homework».", "Se traduce hacer siempre como make.", "La expresión es do homework."),
        ("Decir «take a cold» para resfriarse.", "Se usa take como tomar.", "La expresión es catch a cold."),
    ],
    [
        m("Tu compañero dice que no quiere catch a cold. ¿Qué quiere evitar?", "resfriarse", "tomar agua fría", "atrapar un animal", why="Es una expresión de salud."),
        m("¿Cuál expresión significa cometer un error?", "make a mistake", "do a mistake", "have a mistake", why="Mistake va con make."),
        m("Al mediodía normalmente tú...", "have lunch", "have breakfast", "have a cold", why="Lunch es el almuerzo."),
    ],
    [
        m(SICK + " ¿Qué le pasa a Marco hoy?", "está resfriado", "tiene una prueba", "perdió su cuaderno", why="Dice he has caught a cold."),
        m(SICK + " ¿Qué comida no tomó ayer?", "el desayuno", "el almuerzo", "la cena", why="Did not have breakfast."),
        m(SICK + " ¿Qué hará para recuperarse?", "tomar remedio y descansar", "correr y jugar", "ducharse con agua fría", why="Will take medicine and have a rest."),
    ],
    [
        ("Completa con take, make o do: «___ a photo», «___ the bed», «___ exercise».", "take, make, do", "Cada expresión tiene su verbo fijo."),
        ("Completa con has o takes: «Nora ___ a shower at seven and ___ breakfast at half past seven.»", "takes, has", "Take a shower y have breakfast en tercera persona."),
        m("Llegas a una nueva escuela y quieres tener amigos. ¿Qué dices?", "I want to make friends", "I want to do friends", "I want to catch friends", why="La expresión es make friends."),
    ],
    [
        m("Ignacio estuvo en la lluvia sin abrigo y hoy estornuda. ¿Qué expresión explica?", "He has a cold", "He has lunch", "He has fun", why="Estornudar apunta a un resfrío."),
        m("¿Por qué conviene aprender have lunch completo?", "porque el verbo no se deduce traduciendo", "porque lunch no significa nada", "porque have siempre es comer", why="La combinación es fija y el español usa otro verbo."),
    ],
    [
        ("Corrige: «My brother makes his homework and does the bed.»", "My brother does his homework and makes the bed", "Los verbos estaban intercambiados."),
        ("Ordena una mañana lógica: (1) have breakfast, (2) wake up (despertar), (3) go to school. Escribe los números.", "2, 1, 3", "Primero se despierta, luego desayuna y sale."),
    ],
    [("Un compañero se equivoca en un ejercicio y se pone triste. Completa la frase de apoyo: «Don't worry. Everybody ___ mistakes.»", "makes", "La expresión es make mistakes y everybody pide s.")],
    [
        ("¿Qué expresión significa ducharse?", "Take a shower", "Se aprende como bloque."),
        ("¿Con qué verbo va homework?", "Do", "Se dice do homework."),
        ("¿Qué cambia con he en have fun?", "Have pasa a has", "Solo el verbo se conjuga."),
    ],
    task("Haz tarjetas con seis expresiones de la clase (verbo por un lado, resto por el otro) y combínalas. Luego cuenta un día imaginario usando al menos cuatro. Elige el personaje: un astronauta, una veterinaria o un cocinero.", "The vet takes a shower at six. She has breakfast. She has fun with the animals. Then she has lunch.", ["empareja bien verbo y expresión", "usa cuatro expresiones en el relato", "conjuga el verbo según la persona"], ["tarjetas hechas", "relato oral"], ["cambiar el verbo fijo", "olvidar la s en tercera persona"], "Separa las tarjetas acertadas y repite mañana las que se confundieron."),
    "Haz mímica de una expresión para que otra persona la diga en inglés.",
    "Descubre otra expresión con have o take en un diccionario y escribe una oración propia con ella.",
)

# ------------------------------------------------------------------ clase 4: uso en diálogo
NURSE = "«Nurse: What's the matter? Pía: I have a headache and I can't do my homework. Nurse: Did you have lunch? Pía: No, I didn't. Nurse: Then eat something, drink water and have a rest.» (What's the matter? = ¿qué te pasa?, something = algo)"

lesson(
    OA, 4,
    "El diálogo escrito, que lee un adulto, y una persona para practicar.",
    "Aprenderé a combinar vocabulario temático y expresiones en un diálogo con una función: pedir ayuda, aconsejar o invitar. Sirve para usar lo aprendido en una situación completa.",
    ["Conozco expresiones con have, take, make y do.", "Sé palabras de salud y escuela."],
    [
        "Un diálogo tiene una función: contar un problema, aconsejar, invitar o aceptar. Para preguntar qué pasa usa What's the matter? y se responde I have a headache o I have a cold. Para aconsejar usa órdenes amables: Drink water. Have a rest. Take your medicine.",
        "Para invitar usa Do you want to...?: Do you want to have lunch with me? Para aceptar: Yes, great! y para rechazar con cortesía: Sorry, I can't. I have to do my homework. La razón ayuda a que no suene seco.",
        "Antes de hablar escoge las palabras del tema (salud, escuela, comida) y las expresiones de la función. Después escucha lo que dice el otro y responde a eso: una buena respuesta se conecta con la pregunta.",
    ],
    [("What's the matter?", "¿qué te pasa?"), ("have a rest", "descansar"), ("drink water", "toma agua"), ("Do you want to...?", "¿quieres...?"), ("Sorry, I can't", "lo siento, no puedo"), ("Feel better soon", "que te mejores")],
    [
        ("Responder a un problema", "Una amiga dice I have a cold. ¿Qué consejo y qué deseo le das?", ["Aconsejo descansar.", "Agrego un deseo amable."], "Have a rest. Feel better soon"),
        ("Rechazar con razón", "Te invitan a jugar pero tienes que hacer la tarea.", ["Digo Sorry, I can't.", "Doy la razón con I have to."], "Sorry, I can't. I have to do my homework"),
    ],
    [
        ("Responder «Yes, I am» a «What's the matter?».", "Se contesta sin escuchar la pregunta.", "Describe el problema: I have a fever."),
        ("Rechazar solo con «No».", "Suena brusco.", "Agrega Sorry y tu razón."),
    ],
    [
        m("¿Qué pregunta averigua un problema?", "What's the matter", "What's your name", "What time is it", why="Matter alude a lo que ocurre."),
        m("¿Cuál es un consejo para quien está cansado?", "Have a rest", "Make a mistake", "Catch a cold", why="Descansar alivia el cansancio."),
        m("¿Cómo invitas a almorzar?", "Do you want to have lunch", "Did you make the bed", "Where is your lunch", why="Do you want to propone una actividad."),
    ],
    [
        m(ADULT + NURSE + " ¿Qué molestia tiene Pía?", "dolor de cabeza", "dolor de estómago", "tos", why="Dice I have a headache."),
        m(ADULT + NURSE + " ¿Qué no hizo Pía?", "almorzar", "beber agua en la noche", "ir al colegio", why="Responde que no ante Did you have lunch."),
        m(ADULT + NURSE + " ¿Cuál de estos consejos da la enfermera?", "beber agua", "hacer ejercicio", "sacar una foto", why="Dice drink water."),
    ],
    [
        ("Completa el diálogo con matter, headache o rest: «What's the ___? — I have a ___. — Have a ___.»", "matter, headache, rest", "Pregunta, problema y consejo."),
        ("Completa la aceptación a «Do you want to have fun at the park?» con great, sorry o matter: «Yes, ___!»", "great", "Great acepta la invitación con entusiasmo."),
        m("Tu amigo dice «I can't, I have to take my medicine.» ¿Qué le contestas?", "OK, feel better soon", "OK, make a mistake", "Great, you are late", why="Acepta la razón y desea mejoría."),
    ],
    [
        m("Pía no almorzó y tiene dolor de cabeza. ¿Qué consejo se relaciona con la causa?", "eat something", "take a photo", "make the bed", why="Comer atiende el problema de no haber almorzado."),
        m("¿Qué respuesta no se conecta con «Did you have breakfast?»", "I am in the library", "Yes, I did", "No, I didn't", why="La pregunta es por el desayuno, no por el lugar."),
    ],
    [
        ("Corrige: «Do you want have dinner with us?»", "Do you want to have dinner with us", "Después de want se necesita to."),
        ("Te preguntan «Do you want to go to the park?» y estás resfriado. Rechaza con Sorry, I can't y la razón con have a cold.", "Sorry, I can't. I have a cold", "Combina disculpa y razón."),
    ],
    [("Tu compañera llega estornudando a la sala. Pregunta qué le pasa y aconséjale tomar su remedio, con las frases de la clase.", "What's the matter? Take your medicine", "Primero se pregunta y después se aconseja.")],
    [
        ("¿Qué frase desea que alguien se mejore?", "Feel better soon", "Es una frase de cuidado."),
        ("¿Cómo rechazo sin ser brusco?", "Con Sorry y una razón", "La razón suaviza."),
        ("¿Qué debo hacer antes de responder?", "Escuchar lo que dijo el otro", "La respuesta debe conectarse."),
    ],
    task("Con otra persona, elige una escena: en la enfermería, una invitación a almorzar o un trabajo pendiente. Hagan un diálogo de seis turnos con al menos tres expresiones de uso común y dos palabras temáticas.", "A: What's the matter? B: I have a cold. A: Did you have breakfast? B: Yes, I did. A: Then have a rest. B: Thank you. A: Feel better soon.", ["usa tres expresiones correctamente", "las respuestas se conectan con las preguntas", "incluye dos palabras temáticas"], ["diálogo oral", "tarjeta con las expresiones usadas"], ["leer sin escuchar al otro", "cambiar el verbo de la expresión"], "Reconozcan un turno que respondió muy bien y mejoren el que quedó desconectado."),
    "Repite el diálogo de Pía cambiando la molestia.",
    "Improvisa un final distinto en el que la invitación se acepta y se propone otra hora.",
)
