"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 07 (textos literarios: rimas, canciones y cuentos).

Rimas, canciones y cuentos son originales del proyecto, con palabras frecuentes, repetición y pista en español.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 07"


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


# ------------------------------------------------------------------ clase 1: tema general
SNAIL = "Rima: «Little snail, little snail, slow along the garden trail. Rain or sun, you do not stop, up the leaf and to the top.» (snail = caracol, trail = sendero, leaf = hoja, top = la punta) Dibujo: un caracol que sube por una hoja en un jardín."
BREAD = "Canción: «Warm bread, warm bread, early in the day. Grandpa makes the warm bread, then we go to play. Flour on the table, flour on my nose, warm bread, warm bread, everybody knows.» (bread = pan, flour = harina, nose = nariz, knows = sabe) Dibujo: un abuelo y un niño con harina en la nariz, junto a un pan que humea."
SOCK = "Cuento: «Pip lost one red sock. He looked under the bed. He looked in the box. He looked behind the door. At last, he found it on the dog's head! Pip and the dog laughed.» (sock = calcetín, behind = detrás de, at last = por fin, laughed = se rieron) Dibujo: un niño con un solo calcetín rojo y un perro que mueve la cola en su pieza."

lesson(
    1,
    "La rima, la canción y el cuento escritos en los ejercicios; lápices de colores para dibujar.",
    "Aprenderé a distinguir una rima, una canción y un cuento, y a decir de qué trata cada uno en general.",
    ["Sé leer frases cortas en inglés con ayuda.", "Conozco palabras de la casa, la comida y los animales."],
    [
        "Los textos literarios (literary texts) se leen para disfrutar e imaginar. Una rima (rhyme) es un texto corto en verso en que algunas palabras terminan con el mismo sonido, como snail y trail. Una canción (song) está hecha para cantarse y suele repetir una frase. Un cuento (story) narra algo que le pasa a un personaje.",
        "El tema general (general topic) responde «¿de qué trata todo el texto?». Para descubrirlo mira el dibujo (aquí viene descrito después de «Dibujo:»), lee el título o la primera línea y fíjate en las palabras que se repiten. La repetición no es un error: señala lo importante.",
        "No necesitas conocer cada palabra. Con las que se repiten y las pistas en español puedes formar una frase como «trata de un caracol que sube a una hoja». Después vuelve al texto y comprueba que tu frase sirve para el comienzo y el final.",
    ],
    [("rhyme", "rima"), ("song", "canción"), ("story", "cuento"), ("topic", "tema"), ("repeat", "repetir"), ("snail", "caracol"), ("bread", "pan")],
    [
        ("Encontrar el tema por repetición", BREAD + " ¿Cuál es el tema general?", ["Warm bread se repite varias veces.", "Se nombra a Grandpa haciéndolo.", "Digo el tema en una frase."], "El pan calentito que prepara el abuelo"),
        ("Reconocer un cuento", SOCK + " ¿Por qué es un cuento?", ["Hay un personaje, Pip.", "Le pasa algo en orden y se resuelve."], "Porque narra lo que le pasa a Pip hasta encontrar su calcetín"),
    ],
    [
        ("Tomar la primera palabra desconocida como el tema.", "Una palabra aislada no resume el texto.", "Busca lo que se repite en varias líneas."),
        ("Llamar canción a cualquier texto que tiene un animal.", "La clase de texto depende de su forma, no del animal.", "Mira si está en verso, si repite frases o si narra hechos."),
    ],
    [
        (SNAIL + " ¿De qué animal habla? a) un pájaro b) un perro c) un caracol", "c) un caracol", "Snail se repite al comienzo."),
        (SOCK + " ¿Qué perdió Pip? a) un calcetín b) un zapato c) un gorro", "a) un calcetín", "La primera frase lo dice."),
        (BREAD + " ¿Quién hace el pan? a) la profesora b) el perro c) el abuelo", "c) el abuelo", "Grandpa significa abuelo."),
    ],
    [
        (SNAIL + " ¿Cuál es el tema general? a) un caracol lento que sigue hasta arriba b) una carrera de autos muy rápidos en la ciudad c) un día de compras", "a) un caracol lento que sigue hasta arriba", "No se detiene y llega a la punta."),
        (SOCK + " ¿Qué tipo de texto es? a) una receta b) un cuento c) un aviso", "b) un cuento", "Narra una búsqueda con un final."),
        (BREAD + " ¿Qué frase se repite como un coro? a) we go to play b) warm bread c) on my nose", "b) warm bread", "Aparece al comienzo y al final."),
    ],
    [
        (SNAIL + " Escribe la palabra de la rima que rima con snail.", "trail", "Las dos terminan con el mismo sonido."),
        (SOCK + " Completa en inglés: «At last, he found it on the dog's ___.»", "head", "El calcetín estaba en la cabeza del perro."),
        (BREAD + " Escribe en inglés lo que hay sobre la mesa.", "flour", "El verso dice Flour on the table."),
    ],
    [
        (SOCK + " ¿Qué título resume mejor el cuento? a) My new bed b) The big rain c) Where is my sock", "c) Where is my sock", "Todo el cuento es la búsqueda."),
        (SNAIL + " ¿Qué verso muestra que el caracol no se rinde? a) you do not stop b) little snail c) along the garden", "a) you do not stop", "Do not stop significa que no se detiene."),
    ],
    [
        ("Lee: «Kite, kite, up so high, dancing, dancing in the sky.» (kite = volantín, high = alto). Dibujo: un volantín en el cielo. Escribe las dos palabras que riman.", "high y sky", "Las dos terminan con el mismo sonido."),
        ("Lee: «Tam plants a seed. She gives it water every day. One morning, a yellow flower says hello to the sun.» (seed = semilla). Dibujo: una niña con una regadera junto a una flor amarilla. ¿Cuál es el tema? a) un viaje en bus b) un partido de fútbol bajo el sol de la mañana c) una semilla que llega a ser flor", "c) una semilla que llega a ser flor", "El texto empieza con seed y termina con flower."),
    ],
    [("Quieres elegir un texto para cantar en el acto del curso, con una frase que todos puedan repetir. ¿Cuál eliges? a) la canción del pan b) el cuento de Pip c) ninguno tiene repetición", "a) la canción del pan", "Warm bread se repite y es fácil de cantar.")],
    [
        ("¿Qué es una rhyme? a) una receta b) una rima c) un mapa", "b) una rima", "Tiene sonidos finales parecidos."),
        ("¿Qué ayuda a hallar el tema? a) el número de página b) las palabras repetidas c) las comas", "b) las palabras repetidas", "Señalan lo importante."),
        ("Un texto que narra lo que le pasa a un personaje es… a) un menú b) un horario c) un cuento", "c) un cuento", "El cuento tiene personajes y hechos."),
    ],
    task("Elige la rima, la canción o el cuento. Léelo en voz alta dos veces, dibuja el tema y escribe una frase en español que empiece con «Trata de…».",
         "Dibujo: un caracol sobre una hoja. Trata de un caracol que avanza despacio hasta arriba.",
         ["El dibujo muestra el tema general.", "La frase sirve para todo el texto.", "Nombra al menos una palabra inglesa repetida o clave."],
         "El dibujo, la frase y la palabra clave.",
         ["Dibujar solo un detalle.", "Decir un tema que no aparece."],
         "Muestra el dibujo a alguien y pregunta qué texto representa."),
    "Marca con un color las palabras repetidas de la canción.",
    "Agrega dos versos propios a la rima del caracol.",
)

