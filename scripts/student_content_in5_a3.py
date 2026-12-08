"""Cuaderno del estudiante, 5.º básico Inglés (oficial), IN05 OA 03 (estrategias en textos audiovisuales).

Sin video externo: la «pantalla» se describe por escrito (se puede dibujar) y un adulto lee el audio en voz alta.
"""
from __future__ import annotations

from student_content_ma01_b import task
from student_lessons import ex, register

OA = "IN05 OA 03"


def E(rows):
    return [ex(*r) for r in rows]


def lesson(oa, n, materials, use, prior, explain, vocab, worked, mistakes, rec, und, app, rea, cha, context, selfcheck, open_task, reinforce, extend):
    register(
        oa, n, materials=materials, use=use, prior=prior, explain=explain, vocab=vocab,
        worked=[{"title": t, "problem": p, "steps": s, "answer": a} for t, p, s, a in worked],
        mistakes=[{"wrong": w, "why": y, "fix": f} for w, y, f in mistakes],
        tiers={"recovery": E(rec), "understand": E(und), "apply": E(app), "reason": E(rea), "challenge": E(cha)},
        context=E(context), selfcheck=E(selfcheck), open_task=open_task, reinforce=reinforce, extend=extend,
    )


def V(screen, audio=None):
    """Una escena de video: lo que se ve (en español) y, si corresponde, lo que se oye."""
    text = "En la pantalla del video: " + screen
    if audio:
        text += " Un adulto lee el audio (tapa el guion): " + audio
    return text + " "


# ------------------------------------------------------------------ clase 1: predecir
BEACH_S = "el título «A day at the beach», con sol, arena y una toalla."
BEACH = V(BEACH_S)
BEACH_A = V(BEACH_S, "«We swim in the sea. We build a sandcastle. Don't forget your sunscreen!» (sandcastle = castillo de arena, sunscreen = bloqueador solar)")
FARM = V("el título «Morning on the farm», con una vaca, gallinas y un balde.")
BDAY = V("una mesa con globos, una torta con velas y niños sonriendo.")

