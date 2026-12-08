"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 16 (proceso de escritura)."""
from __future__ import annotations

from student_content_in6_c import lesson, m
from student_content_ma01_b import task

OA = "IN06 OA 16"

# ------------------------------------------------------------------ clase 1: organizar ideas
WEB = "Mapa de ideas de Lola, tema «My weekend»: skate · ice cream · park · cousin · math test · sunny (skate = patinar, cousin = prima, test = prueba, sunny = soleado)"

lesson(
    OA, 1,
    "El mapa de ideas escrito en los ejercicios, una hoja y lápices de colores.",
    "Aprenderé el primer paso para escribir: pensar para qué y para quién, juntar ideas y ordenarlas. Sirve para no quedarte en blanco ni escribir ideas mezcladas.",
    ["Sé escribir oraciones cortas.", "Conozco palabras del tiempo libre."],
    [
        "Escribir es un proceso de cuatro pasos: organizar ideas, escribir (borrador), corregir y publicar. Antes de escribir decide el propósito (contar, invitar, describir) y el lector (tu curso, tu familia, un profesor).",
        "Para organizar usa un mapa de ideas: el tema al centro y palabras alrededor, en inglés. Luego elige las que sirven y tacha las que no tienen que ver con el tema. Agrupa y numera: qué va primero, qué después y cómo termina.",
        "Un plan simple para un párrafo es: oración principal (de qué trata), dos o tres detalles y una oración final con lo que sientes u opinas. Puedes pedir ayuda a tu docente para ordenar las ideas y las palabras que te faltan.",
    ],
    [("topic", "tema"), ("idea map", "mapa de ideas"), ("draft", "borrador"), ("detail", "detalle"), ("reader", "lector"), ("first / then / finally", "primero / luego / al final"), ("publish", "publicar")],
    [
        ("Elegir ideas pertinentes", WEB + " ¿Qué idea no sirve para contar un fin de semana de diversión?", ["El tema es divertirse el fin de semana.", "Math test no es parte de la diversión."], "math test"),
        ("Armar un plan", "Con las ideas park, cousin y ice cream, escribe un orden.", ["Primero con quién y dónde.", "Luego qué comieron."], "1. cousin, 2. park, 3. ice cream"),
    ],
    [
        ("Empezar a escribir sin pensar el tema.", "Se quiere terminar pronto.", "Anota primero un mapa de ideas."),
        ("Usar todas las ideas del mapa aunque no calcen.", "Cuesta descartar.", "Tacha lo que no apoya el tema."),
    ],
    [
        m("Antes de redactar el borrador, ¿qué paso va primero?", "organizar ideas", "publicar el texto", "corregir la ortografía", why="Se piensa antes de escribir."),
        m("En el proceso de escritura, ¿a qué se llama draft?", "un borrador", "un diccionario", "un dibujo final", why="Draft es la primera versión."),
        m("¿Qué pregunta ayuda a pensar en el lector?", "Who will read it", "How tall is it", "What colour is the pencil", why="Define para quién se escribe."),
    ],
    [
        m(WEB + " ¿Qué idea dice cómo estaba el tiempo?", "sunny", "skate", "cousin", why="Sunny significa soleado."),
        m("Tu texto será una invitación a un cumpleaños. ¿Qué propósito tiene?", "invitar", "enseñar a patinar", "contar un cuento", why="Una invitación convoca a alguien."),
        m("¿Qué va en la oración principal de un párrafo?", "de qué trata el texto", "la firma del autor", "una lista de errores", why="Presenta el tema."),
    ],
    [
        ("Ordena el plan: (1) I felt happy. (2) Detalle: we played ball. (3) Principal: My Saturday was great. Escribe los números.", "3, 2, 1", "Principal, detalle y cierre."),
        ("Tema «My pet». Copia, en el mismo orden, las tres ideas que sirven entre: name, food, bus ticket, favourite toy.", "name, food, favourite toy", "El pasaje de bus no habla de la mascota."),
        ("Completa con first o finally: «___, I will write the title. ___, I will check the full stop.» (full stop = punto)", "First, Finally", "First abre y finally cierra."),
    ],
    [
        m("Pedro escribe sin plan y habla de su perro, luego de un volcán y otra vez del perro. ¿Qué paso le faltó?", "organizar las ideas", "publicar el texto", "imprimir la hoja", why="Un plan evita ideas mezcladas."),
        m("Para un texto que leerán niños de primero básico, ¿qué conviene?", "oraciones cortas y dibujos", "palabras muy difíciles", "un texto sin título", why="El lector define la forma."),
    ],
    [
        ("Corrige el orden: «Finally we walked to the park. First we arrived home.» Un paseo empieza al salir y termina al volver. Escribe las dos oraciones en orden correcto con First y Finally.", "First we walked to the park. Finally we arrived home.", "First marca el inicio y finally el cierre."),
        ("Ordena la oración principal para el tema del huerto escolar: beautiful / My school garden / is", "My school garden is beautiful", "Presenta el tema y una opinión."),
    ],
    [("Tu curso hará un diario mural sobre el cuidado del agua. Copia, en el orden en que aparecen, las tres ideas que usarías entre: close the tap (cerrar la llave), take short showers (duchas cortas), play football y water plants early (regar temprano).", "close the tap, take short showers, water plants early", "Solo esas tres se relacionan con cuidar el agua.")],
    [
        ("¿Cuáles son los cuatro pasos del proceso?", "Organizar, escribir, corregir y publicar", "Se hacen en ese orden, con idas y vueltas."),
        ("¿Para qué sirve el mapa de ideas?", "Para juntar y elegir ideas", "Ordena antes de escribir."),
        ("¿Qué decide el propósito?", "Para qué escribo", "Guía qué ideas incluir."),
    ],
    task("Elige un tema: «My favourite season», «A day with my family» o «My dream school». Escribe el propósito y el lector, haz un mapa con seis palabras en inglés, tacha las que no sirvan y arma un plan de cuatro partes numeradas.", "Tema: My favourite season. Propósito: contar. Lector: mi curso. Mapa: summer, beach, sun, ice cream, homework, swim. Tacho homework. Plan: 1 summer is my favourite, 2 beach and swim, 3 ice cream, 4 I feel happy.", ["define propósito y lector", "el mapa tiene ideas en inglés", "el plan está ordenado y sin ideas ajenas"], ["mapa", "plan numerado"], ["mezclar temas", "dejar el plan sin orden"], "Cuenta tu plan en voz alta; si una idea suena fuera de lugar, muévela o quítala."),
    "Haz un mapa de tres palabras sobre tu almuerzo.",
    "Prepara el plan de un mismo tema para dos lectores distintos y compara.",
)