# ------------------------------------------------------------------ clase 2: personajes, lugar y tiempo
OWL = "Cuento: «One cold night, Olga the owl sat in an old tree in the forest. A small mouse, Milo, was crying under the tree. “I can't find my house,” said Milo. “Don't worry,” said Olga. “I can see in the dark.” Soon they found the house.» (owl = búho, forest = bosque, crying = llorando, dark = oscuridad) Dibujo: un búho en un árbol viejo y, abajo, un ratoncito con lágrimas, bajo la luna."
BEACH = "Cuento: «On a hot summer morning, Rita and her brother Teo were at the beach. They made a sand castle. A big wave came and washed one tower away. Teo said, “Oh no!” Rita said, “Let's build it again.”» (sand = arena, wave = ola, tower = torre, build = construir) Dibujo: una niña y un niño junto a un castillo de arena, con el mar y el sol."
WORDS = "Familias de palabras: rain, raining, rainy (lluvia, lloviendo, lluvioso); play, playing, player (jugar, jugando, jugador)."

lesson(
    2,
    "Los dos cuentos escritos en los ejercicios, hoja y lápiz.",
    "Aprenderé a encontrar quiénes participan (characters), dónde (place) y cuándo (time) ocurre un cuento, usando pistas y familias de palabras.",
    ["Sé reconocer un cuento.", "Conozco algunos animales y lugares en inglés."],
    [
        "Los personajes (characters) son las personas o animales que hacen o dicen algo. Suelen tener nombre o aparecer con a o an la primera vez, como a small mouse. Las comillas muestran lo que dice cada uno, y said (dijo) indica quién habla.",
        "El lugar (place) responde where: busca expresiones con in, at o under, como in the forest o at the beach. El tiempo (time) responde when: One cold night, On a hot summer morning, yesterday. Esas expresiones suelen estar al comienzo del cuento.",
        "Las familias de palabras (word families) comparten una parte: rain, raining y rainy. Si conoces una, puedes adivinar las demás. Así entiendes más sin traducir todo: en rainy day reconoces rain y sabes que habla de lluvia.",
    ],
    [("character", "personaje"), ("place", "lugar"), ("time", "tiempo, momento"), ("said", "dijo"), ("night", "noche"), ("beach", "playa"), ("rainy", "lluvioso")],
    [
        ("Hallar lugar y tiempo", OWL + " ¿Dónde y cuándo ocurre?", ["Busco el comienzo: One cold night.", "Busco in: in an old tree in the forest."], "En un árbol del bosque, una noche fría"),
        ("Usar una familia de palabras", WORDS + " ¿Qué es un player?", ["Reconozco play: jugar.", "La terminación -er indica quien lo hace."], "Un jugador"),
    ],
    [
        ("Contar como personaje cualquier cosa nombrada, como el árbol.", "Un personaje actúa o habla.", "Pregunta: ¿hace o dice algo?"),
        ("Confundir lugar con tiempo.", "Where pide un lugar y when un momento.", "Marca el lugar con un cuadrado y el tiempo con un círculo."),
    ],
    [
        (OWL + " ¿Quiénes son los personajes? a) Olga y Milo b) Rita y Teo c) el árbol y la casa", "a) Olga y Milo", "Son quienes hablan y actúan."),
        (BEACH + " ¿Dónde ocurre el cuento? a) en el bosque b) en la escuela c) en la playa", "c) en la playa", "Dice at the beach."),
        (OWL + " ¿Cuándo ocurre? a) en una noche fría b) en una mañana de verano c) a mediodía", "a) en una noche fría", "Comienza con One cold night."),
    ],
    [
        (OWL + " ¿Qué es Milo? a) un búho b) un ratón c) un niño", "b) un ratón", "A small mouse, Milo."),
        (BEACH + " ¿Cuándo ocurre? a) una noche de invierno b) una mañana calurosa de verano c) una tarde de otoño", "b) una mañana calurosa de verano", "Hot summer morning lo dice."),
        (OWL + " ¿Quién dice “I can see in the dark”? a) Milo b) el árbol c) Olga", "c) Olga", "Olga sigue hablando después de Don't worry."),
    ],
    [
        (BEACH + " Escribe en inglés qué construyeron los niños.", "a sand castle", "El cuento dice They made a sand castle."),
        (WORDS + " Completa: «It is ___ today. Take your umbrella.» (umbrella = paraguas). Usa rainy o player.", "rainy", "Se describe un día con lluvia."),
        (OWL + " Completa en inglés: «Olga the ___ sat in an old tree.»", "owl", "Olga es un búho."),
    ],
    [
        (OWL + " ¿Por qué Olga puede ayudar? a) porque ve en la oscuridad b) porque tiene un mapa c) porque es de día", "a) porque ve en la oscuridad", "Ella dice I can see in the dark."),
        (BEACH + " ¿Qué palabra de Rita muestra que no se rinde? a) Oh no b) wave c) again", "c) again", "Build it again es volver a construir."),
    ],
    [
        ("Lee: «Last winter, a boy called Nilo walked to the library with his dog, Tuna.» Dibujo: un niño abrigado que camina con su perro. Escribe en inglés el tiempo, el lugar y los dos personajes en ese orden.", "Last winter, the library, Nilo y Tuna", "El tiempo abre la frase y el lugar va tras to."),
        ("Si sing significa cantar, ¿qué es un singer? a) un cantante b) una canción triste c) un escenario", "a) un cantante", "La terminación -er nombra a quien hace la acción."),
    ],
    [("Vas a representar el cuento de la playa con una maqueta. ¿Qué materiales muestran el lugar? a) árboles de noche y un búho b) arena de papel y una ola azul c) pupitres y pizarra", "b) arena de papel y una ola azul", "El cuento ocurre en la playa junto al mar.")],
    [
        ("¿Qué significa character? a) lugar b) personaje c) final", "b) personaje", "Es quien actúa en el cuento."),
        ("¿Qué expresión indica tiempo? a) in the forest b) a small mouse c) One cold night", "c) One cold night", "Responde a la pregunta cuándo."),
        ("¿Qué palabra es de la familia de rain? a) raining b) train c) ruler", "a) raining", "Comparte rain y su significado."),
    ],
    task("Completa una ficha de uno de los dos cuentos con Characters, Place y Time, copiando las palabras en inglés. Después dibuja el lugar con los personajes.",
         "Characters: Rita, Teo. Place: the beach. Time: a hot summer morning.",
         ["Los tres datos son correctos.", "Usa las palabras del cuento.", "El dibujo coincide con el lugar y los personajes."],
         "La ficha y el dibujo.",
         ["Mezclar datos de los dos cuentos.", "Escribir un objeto como personaje."],
         "Señala en el cuento la frase de donde sacaste cada dato."),
    "Lee un cuento en voz alta y levanta una mano cuando nombres un personaje.",
    "Cambia el lugar y el tiempo del cuento de la playa y escribe la primera frase nueva.",
)