lesson(
    OA, 1,
    "Las escenas descritas en los ejercicios (las puedes dibujar), los audios que lee un adulto y lápiz.",
    "Aprenderé a predecir, antes de escuchar un video, qué se va a decir usando el título, las imágenes y lo que ya sé.",
    ["Puedo reconocer el tema de un texto oral.", "Sé cosas de la playa, la granja y los cumpleaños por mi experiencia."],
    [
        "Un video entrega pistas antes de que alguien hable: el título (title), las imágenes (pictures) y los sonidos. Predecir (predict) es adelantar, con esas pistas y con lo que ya sabes, qué palabras o ideas podrían aparecer. Si ves arena y una toalla, es probable que oigas sea, swim o sun.",
        "Una predicción no es adivinar al azar. Se apoya en una pista y en tu conocimiento previo (what you already know). Puedes decir en inglés: I think it is about a beach, que significa «creo que trata de una playa», o I think I will hear swim, «creo que voy a oír swim».",
        "Después de escuchar se comprueba. Marca con un visto las palabras que sí aparecieron y borra o cambia las otras. Equivocarse en una predicción no es un problema: lo importante es que llegaste a escuchar sabiendo qué buscar, y que aceptas lo que el audio realmente dice.",
    ],
    [("predict", "predecir: adelantar qué pasará"), ("title", "título"), ("picture", "imagen"), ("I think", "yo creo"), ("it is about", "trata de"), ("check", "comprobar")],
    [
        ("Predecir con una imagen", BDAY + "Predice dos palabras que podrías oír.", ["Veo globos, torta y velas: es un cumpleaños.", "Por experiencia sé que se dice happy birthday y se come cake."], "Por ejemplo: birthday y cake"),
        ("Comprobar", BEACH_A + "Predije sea, snow y swim. ¿Qué cambio?", ["Escucho y marco sea y swim.", "Snow no aparece y no calza con la arena."], "Dejo sea y swim; quito snow"),
    ],
    [
        ("Predecir sin mirar las pistas.", "Se dicen las palabras favoritas.", "Señala qué imagen o parte del título apoya cada predicción."),
        ("Mantener la predicción aunque el audio diga otra cosa.", "Cuesta cambiar de idea.", "Compara después de escuchar y corrige."),
    ],
    [
        (BEACH + "¿De qué crees que trata? a) de un día de playa b) de una noche con nieve c) de una prueba escolar", "a) de un día de playa", "El título y la arena lo anticipan."),
        (FARM + "¿Qué palabra es más probable oír? a) taxi b) cow c) computer", "b) cow", "En la imagen hay una vaca."),
        (BDAY + "¿Qué frase predices? a) Good night b) Open your books c) Happy birthday", "c) Happy birthday", "Globos y velas anuncian un cumpleaños."),
    ],
    [
        ("¿En qué se apoya una buena predicción? a) en la suerte b) en pistas y en lo que ya sé c) en la palabra más larga", "b) en pistas y en lo que ya sé", "Así se anticipa con una razón."),
        ("¿Qué significa «I think it is about school»? a) quiero ir a la escuela b) no conozco la escuela c) creo que trata de la escuela", "c) creo que trata de la escuela", "I think es creo y it is about, trata de."),
        (FARM + "¿Qué actividad esperas ver? a) dar de comer a los animales b) surfear olas c) tomar un avión", "a) dar de comer a los animales", "Es una acción propia de una granja."),
    ],
    [
        (V("el título «At the doctor's», con una camilla y un estetoscopio.") + "¿Qué palabras anticipas? a) goal y ball b) tent y fire c) fever y medicine", "c) fever y medicine", "Son palabras de una consulta médica: fiebre y remedio."),
        (V("una persona con guantes plantando un árbol pequeño.") + "Elige la predicción mejor apoyada. a) I think it is about plants b) I think it is about cars c) I think it is about the moon", "a) I think it is about plants", "La imagen muestra un árbol y alguien plantando."),
        (BEACH_A + "¿Qué predicción se confirma? a) hacen un muñeco de nieve b) construyen un castillo de arena c) comen una torta", "b) construyen un castillo de arena", "El audio dice build a sandcastle."),
    ],
    [
        (BDAY + "Predices «dentist». ¿Por qué no es una buena predicción? a) ninguna pista de la imagen la apoya b) es una palabra en inglés c) tiene muchas letras", "a) ninguna pista de la imagen la apoya", "Nada en la mesa se relaciona con un dentista."),
        (V("el título «My new bike» y una niña con casco.", "«I wear my helmet. But today my bike is broken, so I walk.» (helmet = casco, broken = rota)") + "¿Qué cambió respecto de lo que se podía esperar? a) no usa casco nunca b) no anda en bicicleta, camina c) compra un auto", "b) no anda en bicicleta, camina", "El audio dice que la bici está rota."),
    ],
    [
        (V("un cielo muy gris y gente con paraguas.", "«Take your umbrella! It is going to rain all day.» (umbrella = paraguas)") + "¿Qué predicción hecha con la imagen se cumple? a) que hablarán de calor b) que hablarán de comida c) que hablarán de lluvia", "c) que hablarán de lluvia", "Nubes y paraguas anticipaban rain, que sí se oye."),
        (V("el título «Quiet, please» y una biblioteca.") + "¿Qué instrucción es más probable? a) Shout loudly b) Speak softly c) Jump high", "b) Speak softly", "En una biblioteca se habla en voz baja."),
    ],
    [(V("el título «Packing for camping», una carpa, una linterna y un saco de dormir.") + "Antes de escuchar, ¿qué lista de palabras preparas? a) desk, board, pencil b) soap, towel, shampoo c) tent, torch, sleeping bag", "c) tent, torch, sleeping bag", "Son los nombres en inglés de lo que se ve.")],
    [
        ("¿Qué es «predict»? a) adelantar qué se dirá b) repetir lo oído c) traducir cada palabra", "a) adelantar qué se dirá", "Se hace antes de escuchar."),
        ("¿Cuándo se comprueba una predicción? a) antes de ver el título b) nunca c) al escuchar el audio", "c) al escuchar el audio", "Allí se ve si se cumple."),
        (V("una pelota, un arco y niños con camisetas.") + "¿Qué palabra anticipas? a) goal b) bed c) soup", "a) goal", "La escena es de fútbol."),
    ],
    task("Escena: título «Cooking with Grandpa», con un abuelo, harina, huevos y un bol. Antes de escuchar, escribe tres palabras que crees oír y di por qué. Luego un adulto lee: «Today we make pancakes. First, we need eggs and flour. Then we add milk.» (flour = harina). Marca las que se cumplieron.",
         "Predigo eggs, flour y cake porque veo huevos, harina y un bol. Se cumplieron eggs y flour; cake no, eran pancakes.",
         ["Escribe tres palabras antes de escuchar.", "Da una pista que apoya al menos una.", "Marca con honestidad lo que se cumplió."],
         "La lista de predicciones con sus marcas.",
         ["Cambiar las predicciones después de oír para acertar.", "Predecir sin relación con la escena."],
         "Conversen qué pista fue más útil."),
    "Mira un dibujo hecho por un adulto y di en inglés una palabra que esperarías oír.",
    "Inventa un título de video y pide a otra persona que prediga dos palabras.",
)

# ------------------------------------------------------------------ clase 2: claves de contexto
CAFE = V("un mostrador, tazas y una pizarra con precios.", "«Man: A sandwich and a juice, please. Woman: Here you are.» (here you are = aquí tiene)")
STATION = V("andenes, un reloj que marca las 8:00 y gente con maletas.", "«Attention! The train to Talca leaves in five minutes.» (leaves = sale)")
NIGHT = V("una pieza oscura, una lámpara encendida y un niño en pijama.", "«Mum: Close your eyes now. Sweet dreams.» (sweet dreams = que sueñes bonito)")

