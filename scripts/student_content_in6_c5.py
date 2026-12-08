"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 15 (escribir para cumplir funciones). Números escritos hasta 20."""
from __future__ import annotations

from student_content_in6_c import lesson, m
from student_content_ma01_b import task

OA = "IN06 OA 15"

# ------------------------------------------------------------------ clase 1: posición y personas
ROOM = "Dibujo descrito: en un cuarto, la lamp (lámpara) está sobre el desk (escritorio), la backpack (mochila) está debajo del desk y la chair (silla) está frente al desk."

lesson(
    OA, 1,
    "El dibujo descrito en los ejercicios, papel para dibujarlo y lápiz.",
    "Aprenderé a escribir dónde están las cosas y cómo son o cómo se sienten las personas. Sirve para describir un lugar y a quienes están en él.",
    ["Sé usar is y are.", "Conozco objetos de la casa."],
    [
        "Para indicar posición escribe sujeto, verbo be, preposición y referencia: The lamp is on the desk. Preposiciones: on (sobre), under (debajo), next to (al lado), in front of (frente a), behind (detrás). Con varios objetos usa are: The books are on the shelf.",
        "Para describir personalidad escribe He is o She is más un adjetivo: quiet (callado), friendly (amable), kind (bondadoso), funny (divertido). Para el estado usa I feel o She feels: sad (triste), happy (feliz), angry (enojado).",
        "Una buena descripción escrita comienza con mayúscula, termina con punto y no repite el sujeto sin necesidad: Nina is kind and funny. Agrega la causa con because: I feel happy because it is Friday.",
    ],
    [("on / under", "sobre / debajo"), ("in front of", "frente a"), ("behind", "detrás de"), ("shelf", "repisa"), ("kind", "bondadoso"), ("quiet", "callado"), ("feel", "sentirse")],
    [
        ("Escribir una posición", ROOM + " Escribe dónde está la mochila.", ["El sujeto es the backpack.", "La preposición es under."], "The backpack is under the desk."),
        ("Describir con causa", "Escribe que Ivo está triste porque su pez está enfermo (his fish is sick).", ["Uso feels con he.", "Uno con because."], "Ivo feels sad because his fish is sick."),
    ],
    [
        ("Escribir «The books is on the shelf».", "No se mira que el sujeto es plural.", "Con plural usa are."),
        ("Escribir «She feel happy».", "Se olvida la s de tercera persona.", "Escribe She feels happy."),
    ],
    [
        m("¿Qué preposición significa debajo?", "under", "on", "behind", why="Under es debajo."),
        m("¿Qué adjetivo describe a alguien amable?", "friendly", "angry", "sad", why="Friendly significa amistoso."),
        m("¿Qué oración sobre los gatos está bien armada?", "The cats are under the bed.", "The cats is under the bed.", "The cats under are the bed.", why="Sujeto plural con are y orden correcto."),
    ],
    [
        m(ROOM + " ¿Qué está sobre el escritorio?", "la lámpara", "la mochila", "la silla", why="La lamp está on the desk."),
        m(ROOM + " ¿Cuál oración describe la silla?", "The chair is in front of the desk.", "The chair is under the desk.", "The chair is on the desk.", why="La silla está frente al escritorio."),
        m("«Gael talks very little in class.» (little = poco). ¿Qué adjetivo lo describe?", "quiet", "funny", "angry", why="Quien habla poco es callado."),
    ],
    [
        ("Completa con is o are: «My shoes ___ behind the door. My coat ___ on the chair.» (coat = abrigo)", "are, is", "Shoes es plural y coat singular."),
        ("Escribe la oración: ella / bondadosa. Usa She y el verbo be.", "She is kind.", "Personalidad con be más adjetivo."),
        ("Ordena las palabras: next / the / is / TV / The / window / to (window = ventana). Habla del televisor.", "The TV is next to the window.", "Sujeto, verbo, preposición y referencia."),
    ],
    [
        m("Tu amiga ganó un premio y salta. ¿Qué escribes?", "She feels happy.", "She feels sad.", "She is under the table.", why="El premio y el salto muestran alegría."),
        m("¿Cuál oración usa because para explicar un estado?", "I feel angry because my game broke.", "I feel angry and my game.", "Because angry I game.", why="Because introduce la causa."),
    ],
    [
        ("Corrige: «the dog are in front the house»", "The dog is in front of the house.", "Mayúscula, is en singular, in front of y punto."),
        ("Escribe una oración que diga que tú te sientes cansado (tired).", "I feel tired.", "Se usa I feel más el estado."),
    ],
    [("Escribes una nota para encontrar las llaves (keys): están detrás de la radio. Redáctala en una oración.", "The keys are behind the radio.", "Keys es plural y behind es detrás.")],
    [
        ("¿Qué verbo acompaña a la posición?", "Be (is o are)", "Se escribe The ball is under..."),
        ("¿Qué palabra agrega la causa?", "Because", "Explica el porqué."),
        ("¿Qué cambia en feel con she?", "Se escribe feels", "Es tercera persona."),
    ],
    task("Dibuja una de estas escenas: una sala de clases, un dormitorio o una cocina, con al menos tres objetos y una persona. Escribe cinco oraciones: tres de posición, una de personalidad y una de estado con because.", "The clock is on the wall. The bin is next to the door. The books are under the table. Rita is friendly. She feels happy because it is art class.", ["tres posiciones coinciden con el dibujo", "describe personalidad y estado", "usa mayúsculas y puntos"], ["dibujo", "cinco oraciones"], ["usar is con plurales", "omitir la preposición"], "Compara cada oración con el dibujo y corrige la que no calce."),
    "Cambia un objeto de lugar y reescribe la oración.",
    "Describe a un personaje inventado con dos rasgos y un contraste usando but.",
)