# ------------------------------------------------------------------ clase 3: secuencia
SEED = "Cuento: «Beginning: Lalo finds a tiny seed. Middle: He puts it in a pot and gives it water every day. Weeks go by. End: A red tomato grows, and Lalo shares it with his sister.» (pot = macetero, grows = crece, shares = comparte) Dibujo: un niño con un macetero, una regadera y una planta con un tomate rojo."
CLOUD = "Cuento: «First, a little cloud was alone in the sky. Then, it saw a dry field. Next, it called its cloud friends. Together they made rain. In the end, the field was green and happy.» (alone = sola, dry field = campo seco, together = juntas) Dibujo: una nubecita con cara sobre un campo de pasto seco."
BALL = "Cuento: «Nina kicked her ball. The ball flew over the wall. Nina rang the neighbor's bell. The neighbor gave the ball back with a smile.» (kicked = pateó, flew = voló, wall = muro, rang the bell = tocó el timbre) Dibujo: una niña, una pelota en el aire y un muro con una casa al otro lado."

lesson(
    3,
    "Los tres cuentos escritos en los ejercicios; tiras de papel para anotar eventos.",
    "Aprenderé una estrategia para ordenar los hechos de un cuento en beginning, middle y end.",
    ["Sé identificar personajes, lugar y tiempo.", "Sé qué significan first y then."],
    [
        "Casi todos los cuentos tienen tres partes. El beginning (comienzo) presenta al personaje y la situación. El middle (desarrollo) cuenta lo que se hace o el problema. El end (final) muestra cómo termina. Un evento (event) es una cosa que pasa.",
        "Las palabras de orden ayudan: First (primero), Then (luego), Next (después), In the end (al final). Si no aparecen, pregúntate qué tuvo que pasar antes para que ocurra lo siguiente: una pelota no puede volver si antes no salió.",
        "Estrategia: escribe cada evento en una tira de papel, ordena las tiras y cuenta el cuento señalándolas. Si una parte no tiene sentido, relee. Así compruebas la secuencia (sequence) sin memorizar el texto completo.",
    ],
    [("beginning", "comienzo"), ("middle", "parte central"), ("end", "final"), ("event", "hecho o suceso"), ("sequence", "secuencia, orden"), ("then", "luego"), ("in the end", "al final")],
    [
        ("Separar las tres partes", SEED + " ¿Qué pasa en el middle?", ["Busco la etiqueta Middle.", "Leo las acciones: pone la semilla y la riega."], "Lalo planta la semilla y la riega cada día"),
        ("Ordenar sin palabras de orden", BALL + " ¿Qué pasa justo antes de que Nina toque el timbre?", ["Toca el timbre porque la pelota está al otro lado.", "Busco el evento anterior."], "La pelota vuela por encima del muro"),
    ],
    [
        ("Ordenar según lo que más gustó.", "La secuencia sigue el tiempo del cuento.", "Pregunta qué tuvo que pasar primero."),
        ("Confundir el comienzo con el título.", "El título nombra; el comienzo ya cuenta hechos.", "Busca la primera acción o situación."),
    ],
    [
        (SEED + " ¿Qué ocurre en el beginning? a) Lalo comparte un tomate b) Lalo riega la planta c) Lalo encuentra una semilla", "c) Lalo encuentra una semilla", "Es la primera frase."),
        (CLOUD + " ¿Qué ocurre al final? a) el campo queda verde b) la nube está sola c) la nube llama a sus amigas", "a) el campo queda verde", "Va después de In the end."),
        (BALL + " ¿Qué pasa primero? a) Nina toca el timbre b) Nina patea la pelota c) el vecino la devuelve", "b) Nina patea la pelota", "Todo empieza con la patada."),
    ],
    [
        (CLOUD + " ¿Qué hace la nube después de ver el campo seco? a) se va a dormir b) llama a sus amigas c) se queda sola", "b) llama a sus amigas", "Next, it called its cloud friends."),
        (SEED + " ¿Qué pasa con el tomate al final? a) Lalo lo vende b) Lalo lo pierde c) Lalo lo comparte con su hermana", "c) Lalo lo comparte con su hermana", "El texto dice shares it with his sister."),
        (BALL + " ¿Cómo termina el cuento? a) Nina recupera la pelota b) la pelota se rompe c) Nina se va sin ella", "a) Nina recupera la pelota", "El vecino la devuelve."),
    ],
    [
        (CLOUD + " Ordena y escribe las letras: (A) They made rain. (B) The cloud saw a dry field. (C) The cloud was alone.", "C, B, A", "Primero está sola, luego ve el campo y llueve."),
        (BALL + " Ordena y escribe las letras: (A) The neighbor gave the ball back. (B) The ball flew over the wall. (C) Nina rang the bell.", "B, C, A", "La pelota se va, ella pide ayuda y la recibe."),
        (CLOUD + " Completa con First o In the end: «___, a little cloud was alone.»", "First", "Es el primer hecho del cuento."),
    ],
    [
        (SEED + " ¿Por qué el riego no puede estar en el end? a) porque Lalo no tiene agua para regar al final b) porque es el título c) porque ocurre antes de que salga el tomate", "c) porque ocurre antes de que salga el tomate", "La planta necesita agua para dar fruto."),
        (BALL + " ¿Cuál es el problema del middle? a) la pelota quedó al otro lado del muro b) Nina no sabe patear la pelota con fuerza c) el timbre no suena", "a) la pelota quedó al otro lado del muro", "Por eso va donde el vecino."),
    ],
    [
        ("Un niño resume así: «Lalo shares a tomato. Then he finds a seed.» (SEED: Lalo finds a seed, waters it, shares a tomato.) Escribe en inglés cuál hecho debe ir primero.", "Lalo finds a seed", "Sin semilla no hay tomate."),
        ("Lee: «Max wakes up. He sees snow. He makes a snowman. The sun comes out and the snowman gets small.» (snowman = mono de nieve). Dibujo: un niño abrigado junto a un mono de nieve y el sol. ¿Qué frase es el end? a) Max wakes up b) The sun comes out and the snowman gets small c) He sees snow", "b) The sun comes out and the snowman gets small", "Es el último cambio del cuento."),
    ],
    [("Tu primo desordenó las viñetas del cuento de la nube: lluvia, nube sola, campo verde. ¿Cuál va al medio? a) la nube sola b) la lluvia c) el campo verde", "b) la lluvia", "Viene después de estar sola y antes del campo verde.")],
    [
        ("¿Qué significa beginning? a) final b) problema c) comienzo", "c) comienzo", "Es la primera parte."),
        ("¿Qué palabra anuncia el último hecho? a) In the end b) First c) Then", "a) In the end", "Marca el cierre."),
        ("Si no hay palabras de orden, conviene preguntar… a) cuántas letras tiene b) quién es el autor c) qué tuvo que pasar antes", "c) qué tuvo que pasar antes", "Ayuda a ordenar los hechos."),
    ],
    task("Elige un cuento de la clase y haz tres viñetas con las etiquetas Beginning, Middle y End. Escribe bajo cada una una frase corta en inglés copiada o adaptada del cuento.",
         "Beginning: Nina kicks her ball. Middle: The ball flies over the wall. End: She gets it back.",
         ["Las tres viñetas siguen el orden del cuento.", "Cada frase corresponde a su dibujo.", "El final muestra cómo se resuelve."],
         "Las tres viñetas con sus frases.",
         ["Poner dos hechos del final al principio.", "Escribir una frase que no coincide con el dibujo."],
         "Cuenta el cuento mirando solo tus viñetas."),
    "Escribe los eventos en tiras de papel y ordénalos de nuevo.",
    "Inventa un cuarto evento posible después del final y márcalo como extra.",
)