lesson(
    OA, 2,
    "Las escenas y audios de los ejercicios (los lee un adulto) y una hoja.",
    "Aprenderé a usar claves del contexto (tema, hablantes, lugar, momento e imágenes) para comprender un video aunque no entienda todo.",
    ["Sé predecir con un título o una imagen.", "Puedo anotar quién, dónde y cuándo."],
    [
        "El contexto es todo lo que rodea a las palabras. Cinco claves ayudan: el tema (de qué se habla), los hablantes (speakers: quiénes hablan y qué relación tienen), el lugar (place), el momento (time) y las imágenes. Muchas veces puedes saber qué pasa antes de entender cada frase.",
        "Pregúntate: ¿qué se ve? Un mostrador con tazas sugiere una cafetería. ¿Cómo se hablan? A juice, please y Here you are son propias de quien pide y quien atiende. ¿Qué hora es? Un reloj, la luz o palabras como morning y night indican el momento.",
        "El contexto también sirve para deducir palabras nuevas. Si alguien en una cafetería dice napkin mientras entrega un papel cuadrado, probablemente sea una servilleta. Es una hipótesis: compruébala con otra pista, como un gesto o la frase que sigue.",
    ],
    [("context", "contexto: lo que rodea"), ("speakers", "hablantes"), ("place", "lugar"), ("time", "momento u hora"), ("clue", "pista"), ("customer", "cliente")],
    [
        ("Identificar hablantes", CAFE + "¿Quiénes hablan?", ["Veo un mostrador y precios.", "Uno pide y la otra entrega con Here you are."], "Un cliente y la persona que atiende"),
        ("Deducir el momento", NIGHT + "¿En qué momento ocurre?", ["La pieza está oscura y el niño en pijama.", "Se dice Close your eyes y Sweet dreams."], "En la noche, a la hora de dormir"),
    ],
    [
        ("Detenerse en una palabra desconocida y dejar de mirar.", "Se cree que sin esa palabra nada se entiende.", "Sigue mirando: el lugar y los hablantes suelen aclarar."),
        ("Decidir el lugar con una sola pista dudosa.", "Un objeto puede estar en varios sitios.", "Junta al menos dos claves antes de decidir."),
    ],
    [
        (CAFE + "¿Dónde ocurre? a) en un hospital b) en una cafetería c) en un parque", "b) en una cafetería", "Mostrador, tazas y pedido lo muestran."),
        (STATION + "¿Dónde ocurre? a) en una estación de tren b) en un aeropuerto c) en una escuela", "a) en una estación de tren", "Hay andenes y se anuncia un train."),
        (NIGHT + "¿Quién habla? a) una vendedora b) la mamá del niño c) un conductor", "b) la mamá del niño", "El guion dice Mum."),
    ],
    [
        (STATION + "¿A qué hora saldrá el tren, según el reloj y el audio? a) a las 8:00 b) a las 7:55 c) a las 8:05", "c) a las 8:05", "Son las ocho y faltan cinco minutos."),
        (CAFE + "¿Qué hace la mujer al decir Here you are? a) pide la cuenta b) entrega lo pedido c) se despide para irse", "b) entrega lo pedido", "La frase acompaña el gesto de entregar."),
        (STATION + "¿Para quién es más útil el audio? a) para quien compra pan b) para quien va a dormir c) para quien viaja a Talca", "c) para quien viaja a Talca", "Avisa la salida del tren a Talca."),
    ],
    [
        (V("una mujer con delantal blanco que mira la boca de un niño sentado en una silla reclinable.", "«Open your mouth wide, please.» (wide = bien grande)") + "¿Quiénes son? a) una dentista y un paciente b) una chef y un cliente c) una profesora y un alumno", "a) una dentista y un paciente", "La silla y el pedido de abrir la boca lo indican."),
        (V("un hombre con un silbato en una cancha.", "«Run to the line and stop!»") + "¿Qué relación tienen quien habla y quienes escuchan? a) vendedor y clientes b) conductor y pasajeros c) entrenador y jugadores", "c) entrenador y jugadores", "Silbato, cancha y órdenes de correr."),
        (V("una ventana con el sol saliendo y un tazón de cereal.", "«Hurry up! The school bus is coming.» (hurry up = apúrate)") + "¿En qué momento del día es? a) en la mañana b) en la noche c) a medianoche", "a) en la mañana", "Amanece, hay desayuno y viene el bus escolar."),
    ],
    [
        (CAFE + "Alguien cree que es una biblioteca. ¿Qué dos claves lo desmienten? a) el título y la música b) las tazas y el pedido de comida c) el color de las paredes y la luz", "b) las tazas y el pedido de comida", "En una biblioteca no se piden jugos en un mostrador."),
        (V("una mujer entrega un papel cuadrado a un niño con la boca manchada de salsa.", "«Here is a napkin.»") + "¿Qué es probablemente «napkin»? a) una servilleta b) una cuchara c) una boleta", "a) una servilleta", "Sirve para limpiar la boca manchada."),
    ],
    [
        (V("filas de estantes, carros y frutas.", "«Girl: Mum, can we get these? Mum: Not today.»") + "¿Dónde están? a) en una cocina b) en un supermercado c) en un museo", "b) en un supermercado", "Carros y estantes con frutas lo muestran."),
        (V("un niño con yeso en el brazo y otro que le firma encima.", "«Does it hurt? Not much.» (hurt = duele)") + "¿De qué hablan? a) de una tarea difícil b) del precio del yeso c) de si le duele el brazo", "c) de si le duele el brazo", "La imagen y la palabra hurt apuntan al brazo."),
    ],
    [(V("la puerta de un cine, un afiche y una boletería.", "«Two tickets for the three o'clock film, please.» (film = película)") + "Estás en la fila. ¿Qué está pidiendo la persona de adelante? a) tres entradas para las dos b) dos entradas para la película de las tres c) dos bebidas para las tres", "b) dos entradas para la película de las tres", "Two es la cantidad y three o'clock, la hora.")],
    [
        ("¿Qué significa «speakers» en esta clase? a) los parlantes de la escuela b) los lugares c) las personas que hablan", "c) las personas que hablan", "Son una de las claves de contexto."),
        ("¿Cuál es una clave de tiempo? a) un reloj en la imagen b) el color de una mochila c) el nombre del video", "a) un reloj en la imagen", "El reloj muestra la hora."),
        ("¿Cuántas pistas conviene juntar antes de decidir el lugar? a) ninguna b) solo una dudosa c) al menos dos", "c) al menos dos", "Dos pistas dan más seguridad."),
    ],
    task("Escena: una sala con globo terráqueo, una profesora señalando un mapa y niños sentados. Un adulto lee: «Look here. This long country is Chile.» (long = largo). Dibuja la escena y escribe una pista para el tema, una para los hablantes y una para el lugar.",
         "Tema: Chile y el mapa. Hablantes: la profesora habla a sus alumnos (dice Look here). Lugar: sala de clases, por los niños sentados.",
         ["Anota tres claves distintas.", "Cada clave señala algo que se ve o se oye.", "El dibujo corresponde a la escena."],
         "El dibujo con las tres claves.",
         ["Dar el mismo detalle para las tres claves.", "Inventar objetos que no se describen."],
         "Pregunten: ¿qué cambiaría si no vieras la imagen?"),
    "Un adulto actúa sin hablar un lugar y tú dices cuál es y por qué.",
    "Escucha la radio o un video en español y nombra dos claves de contexto.",
)