# ------------------------------------------------------------------ clase 2: diccionario y palabras
ENTRY = "Entrada de diccionario en línea: «light /lait/ 1. (noun) luz. 2. (adjective) ligero, liviano. Example: My bag is very light.» (noun = sustantivo, adjective = adjetivo)"

lesson(
    OA, 2,
    "La entrada de diccionario copiada en los ejercicios, un diccionario en línea o de papel si lo tienes, papel y lápiz.",
    "Aprenderé a usar un diccionario en línea o impreso para elegir la palabra correcta y revisar cómo se escribe. Sirve para escribir con palabras precisas.",
    ["Sé organizar mis ideas.", "Conozco el orden alfabético."],
    [
        "Un diccionario muestra la palabra, su pronunciación, su clase (noun, verb, adjective) y sus significados con ejemplos. En línea escribes la palabra en el buscador del sitio que tu docente indique; en papel la buscas en orden alfabético.",
        "Muchas palabras tienen más de un significado. Lee la clase y el ejemplo y elige el que calza en tu oración. Light puede ser luz o liviano: en My bag is light significa liviano.",
        "No copies traducciones completas sin entenderlas: busca palabra por palabra o expresión por expresión, como catch a cold, y comprueba el ejemplo. Si tienes dudas, pregunta a tu docente. Al usar internet, no entregues datos personales.",
    ],
    [("dictionary", "diccionario"), ("noun / verb / adjective", "sustantivo / verbo / adjetivo"), ("example", "ejemplo de uso"), ("meaning", "significado"), ("spelling", "ortografía"), ("alphabetical order", "orden alfabético")],
    [
        ("Elegir el significado", ENTRY + " ¿Qué significa light en «Turn on the light»?", ["Turn on es encender.", "Se enciende una luz, que es sustantivo."], "Luz"),
        ("Ordenar alfabéticamente", "¿Cómo aparecen en el diccionario river, rain y road?", ["Todas empiezan con r.", "Miro la segunda letra: a, i, o."], "rain, river, road"),
    ],
    [
        ("Tomar el primer significado sin leer más.", "Se quiere terminar rápido.", "Revisa la clase y el ejemplo antes de elegir."),
        ("Traducir catch a cold palabra por palabra.", "No se reconoce que es una expresión.", "Busca la expresión completa."),
    ],
    [
        m("¿Qué indica «noun» en una entrada?", "que es un sustantivo", "que es una pregunta", "que es un ejemplo", why="Noun es la clase de palabra."),
        m("¿Qué sirve para ver cómo se usa una palabra?", "el example", "el número de página", "el color de la tapa", why="El ejemplo muestra la palabra en una oración."),
        m("En orden alfabético, ¿qué va primero?", "apple", "banana", "cherry", why="La a va antes que b y c."),
    ],
    [
        m(ENTRY + " En «The box is light», ¿qué significa light?", "liviana", "una luz", "un color", why="Describe un objeto, es adjetivo."),
        m(ENTRY + " ¿Cuántos significados muestra la entrada?", "dos", "uno", "cinco", why="Están numerados 1 y 2."),
        m("Quieres revisar la ortografía de «Wensday». ¿Qué está bien?", "Wednesday", "Wendsday", "Wenesday", why="El diccionario confirma la d antes de n."),
    ],
    [
        ("Ordena alfabéticamente: dog, door, doll.", "dog, doll, door", "Do-g va antes que do-l y do-o."),
        ("Completa con meaning o example: «I read the ___ to know what it is and the ___ to see how to use it.»", "meaning, example", "El significado explica y el ejemplo muestra el uso."),
        m("En «I feel light today», ¿cuál es la clase de light?", "adjective", "noun", "verb", why="Describe cómo te sientes."),
    ],
    [
        m("Quieres decir que te resfriaste. ¿Qué conviene buscar en el diccionario?", "la expresión catch a cold", "solo la palabra I", "la palabra frío en un mapa", why="Es una expresión fija."),
        m("Un sitio de diccionario te pide tu dirección para mostrar una palabra. ¿Qué haces?", "no la entrego y aviso a un adulto", "la escribo completa", "la escribo con mi nombre", why="No se comparten datos personales para consultar."),
    ],
    [
        ("Corrige la ortografía usando lo que sabes: «My frend is very hapy.»", "My friend is very happy.", "Friend lleva ie y happy dos p."),
        ("Escribe el orden en que aparecen en un diccionario: sun, snow, sand.", "sand, snow, sun", "La segunda letra a, n, u fija el orden."),
    ],
    [("Escribes sobre tu mochila y quieres decir que pesa poco. Con la entrada de light, completa «My backpack is ___.»", "light", "Es el significado de adjetivo: liviano.")],
    [
        ("¿Qué miro además de la traducción?", "La clase de palabra y el ejemplo", "Ayudan a elegir el significado."),
        ("¿En qué orden busco en un diccionario de papel?", "Alfabético", "Las palabras siguen el abecedario."),
        ("¿Por qué no copio sin entender?", "Puede ser un significado equivocado", "Hay palabras con varios sentidos."),
    ],
    task("Elige un tema de tu plan: mi deporte, mi comida favorita o mi barrio. Anota tres palabras que necesites en inglés y no sepas, búscalas en un diccionario en línea o impreso (o pide ayuda a un adulto) y escribe para cada una: palabra, clase, significado y una oración propia.", "kick (verb): patear. I kick the ball. · goal (noun): gol. She scores a goal. · field (noun): cancha. The field is big.", ["tres palabras con clase y significado", "las oraciones usan el significado elegido", "no se entregan datos personales"], ["fichas de las tres palabras", "oraciones"], ["elegir un significado que no calza", "copiar una frase sin entenderla"], "Revisa una oración con tu docente y cambia la palabra si el sentido no coincide."),
    "Ordena alfabéticamente los nombres de cinco útiles escolares en inglés.",
    "Busca una palabra con dos significados y escribe una oración para cada uno.",
)
# ------------------------------------------------------------------ clase 3: oraciones y párrafo
PARA = "«My grandfather has a small garden. He grows tomatoes and lettuce. Every morning he waters the plants. I help him on Saturdays. I love his garden.» (grows = cultiva, lettuce = lechuga)"