# ------------------------------------------------------------------ clase 4: expresiones de uso común y repetición, interacción
PICNIC = "Cuento: «Bear packed a picnic. “Come with me!” said Bear. “Sure!” said Frog. “Wait for me!” said Duck. At the river, Bear opened the basket. It was empty! “Oh no!” said Frog. “Look,” said Duck, “here are some berries. Let's share.” “Good idea!” said Bear.» (packed = preparó, basket = canasto, empty = vacío, berries = bayas) Dibujo: un oso con un canasto, una rana y un pato a la orilla de un río."
BOAT = "Canción: «Go, my little paper boat, float, float, float. Past the stones and past the log, past the sleepy frog. Float, float, float, my paper boat.» (go = avanza, float = flotar, log = tronco) Dibujo: un bote de papel en el agua, entre piedras, un tronco y una rana dormida."

lesson(
    4,
    "El cuento y la canción escritos en los ejercicios; si quieres, tres papeles con los nombres Bear, Frog y Duck.",
    "Aprenderé expresiones de uso común de los cuentos (Come with me, Wait for me, Good idea) y las usaré en una lectura por turnos.",
    ["Sé ordenar un cuento en tres partes.", "Conozco la palabra said."],
    [
        "En los cuentos los personajes usan expresiones de todos los días. Come with me! invita a acompañar. Sure! acepta con ganas. Wait for me! pide que te esperen. Oh no! muestra un problema o sorpresa. Look pide que miren algo. Let's share propone compartir y Good idea aprueba una propuesta.",
        "Para leer por turnos (read in turns), cada persona toma un personaje y dice solo lo que está entre comillas. El narrador (narrator) lee el resto. La voz cambia según lo que siente el personaje: más fuerte en Wait for me, más baja en Oh no.",
        "En las canciones, la repetición (repetition) ayuda a recordar y a participar: float, float, float se puede decir junto a otros. Las palabras de lugar como past (pasando junto a) indican por dónde va algo.",
    ],
    [("Come with me!", "¡ven conmigo!"), ("Sure!", "¡claro!"), ("Wait for me!", "¡espérame!"), ("Oh no!", "¡oh, no!"), ("Let's share", "compartamos"), ("Good idea!", "¡buena idea!"), ("narrator", "narrador")],
    [
        ("Elegir la expresión de un personaje", PICNIC + " ¿Qué dice Duck para que no lo dejen atrás?", ["Duck llega después de Bear y Frog.", "Busco lo que está entre comillas antes de said Duck."], "Wait for me!"),
        ("Dar voz a un sentimiento", PICNIC + " ¿Cómo leerías Oh no! de Frog?", ["El canasto está vacío: hay un problema.", "La voz muestra pena o sorpresa."], "Con voz de sorpresa y pena"),
    ],
    [
        ("Leer también said Bear con la voz del personaje.", "Esa parte la dice el narrador.", "Separa con color lo que va entre comillas."),
        ("Usar Good idea cuando algo salió mal.", "Sirve para aprobar una propuesta.", "Para un problema usa Oh no."),
    ],
    [
        (PICNIC + " ¿Quién preparó el picnic? a) Bear b) Frog c) Duck", "a) Bear", "Bear packed a picnic."),
        (PICNIC + " ¿Qué responde Frog a la invitación? a) Oh no! b) Sure! c) Look", "b) Sure!", "Acepta de inmediato."),
        (BOAT + " ¿De qué material es el bote? a) de madera b) de papel c) de metal", "b) de papel", "Se llama paper boat."),
    ],
    [
        (PICNIC + " ¿Cuál es el problema? a) el río está seco b) Duck no llega c) el canasto está vacío", "c) el canasto está vacío", "It was empty."),
        (PICNIC + " ¿Cómo se resuelve? a) comparten las bayas b) compran pan c) vuelven a casa sin comer", "a) comparten las bayas", "Duck las encuentra y propone compartir."),
        (BOAT + " ¿Qué palabra se repite tres veces seguidas? a) past b) frog c) float", "c) float", "Float, float, float."),
    ],
    [
        (PICNIC + " Completa: «“Let's ___,” said Duck.» Usa la palabra del cuento.", "share", "Propone compartir las bayas."),
        ("Quieres que tu amigo te acompañe al patio. Escribe la expresión del cuento que sirve.", "Come with me!", "Invita a ir juntos."),
        ("Tu grupo sale y tú aún te amarras el zapato. Escribe la expresión del cuento que sirve.", "Wait for me!", "Pide que te esperen."),
    ],
    [
        (PICNIC + " ¿Por qué Bear dice Good idea? a) porque le gusta la propuesta de compartir b) porque se rompió el canasto camino al río c) porque quiere irse", "a) porque le gusta la propuesta de compartir", "Responde a Let's share."),
        (BOAT + " ¿Por qué una canción con repetición es fácil de cantar en grupo? a) porque no tiene palabras b) porque se sabe lo que viene c) porque es muy larga", "b) porque se sabe lo que viene", "La frase repetida se anticipa."),
    ],
    [
        ("Completa el diálogo con Sure u Oh no: «A: Can you help me carry the books? B: ___!» (carry = llevar). B quiere ayudar.", "Sure", "Se usa para aceptar."),
        (BOAT + " Escribe en el orden de la canción: frog, stones, log.", "stones, log, frog", "Así aparecen después de past."),
    ],
    [("En el recreo se cae la colación de una compañera y otra tiene dos galletas. ¿Qué dos expresiones del cuento sirven, en orden? a) Wait for me! y Sure! b) Oh no! y Let's share. c) Good idea! y Come with me!", "b) Oh no! y Let's share.", "Primero se reconoce el problema y luego se propone una solución.")],
    [
        ("¿Quién lee lo que no está entre comillas? a) Frog b) nadie c) el narrador", "c) el narrador", "Cuenta lo que pasa."),
        ("¿Qué significa Wait for me? a) espérame b) ven conmigo c) buena idea", "a) espérame", "Pide que no se vayan."),
        ("¿Para qué sirve la repetición? a) para confundir b) para acortar el título c) para recordar y participar", "c) para recordar y participar", "Ayuda a decirlo juntos."),
    ],
    task("Lee el cuento del picnic por turnos con una o dos personas (o haciendo tres voces). Luego escribe un final distinto con dos líneas de diálogo usando dos expresiones de la clase.",
         "“Look,” said Frog, “my apples! Let's share.” “Good idea!” said Duck.",
         ["Lee sus líneas con una voz acorde al sentimiento.", "El nuevo final resuelve el problema.", "Usa dos expresiones correctamente."],
         "La lectura por turnos y las dos líneas escritas.",
         ["Leer said como parte del personaje.", "Usar una expresión que no calza con la situación."],
         "Pregunta a quien escuchó cómo se sentía cada personaje."),
    "Repite las expresiones haciendo un gesto distinto para cada una.",
    "Agrega un cuarto animal al cuento y dale una línea.",
)