# ------------------------------------------------------------------ clase 3: visualizar
HOUSE = "«My house is small and yellow. It has a red roof. In front of the house there is a tree. A dog is sleeping under the tree.» (roof = techo, in front of = delante de, under = debajo de)"
DESK = "«On my desk there is a lamp on the left and a globe on the right. A notebook is between them.» (left = izquierda, right = derecha, between = entre)"
MONSTER = "«The friendly monster is tall and green. It has three eyes and two short legs. It is holding a balloon.» (holding = sujetando, short = cortas)"


def A(text):
    return "Un adulto lee el audio de un video sin imagen (tapa el guion): " + text + " "


lesson(
    OA, 3,
    "Los audios de los ejercicios (los lee un adulto), una hoja, lápices de colores.",
    "Aprenderé a visualizar: hacerme una imagen en la mente de lo que escucho para comprenderlo y recordarlo.",
    ["Puedo usar claves de contexto.", "Conozco colores, números y algunas preposiciones como on."],
    [
        "Visualizar (visualize) es crear en la mente una película de lo que oyes. Cierra los ojos y ve sumando elementos a medida que aparecen: primero la casa, después su color, luego el techo y al final el perro. Después puedes dibujarlo para comprobar.",
        "Presta atención a las palabras que dan forma a la imagen: tamaño (small, tall, short), color (yellow, green), número (three, two) y posición. Las palabras de posición son claves: on (sobre), under (debajo), in front of (delante), behind (detrás), between (entre), left y right (izquierda y derecha).",
        "No agregues cosas que no se dijeron: si no se menciona una ventana, tu respuesta no puede depender de ella. Puedes decir en inglés lo que imaginas con I can see: I can see a yellow house. En la segunda escucha corrige tu imagen, como quien ajusta un dibujo.",
    ],
    [("visualize", "visualizar: imaginar lo escuchado"), ("I can see", "puedo ver"), ("under", "debajo de"), ("behind", "detrás de"), ("between", "entre"), ("in front of", "delante de")],
    [
        ("Construir la imagen paso a paso", A(HOUSE) + "¿Dónde está el perro en tu imagen?", ["Primero imagino la casa amarilla y el árbol delante.", "Oigo under the tree y coloco el perro debajo."], "Debajo del árbol"),
        ("Usar la posición", A(DESK) + "¿Qué queda en el centro?", ["Pongo la lámpara a la izquierda y el globo a la derecha.", "Between them significa entre ambos."], "El cuaderno"),
    ],
    [
        ("Imaginar la propia casa en vez de la descrita.", "La memoria rellena con lo conocido.", "Cambia tu imagen según cada palabra que oigas."),
        ("Confundir under con on.", "Ambas hablan de posición y son cortas.", "Haz un gesto: mano arriba de la mesa para on y abajo para under."),
    ],
    [
        (A(HOUSE) + "¿De qué color es la casa que imaginas? a) amarilla b) roja c) verde", "a) amarilla", "Se dice small and yellow; lo rojo es el techo."),
        (A(MONSTER) + "¿Cuántos ojos dibujas? a) dos b) tres c) uno", "b) tres", "Se escucha three eyes."),
        (A(DESK) + "¿Qué hay a la izquierda? a) una lámpara b) un globo c) un cuaderno", "a) una lámpara", "El audio la ubica on the left."),
    ],
    [
        (A(HOUSE) + "¿Qué está delante de la casa? a) un auto b) un árbol c) una reja", "b) un árbol", "Se dice in front of the house there is a tree."),
        (A(MONSTER) + "¿Qué sujeta el monstruo? a) una flor b) un libro c) un globo", "c) un globo", "Es holding a balloon."),
        ("¿Qué significa «The cat is behind the sofa»? a) el gato está sobre el sofá b) el gato está detrás del sofá c) el gato está delante del sofá", "b) el gato está detrás del sofá", "Behind indica la parte de atrás."),
    ],
    [
        (A("«There is a ball under the chair and a shoe on the chair.»") + "¿Qué dibujas arriba del asiento? a) una pelota b) un gato c) un zapato", "c) un zapato", "On the chair corresponde a shoe."),
        (A("«A boy is between two girls. The girls are holding flags.» (flags = banderas)") + "¿Quién queda al medio? a) un niño b) una niña c) una bandera", "a) un niño", "Se dice A boy is between."),
        (A("«The kite is big and blue. It has a long yellow tail.» (kite = volantín, tail = cola)") + "¿De qué color pintas la cola? a) azul b) roja c) amarilla", "c) amarilla", "Yellow describe la cola y blue, el volantín."),
    ],
    [
        (A(MONSTER) + "Un dibujo muestra piernas muy largas. ¿Qué palabra corrige el error? a) short b) tall c) friendly", "a) short", "Las piernas son cortas, aunque el monstruo sea alto."),
        (A(HOUSE) + "¿Por qué no puedes asegurar cuántas ventanas hay? a) porque la casa es pequeña b) porque el audio no las menciona c) porque el techo es rojo", "b) porque el audio no las menciona", "La imagen mental puede agregar cosas que el audio no dijo."),
    ],
    [
        (A("«Put the sun in the top corner. Put a boat on the water, and a fish under the boat.» (corner = esquina)") + "¿Qué queda más abajo? a) el pez b) el barco c) el sol", "a) el pez", "El pez está bajo el barco, que flota en el agua."),
        (A("«There are four cups. Two are red, one is white and the other one is black.»") + "¿Cuántas tazas no son rojas? a) tres b) dos c) cuatro", "b) dos", "De cuatro, la blanca y la negra no son rojas."),
    ],
    [(A("«The school map: the library is next to the gym, and the garden is behind the library.» (next to = al lado de)") + "Si sales de la biblioteca por la parte de atrás, ¿dónde llegas? a) al gimnasio b) a la entrada c) al huerto o jardín", "c) al huerto o jardín", "Behind the library es donde está el garden.")],
    [
        ("¿Qué es visualizar? a) copiar el guion b) formar una imagen mental de lo oído c) leer en silencio", "b) formar una imagen mental de lo oído", "Ayuda a comprender y recordar."),
        ("¿Qué palabra significa «entre»? a) behind b) under c) between", "c) between", "Se usa para algo en medio de dos cosas."),
        ("¿Cómo dices «puedo ver un perro»? a) I can see a dog b) I can be a dog c) I have a dog", "a) I can see a dog", "See significa ver."),
    ],
    task("Cierra los ojos. Un adulto lee dos veces: «In my park there is a round fountain in the middle. Behind the fountain there are two tall trees. A girl is sitting on a bench next to the fountain.» (fountain = pileta, bench = banca, round = redonda). Dibuja lo que visualizaste y di una frase con I can see.",
         "Dibujo: pileta redonda al centro, dos árboles altos detrás y una niña sentada en una banca al lado. I can see two tall trees.",
         ["Ubica correctamente árboles y niña respecto de la pileta.", "Respeta forma y cantidad.", "Dice una frase con I can see."],
         "El dibujo y la frase oral o escrita.",
         ["Poner los árboles delante.", "Agregar elementos y presentarlos como escuchados."],
         "Escuchen otra vez y ajusten solo lo que no coincida."),
    "Un adulto dice on, under o behind y tú mueves un lápiz respecto de un cuaderno.",
    "Describe un objeto de tu pieza para que otra persona lo imagine y adivine.",
)

