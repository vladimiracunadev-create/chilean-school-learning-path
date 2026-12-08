"""Cuaderno del estudiante, 6.º básico Inglés (oficial), IN06 OA 14 (escribir textos según un modelo)."""
from __future__ import annotations

from student_content_in6_c import lesson, m
from student_content_ma01_b import task

OA = "IN06 OA 14"

# ------------------------------------------------------------------ clase 1: email y postal
EMAIL = "«To: Camila · Subject: Our robot club · Hi Camila, The robot club is on Thursday at five. We are building a small car. Can you bring batteries? See you, Martín» (Subject = asunto, building = construyendo, batteries = pilas)"
POSTCARD = "«Dear Aunt Lucy, Greetings from Chiloé! The houses on stilts are very colourful. Yesterday I ate hot soup. I miss you. Love, Benja» (houses on stilts = palafitos, colourful = coloridas, I miss you = te echo de menos)"

lesson(
    OA, 1,
    "Los modelos escritos, una hoja con un dibujo de una postal o un correo y lápiz.",
    "Aprenderé a escribir un correo y una postal siguiendo un modelo, reconociendo para quién escribo y para qué. Sirve para compartir noticias y pedir cosas por escrito.",
    ["Sé escribir oraciones con is y can.", "Conozco saludos como Hi y Bye."],
    [
        "Un email tiene destinatario (To), asunto (Subject), saludo, mensaje y despedida con tu nombre. El asunto resume en pocas palabras de qué trata. Es útil para informar o pedir algo: Can you bring...?",
        "Una postal (postcard) cuenta un viaje o un lugar. Suele comenzar con Dear... y Greetings from... (saludos desde), describe lo que ves o hiciste y termina con Love o See you soon y tu nombre. Es corta y suele ir con una imagen del lugar.",
        "Para escribir con un modelo, primero lee y descubre sus partes. Después conserva la estructura y cambia los datos: nombre, lugar, actividad y pedido. Revisa que cada oración empiece con mayúscula y termine con punto o signo de pregunta.",
    ],
    [("Subject", "asunto del correo"), ("Dear", "querido, querida"), ("Greetings from", "saludos desde"), ("See you", "nos vemos"), ("Love", "con cariño"), ("postcard", "postal"), ("bring", "traer")],
    [
        ("Descubrir las partes", EMAIL + " ¿Cuál es el asunto y qué se pide?", ["Busco Subject.", "Busco la pregunta con Can you."], "El asunto es Our robot club y se piden pilas"),
        ("Adaptar el modelo", "Cambia Chiloé por Arica en «Greetings from Chiloé!» y escribe un dato de playa (beach).", ["Mantengo la fórmula.", "Cambio el lugar y agrego una oración."], "Greetings from Arica! The beach is warm"),
    ],
    [
        ("Poner como asunto «Hi».", "Se confunde el asunto con el saludo.", "El asunto resume el tema, como Our robot club."),
        ("Copiar el modelo sin cambiar datos.", "Se cree que escribir con modelo es copiar.", "Conserva la forma y cambia los datos por los tuyos."),
    ],
    [
        m("¿Qué parte del correo resume el tema?", "Subject", "To", "See you", why="Subject significa asunto."),
        m("¿Cómo comienza una postal cariñosa?", "Dear Aunt Lucy", "Bye Aunt Lucy", "Subject Aunt Lucy", why="Dear es el saludo inicial."),
        m("¿Qué frase significa saludos desde un lugar?", "Greetings from", "See you at", "Can you bring", why="Greetings son saludos."),
    ],
    [
        m(EMAIL + " ¿Cuándo es el club?", "el jueves a las cinco", "el martes a las cinco", "el jueves a las tres", why="Dice on Thursday at five."),
        m(EMAIL + " ¿Qué están construyendo en el club?", "un auto pequeño", "un robot gigante", "una casa de madera", why="Dice We are building a small car."),
        m(POSTCARD + " ¿Qué comió Benja?", "sopa caliente", "pan fresco", "fruta fría", why="Dice I ate hot soup."),
    ],
    [
        ("Ordena las partes de un correo: (1) Hi Tomás, (2) Subject: Football, (3) See you, Ana (4) The match is on Sunday. Escribe los números.", "2, 1, 4, 3", "Asunto, saludo, mensaje y despedida."),
        ("Completa la postal con Greetings, miss o Love: «___ from Puerto Montt! I ___ you. ___, Fran»", "Greetings, miss, Love", "Cada palabra cumple una parte del modelo."),
        m("Quieres pedir que traigan un balón (ball). ¿Qué escribes?", "Can you bring a ball", "Can you bringing a ball", "You can ball bring", why="Can va primero y el verbo en forma base."),
    ],
    [
        m("Un texto dice Dear Grandma, Greetings from the south y muestra una foto de un lago. ¿Qué es?", "una postal", "un horario", "una tira cómica", why="Cuenta un lugar a un familiar."),
        m("¿Qué asunto resume mejor un correo sobre una prueba corta del lunes?", "Monday quiz", "Hi there", "My favourite colour", why="El asunto debe decir de qué trata."),
    ],
    [
        ("Corrige las mayúsculas y la puntuación: «hi pedro, can you bring a ruler» (ruler = regla)", "Hi Pedro, can you bring a ruler?", "Se inicia con mayúscula, el nombre también y la pregunta cierra con signo."),
        ("Completa la postal con el pasado de see: «Yesterday I ___ a volcano.» (volcano = volcán)", "saw", "Saw es el pasado de see."),
    ],
    [("Un correo con el asunto «Library books» pide a un compañero devolver un libro. Completa con return o subject: «Can you ___ the book?» (return = devolver)", "return", "La petición usa Can you más el verbo base.")],
    [
        ("¿Qué partes tiene un correo?", "Destinatario, asunto, saludo, mensaje y despedida", "Cada una cumple una función."),
        ("¿Qué cambio al usar un modelo?", "Los datos propios", "La estructura se conserva."),
        ("¿Para qué sirve una postal?", "Para contar un lugar o viaje", "Es corta e ilustrada."),
    ],
    task("Escribe siguiendo el modelo uno de estos textos: (a) un correo a una compañera para avisar que el taller de ciencias es el viernes a las cuatro y pedir una lupa (magnifying glass), o (b) una postal desde un lugar imaginado: la montaña, la playa o el campo. Incluye un dibujo.", "(a) To: Isa. Subject: Science workshop. Hi Isa, The science workshop is on Friday at four. Can you bring a magnifying glass? See you, Teo.", ["tiene todas las partes del modelo", "los datos son claros", "usa mayúsculas y puntuación"], ["texto escrito", "dibujo de apoyo"], ["olvidar el saludo o la firma", "copiar sin cambiar datos"], "Señala la parte más clara y revisa con el modelo si falta alguna."),
    "Marca con colores las partes del correo de Martín.",
    "Responde al correo de Martín aceptando o rechazando con una razón.",
)