# ------------------------------------------------------------------ clase 5: lectura independiente
LAMP = "Cuento: «Last night, there was a storm in Villa Clara. The lights went out. Ema was in her room and she was scared. Her little brother, Ciro, was scared too. Then Ema found a lamp with batteries. She made shadow animals on the wall: a rabbit, a bird and a dog. Ciro laughed and laughed. When the lights came back, he said, “Again, please!”» (storm = tormenta, scared = asustado, shadow = sombra) Dibujo: una niña y su hermano menor en una pieza oscura, con una lámpara y sombras en la pared."
SEASON = "Rima: «Spring brings flowers, summer brings sun, autumn brings leaves, and winter is fun. Round and round the seasons go, flowers, sun and leaves and snow.» (spring = primavera, autumn = otoño, snow = nieve) Dibujo: un árbol dibujado cuatro veces: con flores, bajo el sol, con hojas que caen y con nieve."

lesson(
    5,
    "El cuento y la rima escritos en los ejercicios, hoja y lápiz.",
    "Aprenderé a leer solo un cuento y una rima nuevos y a explicar tema, personajes, lugar, tiempo y secuencia con pistas del texto.",
    ["Sé hallar personajes, lugar y tiempo.", "Sé ordenar un cuento en tres partes."],
    [
        "Para leer por tu cuenta usa una lista de preguntas. ¿De qué trata? (tema). ¿Quiénes? (characters). ¿Dónde? (place). ¿Cuándo? (time). ¿Qué pasa al comienzo, al medio y al final? (sequence). Responde cada una señalando la línea.",
        "Cuando aparezca una palabra desconocida, busca ayuda en las vecinas, en la pista en español y en las familias de palabras. Una palabra repetida, como scared o laughed, suele mostrar cómo se sienten los personajes y cómo cambia ese sentimiento.",
        "Las rimas también tienen orden. Una rima sobre las estaciones del año puede nombrarlas una tras otra y repetirlas al final. Allí el tema es el paso del tiempo, aunque no haya un personaje.",
    ],
    [("storm", "tormenta"), ("lights", "luces"), ("scared", "asustado"), ("shadow", "sombra"), ("season", "estación del año"), ("winter", "invierno"), ("again", "otra vez")],
    [
        ("Aplicar la lista de preguntas", LAMP + " ¿Dónde y cuándo empieza?", ["Busco el tiempo: Last night.", "Busco el lugar: Villa Clara y la pieza de Ema."], "Anoche, en Villa Clara, en la casa de Ema"),
        ("Seguir un cambio de sentimiento", LAMP + " ¿Cómo cambia Ciro?", ["Al comienzo: scared.", "Después de las sombras: laughed."], "Pasa de estar asustado a reírse"),
    ],
    [
        ("Responder el final con el primer hecho.", "No se revisó el orden completo.", "Divide el texto en tres partes antes de responder."),
        ("Pensar que sin personajes una rima no tiene tema.", "Una rima puede hablar de la naturaleza o del tiempo.", "Busca qué palabras se repiten."),
    ],
    [
        (LAMP + " ¿Quiénes son los personajes? a) Ema y Ciro b) un conejo y un perro de verdad c) Clara y su gato", "a) Ema y Ciro", "Los animales son solo sombras."),
        (LAMP + " ¿Qué pasó anoche? a) hubo una fiesta b) una tormenta cortó la luz c) nevó en la playa", "b) una tormenta cortó la luz", "Storm y lights went out."),
        (SEASON + " ¿Qué estación trae hojas? a) spring b) autumn c) summer", "b) autumn", "Autumn brings leaves."),
    ],
    [
        (LAMP + " ¿Cuál es el tema? a) cómo arreglar una lámpara que se quedó sin pilas b) un paseo al campo c) una hermana calma a su hermano con sombras", "c) una hermana calma a su hermano con sombras", "El cuento sigue el miedo y la risa."),
        (SEASON + " ¿De qué trata la rima? a) de las estaciones del año b) de un viaje en tren c) de la comida", "a) de las estaciones del año", "Nombra las cuatro estaciones."),
        (LAMP + " ¿Qué encontró Ema? a) una vela b) un teléfono nuevo c) una lámpara con pilas", "c) una lámpara con pilas", "A lamp with batteries."),
    ],
    [
        (LAMP + " Ordena y escribe las letras: (A) Ciro laughed. (B) The lights went out. (C) Ema found a lamp.", "B, C, A", "Primero el corte, después la lámpara y la risa."),
        (SEASON + " Escribe la palabra que rima con sun.", "fun", "Terminan con el mismo sonido."),
        (LAMP + " Escribe en inglés los tres animales de sombra.", "a rabbit, a bird and a dog", "La frase de la pared los enumera."),
    ],
    [
        (LAMP + " ¿Por qué Ciro dice “Again, please!”? a) porque le gustó el juego de sombras b) porque tiene hambre c) porque quiere que venga otra tormenta fuerte", "a) porque le gustó el juego de sombras", "Se reía y quiere repetirlo."),
        (SEASON + " ¿Qué muestra “Round and round the seasons go”? a) que hay una rueda en el jardín b) que las estaciones vuelven a repetirse c) que solo existe el invierno", "b) que las estaciones vuelven a repetirse", "Round and round indica un ciclo."),
    ],
    [
        (LAMP + " Escribe en inglés una palabra que diga cómo estaba Ema al comienzo.", "scared", "La frase she was scared lo dice."),
        (SEASON + " Escribe en el orden de la rima las cuatro estaciones en inglés.", "spring, summer, autumn, winter", "La primera parte las nombra así."),
    ],
    [("Una niña pequeña de tu casa se asusta con un ruido fuerte. Pensando en Ema, ¿qué idea del cuento ayuda? a) dejarla sola en su pieza hasta que se le pase b) proponerle un juego tranquilo que la haga reír c) hacer más ruido", "b) proponerle un juego tranquilo que la haga reír", "Ema calmó a Ciro jugando.")],
    [
        ("¿Qué pregunta busca el tema? a) ¿Cuánto cuesta? b) ¿Qué hora es? c) ¿De qué trata?", "c) ¿De qué trata?", "El tema resume el texto."),
        ("¿Cuántas partes tiene la secuencia que usamos? a) tres b) una c) diez", "a) tres", "Comienzo, medio y final."),
        ("¿Qué significa season? a) tormenta b) sombra c) estación del año", "c) estación del año", "Como spring o winter."),
    ],
    task("Cuenta el cuento de Ema en voz alta, en español o con frases cortas en inglés, usando una ficha con topic, characters, place, time, beginning, middle y end.",
         "Topic: a scary night. Characters: Ema, Ciro. Place: home. Time: last night. Beginning: lights out. Middle: shadows. End: Ciro laughs.",
         ["La ficha está completa y es correcta.", "El relato sigue el orden.", "Muestra con el dedo al menos dos pistas del texto."],
         "La ficha y el relato oral.",
         ["Presentar las sombras como animales reales.", "Saltarse el final."],
         "Revisa tu ficha releyendo el cuento una vez más."),
    "Responde solo quién, dónde y cuándo antes de pasar a la secuencia.",
    "Escribe una rima de dos versos sobre tu estación favorita.",
)