# ------------------------------------------------------------------ clase 2: contraste y necesidad
ANIMAL = "Ficha del ñandú (rhea): ave. Corre rápido (run fast). No puede volar (fly). Tiene piernas largas."

lesson(
    OA, 2,
    "Las fichas escritas en los ejercicios, papel y lápiz.",
    "Aprenderé a escribir contrastes con but y necesidades con have to. Sirve para comparar animales o situaciones y para dejar recados de lo que hay que hacer.",
    ["Sé usar can y can't.", "Conozco there is y there are."],
    [
        "But (pero) une dos ideas opuestas en una oración: A penguin can swim but it can't fly. También contrasta lo que hay: There is a table but there isn't a chair. Antes de but no se repite todo el sujeto si ya está claro, aunque en inglés conviene escribir it.",
        "Para expresar necesidad u obligación escribe have to más el verbo base: I have to water the plants (tengo que regar). Con he, she o it se escribe has to: Dad has to cook. Se puede unir con because: I have to sleep because I have a test.",
        "Para planear un texto, escribe primero dos listas: puede / no puede, hay / no hay, tengo que. Después une los pares que contrasten. Revisa que después de can, can't, have to y has to el verbo no lleve s ni -ing.",
    ],
    [("but", "pero"), ("there isn't / there aren't", "no hay (singular / plural)"), ("have to / has to", "tener que"), ("water", "regar; agua"), ("feed", "alimentar"), ("fly", "volar")],
    [
        ("Contrastar con una ficha", ANIMAL + " Escribe un contraste.", ["Elijo una cosa que puede y otra que no.", "Las uno con but."], "The rhea can run fast but it can't fly."),
        ("Expresar necesidad", "Tu hermana tiene que alimentar al gato (feed the cat).", ["Sujeto she.", "Uso has to y verbo base."], "My sister has to feed the cat."),
    ],
    [
        ("Escribir «can't to fly».", "Se agrega to como en otras expresiones.", "Después de can't va el verbo solo."),
        ("Unir con but dos ideas que no se oponen.", "Se usa como si fuera and.", "Usa but cuando una idea contraste con otra."),
    ],
    [
        m("¿Qué palabra une ideas que se oponen?", "but", "and", "because", why="But significa pero."),
        m("¿Cómo escribes que él tiene que estudiar?", "He has to study.", "He have to study.", "He has study.", why="Con he se escribe has to."),
        m("¿Cuál indica que no hay leche (milk)?", "There isn't milk.", "There aren't milk.", "There is milk.", why="Milk no se cuenta y se usa isn't."),
    ],
    [
        m(ANIMAL + " ¿Qué dato es una inhabilidad?", "no puede volar", "corre rápido", "tiene piernas largas", why="La ficha dice que no puede volar."),
        m("«I have to wear a helmet.» (helmet = casco). ¿Qué expresa?", "una necesidad u obligación", "un gusto", "una posición", why="Have to indica que es necesario."),
        m("¿Cuál oración es un contraste lógico?", "Fish can swim but they can't walk.", "Fish can swim but they can swim fast.", "Fish can't walk but they can't walk.", why="Las dos ideas son distintas y se oponen."),
    ],
    [
        ("Une con but: «There is bread.» y «There isn't butter.» (butter = mantequilla)", "There is bread but there isn't butter.", "But enlaza lo que hay con lo que falta."),
        ("Completa con have to o has to: «We ___ clean the room, and Tom ___ take out the trash.» (trash = basura)", "have to, has to", "We usa have y Tom usa has."),
        ("Escribe una oración: tengo que lavarme los dientes (brush my teeth).", "I have to brush my teeth.", "Have to más verbo base."),
    ],
    [
        m("La planta está seca (dry). ¿Qué escribes?", "I have to water it.", "I can't water it.", "There isn't water it.", why="Una planta seca necesita riego."),
        m("¿Qué oración describe una mochila donde sí hay lápices y no hay goma (eraser)?", "There are pencils but there isn't an eraser.", "There is pencils but there is eraser.", "There aren't pencils but an eraser.", why="Plural con are y singular negado con isn't."),
    ],
    [
        ("Corrige: «She have to goes home.»", "She has to go home.", "Has to con she y verbo base."),
        ("Escribe un contraste sobre un niño que puede pintar (paint) y no puede coser (sew). Empieza con He.", "He can paint but he can't sew.", "Habilidad y inhabilidad unidas con but."),
    ],
    [("Dejas un recado en el refrigerador: hay huevos (eggs), no hay pan (bread) y tu papá tiene que comprarlo. Escribe dos oraciones; en la segunda usa Dad, buy e it.", "There are eggs but there isn't bread. Dad has to buy it.", "Contrasta con but y expresa la necesidad con has to.")],
    [
        ("¿Qué forma sigue a have to?", "El verbo base", "No lleva s ni -ing."),
        ("¿Cuándo uso has to?", "Con he, she, it o un nombre singular", "Es tercera persona."),
        ("Al escribir un contraste, ¿para qué pongo but?", "Para oponer dos ideas", "But significa pero en español."),
    ],
    task("Escribe una ficha de un animal que elijas: gallina, delfín o conejo. Incluye dos contrastes con but y dos cosas que su cuidador o cuidadora tiene que hacer. Usa solo datos que conozcas bien.", "A hen can walk but it can't swim like a fish. It has wings but it can't fly far. Its owner has to give it water. Its owner has to clean its house.", ["dos contrastes lógicos", "dos necesidades con has to", "datos creíbles y oraciones puntuadas"], ["ficha escrita", "dibujo del animal"], ["usar to después de can", "contrastar ideas iguales"], "Marca un contraste logrado y revisa el verbo después de has to."),
    "Escribe tres cosas que tienes que hacer mañana.",
    "Compara dos animales en tres oraciones usando but y explica una diferencia.",
)