# ------------------------------------------------------------------ clase 2: agenda e invitación
AGENDA = "Agenda de Sofi: Monday 4:00 swimming · Tuesday 5:30 piano · Wednesday free · Saturday 11:00 grandma's house (free = libre)"
INVITE = "«You are invited! Come to our plant fair. Date: Saturday, October 10. Time: 10:00 to 1:00. Place: school garden. Bring a small pot. RSVP to Mr. Díaz.» (plant fair = feria de plantas, pot = macetero, RSVP = confirma asistencia)"

lesson(
    OA, 2,
    "La agenda y la invitación escritas, una regla para dibujar una tabla y lápiz.",
    "Aprenderé a escribir una agenda y una invitación con datos ordenados: día, hora, lugar y actividad. Sirve para organizar el tiempo y avisar de un evento.",
    ["Sé decir la hora en inglés.", "Conozco los días de la semana."],
    [
        "Una agenda (planner o diary) usa notas breves, no oraciones largas: día, hora y actividad. Por ejemplo Monday 4:00 swimming. Los días en inglés se escriben con mayúscula: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.",
        "Una invitación responde qué, cuándo y dónde: Date (fecha), Time (hora), Place (lugar). Suele comenzar con You are invited! y puede pedir algo con Bring... Los meses también llevan mayúscula: October, March. RSVP pide avisar si vas.",
        "Antes de escribir reúne los datos y ordénalos igual que el modelo. Revisa que no falte la hora o el lugar: sin ellos el invitado no sabe adónde ir. Un dibujo o un borde decorado ayuda, pero no debe tapar los datos.",
    ],
    [("date", "fecha"), ("time", "hora"), ("place", "lugar"), ("You are invited", "estás invitado"), ("free", "libre"), ("RSVP", "confirma tu asistencia"), ("bring", "trae")],
    [
        ("Leer una agenda", AGENDA + " ¿Cuándo puede Sofi ir a la biblioteca sin chocar con otra actividad?", ["Busco un espacio sin actividad.", "Wednesday dice free."], "El Wednesday"),
        ("Completar una invitación", "El picnic es a las cuatro, pero falta ese dato: «Birthday picnic. Date: Sunday, May 3. Place: city park.»", ["Los tres datos son fecha, hora y lugar.", "Agrego Time con las cuatro."], "Time: 4:00"),
    ],
    [
        ("Escribir los días con minúscula.", "En español van con minúscula.", "En inglés se escriben Monday, Friday."),
        ("Olvidar el lugar en la invitación.", "El autor ya lo sabe.", "Incluye Place para el lector."),
    ],
    [
        m("¿Qué dato responde «Place»?", "dónde es", "cuándo es", "quién cocina", why="Place significa lugar."),
        m("¿Cuál día está bien escrito?", "Thursday", "thursday", "Thusday", why="Lleva mayúscula y h."),
        m("¿Qué significa free en una agenda?", "libre, sin actividad", "gratis la entrada", "ocupado todo el día", why="Free indica que no hay compromiso."),
    ],
    [
        m(AGENDA + " ¿Qué hace Sofi el martes?", "toca piano", "nada", "va donde su abuela", why="Tuesday dice piano."),
        m(AGENDA + " ¿A qué hora va a nadar?", "a las cuatro", "a las cinco y media", "a las once", why="Monday 4:00 swimming."),
        m(INVITE + " ¿Qué deben llevar los invitados?", "un macetero pequeño", "una planta grande", "una silla", why="Dice Bring a small pot."),
    ],
    [
        ("Escribe una nota de agenda con estos datos: viernes, 6:00, fútbol (football). Sigue el modelo día, hora y actividad.", "Friday 6:00 football", "La agenda usa notas breves en ese orden."),
        ("Completa con Date, Time o Place: «___: July 8. ___: 3:00. ___: library.»", "Date, Time, Place", "Cada etiqueta indica un dato."),
        m(INVITE + " Si no sabes si puedes ir, ¿a quién avisas?", "a Mr. Díaz", "a la abuela de Sofi", "a nadie", why="RSVP to Mr. Díaz."),
    ],
    [
        m(INVITE + " Lalo llega a las dos de la tarde. ¿Qué pasa?", "la feria ya terminó", "la feria recién empieza", "la feria es otro mes", why="El horario es de 10 a 1."),
        m(AGENDA + " Un amigo propone ver una película el sábado a las once. ¿Puede Sofi?", "no, va a la casa de su abuela", "sí, está libre", "no, tiene piano", why="El sábado a esa hora está ocupada."),
    ],
    [
        ("Corrige las mayúsculas: «we meet on friday in march.»", "We meet on Friday in March.", "Inicio de oración, días y meses van con mayúscula."),
        ("Escribe en dos palabras el pedido de una invitación para que traigan agua (water).", "Bring water", "Bring pide que lleven algo."),
    ],
    [("Tu curso organiza una muestra de dibujos el 5 de junio a las tres en la sala 4 (classroom 4). Escribe las tres líneas con Date, Time y Place.", "Date: June 5. Time: 3:00. Place: classroom 4", "La invitación entrega fecha, hora y lugar.")],
    [
        ("¿Qué tres datos no pueden faltar en una invitación?", "Fecha, hora y lugar", "El invitado los necesita para asistir."),
        ("¿Cómo se escriben las notas de una agenda?", "Breves, con día, hora y actividad", "Se leen de un vistazo."),
        ("¿Los meses en inglés van con mayúscula?", "Sí", "Es la regla del inglés."),
    ],
    task("Elige un evento: una feria de juguetes, una tarde de juegos de mesa o una caminata familiar. Escribe una invitación con título, Date, Time, Place y un pedido con Bring, y arma una agenda de tres días para prepararlo.", "You are invited! Board games afternoon. Date: Sunday, June 14. Time: 4:00. Place: my living room. Bring a game. Agenda: Thursday 6:00 clean · Friday 5:00 buy juice · Saturday 7:00 make cards.", ["incluye fecha, hora y lugar", "la agenda tiene día, hora y actividad", "usa mayúsculas en días y meses"], ["invitación decorada", "agenda de tres días"], ["omitir un dato", "escribir días con minúscula"], "Pide a otra persona que diga cuándo y dónde es solo leyendo; si duda, mejora ese dato."),
    "Copia la agenda de Sofi y agrega una actividad el viernes.",
    "Escribe dos respuestas a una invitación: una que acepta y otra que rechaza con razón.",
)