# ------------------------------------------------------------------ clase 4: apoyo visual
CHART = "una tabla con tres dibujos: lunes, una nube con gotas; martes, un sol; miércoles, líneas de viento"
STEPS = "cuatro dibujos numerados: 1 manos bajo la llave, 2 jabón, 3 frotar, 4 toalla"
MAP = "un mapa simple: la escuela a la izquierda, un parque al centro, una panadería a la derecha"
WASH = V(STEPS + ".", "«Wet your hands. Use soap. Rub them for twenty seconds. Dry them with a towel.» (wet = moja, rub = frota, dry = seca)")
FORE = V(CHART + ".", "«Take an umbrella on one of these days. On another day, wear your cap.» (take = lleva, umbrella = paraguas, another = otro, wear your cap = ponte el jockey)")
TOWN = V(MAP + ".", "«I start at the school. I walk across the park and I buy bread.» (across = a través de, bread = pan)")

lesson(
    OA, 4,
    "Las tablas, mapas y dibujos descritos (conviene copiarlos en una hoja) y los audios que lee un adulto.",
    "Aprenderé a usar el apoyo visual (dibujos, tablas, mapas e íconos) y a unirlo con lo que escucho.",
    ["Sé visualizar lo que escucho.", "Puedo usar claves de contexto."],
    [
        "El apoyo visual (visual support) son dibujos, tablas, mapas, íconos y palabras escritas que aparecen junto al audio. No es un adorno: muchas veces completa lo que se oye. Antes de escuchar, míralo y nombra en inglés lo que reconozcas.",
        "Mientras escuchas, sigue con el dedo. En una secuencia numerada, avanza paso a paso. En una tabla, cruza el día con el dibujo. En un mapa, mueve el dedo desde el punto de partida (start) hasta la llegada. Así conectas cada palabra nueva con una imagen: si oyes rub y ves dos manos frotándose, ya sabes qué significa.",
        "A veces el audio no dice todo. Si escuchas Take an umbrella y la tabla muestra lluvia solo el lunes, puedes saber de qué día se trata. Para eso hay que usar las dos fuentes a la vez: oído y vista.",
    ],
    [("visual support", "apoyo visual"), ("chart", "tabla"), ("map", "mapa"), ("icon", "ícono, dibujo pequeño"), ("step", "paso"), ("start", "partir, comienzo")],
    [
        ("Cruzar audio y tabla", FORE + "¿Qué día hay que llevar paraguas?", ["Escucho umbrella: sirve para la lluvia.", "En la tabla busco gotas: están el lunes."], "El lunes"),
        ("Aprender una palabra con la imagen", WASH + "¿Qué significa rub?", ["Sigo los dibujos mientras escucho.", "Rub suena justo en el dibujo de frotar."], "Frotar"),
    ],
    [
        ("Mirar solo el dibujo e ignorar el audio.", "La imagen parece suficiente.", "Comprueba qué parte del dibujo menciona la voz."),
        ("Empezar el mapa en cualquier punto.", "Se salta la frase que indica la partida.", "Pon el dedo donde dice I start."),
    ],
    [
        (WASH + "¿Cuál es el segundo paso? a) secarse b) mojarse las manos c) usar jabón", "c) usar jabón", "El dibujo 2 es el jabón y se oye Use soap."),
        (TOWN + "¿Desde dónde parte? a) desde la escuela b) desde la panadería c) desde el parque", "a) desde la escuela", "El audio dice I start at the school."),
        (V(CHART + ".") + "¿Qué día muestra un sol? a) el lunes b) el martes c) el miércoles", "b) el martes", "La tabla pone el sol el martes."),
    ],
    [
        (TOWN + "¿Por dónde pasa antes de comprar? a) por el parque b) por la escuela otra vez c) por un puente", "a) por el parque", "Se dice walk across the park."),
        (FORE + "¿Qué día conviene usar jockey? a) el lunes b) el martes c) el miércoles", "b) el martes", "El jockey sirve para el sol, dibujado el martes."),
        (WASH + "¿Cuánto tiempo se frotan las manos? a) dos segundos b) doce minutos c) veinte segundos", "c) veinte segundos", "Se escucha twenty seconds."),
    ],
    [
        (TOWN + "¿Hacia qué lado del mapa avanza? a) hacia la izquierda b) hacia la derecha c) hacia arriba", "b) hacia la derecha", "Parte a la izquierda y la panadería está a la derecha."),
        (V("una tabla de gustos: Ana junto a una manzana, Ben junto a una pera, Cata junto a una uva.", "«My favourite fruit is the pear.»") + "¿Quién es probablemente el que habla? a) Ana b) Cata c) Ben", "c) Ben", "La pera está junto al nombre de Ben."),
        (V("íconos en una pared: un teléfono tachado, un vaso de agua y un libro.", "«Turn it off before class, please.» (turn it off = apágalo)") + "¿A qué objeto se refiere «it»? a) al teléfono b) al libro c) al vaso", "a) al teléfono", "Se apaga el teléfono, que aparece tachado."),
    ],
    [
        (FORE + "¿Por qué el audio solo no basta para saber el día del paraguas? a) porque habla muy fuerte b) porque está en inglés c) porque no nombra el día", "c) porque no nombra el día", "La tabla entrega el dato que falta."),
        (WASH + "Un niño se seca antes de usar jabón. ¿Qué apoyo le muestra el orden correcto? a) los números de los dibujos b) el color de la toalla c) el tamaño de la llave", "a) los números de los dibujos", "La toalla es el paso 4 y el jabón el 2."),
    ],
    [
        (V("un horario: 9:00 un pincel, 10:00 una pelota, 11:00 una nota musical.", "«I love this class. We sing and play instruments.»") + "¿A qué hora es la clase que le encanta? a) a las 10:00 b) a las 11:00 c) a las 9:00", "b) a las 11:00", "Cantar e instrumentos corresponden a la nota musical."),
        (V("tres mochilas: una roja con estrella, una roja sin estrella y una azul con estrella.", "«My bag is red and it has no star.»") + "¿Cuál es su mochila? a) la roja sin estrella b) la roja con estrella c) la azul con estrella", "a) la roja sin estrella", "Deben cumplirse el color y la falta de estrella.")],
    [(V("un plano de la sala: la puerta abajo, el pizarrón arriba, el estante a la izquierda.", "«Please put the books on the shelf.» (shelf = estante)") + "Con el plano, ¿hacia dónde llevas los libros? a) hacia la puerta b) hacia la izquierda c) hacia el pizarrón", "b) hacia la izquierda", "El shelf está dibujado a la izquierda.")],
    [
        ("¿Cuál es un apoyo visual? a) el volumen de la voz b) un silencio c) un mapa", "c) un mapa", "Se ve y acompaña lo que se oye."),
        ("¿Cuándo conviene mirar el apoyo? a) solo al final b) antes y durante la escucha c) nunca", "b) antes y durante la escucha", "Así preparas y sigues el audio."),
        ("¿Qué significa «step»? a) mapa b) lluvia c) paso", "c) paso", "Es cada parte de una secuencia."),
    ],
    task("Copia esta tabla con dibujos: Monday (una pelota), Wednesday (un libro), Friday (un pincel). Un adulto lee: «I paint on one day. I read in the library on another day.» (paint = pinto). Rodea el día en que pinta y el día en que lee, y explica qué viste y qué oíste.",
         "Pinta el viernes (oí paint y vi el pincel). Lee el miércoles (oí read y vi el libro).",
         ["Elige bien los dos días.", "Nombra la palabra escuchada.", "Nombra el dibujo que la apoya."],
         "La tabla marcada y la explicación.",
         ["Elegir según el orden de las frases y no por el dibujo.", "Decir solo el día sin explicar."],
         "Señalen con un dedo el dibujo mientras se repite cada frase."),
    "Un adulto dibuja tres íconos y tú señalas el que se nombra.",
    "Haz tu horario con dibujos y descríbelo con On Monday I play.",
)