lesson(
    OA, 3,
    "El párrafo modelo escrito en los ejercicios, papel y lápiz.",
    "Aprenderé a convertir mi plan en oraciones completas y en un párrafo breve. Sirve para escribir textos propios que se entienden.",
    ["Tengo un plan con ideas.", "Sé usar sujeto y verbo."],
    [
        "Una oración en inglés lleva normalmente sujeto, verbo y complemento, en ese orden: He grows tomatoes. Con he, she, it el verbo en presente lleva s: grows, waters. Empieza con mayúscula y termina con punto.",
        "Un párrafo es un grupo de oraciones sobre una sola idea. La primera presenta el tema, las siguientes dan detalles y la última cierra con una opinión o sentimiento: I love his garden. Une ideas con and, but y because.",
        "Escribe un borrador sin preocuparte de que sea perfecto: después lo corriges. Si te falta una palabra, deja un espacio y búscala o pide ayuda a tu docente. Lo importante es que tus ideas sigan el plan.",
    ],
    [("sentence", "oración"), ("paragraph", "párrafo"), ("subject", "sujeto"), ("verb", "verbo"), ("full stop", "punto"), ("grow", "cultivar"), ("I love", "me encanta")],
    [
        ("Armar una oración", "Ordena: plays / My / the / sister / guitar.", ["El sujeto es My sister.", "El verbo plays.", "El complemento the guitar."], "My sister plays the guitar."),
        ("Reconocer la oración principal", PARA + " ¿Cuál oración presenta el tema?", ["La primera habla del huerto en general.", "Las demás dan detalles."], "My grandfather has a small garden."),
    ],
    [
        ("Escribir «Is very big» sin sujeto.", "En español el sujeto puede omitirse.", "En inglés escribe It is very big."),
        ("Mezclar varios temas en un párrafo.", "Se escribe lo primero que viene.", "Cada párrafo trata una sola idea."),
    ],
    [
        m("¿Cuál es el orden normal de una oración en inglés?", "sujeto, verbo, complemento", "verbo, complemento, sujeto", "complemento, sujeto, verbo", why="Así se arma He grows tomatoes."),
        m("¿Qué cierra una oración afirmativa?", "full stop", "comma", "apostrophe", why="Full stop es el punto."),
        m("¿Cuál oración está completa?", "It is cold today.", "Is cold today.", "Cold today the.", why="Tiene sujeto y verbo."),
    ],
    [
        m(PARA + " ¿Qué cultiva el abuelo?", "tomates y lechuga", "papas y flores", "frutillas", why="Dice He grows tomatoes and lettuce."),
        m(PARA + " ¿Cuál oración muestra un sentimiento de cierre?", "I love his garden.", "He grows tomatoes and lettuce.", "My grandfather has a small garden.", why="Love expresa lo que siente."),
        m(PARA + " ¿Qué oración sobraría si se agregara al párrafo?", "My shoes are black.", "The tomatoes are red.", "We pick lettuce for lunch.", why="No trata del huerto."),
    ],
    [
        ("Ordena: reads / Tomás / night / at / comics.", "Tomás reads comics at night.", "Sujeto, verbo, complemento y tiempo."),
        ("Une con because: «I like rain.» y «I can jump in puddles.» (puddles = charcos)", "I like rain because I can jump in puddles.", "Because presenta la razón."),
        ("Completa con el verbo en tercera persona: «My dog ___ (sleep) under the table and ___ (snore).» (snore = roncar)", "sleeps, snores", "Con it o un sujeto singular se agrega s."),
    ],
    [
        m("¿Qué oración conviene como primera de un párrafo sobre tu bicicleta?", "I have a great bike.", "It also has a bell.", "That is why I clean it.", why="Presenta el tema; las otras dependen de él."),
        m("¿Cuál conector une ideas que se oponen en el borrador?", "but", "and", "because", why="But significa pero."),
    ],
    [
        ("Corrige: «my mother cook rice and is delicious» (rice = arroz)", "My mother cooks rice and it is delicious.", "Mayúscula, s en cooks, sujeto it y punto."),
        ("Ordena la oración de cierre sobre una mascota: pet / love / my / I", "I love my pet", "Cierra con un sentimiento."),
    ],
    [("Para un cartel sobre tu escuela, ordena la oración de presentación: a / has / library / My school", "My school has a library", "Sujeto, verbo has y complemento.")],
    [
        ("¿Qué partes mínimas tiene una oración?", "Sujeto y verbo", "En inglés no se omite el sujeto."),
        ("¿De cuántos temas trata un párrafo?", "De uno", "Así se mantiene claro."),
        ("¿Debe ser perfecto el borrador?", "No", "Se corrige después."),
    ],
    task("Escribe un párrafo de cinco oraciones siguiendo el modelo del huerto. Elige: la cocina de tu casa, tu juego favorito o un lugar de tu barrio. Incluye una oración de tema, tres detalles y un cierre, con al menos un conector.", "My favourite game is chess. I play it with my uncle. It is quiet but exciting. I think a lot. I love chess.", ["cinco oraciones completas y con un solo tema", "usa un conector", "mayúsculas y puntos"], ["borrador escrito", "plan usado"], ["oraciones sin sujeto", "cambiar de tema"], "Subraya el sujeto de cada oración y completa las que no lo tengan."),
    "Escribe tres oraciones que empiecen con sujetos distintos.",
    "Amplía el párrafo con una oración sobre el pasado.",
)