# ------------------------------------------------------------------ clase 3: cuento y rima
MINI = "«Once there was a small turtle. She wanted to see the mountain. She walked and walked for three days. At last she saw the top and smiled.» (once there was = había una vez, at last = por fin, top = cima)"
RIME = "«The moon is bright, / it shines at night. / I close my eyes, / and say goodbyes.» (bright = brillante, shines = brilla)"

lesson(
    OA, 3,
    "El cuento y la rima escritos, hojas para tu versión ilustrada y lápiz.",
    "Aprenderé a escribir un cuento breve y una rima siguiendo un modelo, cambiando personajes y palabras. Sirve para compartir ideas e imaginar en inglés.",
    ["Sé verbos en pasado como was, walked y saw.", "Conozco animales y lugares."],
    [
        "Un cuento breve tiene comienzo (quién y dónde), problema o deseo, acciones y final. El comienzo clásico es Once there was... y las acciones van en pasado: wanted, walked, saw. At last (por fin) anuncia el final.",
        "Una rima juega con sonidos que terminan igual: bright / night, eyes / goodbyes. Importa el sonido, no la escritura: blue y shoe riman aunque se escriban distinto. Escribe versos cortos y léelos en voz alta para escuchar si suenan parecidos.",
        "Para crear tu versión conserva la forma del modelo y cambia piezas: la tortuga por un conejo, la montaña por el mar. Mantén el orden de los hechos y agrega un dibujo por cada parte.",
    ],
    [("Once there was", "había una vez"), ("wanted", "quería"), ("at last", "por fin"), ("rhyme", "rima"), ("line", "verso o línea"), ("end", "final"), ("character", "personaje")],
    [
        ("Reconocer las partes", MINI + " ¿Cuál es el deseo del personaje?", ["Busco wanted.", "Quería ver la montaña."], "Ver la montaña"),
        ("Cambiar una rima", "En «The moon is bright, / it shines at ___» pon una palabra que rime.", ["Busco el sonido final de bright.", "Night suena igual."], "night"),
    ],
    [
        ("Mezclar presente y pasado en el cuento.", "Se olvida que ya ocurrió.", "Usa pasado en todas las acciones."),
        ("Creer que riman las palabras que comienzan igual.", "Se mira el inicio.", "La rima compara los sonidos finales."),
    ],
    [
        m("¿Qué frase inicia un cuento?", "Once there was", "At last", "See you soon", why="Presenta al personaje al comienzo."),
        m("¿Cuál palabra rima con night?", "light", "nose", "moon", why="Terminan con el mismo sonido."),
        m("En un cuento, ¿qué idea entrega at last?", "por fin", "al principio", "nunca", why="Indica que algo esperado ocurre."),
    ],
    [
        m(MINI + " ¿Quién es el personaje principal?", "una tortuga pequeña", "una montaña alta", "un niño", why="Dice a small turtle."),
        m(MINI + " ¿Cuántos días caminó?", "tres", "dos", "cinco", why="Dice for three days."),
        m(RIME + " ¿Qué dos palabras riman en los dos últimos versos?", "eyes y goodbyes", "close y say", "moon y my", why="Cierran los versos con igual sonido."),
    ],
    [
        ("Ordena las partes de un cuento: (1) At last he found his hat. (2) Once there was a boy. (3) He looked under the bed. Escribe los números.", "2, 3, 1", "Comienzo, acción y final."),
        ("Completa en pasado: «The rabbit ___ (want) a carrot, so he ___ (walk) to the farm.»", "wanted, walked", "Los verbos regulares agregan -ed."),
        m("Completa la rima: «I see a bee / up in a ___»", "tree", "house", "flower", why="Tree rima con bee."),
    ],
    [
        m("Un cuento dice cómo empieza y qué hizo el personaje, pero no cómo terminó. ¿Qué falta?", "el final", "el título del libro", "el nombre del autor", why="Un cuento se cierra resolviendo el deseo o problema."),
        m("¿Qué cambio mantiene la forma del cuento de la tortuga?", "una rana quería ver el río", "una lista de compras de la tortuga", "una invitación a la montaña", why="Conserva personaje con deseo y cambia los datos."),
    ],
    [
        ("Corrige: «Once there was a cat. He want a fish and he see one.» (fish = pez)", "Once there was a cat. He wanted a fish and he saw one", "Los dos verbos van en pasado."),
        ("Escribe la palabra que rima con cat y nombra una alfombra pequeña. Empieza con m.", "mat", "Mat rima con cat y es un tapete."),
    ],
    [("Para el mural ordena el final del cuento del conejo: his carrot / he / At last / found (found = encontró, carrot = zanahoria)", "At last he found his carrot", "At last abre el desenlace y found va en pasado.")],
    [
        ("¿Qué partes tiene un cuento breve?", "Comienzo, deseo o problema, acciones y final", "Dan orden a la historia."),
        ("¿Qué comparten dos palabras que riman?", "El sonido final", "Importa cómo suenan."),
        ("¿En qué tiempo se cuentan las acciones?", "En pasado", "La historia ya ocurrió."),
    ],
    task("Escribe un cuento de cuatro oraciones o una rima de cuatro versos con un dibujo. Opciones: un conejo que quería ver la nieve, un niño que perdió su gorro en el viento o una rima sobre la lluvia. Palabras útiles: snow (nieve), wind (viento), rain/again/train.", "Once there was a rabbit. He wanted to see snow. He climbed a big hill. At last he saw snow and jumped.", ["sigue la forma elegida", "usa pasado en el cuento o rima en los versos", "incluye un dibujo coherente"], ["texto escrito", "dibujo"], ["no dar un final", "rimar solo por la primera letra"], "Lee en voz alta, destaca un verbo o rima lograda y arregla la línea que no se entienda."),
    "Lee la rima de la luna en voz alta y aplaude al oír las rimas.",
    "Convierte tu cuento en una postal que el personaje envía desde su destino.",
)