# ------------------------------------------------------------------ clase 3: presente continuo y adverbios
PARK = "Foto descrita: en el parque, un niño lee en un banco (bench), dos niñas juegan, un perro corre rápido y una señora camina despacio."

lesson(
    OA, 3,
    "La foto descrita en los ejercicios, papel y lápiz.",
    "Aprenderé a escribir lo que está ocurriendo, preguntar por escrito y decir cómo se hace una acción. Sirve para describir una foto o enviar un mensaje desde un lugar.",
    ["Conozco am, is, are.", "Sé algunos adverbios como fast y slowly."],
    [
        "Escribe el presente continuo con be más verbo en -ing: A boy is reading. Al escribir cambia la forma de algunos verbos: run → running y swim → swimming (doblan la consonante), dance → dancing (pierden la e). Negativo: He isn't reading.",
        "Las preguntas ponen be al comienzo y terminan con signo de interrogación: Is he reading? Are they playing? Las respuestas cortas son Yes, he is. No, he isn't. Yes, they are. No, they aren't. Si te preguntan por ti (Are you...?), respondes Yes, I am o No, I'm not. En inglés no se usa el signo de apertura.",
        "Para decir cómo se hace usa adverbios al final: She is singing loudly. He is walking very slowly. Muchos se forman con -ly: quiet → quietly, careful → carefully. Fast no cambia y good pasa a well.",
    ],
    [("running", "corriendo"), ("swimming", "nadando"), ("dancing", "bailando"), ("carefully", "con cuidado"), ("quietly", "en silencio"), ("well", "bien"), ("bench", "banco de plaza")],
    [
        ("Escribir sobre una foto", PARK + " Escribe una oración sobre el perro.", ["El sujeto es the dog.", "Run dobla la n: running.", "Agrego el adverbio fast."], "The dog is running fast."),
        ("Preguntar y responder", "Pregunta si las niñas están durmiendo y responde.", ["Are va primero.", "La respuesta niega con aren't."], "Are the girls sleeping? No, they aren't."),
    ],
    [
        ("Escribir «runing» o «danceing».", "Se agrega -ing sin cambiar.", "Escribe running y dancing."),
        ("Usar «¿» al comenzar la pregunta en inglés.", "Se copia la costumbre del español.", "En inglés solo se escribe ? al final."),
    ],
    [
        m("¿Qué forma con -ing de swim es correcta?", "swimming", "swiming", "swimmeing", why="Se duplica la m antes de -ing."),
        m("¿Cuál adverbio viene de quiet?", "quietly", "quieter", "quietness", why="Se agrega -ly para decir cómo."),
        m("¿Cuál es la forma de bien al decir cómo canta alguien?", "well", "good", "goodly", why="El adverbio de good es well."),
    ],
    [
        m(PARK + " ¿Quién está leyendo?", "un niño", "una señora", "las dos niñas", why="La foto lo muestra en el banco."),
        m(PARK + " ¿Cómo camina la señora?", "slowly", "fast", "loudly", why="La señora camina despacio."),
        m("«Is the baby sleeping?» ¿Qué respuesta corta afirmativa corresponde?", "Yes, he is.", "Yes, he does.", "Yes, they are.", why="Se repite is con un sujeto singular."),
    ],
    [
        ("Escribe en -ing: sit (sentarse), write (escribir), play.", "sitting, writing, playing", "Sit dobla la t, write pierde la e y play no cambia."),
        ("Escribe la pregunta: they / are / drawing (dibujando).", "Are they drawing?", "Are va primero y la pregunta cierra con signo."),
        ("Convierte careful en adverbio y completa: «She is cutting the paper ___.»", "carefully", "Se agrega -ly a careful."),
    ],
    [
        m("¿Qué oración está en presente continuo negativo?", "The boys aren't shouting.", "The boys don't shout.", "The boys didn't shout.", why="Aren't más -ing niega la acción en curso."),
        m("En una biblioteca todos hablan en voz baja. ¿Qué escribes?", "They are talking quietly.", "They are talking loudly.", "They are running fast.", why="Quietly describe la voz baja."),
    ],
    [
        ("Corrige: «Is she dance very good?»", "Is she dancing very well?", "Presente continuo con -ing y adverbio well."),
        ("Cambia a negativo: «Leo is eating.»", "Leo isn't eating.", "Se agrega not a is."),
    ],
    [("Tu primo te pregunta por mensaje «Are you studying?» y tú estás cocinando (cook). Responde por escrito en dos oraciones.", "No, I'm not. I'm cooking.", "La respuesta niega y luego dice la acción en curso.")],
    [
        ("¿Qué se escribe al final de una pregunta en inglés?", "El signo de interrogación", "Solo el de cierre."),
        ("¿Qué pasa con run al agregar -ing?", "Se duplica la n", "La palabra queda como running."),
        ("¿Dónde va el adverbio de modo?", "Después de la acción", "Por ejemplo walking slowly."),
    ],
    task("Dibuja o describe una escena: un recreo, una cocina en hora de once o una playa. Escribe un mensaje con tres oraciones en presente continuo (una negativa), dos adverbios y una pregunta con su respuesta corta.", "Hi! We are at the beach. My sister is swimming well. Dad isn't swimming. He is reading quietly. Is the dog running? Yes, it is.", ["usa be más -ing", "incluye adverbios y una negación", "la pregunta lleva signo y respuesta coherente"], ["mensaje escrito", "dibujo de la escena"], ["omitir is o are", "escribir ¿ en inglés"], "Subraya cada be y cada -ing; si falta uno, completa la oración."),
    "Escribe en -ing cinco verbos que hayas hecho hoy.",
    "Describe dos fotos con la misma acción hecha de modos distintos.",
)