# ------------------------------------------------------------------ clase 4: diálogo y signos de interrogación
LINES = "«Ben: Where is my umbrella? Ana: Is it in your bag? Ben: No, it isn't. Ana: Look under the chair. Ben: Here it is! Thanks.» (umbrella = paraguas, chair = silla)"

lesson(
    OA, 4,
    "El diálogo modelo escrito en los ejercicios, papel y, si hay, un procesador de texto.",
    "Aprenderé a escribir un diálogo breve, con los nombres de quienes hablan, preguntas con su signo y respuestas que se conectan. Sirve para crear guiones y conversaciones.",
    ["Sé escribir oraciones.", "Conozco preguntas con Is y Where."],
    [
        "En un diálogo escrito va el nombre del hablante, dos puntos y lo que dice. Cada turno en una línea nueva facilita la lectura. La conversación necesita un comienzo (una pregunta o saludo), turnos y un cierre.",
        "En inglés las preguntas terminan con ? y no llevan signo de apertura: Where is my umbrella? Las preguntas con be empiezan con Is o Are; las que piden información empiezan con Where, What, Who o How. Las afirmaciones terminan en punto y las exclamaciones en !",
        "Para que las líneas se conecten, responde lo preguntado: Is it in your bag? No, it isn't. Se puede pedir ayuda a tu docente para elegir frases naturales. Con un procesador de texto escribe un turno por línea y usa negrita en los nombres.",
    ],
    [("dialogue", "diálogo"), ("question mark", "signo de interrogación"), ("colon", "dos puntos"), ("line", "línea"), ("Here it is", "aquí está"), ("word processor", "procesador de texto")],
    [
        ("Puntuar una pregunta", "Puntúa: «are you ready»", ["Es una pregunta con are.", "Mayúscula al inicio.", "Signo al final."], "Are you ready?"),
        ("Continuar un diálogo", "Ana pregunta «Where is the glue?» (glue = pegamento). Escribe la respuesta de Ben.", ["Responde un lugar.", "Con nombre y dos puntos."], "Ben: It is on the table."),
    ],
    [
        ("Escribir «¿Where is it?».", "Se copia el signo de apertura del español.", "En inglés solo va ? al final."),
        ("Terminar una pregunta con punto.", "No se reconoce la pregunta.", "Si pides información, termina con ?"),
    ],
    [
        m("En tu guion, ¿cómo se llama en inglés el signo que va al final de una pregunta?", "question mark", "full stop", "comma", why="Es el signo de interrogación."),
        m("¿Qué va después del nombre del hablante en un diálogo?", "dos puntos", "una coma", "un paréntesis", why="Separan quién habla de lo que dice."),
        m("¿Cuál es una pregunta?", "Where are your keys", "Your keys are here", "Take your keys", why="Where pide información."),
    ],
    [
        m(LINES + " ¿Qué buscaba Ben?", "su paraguas", "su silla", "su mochila", why="Pregunta por umbrella."),
        m(LINES + " ¿Dónde sugiere Ana mirar?", "debajo de la silla", "dentro de la sala", "sobre la mesa", why="Dice look under the chair."),
        m(LINES + " ¿Qué responde Ben a si está en su mochila?", "No, it isn't.", "Yes, it is.", "Under the chair.", why="Niega con isn't."),
    ],
    [
        ("Puntúa: «what is your favourite sport»", "What is your favourite sport?", "Mayúscula y signo de interrogación."),
        ("Ordena el diálogo: (1) B: At four. (2) A: What time is the class? (3) A: Thanks! Escribe los números.", "2, 1, 3", "Pregunta, respuesta y cierre."),
        ("Escribe la pregunta para la respuesta «Yes, I am.» sobre estar listo (ready).", "Are you ready?", "La respuesta corta con am contesta Are you."),
    ],
    [
        m("¿Qué línea responde a «Who has the ruler?»", "Mia has it.", "It is Tuesday.", "At school.", why="Who pide una persona."),
        m("¿Por qué conviene un turno por línea?", "se ve quién dice cada cosa", "ocupa menos hojas siempre", "evita escribir signos", why="Ordena la conversación."),
    ],
    [
        ("Corrige: «Sam: how are you. Leo: i am fine»", "Sam: How are you? Leo: I am fine.", "Mayúsculas, signo de pregunta, pronombre I y punto."),
        ("Escribe el turno de cierre de Ana con la palabra Thanks y signo de exclamación.", "Ana: Thanks!", "Nombre, dos puntos y la frase de cierre."),
    ],
    [("En tu guion un vendedor pregunta a la clienta si quiere una bolsa (bag). Escribe esa línea con el nombre Seller, empezando con Do you want.", "Seller: Do you want a bag?", "Es una pregunta y termina con signo de interrogación.")],
    [
        ("¿Llevan las preguntas en inglés signo de apertura?", "No", "Solo el de cierre."),
        ("¿Cómo sé quién habla?", "Por el nombre y los dos puntos", "Marcan cada turno."),
        ("¿Qué debe hacer una respuesta?", "Contestar lo preguntado", "Así la conversación avanza."),
    ],
    task("Escribe un diálogo de seis turnos con dos personajes. Elige: perder un cuaderno, pedir un jugo en un quiosco o planear una ida al museo. Incluye dos preguntas con signo, respuestas conectadas y un cierre. Pide a tu docente ayuda si te falta una expresión.", "Kim: Where is my notebook? Raúl: Is it in the library? Kim: No, it isn't. Raúl: Look in your desk. Kim: Here it is! Raúl: Great.", ["seis turnos con nombre y dos puntos", "dos preguntas bien puntuadas", "respuestas coherentes y un cierre"], ["diálogo escrito", "lectura a dos voces"], ["usar ¿", "responder otra cosa"], "Lean a dos voces y arreglen el turno que no suene como respuesta."),
    "Puntúa cinco preguntas propias sobre tu casa.",
    "Convierte el diálogo en una tira cómica con globos.",
)