# ------------------------------------------------------------------ clase 5: autónomo
ZOO_S = "un letrero «City Zoo», un reloj que marca las 11:00, una piscina con pingüinos y una cuidadora con un balde"
ZOO = V(ZOO_S + ".", "«Welcome, everyone! It is feeding time. These penguins eat small fish. Please don't throw food into the pool.» (feeding time = hora de comer, throw = lanzar)")
MARKET_S = "un puesto de feria con tomates y sandías, y un cartel «Today: 2 watermelons, special price»"
MARKET = V(MARKET_S + ".", "«Seller: Sweet watermelons! Woman: I want two, please. They are for a picnic.» (seller = vendedor, watermelons = sandías)")

lesson(
    OA, 5,
    "Las escenas descritas, los audios que lee un adulto y una hoja para predicciones y apuntes.",
    "Combinaré por mi cuenta las cuatro estrategias (predecir, usar el contexto, visualizar y mirar el apoyo visual) para comprender un video.",
    ["Sé predecir y comprobar.", "Sé usar claves de contexto, imaginar y mirar apoyos visuales."],
    [
        "Un buen oyente usa un plan en tres momentos. Antes (before): mira el título y las imágenes y predice. Mientras (while): usa el contexto (hablantes, lugar, hora), sigue el apoyo visual y forma una imagen en la mente. Después (after): comprueba la predicción y di lo que entendiste.",
        "No necesitas usar todas las estrategias con la misma fuerza. Si el video tiene un mapa, apóyate en él; si solo hay voz, visualiza; si no conoces una palabra, busca la clave en la situación. Elegir la estrategia útil es parte de la tarea.",
        "Para contar lo que entendiste puedes usar frases sencillas: It is about (trata de), The speakers are (los que hablan son), I can see (puedo ver) y I was right o I was wrong (acerté o me equivoqué). Con eso muestras tu comprensión sin repetir el guion completo.",
    ],
    [("before", "antes"), ("while", "mientras"), ("after", "después"), ("strategy", "estrategia"), ("I was right", "acerté"), ("keeper", "cuidador o cuidadora")],
    [
        ("Antes de escuchar", V(ZOO_S + ".") + "¿Qué plan haces antes del audio?", ["Leo City Zoo y veo pingüinos y un balde.", "Predigo que hablarán de dar de comer."], "Predicción: se hablará de alimentar a los pingüinos"),
        ("Después de escuchar", MARKET + "¿Para qué quiere las sandías?", ["Escucho la última frase de la mujer.", "Dice They are for a picnic y lo imagino."], "Para un picnic"),
    ],
    [
        ("Saltarse la predicción porque el video parece fácil.", "Se confía en entender todo.", "Dedica unos segundos a mirar y anticipar."),
        ("Contar lo que imaginaste como si se hubiera dicho.", "La imagen mental se mezcla con el audio.", "Separa lo que viste u oíste de lo que supusiste."),
    ],
    [
        (ZOO + "¿Qué comen los pingüinos? a) peces pequeños b) pan c) frutas", "a) peces pequeños", "El audio dice eat small fish."),
        (MARKET + "¿Cuántas sandías pide? a) una b) tres c) dos", "c) dos", "La mujer dice I want two."),
        (ZOO + "¿Qué hora es según el reloj? a) las 11:00 b) la 1:00 c) las 7:00", "a) las 11:00", "El reloj de la escena lo muestra."),
    ],
    [
        (ZOO + "¿Quién habla probablemente? a) un pingüino b) la cuidadora c) un vendedor de sandías", "b) la cuidadora", "Tiene el balde y anuncia la hora de comer."),
        (MARKET + "¿Dónde ocurre? a) en una feria b) en un zoológico c) en una escuela", "a) en una feria", "Hay un puesto, un cartel de precio y un vendedor."),
        (ZOO + "¿Qué no deben hacer los visitantes? a) mirar a los pingüinos b) lanzar comida a la piscina c) tomar el tiempo", "b) lanzar comida a la piscina", "Se pide don't throw food into the pool."),
    ],
    [
        (V("el título «Winter sports» y montañas nevadas.") + "¿Qué estrategia usas primero? a) traducir el título letra por letra b) esperar al final para mirar c) predecir palabras como snow o ski", "c) predecir palabras como snow o ski", "Antes del audio, las pistas permiten anticipar."),
        ("Escuchas un cuento solo con voz: «A tiny house sits on a high hill». ¿Qué estrategia ayuda más? a) seguir un mapa b) visualizar la escena c) leer una tabla", "b) visualizar la escena", "No hay imagen, así que se construye en la mente."),
        ("Un video enseña una ruta con un plano. ¿Qué haces mientras escuchas? a) cerrar los ojos todo el tiempo b) dibujar otra cosa c) seguir la ruta con el dedo", "c) seguir la ruta con el dedo", "El plano es el apoyo visual principal."),
    ],
    [
        (MARKET + "Antes predijiste que se venderían zapatos. ¿Qué pista debió advertirte? a) los tomates y las sandías b) la hora c) el color del cartel", "a) los tomates y las sandías", "Las imágenes mostraban un puesto de alimentos."),
        (ZOO + "¿Cuál afirmación es una suposición y no un dato? a) es la hora de comer b) los pingüinos comen peces c) la cuidadora ama su trabajo", "c) la cuidadora ama su trabajo", "Nada del video dice lo que ella siente."),
    ],
    [
        (V("una cocina, un delantal y una olla grande.", "«We are making soup for the neighbours. Can you wash the carrots?» (neighbours = vecinos)") + "¿Para quién es la sopa? a) para los vecinos b) para una mascota c) para vender en la feria", "a) para los vecinos", "Se dice soup for the neighbours."),
        (V("un afiche con una bicicleta, un casco y una luz roja.", "«Safety first! Wear it on your head.»") + "¿Qué es «it»? a) la luz b) el casco c) la bicicleta", "b) el casco", "Lo que se usa en la cabeza es el casco."),
    ],
    [(V("la entrada de un museo con un mapa: dinosaurios arriba, tienda abajo.", "«Guide: First we visit the dinosaurs. The shop is for later.» (later = más tarde)") + "Sigues la visita. ¿Hacia dónde caminas primero en el mapa? a) hacia arriba b) hacia abajo c) hacia la salida", "a) hacia arriba", "Los dinosaurios están arriba y son lo primero.")],
    [
        ("¿Qué haces «after» escuchar? a) mirar el título por primera vez b) comprobar la predicción c) predecir", "b) comprobar la predicción", "Después se revisa lo anticipado."),
        ("¿Qué frase dice que acertaste? a) I was wrong b) I can see c) I was right", "c) I was right", "Right significa correcto."),
        ("Si te fijas en un reloj de la imagen, ¿qué estrategia usas? a) aliteración b) clave de contexto de tiempo c) familia de palabras", "b) clave de contexto de tiempo", "El reloj informa el momento."),
    ],
    task("Escena: título «Beach clean-up», playa, bolsas, guantes y un niño recogiendo botellas. Escribe una predicción. Luego un adulto lee: «Every March, our class cleans the beach. We put bottles in the blue bag and paper in the green bag.» (March = marzo, cleans = limpia, bag = bolsa, bottles = botellas, paper = papel) Dibuja lo que visualizas y cuenta con It is about y I was right o I was wrong.",
         "Predicción: van a hablar de basura. It is about a beach clean-up. Dibujo dos bolsas: azul con botellas y verde con papel. I was right.",
         ["Anota la predicción antes del audio.", "El dibujo respeta las dos bolsas y su contenido.", "Explica el tema y comprueba la predicción."],
         "La predicción, el dibujo y el comentario.",
         ["Escribir la predicción después de escuchar.", "Cambiar los colores de las bolsas."],
         "Revisen qué estrategia ayudó más y por qué."),
    "Elige una estrategia de la clase y explícala con un ejemplo en español.",
    "Ve un video breve en inglés con un adulto y aplica el plan de antes, mientras y después.",
)