# ------------------------------------------------------------------ clase 4: cantidad, plurales, números a 20, posesión
FARM = "Lista del corral: 12 hens (gallinas), 1 horse (caballo), 18 sheep (ovejas), 3 mice (ratones). El caballo es de Rosa."

lesson(
    OA, 4,
    "La lista del corral escrita en los ejercicios, papel y lápiz.",
    "Aprenderé a escribir cantidades con números hasta 20, plurales irregulares y de quién es cada cosa. Sirve para hacer inventarios y etiquetas.",
    ["Conozco there is y there are.", "Sé escribir algunos números."],
    [
        "Los números del 1 al 20 se escriben: one, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen, twenty. Usa there is con uno y there are con varios; many y a lot of indican bastante cantidad.",
        "Varios plurales son irregulares: child → children, man → men, woman → women, foot → feet, tooth → teeth, mouse → mice. Algunos no cambian: one sheep, ten sheep; one fish, five fish.",
        "Para posesión escribe my, your, his, her, our, their antes del sustantivo: This is our farm. Con un nombre propio agrega apóstrofo y s: Rosa's horse. El apóstrofo no se usa para formar plurales.",
    ],
    [("children", "niños"), ("sheep", "oveja, ovejas"), ("mice", "ratones"), ("women", "mujeres"), ("many / a lot of", "muchos / muchas"), ("our / their", "nuestro / de ellos"), ("'s", "posesión con nombre")],
    [
        ("Escribir una cantidad", FARM + " Escribe cuántas ovejas hay.", ["Son 18: eighteen.", "Sheep no cambia en plural.", "Uso there are."], "There are eighteen sheep."),
        ("Escribir posesión", FARM + " Di de quién es el caballo.", ["Escribo el nombre con 's.", "Agrego horse."], "It is Rosa's horse."),
    ],
    [
        ("Escribir «sheeps» o «mouses».", "Se aplica la regla de la s.", "Escribe sheep y mice."),
        ("Escribir «three book's».", "Se usa el apóstrofo en plurales.", "El plural es three books, sin apóstrofo."),
    ],
    [
        m("¿Cómo se escribe 15?", "fifteen", "fiveteen", "fifty", why="Fifteen es quince."),
        m("En un inventario de personas, ¿cómo anotas que hay más de una woman?", "women", "womans", "womens", why="Cambia la vocal y no agrega s."),
        m("¿Cómo se escribe «de ellos» antes de un objeto?", "their", "there", "they", why="Their indica posesión de ellos."),
    ],
    [
        m(FARM + " ¿Cuántas gallinas hay?", "twelve", "twenty", "two", why="La lista dice 12."),
        m(FARM + " ¿Cuál animal está solo?", "the horse", "the hens", "the mice", why="Solo hay un caballo."),
        m(FARM + " ¿Cuál oración es correcta sobre los ratones?", "There are three mice.", "There is three mouses.", "There are three mouse.", why="Plural irregular con are."),
    ],
    [
        ("Escribe con palabras una oración: en el patio hay 14 niños (children). Empieza con There are.", "There are fourteen children.", "Catorce es fourteen y children es plural."),
        ("Completa con his, her o our: «Pablo has a ball. It is ___ ball. Mia and I have a dog. It is ___ dog.»", "his, our", "Pablo es él y Mia y yo somos nosotros."),
        ("Escribe en plural: one foot, one tooth, one fish. Usa two.", "two feet, two teeth, two fish", "Son plurales irregulares."),
    ],
    [
        m(FARM + " Si llegan dos gallinas más, ¿qué oración es verdadera?", "There are fourteen hens.", "There are twenty-two hens.", "There are ten hens.", why="Doce más dos son catorce."),
        m("¿Qué diferencia hay entre «Ana's cats» y «two cats»?", "la primera dice de quién son", "la primera es singular", "la segunda indica dueño", why="El apóstrofo con s marca posesión."),
    ],
    [
        ("Corrige: «There is a lot of womans on the bus.»", "There are a lot of women on the bus.", "Plural irregular y are."),
        ("Escribe «la bicicleta de Tomás» en inglés.", "Tomás's bike", "El nombre lleva 's antes del objeto."),
    ],
    [("Para la feria escribes un cartel: hay 20 libros y todos son de Pilar. Escribe dos oraciones: la primera empieza con There are y la segunda con They are, y termina con books.", "There are twenty books. They are Pilar's books.", "Cantidad en letras y posesión con 's.")],
    [
        ("En un inventario, ¿cómo escribo más de un child?", "Children", "Es un plural irregular sin s."),
        ("¿Cómo se escribe 20?", "Twenty", "Es el número veinte."),
        ("¿Para qué sirve 's después de un nombre?", "Para indicar posesión", "Por ejemplo Rosa's horse."),
    ],
    task("Haz un inventario de uno de estos lugares imaginarios: una granja, una sala de juegos o una tienda de mascotas. Escribe cuatro oraciones con cantidades en letras (hasta 20), usa un plural irregular y dos expresiones de posesión.", "There are sixteen toys. There are two mice. It is Leo's robot. Our games are in the box.", ["números en letras correctos", "un plural irregular bien escrito", "dos posesiones claras"], ["inventario escrito", "dibujo"], ["poner s a sheep o fish", "usar apóstrofo en plurales"], "Cuenta los dibujos y compara con tus oraciones antes de corregir."),
    "Escribe los números del 11 al 20 sin mirar.",
    "Escribe etiquetas de posesión para cinco objetos de tu casa.",
)