# ------------------------------------------------------------------ clase 5: corregir
DRAFT = "Borrador: «yesterday i went to the beach with my family. We have lunch there. do you like the sea? i catched a cold»"

lesson(
    OA, 5,
    "El borrador escrito en los ejercicios, un lápiz de otro color y la lista de revisión.",
    "Aprenderé a corregir mi texto con una lista: mayúsculas (incluido el pronombre I), signos de interrogación, puntos, verbos y expresiones. Sirve para que mi lector no tropiece.",
    ["Sé escribir oraciones y diálogos.", "Conozco expresiones como have lunch."],
    [
        "Corregir es el tercer paso: se lee el borrador despacio, mirando una cosa a la vez. Primero las mayúsculas: inicio de oración, nombres propios, días y el pronombre I, que siempre se escribe con mayúscula, aunque esté en medio de la oración.",
        "Después los signos: las preguntas terminan con ? y las afirmaciones con punto. Luego los verbos: en pasado, we had (no we have), I caught (no catched). Las expresiones se escriben enteras: have lunch, catch a cold.",
        "Marca cada cambio con otro color para ver qué mejoraste. Lee en voz alta: ayuda a oír lo que falta. Puedes usar el corrector del procesador de texto, pero revisa sus sugerencias, porque no siempre entiende lo que quisiste decir.",
    ],
    [("capital letter", "mayúscula"), ("checklist", "lista de revisión"), ("caught", "pasado de catch"), ("had", "pasado de have"), ("check", "revisar"), ("spell checker", "corrector ortográfico")],
    [
        ("Corregir el pronombre I", "Corrige: «my friend and i like music.»", ["La oración empieza en minúscula: My.", "El pronombre I siempre en mayúscula."], "My friend and I like music."),
        ("Corregir un verbo", "Corrige la oración «yesterday i catched the ball».", ["La oración empieza con mayúscula: Yesterday.", "I va con mayúscula.", "El pasado de catch es caught y se cierra con punto."], "Yesterday I caught the ball."),
    ],
    [
        ("Escribir i en minúscula.", "En español yo va con minúscula.", "En inglés el pronombre I es siempre mayúscula."),
        ("Aceptar todo lo que sugiere el corrector.", "Se confía sin leer.", "Comprueba que la sugerencia diga lo que quieres."),
    ],
    [
        m("Habla de dos amigos: ¿qué opción usa bien las mayúsculas?", "Tom and I are friends.", "Tom and i are friends.", "tom and I are friends.", why="Nombre propio y pronombre I con mayúscula."),
        m("¿Qué signo falta al final de «Do you have a pet»?", "el de interrogación", "el de exclamación", "una coma", why="La oración es una pregunta."),
        m("¿Cuál es el pasado de catch?", "caught", "catched", "cought", why="Es un verbo irregular."),
    ],
    [
        m(DRAFT + " ¿Cuántas veces aparece el pronombre I mal escrito?", "2", "1", "3", why="Está en «yesterday i» y en «i catched»."),
        m(DRAFT + " ¿Qué verbo debe ir en pasado en la segunda oración?", "had", "went", "like", why="We have debe ser We had."),
        m(DRAFT + " ¿Qué le falta a la última oración?", "el punto final", "un signo de pregunta", "un nombre propio", why="Es una afirmación sin cierre."),
    ],
    [
        ("Reescribe corregida la primera oración del borrador: «yesterday i went to the beach with my family.»", "Yesterday I went to the beach with my family.", "Mayúscula inicial y pronombre I."),
        ("Corrige: «where do you have lunch.»", "Where do you have lunch?", "Mayúscula y signo de interrogación."),
        ("Corrige la expresión: «I did lunch at one.»", "I had lunch at one.", "La expresión es have lunch."),
    ],
    [
        m("¿Qué estrategia ayuda más a hallar errores?", "revisar una cosa a la vez", "leer solo el título", "borrar todo el texto", why="Concentrarse en un punto evita saltarse errores."),
        m("El corrector cambia el nombre Maite por «Mate». ¿Qué haces?", "conservar Maite porque es un nombre", "aceptar el cambio", "borrar el nombre", why="El corrector no conoce los nombres propios."),
    ],
    [
        ("Corrige todo: «on monday i play tennis with ana»", "On Monday I play tennis with Ana.", "Día y nombre con mayúscula, I y punto."),
        ("Corrige: «Can I have a glass of water.»", "Can I have a glass of water?", "Es una pregunta y termina con signo."),
    ],
    [("Antes de enviar un mensaje a tu profesora revisas «Miss Rojas, can i bring my project tomorrow». Escríbelo corregido.", "Miss Rojas, can I bring my project tomorrow?", "El pronombre I va en mayúscula y es una pregunta.")],
    [
        ("¿Cómo se escribe siempre el pronombre de primera persona?", "Con mayúscula: I", "Es una regla del inglés."),
        ("¿Qué reviso primero en mi lista?", "Las mayúsculas (u otro punto a la vez)", "Revisar por partes ayuda."),
        ("¿Para qué leo en voz alta?", "Para oír lo que falta o suena raro", "El oído detecta errores."),
    ],
    task("Corrige este borrador y reescríbelo completo: «last friday i have a test. my friend sofi helped me. can i have more time i asked. i felt happy.» Luego marca con color cada cambio y escribe tu lista de cuatro cosas revisadas. Pista: la frase «can i have more time» es una pregunta dicha por el narrador.", "Last Friday I had a test. My friend Sofi helped me. «Can I have more time?» I asked. I felt happy.", ["corrige mayúsculas, incluido I", "pone signo de pregunta y puntos", "cambia have por had"], ["texto corregido con colores", "lista de revisión"], ["dejar i minúscula", "cambiar el sentido del texto"], "Compara tu versión con el original y explica en español dos cambios y su razón."),
    "Revisa un texto tuyo anterior buscando solo la letra i sola.",
    "Intercambia borradores con alguien y señala con respeto un logro y un cambio.",
)