# ------------------------------------------------------------------ clase 4: tira cómica y elegir el formato
STRIP = "Tira de 3 viñetas. 1: una niña mira su reloj, globo «Oh no, I'm late!» 2: corre, texto «Run, run!» 3: llega a una sala vacía, globo «Today is Sunday!» (late = atrasada, empty = vacía)"

lesson(
    OA, 4,
    "La tira descrita en los ejercicios, una hoja dividida en tres cuadros y lápices.",
    "Aprenderé a escribir una tira cómica con globos de diálogo y a elegir el formato según lo que quiero compartir. Sirve para contar algo con pocas palabras y muchas imágenes.",
    ["Conozco correo, postal, agenda, invitación, cuento y rima.", "Sé escribir oraciones cortas."],
    [
        "Una tira cómica (comic strip) se divide en viñetas (panels) que se leen de izquierda a derecha. Los globos (speech bubbles) tienen lo que dice cada personaje; los cartuchos narran con frases cortas como Later (más tarde).",
        "En los globos caben pocas palabras: Oh no! I'm late! Look! Las preguntas llevan signo de interrogación al final y las exclamaciones, de exclamación. La última viñeta suele dar la sorpresa o la solución.",
        "Elige el formato según el propósito: para pedir algo a un compañero, un correo; para contar un viaje, una postal; para ordenar tu semana, una agenda; para convocar a un evento, una invitación; para entretener con una historia, un cuento, una rima o una tira.",
    ],
    [("comic strip", "tira cómica"), ("panel", "viñeta"), ("speech bubble", "globo de diálogo"), ("Later", "más tarde"), ("Look!", "¡mira!"), ("Oh no!", "¡oh no!"), ("late", "atrasado")],
    [
        ("Leer una tira", STRIP + " ¿Cuál es la sorpresa final?", ["Miro la última viñeta.", "La sala está vacía porque es domingo."], "La niña corrió pero era domingo"),
        ("Elegir formato", "Quieres avisar a tu curso que habrá una obra de teatro el viernes.", ["El propósito es convocar.", "Necesito fecha, hora y lugar."], "Una invitación"),
    ],
    [
        ("Poner un párrafo largo en un globo.", "Se quiere contar todo con texto.", "Usa pocas palabras y deja que el dibujo muestre."),
        ("Leer las viñetas en cualquier orden.", "No se marca la secuencia.", "Ordénalas de izquierda a derecha."),
    ],
    [
        m("¿Dónde va lo que dice un personaje?", "en el globo", "en el asunto", "en la agenda", why="El globo contiene su habla."),
        m("¿Qué es un panel?", "una viñeta", "un saludo", "una rima", why="Cada cuadro de la tira es un panel."),
        m("¿Qué formato ordena tus actividades de la semana?", "una agenda", "una rima", "una postal", why="La agenda registra días y horas."),
    ],
    [
        m(STRIP + " ¿Qué siente la niña al principio?", "apuro porque cree que está atrasada", "alegría porque ganó", "sueño porque es de noche", why="Dice I'm late."),
        m(STRIP + " ¿Qué texto está en la segunda viñeta?", "Run, run!", "Today is Sunday!", "Oh no, I'm late!", why="Aparece mientras corre."),
        m("¿Qué formato conviene para contar a tu abuelo que conociste el mar?", "una postal", "una agenda", "un horario escolar", why="La postal comparte un viaje."),
    ],
    [
        ("Ordena las viñetas: (1) «Thanks!» (2) «I lost my pen.» (3) «Here is a pen.» Escribe los números.", "2, 3, 1", "Primero el problema, luego la ayuda y al final el agradecimiento."),
        ("Completa el globo con Look o late: «___! A rainbow!» (rainbow = arcoíris)", "Look", "Look pide mirar."),
        ("Convierte en globo corto la frase «The girl says that she is very hungry». Empieza con I'm.", "I'm very hungry", "El globo usa las palabras del personaje en primera persona."),
    ],
    [
        m("En una tira, la viñeta 3 muestra a un niño empapado diciendo «I forgot my umbrella!» ¿Qué pudo mostrar la viñeta 1?", "nubes negras y el paraguas en casa", "un cumpleaños con pastel", "un perro dormido al sol", why="Anuncia la lluvia y el olvido."),
        m("¿Qué texto sobra en un globo de tira?", "un párrafo de ocho líneas", "Oh no", "Look at that", why="Los globos necesitan frases cortas."),
    ],
    [
        ("Corrige la puntuación del globo: «Where is my shoe.»", "Where is my shoe?", "Una pregunta termina con signo de interrogación."),
        ("Escribe el cartucho que indica que pasó tiempo entre viñetas.", "Later", "Later significa más tarde."),
    ],
    [("Tienes que enseñar a un niño menor a lavarse las manos con tres dibujos y poco texto. ¿Qué formato de la clase eliges?", "Una tira cómica", "Combina viñetas y pocas palabras para mostrar pasos.")],
    [
        ("En una tira cómica en inglés, ¿hacia dónde avanza la lectura de los cuadros?", "De izquierda a derecha", "Así sigue la historia."),
        ("¿Qué suele pasar en la última viñeta?", "Hay una sorpresa o solución", "Cierra la historia."),
        ("¿Qué decide qué formato usar?", "El propósito y el lector", "Cada formato sirve para algo."),
    ],
    task("Crea una tira de tres viñetas con globos en inglés. Elige una historia: un perro que esconde un calcetín, una niña que busca sus lentes y los tiene puestos, o dos amigos que preparan jugo y se les acaba la fruta. Luego decide qué otro formato usarías para invitar a un amigo a leerla y escríbelo en dos líneas.", "1: «Where is my sock?» 2: «Max! Is it you?» 3: dibujo del perro, «Woof! Sorry!» Invitación: Come and read my comic. Friday, 5:00, my house.", ["tres viñetas en orden con globos cortos", "hay una sorpresa o solución", "el segundo formato tiene los datos necesarios"], ["tira dibujada", "mini invitación"], ["globos demasiado largos", "viñetas sin relación"], "Pide a alguien que cuente la historia mirando tu tira y ajusta la viñeta que no se entienda."),
    "Escribe un globo para cada dibujo de una tira muda que tú hagas.",
    "Cuenta la historia de la tira como cuento en pasado de cuatro oraciones.",
)