# ------------------------------------------------------------------ clase 5: pasado y preguntas
DIARY = "Diario de Elisa: «Last Sunday I was at the lake. My brother did a puzzle and I made a paper boat. In the evening we felt cold.» (lake = lago, puzzle = rompecabezas, cold = frío)"

lesson(
    OA, 5,
    "El diario escrito en los ejercicios, papel y lápiz.",
    "Aprenderé a escribir acciones del pasado y a formular y responder preguntas con Who, How much, How many, Can y Where. Sirve para escribir un diario y hacer una entrevista.",
    ["Conozco was, made, did y felt.", "Sé escribir preguntas simples."],
    [
        "En pasado se escribe was (con I, he, she, it) y were (con you, we, they). Verbos frecuentes: do → did, make → made, feel → felt, go → went, have → had; los regulares agregan -ed: visit → visited.",
        "Las preguntas escritas empiezan con la palabra que indica qué quieres saber: Who (quién), Where (dónde), How many (cuántos), How much (cuánto), Can (puede). Terminan con signo de interrogación. Para preguntar por una acción pasada se usa did y el verbo base: Where did you go? How many pide un número y How much pide cantidad de algo que no se cuenta o un precio.",
        "Para responder usa los datos de la pregunta: Who made the boat? Elisa did. Where was she? She was at the lake. Can you swim? Yes, I can. Revisa que la respuesta conteste lo preguntado y no otra cosa.",
    ],
    [("Last Sunday", "el domingo pasado"), ("did", "hizo"), ("went", "fue"), ("had", "tuvo"), ("visited", "visitó"), ("Who / Where", "quién / dónde"), ("How much / How many", "cuánto / cuántos")],
    [
        ("Escribir en pasado", "Escribe en pasado: «I go to the market and I have an ice cream.» (market = feria)", ["Go pasa a went.", "Have pasa a had."], "I went to the market and I had an ice cream."),
        ("Formular una pregunta", DIARY + " Escribe una pregunta cuya respuesta sea «At the lake».", ["La respuesta es un lugar.", "Empiezo con Where.", "Uso was con Elisa."], "Where was Elisa?"),
    ],
    [
        ("Escribir «I was make a boat».", "Se mezcla be con otro verbo.", "Escribe I made a boat."),
        ("Confundir How much con How many.", "Ambos significan cuánto.", "Many para cosas contables; much para no contables."),
    ],
    [
        m("Escribes en tu diario: ¿cómo pasa make al pasado?", "made", "maked", "maded", why="Es un verbo irregular."),
        m("¿Qué palabra pregunta por una persona?", "Who", "Where", "How many", why="Who significa quién."),
        m("¿Qué pregunta pide un número de libros?", "How many books are there?", "How much books are there?", "Who many books are there?", why="Books se cuentan."),
    ],
    [
        m(DIARY + " ¿Dónde estuvo Elisa?", "en el lago", "en la feria", "en la playa", why="Escribe I was at the lake."),
        m(DIARY + " ¿Qué hizo el hermano?", "armó un rompecabezas", "hizo un barco de papel", "nadó", why="Dice my brother did a puzzle."),
        m(DIARY + " ¿Cómo se sintieron al atardecer?", "con frío", "con calor", "con hambre", why="Dice we felt cold."),
    ],
    [
        ("Completa con was o were: «My cousins ___ at home and I ___ at school.»", "were, was", "Cousins es plural e I usa was."),
        ("Escribe la pregunta para «Yes, I can» sobre tocar flauta (play the flute).", "Can you play the flute?", "Can va al comienzo."),
        ("Escribe en pasado: «She visits her aunt and does her homework.»", "She visited her aunt and did her homework.", "Visit es regular y do irregular."),
    ],
    [
        m("¿Qué respuesta corresponde a «Who made the boat?» según el diario?", "Elisa did.", "At the lake.", "Last Sunday.", why="Who pide una persona."),
        m("¿Qué pregunta tiene como respuesta «It is ten pesos»?", "How much is the apple?", "Where is the apple?", "Who is the apple?", why="Un precio se pregunta con How much."),
    ],
    [
        ("Corrige: «Where you was yesterday»", "Where were you yesterday?", "Orden de pregunta, were con you y signo final."),
        ("Responde en forma corta, con did, a «Who did a puzzle?» según el diario. Empieza con Her.", "Her brother did.", "Who pide una persona y did reemplaza la acción."),
    ],
    [("Entrevistas a una compañera sobre su fin de semana. Escribe una pregunta con Where en pasado usando go.", "Where did you go?", "En pasado la pregunta usa did y el verbo base.")],
    [
        ("¿Con qué sujeto uso were?", "You, we y they", "El plural y you usan were."),
        ("¿Qué pide How many?", "Un número de cosas contables", "Por ejemplo sillas."),
        ("¿Qué signo cierra una pregunta?", "El de interrogación", "Marca que se pregunta."),
    ],
    task("Escribe una entrada de diario de cuatro oraciones en pasado sobre un día imaginado: en el cerro, en una cocina o en un museo. Después escribe tres preguntas sobre tu texto (una con Who, una con Where y una con How many) y sus respuestas.", "Last Saturday I was at the museum. I went with my uncle. I saw ten old maps. I felt happy. Who went with you? My uncle did. Where were you? At the museum. How many maps did you see? Ten.", ["el diario está en pasado", "tres preguntas con distintas palabras", "las respuestas coinciden con el texto"], ["diario escrito", "preguntas y respuestas"], ["usar presente", "responder algo distinto"], "Intercambia las preguntas con otra persona y comprueba que las respuestas estén en tu texto."),
    "Transforma cinco oraciones de tu rutina al pasado.",
    "Agrega una pregunta con How much sobre una compra imaginada y respóndela.",
)