# ------------------------------------------------------------------ clase 6: revisar sentido y publicar
FINAL = "Versión final de Dani: título «My Rainy Day». «It rained all morning. I stayed home and made pancakes with my dad. We had fun.» (rained = llovió, stayed = me quedé, pancakes = panqueques)"

lesson(
    OA, 6,
    "El texto escrito en los ejercicios, tu borrador corregido y, si hay, un procesador de texto.",
    "Aprenderé a comprobar que mi texto diga lo que quiero, mejorarlo y publicarlo con título, formato legible y, si quiero, una imagen. Sirve para compartir mi trabajo.",
    ["Sé corregir mayúsculas y signos.", "Tengo un borrador."],
    [
        "Antes de publicar, relee pensando en el lector: ¿se entiende quién, qué, dónde y cuándo? ¿Hay una idea repetida o fuera de lugar? Cambia palabras repetidas por otras del tema y agrega un dato que falte.",
        "En un procesador de texto puedes escribir el título más grande, centrarlo, usar una letra legible, separar párrafos y guardar el archivo con un nombre claro, como rainy-day. Revisar la ortografía ayuda, pero tú decides.",
        "Publicar es compartir la versión final: en un mural, un libro del curso, un afiche o una plataforma que autorice tu docente. No incluyas datos personales como dirección o teléfono, y pide permiso antes de mostrar fotos de otras personas.",
    ],
    [("title", "título"), ("publish", "publicar"), ("share", "compartir"), ("save", "guardar"), ("font", "tipo de letra"), ("stayed", "me quedé"), ("revise", "revisar para mejorar")],
    [
        ("Comprobar el sentido", FINAL + " ¿El texto responde quién, qué y cuándo?", ["Quién: Dani y su papá.", "Qué: hicieron panqueques.", "Cuándo: una mañana de lluvia."], "Sí, responde los tres"),
        ("Evitar repetir", "Mejora: «The cake is good. The juice is good.» usando delicious en la segunda.", ["Se repite good.", "Cambio la segunda por un sinónimo."], "The cake is good. The juice is delicious."),
    ],
    [
        ("Publicar el primer borrador.", "Se cree que escribir termina al llegar al punto.", "Corrige y revisa antes de compartir."),
        ("Poner la dirección de casa en un texto público.", "Se quiere dar muchos detalles.", "Quita los datos personales."),
    ],
    [
        m("¿Cuál es el último paso del proceso de escritura?", "publicar", "organizar ideas", "hacer el borrador", why="Se comparte la versión final."),
        m("¿Qué significa save en un procesador de texto?", "guardar", "borrar", "imprimir", why="Conserva el archivo."),
        m("¿Qué parte nombra el tema al comienzo?", "title", "signature", "full stop", why="El título anuncia el contenido."),
    ],
    [
        m(FINAL + " ¿Qué hizo Dani con su papá?", "panqueques", "una sopa", "un afiche", why="Dice made pancakes."),
        m(FINAL + " ¿Qué título le puso?", "My Rainy Day", "My Dad", "Pancakes at School", why="Es el título del texto."),
        m(FINAL + " ¿Qué oración muestra cómo se sintieron?", "We had fun.", "It rained all morning.", "I stayed home.", why="Had fun significa lo pasaron bien."),
    ],
    [
        ("Ordena el título de un texto sobre la nieve: Day / My / Snow", "My Snow Day", "El título anuncia el tema."),
        ("Ordena para publicar: (1) share on the class wall (2) correct the mistakes (3) write the draft. Escribe los números.", "3, 2, 1", "Borrador, corrección y publicación."),
        ("Cambia la palabra repetida: «The park is big. The tree is big.» Usa tall para el árbol.", "The park is big. The tree is tall.", "Tall describe mejor la altura."),
    ],
    [
        m("Un lector pregunta «Where did you go?» después de leer tu texto sobre un paseo. ¿Qué haces?", "agregar el lugar", "cambiar el color del título", "borrar el texto", why="Falta un dato que el lector necesita."),
        m("¿Cuál de estos datos NO conviene publicar?", "tu número de teléfono", "tu color favorito", "el nombre del juego que inventaste", why="Es un dato personal."),
    ],
    [
        ("Corrige antes de publicar: «my dad and i made a cake. we was happy»", "My dad and I made a cake. We were happy.", "Mayúsculas, pronombre I, were con we y punto."),
        ("Escribe el nombre de archivo para el texto «My Snow Day» uniendo snow y day con un guion, en minúsculas.", "snow-day", "El nombre debe permitir reconocerlo."),
    ],
    [("Tu texto sobre un recreo se publicará en el mural y menciona la foto de un compañero. ¿Qué debes hacer antes de ponerla? Responde en español.", "Pedirle permiso (a él y a un adulto responsable)", "La imagen de otra persona requiere autorización.")],
    [
        ("¿Qué compruebo antes de publicar?", "Que se entienda y esté corregido", "El lector no puede preguntarte."),
        ("¿Qué datos no incluyo?", "Datos personales", "Protegen tu seguridad."),
        ("¿Para qué sirve un título?", "Para anunciar el tema", "Orienta a quien lee."),
    ],
    task("Toma un texto tuyo de las clases anteriores (o escribe uno de cuatro oraciones sobre una comida, un juego o un paseo). Revísalo con estas preguntas: ¿se entiende quién y qué?, ¿hay palabras repetidas?, ¿tiene I, puntos y signos bien puestos? Publícalo en una hoja con título y dibujo, o en un procesador de texto.", "Título: My Best Lunch. Yesterday I had lunch with my aunt. We ate noodles. They were hot and tasty. I felt very happy.", ["la versión final mejora respecto del borrador", "tiene título y formato legible", "no incluye datos personales"], ["borrador y versión final", "texto publicado en hoja o archivo"], ["publicar sin revisar", "incluir dirección o teléfono"], "Compara las dos versiones y celebra un cambio concreto que ayude al lector."),
    "Lee tu texto a un adulto y anota una pregunta que te haga.",
    "Prepara una segunda versión para un lector menor, con oraciones más cortas.",
)
